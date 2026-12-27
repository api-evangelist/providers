---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.clubzero.co
- group: company
  title: ''
  type: About
  url: https://www.clubzero.co/about
- group: operate
  title: ''
  type: Support
  url: https://www.clubzero.co/faq
- group: company
  title: ''
  type: Blog
  url: https://www.clubzero.co/news
- group: start
  title: ''
  type: SignUp
  url: https://www.clubzero.co/get-started
- group: start
  title: ''
  type: Login
  url: https://api.clubzero.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clubzero.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clubzero.co/privacy
- group: auth
  href: https://artifacts.apis.io/clubzero/security/clubzero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clubzero-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clubzero/terms/clubzero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clubzero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clubzero/privacy/clubzero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clubzero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clubzero/eligibility/clubzero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clubzero-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clubzero/ai-preferences/clubzero-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clubzero-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clubzero/data-license/clubzero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clubzero-data-license.yml
created: '2026-07-17'
description: CLUBZERO (CLUBZERØ) is a London-based reuse system administrator helping the food and beverage industry transition from single-use to reusable packaging. Its AI-powered platform serializes every reusable item with a GS1-standard QR, RFID, or barcode identifier, then coordinates the drop points, collection, washing, and redistribution logistics that keep packaging in circulation across on-trade, online delivery, and retail channels. CLUBZERO reports 95-98% return rates and 3.3M+ packaging rotations, running reuse programs for brands including McDonald's, Nestlé, Aramark, Compass Group, Just Eat, and the Wimbledon Championships. Backed by Seedcamp and added to the API Evangelist network as a company profile; no public API surface is currently documented.
image: https://images.prismic.io/clubzero/99cc1426-524d-464d-bb6e-6d0e47d1ff1e_CLUBZERO_Logo_White.png
layout: provider
modified: '2026-07-18'
name: CLUBZERO
nav: Providers
network: true
overview: 'CLUBZERO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reuse System, Reusable Packaging, Returnable Packaging, and Circular Economy.


  CLUBZERO''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.08
  coverage:
    artifact_dirs: 9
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
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.1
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
screenshot: https://apis.io/screenshots/clubzero/clubzero-2026-07-25T205733.png
security:
- kind: domain-security
  name: CLUBZERO Domain Security
  slug: clubzero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clubzero
tags:
- Company
- Reuse System
- Reusable Packaging
- Returnable Packaging
- Circular Economy
- Sustainability
- Food and Beverage
- Packaging
- Serialization
- Logistics
website: https://www.clubzero.co
---
