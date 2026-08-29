/**
 * API Service Client for Enterprise CDP Backend
 */

const BASE_URL = '/api/v1';

export class ApiClient {
  private static token: string | null = localStorage.getItem('cdp_access_token');

  static setToken(token: string | null) {
    this.token = token;
    if (token) {
      localStorage.setItem('cdp_access_token', token);
    } else {
      localStorage.removeItem('cdp_access_token');
    }
  }

  static getToken(): string | null {
    return this.token || localStorage.getItem('cdp_access_token');
  }

  private static async request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      ...(options.headers as Record<string, string> || {}),
    };

    const token = this.getToken();
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    const response = await fetch(`${BASE_URL}${endpoint}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      const errJson = await response.json().catch(() => ({}));
      const message = errJson?.error?.message || errJson?.detail || `API Error: ${response.statusText}`;
      throw new Error(message);
    }

    return response.json();
  }

  // Auth
  static login(email: string, password: string) {
    return this.request<{ access_token: string; refresh_token: string; user_id: string; email: string; role: string; full_name: string }>(
      '/auth/login',
      { method: 'POST', body: JSON.stringify({ email, password }) }
    );
  }

  static getMe() {
    return this.request<any>('/auth/me');
  }

  // Analytics Overview
  static getAnalyticsOverview() {
    return this.request<any>('/analytics/overview');
  }

  static getRetentionCohorts() {
    return this.request<any>('/analytics/cohorts/retention');
  }

  static getConversionFunnel(windowHours: number = 24) {
    return this.request<any>(`/analytics/funnels/conversion?window_hours=${windowHours}`);
  }

  // Profiles & Customer 360
  static searchProfiles(query?: string, minLtv?: number) {
    const params = new URLSearchParams();
    if (query) params.append('q', query);
    if (minLtv) params.append('min_ltv', minLtv.toString());
    return this.request<{ total: number; items: any[] }>(`/profiles?${params.toString()}`);
  }

  static getCustomer360(customerId: string) {
    return this.request<any>(`/profiles/${customerId}`);
  }

  static getCustomerTimeline(customerId: string) {
    return this.request<any>(`/profiles/${customerId}/timeline`);
  }

  static getIdentityGraph(customerId: string) {
    return this.request<any>(`/identities/${customerId}/graph`);
  }

  static getCustomerMLScores(customerId: string) {
    return this.request<any>(`/ml/score/${customerId}`);
  }

  // Sources & Connectors
  static listSources() {
    return this.request<{ total: number; items: any[] }>('/sources');
  }

  static testSourceConnection(sourceId: string) {
    return this.request<any>(`/sources/${sourceId}/test-connection`, { method: 'POST' });
  }

  static discoverSourceSchema(sourceId: string) {
    return this.request<any[]>(`/sources/${sourceId}/discover-schema`, { method: 'POST' });
  }

  // Pipelines
  static listPipelines() {
    return this.request<{ total: number; items: any[] }>('/pipelines');
  }

  static triggerPipeline(pipelineId: string) {
    return this.request<any>(`/pipelines/${pipelineId}/execute`, { method: 'POST' });
  }

  // Segments & Audiences
  static listSegments() {
    return this.request<any[]>('/segments');
  }

  static recalculateSegment(segmentId: string) {
    return this.request<any>(`/segments/${segmentId}/recalculate`, { method: 'POST' });
  }

  static listAudiences() {
    return this.request<any[]>('/audiences');
  }

  static triggerActivation(audienceId: string) {
    return this.request<any>(`/activation/audiences/${audienceId}/trigger`, { method: 'POST' });
  }

  // Data Quality
  static listQualityScores() {
    return this.request<any[]>('/quality/scores');
  }

  static listQualityAnomalies() {
    return this.request<any[]>('/quality/anomalies');
  }

  // Governance
  static listPolicies() {
    return this.request<any[]>('/governance/policies');
  }

  static listAuditLogs() {
    return this.request<{ count: number; items: any[] }>('/governance/audit-logs');
  }
}
