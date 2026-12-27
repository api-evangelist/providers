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
api_count: 1
apis:
- description: API for Model Tested platform providing access to model reviews, benchmarks and rankings.
  name: Model Tested API
  slug: model-tested-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/modeltested-com/llms/modeltested-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modeltested-com-llms.txt
- group: other
  href: https://artifacts.apis.io/modeltested-com/hosts/modeltested-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modeltested-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/modeltested-com/vendors/modeltested-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modeltested-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://modeltested.com/topics/news/
- group: docs
  title: ''
  type: Documentation
  url: https://modeltested.com/topics/guides/
- group: auth
  href: https://artifacts.apis.io/modeltested-com/security/modeltested-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modeltested-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modeltested.com/
created: '2026-11-19'
description: Model Tested provides a curated platform that evaluates and ranks AI models, offering detailed reviews, benchmarks, and guidance on selecting the right model for various tasks. The site features leaderboards, coding and decision model assessments, hardware recommendations, and in‑depth analysis of model performance, accuracy, and resource requirements, helping developers and enterprises make informed choices about deploying AI solutions.
layout: provider
modified: '2026-11-19'
name: Model Tested
nav: Providers
network: true
overview: 'Model Tested is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Reviews, Benchmarking, and Platform.


  Model Tested''s developer surface includes documentation and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Model Tested Domain Security
  slug: modeltested-com-domain-security
  summary_line: TLSv1.3
slug: modeltested-com
tags:
- Company
- Artificial Intelligence
- Reviews
- Benchmarking
- Platform
website: https://modeltested.com/
---
