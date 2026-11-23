import React from "react";

interface SvgAvatarProps {
  name: string;
  profession: string;
  size?: number | string;
}

export const SvgAvatar: React.FC<SvgAvatarProps> = ({ name, profession, size = "100%" }) => {
  const normName = name.toLowerCase().trim();
  const normProf = profession.toLowerCase().trim();

  // Distinct color themes per character
  const getTheme = (n: string) => {
    switch (n) {
      case "an":
      case "alice": return { bg: "#3b82f6", skin: "#fed7aa", hair: "#92400e", primary: "#1d4ed8" };
      case "binh":
      case "bình":
      case "bob": return { bg: "#f97316", skin: "#fcd34d", hair: "#78350f", primary: "#ea580c" };
      case "chi":
      case "clara": return { bg: "#a855f7", skin: "#fed7aa", hair: "#b45309", primary: "#854d0e" };
      case "dung":
      case "dũng":
      case "david": return { bg: "#06b6d4", skin: "#fed7aa", hair: "#1f2937", primary: "#0284c7" };
      case "en":
      case "én":
      case "emma": return { bg: "#10b981", skin: "#fed7aa", hair: "#7c2d12", primary: "#059669" };
      case "phi":
      case "phong":
      case "frank": return { bg: "#eab308", skin: "#fed7aa", hair: "#b45309", primary: "#ca8a04" };
      case "giang":
      case "grace": return { bg: "#ec4899", skin: "#fcd34d", hair: "#312e81", primary: "#be185d" };
      case "huy":
      case "henry": return { bg: "#6366f1", skin: "#fed7aa", hair: "#4338ca", primary: "#4f46e5" };
      case "im":
      case "iris": return { bg: "#14b8a6", skin: "#fcd34d", hair: "#111827", primary: "#0f766e" };
      case "jin":
      case "jonas": return { bg: "#84cc16", skin: "#fed7aa", hair: "#713f12", primary: "#4d7c0f" };
      case "khoa":
      case "karl": return { bg: "#d97706", skin: "#fcd34d", hair: "#64748b", primary: "#b45309" };
      case "linh":
      case "leo": return { bg: "#a3e635", skin: "#fed7aa", hair: "#451a03", primary: "#65a30d" };
      case "mai":
      case "mara": return { bg: "#0d9488", skin: "#fed7aa", hair: "#0f172a", primary: "#115e59" };
      case "nam":
      case "noah": return { bg: "#38bdf8", skin: "#fed7aa", hair: "#451a03", primary: "#0284c7" };
      case "oanh":
      case "owen": return { bg: "#fb923c", skin: "#fed7aa", hair: "#1c1917", primary: "#c2410c" };
      case "phuong":
      case "phương":
      case "priya": return { bg: "#22c55e", skin: "#f59e0b", hair: "#18181b", primary: "#15803d" };
      case "quan":
      case "quân":
      case "quinn": return { bg: "#2dd4bf", skin: "#fed7aa", hair: "#7c2d12", primary: "#0f766e" };
      case "rang":
      case "rạng":
      case "roy": return { bg: "#475569", skin: "#fed7aa", hair: "#334155", primary: "#1e293b" };
      case "son":
      case "sơn":
      case "sophia": return { bg: "#34d399", skin: "#fed7aa", hair: "#94a3b8", primary: "#047857" };
      case "tuan":
      case "tuấn":
      case "tom": return { bg: "#f59e0b", skin: "#fed7aa", hair: "#292524", primary: "#b45309" };
      case "uyen":
      case "uyên":
      case "uma": return { bg: "#818cf8", skin: "#fed7aa", hair: "#0f172a", primary: "#4338ca" };
      case "viet":
      case "việt":
      case "victor": return { bg: "#64748b", skin: "#fed7aa", hair: "#cbd5e1", primary: "#334155" };
      case "win":
      case "wendy": return { bg: "#c084fc", skin: "#fed7aa", hair: "#581c87", primary: "#7e22ce" };
      case "xuan":
      case "xuân":
      case "xander": return { bg: "#64748b", skin: "#fed7aa", hair: "#0f172a", primary: "#0f172a" };
      case "yen":
      case "yến":
      case "yara": return { bg: "#fb7185", skin: "#fed7aa", hair: "#881337", primary: "#e11d48" };
      default: return { bg: "#94a3b8", skin: "#fed7aa", hair: "#334155", primary: "#475569" };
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
      <circle cx="40" cy="40" r="40" fill={t.bg} fillOpacity="0.25" />

      {/* Body / Shoulders */}
      <path
        d="M18 72C18 56 26 50 40 50C54 50 62 56 62 72"
        fill={t.primary}
      />

      {/* Head */}
      <circle cx="40" cy="36" r="16" fill={t.skin} />

      {/* Eyes */}
      <circle cx="34" cy="36" r="2.2" fill="#1e293b" />
      <circle cx="46" cy="36" r="2.2" fill="#1e293b" />

      {/* Smile */}
      <path
        d="M36 42C38 44.5 42 44.5 44 42"
        stroke="#1e293b"
        strokeWidth="1.8"
        strokeLinecap="round"
      />

      {/* Profession-specific accessories */}
      {normProf.includes("guard") ? (
        // Guard Police Cap & Golden Star
        <>
          <path d="M26 26C26 18 54 18 54 26H26Z" fill={t.primary} />
          <rect x="23" y="25" width="34" height="4" rx="2" fill="#0f172a" />
          <polygon points="40,20 42,23 45,23 43,25 44,28 40,26 36,28 37,25 35,23 38,23" fill="#facc15" />
        </>
      ) : normProf.includes("cook") ? (
        // Chef Hat
        <>
          <ellipse cx="40" cy="20" rx="14" ry="10" fill="#ffffff" stroke="#cbd5e1" strokeWidth="1.5" />
          <path d="M30 22C30 20 50 20 50 22V26H30V22Z" fill="#ffffff" />
        </>
      ) : normProf.includes("detective") ? (
        // Detective Fedora Hat
        <>
          <ellipse cx="40" cy="25" rx="22" ry="5" fill="#78350f" />
          <path d="M28 24C28 15 52 15 52 24" fill="#854d0e" />
          <rect x="29" y="22" width="22" height="3" fill="#1e293b" />
        </>
      ) : normProf.includes("doctor") ? (
        // Doctor Stethoscope & Medical Cross
        <>
          <path d="M26 26C31 20 49 20 54 26" fill={t.hair} />
          <circle cx="40" cy="20" r="4" fill="#ef4444" />
          <rect x="39" y="18" width="2" height="4" fill="#ffffff" />
          <rect x="38" y="19" width="4" height="2" fill="#ffffff" />
          <path d="M32 50C32 58 48 58 48 50" stroke="#0f172a" strokeWidth="2" strokeLinecap="round" />
          <circle cx="40" cy="58" r="2.5" fill="#94a3b8" />
        </>
      ) : normProf.includes("lawyer") ? (
        // Lawyer Suit & Tie
        <>
          <path d="M26 26C31 20 49 20 54 26" fill={t.hair} />
          <polygon points="40,50 36,58 40,68 44,58" fill="#b91c1c" />
        </>
      ) : normProf.includes("astronaut") ? (
        // Astronaut Visor Ring
        <>
          <circle cx="40" cy="36" r="19" stroke="#38bdf8" strokeWidth="3" fill="none" opacity="0.8" />
          <rect x="30" y="52" width="20" height="4" rx="2" fill="#38bdf8" />
        </>
      ) : normProf.includes("farmer") ? (
        // Farmer Straw Hat
        <>
          <ellipse cx="40" cy="24" rx="20" ry="6" fill="#fde047" stroke="#ca8a04" strokeWidth="1.5" />
          <path d="M30 24C30 16 50 16 50 24" fill="#fde047" />
        </>
      ) : (
        // Clerk Glasses
        <>
          <path d="M26 26C31 20 49 20 54 26" fill={t.hair} />
          <circle cx="34" cy="36" r="4.5" stroke="#1e293b" strokeWidth="1.5" />
          <circle cx="46" cy="36" r="4.5" stroke="#1e293b" strokeWidth="1.5" />
          <line x1="38.5" y1="36" x2="41.5" y2="36" stroke="#1e293b" strokeWidth="1.5" />
        </>
      )}
    </svg>
  );
};
