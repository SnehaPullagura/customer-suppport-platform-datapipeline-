import React from 'react';
import {
  LayoutDashboard,
  Users,
  GitMerge,
  Database,
  Workflow,
  PieChart,
  Send,
  ShieldCheck,
  FileCheck,
  BarChart3,
  LogOut,
} from 'lucide-react';
import { useAuth } from '../../context/AuthContext';

interface SidebarProps {
  currentTab: string;
  setCurrentTab: (tab: string) => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ currentTab, setCurrentTab }) => {
  const { user, logout } = useAuth();

  const navItems = [
    { id: 'dashboard', label: 'Platform Overview', icon: LayoutDashboard },
    { id: 'customer360', label: 'Customer 360', icon: Users },
    { id: 'identity-graph', label: 'Identity Graph', icon: GitMerge },
    { id: 'sources', label: 'Data Sources & Connectors', icon: Database },
    { id: 'pipelines', label: 'Pipeline DAGs', icon: Workflow },
    { id: 'segments', label: 'Segmentation Engine', icon: PieChart },
    { id: 'activation', label: 'Activation & Audiences', icon: Send },
    { id: 'quality', label: 'Data Quality & Profiler', icon: FileCheck },
    { id: 'governance', label: 'Governance & Privacy', icon: ShieldCheck },
    { id: 'analytics', label: 'Cohorts & Funnels', icon: BarChart3 },
  ];

  return (
    <aside className="w-64 bg-slate-900 border-r border-slate-800 flex flex-col h-screen select-none">
      {/* Brand Header */}
      <div className="h-16 px-6 flex items-center border-b border-slate-800 space-x-3">
        <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-brand-600 to-indigo-500 flex items-center justify-center shadow-lg shadow-brand-500/20">
          <GitMerge className="w-5 h-5 text-white" />
        </div>
        <div>
          <h1 className="font-bold text-sm text-slate-100 tracking-tight">Enterprise CDP</h1>
          <span className="text-[10px] uppercase font-mono px-1.5 py-0.5 rounded bg-brand-500/10 text-brand-400 border border-brand-500/20">
            v1.0.0 Pro
          </span>
        </div>
      </div>

      {/* Navigation Links */}
      <nav className="flex-1 px-3 py-4 space-y-1 overflow-y-auto">
        <div className="px-3 pb-2 text-[11px] font-semibold uppercase tracking-wider text-slate-300">
          Modules
        </div>
        {navItems.map((item) => {
          const Icon = item.icon;
          const isActive = currentTab === item.id;
          return (
            <button
              key={item.id}
              onClick={() => setCurrentTab(item.id)}
              className={`w-full flex items-center space-x-3 px-3 py-2 rounded-lg text-xs font-medium transition-colors ${
                isActive
                  ? 'bg-brand-600/20 text-brand-400 border border-brand-500/30'
                  : 'text-slate-200 hover:text-white hover:bg-slate-800/60'
              }`}
            >
              <Icon className={`w-4 h-4 ${isActive ? 'text-brand-400' : 'text-slate-200'}`} />
              <span>{item.label}</span>
            </button>
          );
        })}
      </nav>

      {/* User Info & Logout Footer */}
      <div className="p-3 border-t border-slate-800 bg-slate-900/50">
        <div className="flex items-center justify-between px-2 py-1.5 rounded-lg bg-slate-950/60 border border-slate-800/60">
          <div className="truncate mr-2">
            <p className="text-xs font-medium text-slate-200 truncate">{user?.full_name || 'Admin User'}</p>
            <p className="text-[10px] text-slate-300 font-mono truncate">{user?.role || 'PLATFORM_ADMIN'}</p>
          </div>
          <button
            onClick={logout}
            title="Sign out"
            className="p-1.5 rounded text-slate-300 hover:text-red-400 hover:bg-red-500/10 transition-colors"
          >
            <LogOut className="w-4 h-4" />
          </button>
        </div>
      </div>
    </aside>
  );
};
