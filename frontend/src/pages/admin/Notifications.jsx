import { useEffect, useState } from "react";
import api from "../../api/axios";
import AdminLayout from "../../layouts/AdminLayout";

export default function Notifications() {
  const [list, setList] = useState([]);

  useEffect(() => {
    api.get("/notifications/list").then(res => setList(res.data));
  }, []);

  return (
    <AdminLayout>
      <h2>Notifications</h2>
      <ul>
        {list.map(n => (
          <li key={n.id}>
            [{n.channel}] {n.message}
          </li>
        ))}
      </ul>
    </AdminLayout>
  );
}
