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
- group: auth
  href: https://artifacts.apis.io/djust/security/djust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/djust-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://djust.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://djust.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://djust.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://djust.io/legal-mentions
- group: operate
  title: ''
  type: Support
  url: https://djust.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://djust.io/request-demo
- group: commercial
  href: https://artifacts.apis.io/djust/terms/djust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/djust-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/djust/data-license/djust-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/djust-data-license.yml
created: '2026-07-17'
description: DJUST is a French all-in-one, modular B2B commerce platform that helps distributors, wholesalers, manufacturers and retailers launch and automate their B2B eCommerce and eProcurement operations. The platform covers automated order management (24/7 online ordering), AI-assisted quoting with automatic pricing and discounts, integrated online payments with deadline tracking, a conversational AI sales assistant, real-time sales analytics, and prebuilt ERP/CRM integrations. Customers include Eiffage, Auchan Retail and Lesaffre; DJUST reports EUR 1.5B GMV and 2M orders processed in 2025. Backed by Speedinvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/djust.png
layout: provider
modified: '2026-07-18'
name: Djust
nav: Providers
network: true
overview: 'Djust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, E-Commerce, eProcurement, and Commerce.


  Djust''s developer surface includes pricing, engineering blog, support, signup flow, and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/djust/djust-2026-07-25T212140.png
security:
- kind: domain-security
  name: Djust Domain Security
  slug: djust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: djust
tags:
- Company
- B2B
- E-Commerce
- eProcurement
- Commerce
- Payments
- Order Management
- ERP Integration
- Retail
- France
website: https://djust.io/
---
