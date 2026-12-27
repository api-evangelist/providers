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
  href: https://artifacts.apis.io/vistel/security/vistel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vistel-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vistel/llms/vistel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vistel-llms.txt
- group: company
  title: ''
  type: Website
  url: https://vistel.cn
created: '2026-07-17'
description: Vistel (Beijing Zhiyuan Huitu Technology, 致远慧图) is a Beijing-based medical AI company founded in 2016 that applies computer vision and deep learning to ophthalmology. Its NMPA Class III and EU CE certified software analyzes fundus images to screen for diabetic retinopathy, glaucoma, and age-related macular degeneration, paired with its RC350 and RX350 fundus cameras and VS550 vision screener, plus telemedicine and image management systems. Backed by Qiming Venture Partners, Cyberport Hong Kong, and Redhill Capital. Vistel publishes no public developer portal or API surface.
image: https://www.vistel.cn/img/vistel-logo.png
layout: provider
modified: '2026-07-21'
name: Vistel
nav: Providers
network: true
overview: Vistel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Ophthalmology, Artificial Intelligence, and Medical Imaging.
random_paper: 23
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.98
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vistel/vistel-2026-09-02T170055.png
security:
- kind: domain-security
  name: Vistel Domain Security
  slug: vistel-domain-security
  summary_line: TLSv1.2 · DNSSEC
slug: vistel
tags:
- Company
- Healthcare
- Ophthalmology
- Artificial Intelligence
- Medical Imaging
- Medical Devices
- Telehealth
- China
website: https://vistel.cn
---
