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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://figure1.com
- group: company
  title: ''
  type: About
  url: https://www.figure1.com/about-us/
- group: start
  title: ''
  type: SignUp
  url: https://app.figure1.com/
- group: start
  title: ''
  type: Login
  url: https://app.figure1.com/
- group: company
  title: ''
  type: Blog
  url: https://www.figure1.com/resources/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.figure1.com/privacy/
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/figure-1-medical-cases/id645948529
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.figure1.android
- group: auth
  href: https://artifacts.apis.io/figure1/security/figure1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figure1-domain-security.yml
created: '2026-07-17'
description: Figure 1 is a Toronto-based social platform and mobile app for verified healthcare professionals to view, share, and discuss real-world, de-identified patient cases and medical images. Founded in 2013 by Dr. Joshua Landy, Richard Penner, and Gregory Levey, it has grown to more than one million healthcare professionals and one of the world's largest libraries of crowd-sourced medical cases, with trained specialists reviewing and de-identifying each image before publication. Figure 1 also produces the DDx medical podcast and a clinical blog, and in 2024 formed the parent company Formedics with Physician's Weekly to deepen healthcare-professional engagement. It is a portfolio company of Union Square Ventures. Figure 1 is a consumer/professional, mobile-first product with no publicly documented developer API.
image: https://app.figure1.com/icon_640x640.jpg
layout: provider
modified: '2026-07-19'
name: Figure1
nav: Providers
network: true
overview: 'Figure1 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Education, Health, and Social Network.


  Figure1''s developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/figure1/figure1-2026-07-25T214443.png
security:
- kind: domain-security
  name: Figure1 Domain Security
  slug: figure1-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: figure1
tags:
- Company
- Healthcare
- Medical Education
- Health
- Social Network
- Mobile App
- Clinical
- Physicians
website: https://figure1.com
---
