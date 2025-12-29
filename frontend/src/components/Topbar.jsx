import React, { useState } from 'react';
import { User, Bell, Settings, LogOut, Menu } from 'lucide-react';

export default function Topbar() {
    const [sidebarOpen, setSidebarOpen] = useState(false);

    return (
        <header className="flex justify-between items-center w-full">
            <div className="font-semibold text-gray-700">
                SuccessFriends.ai
            </div>

            <div className="flex items-center gap-2">
                <IconButton icon={<User />} />
                <IconButton icon={<Bell />} />
                <IconButton icon={<Settings />} />
                <IconButton icon={<LogOut />} title="Sign out" />

                <button
                    onClick={() => setSidebarOpen(!sidebarOpen)}
                    className="md:hidden p-2 rounded-full hover:bg-gray-200 transition"
                >
                    <Menu className="w-5 h-5 text-gray-600" />
                </button>
            </div>
        </header>
    );
}

function IconButton({ icon, title }) {
  return (
    <button
      title={title}
      className="p-2 rounded-full hover:bg-gray-200 transition"
    >
      <span className="w-5 h-5 text-gray-600">{icon}</span>
    </button>
  );
}