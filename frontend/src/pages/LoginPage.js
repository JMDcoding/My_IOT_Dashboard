/*import { useState } from "react";
import LoginForm from "../components/LoginForm";
import DashboardPage from "./DashboardPage"; // pour la redirection après login

export default function LoginPage() {
  const [loggedIn, setLoggedIn] = useState(
    !!localStorage.getItem("token")
  );

  return loggedIn ? (
    <DashboardPage />
  ) : (
    <LoginForm onLoginSuccess={() => setLoggedIn(true)} />
  );
}*/

/*
import { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom"; // si tu utilises react-router
import LoginForm from "../components/LoginForm";

export default function LoginPage() {
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loggedIn, setLoggedIn] = useState(!!localStorage.getItem("token"));

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post("http://localhost:8000/login", {
        username: email,
        password: password,
      });
      localStorage.setItem("token", res.data.access_token);
      setLoggedIn(true);
      navigate("/dashboard");
    } catch (err) {
      console.error(err);
      alert("Identifiants invalides");
    }
  };

  return loggedIn ? (
    <DashboardPage />
  ) : (
    <LoginForm
      email={email}
      password={password}
      setEmail={setEmail}
      setPassword={setPassword}
      onSubmit={handleSubmit}
    />
  );
}
*/

import { useState } from "react";
import { useNavigate } from "react-router-dom";
import LoginForm from "../components/LoginForm";
import DashboardPage from "./DashboardPage"; // pour redirection après login

export default function LoginPage() {
  const navigate = useNavigate();
  const [loggedIn, setLoggedIn] = useState(!!localStorage.getItem("token"));

  const handleLoginSuccess = () => {
    setLoggedIn(true);
    navigate("/dashboard");
  };

  return loggedIn ? (
    <DashboardPage />
  ) : (
    <LoginForm onLoginSuccess={handleLoginSuccess} />
  );
}
