import React from "react";
import { TrendingUp, TrendingDown, Minus, DollarSign, FileCheck, Clock, AlertCircle } from "lucide-react";
import { stats } from "@/constants/dashboard";

const icons = [DollarSign, FileCheck, Clock, AlertCircle];

export function StatsGrid() {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
      {stats.map((stat, i) => {
        const Icon = icons[i];
        const TrendIcon = stat.trend === "up" ? TrendingUp : stat.trend === "down" ? TrendingDown : Minus;
        const trendColor =
          stat.trend === "up" ? "text-emerald-600" :
          stat.trend === "down" ? "text-red-500" :
          "text-slate-400";

        return (
          <div
            key={stat.label}
            className="bg-white rounded-xl border border-slate-200 p-5 hover:shadow-md transition-shadow"
          >
            <div className="flex items-start justify-between mb-3">
              <div
                className="w-9 h-9 rounded-lg flex items-center justify-center"
                style={{ background: stat.bg }}
              >
                <Icon size={16} style={{ color: stat.color }} />
              </div>
              <div className={`flex items-center gap-1 text-xs font-medium ${trendColor}`}>
                <TrendIcon size={12} />
                <span>{stat.change}</span>
              </div>
            </div>
            <div>
              <p className="text-2xl font-bold text-slate-900 tracking-tight">{stat.value}</p>
              <p className="text-xs text-slate-500 mt-0.5">{stat.label}</p>
            </div>
          </div>
        );
      })}
    </div>
  );
}
