import {
  LayoutDashboard,
  Star,
  FileText,
  Search,
  FileCheck,
  AlertTriangle,
  BarChart3,
  ClipboardList,
  CreditCard,
  Users,
  ShieldCheck,
  Banknote,
  Zap,
  Flag,
  Settings2,
  LucideIcon,
} from "lucide-react";

export interface NavItem {
  title: string;
  href: string;
  icon: LucideIcon;
  badge?: string;
}

export interface NavSection {
  section: string;
  items: NavItem[];
}

export const manufacturerNavigation: NavSection[] = [
  {
    section: "OVERVIEW",
    items: [
      {
        title: "Dashboard",
        href: "/dashboard",
        icon: LayoutDashboard,
      },
      {
        title: "Orbitt Score",
        href: "/orbit-score",
        icon: Star,
      },
    ],
  },
  {
    section: "WORK",
    items: [
      {
        title: "Quote Requests",
        href: "/quote-requests",
        icon: ClipboardList,
      },
      {
        title: "Contracts",
        href: "/contracts",
        icon: FileCheck,
      },
      {
        title: "Milestones",
        href: "/milestones",
        icon: BarChart3,
      },
    ],
  },
  {
    section: "RESOLUTION",
    items: [
      {
        title: "Disputes",
        href: "/disputes",
        icon: AlertTriangle,
      },
    ],
  },
  {
    section: "FINANCE",
    items: [
      {
        title: "Credit Access",
        href: "/credit-access",
        icon: CreditCard,
      },
    ],
  },
];

export const buyerNavigation: NavSection[] = [
  {
    section: "OVERVIEW",
    items: [
      {
        title: "Dashboard",
        href: "/buyer/dashboard",
        icon: LayoutDashboard,
      },
      {
        title: "Buyer Score",
        href: "/buyer/buyer-score",
        icon: Star,
      },
    ],
  },
  {
    section: "PROCUREMENT",
    items: [
      {
        title: "My Quote Requests",
        href: "/buyer/my-quote-requests",
        icon: FileText,
        badge: "18",
      },
      {
        title: "Vendor Discovery",
        href: "/buyer/vendor-discovery",
        icon: Search,
        badge: "7",
      },
      {
        title: "Contracts",
        href: "/buyer/contracts",
        icon: FileCheck,
        badge: "124",
      },
    ],
  },
  {
    section: "RESOLUTION",
    items: [
      {
        title: "Disputes",
        href: "/buyer/disputes",
        icon: AlertTriangle,
        badge: "3",
      },
    ],
  },
];

export const adminNavigation: NavSection[] = [
  {
    section: "OVERVIEW",
    items: [
      {
        title: "Platform Overview",
        href: "/admin/platform-overview",
        icon: LayoutDashboard,
      },
      {
        title: "User Management",
        href: "/admin/user-management",
        icon: Users,
      },
      {
        title: "KYC Verification",
        href: "/admin/kyc-verification",
        icon: ShieldCheck,
      },
    ],
  },
  {
    section: "FINANCE",
    items: [
      {
        title: "Contracts",
        href: "/admin/contracts",
        icon: FileCheck,
      },
      {
        title: "Disputes",
        href: "/admin/disputes",
        icon: AlertTriangle,
      },
      {
        title: "Credit & NBFC",
        href: "/admin/credit-nbfc",
        icon: Banknote,
        badge: "2.4k",
      },
    ],
  },
  {
    section: "SYSTEM",
    items: [
      {
        title: "Score Engine",
        href: "/admin/score-engine",
        icon: Zap,
      },
      {
        title: "Risk & Flags",
        href: "/admin/risk-flags",
        icon: Flag,
      },
      {
        title: "Settings",
        href: "/admin/settings",
        icon: Settings2,
      },
    ],
  },
];