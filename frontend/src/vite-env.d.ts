/// <reference types="vite/client" />

interface ImportMetaEnv {
  readonly VITE_API_URL: string
  // אפשר להוסיף פה עוד משתני סביבה אם יהיו
}

interface ImportMeta {
  readonly env: ImportMetaEnv
}
