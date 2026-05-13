"use client";

import React, { useState } from "react";
import { Bell, Menu, Plus } from "lucide-react";
import { UserMenu } from "./UserMenu";
import { ExportDataDropdown } from "./ExportDataDropdown";
import { NewContractModal } from "@/components/contracts/NewContractModal";

interface NavbarProps {
  onMenuToggle: () => void;
  title?: string;
  sidebarCollapsed: boolean;
}

export function Navbar({
  onMenuToggle,
  title = "Dashboard",
  sidebarCollapsed,
}: NavbarProps) {
  const [newContractOpen, setNewContractOpen] = useState(false);

  const handleExport = (key: string, label: string) => {
    console.log(`Export action selected: ${label}`);
  };

  return (
    <>
      <header
        className="fixed top-0 right-4 left-4 lg:left-[var(--sidebar-width-with-margin)] z-20 flex items-center bg-white/95 backdrop-blur-xl border border-slate-200/60 rounded-xl px-5 lg:px-6 h-20 shadow-sm transition-all duration-300 mt-4"
        style={{ 
          "--sidebar-width-with-margin": sidebarCollapsed ? "calc(112px + 16px)" : "calc(272px + 16px)"
        } as React.CSSProperties}
      >
        {/* Mobile Menu */}
        <button
          onClick={onMenuToggle}
          className="lg:hidden mr-4 p-2 rounded-lg text-slate-500 hover:bg-slate-50 hover:text-slate-700 transition-colors"
        >
          <Menu size={20} />
        </button>

        {/* Left Section */}
        <div className="flex flex-col justify-center">
          <h1 className="text-xl font-semibold text-slate-900 tracking-tight leading-none">
            {title}
          </h1>
          <p className="text-xs font-medium text-slate-500 mt-1 hidden sm:block">
            Peenya Industrial Cluster
          </p>
        </div>

        {/* Spacer */}
        <div className="flex-1" />

        {/* Right Actions */}
        <div className="flex items-center gap-3">
          <div className="hidden sm:flex items-center gap-2">
            <ExportDataDropdown onExport={handleExport} />

            <button
              type="button"
              onClick={() => setNewContractOpen(true)}
              className="h-9 px-4 rounded-lg bg-slate-900 text-white text-sm font-semibold hover:bg-slate-800 transition-all shadow-sm flex items-center gap-1.5"
            >
              <Plus size={16} />
              <span>New Contract</span>
            </button>
          </div>

          {/* Divider */}
          <div className="hidden sm:block h-6 w-px bg-slate-200 mx-1"></div>

          {/* Notification */}
          <button className="relative p-2 rounded-lg text-slate-500 hover:text-slate-900 hover:bg-slate-50 transition-all border border-transparent">
            <Bell size={18} />
            <span className="absolute top-1.5 right-1.5 w-2 h-2 bg-blue-600 rounded-full border border-white" />
          </button>

          {/* User Menu */}
          <div className="ml-2">
            <UserMenu />
          </div>
        </div>
      </header>

      <NewContractModal
        open={newContractOpen}
        onClose={() => setNewContractOpen(false)}
        onSubmit={(payload) => console.log("New contract payload:", payload)}
      />
    </>
  );
}

