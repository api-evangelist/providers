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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.bybit.com
  baseurl_source: declared
  description: Bybit is a cryptocurrency exchange whose V5 API unifies spot, derivatives (USDT/USDC perpetuals, inverse contracts), options and account management behind one REST interface at api.bybit.com, with pub
  name: Bybit V5 API
  slug: bybit
artifact_total: 4
asyncapis:
- description: 'AsyncAPI definition for the Bybit V5 WebSocket API. Bybit exposes five public WebSocket endpoints split by product (spot, linear, inverse, option, spread) plus a single authenticated private endpoint '
  name: Bybit V5 WebSocket API
  slug: bybit-asyncapi
common:
- group: design
  href: https://artifacts.apis.io/bybit/rules/bybit-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bybit-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/bybit/llms/bybit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bybit-llms.txt
- group: other
  href: https://artifacts.apis.io/bybit/hosts/bybit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bybit-hosts.yml
- group: build
  href: https://artifacts.apis.io/bybit/integrations/bybit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bybit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bybit/vendors/bybit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bybit-vendors.yml
- group: build
  href: https://artifacts.apis.io/bybit/packages/bybit-packages.yml
  title: ''
  type: SDKs
  url: packages/bybit-packages.yml
- group: build
  href: https://artifacts.apis.io/bybit/packages/bybit-packages.yml
  title: ''
  type: Packages
  url: packages/bybit-packages.yml
- group: auth
  href: https://artifacts.apis.io/bybit/security/bybit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bybit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bybit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bybit-exchange.github.io/docs/v5/intro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bybit-exchange
- group: build
  title: pybit (Python, official)
  type: SDK
  url: https://github.com/bybit-exchange/pybit
- group: build
  title: Node.js SDK bybit-api (community, linked from Bybit V5 docs)
  type: SDK
  url: https://github.com/sieblyio/bybit-api
- group: build
  title: ''
  type: Postman
  url: https://github.com/bybit-exchange/QuickStartWithPostman
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bybit-exchange/svg-diagram
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bybit-exchange/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bybit-exchange/advanced-skills
created: '2026-05-28'
description: Bybit is a global cryptocurrency exchange offering a unified V5 API that integrates spot trading, USDT/USDC perpetuals, inverse contracts, options, and comprehensive account management. Accessible via a single REST endpoint at api.bybit.com, it provides both public and private WebSocket streams for real‑time market data, order execution, and position monitoring. The platform employs HMAC/RSA signed API‑key authentication and is supported by official SDKs in multiple languages as well as a vibrant community of third‑party libraries, enabling developers to build robust trading applications and services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bybit.png
layout: provider
modified: '2026-12-02'
name: Bybit
nav: Providers
network: true
overview: 'Bybit is listed with 1 API on the [APIs.io](https://apis.io/) network: V5 API. Tagged areas include Cryptocurrency, Public APIs, Real-Time, Trading, and Derivatives.


  The Bybit catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bybit''s developer surface includes documentation, SDKs, and 16 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Bybit — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: bybit-asyncapi-spectral-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 20.6
      score: 3.2
      weight: 0.15
    base: 27.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 43.8
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bybit/bybit-2026-10-11T183629.png
security:
- kind: domain-security
  name: Bybit Domain Security
  slug: bybit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bybit
tags:
- Cryptocurrency
- Public APIs
- Real-Time
- Trading
- Derivatives
- WebSocket
- Exchange
website: https://www.bybit.com/
---
