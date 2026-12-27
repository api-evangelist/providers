---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Helious Agentic Access
  operation_count: 66
  slug: helious-io-agentic-access
  summary_line: 66 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: OAuth 2.1 so an agent can act for a person without a pasted key, and the agent-to-agent endpoint for asking the desk a question in plain words.
  name: Helious Agent sign-in and A2A API
  slug: helious-io-agent-sign-in-and-a2a-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: The Ask Helious API from Helious — 1 operation(s) for ask helious.
  name: Helious Ask Helious API
  slug: helious-io-ask-helious-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: 'The FX momentum, implied volatility, correlation and Hormuz boards: newest reading plus history.'
  name: Helious Boards API
  slug: helious-io-boards-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: Every tracked US economic series, the calendar, and release prints with their surprise scores.
  name: Helious Economic data API
  slug: helious-io-economic-data-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: 'The Helious feed: the news wire and the desk''s own posts, each with a score for bonds and one for stocks.'
  name: Helious News and feed API
  slug: helious-io-news-and-feed-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: Live Treasury yields, spreads, the curve regime and its history.
  name: Helious Rates and curve API
  slug: helious-io-rates-and-curve-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: Glossary, the measured capture latency and supporting reference data.
  name: Helious Reference API
  slug: helious-io-reference-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: The Series API from Helious — 2 operation(s) for series.
  name: Helious Series API
  slug: helious-io-series-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: FOMC meetings, the roster and upcoming speakers.
  name: Helious The Fed API
  slug: helious-io-the-fed-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: The The squawk API from Helious — 2 operation(s) for the squawk.
  name: Helious The squawk API
  slug: helious-io-the-squawk-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: Auction results by tenor, with the tail against the when-issued yield.
  name: Helious Treasury auctions API
  slug: helious-io-treasury-auctions-api
- baseURL: https://api.helious.io
  baseurl_source: declared
  description: What your key is and what it may do.
  name: Helious Your key API
  slug: helious-io-your-key-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/helious-io/capabilities/helious-io-capability-edges.yml
  title: Helious Business Capability Map
  type: CapabilityMap
  url: capabilities/helious-io-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://helious.io/developers/
- group: agent
  href: https://artifacts.apis.io/helious-io/agentic-access/helious-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helious-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/helious-io/plans/helious-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helious-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/helious-io/rules/helious-io-rules.yml
  title: ''
  type: Spectral
  url: rules/helious-io-rules.yml
- group: design
  href: https://artifacts.apis.io/helious-io/json-ld/helious-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helious-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/helious-io/vocabulary/helious-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helious-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/helious-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helious-io/data-model/helious-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helious-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/helious-io/security/helious-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/helious-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/helious-io/authentication/helious-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helious-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/helious-io/errors/helious-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/helious-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/helious-io/conformance/helious-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helious-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/helious-io/llms/helious-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helious-io-llms.txt
- group: other
  href: https://artifacts.apis.io/helious-io/a2a/helious-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/helious-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/helious-io/mcp/helious-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helious-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/helious-io/well-known/helious-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/helious-io-security.txt
- group: auth
  href: https://artifacts.apis.io/helious-io/well-known/helious-io-helious-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/helious-io-helious-security.txt
- group: agent
  href: https://artifacts.apis.io/helious-io/well-known/helious-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helious-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/helious-io/hosts/helious-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helious-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/helious-io/vendors/helious-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helious-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://helious.io/status
- group: operate
  title: ''
  type: Roadmap
  url: https://helious.io/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://helious.io/news
- group: company
  title: ''
  type: Blog
  url: https://helious.io/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.helious.io</code
- group: auth
  href: https://artifacts.apis.io/helious-io/scopes/helious-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/helious-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/helious-io/security/helious-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/helious-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/helious-io/security/helious-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helious-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helious.io/
- group: docs
  title: ''
  type: Documentation
  url: https://helious.io/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://helious.io/usage
- group: operate
  title: ''
  type: Support
  url: https://helious.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://helious.io/pricing
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://helious.io/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Helious provides a live US market news terminal delivering real‑time economic calendar events, Treasury auction results, and release forecasts. Users can view live squawk, score releases against consensus instantly, and track yield curves and Fed speaker commentary, all without a subscription card.
image: https://helious.io/og-default.png?v=2
json_schemas:
- name: Envelope
  property_count: 6
  slug: helious-io-envelope
- name: FeedItem
  property_count: 17
  slug: helious-io-feed-item
jsonld:
- class_count: 3
  name: Helious Io Context
  property_count: 33
  slug: helious-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at helious.io.
  name: Helious MCP Server
  slug: helious-io-mcp-yml
modified: '2026-11-11'
name: Helious
nav: Providers
network: true
overview: 'Helious publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agent sign-in and A2A API, Ask Helious API, Boards API, and 9 more. Tagged areas include Finance, Market Data, News, Economic Calendar, and Treasury.


  The Helious catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Helious'' developer surface includes API reference, authentication, engineering blog, documentation, getting-started guide, support, pricing, and 28 more developer resources.'
plans:
- name: Helious Plans Pricing
  plan_count: 5
  slug: helious-io-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Helious API Rules
  rule_count: 64
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 6
  slug: helious-io-rules
scopes:
- name: Helious Scopes
  scope_count: 4
  slug: helious-io-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 20.6
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.77
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 57.4
    discoverability: 86.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/helious-io/helious-io-2026-12-08T214226.png
security:
- kind: authentication
  name: Helious Authentication
  slug: helious-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Helious Domain Security
  slug: helious-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Helious Vulnerability Disclosure
  slug: helious-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: helious-io
tags:
- Finance
- Market Data
- News
- Economic Calendar
- Treasury
website: https://helious.io/
---
