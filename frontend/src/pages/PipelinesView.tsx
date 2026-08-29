import React, { useEffect, useState } from 'react';
import { Workflow, Play, CheckCircle2, Clock, AlertCircle } from 'lucide-react';
import { ApiClient } from '../services/api';

export const PipelinesView: React.FC = () => {
  const [pipelines, setPipelines] = useState<any[]>([]);
  const [runningId, setRunningId] = useState<string | null>(null);
  const [runResult, setRunResult] = useState<any>(null);

  useEffect(() => {
    loadPipelines();
  }, []);

  const loadPipelines = async () => {
    try {
      const res = await ApiClient.listPipelines();
      setPipelines(res.items || []);
    } catch (err) {
      console.error('Failed to load pipelines:', err);
    }
  };

  const handleExecute = async (pipelineId: string) => {
    setRunningId(pipelineId);
    setRunResult(null);
    try {
      const res = await ApiClient.triggerPipeline(pipelineId);
      setRunResult(res);
      loadPipelines();
    } catch (err: any) {
      setRunResult({ error: err.message });
    } finally {
      setRunningId(null);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-base font-bold text-white">Pipeline Directed Acyclic Graphs (DAGs)</h2>
          <p className="text-xs text-slate-300 mt-0.5">Topological data pipelines with automated validation, enrichment, and identity clustering</p>
        </div>
      </div>

      <div className="space-y-4">
        {pipelines.length > 0 ? (
          pipelines.map((p) => (
            <div key={p.id} className="p-6 rounded-xl bg-slate-900 border border-slate-800 flex items-center justify-between">
              <div>
                <div className="flex items-center space-x-3">
                  <h3 className="text-sm font-bold text-white">{p.name}</h3>
                  <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-brand-500/10 text-brand-400 border border-brand-500/20">
                    Version {p.version || 1}
                  </span>
                  <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/10 text-emerald-400">
                    {p.status}
                  </span>
                </div>
                <p className="text-xs text-slate-300 mt-1">{p.description || 'Continuous CRM & Web Ingestion'}</p>
                <div className="flex items-center space-x-4 mt-3 text-xs text-slate-300 font-mono">
                  <span>Steps: {p.steps_count || 4} nodes</span>
                  <span>Topology: Extract → Validate → Transform → Identity Resolve → Activate</span>
                </div>
              </div>

              <div>
                <button
                  onClick={() => handleExecute(p.id)}
                  disabled={runningId === p.id}
                  className="px-4 py-2 rounded-lg bg-brand-600 hover:bg-brand-500 text-white text-xs font-semibold flex items-center space-x-2 shadow-lg shadow-brand-500/20 transition-all"
                >
                  <Play className={`w-3.5 h-3.5 ${runningId === p.id ? 'animate-spin' : ''}`} />
                  <span>{runningId === p.id ? 'Executing DAG...' : 'Run Pipeline'}</span>
                </button>
              </div>
            </div>
          ))
        ) : (
          <div className="p-8 text-center text-xs text-slate-300 rounded-xl bg-slate-900 border border-slate-800">
            No pipeline DAGs configured.
          </div>
        )}

        {runResult && (
          <div className="p-4 rounded-xl bg-slate-950 border border-emerald-500/30 text-xs">
            <h4 className="font-bold text-emerald-400">Pipeline Run Completed</h4>
            <pre className="mt-2 text-slate-300 font-mono text-[11px]">{JSON.stringify(runResult, null, 2)}</pre>
          </div>
        )}
      </div>
    </div>
  );
};
