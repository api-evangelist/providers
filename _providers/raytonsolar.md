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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/raytonsolar/llms/raytonsolar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raytonsolar-llms.txt
- group: agent
  href: https://artifacts.apis.io/raytonsolar/well-known/raytonsolar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raytonsolar-well-known.yml
- group: other
  href: https://artifacts.apis.io/raytonsolar/hosts/raytonsolar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/raytonsolar-hosts.yml
- group: other
  href: https://artifacts.apis.io/raytonsolar/vendors/raytonsolar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/raytonsolar-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.rayton.co/team
- group: auth
  href: https://artifacts.apis.io/raytonsolar/security/raytonsolar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raytonsolar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rayton.co/
coverage:
  checked: '2026-12-24'
  detail: Spec URLs on raytonsolar.com and www.rayton.co returned 405 Method Not Allowed or 404 Not Found
  evidence:
  - status: '405'
    url: https://raytonsolar.com/openapi.json
  - status: '404'
    url: https://www.rayton.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Rayton is a company developing a patented particle accelerator‑based technology to produce engineered semiconductor wafers. The innovative process aims to significantly reduce material waste by up to 50% and increase yield by up to 100× compared to conventional methods. Rayton’s wafers target next‑generation electronics for markets such as 5G, AI, and autonomous vehicles, promising cost reductions of around 25% while improving performance and reliability.
layout: provider
modified: '2026-12-20'
name: Rayton
nav: Providers
network: true
overview: Rayton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Manufacturing, Artificial Intelligence, 5G, and Wafer.
random_paper: 14
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rayton Domain Security
  slug: raytonsolar-domain-security
  summary_line: TLSv1.3
slug: raytonsolar
tags:
- Semiconductors
- Manufacturing
- Artificial Intelligence
- 5G
- Wafer
website: https://www.rayton.co/
---
