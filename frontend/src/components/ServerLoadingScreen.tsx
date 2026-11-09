import React, { useState, useEffect } from "react";
import { Shield, RefreshCw, AlertCircle, Server, Settings, CheckCircle2, Clock } from "lucide-react";
import { API_BASE_URL } from "../api";

interface ServerLoadingScreenProps {
  status: "checking" | "connected" | "error";
  errorMessage: string | null;
  onRetry: () => void;
  onOpenSettings: () => void;
  lang: "vi" | "en";
}

export const ServerLoadingScreen: React.FC<ServerLoadingScreenProps> = ({
  status,
  errorMessage,
  onRetry,
  onOpenSettings,
  lang,
}) => {
  const [elapsedSeconds, setElapsedSeconds] = useState(0);
  const [countdown, setCountdown] = useState(3);

  // Timer tracking how long the user has been waiting for the backend
  useEffect(() => {
    const timer = setInterval(() => {
      setElapsedSeconds((prev) => prev + 1);
    }, 1000);
    return () => clearInterval(timer);
  }, []);

  // Auto-retry countdown when an error occurs
  useEffect(() => {
    if (status !== "error") {
      setCountdown(3);
      return;
    }

    setCountdown(3);
    const interval = setInterval(() => {
      setCountdown((prev) => {
        if (prev <= 1) {
          onRetry();
          return 3;
        }
        return prev - 1;
      });
    }, 1000);

    return () => clearInterval(interval);
  }, [status, onRetry]);

  const isChecking = status === "checking";
  const isError = status === "error";
  const isConnected = status === "connected";

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        minHeight: "100vh",
        width: "100%",
        padding: "24px 16px",
        boxSizing: "border-box",
        backgroundColor: "var(--color-bg)",
        color: "var(--color-ink)",
        fontFamily: "var(--font-body)",
        textAlign: "center",
        animation: "fade-in 250ms ease-out",
      }}
    >
      <div
        style={{
          width: "100%",
          maxWidth: "460px",
          backgroundColor: "var(--color-surface)",
          border: `2px solid ${isError ? "var(--color-negative)" : "var(--color-line)"}`,
          borderRadius: "var(--radius-panel)",
          boxShadow: "var(--shadow-modal)",
          padding: "36px 24px",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: "20px",
          position: "relative",
          overflow: "hidden",
        }}
      >
        {/* Animated Top Ambient Glow */}
        <div
          style={{
            position: "absolute",
            top: 0,
            left: 0,
            right: 0,
            height: "4px",
            background: isError
              ? "var(--color-negative)"
              : isConnected
              ? "var(--color-positive)"
              : "linear-gradient(90deg, transparent, var(--color-accent), transparent)",
            backgroundSize: "200% 100%",
            animation: isChecking ? "loading-shimmer 1.5s infinite linear" : "none",
          }}
        />

        {/* Central Emblem with Radar Pulse Animation */}
        <div style={{ position: "relative", margin: "8px 0" }}>
          {isChecking && (
            <div
              style={{
                position: "absolute",
                inset: "-12px",
                borderRadius: "32px",
                border: "2px solid var(--color-accent)",
                opacity: 0.35,
                animation: "ping 1.8s cubic-bezier(0, 0, 0.2, 1) infinite",
              }}
            />
          )}

          <div
            style={{
              width: "76px",
              height: "76px",
              borderRadius: "24px",
              backgroundColor: isError
                ? "var(--color-negative-bg)"
                : isConnected
                ? "var(--color-positive-bg)"
                : "var(--color-accent)",
              border: `2px solid ${
                isError
                  ? "var(--color-negative)"
                  : isConnected
                  ? "var(--color-positive)"
                  : "var(--color-accent-hover)"
              }`,
              color: isError
                ? "var(--color-negative)"
                : isConnected
                ? "var(--color-positive)"
                : "#ffffff",
              display: "grid",
              placeItems: "center",
              boxShadow: isChecking
                ? "0 0 20px rgba(37, 99, 235, 0.35)"
                : isError
                ? "0 0 20px rgba(239, 68, 68, 0.25)"
                : "0 0 20px rgba(34, 197, 94, 0.25)",
              transition: "all 300ms ease",
            }}
          >
            {isChecking && <Shield size={38} strokeWidth={2.2} style={{ animation: "pulse 2s infinite ease-in-out" }} />}
            {isError && <AlertCircle size={40} strokeWidth={2.2} />}
            {isConnected && <CheckCircle2 size={40} strokeWidth={2.2} />}
          </div>
        </div>

        {/* Status Heading & Description */}
        <div>
          <h2
            style={{
              fontSize: "1.35rem",
              fontWeight: 800,
              color: "var(--color-ink)",
              marginBottom: "8px",
              letterSpacing: "-0.02em",
            }}
          >
            {isChecking
              ? lang === "vi"
                ? "Đang kết nối máy chủ phá án..."
                : "Connecting to Case Server..."
              : isError
              ? lang === "vi"
                ? "Chưa kết nối được máy chủ"
                : "Cannot Reach Backend Server"
              : lang === "vi"
              ? "Máy chủ đã sẵn sàng!"
              : "Server Connected!"}
          </h2>

          <p
            style={{
              fontSize: "0.88rem",
              color: "var(--color-ink-muted)",
              lineHeight: 1.45,
              margin: 0,
            }}
          >
            {isChecking
              ? lang === "vi"
                ? "Hệ thống đang kiểm tra tín hiệu và tải dữ liệu vụ án từ máy chủ..."
                : "Verifying server heartbeat and loading initial case records..."
              : isError
              ? errorMessage ||
                (lang === "vi"
                  ? "Không nhận được phản hồi từ backend server."
                  : "No response received from the backend server.")
              : lang === "vi"
              ? "Đang mở hồ sơ vụ án..."
              : "Opening case records..."}
          </p>
        </div>

        {/* Live Elapsed Waiting Timer */}
        <div
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "6px",
            fontSize: "0.8rem",
            fontWeight: 700,
            color: "var(--color-ink-muted)",
            background: "var(--color-surface-raised)",
            padding: "4px 12px",
            borderRadius: "var(--radius-chip)",
            border: "1px solid var(--color-line)",
          }}
        >
          <Clock size={14} color="var(--color-accent)" />
          <span>
            {lang === "vi"
              ? `Thời gian chờ: ${elapsedSeconds}s`
              : `Elapsed: ${elapsedSeconds}s`}
          </span>
          {isError && (
            <span style={{ color: "var(--color-negative)", marginLeft: "4px" }}>
              • {lang === "vi" ? `Thử lại sau ${countdown}s` : `Retrying in ${countdown}s`}
            </span>
          )}
        </div>

        {/* Informational Box for Cloud Cold-Start (Render/Vercel) */}
        {elapsedSeconds >= 6 && isChecking && (
          <div
            style={{
              width: "100%",
              padding: "12px 14px",
              borderRadius: "var(--radius-control)",
              backgroundColor: "var(--color-positive-bg)",
              border: "1.5px solid var(--color-line)",
              fontSize: "0.8rem",
              lineHeight: 1.45,
              color: "var(--color-ink)",
              textAlign: "left",
              animation: "fade-in 300ms ease-out",
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: "6px", fontWeight: 800, color: "var(--color-positive)", marginBottom: "4px" }}>
              <Server size={15} />
              <span>{lang === "vi" ? "Lưu ý máy chủ Cloud (Render)" : "Cloud Cold-Start Note"}</span>
            </div>
            <span>
              {lang === "vi"
                ? "Nếu bạn đang chơi bản deploy trên Render/Vercel, máy chủ miễn phí có thể đang khởi động lại từ chế độ ngủ (mất khoảng 30–50 giây). Vui lòng đợi trong giây lát, trang sẽ tự động vào ngay khi server mở!"
                : "If playing on cloud (Render/Vercel), free server instances take 30–50s to cold-start. Please hang tight, the game will automatically open the moment it responds!"}
            </span>
          </div>
        )}

        {/* Error Troubleshooting Guide */}
        {isError && (
          <div
            style={{
              width: "100%",
              padding: "12px 14px",
              borderRadius: "var(--radius-control)",
              backgroundColor: "var(--color-negative-bg)",
              border: "1.5px solid var(--color-negative)",
              fontSize: "0.8rem",
              lineHeight: 1.45,
              color: "var(--color-ink)",
              textAlign: "left",
            }}
          >
            <strong style={{ display: "block", color: "var(--color-negative)", marginBottom: "4px" }}>
              {lang === "vi" ? "Cách khắc phục:" : "Troubleshooting:"}
            </strong>
            <ul style={{ margin: "0 0 0 16px", padding: 0 }}>
              <li>
                {lang === "vi"
                  ? "Máy cục bộ: Mở terminal chạy `python server.py` (cổng 8000)."
                  : "Localhost: Open terminal and run `python server.py` (port 8000)."}
              </li>
              <li>
                {lang === "vi"
                  ? "Bản online: Máy chủ Render đang thức giấc, trang đang tự động thử lại..."
                  : "Cloud: Render instance is waking up, auto-retrying shortly..."}
              </li>
            </ul>
          </div>
        )}

        {/* Action Buttons: Retry Now & Settings */}
        <div style={{ width: "100%", display: "flex", gap: "10px", marginTop: "4px" }}>
          <button
            type="button"
            onClick={onRetry}
            style={{
              flex: 1,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              gap: "8px",
              padding: "12px 16px",
              borderRadius: "var(--radius-control)",
              backgroundColor: isError ? "var(--color-negative)" : "var(--color-accent)",
              color: "#ffffff",
              fontWeight: 800,
              fontSize: "0.88rem",
              boxShadow: `0 3px 0 ${isError ? "#991b1b" : "var(--color-accent-hover)"}`,
              transition: "transform var(--dur-press) ease",
            }}
            onMouseDown={(e) => (e.currentTarget.style.transform = "translateY(2px)")}
            onMouseUp={(e) => (e.currentTarget.style.transform = "none")}
          >
            <RefreshCw size={16} className={isChecking ? "spin-animation" : ""} />
            <span>{isChecking ? (lang === "vi" ? "Đang thử lại..." : "Connecting...") : (lang === "vi" ? "Thử lại ngay" : "Retry Now")}</span>
          </button>

          <button
            type="button"
            onClick={onOpenSettings}
            style={{
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              padding: "12px 14px",
              borderRadius: "var(--radius-control)",
              backgroundColor: "var(--color-surface-raised)",
              color: "var(--color-ink)",
              border: "1.5px solid var(--color-line)",
              fontWeight: 700,
              fontSize: "0.85rem",
            }}
            title={lang === "vi" ? "Cài đặt & Địa chỉ máy chủ" : "Settings & Server URL"}
          >
            <Settings size={18} />
          </button>
        </div>

        {/* Server Endpoint Label */}
        <div style={{ fontSize: "0.72rem", color: "var(--color-ink-muted)" }}>
          {lang === "vi" ? "Địa chỉ máy chủ: " : "Server endpoint: "}
          <code style={{ fontFamily: "var(--font-mono)", background: "var(--color-surface-raised)", padding: "2px 6px", borderRadius: "4px" }}>
            {API_BASE_URL || "cùng nguồn (localhost / relative)"}
          </code>
        </div>
      </div>

      <style>{`
        @keyframes loading-shimmer {
          0% { background-position: -200% 0; }
          100% { background-position: 200% 0; }
        }
        @keyframes ping {
          75%, 100% {
            transform: scale(1.35);
            opacity: 0;
          }
        }
        @keyframes pulse {
          0%, 100% { transform: scale(1); }
          50% { transform: scale(1.08); }
        }
        .spin-animation {
          animation: spin 1s linear infinite;
        }
        @keyframes spin {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
      `}</style>
    </div>
  );
};
