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
  url: https://www.londonhouseexchange.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.londonhouseexchange.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.londonhouseexchange.com/
- group: company
  title: ''
  type: About
  url: https://www.londonhouseexchange.com/aboutus/ourstory
- group: operate
  title: ''
  type: Support
  url: https://help.londonhouseexchange.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.londonhouseexchange.com/
- group: company
  title: ''
  type: Blog
  url: https://www.londonhouseexchange.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.londonhouseexchange.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.londonhouseexchange.com/hc/en-us/articles/360003771873-Terms-of-Service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.londonhouseexchange.com/hc/en-us/articles/360003747214-Privacy-Policy
- group: auth
  href: https://artifacts.apis.io/propertypartner/security/propertypartner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propertypartner-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/propertypartner/terms/propertypartner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/propertypartner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/propertypartner/privacy/propertypartner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/propertypartner-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/propertypartner/data-license/propertypartner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/propertypartner-data-license.yml
created: '2026-07-17'
description: London House Exchange, formerly Property Partner, is an FCA-regulated online platform that operates the world's only regulated exchange for individual residential, student and commercial properties. Founded in 2014 and now owned by US digital homeownership company Better, the platform lets retail investors buy fractional shares in professionally managed UK properties, earn monthly dividends from rental income, and trade those shares with other investors on a secondary market. It also offers property-backed mortgage bonds, an ISA, and bridging finance, with over £100m of fractionalised property assets under management and thousands of investors across more than 80 countries. It was surfaced as a Seedcamp portfolio company and added to the API Evangelist network. No public developer API, OpenAPI specification, or developer portal was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/propertypartner.png
layout: provider
modified: '2026-10-06'
name: London House Exchange (Property Partner)
nav: Providers
network: true
overview: 'London House Exchange (Property Partner) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property, Fintech, and Investment.


  London House Exchange (Property Partner)''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/propertypartner/propertypartner-2026-09-02T152158.png
security:
- kind: domain-security
  name: London House Exchange (Property Partner) Domain Security
  slug: propertypartner-domain-security
  summary_line: TLSv1.3 · DMARC
slug: propertypartner
tags:
- Company
- Real Estate
- Property
- Fintech
- Investment
- Fractional Ownership
- PropTech
- United Kingdom
website: https://www.londonhouseexchange.com/
---
