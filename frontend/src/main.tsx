import React, { StrictMode, Component, ErrorInfo, ReactNode } from "react";
import { createRoot } from "react-dom/client";
import "./styles/tokens.css";
import "./styles/base.css";
import "./styles/responsive.css";
import "./styles/evidence.css";
import { App } from "./App";

interface Props {
  children: ReactNode;
}

interface State {
  hasError: boolean;
  error: Error | null;
}

class ErrorBoundary extends Component<Props, State> {
  public state: State = {
    hasError: false,
    error: null,
  };

  public static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  public componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error("Griductive Uncaught Error:", error, errorInfo);
  }

  public render() {
    if (this.state.hasError) {
      return (
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            minHeight: "100vh",
            padding: "24px",
            backgroundColor: "var(--color-bg)",
            color: "var(--color-ink)",
            fontFamily: "var(--font-body)",
            textAlign: "center",
          }}
        >
          <div
            style={{
              maxWidth: "500px",
              padding: "24px",
              borderRadius: "16px",
              backgroundColor: "var(--color-surface)",
              border: "2px solid var(--color-negative)",
              boxShadow: "0 10px 30px rgba(0,0,0,0.1)",
            }}
          >
            <h2 style={{ fontSize: "1.4rem", color: "var(--color-negative)", marginBottom: "8px" }}>
              Đã xảy ra lỗi giao diện
            </h2>
            <p style={{ fontSize: "0.9rem", color: "var(--color-ink-muted)", marginBottom: "16px" }}>
              {this.state.error?.message || "Lỗi không xác định khi khởi tạo giao diện."}
            </p>
            <button
              type="button"
              onClick={() => window.location.reload()}
              style={{
                padding: "10px 20px",
                borderRadius: "8px",
                backgroundColor: "var(--color-accent)",
                color: "#ffffff",
                fontWeight: 700,
                fontSize: "0.9rem",
                cursor: "pointer",
                border: "none",
              }}
            >
              Tải lại trang (Reload)
            </button>
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <ErrorBoundary>
      <App />
    </ErrorBoundary>
  </StrictMode>,
);
