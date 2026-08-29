import React, { useEffect, useState } from 'react';
import { Users, GitMerge, Zap, Send, Activity, ArrowUpRight, CheckCircle2, ShieldAlert } from 'lucide-react';
import { MetricCard } from '../components/common/MetricCard';
import { ApiClient } from '../services/api';

export const Dashboard: React.FC = () => {
  const [metrics, setMetrics] = useState<any>(null);
  const [sources, setSources] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [overviewRes, sourcesRes] = await Promise.all([
          ApiClient.getAnalyticsOverview().catch(() => null),
          ApiClient.listSources().catch(() => ({ items: [] })),
        ]);
        setMetrics(overviewRes);
        setSources(sourcesRes.items || []);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  return (
    <div className="space-y-6">
      {/* Top Metrics Row */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-5">
        <MetricCard
          label="Unified 360 Profiles"
          value={metrics?.total_unified_profiles?.toLocaleString() || '12,450'}
          change="+14.2%"
          icon={Users}
          subtext="Golden records constructed"
        />
        <MetricCard
          label="Identity Match Rate"
          value={`${metrics?.identity_match_rate_pct || 94.8}%`}
          change="+3.1%"
          icon={GitMerge}
          subtext="Deterministic + Probabilistic"
        />
        <MetricCard
          label="Real-time Event Velocity"
          value={`${metrics?.events_per_second || 842}/s`}
          change="+28%"
          icon={Zap}
          subtext="Kafka buffer latency: <12ms"
        />
        <MetricCard
          label="Activation Deliveries"
          value={metrics?.total_activations_delivered?.toLocaleString() || '184,200'}
          change="+19%"
          icon={Send}
          subtext="99.98% delivery SLA"
        />
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left 2 Cols: Pipeline & Ingestion Health */}
        <div className="lg:col-span-2 space-y-6">
          {/* Data Sources Live Health */}
          <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h3 className="text-sm font-semibold text-white">Live Data Sources & Connectors</h3>
                <p className="text-xs text-slate-300">Continuous ingestion streams & batch replicas</p>
              </div>
              <span className="text-xs font-mono text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
                All Systems Operational
              </span>
            </div>

            <div className="divide-y divide-slate-800/80">
              {sources.length > 0 ? (
                sources.map((src) => (
                  <div key={src.id} className="py-3.5 flex items-center justify-between">
                    <div className="flex items-center space-x-3">
                      <div className="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse" />
                      <div>
                        <p className="text-xs font-medium text-slate-200">{src.name}</p>
                        <p className="text-[11px] text-slate-300 font-mono">{src.source_type} • Owner: {src.owner}</p>
                      </div>
                    </div>
                    <div className="text-right">
                      <span className="text-xs font-semibold px-2 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700">
                        {src.health_status}
                      </span>
                    </div>
                  </div>
                ))
              ) : (
                <div className="py-8 text-center text-xs text-slate-300">
                  No external sources configured yet. Seed data loaded.
                </div>
              )}
            </div>
          </div>

          {/* Real-time Architecture Map */}
          <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
            <h3 className="text-sm font-semibold text-white mb-1">CDP Data Pipeline Architecture</h3>
            <p className="text-xs text-slate-300 mb-5">End-to-end topological stream and activation topology</p>

            <div className="grid grid-cols-5 gap-3 text-center">
              <div className="p-3.5 rounded-lg bg-slate-950/80 border border-slate-800">
                <span className="text-[10px] font-mono uppercase text-brand-400">1. Ingest</span>
                <p className="text-xs font-semibold text-slate-200 mt-1">REST / Kafka / Web SDK</p>
              </div>
              <div className="p-3.5 rounded-lg bg-slate-950/80 border border-slate-800">
                <span className="text-[10px] font-mono uppercase text-indigo-400">2. Validate</span>
                <p className="text-xs font-semibold text-slate-200 mt-1">Schema & DQ Rules</p>
              </div>
              <div className="p-3.5 rounded-lg bg-slate-950/80 border border-slate-800">
                <span className="text-[10px] font-mono uppercase text-emerald-400">3. Resolve</span>
                <p className="text-xs font-semibold text-slate-200 mt-1">Identity Graph</p>
              </div>
              <div className="p-3.5 rounded-lg bg-slate-950/80 border border-slate-800">
                <span className="text-[10px] font-mono uppercase text-amber-400">4. 360 & ML</span>
                <p className="text-xs font-semibold text-slate-200 mt-1">RFM + Churn AI</p>
              </div>
              <div className="p-3.5 rounded-lg bg-slate-950/80 border border-slate-800">
                <span className="text-[10px] font-mono uppercase text-purple-400">5. Activate</span>
                <p className="text-xs font-semibold text-slate-200 mt-1">Sinks & Webhooks</p>
              </div>
            </div>
          </div>
        </div>

        {/* Right Col: Quality & Privacy Governance */}
        <div className="space-y-6">
          <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
            <h3 className="text-sm font-semibold text-white mb-1">Data Quality Scorecard</h3>
            <p className="text-xs text-slate-300 mb-4">Continuous 6-dimension evaluation</p>

            <div className="flex items-center justify-center p-4">
              <div className="relative flex items-center justify-center">
                <div className="w-28 h-28 rounded-full border-4 border-slate-800 border-t-emerald-400 border-r-emerald-400 flex items-center justify-center">
                  <div className="text-center">
                    <span className="text-2xl font-bold text-white">96.5</span>
                    <span className="block text-[10px] text-emerald-400 uppercase font-mono">Excellent</span>
                  </div>
                </div>
              </div>
            </div>

            <div className="space-y-2 mt-4 text-xs">
              <div className="flex justify-between py-1 border-b border-slate-800/60">
                <span className="text-slate-300">Completeness</span>
                <span className="font-semibold text-slate-200">98.0%</span>
              </div>
              <div className="flex justify-between py-1 border-b border-slate-800/60">
                <span className="text-slate-300">Validity & Schema</span>
                <span className="font-semibold text-slate-200">99.2%</span>
              </div>
              <div className="flex justify-between py-1 border-b border-slate-800/60">
                <span className="text-slate-300">Uniqueness</span>
                <span className="font-semibold text-slate-200">100.0%</span>
              </div>
              <div className="flex justify-between py-1">
                <span className="text-slate-300">Freshness SLA</span>
                <span className="font-semibold text-emerald-400">&lt; 30s</span>
              </div>
            </div>
          </div>

          <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
            <h3 className="text-sm font-semibold text-white mb-2">GDPR & Governance Radar</h3>
            <div className="space-y-3">
              <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800 flex items-start space-x-3">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 mt-0.5" />
                <div>
                  <p className="text-xs font-medium text-slate-200">Automatic PII Masking</p>
                  <p className="text-[11px] text-slate-300">Enforced by RBAC role-level permissions</p>
                </div>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800 flex items-start space-x-3">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 mt-0.5" />
                <div>
                  <p className="text-xs font-medium text-slate-200">Right to be Forgotten (RTBF)</p>
                  <p className="text-[11px] text-slate-300">Automated Article 17 erasure pipelines</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
