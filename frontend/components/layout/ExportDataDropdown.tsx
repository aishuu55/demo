"use client";

import React, { useEffect, useRef, useState } from "react";
import { Download, FileSpreadsheet, FileText, FilePieChart } from "lucide-react";

const exportItems = [
  { key: "contracts", label: "Export Contracts CSV", icon: FileText },
  { key: "rfqs", label: "Export RFQs CSV", icon: FileSpreadsheet },
  { key: "payments", label: "Export Payments CSV", icon: FilePieChart },
  { key: "report", label: "Export Complete Report PDF", icon: Download },
] as const;

type ExportKey = (typeof exportItems)[number]["key"];

interface ExportDataDropdownProps {
  onExport: (key: ExportKey, label: string) => void;
}

export function ExportDataDropdown({ onExport }: ExportDataDropdownProps) {
  const [open, setOpen] = useState(false);
  const menuRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    function handleClickOutside(event: MouseEvent) {
      if (menuRef.current && !menuRef.current.contains(event.target as Node)) {
        setOpen(false);
      }
    }

    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  return (
    <div className="relative" ref={menuRef}>
      <button
        type="button"
        onClick={() => setOpen((current) => !current)}
        className="h-9 px-4 rounded-lg border border-slate-200 bg-white text-slate-700 text-sm font-semibold hover:bg-slate-50 transition-all shadow-sm flex items-center justify-center"
      >
        Export Data
      </button>

      {open && (
        <div className="absolute right-0 z-50 mt-2 w-72 rounded-3xl border border-slate-200 bg-white p-2 shadow-2xl">
          <div className="space-y-1">
            {exportItems.map((item) => {
              const Icon = item.icon;
              return (
                <button
                  key={item.key}
                  type="button"
                  onClick={() => {
                    onExport(item.key, item.label);
                    setOpen(false);
                  }}
                  className="flex w-full items-center gap-3 rounded-2xl px-4 py-3 text-left text-sm text-slate-700 transition hover:bg-slate-50"
                >
                  <span className="flex h-9 w-9 items-center justify-center rounded-2xl bg-slate-100 text-slate-600">
                    <Icon size={16} />
                  </span>
                  <span>{item.label}</span>
                </button>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}
