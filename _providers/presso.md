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
  href: https://artifacts.apis.io/presso/security/presso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getpresso.com
- group: company
  title: ''
  type: About
  url: https://getpresso.com/company/#about-us
- group: company
  title: ''
  type: Blog
  url: https://getpresso.com/blog/
- group: company
  title: ''
  type: News
  url: https://getpresso.com/company/#news
- group: commercial
  title: ''
  type: Pricing
  url: https://shop.getpresso.com/
- group: operate
  title: ''
  type: Support
  url: https://getpresso.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpresso.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getpresso.com/purchaseterms/
- group: company
  title: ''
  type: Careers
  url: https://getpresso.com/jobs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getpresso
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/getpresso/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/getpresso.co/
- group: other
  href: https://artifacts.apis.io/presso/privacy/presso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/presso-privacy-policy.yml
created: '2026-07-17'
description: Presso is a garment-care automation company (operated by parent LaundrySucks.io Inc.) that builds robotic, AI-driven systems for dry cleaning and laundry businesses. Its flagship AirTouch product is a compact, plug-and-play unit that runs on a standard 110V outlet and combines automatic fabric recognition, built-in non-toxic cleaning formulas, and smart temperature control to deliver same-day wash, fold, and dry cleaning under one roof. Presso positions itself around faster, greener, and gentler garment care without compressors, boilers, or skilled labor. It was surfaced as a portfolio company of Uncork Capital and added to the API Evangelist network for enrichment. As of this pass Presso publishes no public API, developer portal, SDK, or machine-readable API surface — it is a hardware/robotics and equipment business, not an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/presso.png
layout: provider
modified: '2026-07-20'
name: Presso
nav: Providers
network: true
overview: 'Presso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Garment Care, Laundry, Dry Cleaning, and Robotics.


  Presso''s developer surface includes engineering blog, product news, pricing, support, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.37
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.4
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
screenshot: https://apis.io/screenshots/presso/presso-2026-09-02T151945.png
security:
- kind: domain-security
  name: Presso Domain Security
  slug: presso-domain-security
  summary_line: TLSv1.3 · DMARC
slug: presso
tags:
- Company
- Garment Care
- Laundry
- Dry Cleaning
- Robotics
- Automation
- Sustainability
- Hardware
website: https://getpresso.com
---
