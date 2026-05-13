export default function OverviewCharts() {
  return (
    <div className="grid gap-6 lg:grid-cols-2">
      {/* Left Chart */}
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-lg font-semibold text-slate-900">
              Platform Activity
            </h3>

            <p className="mt-1 text-sm text-slate-500">
              Monthly onboarding and contract activity
            </p>
          </div>
        </div>

        <div className="mt-10 flex h-72 items-end gap-4">
          {[40, 70, 55, 90, 60, 80, 100].map((height, index) => (
            <div
              key={index}
              className="flex-1 rounded-t-xl bg-slate-900"
              style={{ height: `${height}%` }}
            />
          ))}
        </div>
      </div>

      {/* Right Chart */}
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div>
          <h3 className="text-lg font-semibold text-slate-900">
            Risk Monitoring
          </h3>

          <p className="mt-1 text-sm text-slate-500">
            Fraud flags and dispute analytics
          </p>
        </div>

        <div className="mt-10 space-y-5">
          <div>
            <div className="flex items-center justify-between text-sm">
              <span className="font-medium text-slate-600">
                High Risk
              </span>

              <span className="font-semibold text-red-500">
                18%
              </span>
            </div>

            <div className="mt-2 h-3 rounded-full bg-slate-100">
              <div className="h-3 w-[18%] rounded-full bg-red-500" />
            </div>
          </div>

          <div>
            <div className="flex items-center justify-between text-sm">
              <span className="font-medium text-slate-600">
                Medium Risk
              </span>

              <span className="font-semibold text-yellow-500">
                42%
              </span>
            </div>

            <div className="mt-2 h-3 rounded-full bg-slate-100">
              <div className="h-3 w-[42%] rounded-full bg-yellow-500" />
            </div>
          </div>

          <div>
            <div className="flex items-center justify-between text-sm">
              <span className="font-medium text-slate-600">
                Low Risk
              </span>

              <span className="font-semibold text-emerald-500">
                76%
              </span>
            </div>

            <div className="mt-2 h-3 rounded-full bg-slate-100">
              <div className="h-3 w-[76%] rounded-full bg-emerald-500" />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}