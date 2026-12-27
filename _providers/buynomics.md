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
  type: BlogRSS
  url: https://www.buynomics.com/articles/rss.xml
- group: auth
  href: https://artifacts.apis.io/buynomics/security/buynomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buynomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.buynomics.com
- group: company
  title: ''
  type: Blog
  url: https://www.buynomics.com/articles
- group: operate
  title: ''
  type: Support
  url: https://www.buynomics.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.buynomics.com/request-demo
- group: start
  title: ''
  type: Login
  url: https://app.buynomics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buynomics.com/terms-and-conditions-2026
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buynomics.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/buynomics/terms/buynomics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buynomics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buynomics/privacy/buynomics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buynomics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buynomics/eligibility/buynomics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buynomics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buynomics/ai-preferences/buynomics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buynomics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buynomics/data-license/buynomics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buynomics-data-license.yml
created: '2026-07-17'
description: Buynomics is a Cologne, Germany-based software company providing an AI-powered Revenue Growth Management (RGM) platform for consumer goods, retail, telecom, and consumer software companies. Its proprietary "Virtual Shoppers AI" runs agent-based simulations of consumer purchasing behavior so commercial teams can optimize pricing, promotions, price pack architecture (product mix), and trade terms before going to market — capturing cross- effects, cannibalization, and competitive response. The platform's Decision Guide generates prescriptive recommendations from thousands of evaluated scenarios. Buynomics is used by brands including Unilever, Nestle, L'Oreal, Danone, General Mills, Vodafone, and Ferrero, and is backed by Insight Partners and Seedcamp. The product is delivered as a web application; no public developer API, SDK, or API documentation is published at this time.
image: https://www.buynomics.com/hubfs/Buynomics%20Revenue%20Growth%20Management%20AI-1.png
layout: provider
modified: '2026-10-06'
name: buynomics
nav: Providers
network: true
overview: 'buynomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Revenue Growth Management, Pricing, Pricing Optimization, and Consumer Goods.


  buynomics'' developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buynomics/buynomics-2026-07-25T204129.png
security:
- kind: domain-security
  name: buynomics Domain Security
  slug: buynomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buynomics
tags:
- Company
- Revenue Growth Management
- Pricing
- Pricing Optimization
- Consumer Goods
- Retail
- Simulation
- Artificial Intelligence
- Trade Promotion
website: https://www.buynomics.com
---
