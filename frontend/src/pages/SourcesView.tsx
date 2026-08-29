import React, { useEffect, useState } from 'react';
import { Database, Plus, CheckCircle, RefreshCw, Layers, ExternalLink } from 'lucide-react';
import { ApiClient } from '../services/api';

export const SourcesView: React.FC = () => {
  const [sources, setSources] = useState<any[]>([]);
  const [testingId, setTestingId] = useState<string | null>(null);
  const [testResult, setTestResult] = useState<any>(null);

  useEffect(() => {
    loadSources();
  }, []);

  const loadSources = async () => {
    try {
      const res = await ApiClient.listSources();
      setSources(res.items || []);
    } catch (err) {
      console.error('Failed to load sources:', err);
    }
  };

  const handleTestConnection = async (sourceId: string) => {
    setTestingId(sourceId);
    setTestResult(null);
    try {
      const res = await ApiClient.testSourceConnection(sourceId);
      setTestResult({ sourceId, ...res });
    } catch (err: any) {
      setTestResult({ sourceId, is_successful: false, message: err.message });
    } finally {
      setTestingId(null);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-base font-bold text-white">Data Sources & Ingestion Connectors</h2>
          <p className="text-xs text-slate-300 mt-0.5">Manage external REST endpoints, SQL databases, Kafka topics, and SDK streams</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {sources.map((src) => (
          <div key={src.id} className="p-6 rounded-xl bg-slate-900 border border-slate-800 flex flex-col justify-between">
            <div>
              <div className="flex items-start justify-between">
                <div>
                  <h3 className="text-sm font-bold text-white">{src.name}</h3>
                  <span className="inline-block mt-1 px-2 py-0.5 rounded text-[10px] font-mono bg-slate-800 text-brand-400 border border-slate-700">
                    {src.source_type}
                  </span>
                </div>
                <span className="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse" />
              </div>

              <div className="mt-4 space-y-1.5 text-xs text-slate-300">
                <div className="flex justify-between">
                  <span>Owner:</span>
                  <span className="text-slate-200 font-medium">{src.owner}</span>
                </div>
                <div className="flex justify-between">
                  <span>Health:</span>
                  <span className="text-emerald-400 font-semibold">{src.health_status}</span>
                </div>
                <div className="flex justify-between">
                  <span>Last Sync:</span>
                  <span className="text-slate-200 font-mono text-[11px]">
                    {src.last_synced_at ? new Date(src.last_synced_at).toLocaleTimeString() : 'Continuous'}
                  </span>
                </div>
              </div>

              {testResult && testResult.sourceId === src.id && (
                <div className={`mt-3 p-2.5 rounded text-xs ${testResult.is_successful ? 'bg-emerald-500/10 text-emerald-300 border border-emerald-500/20' : 'bg-red-500/10 text-red-300 border border-red-500/20'}`}>
                  {testResult.message}
                </div>
              )}
            </div>

            <div className="mt-6 pt-4 border-t border-slate-800 flex space-x-2">
              <button
                onClick={() => handleTestConnection(src.id)}
                disabled={testingId === src.id}
                className="flex-1 px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-semibold transition-colors flex items-center justify-center space-x-1.5"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${testingId === src.id ? 'animate-spin' : ''}`} />
                <span>{testingId === src.id ? 'Testing...' : 'Test Connection'}</span>
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
