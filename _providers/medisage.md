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
  type: Blog
  url: https://mymedisage.com/news
- group: company
  title: ''
  type: Website
  url: https://mymedisage.com/home
- group: start
  title: ''
  type: SignUp
  url: https://mymedisage.com/login
- group: company
  title: ''
  type: Blog
  url: https://mymedisage.medium.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mymedisage
- group: other
  title: ''
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.mymedisage.medisageapp
- group: auth
  href: https://artifacts.apis.io/medisage/security/medisage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medisage-domain-security.yml
created: '2026-07-17'
description: MediSage is an India-based digital health company that operates one of Asia's largest online medical communities, connecting doctors and healthcare practitioners with first-hand, peer-reviewed medical information, live CME webinars, clinical discussion forums, medical news, and professional networking. Backed by Bessemer Venture Partners, MediSage delivers its knowledge platform primarily through consumer-facing web and mobile applications for physicians; no public developer API, OpenAPI specification, or partner integration surface has been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medisage.png
layout: provider
modified: '2026-10-06'
name: MediSage
nav: Providers
network: true
overview: 'MediSage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Community, Doctors, and Continuing Medical Education.


  MediSage''s developer surface includes engineering blog, signup flow, and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.86
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medisage/medisage-2026-08-07T172356.png
security:
- kind: domain-security
  name: MediSage Domain Security
  slug: medisage-domain-security
  summary_line: TLSv1.3 · DMARC
slug: medisage
tags:
- Company
- Healthcare
- Medical Community
- Doctors
- Continuing Medical Education
- Digital Health
- India
website: https://mymedisage.com/home
---
