// LEXORYS — Authentification OAuth (Back Office)

const OAUTH_CONFIG = {
  google: {
    authUrl: "https://accounts.google.com/o/oauth2/v2/auth",
    clientId: "YOUR_GOOGLE_CLIENT_ID",
    scope: "openid email profile",
    redirectUri: window.location.origin + "/admin/callback.html"
  },
  github: {
    authUrl: "https://github.com/login/oauth/authorize",
    clientId: "YOUR_GITHUB_CLIENT_ID",
    scope: "user:email",
    redirectUri: window.location.origin + "/admin/callback.html"
  }
};

function startOAuth(provider) {
  const cfg = OAUTH_CONFIG[provider];
  if (!cfg) return;

  const params = new URLSearchParams({
    client_id: cfg.clientId,
    redirect_uri: cfg.redirectUri,
    response_type: "code",
    scope: cfg.scope,
    state: crypto.randomUUID()
  });

  sessionStorage.setItem("oauth_state", params.get("state"));
  sessionStorage.setItem("oauth_provider", provider);

  window.location.href = `${cfg.authUrl}?${params}`;
}

function handleOAuthCallback() {
  const params = new URLSearchParams(window.location.search);
  const code = params.get("code");
  const state = params.get("state");
  const savedState = sessionStorage.getItem("oauth_state");

  if (!code || state !== savedState) {
    console.error("OAuth state mismatch or missing code");
    return;
  }

  console.log("Code reçu, à échanger côté serveur :", code);
}

window.LEXORYS_OAUTH = { startOAuth, handleOAuthCallback };
