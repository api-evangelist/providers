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
  href: https://artifacts.apis.io/yogaia/security/yogaia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yogaia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yogaia.com
- group: company
  title: ''
  type: Blog
  url: https://yogaia.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://yogaia.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://yogaia.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://yogaia.com/signup
- group: start
  title: ''
  type: Login
  url: https://yogaia.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yogaia.com/terms
- group: commercial
  href: https://artifacts.apis.io/yogaia/terms/yogaia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yogaia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yogaia/eligibility/yogaia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yogaia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/yogaia/data-license/yogaia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yogaia-data-license.yml
created: '2026-07-17'
description: Yogaia is a Finnish online fitness company, founded in 2013 and headquartered in Espoo, that streams live and on-demand yoga, Pilates, meditation, and workout classes to members on any device. Backed by Point Nine, Inventure, and Sanoma, the service runs as a consumer subscription product (web and mobile apps) with sessions ranging from three-minute quick practices to sixty-minute relaxation programs. As of this enrichment pass Yogaia publishes no public developer program, API reference, or SDKs; its api.yogaia.com host serves the session-based web application backend rather than a documented public API. This profile was surfaced as a Point Nine portfolio lead and is enriched here with verified identity, public web properties, and a live domain-security probe.
image: https://yogaia.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Yogaia
nav: Providers
network: true
overview: 'Yogaia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Yoga, Fitness, Wellness, and Online Classes.


  Yogaia''s developer surface includes engineering blog, pricing, signup flow, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yogaia/yogaia-2026-09-02T171308.png
security:
- kind: domain-security
  name: Yogaia Domain Security
  slug: yogaia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yogaia
tags:
- Company
- Yoga
- Fitness
- Wellness
- Online Classes
- Subscription
- Consumer
- Streaming Video
website: https://yogaia.com
---
