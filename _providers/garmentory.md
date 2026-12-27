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
  type: Website
  url: https://garmentory.com/
- group: operate
  title: ''
  type: Support
  url: https://www.garmentory.com/static/support
- group: company
  title: ''
  type: Blog
  url: https://www.garmentory.com/the-thread
- group: start
  title: ''
  type: SignUp
  url: https://www.garmentory.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.garmentory.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.garmentory.com/static/terms_and_privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.garmentory.com/static/privacy_center
- group: auth
  href: https://artifacts.apis.io/garmentory/security/garmentory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/garmentory-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/garmentory/terms/garmentory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/garmentory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/garmentory/privacy/garmentory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/garmentory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/garmentory/eligibility/garmentory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/garmentory-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/garmentory/ai-preferences/garmentory-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/garmentory-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/garmentory/data-license/garmentory-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/garmentory-data-license.yml
created: '2026-07-17'
description: Garmentory is a Seattle-based online fashion marketplace that connects shoppers with more than 1,000 independent boutiques and emerging designers across 30+ countries. Backed by Techstars, the platform curates apparel, accessories, and footwear from independent retailers, letting boutiques list inventory manually or sync it through a Shopify integration. Garmentory runs a heavily customized Spree Commerce (Ruby on Rails) storefront and consumes third-party APIs (payments, retail media, and merchant onboarding) rather than publishing a first-party public developer API. This profile tracks Garmentory's identity and public web properties in the API Evangelist network; no OpenAPI, developer portal, or API reference is published at this time.
image: https://www.garmentory.com/assets/garmentory_share_1-6cdc141ec2b36d5a9333eb0cbc540bc9.jpg
layout: provider
modified: '2026-07-19'
name: Garmentory
nav: Providers
network: true
overview: 'Garmentory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Marketplace, E-Commerce, and Retail.


  Garmentory''s developer surface includes support, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 10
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/garmentory/garmentory-2026-07-25T215447.png
security:
- kind: domain-security
  name: Garmentory Domain Security
  slug: garmentory-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: garmentory
tags:
- Company
- Fashion
- Marketplace
- E-Commerce
- Retail
- Apparel
- Boutiques
- Shopping
website: https://garmentory.com/
---
