---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Raydium Agentic Access
  operation_count: 23
  slug: raydium-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- description: REST API for Raydium pool list, CLMM pools, farm rewards, token metadata, swap quote, and price endpoints. Used by raydium.io UI and third-party integrators. JSON output. Free, unauthenticated, fair-u
  name: Raydium REST API v3
  slug: rest-api
- description: Raydium's swap, AMM, CLMM, farm, and launchpad programs deployed on Solana.
  name: Raydium Solana Programs
  slug: smart-contracts
- baseURL: https://api-v3.raydium.io
  baseurl_source: declared
  description: The Farms API from Raydium — 3 operation(s) for farms.
  name: Raydium Farms API
  slug: raydium-farms-api
- baseURL: https://api-v3.raydium.io
  baseurl_source: declared
  conformant_ops: 8
  description: The Main API from Raydium — 11 operation(s) for main.
  name: Raydium Main API
  slug: raydium-main-api
- baseURL: https://api-v3.raydium.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Mint API from Raydium — 3 operation(s) for mint.
  name: Raydium Mint API
  slug: raydium-mint-api
- baseURL: https://api-v3.raydium.io
  baseurl_source: declared
  description: The Pools API from Raydium — 6 operation(s) for pools.
  name: Raydium Pools API
  slug: raydium-pools-api
artifact_total: 18
collections:
- collection_type: open
  name: Raydium REST API v3 Farms API
  slug: open-raydium-farms-api
- collection_type: open
  name: Raydium REST API v3 Farms Main API
  slug: open-raydium-main-api
- collection_type: open
  name: Raydium REST API v3 Farms Mint API
  slug: open-raydium-mint-api
- collection_type: open
  name: Raydium REST API v3 Farms Pools API
  slug: open-raydium-pools-api
- collection_type: open
  name: Raydium REST API v3
  slug: open-raydium
common:
- group: company
  title: ''
  type: Website
  url: https://www.raydium.io/
- group: agent
  href: https://artifacts.apis.io/raydium/agentic-access/raydium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/raydium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/raydium/security/raydium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raydium-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/raydium
- group: start
  title: ''
  type: Portal
  url: https://raydium.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.raydium.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/raydium-io
- group: commercial
  href: https://artifacts.apis.io/raydium/plans/raydium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/raydium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/raydium/rate-limits/raydium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/raydium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/raydium/finops/raydium-finops.yml
  title: ''
  type: FinOps
  url: finops/raydium-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.raydium.io/llms.txt
created: '2026-05-08'
description: Raydium is a leading Solana AMM and liquidity provider supporting standard AMM, concentrated liquidity (CLMM), and a launchpad. The Raydium API at api-v3.raydium.io exposes pool, farm, token, swap quote, and price endpoints used by the Raydium UI and integrators. Smart-contract entry points are the primary write path.
finops:
- has_sources: true
  method: generated
  name: Raydium Finops
  primary_unit: ''
  service_category: DeFi Protocol
  slug: raydium-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raydium.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.raydium.io over HTTP.
  name: Raydium MCP Server
  slug: raydium
modified: '2026-05-08'
name: Raydium
nav: Providers
network: true
overview: 'Raydium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Farms API, Main API, Mint API, and 3 more. Tagged areas include Web3, Solana, Decentralized Exchange, AMM, and Liquidity.


  The Raydium catalog on APIs.io includes 1 Spectral governance ruleset.


  Raydium''s developer surface includes developer portal, documentation, GitHub presence, and 8 more developer resources.'
plans:
- name: Raydium Plans Pricing
  plan_count: 2
  slug: raydium-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Raydium Rate Limits
  slug: raydium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Raydium API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: raydium-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.91
      facet: regulatory
      mean: 20.6
      score: 7.9
      weight: 0.15
    base: 26.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 46.7
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 24.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/raydium/raydium-2026-06-20T192619.png
security:
- kind: domain-security
  name: Raydium Domain Security
  slug: raydium-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: raydium
tags:
- Web3
- Solana
- Decentralized Exchange
- AMM
- Liquidity
- CLMM
- Launchpad
- Open Source
website: https://www.raydium.io/
---
