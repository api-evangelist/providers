---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 396
  human_in_the_loop: 12
  name: AnomalyArmor Agentic Access
  operation_count: 779
  slug: anomalyarmor-ai-agentic-access
  summary_line: 779 operations · 396 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Admin - Prompts API from AnomalyArmor — 16 operation(s) for admin - prompts.
  name: AnomalyArmor Admin - Prompts API
  slug: anomalyarmor-ai-admin-prompts-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Agent API from AnomalyArmor — 7 operation(s) for agent.
  name: AnomalyArmor Agent API
  slug: anomalyarmor-ai-agent-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The alert-blackouts API from AnomalyArmor — 2 operation(s) for alert-blackouts.
  name: AnomalyArmor Alert Blackouts API
  slug: anomalyarmor-ai-alert-blackouts-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The alert-destinations API from AnomalyArmor — 8 operation(s) for alert-destinations.
  name: AnomalyArmor Alert Destinations API
  slug: anomalyarmor-ai-alert-destinations-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The alert-history API from AnomalyArmor — 1 operation(s) for alert-history.
  name: AnomalyArmor Alert History API
  slug: anomalyarmor-ai-alert-history-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The alert-inbox API from AnomalyArmor — 18 operation(s) for alert-inbox.
  name: AnomalyArmor Alert Inbox API
  slug: anomalyarmor-ai-alert-inbox-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The alert-rules API from AnomalyArmor — 10 operation(s) for alert-rules.
  name: AnomalyArmor Alert Rules API
  slug: anomalyarmor-ai-alert-rules-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The alert-rules-bulk API from AnomalyArmor — 5 operation(s) for alert-rules-bulk.
  name: AnomalyArmor Alert Rules Bulk API
  slug: anomalyarmor-ai-alert-rules-bulk-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The AnomalyArmor API API from AnomalyArmor — 1 operation(s) for anomalyarmor api.
  name: AnomalyArmor AnomalyArmor API
  slug: anomalyarmor-ai-anomalyarmor-api-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The api-keys API from AnomalyArmor — 3 operation(s) for api-keys.
  name: AnomalyArmor API Keys API
  slug: anomalyarmor-ai-api-keys-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The asset-jobs API from AnomalyArmor — 2 operation(s) for asset-jobs.
  name: AnomalyArmor Asset Jobs API
  slug: anomalyarmor-ai-asset-jobs-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The assets API from AnomalyArmor — 11 operation(s) for assets.
  name: AnomalyArmor Assets API
  slug: anomalyarmor-ai-assets-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The assets-bulk API from AnomalyArmor — 2 operation(s) for assets-bulk.
  name: AnomalyArmor Assets Bulk API
  slug: anomalyarmor-ai-assets-bulk-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Authentication API from AnomalyArmor — 6 operation(s) for authentication.
  name: AnomalyArmor Authentication API
  slug: anomalyarmor-ai-authentication-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The badges API from AnomalyArmor — 5 operation(s) for badges.
  name: AnomalyArmor Badges API
  slug: anomalyarmor-ai-badges-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The billing API from AnomalyArmor — 11 operation(s) for billing.
  name: AnomalyArmor Billing API
  slug: anomalyarmor-ai-billing-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The billing-events API from AnomalyArmor — 7 operation(s) for billing-events.
  name: AnomalyArmor Billing Events API
  slug: anomalyarmor-ai-billing-events-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The billing-gate-events API from AnomalyArmor — 1 operation(s) for billing-gate-events.
  name: AnomalyArmor Billing Gate Events API
  slug: anomalyarmor-ai-billing-gate-events-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Briefings API from AnomalyArmor — 1 operation(s) for briefings.
  name: AnomalyArmor Briefings API
  slug: anomalyarmor-ai-briefings-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Code Changes API from AnomalyArmor — 1 operation(s) for code changes.
  name: AnomalyArmor Code Changes API
  slug: anomalyarmor-ai-code-changes-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The company-settings API from AnomalyArmor — 5 operation(s) for company-settings.
  name: AnomalyArmor Company Settings API
  slug: anomalyarmor-ai-company-settings-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The connections API from AnomalyArmor — 8 operation(s) for connections.
  name: AnomalyArmor Connections API
  slug: anomalyarmor-ai-connections-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The contracts API from AnomalyArmor — 10 operation(s) for contracts.
  name: AnomalyArmor Contracts API
  slug: anomalyarmor-ai-contracts-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The custom_sql API from AnomalyArmor — 5 operation(s) for custom_sql.
  name: AnomalyArmor Custom Sql API
  slug: anomalyarmor-ai-custom-sql-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The data-quality-action-required API from AnomalyArmor — 3 operation(s) for data-quality-action-required.
  name: AnomalyArmor Data Quality Action Required API
  slug: anomalyarmor-ai-data-quality-action-required-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The data_quality API from AnomalyArmor — 5 operation(s) for data_quality.
  name: AnomalyArmor Data Quality API
  slug: anomalyarmor-ai-data-quality-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The data-quality-table-health API from AnomalyArmor — 1 operation(s) for data-quality-table-health.
  name: AnomalyArmor Data Quality Table Health API
  slug: anomalyarmor-ai-data-quality-table-health-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The database-performance API from AnomalyArmor — 4 operation(s) for database-performance.
  name: AnomalyArmor Database Performance API
  slug: anomalyarmor-ai-database-performance-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The drift API from AnomalyArmor — 9 operation(s) for drift.
  name: AnomalyArmor Drift API
  slug: anomalyarmor-ai-drift-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Env.js API from AnomalyArmor — 1 operation(s) for env.js.
  name: AnomalyArmor Env.js API
  slug: anomalyarmor-ai-env-js-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The freshness API from AnomalyArmor — 14 operation(s) for freshness.
  name: AnomalyArmor Freshness API
  slug: anomalyarmor-ai-freshness-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The freshness-sla API from AnomalyArmor — 4 operation(s) for freshness-sla.
  name: AnomalyArmor Freshness Sla API
  slug: anomalyarmor-ai-freshness-sla-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The frontend-errors API from AnomalyArmor — 1 operation(s) for frontend-errors.
  name: AnomalyArmor Frontend Errors API
  slug: anomalyarmor-ai-frontend-errors-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Git Integration API from AnomalyArmor — 15 operation(s) for git integration.
  name: AnomalyArmor Git Integration API
  slug: anomalyarmor-ai-git-integration-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The health API from AnomalyArmor — 2 operation(s) for health.
  name: AnomalyArmor Health API
  slug: anomalyarmor-ai-health-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Incidents API from AnomalyArmor — 8 operation(s) for incidents.
  name: AnomalyArmor Incidents API
  slug: anomalyarmor-ai-incidents-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Intelligence API from AnomalyArmor — 15 operation(s) for intelligence.
  name: AnomalyArmor Intelligence API
  slug: anomalyarmor-ai-intelligence-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The intelligence-ddd API from AnomalyArmor — 15 operation(s) for intelligence-ddd.
  name: AnomalyArmor Intelligence Ddd API
  slug: anomalyarmor-ai-intelligence-ddd-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The job-events API from AnomalyArmor — 2 operation(s) for job-events.
  name: AnomalyArmor Job Events API
  slug: anomalyarmor-ai-job-events-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The jobs API from AnomalyArmor — 6 operation(s) for jobs.
  name: AnomalyArmor Jobs API
  slug: anomalyarmor-ai-jobs-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The lineage-manual API from AnomalyArmor — 4 operation(s) for lineage-manual.
  name: AnomalyArmor Lineage Manual API
  slug: anomalyarmor-ai-lineage-manual-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The lineage-query API from AnomalyArmor — 6 operation(s) for lineage-query.
  name: AnomalyArmor Lineage Query API
  slug: anomalyarmor-ai-lineage-query-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The lineage-upload API from AnomalyArmor — 3 operation(s) for lineage-upload.
  name: AnomalyArmor Lineage Upload API
  slug: anomalyarmor-ai-lineage-upload-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The metrics API from AnomalyArmor — 24 operation(s) for metrics.
  name: AnomalyArmor Metrics API
  slug: anomalyarmor-ai-metrics-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The network-security API from AnomalyArmor — 1 operation(s) for network-security.
  name: AnomalyArmor Network Security API
  slug: anomalyarmor-ai-network-security-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The OAuth API from AnomalyArmor — 2 operation(s) for oauth.
  name: AnomalyArmor OAuth API
  slug: anomalyarmor-ai-oauth-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The operating-schedules API from AnomalyArmor — 2 operation(s) for operating-schedules.
  name: AnomalyArmor Operating Schedules API
  slug: anomalyarmor-ai-operating-schedules-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The pricing API from AnomalyArmor — 2 operation(s) for pricing.
  name: AnomalyArmor Pricing API
  slug: anomalyarmor-ai-pricing-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The prompts-ddd API from AnomalyArmor — 16 operation(s) for prompts-ddd.
  name: AnomalyArmor Prompts Ddd API
  slug: anomalyarmor-ai-prompts-ddd-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-alerts API from AnomalyArmor — 19 operation(s) for public-alerts.
  name: AnomalyArmor Public Alerts API
  slug: anomalyarmor-ai-public-alerts-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-api API from AnomalyArmor — 89 operation(s) for public-api.
  name: AnomalyArmor Public API
  slug: anomalyarmor-ai-public-api-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public API from AnomalyArmor — 7 operation(s) for public.
  name: AnomalyArmor Public API
  slug: anomalyarmor-ai-public-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-assets API from AnomalyArmor — 4 operation(s) for public-assets.
  name: AnomalyArmor Public Assets API
  slug: anomalyarmor-ai-public-assets-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-badges API from AnomalyArmor — 3 operation(s) for public-badges.
  name: AnomalyArmor Public Badges API
  slug: anomalyarmor-ai-public-badges-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-briefings API from AnomalyArmor — 1 operation(s) for public-briefings.
  name: AnomalyArmor Public Briefings API
  slug: anomalyarmor-ai-public-briefings-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-coverage API from AnomalyArmor — 4 operation(s) for public-coverage.
  name: AnomalyArmor Public Coverage API
  slug: anomalyarmor-ai-public-coverage-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-demo API from AnomalyArmor — 1 operation(s) for public-demo.
  name: AnomalyArmor Public Demo API
  slug: anomalyarmor-ai-public-demo-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-freshness API from AnomalyArmor — 8 operation(s) for public-freshness.
  name: AnomalyArmor Public Freshness API
  slug: anomalyarmor-ai-public-freshness-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-health API from AnomalyArmor — 1 operation(s) for public-health.
  name: AnomalyArmor Public Health API
  slug: anomalyarmor-ai-public-health-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-incidents API from AnomalyArmor — 3 operation(s) for public-incidents.
  name: AnomalyArmor Public Incidents API
  slug: anomalyarmor-ai-public-incidents-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-intelligence API from AnomalyArmor — 3 operation(s) for public-intelligence.
  name: AnomalyArmor Public Intelligence API
  slug: anomalyarmor-ai-public-intelligence-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-investigations API from AnomalyArmor — 6 operation(s) for public-investigations.
  name: AnomalyArmor Public Investigations API
  slug: anomalyarmor-ai-public-investigations-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-jobs API from AnomalyArmor — 1 operation(s) for public-jobs.
  name: AnomalyArmor Public Jobs API
  slug: anomalyarmor-ai-public-jobs-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-lineage API from AnomalyArmor — 2 operation(s) for public-lineage.
  name: AnomalyArmor Public Lineage API
  slug: anomalyarmor-ai-public-lineage-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-metrics API from AnomalyArmor — 6 operation(s) for public-metrics.
  name: AnomalyArmor Public Metrics API
  slug: anomalyarmor-ai-public-metrics-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-recommendations API from AnomalyArmor — 4 operation(s) for public-recommendations.
  name: AnomalyArmor Public Recommendations API
  slug: anomalyarmor-ai-public-recommendations-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-referential API from AnomalyArmor — 5 operation(s) for public-referential.
  name: AnomalyArmor Public Referential API
  slug: anomalyarmor-ai-public-referential-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-schema API from AnomalyArmor — 6 operation(s) for public-schema.
  name: AnomalyArmor Public Schema API
  slug: anomalyarmor-ai-public-schema-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-slack API from AnomalyArmor — 5 operation(s) for public-slack.
  name: AnomalyArmor Public Slack API
  slug: anomalyarmor-ai-public-slack-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-tags API from AnomalyArmor — 3 operation(s) for public-tags.
  name: AnomalyArmor Public Tags API
  slug: anomalyarmor-ai-public-tags-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The public-validity API from AnomalyArmor — 5 operation(s) for public-validity.
  name: AnomalyArmor Public Validity API
  slug: anomalyarmor-ai-public-validity-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The row-count API from AnomalyArmor — 8 operation(s) for row-count.
  name: AnomalyArmor Row Count API
  slug: anomalyarmor-ai-row-count-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The scheduled-checks API from AnomalyArmor — 2 operation(s) for scheduled-checks.
  name: AnomalyArmor Scheduled Checks API
  slug: anomalyarmor-ai-scheduled-checks-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The schema-drift API from AnomalyArmor — 23 operation(s) for schema-drift.
  name: AnomalyArmor Schema Drift API
  slug: anomalyarmor-ai-schema-drift-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The schema-monitoring API from AnomalyArmor — 3 operation(s) for schema-monitoring.
  name: AnomalyArmor Schema Monitoring API
  slug: anomalyarmor-ai-schema-monitoring-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The schemas API from AnomalyArmor — 9 operation(s) for schemas.
  name: AnomalyArmor Schemas API
  slug: anomalyarmor-ai-schemas-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The slack API from AnomalyArmor — 10 operation(s) for slack.
  name: AnomalyArmor Slack API
  slug: anomalyarmor-ai-slack-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Slack Integration API from AnomalyArmor — 10 operation(s) for slack integration.
  name: AnomalyArmor Slack Integration API
  slug: anomalyarmor-ai-slack-integration-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Stripe Webhooks API from AnomalyArmor — 1 operation(s) for stripe webhooks.
  name: AnomalyArmor Stripe Webhooks API
  slug: anomalyarmor-ai-stripe-webhooks-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The subscriptions API from AnomalyArmor — 9 operation(s) for subscriptions.
  name: AnomalyArmor Subscriptions API
  slug: anomalyarmor-ai-subscriptions-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The table-monitoring API from AnomalyArmor — 3 operation(s) for table-monitoring.
  name: AnomalyArmor Table Monitoring API
  slug: anomalyarmor-ai-table-monitoring-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The tags API from AnomalyArmor — 20 operation(s) for tags.
  name: AnomalyArmor Tags API
  slug: anomalyarmor-ai-tags-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The tags-global API from AnomalyArmor — 6 operation(s) for tags-global.
  name: AnomalyArmor Tags Global API
  slug: anomalyarmor-ai-tags-global-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The team API from AnomalyArmor — 9 operation(s) for team.
  name: AnomalyArmor Team API
  slug: anomalyarmor-ai-team-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The trial-codes API from AnomalyArmor — 4 operation(s) for trial-codes.
  name: AnomalyArmor Trial Codes API
  slug: anomalyarmor-ai-trial-codes-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The user-preferences API from AnomalyArmor — 10 operation(s) for user-preferences.
  name: AnomalyArmor User Preferences API
  slug: anomalyarmor-ai-user-preferences-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The validity API from AnomalyArmor — 5 operation(s) for validity.
  name: AnomalyArmor Validity API
  slug: anomalyarmor-ai-validity-api
- baseURL: https://api.anomalyarmor.ai
  baseurl_source: declared
  description: The Version API from AnomalyArmor — 1 operation(s) for version.
  name: AnomalyArmor Version API
  slug: anomalyarmor-ai-version-api
artifact_total: 166
common:
- group: other
  href: https://artifacts.apis.io/anomalyarmor-ai/capabilities/anomalyarmor-ai-capability-edges.yml
  title: AnomalyArmor Business Capability Map
  type: CapabilityMap
  url: capabilities/anomalyarmor-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anomalyarmor-ai/agentic-access/anomalyarmor-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anomalyarmor-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/anomalyarmor-ai/rate-limits/anomalyarmor-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anomalyarmor-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anomalyarmor-ai/plans/anomalyarmor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anomalyarmor-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anomalyarmor-ai/rules/anomalyarmor-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/anomalyarmor-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/anomalyarmor-ai/json-ld/anomalyarmor-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anomalyarmor-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/anomalyarmor-ai/vocabulary/anomalyarmor-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anomalyarmor-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anomalyarmor-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anomalyarmor-ai/data-model/anomalyarmor-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anomalyarmor-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/anomalyarmor-ai/cli/anomalyarmor-ai-cli.yml
  title: ''
  type: CLI
  url: cli/anomalyarmor-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/anomalyarmor-ai/changelog/anomalyarmor-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anomalyarmor-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/anomalyarmor-ai/conventions/anomalyarmor-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anomalyarmor-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/anomalyarmor-ai/authentication/anomalyarmor-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anomalyarmor-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anomalyarmor-ai/scopes/anomalyarmor-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anomalyarmor-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/anomalyarmor-ai/errors/anomalyarmor-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anomalyarmor-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anomalyarmor-ai/conformance/anomalyarmor-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anomalyarmor-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anomalyarmor-ai/llms/anomalyarmor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anomalyarmor-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/anomalyarmor-ai/a2a/anomalyarmor-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/anomalyarmor-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/anomalyarmor-ai/well-known/anomalyarmor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anomalyarmor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/anomalyarmor-ai/hosts/anomalyarmor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anomalyarmor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/anomalyarmor-ai/vendors/anomalyarmor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anomalyarmor-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/anomalyarmor-ai/packages/anomalyarmor-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/anomalyarmor-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/anomalyarmor-ai/packages/anomalyarmor-ai-packages.yml
  title: ''
  type: Packages
  url: packages/anomalyarmor-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anomalyarmor.ai/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anomalyarmor.ai
- group: auth
  title: ''
  type: Security
  url: https://www.anomalyarmor.ai/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anomalyarmor.ai/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.anomalyarmor.ai/releases/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.anomalyarmor.ai
- group: auth
  href: https://artifacts.apis.io/anomalyarmor-ai/security/anomalyarmor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anomalyarmor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anomalyarmor.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.anomalyarmor.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anomalyarmor.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.anomalyarmor.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anomalyarmor.ai/introduction
- group: operate
  title: ''
  type: Support
  url: https://www.anomalyarmor.ai/about/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anomalyarmor.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.anomalyarmor.ai/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anomalyarmor
- group: commercial
  href: https://artifacts.apis.io/anomalyarmor-ai/terms/anomalyarmor-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anomalyarmor-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anomalyarmor-ai/privacy/anomalyarmor-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anomalyarmor-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anomalyarmor-ai/eligibility/anomalyarmor-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anomalyarmor-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anomalyarmor-ai/data-license/anomalyarmor-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anomalyarmor-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anomalyarmor/agents
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://anomalyarmor.ai/.well-known/agent-skills/index.json
created: '2026-11-01'
description: AnomalyArmor provides a data observability platform that monitors data pipelines, detects schema drift, stale tables, and quality anomalies before they affect downstream dashboards. With a simple five‑minute setup and transparent pricing at $5 per table per month, it helps data teams using Snowflake, BigQuery, PostgreSQL, Redshift, Databricks, and dbt maintain reliable data without sales calls. Real‑time alerts, lineage analysis, and Slack/webhook integrations keep teams proactive.
finops:
- has_sources: true
  method: derived
  name: AnomalyArmor Finops
  primary_unit: subscription
  service_category: ''
  slug: anomalyarmor-ai-finops
  template: false
image: https://www.anomalyarmor.ai/assets/img/homepage.png
json_schemas:
- name: AddDestinationRequest
  property_count: 1
  slug: anomalyarmor-ai-add-destination-request
- name: AddNoteRequest
  property_count: 1
  slug: anomalyarmor-ai-add-note-request
- name: AgentFeedbackRequest
  property_count: 2
  slug: anomalyarmor-ai-agent-feedback-request
- name: AgentMessageRequest
  property_count: 5
  slug: anomalyarmor-ai-agent-message-request
- name: AgentSessionUpdateRequest
  property_count: 2
  slug: anomalyarmor-ai-agent-session-update-request
- name: BulkConnectionTestRequest
  property_count: 1
  slug: anomalyarmor-ai-app-domains-core-assets-api-endpoints-assets-bulk-bulk-connection-test-request
- name: BulkDeleteRequest
  property_count: 1
  slug: anomalyarmor-ai-app-domains-core-assets-api-endpoints-assets-bulk-bulk-delete-request
- name: BulkConnectionTestRequest
  property_count: 1
  slug: anomalyarmor-ai-app-domains-core-assets-api-endpoints-connections-bulk-connection-test-request
- name: BulkDeleteRequest
  property_count: 1
  slug: anomalyarmor-ai-app-domains-feature-alerts-api-v1-alert-rules-bulk-bulk-delete-request
- name: CreateAlertRuleRequest
  property_count: 16
  slug: anomalyarmor-ai-app-domains-feature-alerts-api-v1-alert-rules-create-alert-rule-request
- name: UpdateAlertRuleRequest
  property_count: 13
  slug: anomalyarmor-ai-app-domains-feature-alerts-api-v1-alert-rules-update-alert-rule-request
- name: CreateDestinationRequest
  property_count: 4
  slug: anomalyarmor-ai-app-domains-feature-alerts-api-v1-schemas-create-destination-request
- name: UpdateDestinationRequest
  property_count: 3
  slug: anomalyarmor-ai-app-domains-feature-alerts-api-v1-schemas-update-destination-request
- name: CreateScheduleRequest
  property_count: 9
  slug: anomalyarmor-ai-app-domains-feature-data-quality-freshness-models-freshness-models-create-schedule-request
- name: UpdateScheduleRequest
  property_count: 6
  slug: anomalyarmor-ai-app-domains-feature-data-quality-freshness-models-freshness-models-update-schedule-request
- name: CreateScheduleRequest
  property_count: 6
  slug: anomalyarmor-ai-app-domains-feature-data-quality-models-schedules-create-schedule-request
- name: AssetResponse
  property_count: 45
  slug: anomalyarmor-ai-asset-response
- name: BadgeCreate
  property_count: 6
  slug: anomalyarmor-ai-badge-create
- name: BadgePreviewRequest
  property_count: 5
  slug: anomalyarmor-ai-badge-preview-request
- name: BadgeUpdate
  property_count: 7
  slug: anomalyarmor-ai-badge-update
- name: Body_test_bot_api_api_v1_alert_destinations_test_bot_api_post
  property_count: 3
  slug: anomalyarmor-ai-body-test-bot-api-api-v1-alert-destinations-test-bot-api-post
- name: Body_test_unsaved_prompt_api_v1_intelligence_prompts_unsaved_tests_post
  property_count: 2
  slug: anomalyarmor-ai-body-test-unsaved-prompt-api-v1-intelligence-prompts-unsaved-tests-post
- name: Body_test_webhook_proxy_api_v1_alert_destinations_test_webhook_post
  property_count: 2
  slug: anomalyarmor-ai-body-test-webhook-proxy-api-v1-alert-destinations-test-webhook-post
- name: Body_verify_email_code_api_v1_alert_destinations__destination_id__verify_post
  property_count: 1
  slug: anomalyarmor-ai-body-verify-email-code-api-v1-alert-destinations-destination-id-verify-post
- name: BulkActionRequest
  property_count: 1
  slug: anomalyarmor-ai-bulk-action-request
- name: BulkApplyJobRequest
  property_count: 5
  slug: anomalyarmor-ai-bulk-apply-job-request
- name: BulkExportJobRequest
  property_count: 6
  slug: anomalyarmor-ai-bulk-export-job-request
- name: BulkGenerateRequest
  property_count: 4
  slug: anomalyarmor-ai-bulk-generate-request
- name: BulkPreviewRequest
  property_count: 1
  slug: anomalyarmor-ai-bulk-preview-request
- name: BulkUpdateRequest
  property_count: 2
  slug: anomalyarmor-ai-bulk-update-request
- name: ChangePasswordRequest
  property_count: 2
  slug: anomalyarmor-ai-change-password-request
- name: CheckScheduleUpdate
  property_count: 4
  slug: anomalyarmor-ai-check-schedule-update
- name: ConnectionTestParametersRequest
  property_count: 14
  slug: anomalyarmor-ai-connection-test-parameters-request
- name: ConnectionTestRequest
  property_count: 1
  slug: anomalyarmor-ai-connection-test-request
- name: ConnectionTestResponse
  property_count: 9
  slug: anomalyarmor-ai-connection-test-response
- name: CostEstimateRequest
  property_count: 4
  slug: anomalyarmor-ai-cost-estimate-request
- name: CreateAPIKeyRequest
  property_count: 2
  slug: anomalyarmor-ai-create-apikey-request
- name: CreateBlackoutRequest
  property_count: 5
  slug: anomalyarmor-ai-create-blackout-request
- name: CreateCustomSqlMonitorRequest
  property_count: 9
  slug: anomalyarmor-ai-create-custom-sql-monitor-request
- name: CreateDriftMonitorRequest
  property_count: 12
  slug: anomalyarmor-ai-create-drift-monitor-request
- name: CreateRowCountScheduleRequest
  property_count: 11
  slug: anomalyarmor-ai-create-row-count-schedule-request
- name: DismissRequest
  property_count: 10
  slug: anomalyarmor-ai-dismiss-request
- name: GateEventRequest
  property_count: 4
  slug: anomalyarmor-ai-gate-event-request
- name: LoginResponse
  property_count: 6
  slug: anomalyarmor-ai-login-response
- name: MetricDefinitionCreate
  property_count: 10
  slug: anomalyarmor-ai-metric-definition-create
- name: PreviewAlertTargetsRequest
  property_count: 3
  slug: anomalyarmor-ai-preview-alert-targets-request
- name: PromptCreate
  property_count: 14
  slug: anomalyarmor-ai-prompt-create
- name: PromptTest
  property_count: 2
  slug: anomalyarmor-ai-prompt-test
- name: PromptUpdate
  property_count: 14
  slug: anomalyarmor-ai-prompt-update
- name: RefreshTokenResponse
  property_count: 3
  slug: anomalyarmor-ai-refresh-token-response
- name: RegisterRequest
  property_count: 5
  slug: anomalyarmor-ai-register-request
- name: ResolveRequest
  property_count: 10
  slug: anomalyarmor-ai-resolve-request
- name: SecuritySettingsUpdate
  property_count: 2
  slug: anomalyarmor-ai-security-settings-update
- name: SettingUpdate
  property_count: 5
  slug: anomalyarmor-ai-setting-update
- name: SnoozeRequest
  property_count: 4
  slug: anomalyarmor-ai-snooze-request
- name: StandardResponse
  property_count: 5
  slug: anomalyarmor-ai-standard-response
- name: SuggestionFeedbackRequest
  property_count: 2
  slug: anomalyarmor-ai-suggestion-feedback-request
- name: TestCustomSqlRequest
  property_count: 2
  slug: anomalyarmor-ai-test-custom-sql-request
- name: ToggleAlertRuleRequest
  property_count: 1
  slug: anomalyarmor-ai-toggle-alert-rule-request
- name: UpdateBlackoutRequest
  property_count: 5
  slug: anomalyarmor-ai-update-blackout-request
- name: UpdateCustomSqlMonitorRequest
  property_count: 8
  slug: anomalyarmor-ai-update-custom-sql-monitor-request
- name: UpdateProfileRequest
  property_count: 8
  slug: anomalyarmor-ai-update-profile-request
- name: UsageTracking
  property_count: 10
  slug: anomalyarmor-ai-usage-tracking
- name: UserPreferencesUpdate
  property_count: 25
  slug: anomalyarmor-ai-user-preferences-update
- name: UserResponse
  property_count: 22
  slug: anomalyarmor-ai-user-response
- name: ValidityRuleCreate
  property_count: 15
  slug: anomalyarmor-ai-validity-rule-create
jsonld:
- class_count: 120
  name: Anomalyarmor Ai Context
  property_count: 268
  slug: anomalyarmor-ai-context
layout: provider
modified: '2026-11-01'
name: AnomalyArmor
nav: Providers
network: true
overview: 'AnomalyArmor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 88 APIs, including Admin - Prompts API, Agent API, Alert Blackouts API, and 85 more. Tagged areas include Data Observability, Data Quality, Monitoring, Anomaly Detection, and Software-as-a-Service.


  The AnomalyArmor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnomalyArmor''s developer surface includes CLI, changelog, authentication, engineering blog, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: AnomalyArmor Plans Pricing
  plan_count: 3
  slug: anomalyarmor-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: AnomalyArmor Rate Limits
  slug: anomalyarmor-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: AnomalyArmor API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: anomalyarmor-ai-rules
scopes:
- name: AnomalyArmor Scopes
  scope_count: 3
  slug: anomalyarmor-ai-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 71.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 68.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.39
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 78.4
    discoverability: 83.9
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 88
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/anomalyarmor-ai/anomalyarmor-ai-2026-12-08T192303.png
security:
- kind: authentication
  name: AnomalyArmor Authentication
  slug: anomalyarmor-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AnomalyArmor Domain Security
  slug: anomalyarmor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: badge-retrieval
  slug: anomalyarmor-ai-badge-retrieval
  url: https://artifacts.apis.io/anomalyarmor-ai/skills/anomalyarmor-ai-badge-retrieval.md
- name: health-check
  slug: anomalyarmor-ai-health-check
  url: https://artifacts.apis.io/anomalyarmor-ai/skills/anomalyarmor-ai-health-check.md
- name: unsubscribe-management
  slug: anomalyarmor-ai-unsubscribe
  url: https://artifacts.apis.io/anomalyarmor-ai/skills/anomalyarmor-ai-unsubscribe.md
slug: anomalyarmor-ai
tags:
- Data Observability
- Data Quality
- Monitoring
- Anomaly Detection
- Software-as-a-Service
website: https://anomalyarmor.ai/
---
