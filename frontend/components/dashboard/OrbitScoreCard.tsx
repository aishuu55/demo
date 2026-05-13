import React from "react";
import { Sparkles, ArrowUpRight, TrendingUp } from "lucide-react";

export function OrbitScoreCard() {
  const score = 742;
  const maxScore = 1000;
  const percentage = (score / maxScore) * 100;
  const circumference = 2 * Math.PI * 52;
  const strokeDash = (percentage / 100) * circumference;

  const factors = [
    { label: "Payment History", value: 98, color: "#10b981" },
    { label: "Contract Completion", value: 91, color: "#2563eb" },
    { label: "Response Rate", value: 87, color: "#7c3aed" },
    { label: "Dispute Rate", value: 94, color: "#f59e0b" },
  ];

  return (
    <div className="bg-white rounded-xl border border-slate-200 p-5">
      <div className="flex items-start justify-between mb-4">
        <div>
          <h3 className="text-sm font-semibold text-slate-900">Orbit Score</h3>
          <p className="text-xs text-slate-500 mt-0.5">Your trust & reliability index</p>
        </div>
        <span className="flex items-center gap-1 text-xs text-emerald-600 font-medium bg-emerald-50 px-2 py-1 rounded-full">
          <TrendingUp size={11} />
          +18 pts
        </span>
      </div>

      <div className="flex items-center gap-6">
        {/* Donut */}
        <div className="relative shrink-0">
          <svg width="120" height="120" className="-rotate-90">
            <circle cx="60" cy="60" r="52" fill="none" stroke="#f1f5f9" strokeWidth="10" />
            <circle
              cx="60" cy="60" r="52"
              fill="none"
              stroke="#2563eb"
              strokeWidth="10"
              strokeLinecap="round"
              strokeDasharray={`${strokeDash} ${circumference}`}
              className="transition-all duration-1000"
            />
          </svg>
          <div className="absolute inset-0 flex flex-col items-center justify-center">
            <span className="text-2xl font-bold text-slate-900">{score}</span>
            <span className="text-[10px] text-slate-400">/ {maxScore}</span>
          </div>
        </div>

        {/* Factors */}
        <div className="flex-1 space-y-2.5">
          {factors.map((f) => (
            <div key={f.label}>
              <div className="flex justify-between text-[11px] mb-1">
                <span className="text-slate-500">{f.label}</span>
                <span className="font-semibold text-slate-700">{f.value}%</span>
              </div>
              <div className="h-1.5 bg-slate-100 rounded-full overflow-hidden">
                <div
                  className="h-full rounded-full transition-all duration-700"
                  style={{ width: `${f.value}%`, background: f.color }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className="mt-4 pt-4 border-t border-slate-100 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="w-5 h-5 rounded-full bg-blue-50 flex items-center justify-center">
            <Sparkles size={10} className="text-blue-600" />
          </div>
          <span className="text-xs text-slate-500">Excellent — top 8% of freelancers</span>
        </div>
        <button className="flex items-center gap-1 text-xs text-blue-600 hover:text-blue-800 font-medium transition-colors">
          Details <ArrowUpRight size={11} />
        </button>
      </div>
    </div>
  );
}
