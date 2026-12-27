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
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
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
  score: 45.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://notifar.io/api/v1
  baseurl_source: declared
  description: REST API for managing monitors (create, update, pause, resume, check now, delete) and reading their status, raw check results, daily uptime and incidents, plus reference data for locations, notificati
  name: Notifario REST API
  slug: notifar-io-rest-api
- description: Remote MCP server (Streamable HTTP) that lets AI assistants such as Claude, ChatGPT, Cursor and Yandex AI Studio read monitors, check results, uptime, incidents, contacts, maintenance windows and stat
  name: Notifario MCP Server
  slug: notifar-io-mcp-server
artifact_total: 20
asyncapis:
- description: ''
  name: Notifar Io Webhooks
  slug: notifar-io-webhooks
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://notifar.io/status
- group: operate
  href: https://artifacts.apis.io/notifar-io/rate-limits/notifar-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notifar-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/notifar-io/plans/notifar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notifar-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/notifar-io/rules/notifar-io-rules.yml
  title: ''
  type: Spectral
  url: rules/notifar-io-rules.yml
- group: design
  href: https://artifacts.apis.io/notifar-io/json-ld/notifar-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notifar-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/notifar-io/vocabulary/notifar-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notifar-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/notifar-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/notifar-io/asyncapi/notifar-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/notifar-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/notifar-io/data-model/notifar-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notifar-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/notifar-io/conventions/notifar-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notifar-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/notifar-io/authentication/notifar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notifar-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/notifar-io/scopes/notifar-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/notifar-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/notifar-io/errors/notifar-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/notifar-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/notifar-io/conformance/notifar-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notifar-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/notifar-io/mcp/notifar-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/notifar-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/notifar-io/mcp/notifar-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/notifar-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/notifar-io/well-known/notifar-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notifar-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/notifar-io/hosts/notifar-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/notifar-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/notifar-io/integrations/notifar-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/notifar-io-integration-edges.yml
- group: design
  title: ''
  type: Webhooks
  url: https://notifar.io/notify/webhook
- group: auth
  href: https://artifacts.apis.io/notifar-io/security/notifar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notifar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notifar.io/
- group: docs
  title: ''
  type: Documentation
  url: https://notifar.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://notifar.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://notifar.io/blog
- group: start
  title: ''
  type: Login
  url: https://notifar.io/login
- group: start
  title: ''
  type: SignUp
  url: https://notifar.io/register
- group: commercial
  title: ''
  type: Pricing
  url: https://notifar.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notifar.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notifar.io/oferta
- group: operate
  title: ''
  type: Support
  url: https://notifar.io/help
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://notifar.io/mcp
  - status: 200
    url: https://notifar.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Notifario (Нотифарио, notifar.io) is a Russian website and server monitoring service run by sole proprietor IP Morozov A. A. It checks sites, APIs, SSL certificates, domains, DNS, ping, TCP ports, mail servers, MySQL/PostgreSQL, server resources, cron heartbeats, blacklists and availability from Russia, from monitoring points in Russia and Europe, and alerts via Telegram, MAX, SMS, voice call, email and signed webhooks. It publishes a REST API (Bearer nfk_ keys) for monitors, results, uptime and incidents, and a remote MCP server at https://notifar.io/mcp with OAuth 2.1 for AI assistants.
image: https://notifar.io/img/og.png
json_schemas:
- name: GetApiV1IncidentsResponse
  property_count: 2
  slug: notifar-io-get-api-v1-incidents-response
- name: GetApiV1LocationsResponse
  property_count: 2
  slug: notifar-io-get-api-v1-locations-response
- name: GetApiV1MonitorsIdResponse
  property_count: 2
  slug: notifar-io-get-api-v1-monitors-id-response
- name: GetApiV1MonitorsResponse
  property_count: 2
  slug: notifar-io-get-api-v1-monitors-response
- name: PatchApiV1MonitorsIdRequest
  property_count: 5
  slug: notifar-io-patch-api-v1-monitors-id-request
- name: PostApiV1MonitorsRequest
  property_count: 9
  slug: notifar-io-post-api-v1-monitors-request
jsonld:
- class_count: 13
  name: Notifar Io Context
  property_count: 21
  slug: notifar-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at notifar.io over streamable HTTP requiring OAuth; 26 tools listed.
  name: Notifario
  slug: notifario
modified: '2026-12-25'
name: Notifario
nav: Providers
network: true
overview: 'Notifario is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Monitoring, Uptime Monitoring, Website Monitoring, and Server Monitoring.


  The Notifario catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Notifario''s developer surface includes authentication, documentation, API reference, engineering blog, signup flow, pricing, support, and 24 more developer resources.'
plans:
- name: Notifario Plans Pricing
  plan_count: 2
  slug: notifar-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Notifario Rate Limits
  slug: notifar-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Notifario API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: notifar-io-rules
scopes:
- name: Notifario Scopes
  scope_count: 2
  slug: notifar-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 42.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 34.6
    developer_ergonomics: 36.6
    discoverability: 68.3
    operational_transparency: 50.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Notifario Authentication
  slug: notifar-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Notifario Domain Security
  slug: notifar-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: notifar-io-create-website-monitor
  slug: notifar-io-create-website-monitor
  url: https://artifacts.apis.io/notifar-io/skills/notifar-io-create-website-monitor.md
- name: notifar-io-investigate-incident
  slug: notifar-io-investigate-incident
  url: https://artifacts.apis.io/notifar-io/skills/notifar-io-investigate-incident.md
- name: notifar-io-pause-for-maintenance
  slug: notifar-io-pause-for-maintenance
  url: https://artifacts.apis.io/notifar-io/skills/notifar-io-pause-for-maintenance.md
slug: notifar-io
tags:
- Company
- Monitoring
- Uptime Monitoring
- Website Monitoring
- Server Monitoring
- SSL Monitoring
- Incidents
- Status Pages
- MCP
- Russia
website: https://notifar.io/
---
