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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Etrade Agentic Access
  operation_count: 8
  slug: etrade-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.etrade.com/v1
  baseurl_source: declared
  description: Customer account list, balances, portfolio, and transactions
  name: Etrade Accounts API
  slug: etrade-accounts-api
- baseURL: https://api.etrade.com/v1
  baseurl_source: declared
  description: Quotes, option chains, option expirations, and product lookup
  name: Etrade Market API
  slug: etrade-market-api
- baseURL: https://api.etrade.com/v1
  baseurl_source: declared
  description: Preview, place, change, and cancel equity and option orders
  name: Etrade Order API
  slug: etrade-order-api
artifact_total: 14
collections:
- collection_type: open
  name: E*TRADE Accounts API
  slug: open-etrade-accounts-api
- collection_type: open
  name: E*TRADE Accounts Market API
  slug: open-etrade-market-api
- collection_type: open
  name: E*TRADE Accounts Order API
  slug: open-etrade-order-api
- collection_type: open
  name: E*TRADE API
  slug: open-etrade
common:
- group: other
  href: https://artifacts.apis.io/etrade/capabilities/etrade-capability-edges.yml
  title: Etrade Business Capability Map
  type: CapabilityMap
  url: capabilities/etrade-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/etrade/plans/etrade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/etrade-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/etrade/rate-limits/etrade-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/etrade-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/etrade/finops/etrade-finops.yml
  title: ''
  type: FinOps
  url: finops/etrade-finops.yml
- group: company
  title: ''
  type: Website
  url: https://etrade.com
- group: agent
  href: https://artifacts.apis.io/etrade/agentic-access/etrade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/etrade-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/etrade/security/etrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etrade-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/etrade/authentication/etrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/etrade-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/etrade
- group: start
  title: ''
  type: Portal
  url: https://us.etrade.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.etrade.com/home
- group: start
  title: ''
  type: Signup
  url: https://developer.etrade.com/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.etrade.com/etx/sd/legaldoc/customer-agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.etrade.com/l/f/privacy/security-center
created: '2025-02-17'
description: E*TRADE is an online brokerage firm that provides a platform for investors to trade stocks, options, futures, and bonds. The E*TRADE Developer Platform offers REST APIs for account management, real-time quotes, option chains, and order placement, secured by OAuth 1.0a. The APIs are available to E*TRADE customers who register through the developer portal and provide both a sandbox and production environment.
finops:
- has_sources: false
  method: generated
  name: Etrade Finops
  primary_unit: request
  service_category: API
  slug: etrade-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/etrade.png
layout: provider
modified: '2026-09-16'
name: Etrade
nav: Providers
network: true
overview: 'Etrade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Accounts API, Market API, and Order API. Tagged areas include Bonds, Brokerage, Finance, Futures, and Options.


  The Etrade catalog on APIs.io includes 1 Spectral governance ruleset.


  Etrade''s developer surface includes authentication, developer portal, documentation, signup flow, and 10 more developer resources.'
plans:
- name: Etrade Plans Pricing
  plan_count: 3
  slug: etrade-plans-pricing
press:
- date: ''
  title: How to Invest in the Artificial Intelligence (AI) Boom
  url: https://us.etrade.com/knowledge/library/perspectives/market-happenings/megatrends-how-to-invest-in-the-artificial-intelligence
- date: ''
  title: Artificial Intelligence | Learn and Invest | E*TRADE
  url: https://us.etrade.com/knowledge/thematic-investing/artificial-intelligence
- date: ''
  title: Morgan Stanley finalises $13bn E*TRADE acquisition deal
  url: https://www.privatebankerinternational.com/news/morgan-stanley-finalises-13bn-etrade-acquisition-deal/
- date: ''
  title: E*TRADE from Morgan Stanley
  url: https://www.facebook.com/ETRADE/posts/take-your-strategy-to-the-next-level-with-etrades-powerful-platforms-now-superch/1243747861116570/
- date: ''
  title: Morgan Stanley Dives Deeper Into Retail With E*Trade Deal
  url: https://www.wealthmanagement.com/equities/morgan-stanley-dives-deeper-into-retail-with-e-trade-deal
random_paper: 29
rate_limits:
- limit_count: 5
  name: Etrade Rate Limits
  slug: etrade-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Etrade API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: etrade-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 20.6
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/etrade/etrade-2026-06-20T180840.png
security:
- kind: authentication
  name: Etrade Authentication
  slug: etrade-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Etrade Domain Security
  slug: etrade-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: etrade
tags:
- Bonds
- Brokerage
- Finance
- Futures
- Options
- Stocks
- Trading
- Financial Services
website: https://etrade.com
---
