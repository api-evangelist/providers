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
  url: https://zibralabs.ai/
- group: auth
  href: https://artifacts.apis.io/zibra-labs/security/zibra-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zibra-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zibra-labs/well-known/zibra-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zibra-labs-well-known.yml
created: '2026-07-17'
description: Zibra Labs is a Y Combinator (Spring 2026) startup building distributed compute infrastructure for AI workloads at scale. The platform gives teams access to the cheapest CPUs and GPUs across hyperscalers and neoclouds, orchestrating clusters of 100 to 50,000 mixed hardware nodes with sub-50ms task-dispatch overhead and millions of parallel tasks on spot instances across regions. Target workloads include quantitative-trading backtesting and parameter sweeps, AI post-training and reinforcement-learning pipelines, multi-modal data processing, batch and high-volume inference, and long-horizon agentic workflows. The founding team previously built three LinkedIn databases (Venice, Liquid, Espresso) and were tech leads on the open-source Ray compute framework. As of this profile Zibra Labs publishes only a corporate marketing site; no public API, developer documentation, or SDKs are available yet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zibra-labs.png
layout: provider
modified: '2026-07-21'
name: Zibra Labs
nav: Providers
network: true
overview: Zibra Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Distributed Compute, AI Infrastructure, GPU, and Cloud.
random_paper: 39
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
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
screenshot: https://apis.io/screenshots/zibra-labs/zibra-labs-2026-09-02T171728.png
security:
- kind: domain-security
  name: Zibra Labs Domain Security
  slug: zibra-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zibra-labs
tags:
- Company
- Distributed Compute
- AI Infrastructure
- GPU
- Cloud
- Machine Learning
- Y Combinator
website: https://zibralabs.ai/
---
