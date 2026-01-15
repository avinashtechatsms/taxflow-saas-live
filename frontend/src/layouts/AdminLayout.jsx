import { Link } from "react-router-dom";
import { useAuth } from "../context/AuthContext";


export default function AdminLayout({ children }) {
  const { logout } = useAuth();

  return (
    <div style={{ display: "flex", minHeight: "100vh" }}>
      {/* Sidebar */}
      <div style={{ width: 220, background: "#1f2937", color: "#fff", padding: 20 }}>
        <h3>TaxFlow</h3>
        <nav style={{ display: "flex", flexDirection: "column", gap: 10 }}>
          <Link to="/admin/dashboard" style={{ color: "#fff" }}>Dashboard</Link>
          <Link to="/admin/staff" style={{ color: "#fff" }}>Staff</Link>
          <Link to="/admin/manager" style={{ color: "#fff" }}>Manager</Link>
          <Link to="/admin/client" style={{ color: "#fff" }}>Client</Link>
          <Link to="/admin/services" style={{ color: "#fff" }}>Services</Link>
<Link to="/admin/assign-service" style={{ color: "#fff" }}>Assign Service</Link>
<Link to="/admin/status" style={{ color: "#fff" }}>Monthly Status</Link>
<Link to="/admin/assign-staff" style={{ color: "#fff" }}>Assign Staff</Link>
        </nav>
        <button onClick={logout} style={{ marginTop: 20 }}>Logout</button>
      </div>

      {/* Main */}
      <div style={{ flex: 1, padding: 20, background: "#f9fafb" }}>
        {children}
      </div>
    </div>
  );
}
