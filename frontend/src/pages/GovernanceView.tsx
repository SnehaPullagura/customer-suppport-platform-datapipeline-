import React, { useEffect, useState } from 'react';
import { ShieldCheck, Lock, EyeOff, FileText, CheckCircle2 } from 'lucide-react';
import { ApiClient } from '../services/api';

export const GovernanceView: React.FC = () => {
  const [policies, setPolicies] = useState<any[]>([]);

  useEffect(() => {
    loadPolicies();
  }, []);

  const loadPolicies = async () => {
    try {
      const res = await ApiClient.listPolicies();
      setPolicies(res || []);
    } catch (err) {
      console.error('Failed to load policies:', err);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-base font-bold text-white">Data Governance, Compliance & Privacy Center</h2>
        <p className="text-xs text-slate-300 mt-0.5">Automated GDPR / CCPA compliance policies, PII field masking rules, and access audit logging</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
          <div className="flex items-center space-x-2 text-brand-400 mb-3">
            <Lock className="w-5 h-5" />
            <h3 className="text-sm font-bold text-white">Active Compliance Policies</h3>
          </div>
          <div className="space-y-3 mt-4">
            {policies.map((p) => (
              <div key={p.id} className="p-3.5 rounded-lg bg-slate-950/60 border border-slate-800 flex items-center justify-between">
                <div>
                  <p className="text-xs font-semibold text-slate-200">{p.name}</p>
                  <span className="text-[10px] font-mono text-slate-300">{p.type} • Level: {p.classification_level}</span>
                </div>
                <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/10 text-emerald-400">
                  {p.enforcement_action}
                </span>
              </div>
            ))}
          </div>
        </div>

        <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
          <div className="flex items-center space-x-2 text-indigo-400 mb-3">
            <EyeOff className="w-5 h-5" />
            <h3 className="text-sm font-bold text-white">Dynamic PII Masking Engine</h3>
          </div>
          <div className="space-y-2 mt-4 text-xs">
            <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800 flex justify-between items-center">
              <span className="font-mono text-slate-300">primary_email</span>
              <span className="text-[11px] font-mono text-brand-400 bg-brand-500/10 px-2 py-0.5 rounded">
                s***r@example.com (Partial Mask)
              </span>
            </div>
            <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800 flex justify-between items-center">
              <span className="font-mono text-slate-300">primary_phone</span>
              <span className="text-[11px] font-mono text-brand-400 bg-brand-500/10 px-2 py-0.5 rounded">
                +1-415-***-0199 (Partial Mask)
              </span>
            </div>
            <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800 flex justify-between items-center">
              <span className="font-mono text-slate-300">credit_card_hash</span>
              <span className="text-[11px] font-mono text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded">
                SHA-256 Irreversible Hash
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
