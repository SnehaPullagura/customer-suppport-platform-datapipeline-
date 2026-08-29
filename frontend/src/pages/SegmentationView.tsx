import React, { useEffect, useState } from 'react';
import { PieChart, RefreshCw, Users, Code, Plus } from 'lucide-react';
import { ApiClient } from '../services/api';

export const SegmentationView: React.FC = () => {
  const [segments, setSegments] = useState<any[]>([]);
  const [recalculatingId, setRecalculatingId] = useState<string | null>(null);

  useEffect(() => {
    loadSegments();
  }, []);

  const loadSegments = async () => {
    try {
      const res = await ApiClient.listSegments();
      setSegments(res || []);
    } catch (err) {
      console.error('Failed to load segments:', err);
    }
  };

  const handleRecalculate = async (segmentId: string) => {
    setRecalculatingId(segmentId);
    try {
      await ApiClient.recalculateSegment(segmentId);
      loadSegments();
    } catch (err) {
      console.error('Failed to recalculate segment:', err);
    } finally {
      setRecalculatingId(null);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-base font-bold text-white">Segmentation Engine</h2>
          <p className="text-xs text-slate-300 mt-0.5">Dynamic AST boolean rule trees & real-time behavioural triggers</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        {segments.map((seg) => (
          <div key={seg.id} className="p-6 rounded-xl bg-slate-900 border border-slate-800 flex flex-col justify-between">
            <div>
              <div className="flex items-start justify-between">
                <div>
                  <h3 className="text-sm font-bold text-white">{seg.name}</h3>
                  <span className="inline-block mt-1 px-2 py-0.5 rounded text-[10px] font-mono bg-brand-500/10 text-brand-400 border border-brand-500/20">
                    {seg.segment_type}
                  </span>
                </div>
                <div className="text-right">
                  <span className="text-xl font-bold text-emerald-400">{seg.member_count}</span>
                  <span className="block text-[10px] text-slate-300 uppercase font-mono">Members</span>
                </div>
              </div>

              <p className="text-xs text-slate-300 mt-3">{seg.description}</p>

              {/* AST Rule Display */}
              <div className="mt-4">
                <span className="text-[10px] font-mono text-slate-300 uppercase">Rule AST Expression:</span>
                <pre className="mt-1 p-3 rounded-lg bg-slate-950 border border-slate-800 text-[11px] font-mono text-slate-300 overflow-x-auto">
                  {JSON.stringify(seg.rule_expression, null, 2)}
                </pre>
              </div>
            </div>

            <div className="mt-6 pt-4 border-t border-slate-800 flex items-center justify-between">
              <span className="text-[11px] text-slate-300 font-mono">
                Last calculated: {seg.last_recalculated_at ? new Date(seg.last_recalculated_at).toLocaleTimeString() : 'Never'}
              </span>
              <button
                onClick={() => handleRecalculate(seg.id)}
                disabled={recalculatingId === seg.id}
                className="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-semibold flex items-center space-x-1.5 transition-colors"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${recalculatingId === seg.id ? 'animate-spin' : ''}`} />
                <span>Recalculate</span>
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
