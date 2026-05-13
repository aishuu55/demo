import {
  Users,
  FileText,
  AlertTriangle,
  Landmark,
} from "lucide-react";

const stats = [
  {
    title: "Total Users",
    value: "12,482",
    icon: Users,
  },
  {
    title: "Active Contracts",
    value: "3,248",
    icon: FileText,
  },
  {
    title: "Open Disputes",
    value: "128",
    icon: AlertTriangle,
  },
  {
    title: "NBFC Partners",
    value: "14",
    icon: Landmark,
  },
];

export default function PlatformStats() {
  return (
    <div className="grid gap-5 sm:grid-cols-2 xl:grid-cols-4">
      {stats.map((stat) => {
        const Icon = stat.icon;

        return (
          <div
            key={stat.title}
            className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm"
          >
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-slate-500">
                  {stat.title}
                </p>

                <h3 className="mt-3 text-3xl font-bold text-slate-900">
                  {stat.value}
                </h3>
              </div>

              <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-slate-100">
                <Icon size={22} className="text-slate-700" />
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
}