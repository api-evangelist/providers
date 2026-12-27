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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.habana.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.habana.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HabanaAI
- group: auth
  href: https://artifacts.apis.io/habana-labs/security/habana-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/habana-labs-domain-security.yml
created: '2026-07-17'
description: 'Habana Labs is an artificial-intelligence processor company, now part of Intel, that designs deep-learning accelerators for AI training and inference. Its Gaudi (training) and Goya (inference) processors — sold today as the Intel Gaudi 2 and Gaudi 3 AI accelerators — are programmed through the SynapseAI software suite, which integrates with PyTorch and DeepSpeed and ships reference models, containers, and installation tooling. Habana was founded in 2016 in Israel and acquired by Intel in 2019. Its public developer surface is not a hosted web API but an open-source SDK and toolchain: the HabanaAI GitHub organization (reference models, PyTorch bridge, setup/install, plus vLLM and Megatron forks) and the Intel Gaudi documentation at docs.habana.ai. This profile catalogs that developer footprint for the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/habana-labs.png
layout: provider
modified: '2026-07-19'
name: Habana Labs
nav: Providers
network: true
overview: 'Habana Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, AI Accelerators, and Deep Learning.


  Habana Labs'' developer surface includes documentation and 3 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.19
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/habana-labs/habana-labs-2026-07-25T220507.png
security:
- kind: domain-security
  name: Habana Labs Domain Security
  slug: habana-labs-domain-security
  summary_line: TLSv1.3
slug: habana-labs
tags:
- Company
- Artificial Intelligence
- Machine Learning
- AI Accelerators
- Deep Learning
- Hardware
- Semiconductors
- SDK
- Developer Tools
- Intel
website: https://www.habana.ai/
---
