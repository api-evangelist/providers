---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: PingRobot Agentic Access
  operation_count: 31
  slug: pingrobot-io-agentic-access
  summary_line: 31 operations · 21 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI assistants list monitors and incidents, create and pause monitors, schedule maintenance and post status-page updates, using the same API keys as the RE
  name: PingRobot MCP Server
  slug: pingrobot-mcp-server
- baseURL: https://pingrobot.io/api/v1
  baseurl_source: declared
  description: The plan, its limits and usage.
  name: PingRobot Account API
  slug: pingrobot-io-account-api
- baseURL: https://pingrobot.io/api/v1
  baseurl_source: declared
  description: 'Where down and up alerts go: email, webhooks, Slack and Discord.'
  name: PingRobot Alert contacts API
  slug: pingrobot-io-alert-contacts-api
- baseURL: https://pingrobot.io/api/v1
  baseurl_source: declared
  description: Incidents, maintenance notices and notes on a status page, and its email subscribers.
  name: PingRobot Announcements API
  slug: pingrobot-io-announcements-api
- baseURL: https://pingrobot.io/api/v1
  baseurl_source: declared
  description: 'Planned pauses: no checks and no alerts while a window is active.'
  name: PingRobot Maintenance windows API
  slug: pingrobot-io-maintenance-windows-api
- baseURL: https://pingrobot.io/api/v1
  baseurl_source: declared
  description: Websites, APIs, keywords, TCP ports, DNS records and cron heartbeats.
  name: PingRobot Monitors API
  slug: pingrobot-io-monitors-api
- baseURL: https://pingrobot.io/api/v1
  baseurl_source: declared
  description: Public status pages.
  name: PingRobot Status pages API
  slug: pingrobot-io-status-pages-api
artifact_total: 26
asyncapis:
- description: ''
  name: Pingrobot Io Webhooks
  slug: pingrobot-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pingrobot-io/agentic-access/pingrobot-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pingrobot-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pingrobot-io/rate-limits/pingrobot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pingrobot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pingrobot-io/plans/pingrobot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pingrobot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pingrobot-io/rules/pingrobot-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pingrobot-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pingrobot-io/json-ld/pingrobot-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pingrobot-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pingrobot-io/vocabulary/pingrobot-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pingrobot-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pingrobot-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pingrobot-io/asyncapi/pingrobot-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pingrobot-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pingrobot-io/data-model/pingrobot-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pingrobot-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pingrobot-io/conventions/pingrobot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pingrobot-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pingrobot-io/lifecycle/pingrobot-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pingrobot-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pingrobot-io/errors/pingrobot-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pingrobot-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pingrobot-io/conformance/pingrobot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pingrobot-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/pingrobot-io/overlays/pingrobot-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pingrobot-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pingrobot-io/llms/pingrobot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pingrobot-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pingrobot-io/mcp/pingrobot-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pingrobot-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pingrobot-io/mcp/pingrobot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pingrobot-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pingrobot-io/hosts/pingrobot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pingrobot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pingrobot-io/integrations/pingrobot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pingrobot-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pingrobot-io/vendors/pingrobot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pingrobot-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://pingrobot.io/
- group: docs
  title: ''
  type: APIReference
  url: https://pingrobot.io/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://pingrobot.io/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://pingrobot.io/blog
- group: start
  title: ''
  type: Login
  url: https://pingrobot.io/app/login
- group: start
  title: ''
  type: SignUp
  url: https://pingrobot.io/app/login
- group: commercial
  title: ''
  type: Pricing
  url: https://pingrobot.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pingrobot.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pingrobot.io/terms
- group: operate
  title: ''
  type: Support
  url: https://pingrobot.io/contact
- group: auth
  href: https://artifacts.apis.io/pingrobot-io/authentication/pingrobot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pingrobot-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pingrobot-io/security/pingrobot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingrobot-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pingrobot.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://pingrobot.io/privacy
created: '2026-12-25'
description: PingRobot is an uptime monitoring service for websites, APIs, DNS records, TCP ports and cron heartbeats, with SSL and domain expiry reminders, maintenance windows, hosted status pages on custom domains, and alerts by email, signed webhooks, Slack, Discord and ntfy. It publishes a REST API described by an OpenAPI 3.1 document and a remote MCP server for AI assistants, both authenticated with the same bearer API keys and included in every paid plan. It is run by an independent developer in Türkiye.
image: https://pingrobot.io/og/home.png
json_schemas:
- name: AnnouncementInput
  property_count: 5
  slug: pingrobot-io-announcement-input
- name: Incident
  property_count: 7
  slug: pingrobot-io-incident
- name: MonitorInput
  property_count: 25
  slug: pingrobot-io-monitor-input
- name: Monitor
  property_count: 34
  slug: pingrobot-io-monitor
- name: PageInput
  property_count: 10
  slug: pingrobot-io-page-input
- name: WindowInput
  property_count: 9
  slug: pingrobot-io-window-input
jsonld:
- class_count: 13
  name: Pingrobot Io Context
  property_count: 73
  slug: pingrobot-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pingrobot.io over streamable HTTP requiring an API key; 22 tools listed.
  name: PingRobot MCP server
  slug: pingrobot-mcp-server
modified: '2026-12-25'
name: PingRobot
nav: Providers
network: true
overview: 'PingRobot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Alert contacts API, Announcements API, and 4 more. Tagged areas include Uptime Monitoring, Monitoring, Status Pages, Alerting, and Webhook.


  The PingRobot catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PingRobot''s developer surface includes API reference, documentation, engineering blog, signup flow, pricing, support, authentication, and 27 more developer resources.'
plans:
- name: PingRobot Plans Pricing
  plan_count: 2
  slug: pingrobot-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: PingRobot Rate Limits
  slug: pingrobot-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: PingRobot API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: pingrobot-io-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.73
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PingRobot Authentication
  slug: pingrobot-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PingRobot Domain Security
  slug: pingrobot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: create-api-monitor
  slug: pingrobot-io-create-api-monitor
  url: https://artifacts.apis.io/pingrobot-io/skills/pingrobot-io-create-api-monitor.md
- name: post-status-update
  slug: pingrobot-io-post-status-update
  url: https://artifacts.apis.io/pingrobot-io/skills/pingrobot-io-post-status-update.md
- name: schedule-maintenance
  slug: pingrobot-io-schedule-maintenance
  url: https://artifacts.apis.io/pingrobot-io/skills/pingrobot-io-schedule-maintenance.md
- name: triage-down-monitor
  slug: pingrobot-io-triage-down-monitor
  url: https://artifacts.apis.io/pingrobot-io/skills/pingrobot-io-triage-down-monitor.md
slug: pingrobot-io
tags:
- Uptime Monitoring
- Monitoring
- Status Pages
- Alerting
- Webhook
- MCP
- DevOps
- SSL Monitoring
website: https://pingrobot.io/
---
