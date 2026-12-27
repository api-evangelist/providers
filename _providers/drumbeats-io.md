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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Drumbeats.io Agentic Access
  operation_count: 31
  slug: drumbeats-io-agentic-access
  summary_line: 31 operations · 11 acting
api_count: 2
apis:
- description: The official Drumbeats.io Model Context Protocol server, hosted at https://api.drumbeats.io/mcp with OAuth 2.1 sign-in or run locally over stdio with npx -y @drumbeats/mcp and an account-scoped API ke
  name: Drumbeats.io MCP Server
  slug: drumbeats-mcp-server
- baseURL: https://api.drumbeats.io
  baseurl_source: declared
  description: Incident management and incident workflow endpoints.
  name: Drumbeats.io Incidents API
  slug: drumbeats-io-incidents-api
- baseURL: https://api.drumbeats.io
  baseurl_source: declared
  description: Monitor management and monitor-level analytics endpoints.
  name: Drumbeats.io Monitors API
  slug: drumbeats-io-monitors-api
- baseURL: https://api.drumbeats.io
  baseurl_source: declared
  description: Notification channel discovery and read endpoints.
  name: Drumbeats.io Notification Channels API
  slug: drumbeats-io-notification-channels-api
- baseURL: https://api.drumbeats.io
  baseurl_source: declared
  description: Notification group listing and retrieval endpoints.
  name: Drumbeats.io Notification Groups API
  slug: drumbeats-io-notification-groups-api
- baseURL: https://api.drumbeats.io
  baseurl_source: declared
  description: Unauthenticated ping ingestion endpoints for monitor pings.
  name: Drumbeats.io Ping API
  slug: drumbeats-io-ping-api
- baseURL: https://api.drumbeats.io
  baseurl_source: declared
  description: Project listing and retrieval endpoints from ID service.
  name: Drumbeats.io Projects API
  slug: drumbeats-io-projects-api
artifact_total: 27
asyncapis:
- description: ''
  name: Drumbeats Io Webhooks
  slug: drumbeats-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/drumbeats-io/agentic-access/drumbeats-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drumbeats-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/drumbeats-io/rate-limits/drumbeats-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drumbeats-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drumbeats-io/plans/drumbeats-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drumbeats-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/rules/drumbeats-io-rules.yml
  title: ''
  type: Spectral
  url: rules/drumbeats-io-rules.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/json-ld/drumbeats-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/drumbeats-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/drumbeats-io/vocabulary/drumbeats-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/drumbeats-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/drumbeats-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/asyncapi/drumbeats-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/drumbeats-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/data-model/drumbeats-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/drumbeats-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/drumbeats-io/changelog/drumbeats-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/drumbeats-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/conventions/drumbeats-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/drumbeats-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/drumbeats-io/sandbox/drumbeats-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/drumbeats-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/drumbeats-io/mcp/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/drumbeats-io/security/drumbeats-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/drumbeats-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/drumbeats-io/scopes/drumbeats-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/drumbeats-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/lifecycle/drumbeats-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/drumbeats-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/errors/drumbeats-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/drumbeats-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/errors/drumbeats-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/drumbeats-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/drumbeats-io/conformance/drumbeats-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drumbeats-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/drumbeats-io/overlays/drumbeats-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/drumbeats-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/drumbeats-io/llms/drumbeats-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drumbeats-io-llms.txt
- group: build
  href: https://artifacts.apis.io/drumbeats-io/mcp/drumbeats-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/drumbeats-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/drumbeats-io/mcp/drumbeats-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/drumbeats-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/drumbeats-io/well-known/drumbeats-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drumbeats-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/drumbeats-io/hosts/drumbeats-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/drumbeats-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/drumbeats-io/integrations/drumbeats-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/drumbeats-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/drumbeats-io/vendors/drumbeats-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/drumbeats-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/drumbeats-io/packages/drumbeats-io-packages.yml
  title: ''
  type: SDKs
  url: packages/drumbeats-io-packages.yml
- group: build
  href: https://artifacts.apis.io/drumbeats-io/packages/drumbeats-io-packages.yml
  title: ''
  type: Packages
  url: packages/drumbeats-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.drumbeats.io/drumbeats
- group: auth
  href: https://artifacts.apis.io/drumbeats-io/authentication/drumbeats-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drumbeats-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://drumbeats.io/
- group: docs
  title: ''
  type: Documentation
  url: https://drumbeats.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://drumbeats.io/docs/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://drumbeats.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://drumbeats.io/docs/support
- group: company
  title: ''
  type: Blog
  url: https://drumbeats.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drumbeats-io
- group: commercial
  title: ''
  type: Pricing
  url: https://drumbeats.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://drumbeats.io/register
- group: start
  title: ''
  type: Login
  url: https://drumbeats.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drumbeats.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drumbeats.io/privacy
- group: auth
  href: https://artifacts.apis.io/drumbeats-io/security/drumbeats-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drumbeats-io-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://drumbeats.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://drumbeats.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://drumbeats.io/privacy
created: '2026-12-24'
description: Drumbeats.io is an operational monitoring service for cron jobs, scheduled tasks, queue workers, event-driven workflows, websites and APIs. Jobs report runs with an unauthenticated HTTP Ping API (start, success, fail, log and exit-code signals), Drumbeats detects missed, failed, hung and slow runs, opens incidents and alerts through email, Slack, Telegram, Discord, Microsoft Teams, Google Chat, ntfy, PagerDuty or webhooks. A key-authenticated REST API manages monitors, incidents, projects and notification routing, and an official MCP server (hosted over OAuth at api.drumbeats.io/mcp or run locally with npx) lets AI agents manage monitoring and report their own scheduled runs. Drumbeats is operated by Lucky S Software (sole proprietor Samed Kahyaoğlu), Türkiye, per its privacy policy.
image: https://drumbeats.io/og-image.png?v=2026-05-orange
json_schemas:
- name: CreateMonitorRequest
  property_count: 16
  slug: drumbeats-io-create-monitor-request
- name: Incident
  property_count: 11
  slug: drumbeats-io-incident
- name: PingPausedResponse
  property_count: 4
  slug: drumbeats-io-ping-paused-response
- name: PingRecordedWithEventResponse
  property_count: 5
  slug: drumbeats-io-ping-recorded-with-event-response
- name: Project
  property_count: 9
  slug: drumbeats-io-project
- name: UpdateMonitorRequest
  property_count: 16
  slug: drumbeats-io-update-monitor-request
jsonld:
- class_count: 28
  name: Drumbeats Io Context
  property_count: 78
  slug: drumbeats-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.drumbeats.io requiring OAuth; 19 tools listed.
  name: Drumbeats.io MCP
  slug: drumbeats-io-mcp
modified: '2026-12-25'
name: Drumbeats.io
nav: Providers
network: true
overview: 'Drumbeats.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Incidents API, Monitors API, Notification Channels API, and 4 more. Tagged areas include Company, Monitoring, Cron Jobs, Heartbeat Monitoring, and Uptime Monitoring.


  The Drumbeats.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Drumbeats.io''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 40 more developer resources.'
plans:
- name: Drumbeats.io Plans Pricing
  plan_count: 5
  slug: drumbeats-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Drumbeats.io Rate Limits
  slug: drumbeats-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Drumbeats.io API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: drumbeats-io-rules
scopes:
- name: Drumbeats.io Scopes
  scope_count: 5
  slug: drumbeats-io-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.0
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 79.0
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Drumbeats.io Authentication
  slug: drumbeats-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Drumbeats.io Domain Security
  slug: drumbeats-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Drumbeats.io Vulnerability Disclosure
  slug: drumbeats-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: drumbeats-io-monitor-a-scheduled-job
  slug: drumbeats-io-monitor-a-scheduled-job
  url: https://artifacts.apis.io/drumbeats-io/skills/drumbeats-io-monitor-a-scheduled-job.md
- name: drumbeats-io-pause-and-resume-monitoring
  slug: drumbeats-io-pause-and-resume-monitoring
  url: https://artifacts.apis.io/drumbeats-io/skills/drumbeats-io-pause-and-resume-monitoring.md
- name: drumbeats-io-triage-incidents
  slug: drumbeats-io-triage-incidents
  url: https://artifacts.apis.io/drumbeats-io/skills/drumbeats-io-triage-incidents.md
slug: drumbeats-io
tags:
- Company
- Monitoring
- Cron Jobs
- Heartbeat Monitoring
- Uptime Monitoring
- Incident Management
- Alerting
- MCP
- DevOps
website: https://drumbeats.io/
---
