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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/aesop/security/aesop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aesop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aesoptek.com
- group: company
  title: ''
  type: About
  url: https://www.aesoptek.com/about.html
- group: company
  title: ''
  type: Blog
  url: https://www.aesoptek.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aesoptechnology
- group: learn
  title: ''
  type: YouTube
  url: https://m.youtube.com/@aesoptechnology
created: '2026-07-17'
description: AESOP Technology is a clinical AI company building a Clinical Deep Reasoning engine that reconstructs, models, and analyzes how clinicians make decisions across diagnosis, treatment, medication management, and medical coding. A 2019 spinoff from Taipei Medical University now headquartered in San Francisco, AESOP trains on more than 3.2 billion real-world medical records and 5 million clinical decision pathways to make clinical reasoning explicit, traceable, and actionable. Its products DxPrime (diagnostic integrity and automated code translation, a qualified solution on Mayo Clinic Platform) and Medigator integrate with EHR systems to improve patient safety, coding accuracy, and medication management. AESOP is backed by 500 Global, Taiwania Capital, BE Capital, and Colopl Next.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aesop.png
layout: provider
modified: '2026-07-17'
name: AESOP
nav: Providers
network: true
overview: 'AESOP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Artificial Intelligence, and Clinical Decision Support.


  AESOP''s developer surface includes engineering blog, YouTube channel, and 4 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.56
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aesop/aesop-2026-07-25T181729.png
security:
- kind: domain-security
  name: AESOP Domain Security
  slug: aesop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aesop
tags:
- Company
- Health
- Healthcare
- Artificial Intelligence
- Clinical Decision Support
- Medical Coding
- Diagnostics
- Medical AI
- Patient Safety
website: https://www.aesoptek.com
---
