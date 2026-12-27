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
  href: https://artifacts.apis.io/neuroharmonics/security/neuroharmonics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuroharmonics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuroharmonics.com/
- group: company
  title: ''
  type: Blog
  url: https://neuroharmonics.com/blog/
created: '2026-07-17'
description: NeuroHarmonics is a London-based neurotechnology company and UCL spin-out developing non-invasive brain-health hardware based on focused ultrasound neuromodulation. Its wearable headset uses precisely focused sound waves to safely modulate deep brain circuits without surgery, an MRI, or head shaving, aiming to turn expensive, invasive neuromodulation into scalable, continuous at-home therapy for neurological and psychiatric conditions. Founded in 2016 by Antonio Stanziola, Tim Den Boer, Bradley Treeby and Michael Brown, the company is backed by Speedinvest, UCL Technology Fund, Fusion Fund and Jumpspace Ventures. As an early-stage medical-device company it does not currently publish a public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neuroharmonics.png
layout: provider
modified: '2026-07-20'
name: Neuroharmonics
nav: Providers
network: true
overview: 'Neuroharmonics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neurotechnology, Brain Health, Focused Ultrasound, and Neuromodulation.


  Neuroharmonics'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.28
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/neuroharmonics/neuroharmonics-2026-10-11T111532.png
security:
- kind: domain-security
  name: Neuroharmonics Domain Security
  slug: neuroharmonics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neuroharmonics
tags:
- Company
- Neurotechnology
- Brain Health
- Focused Ultrasound
- Neuromodulation
- Medical Devices
- Healthcare
- Wearables
website: https://neuroharmonics.com/
---
