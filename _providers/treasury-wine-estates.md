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
- group: agent
  href: https://artifacts.apis.io/treasury-wine-estates/llms/treasury-wine-estates-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/treasury-wine-estates-llms.txt
- group: other
  href: https://artifacts.apis.io/treasury-wine-estates/hosts/treasury-wine-estates-hosts.yml
  title: ''
  type: Hosts
  url: hosts/treasury-wine-estates-hosts.yml
- group: other
  href: https://artifacts.apis.io/treasury-wine-estates/vendors/treasury-wine-estates-vendors.yml
  title: ''
  type: Vendors
  url: vendors/treasury-wine-estates-vendors.yml
- group: auth
  href: https://artifacts.apis.io/treasury-wine-estates/security/treasury-wine-estates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treasury-wine-estates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tweglobal.com/
- group: company
  title: ''
  type: About
  url: https://www.tweglobal.com/en-us/about
- group: operate
  title: ''
  type: Support
  url: https://www.tweglobal.com/en-us/contact
- group: company
  title: ''
  type: Newsroom
  url: https://www.tweglobal.com/media
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.tweglobal.com/en-us/investors
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tweglobal.com/en-us/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tweglobal.com/en-us/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/treasury-wine-estates
- group: commercial
  href: https://artifacts.apis.io/treasury-wine-estates/terms/treasury-wine-estates-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/treasury-wine-estates-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/treasury-wine-estates/privacy/treasury-wine-estates-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/treasury-wine-estates-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/treasury-wine-estates/eligibility/treasury-wine-estates-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/treasury-wine-estates-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/treasury-wine-estates/data-license/treasury-wine-estates-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/treasury-wine-estates-data-license.yml
created: '2026-10-22'
description: 'Treasury Wine Estates (TWE) is one of the world''s largest wine companies, listed on the Australian Securities Exchange (ASX: TWE). It describes itself as a global leader in wine with a portfolio of luxury and premium brands, including Penfolds, DAOU, Matua, Frank Family Vineyards, Beaulieu Vineyard, Stags'' Leap, Pepperjack, Wynns and Coldstream Hills, enjoyed by consumers in over 70 countries. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026); its corporate site (tweglobal.com) publishes no public developer portal or API documentation.'
image: https://a.storyblok.com/f/171317/300x45/353576d592/twelogo2.svg
layout: provider
modified: '2026-10-22'
name: Treasury Wine Estates
nav: Providers
network: true
overview: 'Treasury Wine Estates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wine, Beverages, Consumer Goods, and Australia.


  Treasury Wine Estates'' developer surface includes support and 15 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/treasury-wine-estates/treasury-wine-estates-2026-11-03T145043.png
security:
- kind: domain-security
  name: Treasury Wine Estates Domain Security
  slug: treasury-wine-estates-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: treasury-wine-estates
tags:
- Company
- Wine
- Beverages
- Consumer Goods
- Australia
- ASX Listed
- Luxury Brands
website: https://www.tweglobal.com/
---
