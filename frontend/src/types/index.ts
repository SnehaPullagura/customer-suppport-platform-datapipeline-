export type UserRole =
  | 'PLATFORM_ADMIN'
  | 'DATA_ENGINEER'
  | 'DATA_ANALYST'
  | 'DATA_SCIENTIST'
  | 'MARKETING_USER'
  | 'BUSINESS_USER'
  | 'READ_ONLY_USER';

export interface User {
  id: string;
  email: string;
  full_name: string;
  role: UserRole;
  is_superuser: boolean;
  permissions?: string[];
}

export interface DataSource {
  id: string;
  name: string;
  source_type: string;
  owner: string;
  is_enabled: boolean;
  health_status: 'HEALTHY' | 'DEGRADED' | 'UNHEALTHY' | 'UNKNOWN';
  last_synced_at: string | null;
  created_at: string;
}

export interface CustomerProfileSummary {
  customer_id: string;
  email: string;
  phone: string;
  first_name: string;
  last_name: string;
  full_name: string;
  lifetime_value: number;
  total_orders_count: number;
  status: string;
  last_seen_at: string;
}

export interface Customer360View {
  customer_id: string;
  status: string;
  identifiers: Array<{ type: string; value: string; confidence: number; source: string }>;
  profile: {
    first_name: string;
    last_name: string;
    full_name: string;
    email: string;
    phone: string;
    first_seen: string;
    last_seen: string;
  };
  commercial: {
    lifetime_value: number;
    total_orders: number;
    average_order_value: number;
    rfm_score: string;
    rfm_segment: string;
    engagement_score: number;
    churn_risk_score: number;
  };
  locations: Array<{ country: string; region: string; city: string; is_primary: boolean }>;
  devices: Array<{ device_id: string; device_type: string; browser?: string; os?: string; last_seen?: string }>;
  preferences: {
    preferred_language: string;
    preferred_currency: string;
    email_subscription: boolean;
    sms_subscription: boolean;
    push_subscription: boolean;
    interest_categories: string[];
  };
  active_segments: string[];
}

export interface JourneyEvent {
  event_id: string;
  event_type: string;
  timestamp: string;
  source: string;
  properties: Record<string, any>;
}

export interface Pipeline {
  id: string;
  name: string;
  description: string;
  status: string;
  version: number;
  steps_count: number;
  created_at: string;
}

export interface Segment {
  id: string;
  name: string;
  description: string;
  segment_type: string;
  member_count: number;
  rule_expression: Record<string, any>;
  last_recalculated_at: string | null;
  created_at: string;
}

export interface ActivationDestination {
  id: string;
  name: string;
  type: string;
  target_url?: string;
  http_method?: string;
  batch_size: number;
  is_active: boolean;
}

export interface QualityScore {
  id: string;
  dataset_name: string;
  overall_score: number;
  status: string;
  total_records: number;
  evaluated_at: string;
}
