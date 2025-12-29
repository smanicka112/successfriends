import { useState } from "react";
import { Outlet } from "react-router-dom";
import Sidebar from "../components/Sidebar";
import Topbar from "../components/Topbar";
export default function App() {
  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (
    <div className="h-screen text-sm flex">
      <Sidebar sidebarOpen={sidebarOpen} />

      {/* Main */}
      <main className="flex-1 px-4 py-4 overflow-y-auto flex flex-col">
        {/* Topbar */}
        <Topbar />

        {/* Content */}
        <section className="bg-white rounded-xl shadow border p-6 mt-6">
          <Outlet />
        </section>
      </main>
    </div>
  );
}
