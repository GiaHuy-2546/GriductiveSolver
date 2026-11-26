import React from "react";
import {
  Brain,
  Flag,
  ListOrdered,
  Pause,
  Play,
  RotateCcw,
  ScanSearch,
  SkipForward,
  X,
} from "lucide-react";
import { CharacterStatus, GameState, StopReason } from "../types";
import { DEMO_SPEEDS, DeductionDemo, DemoPhase, queriesFor } from "../hooks/useDeductionDemo";
import { EvidenceLegend } from "./HintFocus";

type Lang = "vi" | "en";

const t = (lang: Lang, vi: string, en: string) => (lang === "vi" ? vi : en);

export const StatusChip: React.FC<{ status: CharacterStatus; short?: boolean }> = ({ status, short }) => (
  <span className={`status-chip ${status === "CRIMINAL" ? "status-chip--criminal" : "status-chip--innocent"}`}>
    {short ? (status === "CRIMINAL" ? "C" : "I") : status === "CRIMINAL" ? "Criminal" : "Innocent"}
  </span>
);

const phaseText = (phase: DemoPhase, hasPending: boolean, playing: boolean, lang: Lang): string => {
  switch (phase) {
    case "analyzing":
      return t(lang, "Đang phân loại các ô úp bằng truy vấn SAT…", "Classifying face-down cards with SAT queries…");
    case "showing":
      return playing
        ? t(lang, "Đã tìm thấy kết luận bị ép buộc. Sắp lật thẻ…", "Forced verdict found. Flipping soon…")
        : t(lang, "Đã tìm thấy kết luận bị ép buộc. Bấm “Bước tiếp” để gửi verdict.", "Forced verdict found. Press “Next” to submit it.");
    case "revealing":
      return t(lang, "Game Engine đang kiểm tra lại verdict và lật thẻ…", "Game Engine re-checks the verdict and flips the card…");
    case "done":
      return t(lang, "Vòng suy diễn đã kết thúc.", "The deduction loop has stopped.");
    case "error":
      return t(lang, "Có lỗi khi gọi backend.", "Backend request failed.");
    default:
      return hasPending
        ? ""
        : t(lang, "Bấm “Bước tiếp” để phân loại lại với tri thức mới.", "Press “Next” to classify again with the new knowledge.");
  }
};

const stopText = (reason: StopReason, steps: number, waves: number, lang: Lang) => {
  if (reason === "SOLVED")
    return t(
      lang,
      `SOLVED: agent lật hết các ô sau ${steps} bước, ${waves} đợt, không đoán lần nào.`,
      `SOLVED: every card flipped in ${steps} steps, ${waves} waves, without a single guess.`
    );
  if (reason === "STUCK")
    return t(
      lang,
      "STUCK: tri thức công khai không ép buộc ô úp nào. Agent dừng lại thay vì đoán.",
      "STUCK: public knowledge forces no face-down card. The agent stops instead of guessing."
    );
  return t(
    lang,
    "CONTRADICTION: cơ sở tri thức mâu thuẫn hoặc verdict bị từ chối.",
    "CONTRADICTION: the knowledge base is inconsistent or a verdict was rejected."
  );
};

interface DemoControlsProps {
  demo: DeductionDemo;
  lang: Lang;
  onRestartPuzzle: () => void;
  compact?: boolean;
}

/** Play / pause / step controls, shared by the side panel and the floating bar on phones. */
export const DemoControls: React.FC<DemoControlsProps> = ({ demo, lang, onRestartPuzzle, compact }) => {
  const done = demo.phase === "done";
  return (
    <>
      {demo.playing ? (
        <button type="button" className="focus-btn focus-btn--accent" onClick={demo.pause}>
          <Pause size={14} />
          {!compact && <span>{t(lang, "Tạm dừng", "Pause")}</span>}
        </button>
      ) : (
        <button type="button" className="focus-btn focus-btn--accent" onClick={demo.play} disabled={done}>
          <Play size={14} />
          {!compact && <span>{t(lang, "Tự chạy", "Play")}</span>}
        </button>
      )}
      <button
        type="button"
        className="focus-btn"
        onClick={() => void demo.tick()}
        disabled={demo.busy || demo.playing || done}
        title={t(lang, "Chạy pha tiếp theo", "Run the next phase")}
      >
        <SkipForward size={14} />
        {!compact && <span>{t(lang, "Bước tiếp", "Next")}</span>}
      </button>
      <button
        type="button"
        className="focus-btn"
        onClick={onRestartPuzzle}
        disabled={demo.busy}
        title={t(lang, "Đặt lại màn chơi và chạy demo từ đầu", "Reset the puzzle and replay from the start")}
      >
        <RotateCcw size={14} />
        {!compact && <span>{t(lang, "Từ đầu", "Restart")}</span>}
      </button>
    </>
  );
};

interface DemoPanelProps {
  demo: DeductionDemo;
  gameState: GameState;
  lang: Lang;
  onExit: () => void;
  onRestartPuzzle: () => void;
}

export const DemoPanel: React.FC<DemoPanelProps> = ({ demo, gameState, lang, onExit, onRestartPuzzle }) => {
  const nameOf = (coord: string) => gameState.cells.find((c) => c.coord === coord)?.name ?? coord;
  const clueOf = (id: string) => gameState.revealed_clues.find((c) => c.id === id);

  const counts = { CRIMINAL: 0, INNOCENT: 0, UNKNOWN: 0 };
  Object.values(demo.classification ?? {}).forEach((v) => {
    if (v === "CRIMINAL" || v === "INNOCENT" || v === "UNKNOWN") counts[v] += 1;
  });
  const pending = demo.pending;
  const steps = demo.trace.length;

  return (
    <div className="demo-panel">
      <div className="demo-panel__head">
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", gap: "8px" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "8px", minWidth: 0 }}>
            <Brain size={20} color="var(--color-accent)" />
            <div style={{ minWidth: 0 }}>
              <h3 style={{ fontSize: "1rem", fontWeight: 800, margin: 0 }}>
                {t(lang, "Demo suy diễn", "Deduction demo")}
              </h3>
              <div style={{ fontSize: "0.72rem", color: "var(--color-ink-muted)", fontWeight: 600 }}>
                {t(lang, "Logic Agent · DPLL · chỉ dùng tri thức công khai", "Logic Agent · DPLL · public knowledge only")}
              </div>
            </div>
          </div>
          <button
            type="button"
            className="focus-btn focus-btn--icon"
            onClick={onExit}
            aria-label={t(lang, "Thoát demo", "Exit demo")}
            title={t(lang, "Thoát demo", "Exit demo")}
          >
            <X size={16} />
          </button>
        </div>

        <div className="demo-row" style={{ marginTop: "10px" }}>
          <DemoControls demo={demo} lang={lang} onRestartPuzzle={onRestartPuzzle} />
        </div>

        <div className="demo-row" style={{ marginTop: "8px", justifyContent: "space-between" }}>
          <div className="seg" role="group" aria-label={t(lang, "Chế độ", "Mode")}>
            <button
              type="button"
              className={demo.mode === "step" ? "is-on" : ""}
              onClick={() => demo.setMode("step")}
              disabled={demo.busy}
              title={t(lang, "Mỗi vòng lật 1 ô bị ép buộc", "Flip one forced card per round")}
            >
              {t(lang, "Từng bước", "Step")}
            </button>
            <button
              type="button"
              className={demo.mode === "wave" ? "is-on" : ""}
              onClick={() => demo.setMode("wave")}
              disabled={demo.busy}
              title={t(lang, "Mỗi vòng lật mọi ô đang bị ép buộc", "Flip every forced card per round")}
            >
              {t(lang, "Theo đợt", "Wave")}
            </button>
          </div>
          <div className="seg" role="group" aria-label={t(lang, "Tốc độ", "Speed")}>
            {DEMO_SPEEDS.map((s) => (
              <button
                key={s}
                type="button"
                className={demo.speed === s ? "is-on" : ""}
                onClick={() => demo.setSpeed(s)}
              >
                {s}×
              </button>
            ))}
          </div>
        </div>

        <div
          style={{
            marginTop: "8px",
            fontSize: "0.76rem",
            fontWeight: 700,
            color: demo.phase === "error" ? "var(--color-negative)" : "var(--color-ink-muted)",
            minHeight: "1.2em",
          }}
          aria-live="polite"
        >
          {demo.phase === "error" && demo.error ? demo.error : phaseText(demo.phase, Boolean(pending), demo.playing, lang)}
        </div>
      </div>

      <div className="demo-panel__body">
        {/* Stop reason */}
        {demo.stopReason && (
          <div
            className="demo-section"
            style={{
              borderColor: demo.stopReason === "SOLVED" ? "var(--color-positive)" : "var(--color-negative)",
              background: demo.stopReason === "SOLVED" ? "var(--color-positive-bg)" : "var(--color-negative-bg)",
            }}
          >
            <div className="demo-section__title">
              <Flag size={13} />
              {t(lang, "Kết thúc", "Finished")}
            </div>
            <div style={{ fontSize: "0.84rem", fontWeight: 700 }}>
              {stopText(demo.stopReason, steps, demo.wave, lang)}
            </div>
          </div>
        )}

        {/* Classification of every face-down card */}
        <div className="demo-section">
          <div className="demo-section__title">
            <ScanSearch size={13} />
            {t(lang, "Phân loại hệ quả logic", "Entailment classification")}
          </div>
          {demo.classification ? (
            <>
              <div className="demo-row" style={{ fontSize: "0.8rem", fontWeight: 700 }}>
                <span className="status-chip status-chip--criminal">⊨ C · {counts.CRIMINAL}</span>
                <span className="status-chip status-chip--innocent">⊨ I · {counts.INNOCENT}</span>
                <span className="status-chip" style={{ background: "var(--color-surface-raised)", color: "var(--color-ink-muted)" }}>
                  ? · {counts.UNKNOWN}
                </span>
              </div>
              <p style={{ margin: "8px 0 0", fontSize: "0.74rem", color: "var(--color-ink-muted)", lineHeight: 1.45 }}>
                {t(
                  lang,
                  "Mỗi ô úp i được hỏi hai lần: KB ∧ ¬C_i và KB ∧ C_i. Ô chỉ bị ép buộc khi đúng một truy vấn là UNSAT; nếu cả hai đều SAT thì là “?” và agent không đụng tới.",
                  "Each face-down card i gets two queries: KB ∧ ¬C_i and KB ∧ C_i. It is forced only when exactly one is UNSAT; if both are SAT it is “?” and the agent leaves it alone."
                )}
              </p>
            </>
          ) : (
            <div style={{ fontSize: "0.78rem", color: "var(--color-ink-muted)" }}>
              {demo.phase === "analyzing"
                ? t(lang, "Đang truy vấn…", "Querying…")
                : t(lang, "Chưa phân loại với tri thức hiện tại.", "Not classified with the current knowledge yet.")}
            </div>
          )}
        </div>

        {/* Pending step: what is proved and why */}
        {pending && (
          <div className="demo-section" style={{ borderColor: "#22c55e" }}>
            <div className="demo-section__title">
              {demo.mode === "step"
                ? t(lang, `Bước ${pending.step} · kết luận`, `Step ${pending.step} · conclusion`)
                : t(lang, `Đợt ${pending.wave} · ${pending.targets.length} ô bị ép buộc`, `Wave ${pending.wave} · ${pending.targets.length} forced`)}
            </div>

            {pending.targets.map((tg) => {
              const unsat = queriesFor(tg.coord, tg.status).find((q) => q.result === "UNSAT");
              return (
                <div key={tg.coord} style={{ marginBottom: "8px" }}>
                  <div className="demo-row" style={{ fontSize: "0.86rem", fontWeight: 800 }}>
                    <span className="tabular">{tg.coord}</span>
                    <span>{nameOf(tg.coord)}</span>
                    <span>→</span>
                    <StatusChip status={tg.status} />
                  </div>
                  {demo.mode === "step" ? (
                    <div style={{ marginTop: "6px" }}>
                      {queriesFor(tg.coord, tg.status).map((q) => (
                        <div className="q-row" key={q.query}>
                          <span>{q.query}</span>
                          <span className={`q-badge ${q.result === "UNSAT" ? "q-badge--unsat" : "q-badge--sat"}`}>{q.result}</span>
                        </div>
                      ))}
                      <div style={{ marginTop: "6px", fontSize: "0.78rem", fontWeight: 700 }}>
                        ⇒ KB ⊨ {tg.status === "CRIMINAL" ? `C_${tg.coord}` : `¬C_${tg.coord}`}
                      </div>
                    </div>
                  ) : (
                    unsat && (
                      <div className="q-row" style={{ marginTop: "4px" }}>
                        <span>{unsat.query}</span>
                        <span className="q-badge q-badge--unsat">UNSAT</span>
                      </div>
                    )
                  )}
                </div>
              );
            })}

            {demo.mode === "step" && pending.clueIds.length > 0 && (
              <div style={{ margin: "2px 0 8px" }}>
                <EvidenceLegend lang={lang} />
              </div>
            )}

            {demo.mode === "step" && (
              <div style={{ marginTop: "4px" }}>
                <div style={{ fontSize: "0.72rem", fontWeight: 800, color: "var(--color-ink-muted)", marginBottom: "4px" }}>
                  {t(lang, "Tập clue tối tiểu đủ để suy ra", "Minimal clue set that entails it")}
                </div>
                {pending.clueIds.length === 0 ? (
                  <div style={{ fontSize: "0.78rem", color: "var(--color-ink-muted)" }}>
                    {t(lang, "Suy ra trực tiếp từ các trạng thái đã mở.", "Follows directly from the revealed statuses.")}
                  </div>
                ) : (
                  pending.clueIds.map((id) => {
                    const c = clueOf(id);
                    return (
                      <div
                        key={id}
                        style={{
                          fontSize: "0.8rem",
                          padding: "6px 8px",
                          borderRadius: "8px",
                          border: "1.5px solid #dc2626",
                          background: "var(--color-highlight)",
                          marginTop: "4px",
                        }}
                      >
                        <span className="tabular" style={{ fontWeight: 800, marginRight: "6px" }}>
                          {c?.source_coord ?? id}
                        </span>
                        {c?.description ?? id}
                      </div>
                    );
                  })
                )}
              </div>
            )}
          </div>
        )}

        {/* Deduction trace */}
        <div className="demo-section">
          <div className="demo-section__title">
            <ListOrdered size={13} />
            {t(lang, `Trace suy diễn (${steps} bước)`, `Deduction trace (${steps} steps)`)}
          </div>
          {steps === 0 ? (
            <div style={{ fontSize: "0.78rem", color: "var(--color-ink-muted)" }}>
              {t(lang, "Chưa có bước nào.", "No steps yet.")}
            </div>
          ) : (
            <div className="trace-list">
              {[...demo.trace].reverse().map((r) => {
                const unsat = r.queries.find((q) => q.result === "UNSAT");
                return (
                  <div className="trace-item" key={`${r.step}-${r.coord}`}>
                    <span className="trace-item__num">#{r.step}</span>
                    <span style={{ fontWeight: 800 }}>
                      <span className="tabular">{r.coord}</span> {r.name} <StatusChip status={r.status} short />
                      <span style={{ fontWeight: 600, color: "var(--color-ink-muted)" }}>
                        {" "}
                        · {t(lang, "đợt", "wave")} {r.wave}
                      </span>
                    </span>
                    <span />
                    <span style={{ color: "var(--color-ink-muted)" }}>
                      {unsat && <span className="tabular">{unsat.query} = UNSAT</span>}
                      {r.clueIds.length > 0 && (
                        <>
                          {" · "}
                          {t(lang, "dùng", "uses")} <span className="tabular">{r.clueIds.join(", ")}</span>
                        </>
                      )}
                    </span>
                    {r.newClue && (
                      <>
                        <span />
                        <span>
                          {t(lang, "Mở clue", "Revealed")} <span className="tabular">{r.newClue.id}</span>: “{r.newClue.description}”
                        </span>
                      </>
                    )}
                  </div>
                );
              })}
            </div>
          )}
        </div>

        <p style={{ margin: 0, fontSize: "0.72rem", color: "var(--color-ink-muted)", lineHeight: 1.45 }}>
          {t(
            lang,
            "Demo chạy trên chính phiên chơi: có thể tạm dừng rồi tự chơi tiếp. Mỗi verdict vẫn được Game Engine kiểm tra lại như khi người chơi bấm. Để so sánh DPLL với Vương Hạo, dùng nút “So sánh”.",
            "The demo runs on your session: pause any time and continue by hand. Every verdict is re-checked by the Game Engine exactly as a player's would be. Use “Compare” to benchmark DPLL against Wang."
          )}
        </p>
      </div>
    </div>
  );
};
