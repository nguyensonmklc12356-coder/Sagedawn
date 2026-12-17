import React, { createContext, useCallback, useContext, useEffect, useState } from "react";

export type AppLanguage = "vi" | "en";

interface LanguageContextValue {
  lang: AppLanguage;
  setLang: (next: AppLanguage) => void;
  t: (vi: string, en: string) => string;
}

const LanguageContext = createContext<LanguageContextValue>({
  lang: "vi",
  setLang: () => {},
  t: (vi) => vi,
});

function readInitialLang(): AppLanguage {
  try {
    const saved = localStorage.getItem("sagedawn_pref_lang");
    return saved === "en" ? "en" : "vi";
  } catch {
    return "vi";
  }
}

export const LanguageProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [lang, setLangState] = useState<AppLanguage>(readInitialLang);

  useEffect(() => {
    document.documentElement.lang = lang;
  }, [lang]);

  const setLang = useCallback((next: AppLanguage) => {
    setLangState(next);
    try {
      localStorage.setItem("sagedawn_pref_lang", next);
    } catch {
      // ignore storage quota
    }
  }, []);

  const t = useCallback(
    (vi: string, en: string) => (lang === "en" ? en : vi),
    [lang]
  );

  return (
    <LanguageContext.Provider value={{ lang, setLang, t }}>
      {children}
    </LanguageContext.Provider>
  );
};

export function useLanguage(): LanguageContextValue {
  return useContext(LanguageContext);
}
