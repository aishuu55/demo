export interface NavItem {
  title: string;
  href: string;
  icon: React.ComponentType<{ size?: number; className?: string }>;
  badge?: string;
}

export interface NavSection {
  section: string;
  items: NavItem[];
}

export interface StatCard {
  label: string;
  value: string;
  change: string;
  trend: 'up' | 'down' | 'neutral';
  icon: string;
  color: string;
}

export interface Activity {
  id: string;
  type: 'contract' | 'payment' | 'dispute' | 'milestone' | 'quote';
  title: string;
  description: string;
  time: string;
  status?: string;
}

export interface QuoteRequest {
  id: string;
  client: string;
  project: string;
  amount: string;
  status: 'pending' | 'accepted' | 'rejected' | 'reviewing';
  date: string;
  avatar: string;
}
