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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/deepgrove/hosts/deepgrove-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepgrove-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepgrove/vendors/deepgrove-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepgrove-vendors.yml
- group: auth
  href: https://artifacts.apis.io/deepgrove/security/deepgrove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepgrove-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepgrove.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepgrove-ai
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/deepgrove
created: '2026-12-15'
description: 'DeepGrove is a Y Combinator-backed AI research company building "frontier intelligence on any device": ternary-weight language models designed for fast on-device inference and adaptation. It released Bonsai, a 0.5B-parameter ternary-weight language model, and Maple-Preview, an open-source 20B-A1B ternary-weight mixture-of-experts reasoning model that runs locally on hardware such as an M4 Mac mini, with weights published on Hugging Face and inference tooling (including an MLX-LM fork) on GitHub. It does not publish a public web API; its models are distributed as open weights.'
image: https://deepgrove.ai/deepgrovelogo.png
layout: provider
modified: '2026-12-15'
name: DeepGrove
nav: Providers
network: true
overview: DeepGrove is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, On-Device AI, and Open Weights.
plans:
- name: DeepGrove Plans Pricing
  plan_count: 0
  slug: deepgrove-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: DeepGrove Rate Limits
  slug: deepgrove-rate-limits
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DeepGrove Domain Security
  slug: deepgrove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deepgrove
tags:
- Company
- Artificial Intelligence
- LLM
- On-Device AI
- Open Weights
- Ternary Models
- Mixture of Experts
website: https://deepgrove.ai
---
