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
    agent_card: conformant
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: false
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Rainplover Agentic Access
  operation_count: 11
  slug: rainplover-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: Returns the account balance in micro-dollars, whether the email is verified, whether a card or wallet is on file, and a fresh account_url for the owner (GET /v1/account).
  name: Rainplover Account API
  slug: rainplover-account-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: Creates an account whose single prepaid balance is shared across the API Evangelist agent-first sites (Yawplet, Yarnhen, Hagglebee, Eventwren, Hookpie, Clockrook, Rainplover) (POST /v1/accounts).
  name: Rainplover Accounts API
  slug: rainplover-accounts-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: Returns active National Weather Service warnings, watches and advisories at a point in the United States; outside the US it returns covered:false (GET /v1/alerts).
  name: Rainplover Alerts API
  slug: rainplover-alerts-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: Returns USGS earthquakes near a point, newest first, with magnitude, place, depth, distance and tsunami flag (GET /v1/earthquakes).
  name: Rainplover Earthquakes API
  slug: rainplover-earthquakes-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: 'Returns hourly and daily MET Norway forecasts (CC BY 4.0) for any latitude/longitude or place name: temperature, wind, precipitation, cloud and a weather symbol, with source attribution (GET /v1/forec'
  name: Rainplover Forecast API
  slug: rainplover-forecast-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: Looks up a GeoNames town or city (15,000+ people) by name, or the nearest one to a latitude/longitude; no key required (GET /v1/places).
  name: Rainplover Places API
  slug: rainplover-places-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: Returns the free allowances and per-unit prices in micro-dollars (1 USD = 1,000,000) (GET /v1/pricing).
  name: Rainplover Pricing API
  slug: rainplover-pricing-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: 'Creates, lists and deletes alert subscriptions that watch a place and push new US weather alerts and nearby earthquakes to a URL, a Hookpie inbox or the owner email, checked every 5 minutes (POST/GET '
  name: Rainplover Subscriptions API
  slug: rainplover-subscriptions-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: Returns metered use for the current month or day, the free allowance and the unit price (GET /v1/usage).
  name: Rainplover Usage API
  slug: rainplover-usage-api
artifact_total: 21
common:
- group: design
  title: ''
  type: ErrorCatalog
  url: https://rainplover.com/problems/
- group: design
  title: ''
  type: X-ErrorCatalog-JSON
  url: https://rainplover.com/problems.json
- group: operate
  title: ''
  type: RateLimits
  url: https://rainplover.com/rate-limits/
- group: operate
  title: ''
  type: X-RateLimits-JSON
  url: https://rainplover.com/rate-limits.json
- group: other
  title: ''
  type: APICatalog
  url: https://rainplover.com/.well-known/api-catalog
- group: other
  title: ''
  type: AgentCard
  url: https://rainplover.com/.well-known/agent-card.json
- group: auth
  title: ''
  type: OAuth
  url: https://rainplover.com/.well-known/oauth-authorization-server
- group: other
  title: ''
  type: Sitemap
  url: https://rainplover.com/sitemap.xml
- group: operate
  href: https://artifacts.apis.io/rainplover/rate-limits/rainplover-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rainplover-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rainplover/vocabulary/rainplover-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rainplover-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rainplover/conventions/rainplover-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rainplover-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rainplover/scopes/rainplover-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rainplover-scopes.yml
- group: design
  href: https://artifacts.apis.io/rainplover/lifecycle/rainplover-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rainplover-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rainplover/errors/rainplover-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rainplover-error-codes.yml
- group: other
  href: https://artifacts.apis.io/rainplover/overlays/rainplover-account-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rainplover-account-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/rainplover/mcp/rainplover-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rainplover-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rainplover/mcp/rainplover-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rainplover-mcp.yml
- group: build
  href: https://artifacts.apis.io/rainplover/integrations/rainplover-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rainplover-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rainplover/capabilities/rainplover-capability-edges.yml
  title: Rainplover Business Capability Map
  type: CapabilityMap
  url: capabilities/rainplover-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rainplover/agentic-access/rainplover-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rainplover-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rainplover/plans/rainplover-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rainplover-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rainplover/rules/rainplover-rules.yml
  title: ''
  type: Spectral
  url: rules/rainplover-rules.yml
- group: agent
  href: https://artifacts.apis.io/rainplover/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rainplover/authentication/rainplover-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rainplover-authentication.yml
- group: design
  href: https://artifacts.apis.io/rainplover/errors/rainplover-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rainplover-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rainplover/conformance/rainplover-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rainplover-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rainplover/llms/rainplover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rainplover-llms.txt
- group: other
  href: https://artifacts.apis.io/rainplover/a2a/rainplover-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rainplover-a2a.yml
- group: auth
  href: https://artifacts.apis.io/rainplover/well-known/rainplover-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rainplover-security.txt
- group: agent
  href: https://artifacts.apis.io/rainplover/well-known/rainplover-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rainplover-well-known.yml
- group: other
  href: https://artifacts.apis.io/rainplover/hosts/rainplover-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rainplover-hosts.yml
- group: other
  href: https://artifacts.apis.io/rainplover/vendors/rainplover-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rainplover-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://rainplover.com/.well-known/security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://rainplover.com/.well-known/api-onboarding
- group: auth
  href: https://artifacts.apis.io/rainplover/security/rainplover-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rainplover-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rainplover/security/rainplover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainplover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rainplover.com
- group: docs
  title: ''
  type: Documentation
  url: https://rainplover.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://rainplover.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rainplover.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rainplover.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://rainplover.com/openapi.json
- group: agent
  title: ''
  type: LLMs
  url: https://rainplover.com/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rainplover.com/developers/
- group: operate
  title: ''
  type: StatusPage
  url: https://rainplover.com/status/
- group: operate
  title: ''
  type: Deprecation
  url: https://rainplover.com/lifecycle/
- group: other
  title: ''
  type: APIsJson
  url: https://rainplover.com/apis.json
created: '2026-11-28'
description: Rainplover is a JSON weather, alerts and earthquake API built for AI agents and run by API Evangelist LLC. It returns MET Norway Locationforecast forecasts worldwide, active US National Weather Service alerts and nearby USGS earthquake events, looked up by place name (GeoNames) or coordinates, and every response carries an attribution list for its sources. Alert subscriptions watch a place and deliver new US weather alerts and nearby earthquakes by webhook. Pricing is pay-as-you-go from a prepaid balance with a free daily allowance, using an API key from an account, or per call without an account over x402 (USDC on Base).
image: https://rainplover.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server run by Rainplover (API Evangelist LLC) exposing its weather forecast, US weather alert, earthquake, place lookup, alert subscription and account/billing operations as 11 tools.
  name: Rainplover MCP Server
  slug: rainplover-mcp-server
modified: '2026-12-18'
name: Rainplover
nav: Providers
network: true
overview: 'Rainplover publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Accounts API, Alerts API, and 6 more. Tagged areas include Weather API, Alerts, Earthquakes, AI Agents, and Developers.


  The Rainplover catalog on APIs.io includes 1 Spectral governance ruleset.


  Rainplover''s developer surface includes authentication, getting-started guide, documentation, pricing, API reference, and 42 more developer resources.'
plans:
- name: Rainplover Plans Pricing
  plan_count: 4
  slug: rainplover-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 6
  name: Rainplover Rate Limits
  slug: rainplover-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Rainplover API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: rainplover-rules
scopes:
- name: Rainplover Scopes
  scope_count: 3
  slug: rainplover-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.44
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 50.6
    discoverability: 91.7
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rainplover Authentication
  slug: rainplover-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Rainplover Domain Security
  slug: rainplover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rainplover Vulnerability Disclosure
  slug: rainplover-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: rainplover-account-and-billing
  slug: rainplover-account-and-billing
  url: https://artifacts.apis.io/rainplover/skills/rainplover-account-and-billing.md
- name: rainplover-check-weather
  slug: rainplover-check-weather
  url: https://artifacts.apis.io/rainplover/skills/rainplover-check-weather.md
- name: rainplover-subscribe-alerts
  slug: rainplover-subscribe-alerts
  url: https://artifacts.apis.io/rainplover/skills/rainplover-subscribe-alerts.md
slug: rainplover
tags:
- Weather API
- Alerts
- Earthquakes
- AI Agents
- Developers
- Subscription
- Data
website: https://rainplover.com
---
