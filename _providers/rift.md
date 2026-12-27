---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://router-gateway-v3-production.up.railway.app
  baseurl_source: declared
  description: Market order creation and execution
  name: Rift Orders API
  slug: rift-orders-api
- baseURL: https://router-gateway-v3-production.up.railway.app
  baseurl_source: declared
  description: Best-price quoting across routing venues
  name: Rift Quotes API
  slug: rift-quotes-api
- baseURL: https://router-gateway-v3-production.up.railway.app
  baseurl_source: declared
  description: Service and execution-provider health
  name: Rift Status API
  slug: rift-status-api
artifact_total: 10
collections:
- collection_type: open
  name: Rift Router Orders API
  slug: open-rift-orders-api
- collection_type: open
  name: Rift Router Orders Quotes API
  slug: open-rift-quotes-api
- collection_type: open
  name: Rift Router Orders Status API
  slug: open-rift-status-api
common:
- group: other
  href: https://artifacts.apis.io/rift/capabilities/rift-capability-edges.yml
  title: Rift Business Capability Map
  type: CapabilityMap
  url: capabilities/rift-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rift.trade/articles
- group: company
  title: ''
  type: Website
  url: https://rift.trade
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rift.trade
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rift.trade
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rift.trade/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rift.trade/what-is-rift
- group: other
  title: ''
  type: X
  url: https://x.com/RIFTHQ
- group: docs
  href: https://artifacts.apis.io/rift/openapi/_original/rift-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/rift-openapi.yml
- group: auth
  href: https://artifacts.apis.io/rift/authentication/rift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rift-authentication.yml
- group: design
  href: https://artifacts.apis.io/rift/conventions/rift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rift-conventions.yml
- group: design
  href: https://artifacts.apis.io/rift/conventions/rift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rift-conventions.yml
- group: design
  href: https://artifacts.apis.io/rift/errors/rift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rift/data-model/rift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rift-data-model.yml
- group: design
  href: https://artifacts.apis.io/rift/conformance/rift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rift-conformance.yml
- group: design
  href: https://artifacts.apis.io/rift/lifecycle/rift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rift-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/rift/mcp/rift-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rift/llms/rift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rift-llms.txt
- group: other
  href: https://artifacts.apis.io/rift/overlays/rift-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rift-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/rift/security/rift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rift-domain-security.yml
created: '2026-07-17'
description: Rift is a decentralized exchange (DEX) aggregator that routes swap orders across 20+ trading venues and cross-chain bridges to guarantee best-price execution with zero added fees. Its Router API (v3, currently in beta) lets developers request a best-price market quote for an asset swap, create a market order against that quote with an idempotency key, and check the online status of both the Rift service and each downstream execution provider (Across, CCTP, Hyperliquid, KyberSwap, and more). Rift is backed by Paradigm, WTG Ventures, Edge Capital, and 20+ angel investors.
image: https://www.rift.trade/images/logos/rift_logo_new_glow.png
layout: provider
modified: '2026-10-06'
name: Rift
nav: Providers
network: true
overview: 'Rift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Orders API, Quotes API, and Status API. Tagged areas include Company, Crypto Defi, DEX Aggregator, Cross-Chain, and Trading.


  The Rift catalog on APIs.io includes 1 Spectral governance ruleset.


  Rift''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, and 16 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Rift API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: rift-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 54.2
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 24.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rift/rift-2026-09-02T153815.png
security:
- kind: authentication
  name: Rift Authentication
  slug: rift-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Rift Domain Security
  slug: rift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Swap assets with Rift
  slug: rift-swap
  url: https://artifacts.apis.io/rift/skills/rift-swap.md
slug: rift
tags:
- Company
- Crypto Defi
- DEX Aggregator
- Cross-Chain
- Trading
- Swap
- Bridge
- Best Execution
website: https://rift.trade
---
