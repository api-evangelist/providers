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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/houmo/security/houmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/houmo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.houmoai.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.houmoai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.houmoai.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/houmo-ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/houmo-ai/postmo-modelzoo
created: '2026-07-17'
description: HOUMO.AI (后摩智能) is a Chinese fabless semiconductor company founded in 2020 that develops compute-in-memory (CIM / storage-and-computation integrated) edge AI chips for running large language models and other AI workloads on endpoint devices. Its products include the MOMAGIC (H30) series processors, LIQING M.2 modules, and Limou (LM 5050 / LM 5070 / LM 30) AI acceleration cards, paired with the Houmo Avenue software toolchain (PyTorch / TensorFlow / ONNX, CUDA-style front end) for model quantization, compilation, and deployment. The company targets edge inference, autonomous driving, embodied robotics, and intelligent mobile devices, and runs a developer community with documentation and downloads. This profile is a hardware / AI-chip vendor with a developer toolchain rather than a public web API provider; no REST/OpenAPI, OAuth, or hosted API surface was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/houmo.png
layout: provider
modified: '2026-07-19'
name: houmo
nav: Providers
network: true
overview: 'houmo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Semiconductors, AI Chips, and Edge Computing.


  houmo''s developer surface includes documentation and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.44
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/houmo/houmo-2026-07-25T221525.png
security:
- kind: domain-security
  name: houmo Domain Security
  slug: houmo-domain-security
  summary_line: TLSv1.3
slug: houmo
tags:
- Company
- Artificial Intelligence
- Semiconductors
- AI Chips
- Edge Computing
- Compute-in-Memory
- Machine Learning
- Hardware
website: https://www.houmoai.com/en/
---
