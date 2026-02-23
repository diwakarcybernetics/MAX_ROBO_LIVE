// 🔥 Firebase Client Auth
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import {
  getAuth,
  createUserWithEmailAndPassword,
  signInWithEmailAndPassword,
  onAuthStateChanged,
  signOut
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";

// Your web app's Firebase configuration
const firebaseConfig = {
  apiKey: "AIzaSyAvlU1VNF4f3_5govdk4iL3Gaf-4agiHLU",
  authDomain: "ballr-3gkhga.firebaseapp.com",
  databaseURL: "https://ballr-3gkhga-default-rtdb.firebaseio.com",
  projectId: "ballr-3gkhga",
  storageBucket: "ballr-3gkhga.firebasestorage.app",
  messagingSenderId: "857190521967",
  appId: "1:857190521967:web:d82fd3ae1c49da9ed0819a"
};

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);

// ---------------- SIGNUP ----------------
window.signup = function () {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  createUserWithEmailAndPassword(auth, email, password)
    .then(() => {
      window.location.href = "/dashboard";
    })
    .catch(err => alert(err.message));
};

// ---------------- LOGIN ----------------
window.login = function () {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  signInWithEmailAndPassword(auth, email, password)
    .then(() => {
      window.location.href = "/dashboard";
    })
    .catch(err => alert(err.message));
};

// ---------------- LOGOUT ----------------
window.logout = function () {
  signOut(auth).then(() => {
    window.location.href = "/";
  });
};