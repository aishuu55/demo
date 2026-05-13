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
  const slug = "credit-access";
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

        <div>
          <h1 className="text-3xl font-bold text-slate-900">
            Credit Access
          </h1>

          <p className="text-sm text-slate-500 mt-1">
            Your Orbit Score is collateral — unlock preferential working capital
          </p>
        </div>

        <div className="relative overflow-hidden rounded-3xl bg-gradient-to-r from-[#0c5b43] to-[#12a66b] p-8 shadow-lg">

          <div className="relative z-10 max-w-2xl">
            <h2 className="text-4xl font-bold text-white leading-tight">
              Your score saves you real money.
            </h2>

            <p className="text-white/80 mt-4 text-sm leading-7">
              An Orbit Score of 742 qualifies you for 2–4% lower interest on
              working capital loans. On a ₹50L facility, that is ₹1–2L saved
              every year — about 15× your annual subscription cost.
            </p>

            <div className="flex gap-10 mt-8 flex-wrap">

              <div>
                <h3 className="text-4xl font-bold text-white">
                  ₹1.8L
                </h3>

                <p className="text-white/70 text-sm mt-1">
                  Annual savings (est)
                </p>
              </div>

              <div>
                <h3 className="text-4xl font-bold text-white">
                  2.8%
                </h3>

                <p className="text-white/70 text-sm mt-1">
                  Rate benefit
                </p>
              </div>

              <div>
                <h3 className="text-4xl font-bold text-white">
                  3
                </h3>

                <p className="text-white/70 text-sm mt-1">
                  NBFC partners
                </p>
              </div>

            </div>
          </div>

          <div className="absolute right-10 top-1/2 -translate-y-1/2 text-[180px] font-bold text-white/5">
            ₹
          </div>

        </div>

        <div className="bg-white rounded-3xl border border-slate-200 shadow-sm p-6">

          <h2 className="text-2xl font-bold text-slate-900 mb-6">
            NBFC Partners — Score-Linked Rates
          </h2>

          <div className="space-y-4">

            <div className="flex items-center justify-between border border-slate-100 rounded-2xl p-5 hover:bg-slate-50 transition">

              <div className="flex items-center gap-4">

                <div className="w-12 h-12 rounded-2xl bg-slate-100 flex items-center justify-center text-sm font-bold text-slate-700">
                  IDF
                </div>

                <div>
                  <h3 className="font-semibold text-slate-900">
                    India Discount Finance
                  </h3>

                  <p className="text-sm text-slate-500 mt-1">
                    Working capital · Score preferred rate
                  </p>
                </div>

              </div>

              <div className="text-right">

                <h3 className="text-2xl font-bold text-[#0f7a55]">
                  11.2% p.a.
                </h3>

                <p className="text-xs text-slate-400 mt-1">
                  vs. 14% standard
                </p>
              </div>

              <button className="bg-[#c48a13] hover:bg-[#af7b12] text-white px-5 py-2 rounded-full text-sm font-semibold">
                Apply
              </button>

            </div>

            <div className="flex items-center justify-between border border-slate-100 rounded-2xl p-5 hover:bg-slate-50 transition">

              <div className="flex items-center gap-4">

                <div className="w-12 h-12 rounded-2xl bg-slate-100 flex items-center justify-center text-sm font-bold text-slate-700">
                  FS
                </div>

                <div>
                  <h3 className="font-semibold text-slate-900">
                    FintechServ Capital
                  </h3>

                  <p className="text-sm text-slate-500 mt-1">
                    Invoice discounting · Orbit-verified
                  </p>
                </div>

              </div>

              <div className="text-right">

                <h3 className="text-2xl font-bold text-[#0f7a55]">
                  12.0% p.a.
                </h3>

                <p className="text-xs text-slate-400 mt-1">
                  vs. 15.5% standard
                </p>
              </div>

              <button className="bg-[#c48a13] hover:bg-[#af7b12] text-white px-5 py-2 rounded-full text-sm font-semibold">
                Apply
              </button>

            </div>

            <div className="flex items-center justify-between border border-slate-100 rounded-2xl p-5 opacity-50">

              <div className="flex items-center gap-4">

                <div className="w-12 h-12 rounded-2xl bg-slate-100 flex items-center justify-center text-sm font-bold text-slate-700">
                  SC
                </div>

                <div>
                  <h3 className="font-semibold text-slate-900">
                    SupplyChain Credit Co.
                  </h3>

                  <p className="text-sm text-slate-500 mt-1">
                    OEM-anchored · Unlocks at score 800+
                  </p>
                </div>

              </div>

              <div className="text-right">

                <h3 className="text-lg font-semibold text-slate-500">
                  58 pts away
                </h3>
              </div>

              <button className="border border-slate-300 bg-slate-100 text-slate-500 px-5 py-2 rounded-full text-sm font-semibold cursor-not-allowed">
                Locked
              </button>

            </div>

          </div>

        </div>

>>>>>>> feature/aishwarya-manufacturer-pages
      </div>
    </AppShell>
  );
}
