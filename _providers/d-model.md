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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/d-model/hosts/d-model-hosts.yml
  title: ''
  type: Hosts
  url: hosts/d-model-hosts.yml
- group: other
  href: https://artifacts.apis.io/d-model/vendors/d-model-vendors.yml
  title: ''
  type: Vendors
  url: vendors/d-model-vendors.yml
- group: auth
  href: https://artifacts.apis.io/d-model/security/d-model-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/d-model-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dmodel.ai/
created: '2026-12-15'
description: d_model is a fundamental AI research lab, backed by Y Combinator, that partners with frontier AI labs to turn their models into capable interpretability and alignment researchers. It builds reinforcement-learning environments for open-ended interpretability tasks that teach agents to do cutting-edge research rather than reward-hack, and publishes research on steerable and explainable AI, including concept-erasure algorithms discovered by LLM agents, how language models represent nullability in code, and steering characters with interpretability. The company does not publish a public API or developer documentation.
image: https://dmodel.ai/d_model.png
layout: provider
modified: '2026-12-17'
name: d_model
nav: Providers
network: true
overview: d_model is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Research, Interpretability, and AI Alignment.
plans:
- name: d_model Plans Pricing
  plan_count: 0
  slug: d-model-plans-pricing
random_paper: 34
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: d_model Domain Security
  slug: d-model-domain-security
  summary_line: TLSv1.3 · DMARC
slug: d-model
tags:
- Company
- Artificial Intelligence
- AI Research
- Interpretability
- AI Alignment
- Reinforcement Learning
- Y Combinator
website: https://dmodel.ai/
---
