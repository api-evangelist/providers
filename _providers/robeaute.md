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
  url: https://robeaute.com/
- group: company
  title: ''
  type: About
  url: https://robeaute.com/company
- group: company
  title: ''
  type: Blog
  url: https://robeaute.com/news-research
- group: company
  title: ''
  type: Careers
  url: https://robeaute.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robeaute.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robeaute.com/terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/robeaut%C3%A9
- group: auth
  href: https://artifacts.apis.io/robeaute/security/robeaute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robeaute-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/robeaute/well-known/robeaute-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robeaute-well-known.yml
- group: other
  href: https://artifacts.apis.io/robeaute/privacy/robeaute-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/robeaute-privacy-policy.yml
created: '2026-07-17'
description: Robeauté is a Paris-based medical technology company, founded in 2017 by Bertrand Duplat and Joana Cartocci, developing what it calls the world's first microrobotic platform for the brain. Its rice-grain-sized robots are designed to navigate brain tissue to diagnose, treat, and monitor neurological disease, aiming to make neurosurgery safer and less invasive. The device is pre-market — it has not received FDA clearance or CE marking and is not approved for clinical use or commercial sale. Robeauté has raised over €40M, including a $28M Series A led by Plural, Cherry Ventures, Kindred Ventures, and Brainlab, and operates from Paris with a San Francisco office opened in 2026. The company publishes no public API, developer platform, or SDK.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/robeaute.png
layout: provider
modified: '2026-07-21'
name: Robeaute
nav: Providers
network: true
overview: 'Robeaute is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Technology, Surgical Robotics, Micro-Robotics, and Neurosurgery.


  Robeaute''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/robeaute/robeaute-2026-09-02T154006.png
security:
- kind: domain-security
  name: Robeaute Domain Security
  slug: robeaute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: robeaute
tags:
- Company
- Medical Technology
- Surgical Robotics
- Micro-Robotics
- Neurosurgery
- Healthcare
- Deep Tech
- Medical Devices
website: https://robeaute.com/
---
