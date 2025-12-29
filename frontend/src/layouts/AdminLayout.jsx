import { Outlet } from "react-router-dom";
import { Plus } from "lucide-react";
import GroupSidebar from "../components/GroupSidebar";

export default function AdminLayout() {
  const handleAddGroup = () => {
    // TODO: navigate to create group page or open modal
    console.log("Add new group");
  };

  return (
    <div className="h-screen flex">
      <GroupSidebar />

      <main className="flex-1 overflow-y-auto">
        {/* Admin Header */}
        <header className="flex items-center justify-between px-6 py-4 border-b bg-white">
          <h1 className="text-lg font-semibold text-gray-800">
            Admin
          </h1>

          <button
            onClick={handleAddGroup}
            className="flex items-center gap-2 bg-orange-500 hover:bg-orange-600 text-white px-4 py-2 rounded-lg shadow-sm transition"
          >
            <Plus className="w-4 h-4" />
            Add New Group
          </button>
        </header>

        {/* Page Content */}
        <div className="p-6">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
