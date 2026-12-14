/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      fontFamily: {
        display: ['"Plus Jakarta Sans"', "sans-serif"],
        sans: ['"Be Vietnam Pro"', "system-ui", "sans-serif"],
        mono: ['"JetBrains Mono"', "monospace"],
      },
      colors: {
        sagedawn: {
          bg: "#F8FAFC",
          card: "#FFFFFF",
          border: "#E2E8F0",
          ink: "#0F172A",
          math: "#2563EB",
          physics: "#F97316",
          chemistry: "#10B981",
        },
      },
    },
  },
  plugins: [],
};

