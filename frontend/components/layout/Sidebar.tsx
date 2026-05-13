"use client";

import React, { useMemo } from "react";
import { usePathname } from "next/navigation";
import Link from "next/link";
import { ChevronLeft, ChevronRight, X } from "lucide-react";
import { manufacturerNavigation, buyerNavigation, adminNavigation, type NavSection } from "@/constants/navigation";

interface SidebarProps {
  mobileOpen: boolean;
  onClose: () => void;
  collapsed: boolean;
  onToggleCollapse: () => void;
}

export function Sidebar({
  mobileOpen,
  onClose,
  collapsed,
  onToggleCollapse,
}: SidebarProps) {
  const pathname = usePathname() ?? "";

  // Dynamically select navigation based on route
  const navigation = useMemo(() => {
    if (pathname.startsWith("/admin")) return adminNavigation;
    if (pathname.startsWith("/buyer")) return buyerNavigation;
    return manufacturerNavigation;
  }, [pathname]);

  // Check if a link is active
  const isActive = (href: string): boolean => {
    if (href === pathname) return true;
    // Check if the pathname starts with href for active section matching
    if (pathname.startsWith(href + "/")) return true;
    return false;
  };

  const sidebarWidth = collapsed ? "112px" : "272px";

  return (
    <>
      {/* Mobile Overlay */}
      {mobileOpen && (
        <div
          className="fixed inset-0 bg-black/30 z-30 lg:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar */}
      <aside
        className={`fixed left-0 top-0 h-screen bg-gradient-to-b from-slate-50 to-slate-100 border-r border-slate-200 shadow-lg transition-all duration-300 ease-in-out z-40 flex flex-col ${
          mobileOpen ? "translate-x-0" : "-translate-x-full lg:translate-x-0"
        }`}
        style={{ width: sidebarWidth }}
      >
        {/* Header */}
        <div className="flex items-center justify-between px-4 py-6 border-b border-slate-200">
          {!collapsed && (
            <div className="flex items-center gap-2 truncate">
              <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-600 to-blue-700 flex items-center justify-center flex-shrink-0">
                <span className="text-white font-bold text-sm">Ø</span>
              </div>
              <span className="font-semibold text-slate-900 text-sm truncate">Orbitt</span>
            </div>
          )}
          <button
            onClick={onToggleCollapse}
            className="hidden lg:flex p-1.5 rounded-lg text-slate-500 hover:text-slate-900 hover:bg-slate-200 transition-colors"
          >
            {collapsed ? <ChevronRight size={16} /> : <ChevronLeft size={16} />}
          </button>
          <button
            onClick={onClose}
            className="lg:hidden p-1.5 rounded-lg text-slate-500 hover:text-slate-900 hover:bg-slate-200 transition-colors"
          >
            <X size={18} />
          </button>
        </div>

        {/* Navigation */}
        <nav className="flex-1 overflow-y-auto px-3 py-4 space-y-6">
          {navigation.map((section) => (
            <div key={section.section}>
              {!collapsed && (
                <h3 className="px-3 text-xs font-semibold text-slate-500 uppercase tracking-wider mb-3">
                  {section.section}
                </h3>
              )}
              <div className="space-y-1.5">
                {section.items.map((item) => {
                  const active = isActive(item.href);
                  const Icon = item.icon;

                  return (
                    <Link key={item.href} href={item.href}>
                      <button
                        onClick={onClose}
                        className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all duration-200 ${
                          active
                            ? "bg-blue-50 text-blue-700 border border-blue-200"
                            : "text-slate-700 hover:bg-slate-100 border border-transparent"
                        }`}
                      >
                        <Icon
                          size={18}
                          className={`flex-shrink-0 transition-colors ${
                            active ? "text-blue-600" : "text-slate-400"
                          }`}
                        />
                        {!collapsed && (
                          <>
                            <span className="truncate">{item.title}</span>
                            {item.badge ? (
                              <span className="ml-auto inline-flex items-center justify-center rounded-full bg-slate-200 px-2 py-0.5 text-[11px] font-semibold text-slate-600">
                                {item.badge}
                              </span>
                            ) : null}
                          </>
                        )}
                      </button>
                    </Link>
                  );
                })}
              </div>
            </div>
          ))}
        </nav>

        {/* Footer */}
        <div className="border-t border-slate-200 px-3 py-4">
          <button className="w-full px-3 py-2 rounded-lg text-sm font-medium text-slate-700 hover:bg-slate-100 transition-colors border border-slate-200">
            {collapsed ? "?" : "Help & Support"}
          </button>
        </div>
      </aside>
    </>
  );
}