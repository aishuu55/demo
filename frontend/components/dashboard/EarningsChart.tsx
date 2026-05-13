"use client";

import React, { useState } from "react";
import { TrendingUp } from "lucide-react";

const monthlyData = [
  { month: "Nov", value: 6200 },
  { month: "Dec", value: 8400 },
  { month: "Jan", value: 7100 },
  { month: "Feb", value: 9200 },
  { month: "Mar", value: 11400 },
  { month: "Apr", value: 10800 },
  { month: "May", value: 12600 },
];

export function EarningsChart() {
  const [hovered, setHovered] = useState<number | null>(null);
  const maxValue = Math.max(...monthlyData.map((d) => d.value));
  const total = monthlyData.reduce((a, b) => a + b.value, 0);

  return (
    <div className="bg-white rounded-xl border border-slate-200 p-5">
      <div className="flex items-start justify-between mb-4">
        <div>
          <h3 className="text-sm font-semibold text-slate-900">Earnings Overview</h3>
          <p className="text-xs text-slate-500 mt-0.5">Last 7 months</p>
        </div>
        <div className="flex items-center gap-1.5 text-xs font-medium text-emerald-600 bg-emerald-50 px-2 py-1 rounded-full">
          <TrendingUp size={11} />
          <span>+24.3%</span>
        </div>
      </div>

      <div className="mb-3">
        <p className="text-2xl font-bold text-slate-900">${(total / 1000).toFixed(1)}k</p>
        <p className="text-xs text-slate-500">Total earned this period</p>
      </div>

      {/* Bar chart */}
      <div className="flex items-end gap-2 h-28 mt-4">
        {monthlyData.map((d, i) => {
          const height = (d.value / maxValue) * 100;
          const isHovered = hovered === i;
          const isLast = i === monthlyData.length - 1;
          return (
            <div
              key={d.month}
              className="flex-1 flex flex-col items-center gap-1.5 cursor-pointer"
              onMouseEnter={() => setHovered(i)}
              onMouseLeave={() => setHovered(null)}
            >
              {isHovered && (
                <div className="absolute -translate-y-8 bg-slate-900 text-white text-[10px] font-medium px-1.5 py-0.5 rounded z-10">
                  ${(d.value / 1000).toFixed(1)}k
                </div>
              )}
              <div className="w-full relative flex justify-center">
                <div
                  className={`w-full rounded-t-md transition-all duration-200 ${
                    isLast ? "bg-blue-600" : isHovered ? "bg-blue-400" : "bg-slate-100"
                  }`}
                  style={{ height: `${height * 0.88 + 8}px` }}
                />
              </div>
              <span className={`text-[10px] font-medium ${isLast ? "text-blue-600" : "text-slate-400"}`}>
                {d.month}
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
}
