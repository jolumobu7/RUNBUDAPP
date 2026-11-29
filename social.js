// Sign in with Google (and Apple, once its web setup is done) for myrunbud.com.
// Used by account.html, hub.html and delete-account.html. Same Firebase
// accounts as the app: a Google or Apple account with the same email as an
// existing RunBud account signs into that account.
import { GoogleAuthProvider, OAuthProvider, getAdditionalUserInfo, revokeAccessToken, signInWithPopup } from 'https://www.gstatic.com/firebasejs/12.19.0/firebase-auth.js';

// Apple on the web needs an Apple Services ID and key in Firebase. Until then
// the Apple button stays hidden here. Set up Nov 29, 2026 (Services ID com.myrunbud.signin).
export const APPLE_WEB_READY = true;

const G = '<svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true" focusable="false"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>';
const APPLE = '<svg width="16" height="18" viewBox="0 0 814 1000" aria-hidden="true" focusable="false"><path fill="currentColor" d="M788 341c-6 4-108 62-108 190 0 148 130 200 134 202-1 3-21 72-69 142-43 62-88 124-156 124s-86-40-165-40c-77 0-104 41-166 41s-106-58-156-128C44 790 0 672 0 560 0 380 117 285 232 285c61 0 112 40 150 40 37 0 94-42 164-42 26 0 121 2 183 92zM554 166c29-34 49-81 49-129 0-6 0-13-1-18-47 2-102 31-136 70-26 30-51 77-51 126 0 7 1 15 2 17 3 1 8 1 13 1 42 0 95-28 124-67z"/></svg>';

const MESSAGES = {
  'auth/account-exists-with-different-credential': 'There’s already a RunBud account with that email. Sign in with your email and password.',
  'auth/popup-blocked': 'Your browser blocked the sign-in window. Allow pop-ups for myrunbud.com and try again.',
  'auth/operation-not-allowed': 'That sign-in option isn’t turned on yet. Use your email instead.',
  'auth/unauthorized-domain': 'Sign-in with Google isn’t available on this address. Use www.myrunbud.com.',
  'auth/network-request-failed': 'You seem to be offline. Check your connection and try again.',
  'auth/too-many-requests': 'Too many tries. Wait a few minutes, then try again.',
};
export const socialMessage = (e) => MESSAGES[e?.code] || 'Something went wrong. Try again, or use your email.';

/** Buttons markup. `verb` is "Continue", "Sign in" or similar. */
export function socialButtonsHTML(verb = 'Continue') {
  return `<div class="social-btns">
    <button type="button" class="btn-social" data-provider="google">${G}<span>${verb} with Google</span></button>
    ${APPLE_WEB_READY ? `<button type="button" class="btn-social btn-apple" data-provider="apple">${APPLE}<span>${verb} with Apple</span></button>` : ''}
  </div>
  <p class="or-line"><span>or use your email</span></p>`;
}

const provider = (which) => {
  if (which === 'apple') {
    const p = new OAuthProvider('apple.com');
    p.addScope('email');
    p.addScope('name');
    return p;
  }
  return new GoogleAuthProvider();
};

/** Opens the provider's window. Resolves null if the person closed it. */
export async function socialSignIn(auth, which) {
  try {
    const res = await signInWithPopup(auth, provider(which));
    // Apple's access token, kept so a deleted account can revoke it (Apple requires this).
    const appleToken = which === 'apple' ? OAuthProvider.credentialFromResult(res)?.accessToken ?? null : null;
    return { user: res.user, isNew: !!getAdditionalUserInfo(res)?.isNewUser, appleToken };
  } catch (e) {
    if (e?.code === 'auth/popup-closed-by-user' || e?.code === 'auth/cancelled-popup-request') return null;
    throw e;
  }
}

/**
 * Wires every [data-provider] button inside `root`. `before()` can return a
 * message to stop (for example an unchecked age box); `after(result)` runs on success.
 */
export function wireSocial(root, auth, { before, after, error }) {
  root.querySelectorAll('[data-provider]').forEach((b) => {
    b.addEventListener('click', async () => {
      const stop = before?.();
      if (stop) return error(stop);
      const all = root.querySelectorAll('[data-provider]');
      all.forEach((x) => (x.disabled = true));
      try {
        const r = await socialSignIn(auth, b.dataset.provider);
        if (r) await after(r);
      } catch (e) {
        error(socialMessage(e));
      } finally {
        all.forEach((x) => (x.disabled = false));
      }
    });
  });
}

/** Revokes RunBud's Apple tokens before an Apple account is deleted. */
export async function revokeApple(auth, token) {
  if (token) await revokeAccessToken(auth, token).catch(() => {});
}
