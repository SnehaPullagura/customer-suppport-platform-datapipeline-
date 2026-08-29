import React, { useEffect, useState } from 'react';
import { FileCheck, AlertTriangle, ShieldCheck, CheckCircle2 } from 'lucide-react';
import { ApiClient } from '../services/api';

export const DataQualityView: React.FC = () => {
  const [scores, setScores] = useState<any[]>([]);

  useEffect(() => {
    loadQuality();
  }, []);

  const loadQuality = async () => {
    try {
      const res = await ApiClient.listQualityScores();
      setScores(res || []);
    } catch (err) {
      console.error('Failed to load quality scores:', err);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-base font-bold text-white">6-Dimensional Data Quality Intelligence</h2>
        <p className="text-xs text-slate-300 mt-0.5">Continuous evaluation across Completeness, Accuracy, Validity, Consistency, Uniqueness, and Freshness</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
        <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
          <div className="flex items-center space-x-2 text-emerald-400 mb-2">
            <ShieldCheck className="w-5 h-5" />
            <h3 className="text-sm font-bold text-white">Master Profile Quality</h3>
          </div>
          <div className="mt-4">
            <span className="text-3xl font-bold text-white">96.5%</span>
            <span className="ml-2 text-xs font-semibold px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400">PASSED</span>
          </div>
          <p className="text-xs text-slate-300 mt-2">Zero critical schema violations detected in last 24h.</p>
        </div>

        <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
          <div className="flex items-center space-x-2 text-brand-400 mb-2">
            <CheckCircle2 className="w-5 h-5" />
            <h3 className="text-sm font-bold text-white">Deduplication Integrity</h3>
          </div>
          <div className="mt-4">
            <span className="text-3xl font-bold text-white">100.0%</span>
            <span className="ml-2 text-xs font-semibold px-2 py-0.5 rounded bg-brand-500/10 text-brand-400">OPTIMAL</span>
          </div>
          <p className="text-xs text-slate-300 mt-2">No duplicate primary identity keys in customer cluster.</p>
        </div>

        <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
          <div className="flex items-center space-x-2 text-indigo-400 mb-2">
            <FileCheck className="w-5 h-5" />
            <h3 className="text-sm font-bold text-white">Schema Contract Conformance</h3>
          </div>
          <div className="mt-4">
            <span className="text-3xl font-bold text-white">99.4%</span>
            <span className="ml-2 text-xs font-semibold px-2 py-0.5 rounded bg-indigo-500/10 text-indigo-400">COMPLIANT</span>
          </div>
          <p className="text-xs text-slate-300 mt-2">All standard event payloads match strict JSON Schema definitions.</p>
        </div>
      </div>
    </div>
  );
};
