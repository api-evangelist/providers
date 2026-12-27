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
  href: https://artifacts.apis.io/dishpatch/security/dishpatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dishpatch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dishpatch.co.uk/
- group: operate
  title: ''
  type: Support
  url: https://dishpatch.elevio.help/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dishpatch.co.uk/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dishpatch.co.uk/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/dishpatch/terms/dishpatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dishpatch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dishpatch/privacy/dishpatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dishpatch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dishpatch/eligibility/dishpatch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dishpatch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dishpatch/ai-preferences/dishpatch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dishpatch-ai-preferences.yml
created: '2026-07-17'
description: Dishpatch is a UK-based meal delivery service that partners with renowned chefs and restaurants to deliver restaurant-quality, finish-at-home meals nationwide. Operated by Dishpatch Ltd (part of the Waitrose family), the service curates seasonal menus from chefs such as Michel Roux, Rick Stein, Sabrina Ghayour, Jose Pizarro and Paul Ainsworth. Orders are placed a la carte rather than by subscription, delivered on Fridays in insulated, recyclable packaging via DPD, and arrive pre-prepared for simple finishing steps at home. A paid "Supper Club" membership adds free shipping, exclusive menus, early sale access and spending credits. Dishpatch operates a consumer e-commerce storefront and does not currently publish a public developer API or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dishpatch.png
layout: provider
modified: '2026-07-18'
name: Dishpatch
nav: Providers
network: true
overview: 'Dishpatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Meal Delivery, Food Delivery, and E-Commerce.


  Dishpatch''s developer surface includes support and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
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
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/dishpatch/dishpatch-2026-07-25T212103.png
security:
- kind: domain-security
  name: Dishpatch Domain Security
  slug: dishpatch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dishpatch
tags:
- Company
- Food
- Meal Delivery
- Food Delivery
- E-Commerce
- Restaurant
- Consumer
- Retail
- United Kingdom
website: https://www.dishpatch.co.uk/
---
