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
  href: https://artifacts.apis.io/maqsad/security/maqsad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maqsad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maqsad.io
- group: company
  title: ''
  type: Blog
  url: https://blog.maqsad.io
created: '2026-07-17'
description: Maqsad is Pakistan's leading online entry-test preparation platform, helping students prepare for standardized university entrance exams including MDCAT, ECAT, BCAT and O-Level. The platform delivers daily live classes, recorded video lectures, 15,000+ practice MCQs per exam, weekly mock tests, real-time doubt-solving and academic counseling through student-facing mobile apps and web access. Founded in 2021 and backed by Speedinvest, Maqsad reports 4M+ downloads and tens of thousands of enrolled students placed into universities such as NUST, IBA and DUHS. It operates as a business-to-consumer education company and does not currently publish a developer API, documentation or developer portal.
image: https://cdn.prod.website-files.com/67ab04119b5af36ba7d6edb2/67ab416692157fb1f20beb02_Webclip.png
layout: provider
modified: '2026-07-20'
name: Maqsad
nav: Providers
network: true
overview: 'Maqsad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Test Preparation, and E-Learning.


  Maqsad''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maqsad/maqsad-2026-07-25T230126.png
security:
- kind: domain-security
  name: Maqsad Domain Security
  slug: maqsad-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: maqsad
tags:
- Company
- Education
- EdTech
- Test Preparation
- E-Learning
- Pakistan
- Mobile App
- Consumer
website: https://maqsad.io
---
