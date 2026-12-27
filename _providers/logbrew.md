---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 6
  name: LogBrew Agentic Access
  operation_count: 141
  slug: logbrew-agentic-access
  summary_line: 141 operations · 65 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Your account, sign-in tokens, usage, and pending invitations.
  name: LogBrew Account API
  slug: logbrew-account-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Product actions that people and agents take in your app.
  name: LogBrew Actions API
  slug: logbrew-actions-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Alert rules, webhooks, push devices, and alert preferences.
  name: LogBrew Alerts API
  slug: logbrew-alerts-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  conformant_ops: 1
  description: Plans, checkout, and the billing portal.
  name: LogBrew Billing API
  slug: logbrew-billing-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: AI clients you connected to the LogBrew MCP server.
  name: LogBrew Connected clients API
  slug: logbrew-connected-clients-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Debug files and release artifacts that symbolicate native and web crashes.
  name: LogBrew Debug files API
  slug: logbrew-debug-files-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Send telemetry from your own code when no LogBrew SDK fits.
  name: LogBrew Ingestion API
  slug: logbrew-ingestion-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: 'Grouped errors: list, read, triage, assign, own, and investigate.'
  name: LogBrew Issues API
  slug: logbrew-issues-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: A live stream of new telemetry.
  name: LogBrew Live feed API
  slug: logbrew-live-feed-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Logs and their investigations.
  name: LogBrew Logs API
  slug: logbrew-logs-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Metric samples, series, and investigations.
  name: LogBrew Metrics API
  slug: logbrew-metrics-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Organizations, members, invitations, teams, and project roles.
  name: LogBrew Organizations API
  slug: logbrew-organizations-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: 'Product analytics: overview, properties, funnels, paths, retention, and more.'
  name: LogBrew Product analytics API
  slug: logbrew-product-analytics-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Projects, project keys, setup checks, and repository components.
  name: LogBrew Projects API
  slug: logbrew-projects-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Releases, deployments, and release investigations.
  name: LogBrew Releases API
  slug: logbrew-releases-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Support tickets.
  name: LogBrew Support API
  slug: logbrew-support-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Traces, spans, and their investigations.
  name: LogBrew Traces API
  slug: logbrew-traces-api
- baseURL: https://api.logbrew.co
  baseurl_source: declared
  description: Signal counts over time.
  name: LogBrew Volume API
  slug: logbrew-volume-api
artifact_total: 98
asyncapis:
- description: ''
  name: Logbrew Webhooks
  slug: logbrew-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/logbrew/finops/logbrew-finops.yml
  title: ''
  type: FinOps
  url: finops/logbrew-finops.yml
- group: operate
  href: https://artifacts.apis.io/logbrew/rate-limits/logbrew-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logbrew-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/logbrew/asyncapi/logbrew-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/logbrew-webhooks.yml
- group: design
  href: https://artifacts.apis.io/logbrew/conventions/logbrew-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/logbrew-conventions.yml
- group: design
  href: https://artifacts.apis.io/logbrew/conventions/logbrew-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logbrew-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://logbrew.co/en/trust-center
- group: operate
  href: https://artifacts.apis.io/logbrew/lifecycle/logbrew-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/logbrew-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/logbrew/lifecycle/logbrew-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logbrew-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/logbrew/integrations/logbrew-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/logbrew-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.logbrew.co/
- group: auth
  href: https://artifacts.apis.io/logbrew/security/logbrew-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/logbrew-trust-center.yml
- group: other
  href: https://artifacts.apis.io/logbrew/capabilities/logbrew-capability-edges.yml
  title: LogBrew Business Capability Map
  type: CapabilityMap
  url: capabilities/logbrew-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/logbrew/agentic-access/logbrew-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logbrew-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/logbrew/plans/logbrew-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logbrew-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/logbrew/rules/logbrew-rules.yml
  title: ''
  type: Spectral
  url: rules/logbrew-rules.yml
- group: design
  href: https://artifacts.apis.io/logbrew/json-ld/logbrew-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/logbrew-context.jsonld
- group: design
  href: https://artifacts.apis.io/logbrew/vocabulary/logbrew-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logbrew-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/logbrew/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/logbrew/data-model/logbrew-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logbrew-data-model.yml
- group: build
  href: https://artifacts.apis.io/logbrew/cli/logbrew-cli.yml
  title: ''
  type: CLI
  url: cli/logbrew-cli.yml
- group: operate
  href: https://artifacts.apis.io/logbrew/changelog/logbrew-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logbrew-changelog.yml
- group: design
  href: https://artifacts.apis.io/logbrew/errors/logbrew-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logbrew-problem-types.yml
- group: design
  href: https://artifacts.apis.io/logbrew/conformance/logbrew-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logbrew-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logbrew/llms/logbrew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logbrew-llms.txt
- group: other
  href: https://artifacts.apis.io/logbrew/a2a/logbrew-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/logbrew-a2a.yml
- group: auth
  href: https://artifacts.apis.io/logbrew/well-known/logbrew-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logbrew-security.txt
- group: auth
  href: https://artifacts.apis.io/logbrew/well-known/logbrew-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logbrew-api-security.txt
- group: agent
  href: https://artifacts.apis.io/logbrew/well-known/logbrew-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logbrew-well-known.yml
- group: other
  href: https://artifacts.apis.io/logbrew/hosts/logbrew-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logbrew-hosts.yml
- group: other
  href: https://artifacts.apis.io/logbrew/vendors/logbrew-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logbrew-vendors.yml
- group: build
  href: https://artifacts.apis.io/logbrew/packages/logbrew-packages.yml
  title: ''
  type: SDKs
  url: packages/logbrew-packages.yml
- group: build
  href: https://artifacts.apis.io/logbrew/packages/logbrew-packages.yml
  title: ''
  type: Packages
  url: packages/logbrew-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://logbrew.co/en/security
- group: start
  title: ''
  type: Login
  url: https://logbrew.co/en/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://logbrew.co/en/changelog
- group: auth
  href: https://artifacts.apis.io/logbrew/security/logbrew-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/logbrew-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/logbrew/security/logbrew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logbrew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logbrew.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.logbrew.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://logbrew.co/en
- group: docs
  title: ''
  type: APIReference
  url: https://logbrew.co/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://logbrew.co/en/docs
- group: operate
  title: ''
  type: Support
  url: https://logbrew.co/en/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://logbrew.co/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logbrew.co/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logbrew.co/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LogBrewCo
- group: commercial
  href: https://artifacts.apis.io/logbrew/terms/logbrew-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/logbrew-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/logbrew/privacy/logbrew-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logbrew-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/logbrew/eligibility/logbrew-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/logbrew-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/logbrew/ai-preferences/logbrew-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/logbrew-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/logbrew/data-license/logbrew-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/logbrew-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/logbrewco/observability
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://logbrew.co/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.logbrew.co/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.logbrew.co/.well-known/skills/index.json
created: '2026-11-02'
description: LogBrew provides agent‑first observability, offering error tracking, performance monitoring, crash reporting, log aggregation, tracing, and product analytics in a single platform. Developers can integrate via native SDKs or direct API calls, with a generous free tier and paid plans for teams. The service includes real‑time dashboards, alerting, and deep insights to help diagnose production issues quickly and improve product reliability.
finops:
- has_sources: true
  method: derived
  name: LogBrew Finops
  primary_unit: subscription
  service_category: ''
  slug: logbrew-finops
  template: false
image: https://logbrew.co/favicon-512x512.png
json_schemas:
- name: AccountInvitationResponse
  property_count: 9
  slug: logbrew-account-invitation-response
- name: AccountUsageResponse
  property_count: 19
  slug: logbrew-account-usage-response
- name: ActionInvestigationResponse
  property_count: 9
  slug: logbrew-action-investigation-response
- name: ActionPageResponse
  property_count: 2
  slug: logbrew-action-page-response
- name: AlertRuleResponse
  property_count: 17
  slug: logbrew-alert-rule-response
- name: BillingCatalogResponse
  property_count: 5
  slug: logbrew-billing-catalog-response
- name: BillingCheckoutRequest
  property_count: 3
  slug: logbrew-billing-checkout-request
- name: BillingOverviewResponse
  property_count: 11
  slug: logbrew-billing-overview-response
- name: BillingSessionResponse
  property_count: 1
  slug: logbrew-billing-session-response
- name: CreateAlertRuleRequest
  property_count: 11
  slug: logbrew-create-alert-rule-request
- name: CreatedWebhookResponse
  property_count: 15
  slug: logbrew-created-webhook-response
- name: DeploymentPageResponse
  property_count: 3
  slug: logbrew-deployment-page-response
- name: DeploymentResponse
  property_count: 12
  slug: logbrew-deployment-response
- name: FeedTicketResponse
  property_count: 4
  slug: logbrew-feed-ticket-response
- name: GrantList
  property_count: 1
  slug: logbrew-grant-list
- name: InboundFiltersResponse
  property_count: 8
  slug: logbrew-inbound-filters-response
- name: IssueCorrectionVerificationResponse
  property_count: 19
  slug: logbrew-issue-correction-verification-response
- name: IssueInvestigationResponse
  property_count: 16
  slug: logbrew-issue-investigation-response
- name: LegacyLogUsageResponse
  property_count: 3
  slug: logbrew-legacy-log-usage-response
- name: LogAttributeCatalogResponse
  property_count: 3
  slug: logbrew-log-attribute-catalog-response
- name: LogInvestigationResponse
  property_count: 9
  slug: logbrew-log-investigation-response
- name: MetricInvestigationResponse
  property_count: 15
  slug: logbrew-metric-investigation-response
- name: NativeDebugArtifactChunkUploadResponse
  property_count: 5
  slug: logbrew-native-debug-artifact-chunk-upload-response
- name: NativeDebugArtifactSessionManifest
  property_count: 7
  slug: logbrew-native-debug-artifact-session-manifest
- name: NativeDebugArtifactSessionResponse
  property_count: 6
  slug: logbrew-native-debug-artifact-session-response
- name: NativeDebugArtifactUploadResponse
  property_count: 5
  slug: logbrew-native-debug-artifact-upload-response
- name: NativeIssueV5Response
  property_count: 25
  slug: logbrew-native-issue-v5-response
- name: NativeLogPageResponse
  property_count: 2
  slug: logbrew-native-log-page-response
- name: NativeLogResponse
  property_count: 17
  slug: logbrew-native-log-response
- name: NativeTelemetryEnvelope
  property_count: 8
  slug: logbrew-native-telemetry-envelope
- name: NativeTelemetryIngestResponse
  property_count: 7
  slug: logbrew-native-telemetry-ingest-response
- name: OrganizationInvitationResponse
  property_count: 9
  slug: logbrew-organization-invitation-response
- name: OrganizationListResponse
  property_count: 4
  slug: logbrew-organization-list-response
- name: OrganizationProjectGrantResponse
  property_count: 6
  slug: logbrew-organization-project-grant-response
- name: OrganizationProjectRoleResponse
  property_count: 6
  slug: logbrew-organization-project-role-response
- name: OrganizationResponse
  property_count: 8
  slug: logbrew-organization-response
- name: ProjectDoctorResponse
  property_count: 10
  slug: logbrew-project-doctor-response
- name: ProjectResponse
  property_count: 15
  slug: logbrew-project-response
- name: ProjectSetupState
  property_count: 13
  slug: logbrew-project-setup-state
- name: RecordDeploymentRequest
  property_count: 8
  slug: logbrew-record-deployment-request
- name: ReleaseArtifactPageResponse
  property_count: 4
  slug: logbrew-release-artifact-page-response
- name: ReleaseArtifactSymbolicateRequest
  property_count: 6
  slug: logbrew-release-artifact-symbolicate-request
- name: ReleaseInvestigationResponse
  property_count: 10
  slug: logbrew-release-investigation-response
- name: ReleasePageResponse
  property_count: 2
  slug: logbrew-release-page-response
- name: RepositoryComponentDiscoveryResponse
  property_count: 10
  slug: logbrew-repository-component-discovery-response
- name: SdkCombinedSignalVolumeResponse
  property_count: 5
  slug: logbrew-sdk-combined-signal-volume-response
- name: SdkEventBatch
  property_count: 3
  slug: logbrew-sdk-event-batch
- name: SdkEventIngestResponse
  property_count: 9
  slug: logbrew-sdk-event-ingest-response
- name: SdkProductAnalyticsFunnelRequest
  property_count: 11
  slug: logbrew-sdk-product-analytics-funnel-request
- name: SdkProductAnalyticsOverviewResponse
  property_count: 12
  slug: logbrew-sdk-product-analytics-overview-response
- name: SdkProductAnalyticsPathRequest
  property_count: 13
  slug: logbrew-sdk-product-analytics-path-request
- name: SdkProductAnalyticsPropertyCatalogResponse
  property_count: 9
  slug: logbrew-sdk-product-analytics-property-catalog-response
- name: SdkProductAnalyticsRetentionRequest
  property_count: 13
  slug: logbrew-sdk-product-analytics-retention-request
- name: SdkProductAnalyticsRetentionResponse
  property_count: 9
  slug: logbrew-sdk-product-analytics-retention-response
- name: SdkSignalVolumeResponse
  property_count: 5
  slug: logbrew-sdk-signal-volume-response
- name: SpanInvestigationResponse
  property_count: 11
  slug: logbrew-span-investigation-response
- name: SpikeProtectionResponse
  property_count: 7
  slug: logbrew-spike-protection-response
- name: SupportTicketResponse
  property_count: 24
  slug: logbrew-support-ticket-response
- name: TraceInvestigationResponse
  property_count: 8
  slug: logbrew-trace-investigation-response
- name: TraceOverviewPageV2Response
  property_count: 3
  slug: logbrew-trace-overview-page-v2-response
- name: TraceSpanResponse
  property_count: 16
  slug: logbrew-trace-span-response
- name: TraceSummaryResponse
  property_count: 14
  slug: logbrew-trace-summary-response
- name: UpdateAlertRuleRequest
  property_count: 11
  slug: logbrew-update-alert-rule-request
- name: UpdateLogTriageRuleRequest
  property_count: 2
  slug: logbrew-update-log-triage-rule-request
- name: WebhookDeliveryResponse
  property_count: 12
  slug: logbrew-webhook-delivery-response
- name: WebhookResponse
  property_count: 14
  slug: logbrew-webhook-response
jsonld:
- class_count: 120
  name: Logbrew Context
  property_count: 283
  slug: logbrew-context
layout: provider
modified: '2026-11-02'
name: LogBrew
nav: Providers
network: true
overview: 'LogBrew publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Actions API, Alerts API, and 15 more. Tagged areas include Observability, Logging, Monitoring, Analytics, and Error Tracking.


  The LogBrew catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LogBrew''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, support, pricing, and 49 more developer resources.'
plans:
- name: LogBrew Plans Pricing
  plan_count: 4
  slug: logbrew-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 7
  name: LogBrew Rate Limits
  slug: logbrew-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: LogBrew API Rules
  rule_count: 72
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 11
  slug: logbrew-rules
score:
  band: exemplar
  composite: 77.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.36
  coverage:
    artifact_dirs: 44
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 64.4
    discoverability: 83.9
    operational_transparency: 85.7
  previous_composite: 77.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/logbrew/logbrew-2026-12-08T225201.png
security:
- kind: authentication
  name: LogBrew Authentication
  slug: logbrew-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: LogBrew Domain Security
  slug: logbrew-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LogBrew Vulnerability Disclosure
  slug: logbrew-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LogBrew Trust Center
  slug: logbrew-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: create-checkout
  slug: create-checkout
  url: https://artifacts.apis.io/logbrew/skills/create-checkout.md
- name: register-device
  slug: register-device
  url: https://artifacts.apis.io/logbrew/skills/register-device.md
- name: sign-out
  slug: sign-out
  url: https://artifacts.apis.io/logbrew/skills/sign-out.md
slug: logbrew
tags:
- Observability
- Logging
- Monitoring
- Analytics
- Error Tracking
website: https://logbrew.co
---
