import {
  Bot,
  Route,
  BellRing,
} from "lucide-react";

import { NavLink } from "react-router-dom";

function NavItem({ icon, label, to }) {
  return (
    <NavLink
      to={to}
      className={({ isActive }) =>
        `flex items-center gap-3 px-3 py-2 rounded-xl transition-all w-full ${
          isActive
            ? "bg-white text-orange-600 font-semibold shadow-md"
            : "text-gray-700 hover:bg-white hover:shadow-md"
        }`
      }
    >
      {({ isActive }) => (
        <>
          <div
            className={`rounded-lg p-2 shadow-sm ring-1 ${
              isActive
                ? "bg-orange-500 text-white ring-orange-300"
                : "bg-white ring-gray-200"
            }`}
          >
            {icon}
          </div>
          <span>{label}</span>
        </>
      )}
    </NavLink>
  );
}


export default function Sidebar({ sidebarOpen }) {
  return (
    <aside
      className={`${
        sidebarOpen ? "flex" : "hidden"
      } md:flex w-64 bg-[#f8f9fa] shadow-md flex-col p-4 fixed md:static h-full z-40 transition-all duration-300`}
    >
      <nav className="flex flex-col gap-2">
        <NavItem icon={<Bot className="w-4 h-4" />} label="Guide" to="/app/guide" />
        <NavItem icon={<Route className="w-4 h-4 text-gray-600" />} label="Journey" to="/app/journey" />
        <NavItem icon={<BellRing className="w-4 h-4 text-gray-600" />} label="Reminders" to="/app/reminders" />
      </nav>
    </aside>
  );
}
