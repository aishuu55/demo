"use client";

import React, { useState } from "react";
import { Sidebar } from "./Sidebar";
import { Navbar } from "./Navbar";

interface AppShellProps {
  children: React.ReactNode;
  title?: string;
}

export function AppShell({
  children,
  title,
}: AppShellProps) {
  const [mobileOpen, setMobileOpen] = useState(false);
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);

  return (
    <div className="min-h-screen bg-[#F8FAFC] text-slate-900 font-sans selection:bg-blue-100 selection:text-blue-900">
      {/* Sidebar */}
      <Sidebar
        mobileOpen={mobileOpen}
        onClose={() => setMobileOpen(false)}
        collapsed={sidebarCollapsed}
        onToggleCollapse={() => setSidebarCollapsed(!sidebarCollapsed)}
      />

      {/* Navbar */}
      <Navbar
        onMenuToggle={() => setMobileOpen(true)}
        title={title}
        sidebarCollapsed={sidebarCollapsed}
      />

      {/* Main Content */}
      <main
        className="min-h-screen pt-[120px] pb-6 transition-all duration-300 ease-in-out pl-0 lg:pl-[var(--sidebar-width)]"
        style={{
          "--sidebar-width": sidebarCollapsed ? "112px" : "272px",
        } as React.CSSProperties}
      >
        {/* Page Container */}
        <div className="w-full h-full flex flex-col px-4 lg:px-4 lg:pr-4">
          {/* Inner Content Container */}
          <div className="bg-white rounded-xl shadow-sm border border-slate-200/60 flex-1 overflow-hidden flex flex-col">
            <div className="p-6 lg:p-8 flex-1 overflow-y-auto">
              {children}
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
