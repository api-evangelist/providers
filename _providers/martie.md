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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://martie.com
- group: operate
  title: ''
  type: Support
  url: https://martie.com/pages/faqs
- group: company
  title: ''
  type: Blog
  url: https://martie.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://martie.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://martie.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/martie/security/martie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/martie-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/martie/terms/martie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/martie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/martie/privacy/martie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/martie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/martie/eligibility/martie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/martie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/martie/ai-preferences/martie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/martie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/martie/data-license/martie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/martie-data-license.yml
created: '2026-07-17'
description: Martie is a woman-owned, San Francisco-based online discount grocery marketplace founded in 2021 to fight food waste and make quality goods accessible and affordable. Martie works directly with brands on their overstock, surplus, seasonal, and old-packaging inventory — pantry staples, beauty, and household goods — and resells it to consumers at up to 80% off retail with no membership or subscription required. Shoppers browse daily deals through the martie.com website or the Martie iOS and Android apps. The company reports having diverted over five million pounds of food from landfill since launch. Martie is a direct-to-consumer e-commerce brand (a Shopify-hosted storefront) and does not currently publish a public developer platform, API, or documentation surface; this profile was surfaced as a Seedcamp portfolio company and enriched with company identity plus a domain-security probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/martie.png
layout: provider
modified: '2026-07-20'
name: Martie
nav: Providers
network: true
overview: 'Martie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Grocery, Retail, and Marketplace.


  Martie''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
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
screenshot: https://apis.io/screenshots/martie/martie-2026-08-07T172115.png
security:
- kind: domain-security
  name: Martie Domain Security
  slug: martie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: martie
tags:
- Company
- E-Commerce
- Grocery
- Retail
- Marketplace
- Consumer Goods
- Food
- Overstock
- Sustainability
website: https://martie.com
---
