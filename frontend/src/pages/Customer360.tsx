import React, { useEffect, useState } from 'react';
import { Search, User, DollarSign, ShoppingBag, Zap, Clock, Shield, Sparkles, Smartphone, Mail, Phone } from 'lucide-react';
import { ApiClient } from '../services/api';
import { Customer360View } from '../types';

export const Customer360: React.FC = () => {
  const [query, setQuery] = useState('');
  const [profiles, setProfiles] = useState<any[]>([]);
  const [selectedCustomerId, setSelectedCustomerId] = useState<string | null>(null);
  const [c360, setC360] = useState<Customer360View | null>(null);
  const [timeline, setTimeline] = useState<any[]>([]);
  const [mlScores, setMlScores] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadProfiles();
  }, []);

  const loadProfiles = async (searchStr?: string) => {
    try {
      const res = await ApiClient.searchProfiles(searchStr);
      setProfiles(res.items || []);
      if (res.items?.length > 0 && !selectedCustomerId) {
        selectCustomer(res.items[0].customer_id);
      }
    } catch (err) {
      console.error('Failed to load profiles:', err);
    }
  };

  const selectCustomer = async (customerId: string) => {
    setSelectedCustomerId(customerId);
    setLoading(true);
    try {
      const [viewRes, timeRes, mlRes] = await Promise.all([
        ApiClient.getCustomer360(customerId),
        ApiClient.getCustomerTimeline(customerId).catch(() => ({ timeline: [] })),
        ApiClient.getCustomerMLScores(customerId).catch(() => null),
      ]);
      setC360(viewRes);
      setTimeline(timeRes.timeline || []);
      setMlScores(mlRes);
    } catch (err) {
      console.error('Failed to fetch customer 360:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 h-[calc(100vh-8rem)]">
      {/* Left Column: Customer Directory Search (4 Cols) */}
      <div className="lg:col-span-4 bg-slate-900 border border-slate-800 rounded-xl flex flex-col overflow-hidden">
        <div className="p-4 border-b border-slate-800">
          <div className="relative">
            <Search className="w-4 h-4 text-slate-300 absolute left-3 top-3" />
            <input
              type="text"
              placeholder="Search by name, email, phone, CRM ID..."
              value={query}
              onChange={(e) => {
                setQuery(e.target.value);
                loadProfiles(e.target.value);
              }}
              className="w-full bg-slate-950 border border-slate-800 rounded-lg pl-9 pr-3 py-2 text-xs text-slate-100 placeholder-slate-300 focus:outline-none focus:border-brand-500"
            />
          </div>
        </div>

        <div className="flex-1 overflow-y-auto divide-y divide-slate-800/60">
          {profiles.map((p) => {
            const isSelected = p.customer_id === selectedCustomerId;
            return (
              <button
                key={p.customer_id}
                onClick={() => selectCustomer(p.customer_id)}
                className={`w-full text-left p-4 transition-colors flex items-center justify-between ${
                  isSelected ? 'bg-brand-600/15 border-l-2 border-brand-500' : 'hover:bg-slate-800/50'
                }`}
              >
                <div>
                  <p className="text-xs font-semibold text-slate-100">{p.full_name || 'Customer'}</p>
                  <p className="text-[11px] text-slate-300 font-mono mt-0.5">{p.email || p.phone || p.customer_id}</p>
                </div>
                <div className="text-right">
                  <p className="text-xs font-bold text-emerald-400">${p.lifetime_value?.toLocaleString() || '0'}</p>
                  <span className="text-[10px] text-slate-300 font-mono">{p.total_orders_count || 0} orders</span>
                </div>
              </button>
            );
          })}
        </div>
      </div>

      {/* Right Column: Customer 360 Details (8 Cols) */}
      <div className="lg:col-span-8 flex flex-col space-y-6 overflow-y-auto pr-1">
        {c360 ? (
          <>
            {/* Header Master Card */}
            <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
              <div className="flex items-start justify-between">
                <div className="flex items-center space-x-4">
                  <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-brand-600 to-indigo-600 flex items-center justify-center text-white text-xl font-bold">
                    {c360.profile.first_name?.[0] || 'C'}
                  </div>
                  <div>
                    <div className="flex items-center space-x-2">
                      <h2 className="text-base font-bold text-white">{c360.profile.full_name}</h2>
                      <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-brand-500/10 text-brand-400 border border-brand-500/20">
                        {c360.commercial.rfm_segment || 'High Value'}
                      </span>
                    </div>
                    <p className="text-xs text-slate-300 font-mono mt-1">
                      ID: {c360.customer_id}
                    </p>
                  </div>
                </div>

                <div className="flex space-x-2">
                  <span className="px-2.5 py-1 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 text-xs font-medium">
                    RFM: {c360.commercial.rfm_score || '555'}
                  </span>
                </div>
              </div>

              {/* Commercial & Behavioral Metrics Strip */}
              <div className="grid grid-cols-4 gap-4 mt-6 pt-6 border-t border-slate-800">
                <div>
                  <span className="text-[11px] text-slate-300 uppercase font-mono">Lifetime Value</span>
                  <p className="text-lg font-bold text-white mt-0.5">${c360.commercial.lifetime_value?.toLocaleString()}</p>
                </div>
                <div>
                  <span className="text-[11px] text-slate-300 uppercase font-mono">Total Orders</span>
                  <p className="text-lg font-bold text-white mt-0.5">{c360.commercial.total_orders}</p>
                </div>
                <div>
                  <span className="text-[11px] text-slate-300 uppercase font-mono">Average Order</span>
                  <p className="text-lg font-bold text-white mt-0.5">${c360.commercial.average_order_value?.toFixed(2)}</p>
                </div>
                <div>
                  <span className="text-[11px] text-slate-300 uppercase font-mono">Engagement Index</span>
                  <p className="text-lg font-bold text-brand-400 mt-0.5">{c360.commercial.engagement_score || 85}/100</p>
                </div>
              </div>
            </div>

            {/* AI/ML Predictive Intelligence Box */}
            {mlScores && (
              <div className="p-6 rounded-xl bg-gradient-to-r from-slate-900 to-indigo-950/40 border border-indigo-500/20">
                <div className="flex items-center space-x-2 text-indigo-400 mb-4">
                  <Sparkles className="w-4 h-4" />
                  <h3 className="text-sm font-bold text-white">AI Predictive Intelligence</h3>
                </div>

                <div className="grid grid-cols-3 gap-4">
                  <div className="p-3.5 rounded-lg bg-slate-950/60 border border-slate-800">
                    <span className="text-[11px] text-slate-300 uppercase font-mono">Churn Risk</span>
                    <p className="text-sm font-bold text-emerald-400 mt-1">
                      {((mlScores.churn_prediction?.churn_probability || 0.05) * 100).toFixed(1)}% ({mlScores.churn_prediction?.risk_tier || 'LOW'})
                    </p>
                  </div>
                  <div className="p-3.5 rounded-lg bg-slate-950/60 border border-slate-800">
                    <span className="text-[11px] text-slate-300 uppercase font-mono">Predicted 90d Spend</span>
                    <p className="text-sm font-bold text-brand-400 mt-1">
                      ${mlScores.clv_prediction?.predicted_incremental_revenue?.toLocaleString() || '1,420'}
                    </p>
                  </div>
                  <div className="p-3.5 rounded-lg bg-slate-950/60 border border-slate-800">
                    <span className="text-[11px] text-slate-300 uppercase font-mono">Recommended Product</span>
                    <p className="text-xs font-semibold text-white mt-1 truncate">
                      {mlScores.product_recommendations?.[0]?.name || 'Wireless Headphones'}
                    </p>
                  </div>
                </div>
              </div>
            )}

            {/* Resolved Identifiers & Locations */}
            <div className="grid grid-cols-2 gap-6">
              {/* Linked Identifiers */}
              <div className="p-5 rounded-xl bg-slate-900 border border-slate-800">
                <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300 mb-3">
                  Resolved Identifiers ({c360.identifiers?.length || 0})
                </h4>
                <div className="space-y-2">
                  {c360.identifiers?.map((id, idx) => (
                    <div key={idx} className="p-2 rounded bg-slate-950/60 border border-slate-800 flex items-center justify-between text-xs font-mono">
                      <span className="text-brand-400">{id.type}</span>
                      <span className="text-slate-300">{id.value}</span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Devices & Channels */}
              <div className="p-5 rounded-xl bg-slate-900 border border-slate-800">
                <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300 mb-3">
                  Active Devices & Channels
                </h4>
                <div className="space-y-2">
                  {c360.devices?.map((dev, idx) => (
                    <div key={idx} className="p-2 rounded bg-slate-950/60 border border-slate-800 flex items-center justify-between text-xs">
                      <span className="text-slate-300 font-medium">{dev.device_type}</span>
                      <span className="text-slate-300 font-mono text-[11px]">{dev.device_id}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* Chronological Journey Timeline */}
            <div className="p-6 rounded-xl bg-slate-900 border border-slate-800">
              <h3 className="text-sm font-bold text-white mb-4">Customer Journey Timeline</h3>
              <div className="relative pl-6 space-y-6 before:absolute before:left-2 before:top-2 before:bottom-2 before:w-0.5 before:bg-slate-800">
                {timeline.length > 0 ? (
                  timeline.map((evt, idx) => (
                    <div key={idx} className="relative">
                      <div className="absolute -left-6 top-1 w-2.5 h-2.5 rounded-full bg-brand-500 ring-4 ring-slate-900" />
                      <div>
                        <div className="flex items-center space-x-2">
                          <span className="text-xs font-semibold text-white uppercase">{evt.event_type}</span>
                          <span className="text-[11px] text-slate-300 font-mono">{evt.source}</span>
                          <span className="text-[11px] text-slate-300">{new Date(evt.timestamp).toLocaleString()}</span>
                        </div>
                        {evt.properties && (
                          <pre className="mt-2 p-2.5 rounded bg-slate-950 border border-slate-800 text-[11px] font-mono text-slate-300 overflow-x-auto">
                            {JSON.stringify(evt.properties, null, 2)}
                          </pre>
                        )}
                      </div>
                    </div>
                  ))
                ) : (
                  <p className="text-xs text-slate-300">No events recorded for this customer profile yet.</p>
                )}
              </div>
            </div>
          </>
        ) : (
          <div className="h-full flex items-center justify-center text-xs text-slate-300 bg-slate-900 rounded-xl border border-slate-800">
            Select a customer from the left directory to inspect their Customer 360 profile.
          </div>
        )}
      </div>
    </div>
  );
};
