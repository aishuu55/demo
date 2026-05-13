import React from "react";
import { recentActivity } from "@/constants/dashboard";
import { DollarSign, MessageSquare, FileText, CheckCircle, AlertTriangle, ArrowUpRight } from "lucide-react";

const typeConfig = {
  payment: { icon: DollarSign, bg: "bg-emerald-50", color: "text-emerald-600" },
  quote: { icon: MessageSquare, bg: "bg-blue-50", color: "text-blue-600" },
  contract: { icon: FileText, bg: "bg-violet-50", color: "text-violet-600" },
  milestone: { icon: CheckCircle, bg: "bg-teal-50", color: "text-teal-600" },
  dispute: { icon: AlertTriangle, bg: "bg-red-50", color: "text-red-500" },
};

export function ActivityFeed() {
  return (
    <div className="bg-white rounded-xl border border-slate-200 p-5 h-full">
      <div className="flex items-center justify-between mb-4">
        <div>
          <h3 className="text-sm font-semibold text-slate-900">Recent Activity</h3>
          <p className="text-xs text-slate-500 mt-0.5">Latest updates across your workspace</p>
        </div>
        <button className="flex items-center gap-1 text-xs text-blue-600 hover:text-blue-800 font-medium transition-colors">
          View all <ArrowUpRight size={11} />
        </button>
      </div>

      <div className="space-y-0">
        {recentActivity.map((item, idx) => {
          const cfg = typeConfig[item.type];
          const Icon = cfg.icon;
          return (
            <div key={item.id} className="relative flex gap-3 py-3">
              {/* Timeline line */}
              {idx < recentActivity.length - 1 && (
                <div className="absolute left-[17px] top-10 bottom-0 w-px bg-slate-100" />
              )}

              <div className={`shrink-0 w-8 h-8 rounded-full flex items-center justify-center z-10 ${cfg.bg}`}>
                <Icon size={13} className={cfg.color} />
              </div>

              <div className="flex-1 min-w-0 pt-0.5">
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <p className="text-[13px] font-medium text-slate-800">{item.title}</p>
                    <p className="text-[12px] text-slate-500 mt-0.5 truncate">{item.description}</p>
                  </div>
                  <span className="text-[11px] text-slate-400 shrink-0 mt-0.5">{item.time}</span>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
