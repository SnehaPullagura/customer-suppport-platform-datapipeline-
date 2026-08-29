import React, { useEffect, useState } from 'react';
import { GitMerge, Layers, Cpu, ShieldCheck, ArrowRight } from 'lucide-react';
import { ApiClient } from '../services/api';

export const IdentityGraphView: React.FC = () => {
  const [graphData, setGraphData] = useState<any>(null);
  const [customerId, setCustomerId] = useState('cust_100001');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadGraph(customerId);
  }, []);

  const loadGraph = async (id: string) => {
    setLoading(true);
    try {
      const res = await ApiClient.getIdentityGraph(id);
      setGraphData(res);
    } catch (err) {
      console.error('Failed to load identity graph:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Header Info */}
      <div className="p-6 rounded-xl bg-slate-900 border border-slate-800 flex items-center justify-between">
        <div>
          <h2 className="text-base font-bold text-white flex items-center space-x-2">
            <GitMerge className="w-5 h-5 text-brand-400" />
            <span>Interactive Identity Resolution Graph</span>
          </h2>
          <p className="text-xs text-slate-300 mt-1">
            Visualizing deterministic exact links and probabilistic bridge connections across multi-channel identifiers
          </p>
        </div>

        <div className="flex items-center space-x-3">
          <input
            type="text"
            value={customerId}
            onChange={(e) => setCustomerId(e.target.value)}
            className="bg-slate-950 border border-slate-800 rounded-lg px-3 py-1.5 text-xs text-slate-200 font-mono focus:outline-none focus:border-brand-500"
            placeholder="Enter customer ID..."
          />
          <button
            onClick={() => loadGraph(customerId)}
            className="px-3.5 py-1.5 bg-brand-600 hover:bg-brand-500 text-white rounded-lg text-xs font-semibold transition-colors"
          >
            Inspect Graph
          </button>
        </div>
      </div>

      {/* Visual Canvas Area */}
      <div className="p-8 rounded-xl bg-slate-950 border border-slate-800 min-h-[420px] flex flex-col items-center justify-center relative overflow-hidden">
        {/* Background Grid Accent */}
        <div className="absolute inset-0 bg-[linear-gradient(to_right,#1e293b15_1px,transparent_1px),linear-gradient(to_bottom,#1e293b15_1px,transparent_1px)] bg-[size:24px_24px]" />

        {graphData ? (
          <div className="relative z-10 w-full max-w-2xl space-y-8">
            {/* Center Canonical Profile Hub */}
            <div className="mx-auto w-48 p-4 rounded-2xl bg-gradient-to-tr from-brand-600 to-indigo-600 text-white text-center shadow-xl shadow-brand-500/20 border border-brand-400/30">
              <span className="text-[10px] uppercase font-mono tracking-widest text-brand-100">Canonical Profile</span>
              <p className="text-sm font-bold mt-0.5 truncate">{graphData.customer_id}</p>
              <span className="inline-block mt-2 px-2 py-0.5 rounded-full bg-white/20 text-[10px] font-semibold">
                {graphData.cluster_size || graphData.nodes?.length || 3} Linked Identifiers
              </span>
            </div>

            {/* Connecting Rays & Identifier Nodes */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {graphData.nodes?.map((node: any, idx: number) => (
                <div
                  key={idx}
                  className="p-4 rounded-xl bg-slate-900 border border-slate-800 hover:border-brand-500/50 transition-all text-center shadow-lg"
                >
                  <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-slate-800 text-brand-400 border border-slate-700">
                    {node.type}
                  </span>
                  <p className="text-xs font-semibold text-slate-100 mt-2 truncate">{node.value}</p>
                  <p className="text-[10px] text-slate-300 font-mono mt-1">Source: {node.source || 'CRM Sync'}</p>
                  <div className="mt-2 text-[10px] text-emerald-400 font-semibold flex items-center justify-center space-x-1">
                    <ShieldCheck className="w-3 h-3" />
                    <span>Confidence: {(node.confidence * 100).toFixed(0)}%</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ) : (
          <div className="text-xs text-slate-300">Loading identity graph topology...</div>
        )}
      </div>
    </div>
  );
};
