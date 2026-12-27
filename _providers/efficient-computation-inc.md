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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/efficient-computation-inc/hosts/efficient-computation-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/efficient-computation-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/efficient-computation-inc/vendors/efficient-computation-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/efficient-computation-inc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/efficient-computation-inc/security/efficient-computation-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/efficient-computation-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecomp.so/
created: '2026-12-15'
description: Efficient Computation Inc. (ecomp.so) is a Y Combinator-backed AI research company studying how capabilities form during language-model pretraining and how data affects them, and building principled reinforcement learning environments with non-gameable rewards. Its active research includes causal-biology RL environments for predicting genetic and drug effects, formally verified security exploits, computed-state use and learning-timing studies, published as arXiv papers. Its site publishes no public API, developer documentation or pricing.
layout: provider
modified: '2026-12-15'
name: Efficient Computation Inc.
nav: Providers
network: true
overview: Efficient Computation Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Reinforcement Learning, and Research.
plans:
- name: Efficient Computation Inc. Plans Pricing
  plan_count: 0
  slug: efficient-computation-inc-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Efficient Computation Inc. Rate Limits
  slug: efficient-computation-inc-rate-limits
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 17.9
      score: 1.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Efficient Computation Inc. Domain Security
  slug: efficient-computation-inc-domain-security
  summary_line: TLSv1.3
slug: efficient-computation-inc
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Reinforcement Learning
- Research
- Language Models
website: https://ecomp.so/
---
