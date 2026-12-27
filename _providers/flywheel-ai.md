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
- group: other
  href: https://artifacts.apis.io/flywheel-ai/hosts/flywheel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flywheel-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/flywheel-ai/security/flywheel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flywheel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useflywheel.ai/
coverage:
  checked: '2026-12-16'
  detail: The provider's website https://useflywheel.ai returns HTML with no discoverable OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://useflywheel.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Flywheel AI provides AI‑driven construction site management tools that help contractors reduce the number of human operators needed on projects. Their platform uses computer vision and predictive analytics to monitor equipment usage, safety compliance, and workflow efficiency, delivering actionable insights to improve productivity and lower costs. Backed by Y‑Combinator, Flywheel AI aims to modernize construction operations through intelligent automation and data‑driven decision making.
image: https://useflywheel.ai/wp-content/uploads/2025/08/cropped-flywheel-ai-logo-transparent.png?w=200
layout: provider
modified: '2026-12-16'
name: Flywheel AI
nav: Providers
network: true
overview: Flywheel AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Excavator Retrofit, Site Safety, and Operator Performance.
random_paper: 31
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flywheel AI Domain Security
  slug: flywheel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flywheel-ai
tags:
- Construction
- Excavator Retrofit
- Site Safety
- Operator Performance
website: https://useflywheel.ai/
---
