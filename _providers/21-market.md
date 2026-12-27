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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://repercent.com/blog
- group: auth
  href: https://artifacts.apis.io/21-market/security/21-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/21-market-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repercent.com
- group: company
  title: ''
  type: Website
  url: https://21market.kr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repercent.com/policy?idx=1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repercent.com/policy?idx=0
- group: commercial
  href: https://artifacts.apis.io/21-market/terms/21-market-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/21-market-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/21-market/privacy/21-market-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/21-market-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/21-market/eligibility/21-market-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/21-market-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/21-market/data-license/21-market-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/21-market-data-license.yml
created: '2026-07-17'
description: 21 Market is the API Evangelist network profile for 주식회사 21세기전파상 (21st Century Electronics Shop Co., Ltd.), a South Korean consumer-electronics resale company that operates the Repercent (리퍼센트) service at repercent.com. Repercent buys used smartphones and mobile devices — iPhone, Galaxy, tablets, and laptops — from individual sellers, providing instant online price quotes, fast payment, and a simple pickup/logistics flow for secondhand device trade-in. The company is a 500 Global portfolio company and was surfaced into the network as a venture portfolio lead. As of this pass the company publishes no public developer program, API, or documentation surface; this profile captures verified company identity, its live web properties, and probed domain-security posture.
image: https://repercent.com/img/og/default.webp
layout: provider
modified: '2026-10-06'
name: 21 Market
nav: Providers
network: true
overview: '21 Market is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, E-Commerce, Resale, and Secondhand.


  21 Market''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/21-market/21-market-2026-07-25T181126.png
security:
- kind: domain-security
  name: 21 Market Domain Security
  slug: 21-market-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 21-market
tags:
- Company
- Consumer Electronics
- E-Commerce
- Resale
- Secondhand
- Mobile Devices
- Trade-In
- South Korea
website: https://repercent.com
---
