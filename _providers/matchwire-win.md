---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Unified API for mapping prediction market events across venues, providing market data and betting endpoints.
  name: Matchwire API
  slug: matchwire-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/matchwire-win/conventions/matchwire-win-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matchwire-win-conventions.yml
- group: auth
  href: https://artifacts.apis.io/matchwire-win/authentication/matchwire-win-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matchwire-win-authentication.yml
- group: agent
  href: https://artifacts.apis.io/matchwire-win/llms/matchwire-win-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matchwire-win-llms.txt
- group: other
  href: https://artifacts.apis.io/matchwire-win/hosts/matchwire-win-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matchwire-win-hosts.yml
- group: other
  href: https://artifacts.apis.io/matchwire-win/vendors/matchwire-win-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matchwire-win-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matchwire.win/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matchwire.win/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://matchwire.win/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://matchwire.win/docs/
- group: auth
  href: https://artifacts.apis.io/matchwire-win/security/matchwire-win-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matchwire-win-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matchwire.win/
coverage:
  checked: '2026-11-18'
  detail: Docs are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing API host and docs pages.
  evidence:
  - status: 404
    url: https://api.matchwire.win/openapi.json
  - status: 200
    url: https://matchwire.win/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Matchwire provides a unified API that maps identical prediction market events across multiple venues such as Polymarket International, Polymarket US, Kalshi, and PredictFun. It offers a single endpoint for agents to retrieve market data, place bets, and access tools via its MCP (Machine-Readable Contract Protocol). The service includes comprehensive documentation, pricing details, and clear privacy and terms policies.
image: https://matchwire.win/og.png?v=2
layout: provider
modified: '2026-11-18'
name: Matchwire
nav: Providers
network: true
overview: 'Matchwire is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Prediction Markets, Market Data, Sports Betting, Real-Time Streaming, and Alias Mapping.


  Matchwire''s developer surface includes authentication, pricing, getting-started guide, and 8 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 16.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matchwire-win/matchwire-win-2026-12-08T230322.png
security:
- kind: authentication
  name: Matchwire Authentication
  slug: matchwire-win-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Matchwire Domain Security
  slug: matchwire-win-domain-security
  summary_line: TLSv1.3 · DMARC
slug: matchwire-win
tags:
- Prediction Markets
- Market Data
- Sports Betting
- Real-Time Streaming
- Alias Mapping
- Commercial License
website: https://matchwire.win/
---
