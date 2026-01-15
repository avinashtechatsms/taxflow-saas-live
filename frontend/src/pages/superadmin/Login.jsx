import { useState } from "react";
import superadminApi from "../../api/superadminAxios";

export default function SuperAdminLogin() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const login = async (e) => {
    e.preventDefault();
    try {
      const res = await superadminApi.post(
        "/superadmin/auth/login",
        { email, password }   // ✅ body मध्ये data
      );

      localStorage.setItem("superadmin_token", res.data.access_token);
      window.location.href = "/superadmin/dashboard";
    } catch {
      setError("Invalid login");
    }
  };

  return (
    <div style={{ maxWidth: 400, margin: "100px auto" }}>
      <h2>Super Admin Login</h2>

      {error && <p style={{ color: "red" }}>{error}</p>}

      <form onSubmit={login}>
        <input
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />
        <br /><br />

        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        <br /><br />

        <button>Login</button>
      </form>
    </div>
  );
}
