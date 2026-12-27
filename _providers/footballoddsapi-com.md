---
access_model:
  confidence: high
  label: Free demo key, paid plan
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://footballoddsapi.com/llms.txt
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FootballOddsAPI Agentic Access
  operation_count: 7
  slug: footballoddsapi-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://footballoddsapi.com/v1
  baseurl_source: declared
  description: Prematch and live football odds, fixtures, value bets, arbitrages, early value bets, leagues and feeds as JSON over HTTPS, authenticated with an API key in the X-Api-Key header (the key demo is free).
  name: Football Odds API
  slug: football-odds-api
- description: Remote MCP server (Streamable HTTP) exposing the odds API as tools for AI agents; optional Authorization Bearer key, otherwise the tools answer as the free demo key. Registered as com.footballoddsapi/
  name: FootballOddsAPI MCP Server
  slug: mcp
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/footballoddsapi-com/agentic-access/footballoddsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/footballoddsapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/footballoddsapi-com/rate-limits/footballoddsapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/footballoddsapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/footballoddsapi-com/plans/footballoddsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/footballoddsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/conventions/footballoddsapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/footballoddsapi-com-conventions.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/footballoddsapi
- group: auth
  href: https://artifacts.apis.io/footballoddsapi-com/authentication/footballoddsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/footballoddsapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/rules/footballoddsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/footballoddsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/json-ld/footballoddsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/footballoddsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/vocabulary/footballoddsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/footballoddsapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/data-model/footballoddsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/footballoddsapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/errors/footballoddsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/footballoddsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/conformance/footballoddsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/footballoddsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/footballoddsapi-com/llms/footballoddsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/footballoddsapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/footballoddsapi-com/well-known/footballoddsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/footballoddsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/footballoddsapi-com/hosts/footballoddsapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/footballoddsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/footballoddsapi-com/vendors/footballoddsapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/footballoddsapi-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://footballoddsapi.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/footballoddsapi-com/security/footballoddsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/footballoddsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://footballoddsapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://footballoddsapi.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://footballoddsapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://footballoddsapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://footballoddsapi.com/llms.txt
- group: start
  title: ''
  type: Login
  url: https://footballoddsapi.com/account
- group: operate
  title: ''
  type: Support
  url: mailto:support@footballoddsapi.com
created: '2026-12-08'
description: 'Prematch and live football (soccer) odds for 130+ leagues from 20 odds feeds: 1X2, Asian handicap and over/under, with value bets and arbitrages worked out of them. JSON over HTTPS. FootballOddsAPI serves the data through a REST API keyed by an X-Api-Key header and a remote MCP server for AI agents; a free demo key needs no sign-up and returns odds delayed by 15 minutes, while one paid plan gives real-time data. Contact support@footballoddsapi.com.'
image: https://footballoddsapi.com/opengraph-image
json_schemas:
- name: Arbs
  property_count: 3
  slug: footballoddsapi-com-arbs
- name: Early
  property_count: 3
  slug: footballoddsapi-com-early
- name: Feeds
  property_count: 3
  slug: footballoddsapi-com-feeds
- name: Fixtures
  property_count: 3
  slug: footballoddsapi-com-fixtures
- name: Odds
  property_count: 4
  slug: footballoddsapi-com-odds
- name: Value
  property_count: 3
  slug: footballoddsapi-com-value
jsonld:
- class_count: 8
  name: Footballoddsapi Com Context
  property_count: 12
  slug: footballoddsapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at footballoddsapi.com requiring an API key; 10 tools listed.
  name: FootballOddsAPI MCP server
  slug: footballoddsapi-mcp-server
modified: '2026-12-19'
name: FootballOddsAPI
nav: Providers
network: true
overview: 'FootballOddsAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Football Odds API, and 1 more. Tagged areas include Company, Sports, Odds, Data, and Football.


  The FootballOddsAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FootballOddsAPI''s developer surface includes authentication, API reference, documentation, pricing, support, and 20 more developer resources.'
plans:
- name: FootballOddsAPI Plans Pricing
  plan_count: 2
  slug: footballoddsapi-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: FootballOddsAPI Rate Limits
  slug: footballoddsapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: FootballOddsAPI API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: footballoddsapi-com-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.38
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 30.5
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 20.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: FootballOddsAPI Authentication
  slug: footballoddsapi-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FootballOddsAPI Domain Security
  slug: footballoddsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: footballoddsapi-com
tags:
- Company
- Sports
- Odds
- Data
- Football
website: https://footballoddsapi.com
---
