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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FCHQ Agentic Access
  operation_count: 36
  slug: fchq-io-agentic-access
  summary_line: 36 operations · 1 acting
api_count: 1
apis:
- description: Free, read-only remote MCP server (Streamable HTTP) exposing FCHQ's public Fortnite Creative island data and UEFN props as tools for searching and comparing islands, island analytics, genre benchmarks
  name: FCHQ MCP Server
  slug: fchq-mcp-server
- baseURL: https://api.fchq.io
  baseurl_source: declared
  description: Creator profiles, portfolios, ranks, and earnings.
  name: FCHQ Creators API
  slug: fchq-io-creators-api
- baseURL: https://api.fchq.io
  baseurl_source: declared
  description: Current panels and historical placements.
  name: FCHQ Discover API
  slug: fchq-io-discover-api
- baseURL: https://api.fchq.io
  baseurl_source: declared
  description: Ecosystem CCU, official player counts, and service status.
  name: FCHQ Fortnite API
  slug: fchq-io-fortnite-api
- baseURL: https://api.fchq.io
  baseurl_source: declared
  description: Discover genre catalog and map leaderboards.
  name: FCHQ Genres API
  slug: fchq-io-genres-api
- baseURL: https://api.fchq.io
  baseurl_source: declared
  description: Map detail, metrics, ranks, retention, earnings, and discovery.
  name: FCHQ Maps API
  slug: fchq-io-maps-api
- baseURL: https://api.fchq.io
  baseurl_source: declared
  description: Your key usage and the shared taxonomy.
  name: FCHQ Meta API
  slug: fchq-io-meta-api
- baseURL: https://api.fchq.io
  baseurl_source: declared
  description: Plain-text and map-code search over the map catalog.
  name: FCHQ Search API
  slug: fchq-io-search-api
artifact_total: 27
asyncapis:
- description: ''
  name: Fchq Io Map Notification Webhooks
  slug: fchq-io-map-notification-webhooks
common:
- group: build
  href: https://artifacts.apis.io/fchq-io/integrations/fchq-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fchq-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/fchq-io/agentic-access/fchq-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fchq-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fchq-io/rate-limits/fchq-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fchq-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fchq-io/plans/fchq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fchq-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/rules/fchq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fchq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/json-ld/fchq-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fchq-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fchq-io/vocabulary/fchq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fchq-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fchq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/asyncapi/fchq-io-map-notification-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fchq-io-map-notification-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/data-model/fchq-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fchq-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fchq-io/cli/fchq-io-cli.yml
  title: ''
  type: CLI
  url: cli/fchq-io-cli.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/conventions/fchq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fchq-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fchq-io/scopes/fchq-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fchq-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/lifecycle/fchq-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fchq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/errors/fchq-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fchq-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/errors/fchq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fchq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fchq-io/conformance/fchq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fchq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fchq-io/llms/fchq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fchq-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fchq-io/mcp/fchq-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fchq-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fchq-io/mcp/fchq-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fchq-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fchq-io/well-known/fchq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fchq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fchq-io/hosts/fchq-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fchq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fchq-io/vendors/fchq-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fchq-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fchq-io/packages/fchq-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fchq-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fchq-io/packages/fchq-io-packages.yml
  title: ''
  type: Packages
  url: packages/fchq-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fchq-io/authentication/fchq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fchq-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fchq.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fchq.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fchq.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://fchq.io/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://fchq.io/developers
- group: start
  title: ''
  type: SignUp
  url: https://fchq.io/account/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fchq.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fchq.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fchq.io/status/fchq
- group: company
  title: ''
  type: Newsroom
  url: https://fchq.io/news
- group: operate
  title: ''
  type: Support
  url: https://fchq.io/contact
- group: company
  title: ''
  type: About
  url: https://fchq.io/about
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/fchq
- group: auth
  href: https://artifacts.apis.io/fchq-io/security/fchq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fchq-io-domain-security.yml
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://fchq.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fchq.io/privacy
created: '2026-12-25'
description: FCHQ (fchq.io, formerly Fortnite Creative HQ, operated by Metavision, Incorporated doing business as FCHQ) is a Fortnite Creative discovery, analytics and promotion platform for players, creators and brands. It publishes the FCHQ Data API, a Bearer-key REST API at api.fchq.io serving map metrics with history beyond Epic's public window, player counts, Discover placements, genre and creator rankings, retention and earnings estimates, described by a first-party OpenAPI 3.1 contract, plus a free, read-only remote MCP server at mcp.fchq.io/mcp listed in the official MCP Registry as io.fchq/fchq. FCHQ is not affiliated with Epic Games.
image: https://fchq.io/api/og/card.png?k=home&s=2026122500
json_schemas:
- name: CreatorProfile
  property_count: 11
  slug: fchq-io-creator-profile
- name: DiscoverPanelsResponse
  property_count: 3
  slug: fchq-io-discover-panels-response
- name: FortniteMetricsResponse
  property_count: 3
  slug: fchq-io-fortnite-metrics-response
- name: MapDetail
  property_count: 33
  slug: fchq-io-map-detail
- name: MapSummary
  property_count: 12
  slug: fchq-io-map-summary
- name: Usage
  property_count: 5
  slug: fchq-io-usage
jsonld:
- class_count: 35
  name: Fchq Io Context
  property_count: 103
  slug: fchq-io-context
layout: provider
mcp_servers:
- description: FCHQ operates an official remote MCP server (Streamable HTTP) at https://mcp.fchq.io/mcp, advertised in its llms.txt and agents.md and listed in the official MCP Registry as io.fchq/fchq. Every tool i
  name: FCHQ MCP Server
  slug: fchq
modified: '2026-12-25'
name: FCHQ
nav: Providers
network: true
overview: 'FCHQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Creators API, Discover API, Fortnite API, and 5 more. Tagged areas include Company, Gaming, Fortnite, Analytics, and Game Data.


  The FCHQ catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FCHQ''s developer surface includes CLI, authentication, documentation, API reference, pricing, signup flow, support, and 35 more developer resources.'
plans:
- name: FCHQ Plans Pricing
  plan_count: 4
  slug: fchq-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 9
  name: FCHQ Rate Limits
  slug: fchq-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: FCHQ API Rules
  rule_count: 70
  severity_counts:
    error: 60
    hint: 0
    info: 4
    warn: 6
  slug: fchq-io-rules
scopes:
- name: FCHQ Scopes
  scope_count: 1
  slug: fchq-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.29
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FCHQ Authentication
  slug: fchq-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: FCHQ Domain Security
  slug: fchq-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: analyze-map-performance
  slug: fchq-io-analyze-map-performance
  url: https://artifacts.apis.io/fchq-io/skills/fchq-io-analyze-map-performance.md
- name: research-genre-and-creators
  slug: fchq-io-research-genre-and-creators
  url: https://artifacts.apis.io/fchq-io/skills/fchq-io-research-genre-and-creators.md
- name: track-discover-placements
  slug: fchq-io-track-discover-placements
  url: https://artifacts.apis.io/fchq-io/skills/fchq-io-track-discover-placements.md
slug: fchq-io
tags:
- Company
- Gaming
- Fortnite
- Analytics
- Game Data
- MCP
- Creators
- Metrics
website: https://fchq.io/
---
