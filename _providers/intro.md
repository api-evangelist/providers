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
  href: https://artifacts.apis.io/intro/security/intro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intro.co/
- group: company
  title: ''
  type: About
  url: https://intro.co/about
- group: operate
  title: ''
  type: Support
  url: https://intro.co/faq
- group: start
  title: ''
  type: SignUp
  url: https://intro.co/signup
- group: start
  title: ''
  type: Login
  url: https://intro.co/login
- group: company
  title: ''
  type: Blog
  url: https://intro.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intro.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intro.co/policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/useintro
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/useintro/
- group: commercial
  href: https://artifacts.apis.io/intro/terms/intro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intro/privacy/intro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intro/eligibility/intro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intro-eligibility.yml
created: '2026-07-17'
description: Intro is a consumer marketplace, founded in 2020 by Raad Mobrem and headquartered in Los Angeles, that connects people with vetted, in-demand experts for one-on-one advice over scheduled video calls. Experts span career and business, interior design and home decor, style and beauty, health and wellness, fitness and nutrition, astrology, and more, with per-session pricing set by each expert. Intro also lets creators and professionals monetize their audience by publishing a bookable profile. The company raised a $10M seed round led by Andreessen Horowitz (a16z) with participation from Seven Seven Six. Intro operates as a consumer web and mobile product; it does not publish a public developer API, SDKs, or a developer portal.
image: https://cdn.prod.website-files.com/5eb5f7f78b63035f53364ccc/6153877264d4e451c5521bbb_Intro%20Logo.svg
layout: provider
modified: '2026-07-19'
name: Intro
nav: Providers
network: true
overview: 'Intro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Experts, Video Calls, and Consumer.


  Intro''s developer surface includes support, signup flow, engineering blog, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 9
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.2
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
screenshot: https://apis.io/screenshots/intro/intro-2026-10-11T190003.png
security:
- kind: domain-security
  name: Intro Domain Security
  slug: intro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intro
tags:
- Company
- Marketplace
- Experts
- Video Calls
- Consumer
- Booking
- Creator Economy
- Scheduling
website: https://intro.co/
---
