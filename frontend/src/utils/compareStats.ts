import { AlgorithmMetrics, CompareResponse } from "../types";

/** Spread of a timing metric over repeated benchmark runs. */
export interface Spread {
  median: number;
  min: number;
  max: number;
  n: number;
}

export interface AggregatedCompare {
  /** Metrics per algorithm; time and memory fields hold the median over all runs. */
  data: CompareResponse;
  spread: Record<string, { total: Spread; solver: Spread; peak: Spread }>;
  runs: number;
  /** Counters (SAT calls, decisions, ...) identical in every run: the solvers are deterministic. */
  countersStable: boolean;
}

export function median(values: number[]): number {
  if (values.length === 0) return 0;
  const sorted = [...values].sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  return sorted.length % 2 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
}

function spreadOf(values: number[]): Spread {
  return { median: median(values), min: Math.min(...values), max: Math.max(...values), n: values.length };
}

const COUNTER_KEYS: (keyof AlgorithmMetrics)[] = [
  "sat_calls",
  "decisions",
  "propagations",
  "backtracks",
  "deduction_steps",
  "reveal_waves",
  "final_clauses",
];

/** Merges repeated /api/compare responses (same puzzle and mode) into one median view. */
export function aggregateRuns(runs: CompareResponse[]): AggregatedCompare | null {
  if (runs.length === 0) return null;
  const first = runs[0];
  const spread: AggregatedCompare["spread"] = {};
  let countersStable = true;

  const results: AlgorithmMetrics[] = first.results.map((base) => {
    const sameAlgo = runs
      .map((r) => r.results.find((x) => x.algorithm === base.algorithm))
      .filter((x): x is AlgorithmMetrics => Boolean(x));
    const total = spreadOf(sameAlgo.map((r) => r.total_runtime_ms));
    const solver = spreadOf(sameAlgo.map((r) => r.solver_runtime_ms));
    const peak = spreadOf(sameAlgo.map((r) => r.peak_memory_kb));
    const alloc = median(sameAlgo.map((r) => r.allocated_memory_kb));
    spread[base.algorithm] = { total, solver, peak };
    COUNTER_KEYS.forEach((k) => {
      if (sameAlgo.some((r) => r[k] !== base[k])) countersStable = false;
    });
    return {
      ...base,
      total_runtime_ms: total.median,
      total_runtime: total.median / 1000,
      solver_runtime_ms: solver.median,
      dpll_runtime: solver.median / 1000,
      peak_memory_kb: peak.median,
      allocated_memory_kb: alloc,
    };
  });

  const pick = (key: (r: AlgorithmMetrics) => number) =>
    results.length ? results.reduce((best, r) => (key(r) < key(best) ? r : best)).algorithm_name : null;

  return {
    data: {
      ...first,
      consistent_verdicts: runs.every((r) => r.consistent_verdicts),
      summary: {
        fastest_solver: pick((r) => r.total_runtime_ms),
        lowest_memory: pick((r) => r.peak_memory_kb),
        fewest_operations: pick((r) => r.total_operations),
      },
      results,
    },
    spread,
    runs: runs.length,
    countersStable,
  };
}
