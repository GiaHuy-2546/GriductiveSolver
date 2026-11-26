import React from "react";
import { X, ShieldCheck, AlertCircle, FileCheck, HelpCircle } from "lucide-react";

interface MenuModalProps {
  isOpen: boolean;
  onClose: () => void;
  lang: "vi" | "en";
}

export const MenuModal: React.FC<MenuModalProps> = ({ isOpen, onClose, lang }) => {
  if (!isOpen) return null;

  return (
    <div
      style={{
        position: "fixed",
        inset: 0,
        backgroundColor: "rgba(15, 23, 42, 0.6)",
        backdropFilter: "blur(4px)",
        display: "grid",
        placeItems: "center",
        zIndex: 50,
        padding: "16px",
      }}
      onClick={onClose}
    >
      <div
        style={{
          width: "100%",
          maxWidth: "480px",
          maxHeight: "85vh",
          overflowY: "auto",
          backgroundColor: "var(--color-surface)",
          border: "2px solid var(--color-line)",
          borderRadius: "var(--radius-panel)",
          boxShadow: "var(--shadow-modal)",
          padding: "24px",
          color: "var(--color-ink)",
        }}
        onClick={(e) => e.stopPropagation()}
      >
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "16px" }}>
          <h2 style={{ fontSize: "1.25rem", fontWeight: 800, display: "flex", alignItems: "center", gap: "8px" }}>
            <HelpCircle size={22} color="var(--color-accent)" />
            {lang === "vi" ? "Luật chơi Griductive" : "How to Play Griductive"}
          </h2>
          <button
            type="button"
            onClick={onClose}
            style={{
              padding: "6px",
              borderRadius: "50%",
              color: "var(--color-ink-muted)",
              display: "grid",
              placeItems: "center",
            }}
          >
            <X size={20} />
          </button>
        </div>

        {/* Section 1: Core Concept */}
        <div style={{ marginBottom: "16px", fontSize: "0.88rem", lineHeight: 1.5 }}>
          <p style={{ margin: "0 0 10px 0" }}>
            {lang === "vi"
              ? "Griductive là trò chơi suy luận logic thuần túy trên lưới 3x3. Mỗi nhân vật bí mật mang trạng thái TỘI PHẠM (Criminal) hoặc VÔ TỘI (Innocent)."
              : "Griductive is a no-guess logic deduction puzzle on a 3x3 grid. Every character is secretly a CRIMINAL or INNOCENT."}
          </p>
          <div
            style={{
              background: "var(--color-surface-raised)",
              padding: "10px 14px",
              borderRadius: "var(--radius-control)",
              borderLeft: "4px solid var(--color-accent)",
              fontWeight: 600,
            }}
          >
            {lang === "vi"
              ? "⭐ QUY TẮC CỐT LÕI: TUYỆT ĐỐI KHÔNG ĐƯỢC ĐOÁN MÒ! Mọi phán đoán chỉ được chấp nhận khi được chứng minh bằng cơ sở logic từ các manh mối đã mở."
              : "⭐ GOLDEN RULE: NEVER GUESS! A verdict is only accepted when it is strictly provable from currently revealed clues."}
          </div>
        </div>

        {/* Section 2: Verdict Rules */}
        <h3 style={{ fontSize: "0.95rem", fontWeight: 800, marginBottom: "8px" }}>
          {lang === "vi" ? "Ba loại phản hồi phán đoán:" : "Three Verdict Responses:"}
        </h3>
        <div style={{ display: "flex", flexDirection: "column", gap: "8px", marginBottom: "18px", fontSize: "0.82rem" }}>
          <div style={{ padding: "8px 10px", borderRadius: "8px", background: "var(--color-positive-bg)", border: "1px solid var(--color-positive)" }}>
            <strong style={{ color: "var(--color-positive)" }}>✓ ACCEPTED (Được chấp nhận):</strong>{" "}
            {lang === "vi"
              ? "Phán đoán đúng và đã được suy diễn logic chặt chẽ. Thẻ sẽ lật mở và hé lộ thêm manh mối mới!"
              : "The verdict is logically forced and correct. The card flips and reveals its clue!"}
          </div>

          <div style={{ padding: "8px 10px", borderRadius: "8px", background: "var(--color-surface-raised)", border: "1px solid var(--color-line)" }}>
            <strong style={{ color: "var(--color-ink-muted)" }}>⏸ NOT_PROVABLE (Chưa đủ chứng cứ):</strong>{" "}
            {lang === "vi"
              ? "Căn cứ hiện tại chưa thể khẳng định chắc chắn 100% nhân vật là Tội phạm hay Vô tội. Nước đi bị từ chối."
              : "Current evidence cannot prove this verdict yet (both statuses are still possible). Verdict rejected."}
          </div>

          <div style={{ padding: "8px 10px", borderRadius: "8px", background: "var(--color-negative-bg)", border: "1px solid var(--color-negative)" }}>
            <strong style={{ color: "var(--color-negative)" }}>✕ CONTRADICTED (Mâu thuẫn logic):</strong>{" "}
            {lang === "vi"
              ? "Phán đoán của bạn đi ngược lại với kết luận mà các manh mối đã ép buộc. Nước đi bị từ chối."
              : "The verdict contradicts the evidence (the opposite role is logically forced). Rejected."}
          </div>
        </div>

        {/* Section 3: Hint evidence board & algorithm demo */}
        <h3 style={{ fontSize: "0.95rem", fontWeight: 800, marginBottom: "8px" }}>
          {lang === "vi" ? "Gợi ý, Demo và So sánh:" : "Hint, Demo and Compare:"}
        </h3>
        <ul style={{ margin: "0 0 18px", paddingLeft: "18px", fontSize: "0.82rem", lineHeight: 1.55 }}>
          <li>
            <strong>{lang === "vi" ? "Gợi ý" : "Hint"}:</strong>{" "}
            {lang === "vi"
              ? "bàn cờ mờ đi, chỉ thẻ MANH MỐI (giấy vàng, khung đỏ) và thẻ KẾT LUẬN (khung xanh) nổi lên; các ô mà manh mối đếm tới vẫn rõ nét nhưng tối đi và có viền nét đứt. Vạch sáng chạy dọc sợi dây từ manh mối tới kết luận. Bấm vào ghim xanh hoặc thẻ kết luận để kết luận, bấm Gợi ý lần nữa để xem giải thích, bấm ra ngoài hoặc Esc để tắt."
              : "the board blurs and only the CLUE cards (yellow paper, red frame) and the CONCLUSION card (green frame) rise; cells counted by the clue stay sharp but darker, with a dashed frame. Light runs along the string from clue to conclusion. Click the green pin or the conclusion card to conclude, press Hint again for the explanation, click elsewhere or Esc to dismiss."}
          </li>
          <li>
            <strong>Demo:</strong>{" "}
            {lang === "vi"
              ? "Logic Agent tự chơi từng bước trên bàn cờ của bạn: phân loại mọi ô úp (⊨ C, ⊨ I, ?), chỉ ra truy vấn SAT bị UNSAT và tập clue tối tiểu, rồi gửi verdict. Có chế độ từng bước / theo đợt, tốc độ, tạm dừng và trace suy diễn."
              : "the Logic Agent plays your board step by step: it classifies every face-down card (⊨ C, ⊨ I, ?), shows the UNSAT query and the minimal clue set, then submits the verdict. Step / wave modes, speed, pause and a deduction trace."}
          </li>
          <li>
            <strong>{lang === "vi" ? "So sánh" : "Compare"}:</strong>{" "}
            {lang === "vi"
              ? "đo DPLL và Vương Hạo trên bản sao của màn hiện tại, lặp 1/3/5 lần và báo trung vị."
              : "benchmarks DPLL and Wang on a copy of the current puzzle, 1/3/5 runs, median reported."}
          </li>
        </ul>

        {/* Section 4: Keyboard shortcuts */}
        <h3 style={{ fontSize: "0.95rem", fontWeight: 800, marginBottom: "8px" }}>
          {lang === "vi" ? "Phím tắt hỗ trợ:" : "Keyboard Shortcuts:"}
        </h3>
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "8px", fontSize: "0.8rem", color: "var(--color-ink-muted)" }}>
          <div><kbd style={{ background: "var(--color-surface-raised)", padding: "2px 6px", borderRadius: "4px", border: "1px solid var(--color-line)" }}>C</kbd> : Phán đoán CRIMINAL</div>
          <div><kbd style={{ background: "var(--color-surface-raised)", padding: "2px 6px", borderRadius: "4px", border: "1px solid var(--color-line)" }}>I</kbd> : Phán đoán INNOCENT</div>
          <div><kbd style={{ background: "var(--color-surface-raised)", padding: "2px 6px", borderRadius: "4px", border: "1px solid var(--color-line)" }}>H</kbd> : Xin Gợi ý (Hint)</div>
          <div><kbd style={{ background: "var(--color-surface-raised)", padding: "2px 6px", borderRadius: "4px", border: "1px solid var(--color-line)" }}>Esc</kbd> : Bỏ chọn / Đóng bảng</div>
          <div><kbd style={{ background: "var(--color-surface-raised)", padding: "2px 6px", borderRadius: "4px", border: "1px solid var(--color-line)" }}>N</kbd> / <kbd style={{ background: "var(--color-surface-raised)", padding: "2px 6px", borderRadius: "4px", border: "1px solid var(--color-line)" }}>→</kbd> : {lang === "vi" ? "Demo: bước tiếp" : "Demo: next step"}</div>
          <div><kbd style={{ background: "var(--color-surface-raised)", padding: "2px 6px", borderRadius: "4px", border: "1px solid var(--color-line)" }}>P</kbd> : {lang === "vi" ? "Demo: chạy / dừng" : "Demo: play / pause"}</div>
        </div>
      </div>
    </div>
  );
};
