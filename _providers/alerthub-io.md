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
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: AlertHub Agentic Access
  operation_count: 8
  slug: alerthub-io-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 2
apis:
- description: 'Hosted Streamable HTTP Model Context Protocol server at https://alerthub.io/mcp, secured with OAuth 2.1 + PKCE and Dynamic Client Registration, exposing send_alert, schedule_alert, list_recent_events '
  name: AlertHub MCP Server
  slug: alerthub-mcp
- baseURL: https://alerthub.io/api
  baseurl_source: declared
  description: Operations with events
  name: AlertHub Event API
  slug: alerthub-io-event-api
- baseURL: https://alerthub.io/api
  baseurl_source: declared
  description: Profile management
  name: AlertHub Profiles API
  slug: alerthub-io-profiles-api
- baseURL: https://alerthub.io/api
  baseurl_source: declared
  description: Scheduling of events
  name: AlertHub Schedule API
  slug: alerthub-io-schedule-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/alerthub-io/agentic-access/alerthub-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alerthub-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alerthub-io/rate-limits/alerthub-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alerthub-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alerthub-io/plans/alerthub-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alerthub-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alerthub-io/rules/alerthub-io-rules.yml
  title: ''
  type: Spectral
  url: rules/alerthub-io-rules.yml
- group: design
  href: https://artifacts.apis.io/alerthub-io/json-ld/alerthub-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alerthub-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/alerthub-io/vocabulary/alerthub-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alerthub-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alerthub-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alerthub-io/data-model/alerthub-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alerthub-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/alerthub-io/conventions/alerthub-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alerthub-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alerthub-io/scopes/alerthub-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alerthub-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/alerthub-io/errors/alerthub-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alerthub-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alerthub-io/conformance/alerthub-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alerthub-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alerthub-io/llms/alerthub-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alerthub-io-llms.txt
- group: build
  href: https://artifacts.apis.io/alerthub-io/mcp/alerthub-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alerthub-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alerthub-io/mcp/alerthub-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alerthub-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/alerthub-io/well-known/alerthub-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alerthub-io-security.txt
- group: agent
  href: https://artifacts.apis.io/alerthub-io/well-known/alerthub-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alerthub-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/alerthub-io/hosts/alerthub-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alerthub-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/alerthub-io/integrations/alerthub-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alerthub-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/alerthub-io/packages/alerthub-io-packages.yml
  title: ''
  type: SDKs
  url: packages/alerthub-io-packages.yml
- group: build
  href: https://artifacts.apis.io/alerthub-io/packages/alerthub-io-packages.yml
  title: ''
  type: Packages
  url: packages/alerthub-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://alerthub.io/security
- group: auth
  href: https://artifacts.apis.io/alerthub-io/authentication/alerthub-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alerthub-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alerthub-io/security/alerthub-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alerthub-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alerthub-io/security/alerthub-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alerthub-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alerthub.io/
- group: docs
  title: ''
  type: Documentation
  url: https://alerthub.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://alerthub.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://alerthub.io/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alerthubio
- group: commercial
  title: ''
  type: Pricing
  url: https://alerthub.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://alerthub.io/register
- group: start
  title: ''
  type: Login
  url: https://alerthub.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alerthub.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alerthub.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://alerthub.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://alerthub.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://alerthub.io/privacy
created: '2026-12-24'
description: AlertHub is a real-time event ingestion and multi-channel notification hub for developers and DevOps teams, operated by WrongAddress Ltd (England and Wales). Applications, cron jobs, CI pipelines and AI agents post events or schedule one-time and recurring (RFC 5545 RRULE) alerts through a REST API authenticated with an X-API-KEY header, and AlertHub routes them through notification profiles and routing rules to mobile push, email, Slack, Telegram, Discord, WhatsApp and upstream webhooks. It also runs a hosted Streamable HTTP MCP server secured with OAuth 2.1 + PKCE and publishes an open-source stdio MCP server and a GitHub Action.
image: https://alerthub.io/static/img/og-preview.png
json_schemas:
- name: Event
  property_count: 11
  slug: alerthub-io-event
- name: ScheduledEvent
  property_count: 15
  slug: alerthub-io-scheduled-event
jsonld:
- class_count: 10
  name: Alerthub Io Context
  property_count: 37
  slug: alerthub-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at alerthub.io requiring OAuth; 4 tools listed.
  name: AlertHub MCP Server
  slug: io-github-alerthubio-mcp-server
modified: '2026-12-24'
name: AlertHub
nav: Providers
network: true
overview: 'AlertHub publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Event API, Profiles API, Schedule API, and 1 more. Tagged areas include Company, Alerting, Notification, DevOps, and Monitoring.


  The AlertHub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AlertHub''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 31 more developer resources.'
plans:
- name: AlertHub Plans Pricing
  plan_count: 2
  slug: alerthub-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: AlertHub Rate Limits
  slug: alerthub-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: AlertHub API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: alerthub-io-rules
scopes:
- name: AlertHub Scopes
  scope_count: 4
  slug: alerthub-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.04
      facet: regulatory
      mean: 15.1
      score: 48.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.55
  coverage:
    artifact_dirs: 25
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AlertHub Authentication
  slug: alerthub-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: AlertHub Domain Security
  slug: alerthub-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AlertHub Vulnerability Disclosure
  slug: alerthub-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: alerthub-io-inspect-events
  slug: alerthub-io-inspect-events
  url: https://artifacts.apis.io/alerthub-io/skills/alerthub-io-inspect-events.md
- name: alerthub-io-schedule-recurring-alert
  slug: alerthub-io-schedule-recurring-alert
  url: https://artifacts.apis.io/alerthub-io/skills/alerthub-io-schedule-recurring-alert.md
- name: alerthub-io-send-alert
  slug: alerthub-io-send-alert
  url: https://artifacts.apis.io/alerthub-io/skills/alerthub-io-send-alert.md
slug: alerthub-io
tags:
- Company
- Alerting
- Notification
- DevOps
- Monitoring
- Webhook
- MCP
- Scheduling
website: https://alerthub.io/
---
