import { Link, useNavigate } from "react-router-dom";
import { useEffect } from "react";

export default function SuperAdminLayout({ children }) {
  const navigate = useNavigate();

  useEffect(() => {
    const token = localStorage.getItem("superadmin_token");
    if (!token) {
      navigate("/superadmin/login");
    }
  }, [navigate]);

  const logout = () => {
    localStorage.removeItem("superadmin_token");
    navigate("/superadmin/login");
  };

  return (
    <div style={{ display: "flex", minHeight: "100vh" }}>
      {/* Sidebar */}
      <aside
        style={{
          width: 260,
          background: "#0f172a",
          color: "#fff",
          padding: "20px 15px",
        }}
      >
        <h2 style={{ marginBottom: 30 }}>🚀 Super Admin</h2>

        <nav style={{ display: "flex", flexDirection: "column", gap: 14 }}>
          <SidebarLink to="/superadmin/dashboard" label="Dashboard" />
          <SidebarLink to="/superadmin/create-tenant" label="Create CA Office" />
          <SidebarLink to="/superadmin/tenants" label="Manage Tenants" />
          <SidebarLink to="/superadmin/forms" label="Form Builder" />
          <SidebarLink to="/superadmin/modules" label="Module Control" />
          <SidebarLink to="/superadmin/platform" label="Dashboard platform" />
          <SidebarLink to="/superadmin/logs" label="System Logs" />
        </nav>

        <button
          onClick={logout}
          style={{
            marginTop: 40,
            width: "100%",
            padding: 10,
            background: "#ef4444",
            border: "none",
            borderRadius: 6,
            color: "#fff",
            cursor: "pointer",
            fontSize: 14,
          }}
        >
          Logout
        </button>
      </aside>

      {/* Main Content */}
      <main
        style={{
          flex: 1,
          background: "#f8fafc",
          padding: 30,
        }}
      >
        {/* Header */}
        <header
          style={{
            marginBottom: 30,
            paddingBottom: 10,
            borderBottom: "1px solid #e5e7eb",
          }}
        >
          <h1 style={{ margin: 0 }}>Platform Control Panel</h1>
          <p style={{ margin: 0, color: "#64748b" }}>
            Manage tenants, forms, modules & security
          </p>
        </header>

        {/* Page Content */}
        {children}
      </main>
    </div>
  );
}

/* ---------- Helper Components ---------- */

function SidebarLink({ to, label }) {
  return (
    <Link
      to={to}
      style={{
        color: "#e5e7eb",
        textDecoration: "none",
        padding: "8px 10px",
        borderRadius: 6,
        fontSize: 15,
      }}
      onMouseEnter={(e) => (e.target.style.background = "#1e293b")}
      onMouseLeave={(e) => (e.target.style.background = "transparent")}
    >
      {label}
    </Link>
  );
}
