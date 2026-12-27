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
  band: human-only
  dimensions:
    agent_card: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Main REST API for the Nasdaq Calypso platform. Provides programmatic access to remotely control calls to the Calypso platform from other software, enabling regulatory analytics, current limits usage q
  name: Calypso Core API
  slug: calypso-core-api
- description: Provides programmatic access to Calypso front office capabilities including real-time portfolio insights, instant order generation, pricing, live risk and P&L monitoring, trade entry, and scenario ana
  name: Calypso Front Office API
  slug: calypso-front-office-api
- description: Enables integration with Calypso middle office and trading risk capabilities including market risk, credit risk, clearing risk, and liquidity risk metrics. Supports VaR calculations, stress testing, b
  name: Calypso Middle Office and Trading Risk API
  slug: calypso-middle-office-trading-risk-api
- description: Provides access to Calypso treasury management capabilities for front-to-back treasury operations including cross-asset trading decisions, analytics, risk tools, real-time monitoring, and management o
  name: Calypso Treasury API
  slug: calypso-treasury-api
- description: Provides integration with Calypso collateral management, margin calculation, and securities financing capabilities. Supports management of exposures for cleared and uncleared trades, real-time collate
  name: Calypso Collateral, Margin and Securities Finance API
  slug: calypso-collateral-margin-securities-finance-api
- description: Provides access to Calypso integrated cross-asset OTC and exchange-traded derivatives clearing capabilities including trade connectivity, processing, collateral management and optimization, margin cal
  name: Calypso Clearing API
  slug: calypso-clearing-api
- description: Enables integration with Calypso back-office processing capabilities including trade comparison, netting, settlement, profitability analysis, corporate actions, accounting, and regulatory reporting. S
  name: Calypso Post-Trade Processing API
  slug: calypso-post-trade-processing-api
- description: 'Provides integration capabilities for central bank reserve management and monetary policy operations on the Calypso platform. Supports monitoring and managing debt and liquidity, regulating financial '
  name: Calypso Reserve and Monetary Policy Management API
  slug: calypso-reserve-monetary-policy-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/calypso/hosts/calypso-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calypso-hosts.yml
- group: other
  href: https://artifacts.apis.io/calypso/vendors/calypso-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calypso-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/calypso/plans/calypso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calypso-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/calypso/rate-limits/calypso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/calypso-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/calypso/finops/calypso-finops.yml
  title: ''
  type: FinOps
  url: finops/calypso-finops.yml
- group: auth
  href: https://artifacts.apis.io/calypso/security/calypso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calypso-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.nasdaq.com/solutions/fintech/nasdaq-calypso
- group: docs
  title: ''
  type: Documentation
  url: https://www.nasdaq.com/solutions/fintech/nasdaq-calypso
- group: company
  title: ''
  type: Website
  url: https://www.nasdaq.com/products/fintech/calypso
- group: operate
  title: ''
  type: Support
  url: https://www.nasdaq.com/solutions/fintech/nasdaq-calypso/resources
- group: learn
  title: ''
  type: Learning
  url: https://learncalypso.nasdaq.com/
- group: auth
  title: ''
  type: Certification
  url: https://www.nasdaq.com/solutions/fintech/services/education-learning/nasdaq-calypso/certification
- group: learn
  title: ''
  type: Training
  url: https://www.nasdaq.com/solutions/fintech/services/education-learning/nasdaq-calypso
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/calypso-technology
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Adenza
coverage:
  checked: '2026-10-20'
  detail: Nasdaq Calypso publishes no public API reference or contract; its documentation lives in the client knowledge base at km.calypso.com (which redirects to calypsoeducation.nasdaq.com) and www.calypso.com no longer answers, so only Nasdaq product pages are public.
  evidence:
  - status: 200
    url: https://km.calypso.com/
  - status: 0
    url: https://www.calypso.com/
  - status: 200
    url: https://www.nasdaq.com/solutions/fintech/nasdaq-calypso
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: APIs and developer resources for Nasdaq Calypso (formerly Adenza / Calypso Technology), a cross-asset front-to-back capital markets technology platform for trading, risk management, collateral, treasury, processing, and accounting used by banks, asset managers, central banks, and clearing houses worldwide.
finops:
- has_sources: false
  method: generated
  name: Calypso Finops
  primary_unit: request
  service_category: API
  slug: calypso-finops
  template: true
image: https://www.nasdaq.com/favicon.ico
layout: provider
modified: '2026-04-23'
name: Calypso
nav: Providers
network: true
overview: 'Calypso is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Capital Markets, Collateral Management, Enterprise Software, Financial Technology, and Post-Trade Processing.


  Calypso''s developer surface includes developer portal, documentation, support, training material, and 11 more developer resources.'
plans:
- name: Calypso Plans Pricing
  plan_count: 3
  slug: calypso-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Calypso Rate Limits
  slug: calypso-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calypso/calypso-2026-06-20T173858.png
security:
- kind: domain-security
  name: Calypso Domain Security
  slug: calypso-domain-security
  summary_line: TLSv1.3 · DMARC
slug: calypso
tags:
- Capital Markets
- Collateral Management
- Enterprise Software
- Financial Technology
- Post-Trade Processing
- Risk Management
- Trading
- Treasury
website: https://www.nasdaq.com/products/fintech/calypso
---
