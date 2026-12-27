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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://plumerai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plumerai.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.plumerai.com/video_intelligence/cpp/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.plumerai.com/video_intelligence/integration_checklist/
- group: company
  title: ''
  type: Blog
  url: https://blog.plumerai.com
- group: operate
  title: ''
  type: Support
  url: https://www.plumerai.com/contact_us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/larq
- group: build
  href: https://artifacts.apis.io/plumerai/packages/plumerai-packages.yml
  title: ''
  type: Packages
  url: packages/plumerai-packages.yml
- group: build
  href: https://artifacts.apis.io/plumerai/packages/plumerai-packages.yml
  title: ''
  type: SDKs
  url: packages/plumerai-packages.yml
- group: agent
  href: https://artifacts.apis.io/plumerai/llms/plumerai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plumerai-llms.txt
- group: auth
  href: https://artifacts.apis.io/plumerai/security/plumerai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plumerai-domain-security.yml
created: '2026-07-17'
description: Plumerai builds AI software for intelligent cameras that pairs tiny on-device edge AI models with cloud Vision Language Models (VLMs). Its Video Intelligence products cover detection of people, vehicles, animals and packages, Familiar Face Identification, cross-camera Re-Identification, noise-robust motion detection, VLM-based video search, and custom AI notifications. The Plumerai Inference Engine is a deep-learning model compiler and runtime optimized for CPU inference on Arm Cortex-M / Cortex-A, RISC-V and x86_64. Plumerai integrates via SDKs (C++, C, Python, Rust, Java) rather than a hosted REST API, with the same unified API running from microcontrollers to servers. Plumerai also maintains the open-source Larq ecosystem for training and running Binarized Neural Networks.
image: https://plumerai.com/assets/images/logo_wordmark.png
layout: provider
modified: '2026-07-20'
name: Plumerai
nav: Providers
network: true
overview: 'Plumerai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Edge AI, Computer Vision, and Embedded.


  Plumerai''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plumerai/plumerai-2026-09-02T151539.png
security:
- kind: domain-security
  name: Plumerai Domain Security
  slug: plumerai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plumerai
tags:
- Company
- Artificial Intelligence
- Edge AI
- Computer Vision
- Embedded
- Machine Learning
- Inference
- Camera
website: https://plumerai.com/
---
