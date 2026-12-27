---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lean theorem prover and programming language for formal verification of mathematics and software.
  name: Lean
  slug: lean
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lean/plans/lean-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lean-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lean/rate-limits/lean-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lean-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lean/finops/lean-finops.yml
  title: ''
  type: FinOps
  url: finops/lean-finops.yml
- group: auth
  href: https://artifacts.apis.io/lean/security/lean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lean-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lean-lang.org/
- group: docs
  title: ''
  type: Documentation
  url: https://lean-lang.org/documentation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leanprover/lean4
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leanprover/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leanprover/lean-beam
created: '2025-01-01'
description: Lean is an open-source theorem prover and programming language based on dependent type theory, designed for formal verification of mathematics and software. It supports interactive proof development and is used by mathematicians and computer scientists.
finops:
- has_sources: false
  method: generated
  name: Lean Finops
  primary_unit: request
  service_category: API
  slug: lean-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lean.png
layout: provider
modified: '2026-04-28'
name: Lean
nav: Providers
network: true
overview: 'Lean is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dependent Types, Formal Verification, Programming Language, and Theorem Prover.


  Lean''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Lean Plans Pricing
  plan_count: 3
  slug: lean-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Lean Rate Limits
  slug: lean-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lean/lean-2026-06-20T184354.png
security:
- kind: domain-security
  name: Lean Domain Security
  slug: lean-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: lean
tags:
- Dependent Types
- Formal Verification
- Programming Language
- Theorem Prover
website: https://lean-lang.org/
---
