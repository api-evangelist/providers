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
  href: https://artifacts.apis.io/fluentai/security/fluentai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluentai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluent.ai
- group: company
  title: ''
  type: Blog
  url: https://fluent.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://fluent.ai/contact/
created: '2026-07-17'
description: 'Fluent.ai is a Montreal-based speech recognition software company, founded in 2015, that voice-enables the world''s devices with embedded, offline voice AI. Its patented "speech-to-intent" technology maps a user''s speech directly to their intended action using acoustic deep neural networks, with no speech-to-text transcription and no cloud connection required. The result is a small-footprint, private-by-design engine that runs fully on-device, is robust to noise, and works across languages and accents. Fluent.ai licenses two core products to OEMs and ODMs: Fluent.ai Air (Automatic Intent Recognition), an on-device command-recognition engine, and Fluent.ai Wakeword, a small-footprint wake-word / keyword-spotting solution. Target markets include smart-home devices, wearables and hearables (including True Wireless Stereo), and industrial IoT and robotics. The company distributes its technology as embedded SDKs and reference designs through hardware partnerships (e.g. Arm, Cadence
  Tensilica, Knowles) rather than a public cloud API. It is a portfolio company of 500 Global.'
image: https://fluent.ai/wp-content/uploads/2020/04/cropped-fl-192x192.png
layout: provider
modified: '2026-07-19'
name: Fluent.ai
nav: Providers
network: true
overview: 'Fluent.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Speech Recognition, Embedded, and On-Device.


  Fluent.ai''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 17.9
      score: 1.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.7
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluentai/fluentai-2026-07-25T214845.png
security:
- kind: domain-security
  name: Fluent.ai Domain Security
  slug: fluentai-domain-security
  summary_line: TLSv1.3
slug: fluentai
tags:
- Company
- Voice AI
- Speech Recognition
- Embedded
- On-Device
- Edge AI
- Wake Word
- Voice User Interface
- IoT
- Wearables
website: https://fluent.ai
---
