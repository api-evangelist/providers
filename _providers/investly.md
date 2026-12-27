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
api_count: 1
apis:
- description: Production HAL/HATEOAS (Spring Data REST style) backend API served at api.investly.co. The root returns a hypermedia _links document exposing a profile link; no public OpenAPI/Swagger specification, d
  name: Investly API
  slug: investly-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/investly/security/investly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.investly.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.investly.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.investly.co/blog
- group: operate
  title: ''
  type: Support
  url: https://www.investly.co/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.investly.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.investly.co/v6/üldtingimused-en-0
- group: start
  title: ''
  type: SignUp
  url: https://www.investly.co/quote
- group: company
  title: ''
  type: About
  url: https://www.investly.co/about
- group: commercial
  href: https://artifacts.apis.io/investly/terms/investly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/investly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/investly/privacy/investly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/investly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/investly/eligibility/investly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/investly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/investly/data-license/investly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/investly-data-license.yml
created: '2026-07-17'
description: Investly is a European fintech invoice-financing marketplace that helps growing small and medium-sized businesses unlock working capital by financing their outstanding 30-180 day invoices. Businesses sell their approved invoices through a reverse-auction marketplace where investors bid to fund them, giving merchants the best available price from multiple funding providers and access to cash in 1-3 working days rather than waiting on customer payment terms. Founded by Siim Maivel and operating across Estonia and the United Kingdom, Investly is backed by Speedinvest, Startup Wise Guys, and Founders Capital. The platform serves established businesses across manufacturing, wholesale, construction, logistics, and business-services sectors and has funded invoices worth tens of millions of pounds to date. Investly runs a production HAL/HATEOAS backend API at api.investly.co, though it does not currently publish a public developer portal, OpenAPI specification, or API reference documentation.
image: https://www.investly.co/hubfs/styles/images/Investly_logo_horizontal.svg
layout: provider
modified: '2026-07-19'
name: Investly
nav: Providers
network: true
overview: 'Investly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Invoice Finance, Invoice Discounting, and Lending.


  Investly''s developer surface includes pricing, engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 16.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/investly/investly-2026-07-25T222744.png
security:
- kind: domain-security
  name: Investly Domain Security
  slug: investly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: investly
tags:
- Company
- Fintech
- Invoice Finance
- Invoice Discounting
- Lending
- Working Capital
- SME Finance
- Marketplace
- Estonia
- United Kingdom
website: https://www.investly.co/
---
