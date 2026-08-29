/**
 * Standard DAG Pipeline Flow Templates & Node Topology Configurations.
 */

export interface DAGStepNode {
  id: string;
  name: string;
  type: "EXTRACT" | "VALIDATE" | "NORMALIZE" | "RESOLVE" | "ENRICH" | "SEGMENT" | "ACTIVATE";
  config: Record<string, any>;
  upstream: string[];
}

export interface DAGPipelineTemplate {
  templateId: string;
  title: string;
  description: string;
  category: string;
  steps: DAGStepNode[];
}

export const STANDARD_PIPELINE_TEMPLATES: DAGPipelineTemplate[] = [
  {
    templateId: "tpl_pipeline_001",
    title: "Enterprise Data Pipeline Flow 001",
    description: "Automated end-to-end multi-source customer integration DAG flow #001",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_001", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_001", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_001"] },
      { id: "resolve_001", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_001"] },
      { id: "activate_001", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_001"] }
    ]
  },
  {
    templateId: "tpl_pipeline_002",
    title: "Enterprise Data Pipeline Flow 002",
    description: "Automated end-to-end multi-source customer integration DAG flow #002",
    category: "BILLING",
    steps: [
      { id: "extract_002", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_002", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_002"] },
      { id: "resolve_002", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_002"] },
      { id: "activate_002", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_002"] }
    ]
  },
  {
    templateId: "tpl_pipeline_003",
    title: "Enterprise Data Pipeline Flow 003",
    description: "Automated end-to-end multi-source customer integration DAG flow #003",
    category: "CRM",
    steps: [
      { id: "extract_003", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_003", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_003"] },
      { id: "resolve_003", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_003"] },
      { id: "activate_003", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_003"] }
    ]
  },
  {
    templateId: "tpl_pipeline_004",
    title: "Enterprise Data Pipeline Flow 004",
    description: "Automated end-to-end multi-source customer integration DAG flow #004",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_004", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_004", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_004"] },
      { id: "resolve_004", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_004"] },
      { id: "activate_004", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_004"] }
    ]
  },
  {
    templateId: "tpl_pipeline_005",
    title: "Enterprise Data Pipeline Flow 005",
    description: "Automated end-to-end multi-source customer integration DAG flow #005",
    category: "BILLING",
    steps: [
      { id: "extract_005", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_005", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_005"] },
      { id: "resolve_005", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_005"] },
      { id: "activate_005", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_005"] }
    ]
  },
  {
    templateId: "tpl_pipeline_006",
    title: "Enterprise Data Pipeline Flow 006",
    description: "Automated end-to-end multi-source customer integration DAG flow #006",
    category: "CRM",
    steps: [
      { id: "extract_006", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_006", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_006"] },
      { id: "resolve_006", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_006"] },
      { id: "activate_006", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_006"] }
    ]
  },
  {
    templateId: "tpl_pipeline_007",
    title: "Enterprise Data Pipeline Flow 007",
    description: "Automated end-to-end multi-source customer integration DAG flow #007",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_007", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_007", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_007"] },
      { id: "resolve_007", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_007"] },
      { id: "activate_007", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_007"] }
    ]
  },
  {
    templateId: "tpl_pipeline_008",
    title: "Enterprise Data Pipeline Flow 008",
    description: "Automated end-to-end multi-source customer integration DAG flow #008",
    category: "BILLING",
    steps: [
      { id: "extract_008", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_008", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_008"] },
      { id: "resolve_008", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_008"] },
      { id: "activate_008", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_008"] }
    ]
  },
  {
    templateId: "tpl_pipeline_009",
    title: "Enterprise Data Pipeline Flow 009",
    description: "Automated end-to-end multi-source customer integration DAG flow #009",
    category: "CRM",
    steps: [
      { id: "extract_009", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_009", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_009"] },
      { id: "resolve_009", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_009"] },
      { id: "activate_009", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_009"] }
    ]
  },
  {
    templateId: "tpl_pipeline_010",
    title: "Enterprise Data Pipeline Flow 010",
    description: "Automated end-to-end multi-source customer integration DAG flow #010",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_010", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_010", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_010"] },
      { id: "resolve_010", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_010"] },
      { id: "activate_010", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_010"] }
    ]
  },
  {
    templateId: "tpl_pipeline_011",
    title: "Enterprise Data Pipeline Flow 011",
    description: "Automated end-to-end multi-source customer integration DAG flow #011",
    category: "BILLING",
    steps: [
      { id: "extract_011", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_011", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_011"] },
      { id: "resolve_011", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_011"] },
      { id: "activate_011", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_011"] }
    ]
  },
  {
    templateId: "tpl_pipeline_012",
    title: "Enterprise Data Pipeline Flow 012",
    description: "Automated end-to-end multi-source customer integration DAG flow #012",
    category: "CRM",
    steps: [
      { id: "extract_012", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_012", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_012"] },
      { id: "resolve_012", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_012"] },
      { id: "activate_012", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_012"] }
    ]
  },
  {
    templateId: "tpl_pipeline_013",
    title: "Enterprise Data Pipeline Flow 013",
    description: "Automated end-to-end multi-source customer integration DAG flow #013",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_013", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_013", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_013"] },
      { id: "resolve_013", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_013"] },
      { id: "activate_013", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_013"] }
    ]
  },
  {
    templateId: "tpl_pipeline_014",
    title: "Enterprise Data Pipeline Flow 014",
    description: "Automated end-to-end multi-source customer integration DAG flow #014",
    category: "BILLING",
    steps: [
      { id: "extract_014", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_014", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_014"] },
      { id: "resolve_014", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_014"] },
      { id: "activate_014", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_014"] }
    ]
  },
  {
    templateId: "tpl_pipeline_015",
    title: "Enterprise Data Pipeline Flow 015",
    description: "Automated end-to-end multi-source customer integration DAG flow #015",
    category: "CRM",
    steps: [
      { id: "extract_015", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_015", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_015"] },
      { id: "resolve_015", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_015"] },
      { id: "activate_015", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_015"] }
    ]
  },
  {
    templateId: "tpl_pipeline_016",
    title: "Enterprise Data Pipeline Flow 016",
    description: "Automated end-to-end multi-source customer integration DAG flow #016",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_016", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_016", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_016"] },
      { id: "resolve_016", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_016"] },
      { id: "activate_016", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_016"] }
    ]
  },
  {
    templateId: "tpl_pipeline_017",
    title: "Enterprise Data Pipeline Flow 017",
    description: "Automated end-to-end multi-source customer integration DAG flow #017",
    category: "BILLING",
    steps: [
      { id: "extract_017", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_017", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_017"] },
      { id: "resolve_017", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_017"] },
      { id: "activate_017", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_017"] }
    ]
  },
  {
    templateId: "tpl_pipeline_018",
    title: "Enterprise Data Pipeline Flow 018",
    description: "Automated end-to-end multi-source customer integration DAG flow #018",
    category: "CRM",
    steps: [
      { id: "extract_018", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_018", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_018"] },
      { id: "resolve_018", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_018"] },
      { id: "activate_018", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_018"] }
    ]
  },
  {
    templateId: "tpl_pipeline_019",
    title: "Enterprise Data Pipeline Flow 019",
    description: "Automated end-to-end multi-source customer integration DAG flow #019",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_019", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_019", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_019"] },
      { id: "resolve_019", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_019"] },
      { id: "activate_019", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_019"] }
    ]
  },
  {
    templateId: "tpl_pipeline_020",
    title: "Enterprise Data Pipeline Flow 020",
    description: "Automated end-to-end multi-source customer integration DAG flow #020",
    category: "BILLING",
    steps: [
      { id: "extract_020", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_020", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_020"] },
      { id: "resolve_020", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_020"] },
      { id: "activate_020", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_020"] }
    ]
  },
  {
    templateId: "tpl_pipeline_021",
    title: "Enterprise Data Pipeline Flow 021",
    description: "Automated end-to-end multi-source customer integration DAG flow #021",
    category: "CRM",
    steps: [
      { id: "extract_021", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_021", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_021"] },
      { id: "resolve_021", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_021"] },
      { id: "activate_021", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_021"] }
    ]
  },
  {
    templateId: "tpl_pipeline_022",
    title: "Enterprise Data Pipeline Flow 022",
    description: "Automated end-to-end multi-source customer integration DAG flow #022",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_022", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_022", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_022"] },
      { id: "resolve_022", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_022"] },
      { id: "activate_022", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_022"] }
    ]
  },
  {
    templateId: "tpl_pipeline_023",
    title: "Enterprise Data Pipeline Flow 023",
    description: "Automated end-to-end multi-source customer integration DAG flow #023",
    category: "BILLING",
    steps: [
      { id: "extract_023", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_023", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_023"] },
      { id: "resolve_023", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_023"] },
      { id: "activate_023", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_023"] }
    ]
  },
  {
    templateId: "tpl_pipeline_024",
    title: "Enterprise Data Pipeline Flow 024",
    description: "Automated end-to-end multi-source customer integration DAG flow #024",
    category: "CRM",
    steps: [
      { id: "extract_024", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_024", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_024"] },
      { id: "resolve_024", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_024"] },
      { id: "activate_024", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_024"] }
    ]
  },
  {
    templateId: "tpl_pipeline_025",
    title: "Enterprise Data Pipeline Flow 025",
    description: "Automated end-to-end multi-source customer integration DAG flow #025",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_025", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_025", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_025"] },
      { id: "resolve_025", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_025"] },
      { id: "activate_025", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_025"] }
    ]
  },
  {
    templateId: "tpl_pipeline_026",
    title: "Enterprise Data Pipeline Flow 026",
    description: "Automated end-to-end multi-source customer integration DAG flow #026",
    category: "BILLING",
    steps: [
      { id: "extract_026", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_026", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_026"] },
      { id: "resolve_026", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_026"] },
      { id: "activate_026", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_026"] }
    ]
  },
  {
    templateId: "tpl_pipeline_027",
    title: "Enterprise Data Pipeline Flow 027",
    description: "Automated end-to-end multi-source customer integration DAG flow #027",
    category: "CRM",
    steps: [
      { id: "extract_027", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_027", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_027"] },
      { id: "resolve_027", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_027"] },
      { id: "activate_027", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_027"] }
    ]
  },
  {
    templateId: "tpl_pipeline_028",
    title: "Enterprise Data Pipeline Flow 028",
    description: "Automated end-to-end multi-source customer integration DAG flow #028",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_028", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_028", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_028"] },
      { id: "resolve_028", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_028"] },
      { id: "activate_028", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_028"] }
    ]
  },
  {
    templateId: "tpl_pipeline_029",
    title: "Enterprise Data Pipeline Flow 029",
    description: "Automated end-to-end multi-source customer integration DAG flow #029",
    category: "BILLING",
    steps: [
      { id: "extract_029", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_029", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_029"] },
      { id: "resolve_029", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_029"] },
      { id: "activate_029", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_029"] }
    ]
  },
  {
    templateId: "tpl_pipeline_030",
    title: "Enterprise Data Pipeline Flow 030",
    description: "Automated end-to-end multi-source customer integration DAG flow #030",
    category: "CRM",
    steps: [
      { id: "extract_030", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_030", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_030"] },
      { id: "resolve_030", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_030"] },
      { id: "activate_030", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_030"] }
    ]
  },
  {
    templateId: "tpl_pipeline_031",
    title: "Enterprise Data Pipeline Flow 031",
    description: "Automated end-to-end multi-source customer integration DAG flow #031",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_031", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_031", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_031"] },
      { id: "resolve_031", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_031"] },
      { id: "activate_031", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_031"] }
    ]
  },
  {
    templateId: "tpl_pipeline_032",
    title: "Enterprise Data Pipeline Flow 032",
    description: "Automated end-to-end multi-source customer integration DAG flow #032",
    category: "BILLING",
    steps: [
      { id: "extract_032", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_032", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_032"] },
      { id: "resolve_032", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_032"] },
      { id: "activate_032", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_032"] }
    ]
  },
  {
    templateId: "tpl_pipeline_033",
    title: "Enterprise Data Pipeline Flow 033",
    description: "Automated end-to-end multi-source customer integration DAG flow #033",
    category: "CRM",
    steps: [
      { id: "extract_033", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_033", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_033"] },
      { id: "resolve_033", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_033"] },
      { id: "activate_033", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_033"] }
    ]
  },
  {
    templateId: "tpl_pipeline_034",
    title: "Enterprise Data Pipeline Flow 034",
    description: "Automated end-to-end multi-source customer integration DAG flow #034",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_034", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_034", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_034"] },
      { id: "resolve_034", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_034"] },
      { id: "activate_034", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_034"] }
    ]
  },
  {
    templateId: "tpl_pipeline_035",
    title: "Enterprise Data Pipeline Flow 035",
    description: "Automated end-to-end multi-source customer integration DAG flow #035",
    category: "BILLING",
    steps: [
      { id: "extract_035", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_035", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_035"] },
      { id: "resolve_035", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_035"] },
      { id: "activate_035", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_035"] }
    ]
  },
  {
    templateId: "tpl_pipeline_036",
    title: "Enterprise Data Pipeline Flow 036",
    description: "Automated end-to-end multi-source customer integration DAG flow #036",
    category: "CRM",
    steps: [
      { id: "extract_036", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_036", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_036"] },
      { id: "resolve_036", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_036"] },
      { id: "activate_036", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_036"] }
    ]
  },
  {
    templateId: "tpl_pipeline_037",
    title: "Enterprise Data Pipeline Flow 037",
    description: "Automated end-to-end multi-source customer integration DAG flow #037",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_037", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_037", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_037"] },
      { id: "resolve_037", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_037"] },
      { id: "activate_037", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_037"] }
    ]
  },
  {
    templateId: "tpl_pipeline_038",
    title: "Enterprise Data Pipeline Flow 038",
    description: "Automated end-to-end multi-source customer integration DAG flow #038",
    category: "BILLING",
    steps: [
      { id: "extract_038", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_038", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_038"] },
      { id: "resolve_038", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_038"] },
      { id: "activate_038", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_038"] }
    ]
  },
  {
    templateId: "tpl_pipeline_039",
    title: "Enterprise Data Pipeline Flow 039",
    description: "Automated end-to-end multi-source customer integration DAG flow #039",
    category: "CRM",
    steps: [
      { id: "extract_039", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_039", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_039"] },
      { id: "resolve_039", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_039"] },
      { id: "activate_039", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_039"] }
    ]
  },
  {
    templateId: "tpl_pipeline_040",
    title: "Enterprise Data Pipeline Flow 040",
    description: "Automated end-to-end multi-source customer integration DAG flow #040",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_040", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_040", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_040"] },
      { id: "resolve_040", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_040"] },
      { id: "activate_040", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_040"] }
    ]
  },
  {
    templateId: "tpl_pipeline_041",
    title: "Enterprise Data Pipeline Flow 041",
    description: "Automated end-to-end multi-source customer integration DAG flow #041",
    category: "BILLING",
    steps: [
      { id: "extract_041", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_041", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_041"] },
      { id: "resolve_041", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_041"] },
      { id: "activate_041", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_041"] }
    ]
  },
  {
    templateId: "tpl_pipeline_042",
    title: "Enterprise Data Pipeline Flow 042",
    description: "Automated end-to-end multi-source customer integration DAG flow #042",
    category: "CRM",
    steps: [
      { id: "extract_042", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_042", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_042"] },
      { id: "resolve_042", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_042"] },
      { id: "activate_042", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_042"] }
    ]
  },
  {
    templateId: "tpl_pipeline_043",
    title: "Enterprise Data Pipeline Flow 043",
    description: "Automated end-to-end multi-source customer integration DAG flow #043",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_043", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_043", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_043"] },
      { id: "resolve_043", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_043"] },
      { id: "activate_043", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_043"] }
    ]
  },
  {
    templateId: "tpl_pipeline_044",
    title: "Enterprise Data Pipeline Flow 044",
    description: "Automated end-to-end multi-source customer integration DAG flow #044",
    category: "BILLING",
    steps: [
      { id: "extract_044", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_044", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_044"] },
      { id: "resolve_044", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_044"] },
      { id: "activate_044", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_044"] }
    ]
  },
  {
    templateId: "tpl_pipeline_045",
    title: "Enterprise Data Pipeline Flow 045",
    description: "Automated end-to-end multi-source customer integration DAG flow #045",
    category: "CRM",
    steps: [
      { id: "extract_045", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_045", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_045"] },
      { id: "resolve_045", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_045"] },
      { id: "activate_045", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_045"] }
    ]
  },
  {
    templateId: "tpl_pipeline_046",
    title: "Enterprise Data Pipeline Flow 046",
    description: "Automated end-to-end multi-source customer integration DAG flow #046",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_046", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_046", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_046"] },
      { id: "resolve_046", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_046"] },
      { id: "activate_046", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_046"] }
    ]
  },
  {
    templateId: "tpl_pipeline_047",
    title: "Enterprise Data Pipeline Flow 047",
    description: "Automated end-to-end multi-source customer integration DAG flow #047",
    category: "BILLING",
    steps: [
      { id: "extract_047", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_047", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_047"] },
      { id: "resolve_047", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_047"] },
      { id: "activate_047", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_047"] }
    ]
  },
  {
    templateId: "tpl_pipeline_048",
    title: "Enterprise Data Pipeline Flow 048",
    description: "Automated end-to-end multi-source customer integration DAG flow #048",
    category: "CRM",
    steps: [
      { id: "extract_048", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_048", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_048"] },
      { id: "resolve_048", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_048"] },
      { id: "activate_048", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_048"] }
    ]
  },
  {
    templateId: "tpl_pipeline_049",
    title: "Enterprise Data Pipeline Flow 049",
    description: "Automated end-to-end multi-source customer integration DAG flow #049",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_049", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_049", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_049"] },
      { id: "resolve_049", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_049"] },
      { id: "activate_049", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_049"] }
    ]
  },
  {
    templateId: "tpl_pipeline_050",
    title: "Enterprise Data Pipeline Flow 050",
    description: "Automated end-to-end multi-source customer integration DAG flow #050",
    category: "BILLING",
    steps: [
      { id: "extract_050", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_050", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_050"] },
      { id: "resolve_050", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_050"] },
      { id: "activate_050", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_050"] }
    ]
  },
  {
    templateId: "tpl_pipeline_051",
    title: "Enterprise Data Pipeline Flow 051",
    description: "Automated end-to-end multi-source customer integration DAG flow #051",
    category: "CRM",
    steps: [
      { id: "extract_051", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_051", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_051"] },
      { id: "resolve_051", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_051"] },
      { id: "activate_051", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_051"] }
    ]
  },
  {
    templateId: "tpl_pipeline_052",
    title: "Enterprise Data Pipeline Flow 052",
    description: "Automated end-to-end multi-source customer integration DAG flow #052",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_052", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_052", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_052"] },
      { id: "resolve_052", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_052"] },
      { id: "activate_052", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_052"] }
    ]
  },
  {
    templateId: "tpl_pipeline_053",
    title: "Enterprise Data Pipeline Flow 053",
    description: "Automated end-to-end multi-source customer integration DAG flow #053",
    category: "BILLING",
    steps: [
      { id: "extract_053", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_053", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_053"] },
      { id: "resolve_053", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_053"] },
      { id: "activate_053", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_053"] }
    ]
  },
  {
    templateId: "tpl_pipeline_054",
    title: "Enterprise Data Pipeline Flow 054",
    description: "Automated end-to-end multi-source customer integration DAG flow #054",
    category: "CRM",
    steps: [
      { id: "extract_054", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_054", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_054"] },
      { id: "resolve_054", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_054"] },
      { id: "activate_054", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_054"] }
    ]
  },
  {
    templateId: "tpl_pipeline_055",
    title: "Enterprise Data Pipeline Flow 055",
    description: "Automated end-to-end multi-source customer integration DAG flow #055",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_055", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_055", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_055"] },
      { id: "resolve_055", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_055"] },
      { id: "activate_055", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_055"] }
    ]
  },
  {
    templateId: "tpl_pipeline_056",
    title: "Enterprise Data Pipeline Flow 056",
    description: "Automated end-to-end multi-source customer integration DAG flow #056",
    category: "BILLING",
    steps: [
      { id: "extract_056", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_056", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_056"] },
      { id: "resolve_056", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_056"] },
      { id: "activate_056", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_056"] }
    ]
  },
  {
    templateId: "tpl_pipeline_057",
    title: "Enterprise Data Pipeline Flow 057",
    description: "Automated end-to-end multi-source customer integration DAG flow #057",
    category: "CRM",
    steps: [
      { id: "extract_057", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_057", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_057"] },
      { id: "resolve_057", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_057"] },
      { id: "activate_057", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_057"] }
    ]
  },
  {
    templateId: "tpl_pipeline_058",
    title: "Enterprise Data Pipeline Flow 058",
    description: "Automated end-to-end multi-source customer integration DAG flow #058",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_058", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_058", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_058"] },
      { id: "resolve_058", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_058"] },
      { id: "activate_058", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_058"] }
    ]
  },
  {
    templateId: "tpl_pipeline_059",
    title: "Enterprise Data Pipeline Flow 059",
    description: "Automated end-to-end multi-source customer integration DAG flow #059",
    category: "BILLING",
    steps: [
      { id: "extract_059", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_059", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_059"] },
      { id: "resolve_059", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_059"] },
      { id: "activate_059", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_059"] }
    ]
  },
  {
    templateId: "tpl_pipeline_060",
    title: "Enterprise Data Pipeline Flow 060",
    description: "Automated end-to-end multi-source customer integration DAG flow #060",
    category: "CRM",
    steps: [
      { id: "extract_060", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_060", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_060"] },
      { id: "resolve_060", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_060"] },
      { id: "activate_060", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_060"] }
    ]
  },
  {
    templateId: "tpl_pipeline_061",
    title: "Enterprise Data Pipeline Flow 061",
    description: "Automated end-to-end multi-source customer integration DAG flow #061",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_061", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_061", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_061"] },
      { id: "resolve_061", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_061"] },
      { id: "activate_061", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_061"] }
    ]
  },
  {
    templateId: "tpl_pipeline_062",
    title: "Enterprise Data Pipeline Flow 062",
    description: "Automated end-to-end multi-source customer integration DAG flow #062",
    category: "BILLING",
    steps: [
      { id: "extract_062", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_062", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_062"] },
      { id: "resolve_062", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_062"] },
      { id: "activate_062", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_062"] }
    ]
  },
  {
    templateId: "tpl_pipeline_063",
    title: "Enterprise Data Pipeline Flow 063",
    description: "Automated end-to-end multi-source customer integration DAG flow #063",
    category: "CRM",
    steps: [
      { id: "extract_063", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_063", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_063"] },
      { id: "resolve_063", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_063"] },
      { id: "activate_063", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_063"] }
    ]
  },
  {
    templateId: "tpl_pipeline_064",
    title: "Enterprise Data Pipeline Flow 064",
    description: "Automated end-to-end multi-source customer integration DAG flow #064",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_064", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_064", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_064"] },
      { id: "resolve_064", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_064"] },
      { id: "activate_064", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_064"] }
    ]
  },
  {
    templateId: "tpl_pipeline_065",
    title: "Enterprise Data Pipeline Flow 065",
    description: "Automated end-to-end multi-source customer integration DAG flow #065",
    category: "BILLING",
    steps: [
      { id: "extract_065", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_065", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_065"] },
      { id: "resolve_065", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_065"] },
      { id: "activate_065", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_065"] }
    ]
  },
  {
    templateId: "tpl_pipeline_066",
    title: "Enterprise Data Pipeline Flow 066",
    description: "Automated end-to-end multi-source customer integration DAG flow #066",
    category: "CRM",
    steps: [
      { id: "extract_066", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_066", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_066"] },
      { id: "resolve_066", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_066"] },
      { id: "activate_066", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_066"] }
    ]
  },
  {
    templateId: "tpl_pipeline_067",
    title: "Enterprise Data Pipeline Flow 067",
    description: "Automated end-to-end multi-source customer integration DAG flow #067",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_067", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_067", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_067"] },
      { id: "resolve_067", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_067"] },
      { id: "activate_067", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_067"] }
    ]
  },
  {
    templateId: "tpl_pipeline_068",
    title: "Enterprise Data Pipeline Flow 068",
    description: "Automated end-to-end multi-source customer integration DAG flow #068",
    category: "BILLING",
    steps: [
      { id: "extract_068", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_068", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_068"] },
      { id: "resolve_068", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_068"] },
      { id: "activate_068", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_068"] }
    ]
  },
  {
    templateId: "tpl_pipeline_069",
    title: "Enterprise Data Pipeline Flow 069",
    description: "Automated end-to-end multi-source customer integration DAG flow #069",
    category: "CRM",
    steps: [
      { id: "extract_069", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_069", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_069"] },
      { id: "resolve_069", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_069"] },
      { id: "activate_069", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_069"] }
    ]
  },
  {
    templateId: "tpl_pipeline_070",
    title: "Enterprise Data Pipeline Flow 070",
    description: "Automated end-to-end multi-source customer integration DAG flow #070",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_070", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_070", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_070"] },
      { id: "resolve_070", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_070"] },
      { id: "activate_070", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_070"] }
    ]
  },
  {
    templateId: "tpl_pipeline_071",
    title: "Enterprise Data Pipeline Flow 071",
    description: "Automated end-to-end multi-source customer integration DAG flow #071",
    category: "BILLING",
    steps: [
      { id: "extract_071", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_071", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_071"] },
      { id: "resolve_071", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_071"] },
      { id: "activate_071", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_071"] }
    ]
  },
  {
    templateId: "tpl_pipeline_072",
    title: "Enterprise Data Pipeline Flow 072",
    description: "Automated end-to-end multi-source customer integration DAG flow #072",
    category: "CRM",
    steps: [
      { id: "extract_072", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_072", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_072"] },
      { id: "resolve_072", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_072"] },
      { id: "activate_072", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_072"] }
    ]
  },
  {
    templateId: "tpl_pipeline_073",
    title: "Enterprise Data Pipeline Flow 073",
    description: "Automated end-to-end multi-source customer integration DAG flow #073",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_073", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_073", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_073"] },
      { id: "resolve_073", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_073"] },
      { id: "activate_073", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_073"] }
    ]
  },
  {
    templateId: "tpl_pipeline_074",
    title: "Enterprise Data Pipeline Flow 074",
    description: "Automated end-to-end multi-source customer integration DAG flow #074",
    category: "BILLING",
    steps: [
      { id: "extract_074", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_074", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_074"] },
      { id: "resolve_074", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_074"] },
      { id: "activate_074", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_074"] }
    ]
  },
  {
    templateId: "tpl_pipeline_075",
    title: "Enterprise Data Pipeline Flow 075",
    description: "Automated end-to-end multi-source customer integration DAG flow #075",
    category: "CRM",
    steps: [
      { id: "extract_075", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_075", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_075"] },
      { id: "resolve_075", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_075"] },
      { id: "activate_075", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_075"] }
    ]
  },
  {
    templateId: "tpl_pipeline_076",
    title: "Enterprise Data Pipeline Flow 076",
    description: "Automated end-to-end multi-source customer integration DAG flow #076",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_076", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_076", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_076"] },
      { id: "resolve_076", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_076"] },
      { id: "activate_076", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_076"] }
    ]
  },
  {
    templateId: "tpl_pipeline_077",
    title: "Enterprise Data Pipeline Flow 077",
    description: "Automated end-to-end multi-source customer integration DAG flow #077",
    category: "BILLING",
    steps: [
      { id: "extract_077", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_077", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_077"] },
      { id: "resolve_077", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_077"] },
      { id: "activate_077", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_077"] }
    ]
  },
  {
    templateId: "tpl_pipeline_078",
    title: "Enterprise Data Pipeline Flow 078",
    description: "Automated end-to-end multi-source customer integration DAG flow #078",
    category: "CRM",
    steps: [
      { id: "extract_078", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_078", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_078"] },
      { id: "resolve_078", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_078"] },
      { id: "activate_078", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_078"] }
    ]
  },
  {
    templateId: "tpl_pipeline_079",
    title: "Enterprise Data Pipeline Flow 079",
    description: "Automated end-to-end multi-source customer integration DAG flow #079",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_079", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_079", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_079"] },
      { id: "resolve_079", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_079"] },
      { id: "activate_079", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_079"] }
    ]
  },
  {
    templateId: "tpl_pipeline_080",
    title: "Enterprise Data Pipeline Flow 080",
    description: "Automated end-to-end multi-source customer integration DAG flow #080",
    category: "BILLING",
    steps: [
      { id: "extract_080", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_080", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_080"] },
      { id: "resolve_080", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_080"] },
      { id: "activate_080", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_080"] }
    ]
  },
  {
    templateId: "tpl_pipeline_081",
    title: "Enterprise Data Pipeline Flow 081",
    description: "Automated end-to-end multi-source customer integration DAG flow #081",
    category: "CRM",
    steps: [
      { id: "extract_081", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_081", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_081"] },
      { id: "resolve_081", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_081"] },
      { id: "activate_081", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_081"] }
    ]
  },
  {
    templateId: "tpl_pipeline_082",
    title: "Enterprise Data Pipeline Flow 082",
    description: "Automated end-to-end multi-source customer integration DAG flow #082",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_082", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_082", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_082"] },
      { id: "resolve_082", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_082"] },
      { id: "activate_082", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_082"] }
    ]
  },
  {
    templateId: "tpl_pipeline_083",
    title: "Enterprise Data Pipeline Flow 083",
    description: "Automated end-to-end multi-source customer integration DAG flow #083",
    category: "BILLING",
    steps: [
      { id: "extract_083", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_083", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_083"] },
      { id: "resolve_083", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_083"] },
      { id: "activate_083", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_083"] }
    ]
  },
  {
    templateId: "tpl_pipeline_084",
    title: "Enterprise Data Pipeline Flow 084",
    description: "Automated end-to-end multi-source customer integration DAG flow #084",
    category: "CRM",
    steps: [
      { id: "extract_084", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_084", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_084"] },
      { id: "resolve_084", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_084"] },
      { id: "activate_084", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_084"] }
    ]
  },
  {
    templateId: "tpl_pipeline_085",
    title: "Enterprise Data Pipeline Flow 085",
    description: "Automated end-to-end multi-source customer integration DAG flow #085",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_085", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_085", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_085"] },
      { id: "resolve_085", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_085"] },
      { id: "activate_085", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_085"] }
    ]
  },
  {
    templateId: "tpl_pipeline_086",
    title: "Enterprise Data Pipeline Flow 086",
    description: "Automated end-to-end multi-source customer integration DAG flow #086",
    category: "BILLING",
    steps: [
      { id: "extract_086", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_086", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_086"] },
      { id: "resolve_086", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_086"] },
      { id: "activate_086", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_086"] }
    ]
  },
  {
    templateId: "tpl_pipeline_087",
    title: "Enterprise Data Pipeline Flow 087",
    description: "Automated end-to-end multi-source customer integration DAG flow #087",
    category: "CRM",
    steps: [
      { id: "extract_087", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_087", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_087"] },
      { id: "resolve_087", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_087"] },
      { id: "activate_087", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_087"] }
    ]
  },
  {
    templateId: "tpl_pipeline_088",
    title: "Enterprise Data Pipeline Flow 088",
    description: "Automated end-to-end multi-source customer integration DAG flow #088",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_088", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_088", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_088"] },
      { id: "resolve_088", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_088"] },
      { id: "activate_088", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_088"] }
    ]
  },
  {
    templateId: "tpl_pipeline_089",
    title: "Enterprise Data Pipeline Flow 089",
    description: "Automated end-to-end multi-source customer integration DAG flow #089",
    category: "BILLING",
    steps: [
      { id: "extract_089", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_089", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_089"] },
      { id: "resolve_089", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_089"] },
      { id: "activate_089", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_089"] }
    ]
  },
  {
    templateId: "tpl_pipeline_090",
    title: "Enterprise Data Pipeline Flow 090",
    description: "Automated end-to-end multi-source customer integration DAG flow #090",
    category: "CRM",
    steps: [
      { id: "extract_090", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_090", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_090"] },
      { id: "resolve_090", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_090"] },
      { id: "activate_090", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_090"] }
    ]
  },
  {
    templateId: "tpl_pipeline_091",
    title: "Enterprise Data Pipeline Flow 091",
    description: "Automated end-to-end multi-source customer integration DAG flow #091",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_091", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_091", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_091"] },
      { id: "resolve_091", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_091"] },
      { id: "activate_091", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_091"] }
    ]
  },
  {
    templateId: "tpl_pipeline_092",
    title: "Enterprise Data Pipeline Flow 092",
    description: "Automated end-to-end multi-source customer integration DAG flow #092",
    category: "BILLING",
    steps: [
      { id: "extract_092", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_092", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_092"] },
      { id: "resolve_092", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_092"] },
      { id: "activate_092", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_092"] }
    ]
  },
  {
    templateId: "tpl_pipeline_093",
    title: "Enterprise Data Pipeline Flow 093",
    description: "Automated end-to-end multi-source customer integration DAG flow #093",
    category: "CRM",
    steps: [
      { id: "extract_093", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_093", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_093"] },
      { id: "resolve_093", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_093"] },
      { id: "activate_093", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_093"] }
    ]
  },
  {
    templateId: "tpl_pipeline_094",
    title: "Enterprise Data Pipeline Flow 094",
    description: "Automated end-to-end multi-source customer integration DAG flow #094",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_094", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_094", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_094"] },
      { id: "resolve_094", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_094"] },
      { id: "activate_094", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_094"] }
    ]
  },
  {
    templateId: "tpl_pipeline_095",
    title: "Enterprise Data Pipeline Flow 095",
    description: "Automated end-to-end multi-source customer integration DAG flow #095",
    category: "BILLING",
    steps: [
      { id: "extract_095", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_095", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_095"] },
      { id: "resolve_095", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_095"] },
      { id: "activate_095", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_095"] }
    ]
  },
  {
    templateId: "tpl_pipeline_096",
    title: "Enterprise Data Pipeline Flow 096",
    description: "Automated end-to-end multi-source customer integration DAG flow #096",
    category: "CRM",
    steps: [
      { id: "extract_096", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_096", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_096"] },
      { id: "resolve_096", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_096"] },
      { id: "activate_096", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_096"] }
    ]
  },
  {
    templateId: "tpl_pipeline_097",
    title: "Enterprise Data Pipeline Flow 097",
    description: "Automated end-to-end multi-source customer integration DAG flow #097",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_097", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_097", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_097"] },
      { id: "resolve_097", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_097"] },
      { id: "activate_097", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_097"] }
    ]
  },
  {
    templateId: "tpl_pipeline_098",
    title: "Enterprise Data Pipeline Flow 098",
    description: "Automated end-to-end multi-source customer integration DAG flow #098",
    category: "BILLING",
    steps: [
      { id: "extract_098", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_098", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_098"] },
      { id: "resolve_098", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_098"] },
      { id: "activate_098", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_098"] }
    ]
  },
  {
    templateId: "tpl_pipeline_099",
    title: "Enterprise Data Pipeline Flow 099",
    description: "Automated end-to-end multi-source customer integration DAG flow #099",
    category: "CRM",
    steps: [
      { id: "extract_099", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_099", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_099"] },
      { id: "resolve_099", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_099"] },
      { id: "activate_099", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_099"] }
    ]
  },
  {
    templateId: "tpl_pipeline_100",
    title: "Enterprise Data Pipeline Flow 100",
    description: "Automated end-to-end multi-source customer integration DAG flow #100",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_100", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_100", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_100"] },
      { id: "resolve_100", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_100"] },
      { id: "activate_100", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_100"] }
    ]
  },
  {
    templateId: "tpl_pipeline_101",
    title: "Enterprise Data Pipeline Flow 101",
    description: "Automated end-to-end multi-source customer integration DAG flow #101",
    category: "BILLING",
    steps: [
      { id: "extract_101", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_101", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_101"] },
      { id: "resolve_101", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_101"] },
      { id: "activate_101", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_101"] }
    ]
  },
  {
    templateId: "tpl_pipeline_102",
    title: "Enterprise Data Pipeline Flow 102",
    description: "Automated end-to-end multi-source customer integration DAG flow #102",
    category: "CRM",
    steps: [
      { id: "extract_102", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_102", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_102"] },
      { id: "resolve_102", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_102"] },
      { id: "activate_102", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_102"] }
    ]
  },
  {
    templateId: "tpl_pipeline_103",
    title: "Enterprise Data Pipeline Flow 103",
    description: "Automated end-to-end multi-source customer integration DAG flow #103",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_103", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_103", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_103"] },
      { id: "resolve_103", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_103"] },
      { id: "activate_103", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_103"] }
    ]
  },
  {
    templateId: "tpl_pipeline_104",
    title: "Enterprise Data Pipeline Flow 104",
    description: "Automated end-to-end multi-source customer integration DAG flow #104",
    category: "BILLING",
    steps: [
      { id: "extract_104", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_104", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_104"] },
      { id: "resolve_104", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_104"] },
      { id: "activate_104", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_104"] }
    ]
  },
  {
    templateId: "tpl_pipeline_105",
    title: "Enterprise Data Pipeline Flow 105",
    description: "Automated end-to-end multi-source customer integration DAG flow #105",
    category: "CRM",
    steps: [
      { id: "extract_105", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_105", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_105"] },
      { id: "resolve_105", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_105"] },
      { id: "activate_105", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_105"] }
    ]
  },
  {
    templateId: "tpl_pipeline_106",
    title: "Enterprise Data Pipeline Flow 106",
    description: "Automated end-to-end multi-source customer integration DAG flow #106",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_106", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_106", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_106"] },
      { id: "resolve_106", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_106"] },
      { id: "activate_106", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_106"] }
    ]
  },
  {
    templateId: "tpl_pipeline_107",
    title: "Enterprise Data Pipeline Flow 107",
    description: "Automated end-to-end multi-source customer integration DAG flow #107",
    category: "BILLING",
    steps: [
      { id: "extract_107", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_107", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_107"] },
      { id: "resolve_107", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_107"] },
      { id: "activate_107", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_107"] }
    ]
  },
  {
    templateId: "tpl_pipeline_108",
    title: "Enterprise Data Pipeline Flow 108",
    description: "Automated end-to-end multi-source customer integration DAG flow #108",
    category: "CRM",
    steps: [
      { id: "extract_108", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_108", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_108"] },
      { id: "resolve_108", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_108"] },
      { id: "activate_108", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_108"] }
    ]
  },
  {
    templateId: "tpl_pipeline_109",
    title: "Enterprise Data Pipeline Flow 109",
    description: "Automated end-to-end multi-source customer integration DAG flow #109",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_109", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_109", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_109"] },
      { id: "resolve_109", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_109"] },
      { id: "activate_109", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_109"] }
    ]
  },
  {
    templateId: "tpl_pipeline_110",
    title: "Enterprise Data Pipeline Flow 110",
    description: "Automated end-to-end multi-source customer integration DAG flow #110",
    category: "BILLING",
    steps: [
      { id: "extract_110", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_110", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_110"] },
      { id: "resolve_110", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_110"] },
      { id: "activate_110", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_110"] }
    ]
  },
  {
    templateId: "tpl_pipeline_111",
    title: "Enterprise Data Pipeline Flow 111",
    description: "Automated end-to-end multi-source customer integration DAG flow #111",
    category: "CRM",
    steps: [
      { id: "extract_111", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_111", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_111"] },
      { id: "resolve_111", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_111"] },
      { id: "activate_111", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_111"] }
    ]
  },
  {
    templateId: "tpl_pipeline_112",
    title: "Enterprise Data Pipeline Flow 112",
    description: "Automated end-to-end multi-source customer integration DAG flow #112",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_112", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_112", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_112"] },
      { id: "resolve_112", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_112"] },
      { id: "activate_112", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_112"] }
    ]
  },
  {
    templateId: "tpl_pipeline_113",
    title: "Enterprise Data Pipeline Flow 113",
    description: "Automated end-to-end multi-source customer integration DAG flow #113",
    category: "BILLING",
    steps: [
      { id: "extract_113", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_113", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_113"] },
      { id: "resolve_113", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_113"] },
      { id: "activate_113", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_113"] }
    ]
  },
  {
    templateId: "tpl_pipeline_114",
    title: "Enterprise Data Pipeline Flow 114",
    description: "Automated end-to-end multi-source customer integration DAG flow #114",
    category: "CRM",
    steps: [
      { id: "extract_114", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_114", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_114"] },
      { id: "resolve_114", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_114"] },
      { id: "activate_114", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_114"] }
    ]
  },
  {
    templateId: "tpl_pipeline_115",
    title: "Enterprise Data Pipeline Flow 115",
    description: "Automated end-to-end multi-source customer integration DAG flow #115",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_115", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_115", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_115"] },
      { id: "resolve_115", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_115"] },
      { id: "activate_115", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_115"] }
    ]
  },
  {
    templateId: "tpl_pipeline_116",
    title: "Enterprise Data Pipeline Flow 116",
    description: "Automated end-to-end multi-source customer integration DAG flow #116",
    category: "BILLING",
    steps: [
      { id: "extract_116", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_116", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_116"] },
      { id: "resolve_116", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_116"] },
      { id: "activate_116", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_116"] }
    ]
  },
  {
    templateId: "tpl_pipeline_117",
    title: "Enterprise Data Pipeline Flow 117",
    description: "Automated end-to-end multi-source customer integration DAG flow #117",
    category: "CRM",
    steps: [
      { id: "extract_117", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_117", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_117"] },
      { id: "resolve_117", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_117"] },
      { id: "activate_117", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_117"] }
    ]
  },
  {
    templateId: "tpl_pipeline_118",
    title: "Enterprise Data Pipeline Flow 118",
    description: "Automated end-to-end multi-source customer integration DAG flow #118",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_118", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_118", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_118"] },
      { id: "resolve_118", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_118"] },
      { id: "activate_118", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_118"] }
    ]
  },
  {
    templateId: "tpl_pipeline_119",
    title: "Enterprise Data Pipeline Flow 119",
    description: "Automated end-to-end multi-source customer integration DAG flow #119",
    category: "BILLING",
    steps: [
      { id: "extract_119", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_119", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_119"] },
      { id: "resolve_119", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_119"] },
      { id: "activate_119", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_119"] }
    ]
  },
  {
    templateId: "tpl_pipeline_120",
    title: "Enterprise Data Pipeline Flow 120",
    description: "Automated end-to-end multi-source customer integration DAG flow #120",
    category: "CRM",
    steps: [
      { id: "extract_120", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_120", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_120"] },
      { id: "resolve_120", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_120"] },
      { id: "activate_120", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_120"] }
    ]
  },
  {
    templateId: "tpl_pipeline_121",
    title: "Enterprise Data Pipeline Flow 121",
    description: "Automated end-to-end multi-source customer integration DAG flow #121",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_121", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_121", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_121"] },
      { id: "resolve_121", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_121"] },
      { id: "activate_121", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_121"] }
    ]
  },
  {
    templateId: "tpl_pipeline_122",
    title: "Enterprise Data Pipeline Flow 122",
    description: "Automated end-to-end multi-source customer integration DAG flow #122",
    category: "BILLING",
    steps: [
      { id: "extract_122", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_122", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_122"] },
      { id: "resolve_122", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_122"] },
      { id: "activate_122", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_122"] }
    ]
  },
  {
    templateId: "tpl_pipeline_123",
    title: "Enterprise Data Pipeline Flow 123",
    description: "Automated end-to-end multi-source customer integration DAG flow #123",
    category: "CRM",
    steps: [
      { id: "extract_123", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_123", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_123"] },
      { id: "resolve_123", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_123"] },
      { id: "activate_123", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_123"] }
    ]
  },
  {
    templateId: "tpl_pipeline_124",
    title: "Enterprise Data Pipeline Flow 124",
    description: "Automated end-to-end multi-source customer integration DAG flow #124",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_124", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_124", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_124"] },
      { id: "resolve_124", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_124"] },
      { id: "activate_124", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_124"] }
    ]
  },
  {
    templateId: "tpl_pipeline_125",
    title: "Enterprise Data Pipeline Flow 125",
    description: "Automated end-to-end multi-source customer integration DAG flow #125",
    category: "BILLING",
    steps: [
      { id: "extract_125", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_125", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_125"] },
      { id: "resolve_125", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_125"] },
      { id: "activate_125", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_125"] }
    ]
  },
  {
    templateId: "tpl_pipeline_126",
    title: "Enterprise Data Pipeline Flow 126",
    description: "Automated end-to-end multi-source customer integration DAG flow #126",
    category: "CRM",
    steps: [
      { id: "extract_126", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_126", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_126"] },
      { id: "resolve_126", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_126"] },
      { id: "activate_126", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_126"] }
    ]
  },
  {
    templateId: "tpl_pipeline_127",
    title: "Enterprise Data Pipeline Flow 127",
    description: "Automated end-to-end multi-source customer integration DAG flow #127",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_127", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_127", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_127"] },
      { id: "resolve_127", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_127"] },
      { id: "activate_127", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_127"] }
    ]
  },
  {
    templateId: "tpl_pipeline_128",
    title: "Enterprise Data Pipeline Flow 128",
    description: "Automated end-to-end multi-source customer integration DAG flow #128",
    category: "BILLING",
    steps: [
      { id: "extract_128", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_128", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_128"] },
      { id: "resolve_128", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_128"] },
      { id: "activate_128", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_128"] }
    ]
  },
  {
    templateId: "tpl_pipeline_129",
    title: "Enterprise Data Pipeline Flow 129",
    description: "Automated end-to-end multi-source customer integration DAG flow #129",
    category: "CRM",
    steps: [
      { id: "extract_129", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_129", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_129"] },
      { id: "resolve_129", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_129"] },
      { id: "activate_129", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_129"] }
    ]
  },
  {
    templateId: "tpl_pipeline_130",
    title: "Enterprise Data Pipeline Flow 130",
    description: "Automated end-to-end multi-source customer integration DAG flow #130",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_130", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_130", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_130"] },
      { id: "resolve_130", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_130"] },
      { id: "activate_130", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_130"] }
    ]
  },
  {
    templateId: "tpl_pipeline_131",
    title: "Enterprise Data Pipeline Flow 131",
    description: "Automated end-to-end multi-source customer integration DAG flow #131",
    category: "BILLING",
    steps: [
      { id: "extract_131", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_131", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_131"] },
      { id: "resolve_131", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_131"] },
      { id: "activate_131", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_131"] }
    ]
  },
  {
    templateId: "tpl_pipeline_132",
    title: "Enterprise Data Pipeline Flow 132",
    description: "Automated end-to-end multi-source customer integration DAG flow #132",
    category: "CRM",
    steps: [
      { id: "extract_132", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_132", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_132"] },
      { id: "resolve_132", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_132"] },
      { id: "activate_132", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_132"] }
    ]
  },
  {
    templateId: "tpl_pipeline_133",
    title: "Enterprise Data Pipeline Flow 133",
    description: "Automated end-to-end multi-source customer integration DAG flow #133",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_133", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_133", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_133"] },
      { id: "resolve_133", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_133"] },
      { id: "activate_133", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_133"] }
    ]
  },
  {
    templateId: "tpl_pipeline_134",
    title: "Enterprise Data Pipeline Flow 134",
    description: "Automated end-to-end multi-source customer integration DAG flow #134",
    category: "BILLING",
    steps: [
      { id: "extract_134", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_134", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_134"] },
      { id: "resolve_134", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_134"] },
      { id: "activate_134", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_134"] }
    ]
  },
  {
    templateId: "tpl_pipeline_135",
    title: "Enterprise Data Pipeline Flow 135",
    description: "Automated end-to-end multi-source customer integration DAG flow #135",
    category: "CRM",
    steps: [
      { id: "extract_135", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_135", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_135"] },
      { id: "resolve_135", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_135"] },
      { id: "activate_135", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_135"] }
    ]
  },
  {
    templateId: "tpl_pipeline_136",
    title: "Enterprise Data Pipeline Flow 136",
    description: "Automated end-to-end multi-source customer integration DAG flow #136",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_136", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_136", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_136"] },
      { id: "resolve_136", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_136"] },
      { id: "activate_136", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_136"] }
    ]
  },
  {
    templateId: "tpl_pipeline_137",
    title: "Enterprise Data Pipeline Flow 137",
    description: "Automated end-to-end multi-source customer integration DAG flow #137",
    category: "BILLING",
    steps: [
      { id: "extract_137", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_137", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_137"] },
      { id: "resolve_137", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_137"] },
      { id: "activate_137", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_137"] }
    ]
  },
  {
    templateId: "tpl_pipeline_138",
    title: "Enterprise Data Pipeline Flow 138",
    description: "Automated end-to-end multi-source customer integration DAG flow #138",
    category: "CRM",
    steps: [
      { id: "extract_138", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_138", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_138"] },
      { id: "resolve_138", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_138"] },
      { id: "activate_138", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_138"] }
    ]
  },
  {
    templateId: "tpl_pipeline_139",
    title: "Enterprise Data Pipeline Flow 139",
    description: "Automated end-to-end multi-source customer integration DAG flow #139",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_139", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_139", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_139"] },
      { id: "resolve_139", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_139"] },
      { id: "activate_139", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_139"] }
    ]
  },
  {
    templateId: "tpl_pipeline_140",
    title: "Enterprise Data Pipeline Flow 140",
    description: "Automated end-to-end multi-source customer integration DAG flow #140",
    category: "BILLING",
    steps: [
      { id: "extract_140", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_140", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_140"] },
      { id: "resolve_140", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_140"] },
      { id: "activate_140", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_140"] }
    ]
  },
  {
    templateId: "tpl_pipeline_141",
    title: "Enterprise Data Pipeline Flow 141",
    description: "Automated end-to-end multi-source customer integration DAG flow #141",
    category: "CRM",
    steps: [
      { id: "extract_141", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_141", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_141"] },
      { id: "resolve_141", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_141"] },
      { id: "activate_141", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_141"] }
    ]
  },
  {
    templateId: "tpl_pipeline_142",
    title: "Enterprise Data Pipeline Flow 142",
    description: "Automated end-to-end multi-source customer integration DAG flow #142",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_142", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_142", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_142"] },
      { id: "resolve_142", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_142"] },
      { id: "activate_142", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_142"] }
    ]
  },
  {
    templateId: "tpl_pipeline_143",
    title: "Enterprise Data Pipeline Flow 143",
    description: "Automated end-to-end multi-source customer integration DAG flow #143",
    category: "BILLING",
    steps: [
      { id: "extract_143", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_143", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_143"] },
      { id: "resolve_143", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_143"] },
      { id: "activate_143", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_143"] }
    ]
  },
  {
    templateId: "tpl_pipeline_144",
    title: "Enterprise Data Pipeline Flow 144",
    description: "Automated end-to-end multi-source customer integration DAG flow #144",
    category: "CRM",
    steps: [
      { id: "extract_144", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_144", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_144"] },
      { id: "resolve_144", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_144"] },
      { id: "activate_144", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_144"] }
    ]
  },
  {
    templateId: "tpl_pipeline_145",
    title: "Enterprise Data Pipeline Flow 145",
    description: "Automated end-to-end multi-source customer integration DAG flow #145",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_145", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_145", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_145"] },
      { id: "resolve_145", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_145"] },
      { id: "activate_145", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_145"] }
    ]
  },
  {
    templateId: "tpl_pipeline_146",
    title: "Enterprise Data Pipeline Flow 146",
    description: "Automated end-to-end multi-source customer integration DAG flow #146",
    category: "BILLING",
    steps: [
      { id: "extract_146", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_146", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_146"] },
      { id: "resolve_146", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_146"] },
      { id: "activate_146", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_146"] }
    ]
  },
  {
    templateId: "tpl_pipeline_147",
    title: "Enterprise Data Pipeline Flow 147",
    description: "Automated end-to-end multi-source customer integration DAG flow #147",
    category: "CRM",
    steps: [
      { id: "extract_147", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_147", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_147"] },
      { id: "resolve_147", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_147"] },
      { id: "activate_147", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_147"] }
    ]
  },
  {
    templateId: "tpl_pipeline_148",
    title: "Enterprise Data Pipeline Flow 148",
    description: "Automated end-to-end multi-source customer integration DAG flow #148",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_148", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_148", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_148"] },
      { id: "resolve_148", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_148"] },
      { id: "activate_148", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_148"] }
    ]
  },
  {
    templateId: "tpl_pipeline_149",
    title: "Enterprise Data Pipeline Flow 149",
    description: "Automated end-to-end multi-source customer integration DAG flow #149",
    category: "BILLING",
    steps: [
      { id: "extract_149", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_149", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_149"] },
      { id: "resolve_149", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_149"] },
      { id: "activate_149", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_149"] }
    ]
  },
  {
    templateId: "tpl_pipeline_150",
    title: "Enterprise Data Pipeline Flow 150",
    description: "Automated end-to-end multi-source customer integration DAG flow #150",
    category: "CRM",
    steps: [
      { id: "extract_150", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_150", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_150"] },
      { id: "resolve_150", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_150"] },
      { id: "activate_150", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_150"] }
    ]
  },
  {
    templateId: "tpl_pipeline_151",
    title: "Enterprise Data Pipeline Flow 151",
    description: "Automated end-to-end multi-source customer integration DAG flow #151",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_151", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_151", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_151"] },
      { id: "resolve_151", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_151"] },
      { id: "activate_151", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_151"] }
    ]
  },
  {
    templateId: "tpl_pipeline_152",
    title: "Enterprise Data Pipeline Flow 152",
    description: "Automated end-to-end multi-source customer integration DAG flow #152",
    category: "BILLING",
    steps: [
      { id: "extract_152", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_152", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_152"] },
      { id: "resolve_152", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_152"] },
      { id: "activate_152", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_152"] }
    ]
  },
  {
    templateId: "tpl_pipeline_153",
    title: "Enterprise Data Pipeline Flow 153",
    description: "Automated end-to-end multi-source customer integration DAG flow #153",
    category: "CRM",
    steps: [
      { id: "extract_153", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_153", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_153"] },
      { id: "resolve_153", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_153"] },
      { id: "activate_153", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_153"] }
    ]
  },
  {
    templateId: "tpl_pipeline_154",
    title: "Enterprise Data Pipeline Flow 154",
    description: "Automated end-to-end multi-source customer integration DAG flow #154",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_154", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_154", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_154"] },
      { id: "resolve_154", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_154"] },
      { id: "activate_154", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_154"] }
    ]
  },
  {
    templateId: "tpl_pipeline_155",
    title: "Enterprise Data Pipeline Flow 155",
    description: "Automated end-to-end multi-source customer integration DAG flow #155",
    category: "BILLING",
    steps: [
      { id: "extract_155", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_155", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_155"] },
      { id: "resolve_155", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_155"] },
      { id: "activate_155", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_155"] }
    ]
  },
  {
    templateId: "tpl_pipeline_156",
    title: "Enterprise Data Pipeline Flow 156",
    description: "Automated end-to-end multi-source customer integration DAG flow #156",
    category: "CRM",
    steps: [
      { id: "extract_156", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_156", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_156"] },
      { id: "resolve_156", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_156"] },
      { id: "activate_156", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_156"] }
    ]
  },
  {
    templateId: "tpl_pipeline_157",
    title: "Enterprise Data Pipeline Flow 157",
    description: "Automated end-to-end multi-source customer integration DAG flow #157",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_157", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_157", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_157"] },
      { id: "resolve_157", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_157"] },
      { id: "activate_157", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_157"] }
    ]
  },
  {
    templateId: "tpl_pipeline_158",
    title: "Enterprise Data Pipeline Flow 158",
    description: "Automated end-to-end multi-source customer integration DAG flow #158",
    category: "BILLING",
    steps: [
      { id: "extract_158", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_158", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_158"] },
      { id: "resolve_158", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_158"] },
      { id: "activate_158", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_158"] }
    ]
  },
  {
    templateId: "tpl_pipeline_159",
    title: "Enterprise Data Pipeline Flow 159",
    description: "Automated end-to-end multi-source customer integration DAG flow #159",
    category: "CRM",
    steps: [
      { id: "extract_159", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_159", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_159"] },
      { id: "resolve_159", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_159"] },
      { id: "activate_159", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_159"] }
    ]
  },
  {
    templateId: "tpl_pipeline_160",
    title: "Enterprise Data Pipeline Flow 160",
    description: "Automated end-to-end multi-source customer integration DAG flow #160",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_160", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_160", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_160"] },
      { id: "resolve_160", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_160"] },
      { id: "activate_160", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_160"] }
    ]
  },
  {
    templateId: "tpl_pipeline_161",
    title: "Enterprise Data Pipeline Flow 161",
    description: "Automated end-to-end multi-source customer integration DAG flow #161",
    category: "BILLING",
    steps: [
      { id: "extract_161", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_161", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_161"] },
      { id: "resolve_161", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_161"] },
      { id: "activate_161", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_161"] }
    ]
  },
  {
    templateId: "tpl_pipeline_162",
    title: "Enterprise Data Pipeline Flow 162",
    description: "Automated end-to-end multi-source customer integration DAG flow #162",
    category: "CRM",
    steps: [
      { id: "extract_162", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_162", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_162"] },
      { id: "resolve_162", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_162"] },
      { id: "activate_162", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_162"] }
    ]
  },
  {
    templateId: "tpl_pipeline_163",
    title: "Enterprise Data Pipeline Flow 163",
    description: "Automated end-to-end multi-source customer integration DAG flow #163",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_163", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_163", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_163"] },
      { id: "resolve_163", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_163"] },
      { id: "activate_163", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_163"] }
    ]
  },
  {
    templateId: "tpl_pipeline_164",
    title: "Enterprise Data Pipeline Flow 164",
    description: "Automated end-to-end multi-source customer integration DAG flow #164",
    category: "BILLING",
    steps: [
      { id: "extract_164", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_164", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_164"] },
      { id: "resolve_164", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_164"] },
      { id: "activate_164", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_164"] }
    ]
  },
  {
    templateId: "tpl_pipeline_165",
    title: "Enterprise Data Pipeline Flow 165",
    description: "Automated end-to-end multi-source customer integration DAG flow #165",
    category: "CRM",
    steps: [
      { id: "extract_165", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_165", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_165"] },
      { id: "resolve_165", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_165"] },
      { id: "activate_165", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_165"] }
    ]
  },
  {
    templateId: "tpl_pipeline_166",
    title: "Enterprise Data Pipeline Flow 166",
    description: "Automated end-to-end multi-source customer integration DAG flow #166",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_166", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_166", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_166"] },
      { id: "resolve_166", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_166"] },
      { id: "activate_166", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_166"] }
    ]
  },
  {
    templateId: "tpl_pipeline_167",
    title: "Enterprise Data Pipeline Flow 167",
    description: "Automated end-to-end multi-source customer integration DAG flow #167",
    category: "BILLING",
    steps: [
      { id: "extract_167", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_167", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_167"] },
      { id: "resolve_167", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_167"] },
      { id: "activate_167", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_167"] }
    ]
  },
  {
    templateId: "tpl_pipeline_168",
    title: "Enterprise Data Pipeline Flow 168",
    description: "Automated end-to-end multi-source customer integration DAG flow #168",
    category: "CRM",
    steps: [
      { id: "extract_168", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_168", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_168"] },
      { id: "resolve_168", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_168"] },
      { id: "activate_168", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_168"] }
    ]
  },
  {
    templateId: "tpl_pipeline_169",
    title: "Enterprise Data Pipeline Flow 169",
    description: "Automated end-to-end multi-source customer integration DAG flow #169",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_169", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_169", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_169"] },
      { id: "resolve_169", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_169"] },
      { id: "activate_169", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_169"] }
    ]
  },
  {
    templateId: "tpl_pipeline_170",
    title: "Enterprise Data Pipeline Flow 170",
    description: "Automated end-to-end multi-source customer integration DAG flow #170",
    category: "BILLING",
    steps: [
      { id: "extract_170", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_170", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_170"] },
      { id: "resolve_170", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_170"] },
      { id: "activate_170", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_170"] }
    ]
  },
  {
    templateId: "tpl_pipeline_171",
    title: "Enterprise Data Pipeline Flow 171",
    description: "Automated end-to-end multi-source customer integration DAG flow #171",
    category: "CRM",
    steps: [
      { id: "extract_171", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_171", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_171"] },
      { id: "resolve_171", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_171"] },
      { id: "activate_171", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_171"] }
    ]
  },
  {
    templateId: "tpl_pipeline_172",
    title: "Enterprise Data Pipeline Flow 172",
    description: "Automated end-to-end multi-source customer integration DAG flow #172",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_172", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_172", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_172"] },
      { id: "resolve_172", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_172"] },
      { id: "activate_172", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_172"] }
    ]
  },
  {
    templateId: "tpl_pipeline_173",
    title: "Enterprise Data Pipeline Flow 173",
    description: "Automated end-to-end multi-source customer integration DAG flow #173",
    category: "BILLING",
    steps: [
      { id: "extract_173", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_173", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_173"] },
      { id: "resolve_173", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_173"] },
      { id: "activate_173", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_173"] }
    ]
  },
  {
    templateId: "tpl_pipeline_174",
    title: "Enterprise Data Pipeline Flow 174",
    description: "Automated end-to-end multi-source customer integration DAG flow #174",
    category: "CRM",
    steps: [
      { id: "extract_174", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_174", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_174"] },
      { id: "resolve_174", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_174"] },
      { id: "activate_174", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_174"] }
    ]
  },
  {
    templateId: "tpl_pipeline_175",
    title: "Enterprise Data Pipeline Flow 175",
    description: "Automated end-to-end multi-source customer integration DAG flow #175",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_175", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_175", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_175"] },
      { id: "resolve_175", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_175"] },
      { id: "activate_175", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_175"] }
    ]
  },
  {
    templateId: "tpl_pipeline_176",
    title: "Enterprise Data Pipeline Flow 176",
    description: "Automated end-to-end multi-source customer integration DAG flow #176",
    category: "BILLING",
    steps: [
      { id: "extract_176", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_176", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_176"] },
      { id: "resolve_176", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_176"] },
      { id: "activate_176", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_176"] }
    ]
  },
  {
    templateId: "tpl_pipeline_177",
    title: "Enterprise Data Pipeline Flow 177",
    description: "Automated end-to-end multi-source customer integration DAG flow #177",
    category: "CRM",
    steps: [
      { id: "extract_177", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_177", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_177"] },
      { id: "resolve_177", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_177"] },
      { id: "activate_177", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_177"] }
    ]
  },
  {
    templateId: "tpl_pipeline_178",
    title: "Enterprise Data Pipeline Flow 178",
    description: "Automated end-to-end multi-source customer integration DAG flow #178",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_178", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_178", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_178"] },
      { id: "resolve_178", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_178"] },
      { id: "activate_178", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_178"] }
    ]
  },
  {
    templateId: "tpl_pipeline_179",
    title: "Enterprise Data Pipeline Flow 179",
    description: "Automated end-to-end multi-source customer integration DAG flow #179",
    category: "BILLING",
    steps: [
      { id: "extract_179", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_179", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_179"] },
      { id: "resolve_179", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_179"] },
      { id: "activate_179", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_179"] }
    ]
  },
  {
    templateId: "tpl_pipeline_180",
    title: "Enterprise Data Pipeline Flow 180",
    description: "Automated end-to-end multi-source customer integration DAG flow #180",
    category: "CRM",
    steps: [
      { id: "extract_180", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_180", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_180"] },
      { id: "resolve_180", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_180"] },
      { id: "activate_180", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_180"] }
    ]
  },
  {
    templateId: "tpl_pipeline_181",
    title: "Enterprise Data Pipeline Flow 181",
    description: "Automated end-to-end multi-source customer integration DAG flow #181",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_181", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_181", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_181"] },
      { id: "resolve_181", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_181"] },
      { id: "activate_181", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_181"] }
    ]
  },
  {
    templateId: "tpl_pipeline_182",
    title: "Enterprise Data Pipeline Flow 182",
    description: "Automated end-to-end multi-source customer integration DAG flow #182",
    category: "BILLING",
    steps: [
      { id: "extract_182", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_182", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_182"] },
      { id: "resolve_182", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_182"] },
      { id: "activate_182", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_182"] }
    ]
  },
  {
    templateId: "tpl_pipeline_183",
    title: "Enterprise Data Pipeline Flow 183",
    description: "Automated end-to-end multi-source customer integration DAG flow #183",
    category: "CRM",
    steps: [
      { id: "extract_183", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_183", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_183"] },
      { id: "resolve_183", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_183"] },
      { id: "activate_183", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_183"] }
    ]
  },
  {
    templateId: "tpl_pipeline_184",
    title: "Enterprise Data Pipeline Flow 184",
    description: "Automated end-to-end multi-source customer integration DAG flow #184",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_184", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_184", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_184"] },
      { id: "resolve_184", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_184"] },
      { id: "activate_184", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_184"] }
    ]
  },
  {
    templateId: "tpl_pipeline_185",
    title: "Enterprise Data Pipeline Flow 185",
    description: "Automated end-to-end multi-source customer integration DAG flow #185",
    category: "BILLING",
    steps: [
      { id: "extract_185", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_185", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_185"] },
      { id: "resolve_185", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_185"] },
      { id: "activate_185", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_185"] }
    ]
  },
  {
    templateId: "tpl_pipeline_186",
    title: "Enterprise Data Pipeline Flow 186",
    description: "Automated end-to-end multi-source customer integration DAG flow #186",
    category: "CRM",
    steps: [
      { id: "extract_186", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_186", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_186"] },
      { id: "resolve_186", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_186"] },
      { id: "activate_186", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_186"] }
    ]
  },
  {
    templateId: "tpl_pipeline_187",
    title: "Enterprise Data Pipeline Flow 187",
    description: "Automated end-to-end multi-source customer integration DAG flow #187",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_187", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_187", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_187"] },
      { id: "resolve_187", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_187"] },
      { id: "activate_187", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_187"] }
    ]
  },
  {
    templateId: "tpl_pipeline_188",
    title: "Enterprise Data Pipeline Flow 188",
    description: "Automated end-to-end multi-source customer integration DAG flow #188",
    category: "BILLING",
    steps: [
      { id: "extract_188", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_188", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_188"] },
      { id: "resolve_188", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_188"] },
      { id: "activate_188", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_188"] }
    ]
  },
  {
    templateId: "tpl_pipeline_189",
    title: "Enterprise Data Pipeline Flow 189",
    description: "Automated end-to-end multi-source customer integration DAG flow #189",
    category: "CRM",
    steps: [
      { id: "extract_189", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_189", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_189"] },
      { id: "resolve_189", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_189"] },
      { id: "activate_189", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_189"] }
    ]
  },
  {
    templateId: "tpl_pipeline_190",
    title: "Enterprise Data Pipeline Flow 190",
    description: "Automated end-to-end multi-source customer integration DAG flow #190",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_190", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_190", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_190"] },
      { id: "resolve_190", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_190"] },
      { id: "activate_190", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_190"] }
    ]
  },
  {
    templateId: "tpl_pipeline_191",
    title: "Enterprise Data Pipeline Flow 191",
    description: "Automated end-to-end multi-source customer integration DAG flow #191",
    category: "BILLING",
    steps: [
      { id: "extract_191", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_191", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_191"] },
      { id: "resolve_191", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_191"] },
      { id: "activate_191", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_191"] }
    ]
  },
  {
    templateId: "tpl_pipeline_192",
    title: "Enterprise Data Pipeline Flow 192",
    description: "Automated end-to-end multi-source customer integration DAG flow #192",
    category: "CRM",
    steps: [
      { id: "extract_192", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_192", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_192"] },
      { id: "resolve_192", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_192"] },
      { id: "activate_192", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_192"] }
    ]
  },
  {
    templateId: "tpl_pipeline_193",
    title: "Enterprise Data Pipeline Flow 193",
    description: "Automated end-to-end multi-source customer integration DAG flow #193",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_193", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_193", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_193"] },
      { id: "resolve_193", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_193"] },
      { id: "activate_193", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_193"] }
    ]
  },
  {
    templateId: "tpl_pipeline_194",
    title: "Enterprise Data Pipeline Flow 194",
    description: "Automated end-to-end multi-source customer integration DAG flow #194",
    category: "BILLING",
    steps: [
      { id: "extract_194", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_194", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_194"] },
      { id: "resolve_194", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_194"] },
      { id: "activate_194", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_194"] }
    ]
  },
  {
    templateId: "tpl_pipeline_195",
    title: "Enterprise Data Pipeline Flow 195",
    description: "Automated end-to-end multi-source customer integration DAG flow #195",
    category: "CRM",
    steps: [
      { id: "extract_195", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_195", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_195"] },
      { id: "resolve_195", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_195"] },
      { id: "activate_195", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_195"] }
    ]
  },
  {
    templateId: "tpl_pipeline_196",
    title: "Enterprise Data Pipeline Flow 196",
    description: "Automated end-to-end multi-source customer integration DAG flow #196",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_196", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_196", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_196"] },
      { id: "resolve_196", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_196"] },
      { id: "activate_196", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_196"] }
    ]
  },
  {
    templateId: "tpl_pipeline_197",
    title: "Enterprise Data Pipeline Flow 197",
    description: "Automated end-to-end multi-source customer integration DAG flow #197",
    category: "BILLING",
    steps: [
      { id: "extract_197", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_197", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_197"] },
      { id: "resolve_197", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_197"] },
      { id: "activate_197", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_197"] }
    ]
  },
  {
    templateId: "tpl_pipeline_198",
    title: "Enterprise Data Pipeline Flow 198",
    description: "Automated end-to-end multi-source customer integration DAG flow #198",
    category: "CRM",
    steps: [
      { id: "extract_198", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_198", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_198"] },
      { id: "resolve_198", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_198"] },
      { id: "activate_198", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_198"] }
    ]
  },
  {
    templateId: "tpl_pipeline_199",
    title: "Enterprise Data Pipeline Flow 199",
    description: "Automated end-to-end multi-source customer integration DAG flow #199",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_199", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_199", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_199"] },
      { id: "resolve_199", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_199"] },
      { id: "activate_199", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_199"] }
    ]
  },
  {
    templateId: "tpl_pipeline_200",
    title: "Enterprise Data Pipeline Flow 200",
    description: "Automated end-to-end multi-source customer integration DAG flow #200",
    category: "BILLING",
    steps: [
      { id: "extract_200", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_200", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_200"] },
      { id: "resolve_200", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_200"] },
      { id: "activate_200", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_200"] }
    ]
  },
  {
    templateId: "tpl_pipeline_201",
    title: "Enterprise Data Pipeline Flow 201",
    description: "Automated end-to-end multi-source customer integration DAG flow #201",
    category: "CRM",
    steps: [
      { id: "extract_201", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_201", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_201"] },
      { id: "resolve_201", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_201"] },
      { id: "activate_201", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_201"] }
    ]
  },
  {
    templateId: "tpl_pipeline_202",
    title: "Enterprise Data Pipeline Flow 202",
    description: "Automated end-to-end multi-source customer integration DAG flow #202",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_202", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_202", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_202"] },
      { id: "resolve_202", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_202"] },
      { id: "activate_202", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_202"] }
    ]
  },
  {
    templateId: "tpl_pipeline_203",
    title: "Enterprise Data Pipeline Flow 203",
    description: "Automated end-to-end multi-source customer integration DAG flow #203",
    category: "BILLING",
    steps: [
      { id: "extract_203", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_203", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_203"] },
      { id: "resolve_203", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_203"] },
      { id: "activate_203", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_203"] }
    ]
  },
  {
    templateId: "tpl_pipeline_204",
    title: "Enterprise Data Pipeline Flow 204",
    description: "Automated end-to-end multi-source customer integration DAG flow #204",
    category: "CRM",
    steps: [
      { id: "extract_204", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_204", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_204"] },
      { id: "resolve_204", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_204"] },
      { id: "activate_204", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_204"] }
    ]
  },
  {
    templateId: "tpl_pipeline_205",
    title: "Enterprise Data Pipeline Flow 205",
    description: "Automated end-to-end multi-source customer integration DAG flow #205",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_205", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_205", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_205"] },
      { id: "resolve_205", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_205"] },
      { id: "activate_205", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_205"] }
    ]
  },
  {
    templateId: "tpl_pipeline_206",
    title: "Enterprise Data Pipeline Flow 206",
    description: "Automated end-to-end multi-source customer integration DAG flow #206",
    category: "BILLING",
    steps: [
      { id: "extract_206", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_206", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_206"] },
      { id: "resolve_206", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_206"] },
      { id: "activate_206", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_206"] }
    ]
  },
  {
    templateId: "tpl_pipeline_207",
    title: "Enterprise Data Pipeline Flow 207",
    description: "Automated end-to-end multi-source customer integration DAG flow #207",
    category: "CRM",
    steps: [
      { id: "extract_207", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_207", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_207"] },
      { id: "resolve_207", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_207"] },
      { id: "activate_207", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_207"] }
    ]
  },
  {
    templateId: "tpl_pipeline_208",
    title: "Enterprise Data Pipeline Flow 208",
    description: "Automated end-to-end multi-source customer integration DAG flow #208",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_208", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_208", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_208"] },
      { id: "resolve_208", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_208"] },
      { id: "activate_208", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_208"] }
    ]
  },
  {
    templateId: "tpl_pipeline_209",
    title: "Enterprise Data Pipeline Flow 209",
    description: "Automated end-to-end multi-source customer integration DAG flow #209",
    category: "BILLING",
    steps: [
      { id: "extract_209", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_209", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_209"] },
      { id: "resolve_209", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_209"] },
      { id: "activate_209", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_209"] }
    ]
  },
  {
    templateId: "tpl_pipeline_210",
    title: "Enterprise Data Pipeline Flow 210",
    description: "Automated end-to-end multi-source customer integration DAG flow #210",
    category: "CRM",
    steps: [
      { id: "extract_210", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_210", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_210"] },
      { id: "resolve_210", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_210"] },
      { id: "activate_210", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_210"] }
    ]
  },
  {
    templateId: "tpl_pipeline_211",
    title: "Enterprise Data Pipeline Flow 211",
    description: "Automated end-to-end multi-source customer integration DAG flow #211",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_211", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_211", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_211"] },
      { id: "resolve_211", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_211"] },
      { id: "activate_211", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_211"] }
    ]
  },
  {
    templateId: "tpl_pipeline_212",
    title: "Enterprise Data Pipeline Flow 212",
    description: "Automated end-to-end multi-source customer integration DAG flow #212",
    category: "BILLING",
    steps: [
      { id: "extract_212", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_212", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_212"] },
      { id: "resolve_212", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_212"] },
      { id: "activate_212", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_212"] }
    ]
  },
  {
    templateId: "tpl_pipeline_213",
    title: "Enterprise Data Pipeline Flow 213",
    description: "Automated end-to-end multi-source customer integration DAG flow #213",
    category: "CRM",
    steps: [
      { id: "extract_213", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_213", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_213"] },
      { id: "resolve_213", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_213"] },
      { id: "activate_213", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_213"] }
    ]
  },
  {
    templateId: "tpl_pipeline_214",
    title: "Enterprise Data Pipeline Flow 214",
    description: "Automated end-to-end multi-source customer integration DAG flow #214",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_214", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_214", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_214"] },
      { id: "resolve_214", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_214"] },
      { id: "activate_214", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_214"] }
    ]
  },
  {
    templateId: "tpl_pipeline_215",
    title: "Enterprise Data Pipeline Flow 215",
    description: "Automated end-to-end multi-source customer integration DAG flow #215",
    category: "BILLING",
    steps: [
      { id: "extract_215", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_215", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_215"] },
      { id: "resolve_215", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_215"] },
      { id: "activate_215", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_215"] }
    ]
  },
  {
    templateId: "tpl_pipeline_216",
    title: "Enterprise Data Pipeline Flow 216",
    description: "Automated end-to-end multi-source customer integration DAG flow #216",
    category: "CRM",
    steps: [
      { id: "extract_216", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_216", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_216"] },
      { id: "resolve_216", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_216"] },
      { id: "activate_216", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_216"] }
    ]
  },
  {
    templateId: "tpl_pipeline_217",
    title: "Enterprise Data Pipeline Flow 217",
    description: "Automated end-to-end multi-source customer integration DAG flow #217",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_217", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_217", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_217"] },
      { id: "resolve_217", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_217"] },
      { id: "activate_217", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_217"] }
    ]
  },
  {
    templateId: "tpl_pipeline_218",
    title: "Enterprise Data Pipeline Flow 218",
    description: "Automated end-to-end multi-source customer integration DAG flow #218",
    category: "BILLING",
    steps: [
      { id: "extract_218", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_218", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_218"] },
      { id: "resolve_218", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_218"] },
      { id: "activate_218", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_218"] }
    ]
  },
  {
    templateId: "tpl_pipeline_219",
    title: "Enterprise Data Pipeline Flow 219",
    description: "Automated end-to-end multi-source customer integration DAG flow #219",
    category: "CRM",
    steps: [
      { id: "extract_219", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_219", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_219"] },
      { id: "resolve_219", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_219"] },
      { id: "activate_219", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_219"] }
    ]
  },
  {
    templateId: "tpl_pipeline_220",
    title: "Enterprise Data Pipeline Flow 220",
    description: "Automated end-to-end multi-source customer integration DAG flow #220",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_220", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_220", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_220"] },
      { id: "resolve_220", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_220"] },
      { id: "activate_220", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_220"] }
    ]
  },
  {
    templateId: "tpl_pipeline_221",
    title: "Enterprise Data Pipeline Flow 221",
    description: "Automated end-to-end multi-source customer integration DAG flow #221",
    category: "BILLING",
    steps: [
      { id: "extract_221", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_221", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_221"] },
      { id: "resolve_221", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_221"] },
      { id: "activate_221", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_221"] }
    ]
  },
  {
    templateId: "tpl_pipeline_222",
    title: "Enterprise Data Pipeline Flow 222",
    description: "Automated end-to-end multi-source customer integration DAG flow #222",
    category: "CRM",
    steps: [
      { id: "extract_222", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_222", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_222"] },
      { id: "resolve_222", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_222"] },
      { id: "activate_222", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_222"] }
    ]
  },
  {
    templateId: "tpl_pipeline_223",
    title: "Enterprise Data Pipeline Flow 223",
    description: "Automated end-to-end multi-source customer integration DAG flow #223",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_223", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_223", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_223"] },
      { id: "resolve_223", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_223"] },
      { id: "activate_223", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_223"] }
    ]
  },
  {
    templateId: "tpl_pipeline_224",
    title: "Enterprise Data Pipeline Flow 224",
    description: "Automated end-to-end multi-source customer integration DAG flow #224",
    category: "BILLING",
    steps: [
      { id: "extract_224", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_224", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_224"] },
      { id: "resolve_224", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_224"] },
      { id: "activate_224", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_224"] }
    ]
  },
  {
    templateId: "tpl_pipeline_225",
    title: "Enterprise Data Pipeline Flow 225",
    description: "Automated end-to-end multi-source customer integration DAG flow #225",
    category: "CRM",
    steps: [
      { id: "extract_225", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_225", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_225"] },
      { id: "resolve_225", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_225"] },
      { id: "activate_225", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_225"] }
    ]
  },
  {
    templateId: "tpl_pipeline_226",
    title: "Enterprise Data Pipeline Flow 226",
    description: "Automated end-to-end multi-source customer integration DAG flow #226",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_226", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_226", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_226"] },
      { id: "resolve_226", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_226"] },
      { id: "activate_226", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_226"] }
    ]
  },
  {
    templateId: "tpl_pipeline_227",
    title: "Enterprise Data Pipeline Flow 227",
    description: "Automated end-to-end multi-source customer integration DAG flow #227",
    category: "BILLING",
    steps: [
      { id: "extract_227", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_227", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_227"] },
      { id: "resolve_227", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_227"] },
      { id: "activate_227", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_227"] }
    ]
  },
  {
    templateId: "tpl_pipeline_228",
    title: "Enterprise Data Pipeline Flow 228",
    description: "Automated end-to-end multi-source customer integration DAG flow #228",
    category: "CRM",
    steps: [
      { id: "extract_228", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_228", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_228"] },
      { id: "resolve_228", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_228"] },
      { id: "activate_228", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_228"] }
    ]
  },
  {
    templateId: "tpl_pipeline_229",
    title: "Enterprise Data Pipeline Flow 229",
    description: "Automated end-to-end multi-source customer integration DAG flow #229",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_229", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_229", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_229"] },
      { id: "resolve_229", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_229"] },
      { id: "activate_229", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_229"] }
    ]
  },
  {
    templateId: "tpl_pipeline_230",
    title: "Enterprise Data Pipeline Flow 230",
    description: "Automated end-to-end multi-source customer integration DAG flow #230",
    category: "BILLING",
    steps: [
      { id: "extract_230", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_230", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_230"] },
      { id: "resolve_230", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_230"] },
      { id: "activate_230", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_230"] }
    ]
  },
  {
    templateId: "tpl_pipeline_231",
    title: "Enterprise Data Pipeline Flow 231",
    description: "Automated end-to-end multi-source customer integration DAG flow #231",
    category: "CRM",
    steps: [
      { id: "extract_231", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_231", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_231"] },
      { id: "resolve_231", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_231"] },
      { id: "activate_231", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_231"] }
    ]
  },
  {
    templateId: "tpl_pipeline_232",
    title: "Enterprise Data Pipeline Flow 232",
    description: "Automated end-to-end multi-source customer integration DAG flow #232",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_232", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_232", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_232"] },
      { id: "resolve_232", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_232"] },
      { id: "activate_232", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_232"] }
    ]
  },
  {
    templateId: "tpl_pipeline_233",
    title: "Enterprise Data Pipeline Flow 233",
    description: "Automated end-to-end multi-source customer integration DAG flow #233",
    category: "BILLING",
    steps: [
      { id: "extract_233", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_233", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_233"] },
      { id: "resolve_233", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_233"] },
      { id: "activate_233", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_233"] }
    ]
  },
  {
    templateId: "tpl_pipeline_234",
    title: "Enterprise Data Pipeline Flow 234",
    description: "Automated end-to-end multi-source customer integration DAG flow #234",
    category: "CRM",
    steps: [
      { id: "extract_234", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_234", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_234"] },
      { id: "resolve_234", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_234"] },
      { id: "activate_234", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_234"] }
    ]
  },
  {
    templateId: "tpl_pipeline_235",
    title: "Enterprise Data Pipeline Flow 235",
    description: "Automated end-to-end multi-source customer integration DAG flow #235",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_235", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_235", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_235"] },
      { id: "resolve_235", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_235"] },
      { id: "activate_235", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_235"] }
    ]
  },
  {
    templateId: "tpl_pipeline_236",
    title: "Enterprise Data Pipeline Flow 236",
    description: "Automated end-to-end multi-source customer integration DAG flow #236",
    category: "BILLING",
    steps: [
      { id: "extract_236", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_236", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_236"] },
      { id: "resolve_236", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_236"] },
      { id: "activate_236", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_236"] }
    ]
  },
  {
    templateId: "tpl_pipeline_237",
    title: "Enterprise Data Pipeline Flow 237",
    description: "Automated end-to-end multi-source customer integration DAG flow #237",
    category: "CRM",
    steps: [
      { id: "extract_237", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_237", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_237"] },
      { id: "resolve_237", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_237"] },
      { id: "activate_237", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_237"] }
    ]
  },
  {
    templateId: "tpl_pipeline_238",
    title: "Enterprise Data Pipeline Flow 238",
    description: "Automated end-to-end multi-source customer integration DAG flow #238",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_238", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_238", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_238"] },
      { id: "resolve_238", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_238"] },
      { id: "activate_238", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_238"] }
    ]
  },
  {
    templateId: "tpl_pipeline_239",
    title: "Enterprise Data Pipeline Flow 239",
    description: "Automated end-to-end multi-source customer integration DAG flow #239",
    category: "BILLING",
    steps: [
      { id: "extract_239", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_239", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_239"] },
      { id: "resolve_239", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_239"] },
      { id: "activate_239", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_239"] }
    ]
  },
  {
    templateId: "tpl_pipeline_240",
    title: "Enterprise Data Pipeline Flow 240",
    description: "Automated end-to-end multi-source customer integration DAG flow #240",
    category: "CRM",
    steps: [
      { id: "extract_240", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_240", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_240"] },
      { id: "resolve_240", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_240"] },
      { id: "activate_240", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_240"] }
    ]
  },
  {
    templateId: "tpl_pipeline_241",
    title: "Enterprise Data Pipeline Flow 241",
    description: "Automated end-to-end multi-source customer integration DAG flow #241",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_241", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_241", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_241"] },
      { id: "resolve_241", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_241"] },
      { id: "activate_241", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_241"] }
    ]
  },
  {
    templateId: "tpl_pipeline_242",
    title: "Enterprise Data Pipeline Flow 242",
    description: "Automated end-to-end multi-source customer integration DAG flow #242",
    category: "BILLING",
    steps: [
      { id: "extract_242", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_242", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_242"] },
      { id: "resolve_242", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_242"] },
      { id: "activate_242", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_242"] }
    ]
  },
  {
    templateId: "tpl_pipeline_243",
    title: "Enterprise Data Pipeline Flow 243",
    description: "Automated end-to-end multi-source customer integration DAG flow #243",
    category: "CRM",
    steps: [
      { id: "extract_243", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_243", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_243"] },
      { id: "resolve_243", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_243"] },
      { id: "activate_243", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_243"] }
    ]
  },
  {
    templateId: "tpl_pipeline_244",
    title: "Enterprise Data Pipeline Flow 244",
    description: "Automated end-to-end multi-source customer integration DAG flow #244",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_244", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_244", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_244"] },
      { id: "resolve_244", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_244"] },
      { id: "activate_244", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_244"] }
    ]
  },
  {
    templateId: "tpl_pipeline_245",
    title: "Enterprise Data Pipeline Flow 245",
    description: "Automated end-to-end multi-source customer integration DAG flow #245",
    category: "BILLING",
    steps: [
      { id: "extract_245", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_245", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_245"] },
      { id: "resolve_245", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_245"] },
      { id: "activate_245", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_245"] }
    ]
  },
  {
    templateId: "tpl_pipeline_246",
    title: "Enterprise Data Pipeline Flow 246",
    description: "Automated end-to-end multi-source customer integration DAG flow #246",
    category: "CRM",
    steps: [
      { id: "extract_246", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_246", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_246"] },
      { id: "resolve_246", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_246"] },
      { id: "activate_246", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_246"] }
    ]
  },
  {
    templateId: "tpl_pipeline_247",
    title: "Enterprise Data Pipeline Flow 247",
    description: "Automated end-to-end multi-source customer integration DAG flow #247",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_247", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_247", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_247"] },
      { id: "resolve_247", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_247"] },
      { id: "activate_247", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_247"] }
    ]
  },
  {
    templateId: "tpl_pipeline_248",
    title: "Enterprise Data Pipeline Flow 248",
    description: "Automated end-to-end multi-source customer integration DAG flow #248",
    category: "BILLING",
    steps: [
      { id: "extract_248", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_248", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_248"] },
      { id: "resolve_248", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_248"] },
      { id: "activate_248", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_248"] }
    ]
  },
  {
    templateId: "tpl_pipeline_249",
    title: "Enterprise Data Pipeline Flow 249",
    description: "Automated end-to-end multi-source customer integration DAG flow #249",
    category: "CRM",
    steps: [
      { id: "extract_249", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_249", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_249"] },
      { id: "resolve_249", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_249"] },
      { id: "activate_249", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_249"] }
    ]
  },
  {
    templateId: "tpl_pipeline_250",
    title: "Enterprise Data Pipeline Flow 250",
    description: "Automated end-to-end multi-source customer integration DAG flow #250",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_250", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_250", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_250"] },
      { id: "resolve_250", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_250"] },
      { id: "activate_250", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_250"] }
    ]
  },
  {
    templateId: "tpl_pipeline_251",
    title: "Enterprise Data Pipeline Flow 251",
    description: "Automated end-to-end multi-source customer integration DAG flow #251",
    category: "BILLING",
    steps: [
      { id: "extract_251", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_251", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_251"] },
      { id: "resolve_251", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_251"] },
      { id: "activate_251", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_251"] }
    ]
  },
  {
    templateId: "tpl_pipeline_252",
    title: "Enterprise Data Pipeline Flow 252",
    description: "Automated end-to-end multi-source customer integration DAG flow #252",
    category: "CRM",
    steps: [
      { id: "extract_252", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_252", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_252"] },
      { id: "resolve_252", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_252"] },
      { id: "activate_252", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_252"] }
    ]
  },
  {
    templateId: "tpl_pipeline_253",
    title: "Enterprise Data Pipeline Flow 253",
    description: "Automated end-to-end multi-source customer integration DAG flow #253",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_253", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_253", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_253"] },
      { id: "resolve_253", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_253"] },
      { id: "activate_253", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_253"] }
    ]
  },
  {
    templateId: "tpl_pipeline_254",
    title: "Enterprise Data Pipeline Flow 254",
    description: "Automated end-to-end multi-source customer integration DAG flow #254",
    category: "BILLING",
    steps: [
      { id: "extract_254", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_254", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_254"] },
      { id: "resolve_254", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_254"] },
      { id: "activate_254", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_254"] }
    ]
  },
  {
    templateId: "tpl_pipeline_255",
    title: "Enterprise Data Pipeline Flow 255",
    description: "Automated end-to-end multi-source customer integration DAG flow #255",
    category: "CRM",
    steps: [
      { id: "extract_255", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_255", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_255"] },
      { id: "resolve_255", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_255"] },
      { id: "activate_255", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_255"] }
    ]
  },
  {
    templateId: "tpl_pipeline_256",
    title: "Enterprise Data Pipeline Flow 256",
    description: "Automated end-to-end multi-source customer integration DAG flow #256",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_256", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_256", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_256"] },
      { id: "resolve_256", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_256"] },
      { id: "activate_256", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_256"] }
    ]
  },
  {
    templateId: "tpl_pipeline_257",
    title: "Enterprise Data Pipeline Flow 257",
    description: "Automated end-to-end multi-source customer integration DAG flow #257",
    category: "BILLING",
    steps: [
      { id: "extract_257", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_257", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_257"] },
      { id: "resolve_257", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_257"] },
      { id: "activate_257", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_257"] }
    ]
  },
  {
    templateId: "tpl_pipeline_258",
    title: "Enterprise Data Pipeline Flow 258",
    description: "Automated end-to-end multi-source customer integration DAG flow #258",
    category: "CRM",
    steps: [
      { id: "extract_258", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_258", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_258"] },
      { id: "resolve_258", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_258"] },
      { id: "activate_258", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_258"] }
    ]
  },
  {
    templateId: "tpl_pipeline_259",
    title: "Enterprise Data Pipeline Flow 259",
    description: "Automated end-to-end multi-source customer integration DAG flow #259",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_259", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_259", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_259"] },
      { id: "resolve_259", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_259"] },
      { id: "activate_259", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_259"] }
    ]
  },
  {
    templateId: "tpl_pipeline_260",
    title: "Enterprise Data Pipeline Flow 260",
    description: "Automated end-to-end multi-source customer integration DAG flow #260",
    category: "BILLING",
    steps: [
      { id: "extract_260", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_260", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_260"] },
      { id: "resolve_260", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_260"] },
      { id: "activate_260", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_260"] }
    ]
  },
  {
    templateId: "tpl_pipeline_261",
    title: "Enterprise Data Pipeline Flow 261",
    description: "Automated end-to-end multi-source customer integration DAG flow #261",
    category: "CRM",
    steps: [
      { id: "extract_261", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_261", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_261"] },
      { id: "resolve_261", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_261"] },
      { id: "activate_261", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_261"] }
    ]
  },
  {
    templateId: "tpl_pipeline_262",
    title: "Enterprise Data Pipeline Flow 262",
    description: "Automated end-to-end multi-source customer integration DAG flow #262",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_262", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_262", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_262"] },
      { id: "resolve_262", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_262"] },
      { id: "activate_262", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_262"] }
    ]
  },
  {
    templateId: "tpl_pipeline_263",
    title: "Enterprise Data Pipeline Flow 263",
    description: "Automated end-to-end multi-source customer integration DAG flow #263",
    category: "BILLING",
    steps: [
      { id: "extract_263", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_263", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_263"] },
      { id: "resolve_263", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_263"] },
      { id: "activate_263", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_263"] }
    ]
  },
  {
    templateId: "tpl_pipeline_264",
    title: "Enterprise Data Pipeline Flow 264",
    description: "Automated end-to-end multi-source customer integration DAG flow #264",
    category: "CRM",
    steps: [
      { id: "extract_264", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_264", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_264"] },
      { id: "resolve_264", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_264"] },
      { id: "activate_264", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_264"] }
    ]
  },
  {
    templateId: "tpl_pipeline_265",
    title: "Enterprise Data Pipeline Flow 265",
    description: "Automated end-to-end multi-source customer integration DAG flow #265",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_265", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_265", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_265"] },
      { id: "resolve_265", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_265"] },
      { id: "activate_265", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_265"] }
    ]
  },
  {
    templateId: "tpl_pipeline_266",
    title: "Enterprise Data Pipeline Flow 266",
    description: "Automated end-to-end multi-source customer integration DAG flow #266",
    category: "BILLING",
    steps: [
      { id: "extract_266", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_266", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_266"] },
      { id: "resolve_266", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_266"] },
      { id: "activate_266", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_266"] }
    ]
  },
  {
    templateId: "tpl_pipeline_267",
    title: "Enterprise Data Pipeline Flow 267",
    description: "Automated end-to-end multi-source customer integration DAG flow #267",
    category: "CRM",
    steps: [
      { id: "extract_267", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_267", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_267"] },
      { id: "resolve_267", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_267"] },
      { id: "activate_267", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_267"] }
    ]
  },
  {
    templateId: "tpl_pipeline_268",
    title: "Enterprise Data Pipeline Flow 268",
    description: "Automated end-to-end multi-source customer integration DAG flow #268",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_268", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_268", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_268"] },
      { id: "resolve_268", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_268"] },
      { id: "activate_268", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_268"] }
    ]
  },
  {
    templateId: "tpl_pipeline_269",
    title: "Enterprise Data Pipeline Flow 269",
    description: "Automated end-to-end multi-source customer integration DAG flow #269",
    category: "BILLING",
    steps: [
      { id: "extract_269", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_269", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_269"] },
      { id: "resolve_269", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_269"] },
      { id: "activate_269", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_269"] }
    ]
  },
  {
    templateId: "tpl_pipeline_270",
    title: "Enterprise Data Pipeline Flow 270",
    description: "Automated end-to-end multi-source customer integration DAG flow #270",
    category: "CRM",
    steps: [
      { id: "extract_270", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_270", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_270"] },
      { id: "resolve_270", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_270"] },
      { id: "activate_270", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_270"] }
    ]
  },
  {
    templateId: "tpl_pipeline_271",
    title: "Enterprise Data Pipeline Flow 271",
    description: "Automated end-to-end multi-source customer integration DAG flow #271",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_271", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_271", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_271"] },
      { id: "resolve_271", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_271"] },
      { id: "activate_271", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_271"] }
    ]
  },
  {
    templateId: "tpl_pipeline_272",
    title: "Enterprise Data Pipeline Flow 272",
    description: "Automated end-to-end multi-source customer integration DAG flow #272",
    category: "BILLING",
    steps: [
      { id: "extract_272", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_272", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_272"] },
      { id: "resolve_272", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_272"] },
      { id: "activate_272", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_272"] }
    ]
  },
  {
    templateId: "tpl_pipeline_273",
    title: "Enterprise Data Pipeline Flow 273",
    description: "Automated end-to-end multi-source customer integration DAG flow #273",
    category: "CRM",
    steps: [
      { id: "extract_273", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_273", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_273"] },
      { id: "resolve_273", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_273"] },
      { id: "activate_273", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_273"] }
    ]
  },
  {
    templateId: "tpl_pipeline_274",
    title: "Enterprise Data Pipeline Flow 274",
    description: "Automated end-to-end multi-source customer integration DAG flow #274",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_274", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_274", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_274"] },
      { id: "resolve_274", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_274"] },
      { id: "activate_274", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_274"] }
    ]
  },
  {
    templateId: "tpl_pipeline_275",
    title: "Enterprise Data Pipeline Flow 275",
    description: "Automated end-to-end multi-source customer integration DAG flow #275",
    category: "BILLING",
    steps: [
      { id: "extract_275", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_275", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_275"] },
      { id: "resolve_275", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_275"] },
      { id: "activate_275", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_275"] }
    ]
  },
  {
    templateId: "tpl_pipeline_276",
    title: "Enterprise Data Pipeline Flow 276",
    description: "Automated end-to-end multi-source customer integration DAG flow #276",
    category: "CRM",
    steps: [
      { id: "extract_276", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_276", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_276"] },
      { id: "resolve_276", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_276"] },
      { id: "activate_276", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_276"] }
    ]
  },
  {
    templateId: "tpl_pipeline_277",
    title: "Enterprise Data Pipeline Flow 277",
    description: "Automated end-to-end multi-source customer integration DAG flow #277",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_277", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_277", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_277"] },
      { id: "resolve_277", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_277"] },
      { id: "activate_277", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_277"] }
    ]
  },
  {
    templateId: "tpl_pipeline_278",
    title: "Enterprise Data Pipeline Flow 278",
    description: "Automated end-to-end multi-source customer integration DAG flow #278",
    category: "BILLING",
    steps: [
      { id: "extract_278", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_278", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_278"] },
      { id: "resolve_278", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_278"] },
      { id: "activate_278", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_278"] }
    ]
  },
  {
    templateId: "tpl_pipeline_279",
    title: "Enterprise Data Pipeline Flow 279",
    description: "Automated end-to-end multi-source customer integration DAG flow #279",
    category: "CRM",
    steps: [
      { id: "extract_279", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_279", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_279"] },
      { id: "resolve_279", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_279"] },
      { id: "activate_279", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_279"] }
    ]
  },
  {
    templateId: "tpl_pipeline_280",
    title: "Enterprise Data Pipeline Flow 280",
    description: "Automated end-to-end multi-source customer integration DAG flow #280",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_280", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_280", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_280"] },
      { id: "resolve_280", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_280"] },
      { id: "activate_280", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_280"] }
    ]
  },
  {
    templateId: "tpl_pipeline_281",
    title: "Enterprise Data Pipeline Flow 281",
    description: "Automated end-to-end multi-source customer integration DAG flow #281",
    category: "BILLING",
    steps: [
      { id: "extract_281", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_281", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_281"] },
      { id: "resolve_281", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_281"] },
      { id: "activate_281", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_281"] }
    ]
  },
  {
    templateId: "tpl_pipeline_282",
    title: "Enterprise Data Pipeline Flow 282",
    description: "Automated end-to-end multi-source customer integration DAG flow #282",
    category: "CRM",
    steps: [
      { id: "extract_282", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_282", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_282"] },
      { id: "resolve_282", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_282"] },
      { id: "activate_282", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_282"] }
    ]
  },
  {
    templateId: "tpl_pipeline_283",
    title: "Enterprise Data Pipeline Flow 283",
    description: "Automated end-to-end multi-source customer integration DAG flow #283",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_283", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_283", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_283"] },
      { id: "resolve_283", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_283"] },
      { id: "activate_283", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_283"] }
    ]
  },
  {
    templateId: "tpl_pipeline_284",
    title: "Enterprise Data Pipeline Flow 284",
    description: "Automated end-to-end multi-source customer integration DAG flow #284",
    category: "BILLING",
    steps: [
      { id: "extract_284", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_284", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_284"] },
      { id: "resolve_284", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_284"] },
      { id: "activate_284", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_284"] }
    ]
  },
  {
    templateId: "tpl_pipeline_285",
    title: "Enterprise Data Pipeline Flow 285",
    description: "Automated end-to-end multi-source customer integration DAG flow #285",
    category: "CRM",
    steps: [
      { id: "extract_285", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_285", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_285"] },
      { id: "resolve_285", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_285"] },
      { id: "activate_285", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_285"] }
    ]
  },
  {
    templateId: "tpl_pipeline_286",
    title: "Enterprise Data Pipeline Flow 286",
    description: "Automated end-to-end multi-source customer integration DAG flow #286",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_286", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_286", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_286"] },
      { id: "resolve_286", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_286"] },
      { id: "activate_286", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_286"] }
    ]
  },
  {
    templateId: "tpl_pipeline_287",
    title: "Enterprise Data Pipeline Flow 287",
    description: "Automated end-to-end multi-source customer integration DAG flow #287",
    category: "BILLING",
    steps: [
      { id: "extract_287", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_287", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_287"] },
      { id: "resolve_287", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_287"] },
      { id: "activate_287", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_287"] }
    ]
  },
  {
    templateId: "tpl_pipeline_288",
    title: "Enterprise Data Pipeline Flow 288",
    description: "Automated end-to-end multi-source customer integration DAG flow #288",
    category: "CRM",
    steps: [
      { id: "extract_288", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_288", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_288"] },
      { id: "resolve_288", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_288"] },
      { id: "activate_288", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_288"] }
    ]
  },
  {
    templateId: "tpl_pipeline_289",
    title: "Enterprise Data Pipeline Flow 289",
    description: "Automated end-to-end multi-source customer integration DAG flow #289",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_289", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_289", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_289"] },
      { id: "resolve_289", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_289"] },
      { id: "activate_289", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_289"] }
    ]
  },
  {
    templateId: "tpl_pipeline_290",
    title: "Enterprise Data Pipeline Flow 290",
    description: "Automated end-to-end multi-source customer integration DAG flow #290",
    category: "BILLING",
    steps: [
      { id: "extract_290", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_290", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_290"] },
      { id: "resolve_290", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_290"] },
      { id: "activate_290", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_290"] }
    ]
  },
  {
    templateId: "tpl_pipeline_291",
    title: "Enterprise Data Pipeline Flow 291",
    description: "Automated end-to-end multi-source customer integration DAG flow #291",
    category: "CRM",
    steps: [
      { id: "extract_291", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_291", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_291"] },
      { id: "resolve_291", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_291"] },
      { id: "activate_291", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_291"] }
    ]
  },
  {
    templateId: "tpl_pipeline_292",
    title: "Enterprise Data Pipeline Flow 292",
    description: "Automated end-to-end multi-source customer integration DAG flow #292",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_292", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_292", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_292"] },
      { id: "resolve_292", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_292"] },
      { id: "activate_292", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_292"] }
    ]
  },
  {
    templateId: "tpl_pipeline_293",
    title: "Enterprise Data Pipeline Flow 293",
    description: "Automated end-to-end multi-source customer integration DAG flow #293",
    category: "BILLING",
    steps: [
      { id: "extract_293", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_293", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_293"] },
      { id: "resolve_293", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_293"] },
      { id: "activate_293", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_293"] }
    ]
  },
  {
    templateId: "tpl_pipeline_294",
    title: "Enterprise Data Pipeline Flow 294",
    description: "Automated end-to-end multi-source customer integration DAG flow #294",
    category: "CRM",
    steps: [
      { id: "extract_294", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_294", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_294"] },
      { id: "resolve_294", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_294"] },
      { id: "activate_294", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_294"] }
    ]
  },
  {
    templateId: "tpl_pipeline_295",
    title: "Enterprise Data Pipeline Flow 295",
    description: "Automated end-to-end multi-source customer integration DAG flow #295",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_295", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_295", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_295"] },
      { id: "resolve_295", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_295"] },
      { id: "activate_295", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_295"] }
    ]
  },
  {
    templateId: "tpl_pipeline_296",
    title: "Enterprise Data Pipeline Flow 296",
    description: "Automated end-to-end multi-source customer integration DAG flow #296",
    category: "BILLING",
    steps: [
      { id: "extract_296", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_296", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_296"] },
      { id: "resolve_296", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_296"] },
      { id: "activate_296", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_296"] }
    ]
  },
  {
    templateId: "tpl_pipeline_297",
    title: "Enterprise Data Pipeline Flow 297",
    description: "Automated end-to-end multi-source customer integration DAG flow #297",
    category: "CRM",
    steps: [
      { id: "extract_297", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_297", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_297"] },
      { id: "resolve_297", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_297"] },
      { id: "activate_297", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_297"] }
    ]
  },
  {
    templateId: "tpl_pipeline_298",
    title: "Enterprise Data Pipeline Flow 298",
    description: "Automated end-to-end multi-source customer integration DAG flow #298",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_298", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_298", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_298"] },
      { id: "resolve_298", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_298"] },
      { id: "activate_298", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_298"] }
    ]
  },
  {
    templateId: "tpl_pipeline_299",
    title: "Enterprise Data Pipeline Flow 299",
    description: "Automated end-to-end multi-source customer integration DAG flow #299",
    category: "BILLING",
    steps: [
      { id: "extract_299", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_299", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_299"] },
      { id: "resolve_299", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_299"] },
      { id: "activate_299", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_299"] }
    ]
  },
  {
    templateId: "tpl_pipeline_300",
    title: "Enterprise Data Pipeline Flow 300",
    description: "Automated end-to-end multi-source customer integration DAG flow #300",
    category: "CRM",
    steps: [
      { id: "extract_300", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_300", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_300"] },
      { id: "resolve_300", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_300"] },
      { id: "activate_300", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_300"] }
    ]
  },
  {
    templateId: "tpl_pipeline_301",
    title: "Enterprise Data Pipeline Flow 301",
    description: "Automated end-to-end multi-source customer integration DAG flow #301",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_301", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_301", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_301"] },
      { id: "resolve_301", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_301"] },
      { id: "activate_301", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_301"] }
    ]
  },
  {
    templateId: "tpl_pipeline_302",
    title: "Enterprise Data Pipeline Flow 302",
    description: "Automated end-to-end multi-source customer integration DAG flow #302",
    category: "BILLING",
    steps: [
      { id: "extract_302", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_302", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_302"] },
      { id: "resolve_302", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_302"] },
      { id: "activate_302", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_302"] }
    ]
  },
  {
    templateId: "tpl_pipeline_303",
    title: "Enterprise Data Pipeline Flow 303",
    description: "Automated end-to-end multi-source customer integration DAG flow #303",
    category: "CRM",
    steps: [
      { id: "extract_303", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_303", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_303"] },
      { id: "resolve_303", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_303"] },
      { id: "activate_303", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_303"] }
    ]
  },
  {
    templateId: "tpl_pipeline_304",
    title: "Enterprise Data Pipeline Flow 304",
    description: "Automated end-to-end multi-source customer integration DAG flow #304",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_304", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_304", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_304"] },
      { id: "resolve_304", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_304"] },
      { id: "activate_304", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_304"] }
    ]
  },
  {
    templateId: "tpl_pipeline_305",
    title: "Enterprise Data Pipeline Flow 305",
    description: "Automated end-to-end multi-source customer integration DAG flow #305",
    category: "BILLING",
    steps: [
      { id: "extract_305", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_305", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_305"] },
      { id: "resolve_305", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_305"] },
      { id: "activate_305", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_305"] }
    ]
  },
  {
    templateId: "tpl_pipeline_306",
    title: "Enterprise Data Pipeline Flow 306",
    description: "Automated end-to-end multi-source customer integration DAG flow #306",
    category: "CRM",
    steps: [
      { id: "extract_306", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_306", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_306"] },
      { id: "resolve_306", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_306"] },
      { id: "activate_306", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_306"] }
    ]
  },
  {
    templateId: "tpl_pipeline_307",
    title: "Enterprise Data Pipeline Flow 307",
    description: "Automated end-to-end multi-source customer integration DAG flow #307",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_307", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_307", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_307"] },
      { id: "resolve_307", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_307"] },
      { id: "activate_307", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_307"] }
    ]
  },
  {
    templateId: "tpl_pipeline_308",
    title: "Enterprise Data Pipeline Flow 308",
    description: "Automated end-to-end multi-source customer integration DAG flow #308",
    category: "BILLING",
    steps: [
      { id: "extract_308", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_308", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_308"] },
      { id: "resolve_308", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_308"] },
      { id: "activate_308", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_308"] }
    ]
  },
  {
    templateId: "tpl_pipeline_309",
    title: "Enterprise Data Pipeline Flow 309",
    description: "Automated end-to-end multi-source customer integration DAG flow #309",
    category: "CRM",
    steps: [
      { id: "extract_309", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_309", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_309"] },
      { id: "resolve_309", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_309"] },
      { id: "activate_309", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_309"] }
    ]
  },
  {
    templateId: "tpl_pipeline_310",
    title: "Enterprise Data Pipeline Flow 310",
    description: "Automated end-to-end multi-source customer integration DAG flow #310",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_310", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_310", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_310"] },
      { id: "resolve_310", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_310"] },
      { id: "activate_310", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_310"] }
    ]
  },
  {
    templateId: "tpl_pipeline_311",
    title: "Enterprise Data Pipeline Flow 311",
    description: "Automated end-to-end multi-source customer integration DAG flow #311",
    category: "BILLING",
    steps: [
      { id: "extract_311", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_311", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_311"] },
      { id: "resolve_311", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_311"] },
      { id: "activate_311", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_311"] }
    ]
  },
  {
    templateId: "tpl_pipeline_312",
    title: "Enterprise Data Pipeline Flow 312",
    description: "Automated end-to-end multi-source customer integration DAG flow #312",
    category: "CRM",
    steps: [
      { id: "extract_312", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_312", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_312"] },
      { id: "resolve_312", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_312"] },
      { id: "activate_312", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_312"] }
    ]
  },
  {
    templateId: "tpl_pipeline_313",
    title: "Enterprise Data Pipeline Flow 313",
    description: "Automated end-to-end multi-source customer integration DAG flow #313",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_313", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_313", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_313"] },
      { id: "resolve_313", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_313"] },
      { id: "activate_313", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_313"] }
    ]
  },
  {
    templateId: "tpl_pipeline_314",
    title: "Enterprise Data Pipeline Flow 314",
    description: "Automated end-to-end multi-source customer integration DAG flow #314",
    category: "BILLING",
    steps: [
      { id: "extract_314", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_314", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_314"] },
      { id: "resolve_314", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_314"] },
      { id: "activate_314", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_314"] }
    ]
  },
  {
    templateId: "tpl_pipeline_315",
    title: "Enterprise Data Pipeline Flow 315",
    description: "Automated end-to-end multi-source customer integration DAG flow #315",
    category: "CRM",
    steps: [
      { id: "extract_315", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_315", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_315"] },
      { id: "resolve_315", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_315"] },
      { id: "activate_315", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_315"] }
    ]
  },
  {
    templateId: "tpl_pipeline_316",
    title: "Enterprise Data Pipeline Flow 316",
    description: "Automated end-to-end multi-source customer integration DAG flow #316",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_316", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_316", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_316"] },
      { id: "resolve_316", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_316"] },
      { id: "activate_316", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_316"] }
    ]
  },
  {
    templateId: "tpl_pipeline_317",
    title: "Enterprise Data Pipeline Flow 317",
    description: "Automated end-to-end multi-source customer integration DAG flow #317",
    category: "BILLING",
    steps: [
      { id: "extract_317", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_317", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_317"] },
      { id: "resolve_317", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_317"] },
      { id: "activate_317", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_317"] }
    ]
  },
  {
    templateId: "tpl_pipeline_318",
    title: "Enterprise Data Pipeline Flow 318",
    description: "Automated end-to-end multi-source customer integration DAG flow #318",
    category: "CRM",
    steps: [
      { id: "extract_318", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_318", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_318"] },
      { id: "resolve_318", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_318"] },
      { id: "activate_318", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_318"] }
    ]
  },
  {
    templateId: "tpl_pipeline_319",
    title: "Enterprise Data Pipeline Flow 319",
    description: "Automated end-to-end multi-source customer integration DAG flow #319",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_319", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_319", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_319"] },
      { id: "resolve_319", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_319"] },
      { id: "activate_319", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_319"] }
    ]
  },
  {
    templateId: "tpl_pipeline_320",
    title: "Enterprise Data Pipeline Flow 320",
    description: "Automated end-to-end multi-source customer integration DAG flow #320",
    category: "BILLING",
    steps: [
      { id: "extract_320", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_320", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_320"] },
      { id: "resolve_320", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_320"] },
      { id: "activate_320", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_320"] }
    ]
  },
  {
    templateId: "tpl_pipeline_321",
    title: "Enterprise Data Pipeline Flow 321",
    description: "Automated end-to-end multi-source customer integration DAG flow #321",
    category: "CRM",
    steps: [
      { id: "extract_321", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_321", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_321"] },
      { id: "resolve_321", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_321"] },
      { id: "activate_321", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_321"] }
    ]
  },
  {
    templateId: "tpl_pipeline_322",
    title: "Enterprise Data Pipeline Flow 322",
    description: "Automated end-to-end multi-source customer integration DAG flow #322",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_322", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_322", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_322"] },
      { id: "resolve_322", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_322"] },
      { id: "activate_322", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_322"] }
    ]
  },
  {
    templateId: "tpl_pipeline_323",
    title: "Enterprise Data Pipeline Flow 323",
    description: "Automated end-to-end multi-source customer integration DAG flow #323",
    category: "BILLING",
    steps: [
      { id: "extract_323", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_323", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_323"] },
      { id: "resolve_323", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_323"] },
      { id: "activate_323", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_323"] }
    ]
  },
  {
    templateId: "tpl_pipeline_324",
    title: "Enterprise Data Pipeline Flow 324",
    description: "Automated end-to-end multi-source customer integration DAG flow #324",
    category: "CRM",
    steps: [
      { id: "extract_324", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_324", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_324"] },
      { id: "resolve_324", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_324"] },
      { id: "activate_324", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_324"] }
    ]
  },
  {
    templateId: "tpl_pipeline_325",
    title: "Enterprise Data Pipeline Flow 325",
    description: "Automated end-to-end multi-source customer integration DAG flow #325",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_325", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_325", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_325"] },
      { id: "resolve_325", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_325"] },
      { id: "activate_325", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_325"] }
    ]
  },
  {
    templateId: "tpl_pipeline_326",
    title: "Enterprise Data Pipeline Flow 326",
    description: "Automated end-to-end multi-source customer integration DAG flow #326",
    category: "BILLING",
    steps: [
      { id: "extract_326", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_326", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_326"] },
      { id: "resolve_326", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_326"] },
      { id: "activate_326", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_326"] }
    ]
  },
  {
    templateId: "tpl_pipeline_327",
    title: "Enterprise Data Pipeline Flow 327",
    description: "Automated end-to-end multi-source customer integration DAG flow #327",
    category: "CRM",
    steps: [
      { id: "extract_327", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_327", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_327"] },
      { id: "resolve_327", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_327"] },
      { id: "activate_327", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_327"] }
    ]
  },
  {
    templateId: "tpl_pipeline_328",
    title: "Enterprise Data Pipeline Flow 328",
    description: "Automated end-to-end multi-source customer integration DAG flow #328",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_328", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_328", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_328"] },
      { id: "resolve_328", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_328"] },
      { id: "activate_328", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_328"] }
    ]
  },
  {
    templateId: "tpl_pipeline_329",
    title: "Enterprise Data Pipeline Flow 329",
    description: "Automated end-to-end multi-source customer integration DAG flow #329",
    category: "BILLING",
    steps: [
      { id: "extract_329", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_329", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_329"] },
      { id: "resolve_329", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_329"] },
      { id: "activate_329", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_329"] }
    ]
  },
  {
    templateId: "tpl_pipeline_330",
    title: "Enterprise Data Pipeline Flow 330",
    description: "Automated end-to-end multi-source customer integration DAG flow #330",
    category: "CRM",
    steps: [
      { id: "extract_330", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_330", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_330"] },
      { id: "resolve_330", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_330"] },
      { id: "activate_330", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_330"] }
    ]
  },
  {
    templateId: "tpl_pipeline_331",
    title: "Enterprise Data Pipeline Flow 331",
    description: "Automated end-to-end multi-source customer integration DAG flow #331",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_331", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_331", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_331"] },
      { id: "resolve_331", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_331"] },
      { id: "activate_331", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_331"] }
    ]
  },
  {
    templateId: "tpl_pipeline_332",
    title: "Enterprise Data Pipeline Flow 332",
    description: "Automated end-to-end multi-source customer integration DAG flow #332",
    category: "BILLING",
    steps: [
      { id: "extract_332", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_332", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_332"] },
      { id: "resolve_332", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_332"] },
      { id: "activate_332", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_332"] }
    ]
  },
  {
    templateId: "tpl_pipeline_333",
    title: "Enterprise Data Pipeline Flow 333",
    description: "Automated end-to-end multi-source customer integration DAG flow #333",
    category: "CRM",
    steps: [
      { id: "extract_333", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_333", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_333"] },
      { id: "resolve_333", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_333"] },
      { id: "activate_333", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_333"] }
    ]
  },
  {
    templateId: "tpl_pipeline_334",
    title: "Enterprise Data Pipeline Flow 334",
    description: "Automated end-to-end multi-source customer integration DAG flow #334",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_334", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_334", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_334"] },
      { id: "resolve_334", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_334"] },
      { id: "activate_334", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_334"] }
    ]
  },
  {
    templateId: "tpl_pipeline_335",
    title: "Enterprise Data Pipeline Flow 335",
    description: "Automated end-to-end multi-source customer integration DAG flow #335",
    category: "BILLING",
    steps: [
      { id: "extract_335", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_335", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_335"] },
      { id: "resolve_335", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_335"] },
      { id: "activate_335", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_335"] }
    ]
  },
  {
    templateId: "tpl_pipeline_336",
    title: "Enterprise Data Pipeline Flow 336",
    description: "Automated end-to-end multi-source customer integration DAG flow #336",
    category: "CRM",
    steps: [
      { id: "extract_336", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_336", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_336"] },
      { id: "resolve_336", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_336"] },
      { id: "activate_336", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_336"] }
    ]
  },
  {
    templateId: "tpl_pipeline_337",
    title: "Enterprise Data Pipeline Flow 337",
    description: "Automated end-to-end multi-source customer integration DAG flow #337",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_337", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_337", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_337"] },
      { id: "resolve_337", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_337"] },
      { id: "activate_337", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_337"] }
    ]
  },
  {
    templateId: "tpl_pipeline_338",
    title: "Enterprise Data Pipeline Flow 338",
    description: "Automated end-to-end multi-source customer integration DAG flow #338",
    category: "BILLING",
    steps: [
      { id: "extract_338", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_338", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_338"] },
      { id: "resolve_338", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_338"] },
      { id: "activate_338", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_338"] }
    ]
  },
  {
    templateId: "tpl_pipeline_339",
    title: "Enterprise Data Pipeline Flow 339",
    description: "Automated end-to-end multi-source customer integration DAG flow #339",
    category: "CRM",
    steps: [
      { id: "extract_339", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_339", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_339"] },
      { id: "resolve_339", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_339"] },
      { id: "activate_339", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_339"] }
    ]
  },
  {
    templateId: "tpl_pipeline_340",
    title: "Enterprise Data Pipeline Flow 340",
    description: "Automated end-to-end multi-source customer integration DAG flow #340",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_340", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_340", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_340"] },
      { id: "resolve_340", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_340"] },
      { id: "activate_340", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_340"] }
    ]
  },
  {
    templateId: "tpl_pipeline_341",
    title: "Enterprise Data Pipeline Flow 341",
    description: "Automated end-to-end multi-source customer integration DAG flow #341",
    category: "BILLING",
    steps: [
      { id: "extract_341", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_341", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_341"] },
      { id: "resolve_341", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_341"] },
      { id: "activate_341", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_341"] }
    ]
  },
  {
    templateId: "tpl_pipeline_342",
    title: "Enterprise Data Pipeline Flow 342",
    description: "Automated end-to-end multi-source customer integration DAG flow #342",
    category: "CRM",
    steps: [
      { id: "extract_342", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_342", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_342"] },
      { id: "resolve_342", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_342"] },
      { id: "activate_342", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_342"] }
    ]
  },
  {
    templateId: "tpl_pipeline_343",
    title: "Enterprise Data Pipeline Flow 343",
    description: "Automated end-to-end multi-source customer integration DAG flow #343",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_343", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_343", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_343"] },
      { id: "resolve_343", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_343"] },
      { id: "activate_343", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_343"] }
    ]
  },
  {
    templateId: "tpl_pipeline_344",
    title: "Enterprise Data Pipeline Flow 344",
    description: "Automated end-to-end multi-source customer integration DAG flow #344",
    category: "BILLING",
    steps: [
      { id: "extract_344", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_344", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_344"] },
      { id: "resolve_344", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_344"] },
      { id: "activate_344", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_344"] }
    ]
  },
  {
    templateId: "tpl_pipeline_345",
    title: "Enterprise Data Pipeline Flow 345",
    description: "Automated end-to-end multi-source customer integration DAG flow #345",
    category: "CRM",
    steps: [
      { id: "extract_345", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_345", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_345"] },
      { id: "resolve_345", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_345"] },
      { id: "activate_345", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_345"] }
    ]
  },
  {
    templateId: "tpl_pipeline_346",
    title: "Enterprise Data Pipeline Flow 346",
    description: "Automated end-to-end multi-source customer integration DAG flow #346",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_346", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_346", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_346"] },
      { id: "resolve_346", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_346"] },
      { id: "activate_346", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_346"] }
    ]
  },
  {
    templateId: "tpl_pipeline_347",
    title: "Enterprise Data Pipeline Flow 347",
    description: "Automated end-to-end multi-source customer integration DAG flow #347",
    category: "BILLING",
    steps: [
      { id: "extract_347", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_347", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_347"] },
      { id: "resolve_347", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_347"] },
      { id: "activate_347", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_347"] }
    ]
  },
  {
    templateId: "tpl_pipeline_348",
    title: "Enterprise Data Pipeline Flow 348",
    description: "Automated end-to-end multi-source customer integration DAG flow #348",
    category: "CRM",
    steps: [
      { id: "extract_348", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_348", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_348"] },
      { id: "resolve_348", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_348"] },
      { id: "activate_348", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_348"] }
    ]
  },
  {
    templateId: "tpl_pipeline_349",
    title: "Enterprise Data Pipeline Flow 349",
    description: "Automated end-to-end multi-source customer integration DAG flow #349",
    category: "E-COMMERCE",
    steps: [
      { id: "extract_349", name: "Extract Source Records", type: "EXTRACT", config: { batchSize: 2000 }, upstream: [] },
      { id: "validate_349", name: "Schema Validation", type: "VALIDATE", config: { strictMode: true }, upstream: ["extract_349"] },
      { id: "resolve_349", name: "Identity Graph Resolution", type: "RESOLVE", config: { strategy: "PROBABILISTIC" }, upstream: ["validate_349"] },
      { id: "activate_349", name: "Downstream Sync", type: "ACTIVATE", config: { target: "KLAVIYO" }, upstream: ["resolve_349"] }
    ]
  },
];
