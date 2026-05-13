"use client";

import React, { useState, useRef, useEffect } from "react";
import { useRouter } from "next/navigation";
import { LogOut, User, Settings } from "lucide-react";

export function UserMenu() {
  const router = useRouter();
  const [isOpen, setIsOpen] = useState(false);
  const [userRole, setUserRole] = useState<string>("User");
  const menuRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Get user role from localStorage
    const role = localStorage.getItem("userRole");
    if (role === "buyer") {
      setUserRole("Buyer");
    } else {
      setUserRole("Manufacturer");
    }

    // Close menu when clicking outside
    function handleClickOutside(event: MouseEvent) {
      if (
        menuRef.current &&
        !menuRef.current.contains(event.target as Node)
      ) {
        setIsOpen(false);
      }
    }

    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  const handleLogout = () => {
    // Clear user data
    localStorage.removeItem("userRole");
    localStorage.removeItem("userData");
    
    // Close menu and redirect to login
    setIsOpen(false);
    router.push("/login");
  };

  return (
    <div className="relative" ref={menuRef}>
      {/* User Avatar Button */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="flex items-center justify-center w-10 h-10 rounded-lg bg-gradient-to-br from-blue-500 to-blue-600 text-white hover:from-blue-600 hover:to-blue-700 transition-all shadow-sm"
        title={`Logged in as ${userRole}`}
      >
        <User size={18} />
      </button>

      {/* Dropdown Menu */}
      {isOpen && (
        <div className="absolute right-0 mt-2 w-56 bg-white border border-slate-200 rounded-xl shadow-lg overflow-hidden z-50 animate-in fade-in slide-in-from-top-2">
          {/* Header */}
          <div className="px-4 py-3 border-b border-slate-100 bg-slate-50">
            <p className="text-xs font-semibold text-slate-500 uppercase tracking-wide">
              Account
            </p>
            <p className="text-sm font-semibold text-slate-900 mt-1">
              {userRole} Portal
            </p>
          </div>

          {/* Menu Items */}
          <div className="py-2">
            <button className="w-full px-4 py-2.5 flex items-center gap-3 text-sm text-slate-700 hover:bg-slate-50 transition-colors group">
              <Settings
                size={16}
                className="text-slate-400 group-hover:text-slate-600 transition-colors"
              />
              <span>Account Settings</span>
            </button>
          </div>

          {/* Divider */}
          <div className="h-px bg-slate-100" />

          {/* Logout Button */}
          <div className="py-2">
            <button
              onClick={handleLogout}
              className="w-full px-4 py-2.5 flex items-center gap-3 text-sm text-red-600 hover:bg-red-50 transition-colors group"
            >
              <LogOut
                size={16}
                className="text-red-500 group-hover:text-red-600 transition-colors"
              />
              <span className="font-medium">Sign Out</span>
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
