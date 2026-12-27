---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: WICK FUNDED — The AI-Native Simulated Prop Firm Agentic Access
  operation_count: 11
  slug: wickfunded-com-agentic-access
  summary_line: 11 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://wickfunded.com
  baseurl_source: declared
  description: Trading account state
  name: WICK FUNDED — The AI-Native Simulated Prop Firm Account API
  slug: wickfunded-com-account-api
- baseURL: https://wickfunded.com
  baseurl_source: declared
  description: Trade history with tags + AI coach annotations
  name: WICK FUNDED — The AI-Native Simulated Prop Firm Journal API
  slug: wickfunded-com-journal-api
- baseURL: https://wickfunded.com
  baseurl_source: declared
  description: Symbols + OHLC candles
  name: WICK FUNDED — The AI-Native Simulated Prop Firm Market data API
  slug: wickfunded-com-market-data-api
- baseURL: https://wickfunded.com
  baseurl_source: declared
  description: Open / close / modify positions
  name: WICK FUNDED — The AI-Native Simulated Prop Firm Trades API
  slug: wickfunded-com-trades-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/wickfunded-com/capabilities/wickfunded-com-capability-edges.yml
  title: WICK FUNDED — The AI-Native Simulated Prop Firm Business Capability Map
  type: CapabilityMap
  url: capabilities/wickfunded-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wickfunded-com/agentic-access/wickfunded-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wickfunded-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wickfunded-com/plans/wickfunded-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wickfunded-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wickfunded-com/rules/wickfunded-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wickfunded-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wickfunded-com/json-ld/wickfunded-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wickfunded-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wickfunded-com/vocabulary/wickfunded-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wickfunded-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wickfunded-com/data-model/wickfunded-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wickfunded-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wickfunded-com/authentication/wickfunded-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wickfunded-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/wickfunded-com/errors/wickfunded-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wickfunded-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wickfunded-com/conformance/wickfunded-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wickfunded-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wickfunded-com/llms/wickfunded-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wickfunded-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wickfunded-com/well-known/wickfunded-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wickfunded-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wickfunded-com/hosts/wickfunded-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wickfunded-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wickfunded-com/vendors/wickfunded-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wickfunded-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wickfunded.com/terms
- group: operate
  title: ''
  type: Support
  url: https://wickfunded.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://wickfunded.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wickfunded.com/privacy
- group: start
  title: ''
  type: Login
  url: https://wickfunded.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wickfunded.com/dashboard/developer
- group: company
  title: ''
  type: Blog
  url: https://wickfunded.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://wickfunded.com/onboarding/buy
- group: docs
  title: ''
  type: APIReference
  url: https://wickfunded.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/wickfunded-com/security/wickfunded-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wickfunded-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wickfunded.com/
created: '2026-11-28'
description: WICK Funded provides a fully simulated trading platform that runs in‑app with RAW‑style reference spreads from 0.1 pip and zero WICK commission. It offers USDC rebates on simulated accounts ranging from $10 K to $400 K and access pricing starting at $49. The service includes a public REST API and OpenAPI spec for programmatic simulated execution, targeting traders who want to practice and qualify for funded accounts.
image: https://wickfunded.com/opengraph-image?75ae2b2bbe47671c
json_schemas:
- name: AccountListResponse
  property_count: 1
  slug: wickfunded-com-account-list-response
- name: OpenTradeRequest
  property_count: 7
  slug: wickfunded-com-open-trade-request
- name: PendingOrderRequest
  property_count: 8
  slug: wickfunded-com-pending-order-request
jsonld:
- class_count: 3
  name: Wickfunded Com Context
  property_count: 10
  slug: wickfunded-com-context
layout: provider
modified: '2026-11-28'
name: WICK FUNDED — The AI-Native Simulated Prop Firm
nav: Providers
network: true
overview: 'WICK FUNDED — The AI-Native Simulated Prop Firm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Journal API, Market data API, and 1 more. Tagged areas include Simulated Trading, Prop Firm Simulator, Trading API, Fintech, and Trading Platform.


  The WICK FUNDED — The AI-Native Simulated Prop Firm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WICK FUNDED — The AI-Native Simulated Prop Firm''s developer surface includes authentication, support, engineering blog, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: WICK FUNDED — The AI-Native Simulated Prop Firm Plans Pricing
  plan_count: 1
  slug: wickfunded-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: WICK FUNDED — The AI-Native Simulated Prop Firm API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: wickfunded-com-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WICK FUNDED — The AI-Native Simulated Prop Firm Authentication
  slug: wickfunded-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WICK FUNDED — The AI-Native Simulated Prop Firm Domain Security
  slug: wickfunded-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wickfunded-com
tags:
- Simulated Trading
- Prop Firm Simulator
- Trading API
- Fintech
- Trading Platform
website: https://wickfunded.com/
---
