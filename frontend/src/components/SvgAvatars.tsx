import React from "react";

interface SvgAvatarProps {
  name: string;
  profession: string;
  size?: number;
}

export const SvgAvatar: React.FC<SvgAvatarProps> = ({ name, profession, size = 64 }) => {
  const normName = name.toLowerCase().trim();

  // Distinct background hues per character
  const getTheme = (n: string) => {
    switch (n) {
      case "alice":
        return { bg: "#3b82f6", skin: "#fed7aa", hair: "#92400e", hat: "#1d4ed8" };
      case "bob":
        return { bg: "#f97316", skin: "#fcd34d", hair: "#78350f", hat: "#ffffff" };
      case "clara":
        return { bg: "#a855f7", skin: "#fed7aa", hair: "#b45309", hat: "#854d0e" };
      case "david":
        return { bg: "#06b6d4", skin: "#fed7aa", hair: "#1f2937", hat: "#0284c7" };
      case "emma":
        return { bg: "#10b981", skin: "#fed7aa", hair: "#7c2d12", hat: "#059669" };
      case "frank":
        return { bg: "#eab308", skin: "#fed7aa", hair: "#b45309", hat: "#ca8a04" };
      case "grace":
        return { bg: "#ec4899", skin: "#fcd34d", hair: "#312e81", hat: "#be185d" };
      case "henry":
        return { bg: "#6366f1", skin: "#fed7aa", hair: "#4338ca", hat: "#4f46e5" };
      case "iris":
        return { bg: "#14b8a6", skin: "#fcd34d", hair: "#111827", hat: "#0f766e" };
      default:
        return { bg: "#64748b", skin: "#fed7aa", hair: "#334155", hat: "#475569" };
    }
  };

  const t = getTheme(normName);

  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 80 80"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      style={{ borderRadius: "50%", display: "block" }}
    >
      {/* Background circle */}
      <circle cx="40" cy="40" r="40" fill={t.bg} fillOpacity="0.2" />

      {/* Body / Shoulders */}
      <path
        d="M20 72C20 58 28 52 40 52C52 52 60 58 60 72"
        fill={t.hat}
      />

      {/* Head */}
      <circle cx="40" cy="38" r="16" fill={t.skin} />

      {/* Eyes */}
      <circle cx="34" cy="38" r="2.2" fill="#1e293b" />
      <circle cx="46" cy="38" r="2.2" fill="#1e293b" />

      {/* Smile */}
      <path
        d="M36 44C38 46.5 42 46.5 44 44"
        stroke="#1e293b"
        strokeWidth="1.8"
        strokeLinecap="round"
      />

      {/* Profession specific accessories */}
      {normName === "alice" || normName === "iris" ? (
        // Guard Police Cap & Badge
        <>
          <path d="M26 28C26 20 54 20 54 28H26Z" fill={t.hat} />
          <rect x="23" y="27" width="34" height="4" rx="2" fill="#0f172a" />
          <polygon points="40,22 42,25 45,25 43,27 44,30 40,28 36,30 37,27 35,25 38,25" fill="#facc15" />
        </>
      ) : normName === "bob" ? (
        // Chef Hat & Moustache
        <>
          <ellipse cx="40" cy="22" rx="14" ry="10" fill="#ffffff" stroke="#cbd5e1" strokeWidth="1.5" />
          <path d="M30 24C30 22 50 22 50 24V28H30V24Z" fill="#ffffff" />
          <path d="M36 41C38 40 40 42 40 42C40 42 42 40 44 41" stroke="#78350f" strokeWidth="2" strokeLinecap="round" />
        </>
      ) : normName === "clara" ? (
        // Detective Fedora Hat
        <>
          <ellipse cx="40" cy="27" rx="22" ry="5" fill="#78350f" />
          <path d="M28 26C28 17 52 17 52 26" fill="#854d0e" />
          <rect x="29" y="24" width="22" height="3" fill="#1e293b" />
        </>
      ) : normName === "david" ? (
        // Clerk Glasses & Tie
        <>
          <path d="M27 28C32 23 48 23 53 28" fill={t.hair} />
          {/* Glasses */}
          <circle cx="34" cy="38" r="4.5" stroke="#1e293b" strokeWidth="1.5" />
          <circle cx="46" cy="38" r="4.5" stroke="#1e293b" strokeWidth="1.5" />
          <line x1="38.5" y1="38" x2="41.5" y2="38" stroke="#1e293b" strokeWidth="1.5" />
          {/* Tie */}
          <polygon points="40,52 38,58 40,65 42,58" fill="#e11d48" />
        </>
      ) : normName === "emma" ? (
        // Doctor Stethoscope & Headband
        <>
          <path d="M26 28C26 22 54 22 54 28" fill={t.hair} />
          {/* Stethoscope */}
          <path d="M32 54C32 60 48 60 48 54" stroke="#0284c7" strokeWidth="2" fill="none" />
          <circle cx="40" cy="62" r="3" fill="#cbd5e1" stroke="#0284c7" strokeWidth="1.5" />
        </>
      ) : normName === "frank" ? (
        // Farmer Straw Hat & Straw
        <>
          <ellipse cx="40" cy="27" rx="22" ry="5" fill="#eab308" />
          <path d="M29 26C29 18 51 18 51 26" fill="#ca8a04" />
          <line x1="42" y1="45" x2="52" y2="48" stroke="#f59e0b" strokeWidth="1.5" strokeLinecap="round" />
        </>
      ) : normName === "grace" ? (
        // Lawyer Hair & Collar
        <>
          <path d="M25 32C25 20 55 20 55 32V42C55 42 52 46 50 36V28C50 28 30 28 30 36C28 46 25 42 25 42V32Z" fill={t.hair} />
          {/* White Lawyer Collar tabs */}
          <polygon points="37,52 38,58 40,54" fill="#ffffff" />
          <polygon points="43,52 42,58 40,54" fill="#ffffff" />
        </>
      ) : normName === "henry" ? (
        // Astronaut Space Helmet
        <>
          <circle cx="40" cy="38" r="18" stroke="#94a3b8" strokeWidth="3" fill="none" />
          <path d="M28 34C28 30 52 30 52 34V42C52 44 28 44 28 42Z" fill="#38bdf8" fillOpacity="0.4" stroke="#0ea5e9" strokeWidth="1.2" />
        </>
      ) : (
        <path d="M26 28C26 22 54 22 54 28" fill={t.hair} />
      )}
    </svg>
  );
};
