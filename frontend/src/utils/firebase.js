import { initializeApp } from 'firebase/app'
import { getAuth, RecaptchaVerifier, signInWithPhoneNumber } from 'firebase/auth'

const config = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY,
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN,
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID,
}

const app = initializeApp(config)
export const auth = getAuth(app)

export const setupRecaptcha = (containerId = 'recaptcha-container') =>
  new RecaptchaVerifier(auth, containerId, { size: 'invisible' })

export const requestOtp = (phone, appVerifier) => signInWithPhoneNumber(auth, phone, appVerifier)
