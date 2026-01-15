import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import Login from "./auth/Login";
import { AuthProvider, useAuth } from "./context/AuthContext";

import AdminDashboard from "./pages/admin/Dashboard";
import Staff from "./pages/admin/Staff";
import Manager from "./pages/admin/Manager";
import Client from "./pages/admin/Client";
import Services from "./pages/admin/Services";
import ServiceAssign from "./pages/admin/ServiceAssign";
import StatusTable from "./pages/admin/StatusTable";
import StaffAssign from "./pages/admin/StaffAssign";
import UploadPage from "./pages/staff/Upload";
import SubmitApproval from "./pages/staff/SubmitApproval";
import ManagerApprove from "./pages/manager/Approve";
import FinalComplete from "./pages/admin/FinalComplete";
import ExternalCA from "./pages/admin/ExternalCA";
import Notifications from "./pages/admin/Notifications";
import ClientDashboard from "./pages/client/ClientDashboard";
import SuperAdminLogin from "./pages/superadmin/Login";
import SuperAdminDashboard from "./pages/superadmin/Dashboard";
import CreateTenant from "./pages/superadmin/CreateTenant";
import ModuleToggle from "./pages/superadmin/ModuleToggle";
import PlatformDashboard from "./pages/superadmin/PlatformDashboard";
import PlatformLogs from "./pages/superadmin/PlatformLogs";
import FormBuilder from "./pages/superadmin/FormBuilder";


function PrivateRoute({ children }) {
  const { user } = useAuth();
  return user ? children : <Login />;
}

function DashboardRedirect() {
  const { user } = useAuth();

  if (!user) return <Login />;

  // role based redirect (future ready)
  if (user.role === "admin") return <Navigate to="/admin/dashboard" />;
  if (user.role === "staff") return <Navigate to="/staff/dashboard" />;
  if (user.role === "client") return <Navigate to="/client/dashboard" />;

  return <Navigate to="/" />;
}

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Login />} />

          {/* 🔑 FIX: /dashboard route */}
          <Route
            path="/dashboard"
            element={
              <PrivateRoute>
                <DashboardRedirect />
              </PrivateRoute>
            }
          />

          <Route
            path="/admin/dashboard"
            element={
              <PrivateRoute>
                <AdminDashboard />
              </PrivateRoute>
            }
          />

          <Route
            path="/admin/staff"
            element={
              <PrivateRoute>
                <Staff />
              </PrivateRoute>
            }
          />

          <Route
            path="/admin/manager"
            element={
              <PrivateRoute>
                <Manager />
              </PrivateRoute>
            }
          />

          <Route
            path="/admin/client"
            element={
              <PrivateRoute>
                <Client />
              </PrivateRoute>
            }
          />

          <Route path="/admin/services" element={<PrivateRoute><Services /></PrivateRoute>} />
<Route path="/admin/assign-service" element={<PrivateRoute><ServiceAssign /></PrivateRoute>} />
<Route path="/admin/status" element={<PrivateRoute><StatusTable /></PrivateRoute>} />
<Route path="/admin/assign-staff" element={<PrivateRoute><StaffAssign /></PrivateRoute>} />
<Route path="/staff/upload" element={<PrivateRoute><UploadPage /></PrivateRoute>} />
<Route path="/staff/submit" element={<PrivateRoute><SubmitApproval /></PrivateRoute>} />
<Route path="/manager/approve" element={<PrivateRoute><ManagerApprove /></PrivateRoute>} />
<Route path="/admin/complete" element={<PrivateRoute><FinalComplete /></PrivateRoute>} />
<Route path="/admin/external-ca" element={<PrivateRoute><ExternalCA /></PrivateRoute>} />
<Route path="/admin/notifications" element={<PrivateRoute><Notifications /></PrivateRoute>} />
<Route path="/client/dashboard" element={<PrivateRoute><ClientDashboard /></PrivateRoute>} />
<Route path="/superadmin/login" element={<SuperAdminLogin />} />
<Route path="/superadmin/dashboard" element={<SuperAdminDashboard />} />
<Route path="/superadmin/create-tenant" element={<CreateTenant />} />
<Route path="/superadmin/forms" element={<FormBuilder />} />
<Route path="/superadmin/modules" element={<ModuleToggle />} />
<Route path="/superadmin/platform" element={<PlatformDashboard />} />
<Route path="/superadmin/logs" element={<PlatformLogs />} />

        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}
