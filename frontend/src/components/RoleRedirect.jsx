import { useAuth } from "../context/AuthContext";

export default function RoleRedirect() {
  const { user } = useAuth();

  if (!user) return null;

  switch (user.role) {
    case "admin":
      return <h2>Admin Dashboard</h2>;
    case "manager":
      return <h2>Manager Dashboard</h2>;
    case "staff":
      return <h2>Staff Dashboard</h2>;
    case "client":
      return <h2>Client Dashboard</h2>;
    default:
      return <h2>Unauthorized</h2>;
  }
}
