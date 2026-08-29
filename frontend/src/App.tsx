import React, { useState } from 'react';
import { AuthProvider, useAuth } from './context/AuthContext';
import { Sidebar } from './components/layout/Sidebar';
import { Navbar } from './components/layout/Navbar';
import { Dashboard } from './pages/Dashboard';
import { Customer360 } from './pages/Customer360';
import { IdentityGraphView } from './pages/IdentityGraphView';
import { SourcesView } from './pages/SourcesView';
import { PipelinesView } from './pages/PipelinesView';
import { SegmentationView } from './pages/SegmentationView';
import { ActivationView } from './pages/ActivationView';
import { DataQualityView } from './pages/DataQualityView';
import { GovernanceView } from './pages/GovernanceView';
import { AnalyticsView } from './pages/AnalyticsView';
import { Login } from './pages/Login';

const MainLayout: React.FC = () => {
  const { isAuthenticated, isLoading } = useAuth();
  const [currentTab, setCurrentTab] = useState('dashboard');

  if (isLoading) {
    return (
      <div className="min-h-screen bg-slate-950 flex items-center justify-center text-xs text-slate-300">
        Loading Enterprise Customer Data Platform...
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Login />;
  }

  const renderContent = () => {
    switch (currentTab) {
      case 'dashboard':
        return <Dashboard />;
      case 'customer360':
        return <Customer360 />;
      case 'identity-graph':
        return <IdentityGraphView />;
      case 'sources':
        return <SourcesView />;
      case 'pipelines':
        return <PipelinesView />;
      case 'segments':
        return <SegmentationView />;
      case 'activation':
        return <ActivationView />;
      case 'quality':
        return <DataQualityView />;
      case 'governance':
        return <GovernanceView />;
      case 'analytics':
        return <AnalyticsView />;
      default:
        return <Dashboard />;
    }
  };

  const getTitle = () => {
    switch (currentTab) {
      case 'dashboard':
        return 'Platform Executive Dashboard';
      case 'customer360':
        return 'Customer 360 Explorer & Golden Record';
      case 'identity-graph':
        return 'Identity Resolution & Entity Graph';
      case 'sources':
        return 'Data Sources & Connector Orchestration';
      case 'pipelines':
        return 'Pipeline Directed Acyclic Graphs (DAGs)';
      case 'segments':
        return 'Segmentation Engine & Behavioral Triggers';
      case 'activation':
        return 'Activation Hub & Audience Delivery';
      case 'quality':
        return 'Data Quality Intelligence & Anomaly Detection';
      case 'governance':
        return 'Data Governance, PII Masking & Privacy';
      case 'analytics':
        return 'Customer Analytics & Retention Cohorts';
      default:
        return 'Enterprise Customer Data Platform';
    }
  };

  return (
    <div className="flex h-screen bg-slate-950 overflow-hidden">
      <Sidebar currentTab={currentTab} setCurrentTab={setCurrentTab} />
      <div className="flex-1 flex flex-col min-w-0 overflow-hidden">
        <Navbar title={getTitle()} />
        <main className="flex-1 overflow-y-auto p-6">{renderContent()}</main>
      </div>
    </div>
  );
};

export const App: React.FC = () => {
  return (
    <AuthProvider>
      <MainLayout />
    </AuthProvider>
  );
};
export default App;
