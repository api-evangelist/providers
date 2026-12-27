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
  type: BlogRSS
  url: https://blog.luminal.com/feed
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/luminal-ai/luminal/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/luminal-ai/luminal/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/luminal-ai/luminal/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://luminal.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.luminalai.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.luminalai.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.luminalai.com/docs/graphtensor
- group: company
  title: ''
  type: Blog
  url: https://blog.luminal.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/luminal-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/luminal-ai/luminal
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/VQf3j8WWNd
- group: build
  href: https://artifacts.apis.io/luminal/packages/luminal-packages.yml
  title: ''
  type: Packages
  url: packages/luminal-packages.yml
- group: agent
  href: https://artifacts.apis.io/luminal/llms/luminal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luminal-llms.txt
- group: auth
  href: https://artifacts.apis.io/luminal/security/luminal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luminal-domain-security.yml
created: '2026-07-17'
description: 'Luminal is an AI inference-optimization company that compiles machine-learning models ahead-of-time into optimized native code for GPUs and ASICs, aiming to deliver the fastest, highest-throughput inference available. Its core product is an open-source, high-performance general-purpose inference compiler written in Rust (the "luminal" crate), built around static computation graphs, a compile-time-checked GraphTensor API, composable neural-network modules, and pluggable graph compilers. Luminal ships two deployment paths: Luminal Cloud, a managed serverless inference service with automatic scaling, and licensed on-prem deployment with dedicated support and custom optimization. The company is backed by Felicis.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/luminal.png
layout: provider
modified: '2026-10-06'
name: Luminal
nav: Providers
network: true
overview: 'Luminal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Inference, and Compilers.


  Luminal''s developer surface includes documentation, getting-started guide, API reference, engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    - against: base
      contribution: 1.0
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 14.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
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
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/luminal/luminal-2026-07-25T225712.png
security:
- kind: domain-security
  name: Luminal Domain Security
  slug: luminal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: luminal
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Inference
- Compilers
- GPU
- Deep Learning
- Rust
- Developer Tools
- Open Source
website: https://luminal.com
---
