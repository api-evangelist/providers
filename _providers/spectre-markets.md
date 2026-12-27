---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/spectre-markets/security/spectre-markets-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/spectre-markets-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/spectre-markets/llms/spectre-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spectre-markets-llms.txt
- group: other
  href: https://artifacts.apis.io/spectre-markets/a2a/spectre-markets-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/spectre-markets-a2a.yml
- group: agent
  href: https://artifacts.apis.io/spectre-markets/mcp/spectre-markets-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spectre-markets-mcp.yml
- group: auth
  href: https://artifacts.apis.io/spectre-markets/well-known/spectre-markets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spectre-markets-security.txt
- group: agent
  href: https://artifacts.apis.io/spectre-markets/well-known/spectre-markets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spectre-markets-well-known.yml
- group: other
  href: https://artifacts.apis.io/spectre-markets/hosts/spectre-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spectre-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/spectre-markets/vendors/spectre-markets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spectre-markets-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spectre-markets/security/spectre-markets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spectre-markets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spectre-markets/security/spectre-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectre-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spectre.markets/
- group: docs
  title: ''
  type: Documentation
  url: https://spectre.markets/about
- group: start
  title: ''
  type: GettingStarted
  url: https://spectre.markets/how-to
- group: operate
  title: ''
  type: Support
  url: https://spectre.markets/contact
- group: company
  title: ''
  type: Blog
  url: https://spectre.markets/blog/tradingview-charts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spectre.markets/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spectre.markets/legal/terms
coverage:
  checked: '2026-11-25'
  detail: API reference page returns 404 for spec URLs and no OpenAPI/Swagger files are available.
  evidence:
  - status: 404
    url: https://spectre.markets/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Spectre Markets provides a free market‑levels platform delivering daily trading level data for futures and crypto (NQ, ES, BTC, ETH, GC). It offers research, educational content, and an open MCP API without authentication, emphasizing that it is not financial advice and that trading carries risk. The service includes charts, methodology, and a Discord community for support.
image: https://spectre.markets/assets/hf/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at spectre.markets.
  name: Spectre Markets MCP Server
  slug: spectre-markets-mcp-yml
modified: '2026-11-25'
name: Spectre Markets
nav: Providers
network: true
overview: 'Spectre Markets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Markets, Trading, Research, and OpenAPI.


  Spectre Markets'' developer surface includes documentation, getting-started guide, support, engineering blog, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 20.6
      score: 20.7
      weight: 0.15
    base: 17.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spectre Markets Domain Security
  slug: spectre-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spectre Markets Vulnerability Disclosure
  slug: spectre-markets-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spectre-markets
tags:
- Finance
- Markets
- Trading
- Research
- OpenAPI
website: https://spectre.markets/
---
