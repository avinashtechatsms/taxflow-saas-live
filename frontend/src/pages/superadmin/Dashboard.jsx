import SuperAdminLayout from "../../layouts/SuperAdminLayout";

export default function SuperAdminDashboard() {
  return (
    <SuperAdminLayout>
      <h2>Dashboard Overview</h2>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(4, 1fr)",
          gap: 20,
          marginTop: 20,
        }}
      >
        <StatCard title="Total Tenants" value="--" />
        <StatCard title="Active Tenants" value="--" />
        <StatCard title="Suspended Tenants" value="--" />
        <StatCard title="System Users" value="--" />
      </div>
    </SuperAdminLayout>
  );
}

function StatCard({ title, value }) {
  return (
    <div
      style={{
        background: "#fff",
        padding: 20,
        borderRadius: 8,
        boxShadow: "0 2px 6px rgba(0,0,0,0.08)",
      }}
    >
      <p style={{ color: "#64748b", margin: 0 }}>{title}</p>
      <h2 style={{ marginTop: 10 }}>{value}</h2>
    </div>
  );
}
