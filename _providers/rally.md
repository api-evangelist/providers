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
  href: https://artifacts.apis.io/rally/security/rally-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rally-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rallyrd.com/
- group: operate
  title: ''
  type: Support
  url: https://rallyrd.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://rallyrd.com/stories-by-rally/
- group: start
  title: ''
  type: SignUp
  url: https://app.rallyrd.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rallyrd.com/privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rallyrd.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/rally/terms/rally-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rally-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rally/privacy/rally-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rally-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rally/eligibility/rally-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rally-eligibility.yml
created: '2026-07-17'
description: Rally (Rally Rd.) is an alternative-asset investing platform that lets everyday investors buy and sell equity shares in individual collectible assets — classic cars, watches, fine art, wine, sports memorabilia, trading cards, and other rare items. Rally sources and authenticates each item, files it with the SEC as a regulated offering, splits it into shares in an Initial Offering, and then opens a Bid/Ask secondary market roughly 90 days later so shareholders can trade. Founded in 2016 and headquartered in New York, Rally runs iOS, Android, and web apps and raised a $30M Series B led by Accel in 2021. Rally publishes no public developer API, SDKs, or documentation surface; this profile captures its identity and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rally.png
layout: provider
modified: '2026-07-20'
name: Rally
nav: Providers
network: true
overview: 'Rally is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Alternative Assets, Investing, and Collectibles.


  Rally''s developer surface includes support, engineering blog, signup flow, and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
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
screenshot: https://apis.io/screenshots/rally/rally-2026-09-02T152829.png
security:
- kind: domain-security
  name: Rally Domain Security
  slug: rally-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rally
tags:
- Company
- E-Commerce
- Alternative Assets
- Investing
- Collectibles
- Fractional Ownership
- Fintech
- Marketplace
website: https://rallyrd.com/
---
