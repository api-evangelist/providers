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
  url: https://vetic.in/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://vetic.in/
- group: company
  title: ''
  type: About
  url: https://vetic.in/about-us
- group: other
  title: ''
  type: Services
  url: https://vetic.in/our-services
- group: company
  title: ''
  type: Blog
  url: https://vetic.in/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetic.in/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetic.in/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://vetic.in/careers
- group: other
  title: ''
  type: Android
  url: https://play.google.com/store/apps/details?id=com.vetic.vetic
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/veticin
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@veticpetcare
- group: auth
  href: https://artifacts.apis.io/vetic/security/vetic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vetic/terms/vetic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vetic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vetic/privacy/vetic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vetic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vetic/eligibility/vetic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vetic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vetic/ai-preferences/vetic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vetic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vetic/data-license/vetic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vetic-data-license.yml
created: '2026-07-17'
description: Vetic is a pet healthcare company in India operating a chain of full-service veterinary clinics and hospitals across 11 cities, paired with a consumer mobile app. Founded by Gaurav Ajmera (ex-COO OYO), Vetic offers in-clinic vet consultations, vaccinations, in-house diagnostics (blood work, X-ray, imaging, endoscopy), surgery, physiotherapy, 24/7 emergency and intensive care, grooming, an in-house pharmacy, pet supplies, pet insurance, video vet consultations, digital medical records, and 2-hour pet food delivery. It is a consumer (B2C) business with no public developer API surface at this time; this profile captures its public web and app footprint.
image: https://vetic-img.s3.ap-south-1.amazonaws.com/quick_commerce//misc/Home+Page.jpg
layout: provider
modified: '2026-10-06'
name: Vetic
nav: Providers
network: true
overview: 'Vetic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Pet Care, Veterinary, and Pet Healthcare.


  Vetic''s developer surface includes engineering blog, YouTube channel, and 15 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vetic/vetic-2026-09-02T165828.png
security:
- kind: domain-security
  name: Vetic Domain Security
  slug: vetic-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vetic
tags:
- Company
- Consumer
- Pet Care
- Veterinary
- Pet Healthcare
- Animal Health
- Mobile App
- India
- Diagnostics
- Pharmacy
website: https://vetic.in/
---
