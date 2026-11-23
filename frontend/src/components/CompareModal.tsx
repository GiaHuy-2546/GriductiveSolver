import React from "react";
import { AlgorithmMetrics, CompareResponse } from "../types";
import { BarChart2, Cpu, Clock, Layers, RefreshCw, CheckCircle2, AlertTriangle, X, Zap } from "lucide-react";

interface CompareModalProps {
  isOpen: boolean;
  isLoading: boolean;
  data: CompareResponse | null;
  error: string | null;
  waveMode: boolean;
  onToggleWaveMode: (wave: boolean) => void;
  onRerun: () => void;
  onClose: () => void;
  lang: "vi" | "en";
}

const ALGO_COLORS: Record<string, string> = {
  min_var: "#2563eb",
  vuong_hao: "#059669",
};

export const CompareModal: React.FC<CompareModalProps> = ({
  isOpen,
  isLoading,
  data,
  error,
  waveMode,
  onToggleWaveMode,
  onRerun,
  onClose,
  lang,
}) => {
  if (!isOpen) return null;

  const results = data?.results || [];
  const maxTime = Math.max(0.001, ...results.map((r) => r.total_runtime_ms));
  const maxMem = Math.max(0.01, ...results.map((r) => r.peak_memory_kb));
  const maxOps = Math.max(1, ...results.map((r) => r.total_operations));

  const renderBarGroup = (
    title: string,
    icon: React.ReactNode,
    getValue: (r: AlgorithmMetrics) => number,
    formatValue: (r: AlgorithmMetrics) => string,
    maxVal: number
  ) => (
    <div
      style={{
        background: "var(--color-surface-raised)",
        border: "1px solid var(--color-line)",
        borderRadius: "var(--radius-control)",
        padding: "12px 14px",
      }}
    >
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: "6px",
          fontSize: "0.82rem",
          fontWeight: 800,
          color: "var(--color-ink)",
          marginBottom: "10px",
        }}
      >
        {icon}
        <span>{title}</span>
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: "8px" }}>
        {results.map((r) => {
          const val = getValue(r);
          const pct = Math.max(4, Math.min(100, (val / maxVal) * 100));
          const color = ALGO_COLORS[r.algorithm] || "var(--color-accent)";
          return (
            <div key={r.algorithm}>
              <div
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  fontSize: "0.76rem",
                  fontWeight: 700,
                  marginBottom: "3px",
                  color: "var(--color-ink)",
                }}
              >
                <span>{r.algorithm_name}</span>
                <span className="tabular">{formatValue(r)}</span>
              </div>
              <div
                style={{
                  height: "8px",
                  width: "100%",
                  borderRadius: "999px",
                  background: "var(--color-surface)",
                  border: "1px solid var(--color-line)",
                  overflow: "hidden",
                }}
              >
                <div
                  style={{
                    width: `${pct}%`,
                    height: "100%",
                    background: color,
                    borderRadius: "999px",
                    transition: "width 280ms ease",
                  }}
                />
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );

  const metricRows: Array<{
    labelVi: string;
    labelEn: string;
    getValue: (r: AlgorithmMetrics) => string;
    best?: "min" | "max";
    numeric?: (r: AlgorithmMetrics) => number;
  }> = [
    {
      labelVi: "Trạng thái giải",
      labelEn: "Stop Reason",
      getValue: (r) => r.stop_reason,
    },
    {
      labelVi: "Thời gian tổng (ms)",
      labelEn: "Total Runtime (ms)",
      getValue: (r) => `${r.total_runtime_ms.toFixed(3)} ms`,
      best: "min",
      numeric: (r) => r.total_runtime_ms,
    },
    {
      labelVi: "Thời gian solver thuần (ms)",
      labelEn: "Solver-only Runtime (ms)",
      getValue: (r) => `${r.solver_runtime_ms.toFixed(3)} ms`,
      best: "min",
      numeric: (r) => r.solver_runtime_ms,
    },
    {
      labelVi: "Bộ nhớ đỉnh (Peak KB)",
      labelEn: "Peak Memory (KB)",
      getValue: (r) => `${r.peak_memory_kb.toFixed(2)} KB`,
      best: "min",
      numeric: (r) => r.peak_memory_kb,
    },
    {
      labelVi: "Bộ nhớ cấp phát ròng (KB)",
      labelEn: "Net Allocated Memory (KB)",
      getValue: (r) => `${r.allocated_memory_kb.toFixed(2)} KB`,
      best: "min",
      numeric: (r) => r.allocated_memory_kb,
    },
    {
      labelVi: "Số bước suy diễn (Steps)",
      labelEn: "Deduction Steps",
      getValue: (r) => String(r.deduction_steps),
    },
    {
      labelVi: "Số đợt lật bài (Waves)",
      labelEn: "Reveal Waves",
      getValue: (r) => String(r.reveal_waves),
    },
    {
      labelVi: "Số lần gọi truy vấn SAT",
      labelEn: "SAT Queries",
      getValue: (r) => String(r.sat_calls),
      best: "min",
      numeric: (r) => r.sat_calls,
    },
    {
      labelVi: "Decisions / Tách nhánh",
      labelEn: "Decisions / Branch splits",
      getValue: (r) => String(r.decisions),
      best: "min",
      numeric: (r) => r.decisions,
    },
    {
      labelVi: "Propagations / Chuyển vế",
      labelEn: "Propagations / Sequent rules",
      getValue: (r) => String(r.propagations),
    },
    {
      labelVi: "Backtracks / Đóng nhánh",
      labelEn: "Backtracks / Closed branches",
      getValue: (r) => String(r.backtracks),
    },
    {
      labelVi: "Tổng thao tác nội tại",
      labelEn: "Total Operations",
      getValue: (r) => String(r.total_operations),
      best: "min",
      numeric: (r) => r.total_operations,
    },
    {
      labelVi: "Thao tác TB / truy vấn",
      labelEn: "Avg Ops / Query",
      getValue: (r) => r.avg_ops_per_query.toFixed(2),
      best: "min",
      numeric: (r) => r.avg_ops_per_query,
    },
    {
      labelVi: "Số biến (Chính / Phụ)",
      labelEn: "Variables (Primary / Aux)",
      getValue: (r) => `${r.primary_vars} / ${r.aux_vars}`,
    },
    {
      labelVi: "Mệnh đề CNF (Đầu / Cuối)",
      labelEn: "CNF Clauses (Init / Final)",
      getValue: (r) => `${r.initial_clauses} / ${r.final_clauses}`,
    },
  ];

  return (
    <div
      style={{
        position: "fixed",
        inset: 0,
        backgroundColor: "rgba(15, 23, 42, 0.65)",
        backdropFilter: "blur(6px)",
        WebkitBackdropFilter: "blur(6px)",
        display: "grid",
        placeItems: "center",
        zIndex: 60,
        padding: "16px",
        animation: "fade-in 180ms ease-out",
      }}
      onClick={onClose}
    >
      <div
        style={{
          width: "100%",
          maxWidth: "860px",
          maxHeight: "90dvh",
          overflowY: "auto",
          backgroundColor: "var(--color-surface)",
          border: "2px solid var(--color-line)",
          borderRadius: "var(--radius-panel)",
          boxShadow: "var(--shadow-modal)",
          padding: "22px",
          color: "var(--color-ink)",
          position: "relative",
          animation: "popup-spring 260ms var(--ease-spring)",
        }}
        onClick={(e) => e.stopPropagation()}
      >
        <div
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "space-between",
            gap: "12px",
            marginBottom: "14px",
            paddingRight: "32px",
          }}
        >
          <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
            <div
              style={{
                width: "40px",
                height: "40px",
                borderRadius: "12px",
                background: "var(--color-surface-raised)",
                border: "1.5px solid var(--color-line)",
                display: "grid",
                placeItems: "center",
                color: "var(--color-accent)",
                flexShrink: 0,
              }}
            >
              <BarChart2 size={22} />
            </div>
            <div>
              <h3 style={{ fontSize: "1.12rem", fontWeight: 800, margin: 0 }}>
                {lang === "vi"
                  ? "So sánh Thuật giải: DPLL vs Vương Hạo"
                  : "Algorithm Benchmark: DPLL vs Wang"}
              </h3>
              <p style={{ fontSize: "0.8rem", color: "var(--color-ink-muted)", margin: "2px 0 0 0" }}>
                {data
                  ? `${data.puzzle_name} (${data.size}×${data.size})`
                  : lang === "vi"
                  ? "Đang đo hiệu năng trên màn chơi hiện tại..."
                  : "Benchmarking current puzzle..."}
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={onClose}
            style={{
              position: "absolute",
              top: "16px",
              right: "16px",
              padding: "6px",
              borderRadius: "50%",
              color: "var(--color-ink-muted)",
              display: "grid",
              placeItems: "center",
            }}
            aria-label="Close"
          >
            <X size={20} />
          </button>
        </div>

        {/* Mode & Rerun controls */}
        <div
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "space-between",
            flexWrap: "wrap",
            gap: "10px",
            marginBottom: "16px",
          }}
        >
          <div style={{ display: "inline-flex", gap: "6px" }}>
            <button
              type="button"
              disabled={isLoading}
              onClick={() => onToggleWaveMode(false)}
              style={{
                padding: "6px 12px",
                borderRadius: "var(--radius-control)",
                border: `1.5px solid ${!waveMode ? "var(--color-accent)" : "var(--color-line)"}`,
                background: !waveMode ? "var(--color-accent)" : "var(--color-surface-raised)",
                color: !waveMode ? "#ffffff" : "var(--color-ink)",
                fontSize: "0.8rem",
                fontWeight: 700,
              }}
            >
              {lang === "vi" ? "Từng bước (Step)" : "Step-by-step"}
            </button>
            <button
              type="button"
              disabled={isLoading}
              onClick={() => onToggleWaveMode(true)}
              style={{
                padding: "6px 12px",
                borderRadius: "var(--radius-control)",
                border: `1.5px solid ${waveMode ? "var(--color-accent)" : "var(--color-line)"}`,
                background: waveMode ? "var(--color-accent)" : "var(--color-surface-raised)",
                color: waveMode ? "#ffffff" : "var(--color-ink)",
                fontSize: "0.8rem",
                fontWeight: 700,
              }}
            >
              {lang === "vi" ? "Theo đợt (Wave)" : "Wave mode"}
            </button>
          </div>

          <button
            type="button"
            disabled={isLoading}
            onClick={onRerun}
            style={{
              display: "inline-flex",
              alignItems: "center",
              gap: "6px",
              padding: "6px 12px",
              borderRadius: "var(--radius-control)",
              background: "var(--color-surface-raised)",
              border: "1px solid var(--color-line)",
              color: "var(--color-ink)",
              fontSize: "0.8rem",
              fontWeight: 700,
            }}
          >
            <RefreshCw size={14} className={isLoading ? "spinner" : ""} />
            <span>{lang === "vi" ? "Chạy lại đo đạc" : "Re-run Benchmark"}</span>
          </button>
        </div>

        {isLoading && (
          <div style={{ padding: "36px 16px", textAlign: "center", color: "var(--color-ink-muted)", fontWeight: 700 }}>
            {lang === "vi"
              ? "Đang chạy độc lập DPLL và Vương Hạo..."
              : "Running DPLL and Wang independently..."}
          </div>
        )}

        {!isLoading && error && (
          <div
            style={{
              padding: "14px",
              borderRadius: "var(--radius-control)",
              background: "var(--color-negative-bg)",
              border: "1.5px solid var(--color-negative)",
              color: "var(--color-negative)",
              fontWeight: 700,
              fontSize: "0.86rem",
            }}
          >
            {error}
          </div>
        )}

        {!isLoading && !error && data && results.length > 0 && (
          <div style={{ display: "flex", flexDirection: "column", gap: "14px" }}>
            {/* Summary highlights */}
            <div
              style={{
                display: "grid",
                gridTemplateColumns: "repeat(auto-fit, minmax(170px, 1fr))",
                gap: "10px",
              }}
            >
              <div
                style={{
                  padding: "10px 12px",
                  borderRadius: "var(--radius-control)",
                  background: "var(--color-surface-raised)",
                  border: "1px solid var(--color-line)",
                }}
              >
                <div style={{ fontSize: "0.72rem", color: "var(--color-ink-muted)", fontWeight: 700 }}>
                  {lang === "vi" ? "NHANH NHẤT" : "FASTEST"}
                </div>
                <div style={{ fontSize: "0.95rem", fontWeight: 800, color: "#2563eb", marginTop: "2px" }}>
                  {data.summary.fastest_solver || "-"}
                </div>
              </div>

              <div
                style={{
                  padding: "10px 12px",
                  borderRadius: "var(--radius-control)",
                  background: "var(--color-surface-raised)",
                  border: "1px solid var(--color-line)",
                }}
              >
                <div style={{ fontSize: "0.72rem", color: "var(--color-ink-muted)", fontWeight: 700 }}>
                  {lang === "vi" ? "ÍT BỘ NHỚ NHẤT" : "LOWEST MEMORY"}
                </div>
                <div style={{ fontSize: "0.95rem", fontWeight: 800, color: "#059669", marginTop: "2px" }}>
                  {data.summary.lowest_memory || "-"}
                </div>
              </div>

              <div
                style={{
                  padding: "10px 12px",
                  borderRadius: "var(--radius-control)",
                  background: "var(--color-surface-raised)",
                  border: "1px solid var(--color-line)",
                }}
              >
                <div style={{ fontSize: "0.72rem", color: "var(--color-ink-muted)", fontWeight: 700 }}>
                  {lang === "vi" ? "ÍT THAO TÁC NHẤT" : "FEWEST OPERATIONS"}
                </div>
                <div style={{ fontSize: "0.95rem", fontWeight: 800, color: "#d97706", marginTop: "2px" }}>
                  {data.summary.fewest_operations || "-"}
                </div>
              </div>

              <div
                style={{
                  padding: "10px 12px",
                  borderRadius: "var(--radius-control)",
                  background: data.consistent_verdicts ? "var(--color-positive-bg)" : "var(--color-negative-bg)",
                  border: `1px solid ${data.consistent_verdicts ? "var(--color-positive)" : "var(--color-negative)"}`,
                }}
              >
                <div style={{ fontSize: "0.72rem", color: "var(--color-ink-muted)", fontWeight: 700 }}>
                  {lang === "vi" ? "ĐỒNG NHẤT ĐÁP ÁN" : "CONSISTENCY"}
                </div>
                <div
                  style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "5px",
                    fontSize: "0.9rem",
                    fontWeight: 800,
                    color: data.consistent_verdicts ? "var(--color-positive)" : "var(--color-negative)",
                    marginTop: "2px",
                  }}
                >
                  {data.consistent_verdicts ? <CheckCircle2 size={16} /> : <AlertTriangle size={16} />}
                  <span>
                    {data.consistent_verdicts
                      ? lang === "vi" ? "Trùng khớp 100%" : "100% Match"
                      : lang === "vi" ? "Chưa hoàn tất" : "Mismatch"}
                  </span>
                </div>
              </div>
            </div>

            {/* Visual comparison bars */}
            <div
              style={{
                display: "grid",
                gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
                gap: "10px",
              }}
            >
              {renderBarGroup(
                lang === "vi" ? "Thời gian giải (ms)" : "Runtime (ms)",
                <Clock size={15} color="#2563eb" />,
                (r) => r.total_runtime_ms,
                (r) => `${r.total_runtime_ms.toFixed(3)} ms`,
                maxTime
              )}
              {renderBarGroup(
                lang === "vi" ? "Bộ nhớ đỉnh (KB)" : "Peak Memory (KB)",
                <Cpu size={15} color="#059669" />,
                (r) => r.peak_memory_kb,
                (r) => `${r.peak_memory_kb.toFixed(2)} KB`,
                maxMem
              )}
              {renderBarGroup(
                lang === "vi" ? "Tổng thao tác nội tại" : "Total Operations",
                <Zap size={15} color="#d97706" />,
                (r) => r.total_operations,
                (r) => String(r.total_operations),
                maxOps
              )}
            </div>

            {/* Full detailed metrics table */}
            <div
              style={{
                overflowX: "auto",
                borderRadius: "var(--radius-control)",
                border: "1px solid var(--color-line)",
              }}
            >
              <table
                style={{
                  width: "100%",
                  borderCollapse: "collapse",
                  fontSize: "0.82rem",
                }}
              >
                <thead>
                  <tr style={{ background: "var(--color-surface-raised)", borderBottom: "1.5px solid var(--color-line)" }}>
                    <th style={{ textAlign: "left", padding: "10px 12px", fontWeight: 800 }}>
                      <span style={{ display: "inline-flex", alignItems: "center", gap: "6px" }}>
                        <Layers size={14} />
                        {lang === "vi" ? "Tiêu chí đánh giá" : "Metric"}
                      </span>
                    </th>
                    {results.map((r) => (
                      <th
                        key={r.algorithm}
                        style={{
                          textAlign: "right",
                          padding: "10px 12px",
                          fontWeight: 800,
                          color: ALGO_COLORS[r.algorithm] || "var(--color-ink)",
                        }}
                      >
                        {r.algorithm_name}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {metricRows.map((row, idx) => {
                    const bestVal =
                      row.best && row.numeric
                        ? Math[row.best](...results.map((r) => row.numeric!(r)))
                        : null;
                    return (
                      <tr
                        key={row.labelEn}
                        style={{
                          borderBottom: idx < metricRows.length - 1 ? "1px solid var(--color-line)" : "none",
                        }}
                      >
                        <td style={{ padding: "8px 12px", color: "var(--color-ink-muted)", fontWeight: 600 }}>
                          {lang === "vi" ? row.labelVi : row.labelEn}
                        </td>
                        {results.map((r) => {
                          const isBest =
                            bestVal !== null && row.numeric && row.numeric(r) === bestVal;
                          return (
                            <td
                              key={r.algorithm}
                              className="tabular"
                              style={{
                                padding: "8px 12px",
                                textAlign: "right",
                                fontWeight: isBest ? 800 : 600,
                                color: isBest ? "var(--color-positive)" : "var(--color-ink)",
                              }}
                            >
                              {row.getValue(r)}
                            </td>
                          );
                        })}
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
