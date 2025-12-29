import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import UserLayout from "./layouts/UserLayout";
import AdminLayout from "./layouts/AdminLayout";

import Guide from "./pages/app/Guide";
import Journey from "./pages/app/Journey";
import Reminders from "./pages/app/Reminders";

import Groups from "./pages/admin/Groups";
import General from "./pages/admin/Group/General";
import Safety from "./pages/admin/Group/Safety";
import AdminJourney from "./pages/admin/Group/Journey";
import AdminReminders from "./pages/admin/Group/Reminders";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Root default */}
        <Route path="/" element={<Navigate to="/app/guide" replace />} />
        {/* End-user app */}
        <Route path="/app" element={<UserLayout />}>
          <Route index element={<Navigate to="guide" />} />
          <Route path="guide" element={<Guide />} />
          <Route path="journey" element={<Journey />} />
          <Route path="reminders" element={<Reminders />} />
        </Route>

        {/* Admin app */}
        <Route path="/admin" element={<AdminLayout />}>
          <Route index element={<Groups />} />
          <Route path="groups/:groupId/general" element={<General />} />
          <Route path="groups/:groupId/safety" element={<Safety />} />
          <Route path="groups/:groupId/journey" element={<AdminJourney />} />
          <Route path="groups/:groupId/reminders" element={<AdminReminders />} />
        </Route>

      </Routes>
    </BrowserRouter>
  );
}
