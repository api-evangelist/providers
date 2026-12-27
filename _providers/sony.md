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
    openapi_examples: documented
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: NNabla is Sony's open-source deep-learning framework with Python and C++ bindings, dynamic and static computation graphs, GPU/CUDA acceleration, and a model format for training and inference. Distribu
  name: Sony Neural Network Libraries (NNabla)
  slug: nnabla
- description: Sonyflake is a Go library producing 63-bit unique IDs inspired by Twitter's Snowflake but tuned for longer machine-ID space and longer lifetime. MIT licensed.
  name: Sonyflake Distributed ID Generator
  slug: sonyflake
- description: gobreaker is a Go implementation of the Circuit Breaker pattern, widely used in microservice resilience designs. MIT licensed.
  name: Sony gobreaker Circuit Breaker
  slug: gobreaker
- description: 'Spresense is Sony''s hexa-core Cortex-M4F IoT board powered by the CXD5602 chipset. The Spresense SDK provides NuttX-based C/C++ APIs for multi-GNSS positioning, high-resolution audio, camera capture, '
  name: Sony Spresense SDK
  slug: spresense-sdk
artifact_total: 25
common:
- group: auth
  href: https://artifacts.apis.io/sony/security/sony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sony-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sony
- group: company
  title: ''
  type: Website
  url: https://www.sony.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Sony
- group: start
  title: ''
  type: OpenSourcePortal
  url: https://oss.sony.net/
- group: design
  href: https://artifacts.apis.io/sony/rules/sony-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sony-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sony/vocabulary/sony-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sony-vocabulary.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sony/utadoli
created: '2026-05-05'
description: Sony Group Corporation is a Japanese multinational spanning electronics, gaming, entertainment, image sensors, and financial services. Sony's developer-facing surface includes the Neural Network Libraries (NNabla) deep-learning framework, the Spresense IoT board SDK, Sonyflake distributed ID service, and a portfolio of Go and embedded-Linux open-source tooling maintained on github.com/Sony.
examples:
- key_count: 5
  name: Sonyflake Id Example
  slug: sonyflake-id-example
features:
- description: NNabla provides dynamic and static computation graphs for training and inference
  name: Deep Learning Framework
- description: Sonyflake mints 63-bit time-ordered unique IDs across distributed nodes
  name: Distributed ID Generation
- description: gobreaker brings circuit-breaker resilience to Go microservice fleets
  name: Circuit Breaker Resilience
- description: Spresense delivers hexa-core Cortex-M4F compute with GNSS, audio, and LTE
  name: Edge IoT Compute
- description: Sony publishes most libraries under Apache 2.0 or MIT
  name: Open Source Licensing
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sony.png
integrations:
- description: NNabla integrates with NumPy, PyTorch comparators, and ONNX export
  name: Python Ecosystem
- description: Sonyflake and gobreaker are widely adopted Go libraries
  name: Go Ecosystem
- description: Spresense ships an Arduino-compatible toolchain in addition to the NuttX SDK
  name: Arduino IDE
- description: NNabla can target NVIDIA CUDA-enabled GPUs for accelerated training
  name: CUDA
json_schemas:
- name: NNabla Network Definition
  property_count: 3
  slug: nnabla-network
- name: Sonyflake ID
  property_count: 4
  slug: sonyflake-id
jsonld:
- class_count: 9
  name: Sony Context
  property_count: 0
  slug: sony-context
layout: provider
modified: '2026-05-16'
name: Sony
nav: Providers
network: true
overview: 'Sony is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, Consumer Electronics, Gaming, Entertainment, and Artificial Intelligence.


  The Sony catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sony — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sony-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: Sony API Rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 1
  slug: sony-spectral-rules
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 20.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.4
    catalog_earned_first_party: 0.0
    catalog_gap: 57.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 27.3
    contract_quality: 29.0
    developer_ergonomics: 15.6
    discoverability: 62.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sony/sony-2026-06-20T194211.png
security:
- kind: domain-security
  name: Sony Domain Security
  slug: sony-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sony
tags:
- Technology
- Consumer Electronics
- Gaming
- Entertainment
- Artificial Intelligence
use_cases:
- description: Train and deploy deep-learning models with NNabla on GPUs and embedded devices
  name: ML Model Training
- description: Generate guaranteed-unique identifiers for events, orders, and records
  name: Globally Unique IDs
- description: Use gobreaker to prevent cascading failures in distributed services
  name: Resilient Microservices
- description: Build asset tracking, agricultural sensing, and infrastructure inspection with Spresense
  name: IoT Sensing and Positioning
- description: Combine NNabla and Spresense to run inference at the edge with low power
  name: Edge AI Inference
website: https://www.sony.com/
---
