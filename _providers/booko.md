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
  href: https://artifacts.apis.io/booko/security/booko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/booko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://booko.com.au/
- group: company
  title: ''
  type: About
  url: https://booko.com.au/about
- group: company
  title: ''
  type: Blog
  url: https://blog.booko.com.au/
- group: company
  title: Booko Tech Blog
  type: Blog
  url: https://tech.booko.info/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dkam
- group: operate
  title: FAQ
  type: Support
  url: https://booko.com.au/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://booko.com.au/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://booko.com.au/privacy
- group: commercial
  href: https://artifacts.apis.io/booko/terms/booko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/booko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/booko/privacy/booko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/booko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/booko/eligibility/booko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/booko-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/booko/ai-preferences/booko-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/booko-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/booko/data-license/booko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/booko-data-license.yml
created: '2026-07-17'
description: Booko is an Australian book, eBook, audiobook, DVD, music and collectibles price-comparison service operating since 2007. It aggregates new and used prices across many online retailers and regions, calculates shipping, and converts international prices to the shopper's local currency to surface the cheapest place to buy a title. Booko also offers shopping lists with bundled shipping calculations, barcode scanning, reading lists, price alerts and notifications. It is a consumer-facing comparison site rather than a retailer or a public API provider, earning referral fees from partner shops (including Amazon Associates) when shoppers buy through its links. Booko is a solo developer-run product surfaced through the API Evangelist network as a Y Combinator portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/booko.png
layout: provider
modified: '2026-07-18'
name: Booko
nav: Providers
network: true
overview: 'Booko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Books, Price Comparison, E-Commerce, and Retail.


  Booko''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/booko/booko-2026-07-25T203610.png
security:
- kind: domain-security
  name: Booko Domain Security
  slug: booko-domain-security
  summary_line: TLSv1.3
slug: booko
tags:
- Company
- Books
- Price Comparison
- E-Commerce
- Retail
- Shopping
- Media
- Australia
website: https://booko.com.au/
---
