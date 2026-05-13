import React from "react";
import { quoteRequests } from "@/constants/dashboard";
import { ArrowUpRight, MoreHorizontal } from "lucide-react";

const statusConfig = {
  pending: { label: "Pending", cls: "bg-amber-50 text-amber-700 border-amber-100" },
  reviewing: { label: "Reviewing", cls: "bg-blue-50 text-blue-700 border-blue-100" },
  accepted: { label: "Accepted", cls: "bg-emerald-50 text-emerald-700 border-emerald-100" },
  rejected: { label: "Rejected", cls: "bg-red-50 text-red-600 border-red-100" },
};

export function QuoteRequestsTable() {
  return (
    <div className="bg-white rounded-xl border border-slate-200 overflow-hidden">
      <div className="flex items-center justify-between px-5 py-4 border-b border-slate-100">
        <div>
          <h3 className="text-sm font-semibold text-slate-900">Quote Requests</h3>
          <p className="text-xs text-slate-500 mt-0.5">Recent incoming requests</p>
        </div>
        <div className="flex items-center gap-2">
          <span className="bg-blue-50 text-blue-700 text-[11px] font-semibold px-2 py-0.5 rounded-full border border-blue-100">
            12 total
          </span>
          <button className="flex items-center gap-1 text-xs text-blue-600 hover:text-blue-800 font-medium transition-colors">
            Manage <ArrowUpRight size={11} />
          </button>
        </div>
      </div>

      {/* Table */}
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-slate-100">
              <th className="text-left px-5 py-2.5 text-[11px] font-semibold text-slate-400 uppercase tracking-wide">Client</th>
              <th className="text-left px-4 py-2.5 text-[11px] font-semibold text-slate-400 uppercase tracking-wide hidden sm:table-cell">Project</th>
              <th className="text-left px-4 py-2.5 text-[11px] font-semibold text-slate-400 uppercase tracking-wide">Amount</th>
              <th className="text-left px-4 py-2.5 text-[11px] font-semibold text-slate-400 uppercase tracking-wide hidden md:table-cell">Date</th>
              <th className="text-left px-4 py-2.5 text-[11px] font-semibold text-slate-400 uppercase tracking-wide">Status</th>
              <th className="px-4 py-2.5 text-[11px] font-semibold text-slate-400 uppercase tracking-wide w-8"></th>
            </tr>
          </thead>
          <tbody>
            {quoteRequests.map((quote) => {
              const status = statusConfig[quote.status];
              return (
                <tr key={quote.id} className="border-b border-slate-50 hover:bg-slate-50/60 transition-colors group">
                  <td className="px-5 py-3">
                    <div className="flex items-center gap-2.5">
                      <div
                        className="w-7 h-7 rounded-full flex items-center justify-center text-white text-[10px] font-bold shrink-0"
                        style={{ background: quote.color }}
                      >
                        {quote.initials}
                      </div>
                      <div>
                        <p className="text-[13px] font-medium text-slate-800">{quote.client}</p>
                        <p className="text-[11px] text-slate-400">{quote.id}</p>
                      </div>
                    </div>
                  </td>
                  <td className="px-4 py-3 hidden sm:table-cell">
                    <p className="text-[13px] text-slate-600 truncate max-w-[180px]">{quote.project}</p>
                  </td>
                  <td className="px-4 py-3">
                    <p className="text-[13px] font-semibold text-slate-800">{quote.amount}</p>
                  </td>
                  <td className="px-4 py-3 hidden md:table-cell">
                    <p className="text-[12px] text-slate-500">{quote.date}</p>
                  </td>
                  <td className="px-4 py-3">
                    <span className={`inline-flex items-center text-[11px] font-medium px-2 py-0.5 rounded-full border ${status.cls}`}>
                      {status.label}
                    </span>
                  </td>
                  <td className="px-4 py-3">
                    <button className="opacity-0 group-hover:opacity-100 p-1 rounded text-slate-400 hover:text-slate-600 hover:bg-slate-100 transition-all">
                      <MoreHorizontal size={14} />
                    </button>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
