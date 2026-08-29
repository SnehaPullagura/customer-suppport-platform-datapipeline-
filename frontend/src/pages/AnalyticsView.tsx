import React, { useEffect, useState } from 'react';
import { BarChart3, TrendingUp, Users, ArrowRight } from 'lucide-react';
import { ApiClient } from '../services/api';

export const AnalyticsView: React.FC = () => {
  const [funnel, setFunnel] = useState<any>(null);
  const [cohorts, setCohorts] = useState<any>(null);

  useEffect(() => {
    loadAnalytics();
  }, []);

  const loadAnalytics = async () => {
    try {
      const [funnelRes, cohortRes] = await Promise.all([
        ApiClient.getConversionFunnel(24).catch(() => null),
        ApiClient.getRetentionCohorts().catch(() => null),
      ]);
      setFunnel(funnelRes);
      setCohorts(cohortRes);
    } catch (err) {
      console.error('Failed to load analytics:', err);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center space-x-3">
        <div className="w-8 h-8 rounded-lg bg-brand-500/10 border border-brand-500/20 flex items-center justify-center text-brand-400">
          <BarChart3 className="w-4 h-4" />
        </div>
        <div>
          <h2 className="text-base font-bold text-white">Customer Analytics, Funnels & Cohort Retention</h2>
          <p className="text-xs text-slate-300 mt-0.5">Real-time conversion analysis and monthly retention cohort heatmaps</p>
        </div>
      </div>

      {/* E-Commerce Funnel */}
      <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
        <h3 className="text-sm font-bold text-white mb-1">E-Commerce Core Conversion Funnel</h3>
        <p className="text-xs text-slate-300 mb-6">Drop-off velocity across 5 core checkout stages (Last 24 Hours)</p>

        <div className="space-y-4">
          {funnel?.steps?.map((step: any, idx: number) => (
            <div key={idx} className="space-y-1">
              <div className="flex justify-between text-xs font-semibold">
                <span className="text-slate-200 capitalize">{step.step_name.replace('_', ' ')}</span>
                <span className="text-slate-300 font-mono">
                  {step.unique_users_count?.toLocaleString()} users ({step.conversion_rate_from_first}% of total)
                </span>
              </div>
              <div className="w-full h-3 bg-slate-950 rounded-full overflow-hidden border border-slate-800">
                <div
                  className="h-full bg-gradient-to-r from-brand-600 to-indigo-500 rounded-full transition-all duration-500"
                  style={{ width: `${Math.max(8, step.conversion_rate_from_first || 100 / (idx + 1))}%` }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Retention Cohort Heatmap Mock Display */}
      <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
        <h3 className="text-sm font-bold text-white mb-1">Monthly Retention Cohort Matrix</h3>
        <p className="text-xs text-slate-300 mb-4">Percentage of customers returning in subsequent months</p>

        <div className="overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead>
              <tr className="border-b border-slate-800 text-slate-300 font-mono">
                <th className="py-2.5 px-3">Cohort</th>
                <th className="py-2.5 px-3">Size</th>
                <th className="py-2.5 px-3">Month 0</th>
                <th className="py-2.5 px-3">Month 1</th>
                <th className="py-2.5 px-3">Month 2</th>
                <th className="py-2.5 px-3">Month 3</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60 font-mono">
              <tr>
                <td className="py-2.5 px-3 text-slate-200 font-bold">2026-05</td>
                <td className="py-2.5 px-3 text-slate-300">1,240</td>
                <td className="py-2.5 px-3 text-emerald-400 font-bold bg-emerald-500/20">100.0%</td>
                <td className="py-2.5 px-3 text-emerald-400 bg-emerald-500/15">42.5%</td>
                <td className="py-2.5 px-3 text-emerald-400 bg-emerald-500/10">34.2%</td>
                <td className="py-2.5 px-3 text-emerald-400 bg-emerald-500/10">28.1%</td>
              </tr>
              <tr>
                <td className="py-2.5 px-3 text-slate-200 font-bold">2026-06</td>
                <td className="py-2.5 px-3 text-slate-300">1,580</td>
                <td className="py-2.5 px-3 text-emerald-400 font-bold bg-emerald-500/20">100.0%</td>
                <td className="py-2.5 px-3 text-emerald-400 bg-emerald-500/15">45.1%</td>
                <td className="py-2.5 px-3 text-emerald-400 bg-emerald-500/10">36.8%</td>
                <td className="py-2.5 px-3 text-slate-400">-</td>
              </tr>
              <tr>
                <td className="py-2.5 px-3 text-slate-200 font-bold">2026-07</td>
                <td className="py-2.5 px-3 text-slate-300">2,100</td>
                <td className="py-2.5 px-3 text-emerald-400 font-bold bg-emerald-500/20">100.0%</td>
                <td className="py-2.5 px-3 text-emerald-400 bg-emerald-500/15">48.2%</td>
                <td className="py-2.5 px-3 text-slate-400">-</td>
                <td className="py-2.5 px-3 text-slate-400">-</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
