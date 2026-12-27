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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 36.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.soccer-data.co
  baseurl_source: declared
  description: 'Soccer Data API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Soccer Data API
  slug: soccer-data-co-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/soccer-data-co/capabilities/soccer-data-co-capability-edges.yml
  title: Soccer Data Business Capability Map
  type: CapabilityMap
  url: capabilities/soccer-data-co-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/soccer-data-co/rate-limits/soccer-data-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soccer-data-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soccer-data-co/plans/soccer-data-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soccer-data-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/soccer-data-co/rules/soccer-data-co-rules.yml
  title: ''
  type: Spectral
  url: rules/soccer-data-co-rules.yml
- group: design
  href: https://artifacts.apis.io/soccer-data-co/json-ld/soccer-data-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soccer-data-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/soccer-data-co/vocabulary/soccer-data-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soccer-data-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soccer-data-co/data-model/soccer-data-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soccer-data-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/soccer-data-co/conventions/soccer-data-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soccer-data-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/soccer-data-co/authentication/soccer-data-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soccer-data-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/soccer-data-co/conformance/soccer-data-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soccer-data-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soccer-data-co/llms/soccer-data-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soccer-data-co-llms.txt
- group: build
  href: https://artifacts.apis.io/soccer-data-co/mcp/soccer-data-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/soccer-data-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/soccer-data-co/mcp/soccer-data-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soccer-data-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soccer-data-co/well-known/soccer-data-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soccer-data-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/soccer-data-co/hosts/soccer-data-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soccer-data-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/soccer-data-co/vendors/soccer-data-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soccer-data-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soccer-data.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soccer-data.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://soccer-data.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://soccer-data.co/blog
- group: docs
  title: ''
  type: APIReference
  url: https://soccer-data.co/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://soccer-data.co/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/soccer-data-co/security/soccer-data-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soccer-data-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soccer-data.co
- group: docs
  title: ''
  type: Documentation
  url: https://soccer-data.co/docs
- group: start
  title: ''
  type: SignUp
  url: https://soccer-data.co/register
coverage:
  checked: '2026-11-13'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://soccer-data.co/docs/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Soccer Data provides a comprehensive REST API delivering accurate and complete football statistics, including fixtures, live scores, line‑ups, player stats, standings and betting odds for over 1,100 competitions across more than 150 countries. The service aggregates data from five bookmakers and offers ten years of historical data, enabling developers to build rich sports applications with detailed match information and analytics.
image: https://soccer-data.co/soccer-data-og.png
json_schemas:
- name: GetMatchesMatchidOddsLiveResponse
  property_count: 21
  slug: soccer-data-co-get-matches-matchid-odds-live-response
- name: GetTeamsResponse
  property_count: 13
  slug: soccer-data-co-get-teams-response
- name: GetTeamsTeamidResponse
  property_count: 12
  slug: soccer-data-co-get-teams-teamid-response
- name: GetTeamsTeamidStatsResponse
  property_count: 16
  slug: soccer-data-co-get-teams-teamid-stats-response
- name: GetV1MatchesResponse
  property_count: 21
  slug: soccer-data-co-get-v1-matches-response
- name: GetV1TeamsTeamidStatsResponse
  property_count: 16
  slug: soccer-data-co-get-v1-teams-teamid-stats-response
jsonld:
- class_count: 11
  name: Soccer Data Co Context
  property_count: 57
  slug: soccer-data-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at soccer-data.co requiring an API key.
  name: Soccer Data MCP Server
  slug: soccer-data-co-mcp-yml
modified: '2026-11-13'
name: Soccer Data
nav: Providers
network: true
overview: 'Soccer Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Football API, Live Scores, Odds, Betting, and Fantasy Games.


  The Soccer Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Soccer Data''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, signup flow, and 19 more developer resources.'
plans:
- name: Soccer Data Plans Pricing
  plan_count: 3
  slug: soccer-data-co-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: Soccer Data Rate Limits
  slug: soccer-data-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Soccer Data API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 2
  slug: soccer-data-co-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 41.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.34
  coverage:
    artifact_dirs: 23
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Soccer Data Authentication
  slug: soccer-data-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Soccer Data Domain Security
  slug: soccer-data-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: soccer-data-co
tags:
- Football API
- Live Scores
- Odds
- Betting
- Fantasy Games
website: https://soccer-data.co
---
