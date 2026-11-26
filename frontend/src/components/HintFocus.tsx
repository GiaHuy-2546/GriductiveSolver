import React from "react";
import { Lightbulb, MapPin, MessageSquareText, X } from "lucide-react";
import { HintResponse, RevealedClueItem } from "../types";

type Lang = "vi" | "en";
const t = (lang: Lang, vi: string, en: string) => (lang === "vi" ? vi : en);

interface HintFocusProps {
  hint: HintResponse;
  evidence: RevealedClueItem[];
  lang: Lang;
  busy?: boolean;
  onSolve: () => void;
  onExplain: () => void;
  onDismiss: () => void;
}

/** Legend for the evidence board: the string runs from the clue (source) to the conclusion (target). */
export const EvidenceLegend: React.FC<{ lang: Lang; targetText?: string }> = ({ lang, targetText }) => (
  <div className="ev-legend" aria-label={t(lang, "Dây nối chạy từ manh mối tới kết luận", "The string runs from clue to conclusion")}>
    <span className="ev-legend__chip ev-legend__chip--source">{t(lang, "Manh mối", "Clue")}</span>
    <span className="ev-legend__flow" aria-hidden="true" />
    <span style={{ width: "4px" }} />
    <span className="ev-legend__chip ev-legend__chip--target">{targetText ?? t(lang, "Kết luận", "Conclusion")}</span>
  </div>
);

/** Desktop: hint summary at the top of the dossier column. */
export const HintSideCard: React.FC<HintFocusProps> = ({ hint, evidence, lang, busy, onSolve, onExplain, onDismiss }) => (
  <div className="side-card only-desktop" data-hint-keep="true" role="status">
    <div className="side-card__title">
      <Lightbulb size={16} color="#ca8a04" />
      <span style={{ flex: 1 }}>{t(lang, "Gợi ý: có thể chứng minh", "Hint: provable now")}</span>
      <button
        type="button"
        className="focus-btn focus-btn--icon"
        onClick={onDismiss}
        aria-label={t(lang, "Tắt gợi ý", "Dismiss hint")}
        title={t(lang, "Tắt gợi ý (Esc)", "Dismiss hint (Esc)")}
      >
        <X size={14} />
      </button>
    </div>
    <div style={{ fontSize: "0.86rem", fontWeight: 700 }}>
      {t(lang, "Trạng thái của ", "The status of ")}
      <span style={{ color: "#15803d" }}>
        {hint.name} ({hint.coord})
      </span>
      {t(lang, " đã bị ép buộc bởi ", " is forced by ")}
      {evidence.length > 0
        ? t(lang, `${evidence.length} manh mối được ghim:`, `${evidence.length} pinned clue(s):`)
        : t(lang, "các trạng thái đã mở.", "the revealed statuses.")}
    </div>
    <div style={{ margin: "8px 0 2px" }}>
      <EvidenceLegend lang={lang} />
    </div>
    {evidence.length > 0 && (
      <ul style={{ margin: "6px 0 0", paddingLeft: "18px", fontSize: "0.8rem", lineHeight: 1.45 }}>
        {evidence.map((c) => (
          <li key={c.id}>
            <strong className="tabular">{c.source_coord}</strong> {c.description}
          </li>
        ))}
      </ul>
    )}
    <div className="side-card__actions">
      <button type="button" className="focus-btn focus-btn--primary" onClick={onSolve} disabled={busy}>
        <MapPin size={14} />
        <span>{t(lang, "Kết luận ô này", "Conclude this card")}</span>
      </button>
      <button type="button" className="focus-btn" onClick={onExplain}>
        <MessageSquareText size={14} />
        <span>{t(lang, "Giải thích", "Explain")}</span>
      </button>
    </div>
    <div style={{ marginTop: "8px", fontSize: "0.72rem", color: "var(--color-ink-muted)", lineHeight: 1.4 }}>
      {t(
        lang,
        "Thẻ manh mối có khung đỏ, thẻ kết luận có khung xanh; vạch sáng chạy theo dây từ manh mối tới kết luận. Bấm vào ghim xanh hoặc thẻ kết luận để kết luận, bấm ra ngoài hoặc Esc để tắt.",
        "Clue cards have a red frame, the conclusion a green one; light runs along the string from clue to conclusion. Click the green pin or the conclusion card to conclude, click elsewhere or press Esc to dismiss."
      )}
    </div>
  </div>
);

/** Phones: compact bar floating on the board, placed away from the target card. */
export const HintFocusBar: React.FC<HintFocusProps & { atTop: boolean }> = ({
  hint,
  evidence,
  lang,
  busy,
  onSolve,
  onExplain,
  onDismiss,
  atTop,
}) => (
  <div className={`focus-bar only-mobile ${atTop ? "focus-bar--top" : "focus-bar--bottom"}`} data-hint-keep="true" role="status">
    <Lightbulb size={15} color="#ca8a04" style={{ flexShrink: 0 }} />
    <span className="focus-bar__text">
      {hint.coord} {hint.name} · {evidence.length} {t(lang, "manh mối", "clue(s)")}
    </span>
    <button type="button" className="focus-btn focus-btn--primary" onClick={onSolve} disabled={busy}>
      <MapPin size={14} />
      <span>{t(lang, "Kết luận", "Conclude")}</span>
    </button>
    <button
      type="button"
      className="focus-btn focus-btn--icon"
      onClick={onExplain}
      aria-label={t(lang, "Giải thích", "Explain")}
    >
      <MessageSquareText size={14} />
    </button>
    <button type="button" className="focus-btn focus-btn--icon" onClick={onDismiss} aria-label={t(lang, "Tắt", "Dismiss")}>
      <X size={14} />
    </button>
  </div>
);
