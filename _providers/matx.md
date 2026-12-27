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
  href: https://artifacts.apis.io/matx/security/matx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matx.com
- group: company
  title: ''
  type: Blog
  url: https://matx.com/research
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MatX-inc
created: '2026-07-17'
description: MatX is an AI-hardware company designing specialized semiconductors optimized for large language model workloads. Its flagship MatX One chip targets high-throughput, low-latency training, inference, and reinforcement learning for large dense and Mixture-of-Experts models, storing weights in SRAM to cut latency and reaching over 2,000 output tokens per second on large models. MatX is a hardware and research company with no public developer API surface; this profile captures its identity, research/blog output, open-source codebases, and domain-security posture. Backed by Jane Street, Spark Capital, and Situational Awareness LP.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/matx.png
layout: provider
modified: '2026-07-20'
name: MatX
nav: Providers
network: true
overview: 'MatX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Artificial Intelligence, Hardware, and Machine Learning.


  MatX''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.25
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
    operational_transparency: 4.8
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matx/matx-2026-07-25T230430.png
security:
- kind: domain-security
  name: MatX Domain Security
  slug: matx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: matx
tags:
- Company
- Semiconductors
- Artificial Intelligence
- Hardware
- Machine Learning
- LLM
- AI Accelerators
- Inference
website: https://matx.com
---
