import React, { useEffect, useState } from 'react';
import { Send, CheckCircle2, RefreshCw, AlertCircle, ArrowUpRight } from 'lucide-react';
import { ApiClient } from '../services/api';

export const ActivationView: React.FC = () => {
  const [audiences, setAudiences] = useState<any[]>([]);
  const [triggeringId, setTriggeringId] = useState<string | null>(null);
  const [activationResult, setActivationResult] = useState<any>(null);

  useEffect(() => {
    loadAudiences();
  }, []);

  const loadAudiences = async () => {
    try {
      const res = await ApiClient.listAudiences();
      setAudiences(res || []);
    } catch (err) {
      console.error('Failed to load audiences:', err);
    }
  };

  const handleTriggerActivation = async (audId: string) => {
    setTriggeringId(audId);
    setActivationResult(null);
    try {
      const res = await ApiClient.triggerActivation(audId);
      setActivationResult(res);
      loadAudiences();
    } catch (err: any) {
      setActivationResult({ error: err.message });
    } finally {
      setTriggeringId(null);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-base font-bold text-white">Activation & Downstream Delivery Hub</h2>
          <p className="text-xs text-slate-300 mt-0.5">Deliver synchronized customer cohorts to Klaviyo, Braze, Meta Ads, S3, and SFTP endpoints</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {audiences.map((aud) => (
          <div key={aud.id} className="p-6 rounded-xl bg-slate-900 border border-slate-800 flex flex-col justify-between">
            <div>
              <div className="flex items-start justify-between">
                <div>
                  <h3 className="text-sm font-bold text-white">{aud.name}</h3>
                  <span className="inline-block mt-1 px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                    Sync: {aud.sync_frequency || 'HOURLY'}
                  </span>
                </div>
                <div className="text-right">
                  <span className="text-lg font-bold text-white">{aud.current_size || 1}</span>
                  <span className="block text-[10px] text-slate-300 uppercase font-mono">Members</span>
                </div>
              </div>

              <div className="mt-4 space-y-1.5 text-xs text-slate-300">
                <div className="flex justify-between">
                  <span>Destination:</span>
                  <span className="text-slate-200 font-mono text-[11px]">Webhook Endpoint</span>
                </div>
                <div className="flex justify-between">
                  <span>Last Delivered:</span>
                  <span className="text-slate-200 font-mono text-[11px]">
                    {aud.last_synced_at ? new Date(aud.last_synced_at).toLocaleTimeString() : 'Just now'}
                  </span>
                </div>
              </div>
            </div>

            <div className="mt-6 pt-4 border-t border-slate-800">
              <button
                onClick={() => handleTriggerActivation(aud.id)}
                disabled={triggeringId === aud.id}
                className="w-full px-3 py-2 rounded-lg bg-brand-600 hover:bg-brand-500 text-white text-xs font-semibold flex items-center justify-center space-x-1.5 transition-colors shadow-lg shadow-brand-500/20"
              >
                <Send className={`w-3.5 h-3.5 ${triggeringId === aud.id ? 'animate-spin' : ''}`} />
                <span>{triggeringId === aud.id ? 'Delivering Batch...' : 'Trigger Immediate Sync'}</span>
              </button>
            </div>
          </div>
        ))}
      </div>

      {activationResult && (
        <div className="p-4 rounded-xl bg-slate-950 border border-brand-500/30 text-xs">
          <h4 className="font-bold text-brand-400">Activation Run Results</h4>
          <pre className="mt-2 text-slate-300 font-mono text-[11px]">{JSON.stringify(activationResult, null, 2)}</pre>
        </div>
      )}
    </div>
  );
};
