/* D3DDD site configuration. Fill these in before going live.
   Leave SUPABASE_URL / SUPABASE_ANON_KEY empty to run the client portal in DEMO mode (browser localStorage only). */
window.D3DDD_CONFIG = {
  SUPABASE_URL: "",            // e.g. "https://xxxxxxxx.supabase.co"
  SUPABASE_ANON_KEY: "",       // public anon key from Supabase > Project Settings > API
  PAYPAL: "https://paypal.me/imshoi",
  // Direct-submit enquiry form. Paste the Apps Script web-app URL (ends in /exec) here after deploying
  // backend/enquiry-apps-script/Code.gs. While it is empty, the form keeps the email-app (mailto) fallback.
  ENQUIRY_ENDPOINT: ""
  // The public studio address is not stored here. Pages assemble it in the browser from data attributes.
};

