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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Odos Agentic Access
  operation_count: 17
  slug: odos-agentic-access
  summary_line: 17 operations · 6 acting
api_count: 1
apis:
- description: The Odos Token Pricing API provides real-time price data for 100,000+ DeFi assets across 15 supported blockchain networks. The pricing data is DeFi-native and sourced directly from on-chain liquidity,
  name: Odos Token Pricing API
  slug: odos-token-pricing-api
- description: 'The Odos Liquidity Zaps API enables streamlined single-transaction liquidity provisioning with optimized routing. Users can provide liquidity to DeFi protocols using any token combination in a single '
  name: Odos Liquidity Zaps API
  slug: odos-liquidity-zaps-api
- baseURL: https://api.odos.xyz
  baseurl_source: declared
  description: General information about the Odos service offerings
  name: Odos Information API
  slug: odos-information-api
- baseURL: https://api.odos.xyz
  baseurl_source: declared
  description: Query Odos' price for any token with liquidity
  name: Odos Pricing API
  slug: odos-pricing-api
- baseURL: https://api.odos.xyz
  baseurl_source: declared
  description: Swap tokens
  name: Odos Smart Order Routing API
  slug: odos-smart-order-routing-api
artifact_total: 17
collections:
- collection_type: open
  name: Odos Information API
  slug: open-odos-information-api
- collection_type: open
  name: Odos Information Pricing API
  slug: open-odos-pricing-api
- collection_type: open
  name: Odos Information Smart Order Routing API
  slug: open-odos-smart-order-routing-api
common:
- group: operate
  href: https://artifacts.apis.io/odos/rate-limits/apis.yml
  title: ''
  type: RateLimits
  url: rate-limits/apis.yml
- group: commercial
  href: https://artifacts.apis.io/odos/finops/apis.yml
  title: ''
  type: FinOps
  url: finops/apis.yml
- group: company
  title: ''
  type: Blog
  url: https://odos.xyz/blog/
- group: company
  title: ''
  type: Website
  url: https://www.odos.xyz/
- group: agent
  href: https://artifacts.apis.io/odos/agentic-access/odos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/odos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/odos/security/odos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odos-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://enterprise.odos.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.odos.xyz/
- group: company
  title: ''
  type: About
  url: https://docs.odos.xyz/home/about
- group: operate
  title: ''
  type: FAQ
  url: https://docs.odos.xyz/resources/faq
- group: commercial
  title: ''
  type: Plans
  url: https://docs.odos.xyz/build/api_pricing
- group: operate
  title: ''
  type: Status
  url: https://status.odos.xyz
- group: build
  title: ''
  type: GitHub
  url: https://github.com/odos-xyz
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/odos
- group: company
  title: ''
  type: Twitter
  url: https://x.com/odosprotocol
- group: other
  title: ''
  type: Telegram
  url: https://t.me/OdosProtocol
- group: operate
  title: ''
  type: Forums
  url: https://forum.odos.xyz
- group: other
  title: ''
  type: App
  url: https://app.odos.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/odos-xyz/odos-mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.odos.xyz/resources/terms-of-service
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/odos-xyz/odos-skills
created: '2026-06-14'
description: Odos is a DEX aggregator and smart order routing platform that uses a sophisticated optimization algorithm to unify fragmented liquidity and maximize the output of every trade. The platform scans 1050+ liquidity pools across 15 EVM-compatible chains to find optimal swap routes while accounting for gas costs. Since launching in 2022, Odos has facilitated over $100B in transaction volume and served 3.2M+ unique wallets. Odos provides REST APIs for token swap quotes, optimal routing, slippage management, multi-token transaction execution, token pricing, and liquidity zap operations.
examples:
- key_count: 2
  name: Examples
  slug: examples
finops:
- has_sources: false
  method: generated
  name: Apis
  primary_unit: ''
  service_category: ''
  slug: apis
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/odos.png
json_schemas:
- name: Odos API Schemas
  property_count: 0
  slug: schemas
jsonld:
- class_count: 4
  name: context Context
  property_count: 44
  slug: context
layout: provider
modified: '2026-10-06'
name: Odos
nav: Providers
network: true
overview: 'Odos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Information API, Pricing API, Smart Order Routing API, and 2 more. Tagged areas include Decentralized Exchange, Aggregator, DeFi, Token Swaps, and Liquidity.


  The Odos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Odos'' developer surface includes engineering blog, developer portal, documentation, FAQ, status page, GitHub presence, and 15 more developer resources.'
plans:
- name: Apis
  plan_count: 4
  slug: apis
random_paper: 37
rate_limits:
- limit_count: 0
  name: Apis
  slug: apis
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Odos — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: odos-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 20.6
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 54.1
    developer_ergonomics: 31.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/odos/odos-2026-06-20T190622.png
security:
- kind: domain-security
  name: Odos Domain Security
  slug: odos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: odos
tags:
- Decentralized Exchange
- Aggregator
- DeFi
- Token Swaps
- Liquidity
- Routing
- Blockchain
- EVM
- Web3
website: https://www.odos.xyz/
---
