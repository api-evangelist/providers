---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: Programmatic access to historical and real-time Conviva experience metrics by metric name, with optional group-by dimensions, saved or dimensional filters, KPI thresholds and sorting. Historical reque
  name: Conviva Metrics V3 API
  slug: metrics-v3
- description: 'Session-level detail for content and ad sessions, including per-viewer session diagnostics, network_info with IPv4/IPv6, and summary metrics. Endpoints cover /sessions/content, /sessions/ad and their '
  name: Conviva Sessions V3 API
  slug: sessions-v3
- description: Retrieval of AI-driven content and ad alerts, alert diagnostics and impacted-session detail, filterable by time range and severity. Endpoints are /insights/2.6/ai-alerts/content-metrics and /insights/
  name: Conviva AI Alerts API
  slug: ai-alerts
- description: Bulk create, retrieve, update and delete of saved Conviva filters so large filter sets can be managed programmatically. Each call processes a maximum of 100 filters.
  name: Conviva Bulk Filters API
  slug: bulk-filters
- description: Programmatic control over Conviva Precision policies — retrieve policy definitions and their filters and resource shares, activate policies, and reorder Precision filters. POST operations require cred
  name: Conviva Precision Policy API
  slug: precision-policy
- description: Privacy-request surface for marking viewer identifiers for opt-out and deletion of Personally Identifiable Information, plus retrieval of opt-out request status. Supports GDPR/CCPA data-subject workfl
  name: Conviva PII Opt-Out API
  slug: pii-opt-out
- description: Session validation timeline data for QA and sensor-integration testing, queried by viewer_id and/or session_id, used to verify that a Conviva Sensor integration is emitting the expected event timeline
  name: Conviva Validation Timeline API v2
  slug: validation-timeline-v2
- description: Hosted Model Context Protocol server exposing Conviva VSI and DPI data to agents across five sub-services — /vsi/metrics, /vsi/ai-alerts, /vsi/sessions, /dpi/metrics and /dpi/ai-alerts. Protected by O
  name: Conviva MCP Server
  slug: mcp
- description: Hosted Model Context Protocol server for the Conviva Digital Intelligence Platform, exposing /insights, /nexa, /context-center, /session-replay and /metric-query sub-services. Authenticates via Okta-b
  name: Conviva DPI MCP Server
  slug: dpi-mcp
artifact_total: 19
asyncapis:
- description: ''
  name: Conviva Alerts Webhooks
  slug: conviva-alerts-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.conviva.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.conviva.ai/conviva-overview/developer-tools/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conviva.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.conviva.ai/connect-data/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.conviva.ai/api/apis/conviva-vsi-api/metrics-v3-api-guide/
- group: operate
  title: ''
  type: Support
  url: https://www.conviva.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.conviva.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Conviva
- group: start
  title: ''
  type: SignUp
  url: https://www.conviva.ai/get-started
- group: start
  title: ''
  type: Login
  url: https://pulse.conviva.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.conviva.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.conviva.ai/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.conviva.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.conviva.ai/api/whats-new-conviva-apis/
- group: operate
  href: https://artifacts.apis.io/conviva/changelog/conviva-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conviva-changelog.yml
- group: design
  href: https://artifacts.apis.io/conviva/lifecycle/conviva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conviva-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/conviva/authentication/conviva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conviva-authentication.yml
- group: auth
  href: https://artifacts.apis.io/conviva/scopes/conviva-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/conviva-scopes.yml
- group: build
  href: https://artifacts.apis.io/conviva/packages/conviva-packages.yml
  title: ''
  type: Packages
  url: packages/conviva-packages.yml
- group: build
  href: https://artifacts.apis.io/conviva/packages/conviva-packages.yml
  title: ''
  type: SDKs
  url: packages/conviva-packages.yml
- group: agent
  href: https://artifacts.apis.io/conviva/well-known/conviva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conviva-well-known.yml
- group: agent
  href: https://artifacts.apis.io/conviva/llms/conviva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conviva-llms.txt
- group: design
  href: https://artifacts.apis.io/conviva/conventions/conviva-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conviva-conventions.yml
- group: design
  href: https://artifacts.apis.io/conviva/errors/conviva-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/conviva-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/conviva/rate-limits/conviva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conviva-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/conviva/asyncapi/conviva-alerts-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/conviva-alerts-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/conviva/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/conviva/conformance/conviva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conviva-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.conviva.ai/security/
- group: auth
  href: https://artifacts.apis.io/conviva/security/conviva-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/conviva-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/conviva/security/conviva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conviva-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/conviva/terms/conviva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conviva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conviva/privacy/conviva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conviva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conviva/compliance/conviva-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conviva-compliance.yml
- group: other
  href: https://artifacts.apis.io/conviva/eligibility/conviva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conviva-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/conviva/data-license/conviva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conviva-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/conviva/mcp-marketplace
created: '2026-08-01'
description: Conviva is the streaming-media and digital-experience analytics company behind Experience-Centric Operations (ECO) — a real-time, full-census operational data platform that stitches client-side telemetry from its Sensor SDKs into stateful, per-viewer experience analytics for video streamers, broadcasters and app publishers. Its Pulse portal is fronted by a public REST surface at api.conviva.com covering Metrics V3, Sessions V3, AI Alerts, Bulk Filters, Precision Policy, PII Opt-Out and Validation Timeline, plus Conviva Connect session-summary data feeds (S3/GCS/Snowflake/BigQuery/SFTP), alert webhooks, and two hosted OAuth-protected Model Context Protocol servers (mcp.conviva.com for VSI/DPI metrics, alerts and sessions; dpi-mcp.conviva.com for Context Center, Nexa analysis, metric query and session replay). Conviva publishes a large first-party SDK estate — JavaScript/npm, Android/Maven, iOS/CocoaPods+SPM, React Native, Node and Python agent SDKs — and a Claude plugin marketplace
  carrying three provider-authored Agent Skills for its DPI MCP server. Authentication across the REST surface is HTTP Basic with a client-id/client-secret API key pair generated in Pulse API Management.
image: https://www.conviva.ai/wp-content/uploads/2025/10/conviva-logo.svg
layout: provider
mcp_servers:
- description: Conviva operates TWO hosted, remote-only Model Context Protocol servers. Neither can be run locally. Both are OAuth 2.1 protected resources implementing RFC 8414 + RFC 9728 discovery with dynamic clie
  name: Conviva MCP Server
  slug: conviva-mcp-yml
modified: '2026-08-01'
name: Conviva
nav: Providers
network: true
overview: 'Conviva is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Streaming, Video, Observability, and Monitoring.


  The Conviva catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Conviva''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 30 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 6
  name: Conviva Rate Limits
  slug: conviva-rate-limits
scopes:
- name: Conviva Scopes
  scope_count: 4
  slug: conviva-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 55.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 76.2
  previous_composite: 58.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conviva/conviva-2026-08-07T163806.png
security:
- kind: authentication
  name: Conviva Authentication
  slug: conviva-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Conviva Domain Security
  slug: conviva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Conviva Trust Center
  slug: conviva-trust-center
  summary_line: ISO/IEC 27001:2022
skill_count: 3
skills:
- name: exploring-context-center
  slug: conviva-exploring-context-center
  url: https://artifacts.apis.io/conviva/skills/conviva-exploring-context-center.md
- name: querying-predefined-metrics
  slug: conviva-querying-predefined-metrics
  url: https://artifacts.apis.io/conviva/skills/conviva-querying-predefined-metrics.md
- name: retrieving-behavior-segment-details
  slug: conviva-retrieving-behavior-segment-details
  url: https://artifacts.apis.io/conviva/skills/conviva-retrieving-behavior-segment-details.md
slug: conviva
tags:
- Analytics
- Streaming
- Video
- Observability
- Monitoring
- Media
- Quality of Experience
- Real-Time
- Telemetry
- Agents
- MCP
- Company
website: https://www.conviva.ai/
---
