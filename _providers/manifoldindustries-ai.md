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
  href: https://artifacts.apis.io/manifoldindustries-ai/hosts/manifoldindustries-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/manifoldindustries-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/manifoldindustries-ai/vendors/manifoldindustries-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/manifoldindustries-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/manifoldindustries-ai/security/manifoldindustries-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manifoldindustries-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.manifoldindustries.ai/
coverage:
  checked: '2026-12-23'
  detail: No public API documentation or machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 503
    url: https://api.manifoldindustries.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Manifold provides on-demand autonomous robotic labor for warehouses, offering robots that pick, load, unload and palletize items. Priced per pick with no upfront costs, the service requires no retrofitting or extensive integration, enabling fast deployment of AI‑driven warehouse automation.
layout: provider
modified: '2026-12-21'
name: Manifold
nav: Providers
network: true
overview: Manifold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include On-Demand Labor, Case Handling, Pick Pricing, and Orchestration Software.
random_paper: 27
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Manifold Domain Security
  slug: manifoldindustries-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: manifoldindustries-ai
tags:
- On-Demand Labor
- Case Handling
- Pick Pricing
- Orchestration Software
website: https://www.manifoldindustries.ai/
---
