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
  const slug = "quote-requests";
  const title = titles[slug] || slug;
  return (
<<<<<<< HEAD
    <AppShell title={title}>
      <div className="flex items-center justify-center min-h-[60vh]">
        <div className="text-center">
          <div className="w-14 h-14 bg-blue-50 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <span className="text-2xl">🚀</span>
          </div>
          <h2 className="text-lg font-semibold text-slate-800">{title}</h2>
          <p className="text-sm text-slate-500 mt-1">This section is coming soon.</p>
        </div>
      </div>
    </AppShell>
=======
   <AppShell title={title}>
  <div className="space-y-5">
    
    <div className="bg-[#e8f0ff] border border-[#bfd3ff] rounded-2xl px-5 py-4 text-sm text-[#295fa8]">
      💡 <span className="font-semibold">How it works:</span> A buyer lists
      what parts they need, how many, and by when. You review the details and
      reply with your best price and delivery date.
    </div>

    <div className="bg-[#e7f7ed] border border-[#b7e5c5] rounded-2xl px-5 py-4 text-sm text-[#24784d]">
      ⚡ Your Orbit Score <span className="font-bold">742</span> and ISO 9001
      make you a <span className="font-bold">High Match</span> on 3 of 3 open
      requests.
    </div>

    <div className="bg-white border border-slate-200 rounded-3xl p-6 shadow-sm">
      <div className="flex justify-between items-start">
        <div className="flex gap-4">
          <div className="w-12 h-12 rounded-2xl bg-[#f5f1e8] flex items-center justify-center text-xl">
            📋
          </div>

          <div>
            <h2 className="text-lg font-bold text-slate-900">
              CNC Machined Shafts — 5-Axis Tolerance
            </h2>

            <p className="text-sm text-slate-500 mt-1">
              Mahindra R&D · Qty 200 pcs · EN31 Steel · Tol ±0.02mm · Timeline
              3 weeks
            </p>

            <div className="flex gap-2 mt-3 flex-wrap">
              <span className="bg-blue-50 text-blue-700 text-xs px-3 py-1 rounded-full font-medium">
                91% match
              </span>

              <span className="bg-green-50 text-green-700 text-xs px-3 py-1 rounded-full font-medium">
                ISO 9001 req’d ✓
              </span>
            </div>
          </div>
        </div>

        <div className="text-right">
          <h2 className="text-2xl font-bold text-slate-900">₹1.8L</h2>

          <p className="text-xs text-slate-400 mb-4">est. budget</p>

          <button className="bg-[#c48a13] hover:bg-[#af7b12] text-white px-5 py-2 rounded-full text-sm font-semibold">
            Submit quote
          </button>
        </div>
      </div>

      <div className="mt-5 bg-[#f8f6f1] rounded-2xl px-5 py-4 flex gap-6 text-sm text-slate-600 flex-wrap">
        <p>
          Match score{" "}
          <span className="font-bold text-green-700">91/100</span>
        </p>

        <p>
          Capability <span className="font-bold text-green-700">High</span>
        </p>

        <p>
          RFQ clarity <span className="font-bold text-green-700">Clear</span>
        </p>

        <p>
          Respond by{" "}
          <span className="font-bold text-[#c48a13]">Apr 19</span>
        </p>
      </div>
    </div>

    <div className="bg-white border border-slate-200 rounded-3xl p-6 shadow-sm flex justify-between items-start">
      <div className="flex gap-4">
        <div className="w-12 h-12 rounded-2xl bg-[#f5f1e8] flex items-center justify-center text-xl">
          📋
        </div>

        <div>
          <h2 className="text-lg font-bold text-slate-900">
            VMC Aluminium Castings — Aerospace Grade
          </h2>

          <p className="text-sm text-slate-500 mt-1">
            Bosch India · Qty 500 · Al 6061-T6 · ±0.05mm · 4 weeks
          </p>

          <span className="inline-block mt-3 bg-yellow-50 text-yellow-700 text-xs px-3 py-1 rounded-full font-medium">
            87% match
          </span>
        </div>
      </div>

      <div className="text-right">
        <h2 className="text-2xl font-bold text-slate-900">₹3.2L</h2>

        <button className="mt-4 border border-slate-300 px-5 py-2 rounded-full text-sm font-medium">
          Quote
        </button>
      </div>
    </div>

    <div className="bg-white border border-slate-200 rounded-3xl p-6 shadow-sm flex justify-between items-start">
      <div className="flex gap-4">
        <div className="w-12 h-12 rounded-2xl bg-[#f5f1e8] flex items-center justify-center text-xl">
          📋
        </div>

        <div>
          <h2 className="text-lg font-bold text-slate-900">
            CNC Turned Components — Automotive
          </h2>

          <p className="text-sm text-slate-500 mt-1">
            ABB India · Qty 1000 · MS · ±0.1mm · 6 weeks
          </p>

          <span className="inline-block mt-3 bg-yellow-50 text-yellow-700 text-xs px-3 py-1 rounded-full font-medium">
            72% match
          </span>
        </div>
      </div>

      <div className="text-right">
        <h2 className="text-2xl font-bold text-slate-900">₹2.1L</h2>

        <button className="mt-4 border border-slate-300 px-5 py-2 rounded-full text-sm font-medium">
          View
        </button>
      </div>
    </div>

  </div>
</AppShell>
>>>>>>> feature/aishwarya-manufacturer-pages
  );
}
