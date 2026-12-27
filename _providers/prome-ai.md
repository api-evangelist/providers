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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for PROME platform
  name: PROME API
  slug: prome-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/prome-ai/llms/prome-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prome-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/prome-ai/well-known/prome-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prome-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/prome-ai/hosts/prome-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prome-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/prome-ai/vendors/prome-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prome-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prome-ai/security/prome-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prome-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prome.ai/
coverage:
  checked: '2026-11-21'
  detail: No machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found on the provider’s API host.
  evidence:
  - status: 404
    url: https://prome.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PROME builds AI inspired by nervous systems, delivering real‑time adaptive intelligence that learns while it works. By leveraging biologically‑inspired architectures, PROME achieves up to 100× lower compute requirements and cost compared to traditional large language models. The platform continuously adapts, enabling applications in robotics, edge devices, and enterprise AI with minimal hardware. PROME’s core values focus on safety, reliability, and transparent decision‑making, aiming to provide trustworthy, efficient AI solutions for a wide range of industries.
image: https://prome.ai/prome-social-card-v2.jpg
layout: provider
modified: '2026-11-21'
name: PROME
nav: Providers
network: true
overview: PROME is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biologic, Real-Time, and Adaptive.
random_paper: 34
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PROME Domain Security
  slug: prome-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: prome-ai
tags:
- Company
- Artificial Intelligence
- Biologic
- Real-Time
- Adaptive
website: https://prome.ai/
---
