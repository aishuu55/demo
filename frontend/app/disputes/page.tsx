import { AppShell } from "@/components/layout/AppShell";

const titles: Record<string, string> = {
  "orbit-score": "Orbit Score",
  "quote-requests": "Quote Requests",
  contracts: "Contracts",
  milestones: "Milestones",
  disputes: "Disputes",
  "credit-access": "Credit Access",
};

export default function Page() {
  const slug = "disputes";
  const title = titles[slug] || slug;
  return (
    <AppShell title={title}>
<<<<<<< HEAD
      <div className="flex items-center justify-center min-h-[60vh]">
        <div className="text-center">
          <div className="w-14 h-14 bg-blue-50 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <span className="text-2xl">🚀</span>
          </div>
          <h2 className="text-lg font-semibold text-slate-800">{title}</h2>
          <p className="text-sm text-slate-500 mt-1">This section is coming soon.</p>
        </div>
=======
      <div className="space-y-6">

        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-slate-900">Disputes</h1>

            <p className="text-sm text-slate-500 mt-1">
              Section 43B(h) timestamped resolution
            </p>
          </div>

          <button className="bg-[#b52d2d] hover:bg-[#9f2525] text-white px-5 py-2 rounded-full text-sm font-semibold">
            + File Dispute
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-5">

          <div className="bg-[#fff5f5] rounded-3xl border-t-4 border-red-600 p-6 shadow-sm border border-red-100">
            <p className="text-xs uppercase tracking-wide text-slate-400 font-semibold">
              OPEN
            </p>

            <h2 className="text-5xl font-bold text-red-700 mt-3">
              2
            </h2>
          </div>

          <div className="bg-[#f2fff7] rounded-3xl border-t-4 border-green-700 p-6 shadow-sm border border-green-100">
            <p className="text-xs uppercase tracking-wide text-slate-400 font-semibold">
              RESOLVED (90 DAYS)
            </p>

            <h2 className="text-5xl font-bold text-green-700 mt-3">
              8
            </h2>
          </div>

          <div className="bg-white rounded-3xl border-t-4 border-yellow-500 p-6 shadow-sm border border-yellow-100">
            <p className="text-xs uppercase tracking-wide text-slate-400 font-semibold">
              AMOUNT AT RISK
            </p>

            <h2 className="text-5xl font-bold text-slate-900 mt-3">
              ₹2.1L
            </h2>
          </div>

        </div>

        <div className="bg-white rounded-3xl overflow-hidden border border-slate-200 shadow-sm">

          <div className="grid grid-cols-5 bg-slate-50 text-xs font-semibold text-slate-500 uppercase tracking-wide px-6 py-4">
            <div>DISPUTE</div>
            <div>TYPE</div>
            <div>AMOUNT</div>
            <div>STATUS</div>
            <div>ACTION</div>
          </div>

          <div className="grid grid-cols-5 items-center px-6 py-5 border-t border-slate-100">

            <div>
              <h2 className="font-semibold text-slate-900">
                Sunrise Automotive — SA-2024
              </h2>

              <p className="text-sm text-slate-500 mt-1">
                Claim: 12% defect rate on precision pins
              </p>
            </div>

            <div>
              <span className="bg-yellow-50 text-yellow-700 text-xs px-3 py-1 rounded-full font-medium">
                Quality
              </span>
            </div>

            <div className="font-semibold text-slate-900">
              ₹87,000
            </div>

            <div>
              <span className="bg-yellow-50 text-yellow-700 text-xs px-3 py-1 rounded-full font-medium">
                • Under Review
              </span>
            </div>

            <div>
              <button className="border border-slate-300 px-4 py-2 rounded-full text-sm font-medium hover:bg-slate-50">
                Respond
              </button>
            </div>

          </div>

          <div className="grid grid-cols-5 items-center px-6 py-5 border-t border-slate-100">

            <div>
              <h2 className="font-semibold text-slate-900">
                Mahindra Tier-2 — MH-1199
              </h2>

              <p className="text-sm text-slate-500 mt-1">
                Payment withheld 43 days past due
              </p>
            </div>

            <div>
              <span className="bg-red-50 text-red-700 text-xs px-3 py-1 rounded-full font-medium">
                Payment
              </span>
            </div>

            <div className="font-semibold text-slate-900">
              ₹1,23,000
            </div>

            <div>
              <span className="bg-red-50 text-red-700 text-xs px-3 py-1 rounded-full font-medium">
                • Escalated
              </span>
            </div>

            <div>
              <button className="border border-slate-300 px-4 py-2 rounded-full text-sm font-medium hover:bg-slate-50">
                View
              </button>
            </div>

          </div>

        </div>

>>>>>>> feature/aishwarya-manufacturer-pages
      </div>
    </AppShell>
  );
}
