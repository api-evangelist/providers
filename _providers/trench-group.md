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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/trench-group/llms/trench-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trench-group-llms.txt
- group: agent
  href: https://artifacts.apis.io/trench-group/well-known/trench-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trench-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/trench-group/hosts/trench-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trench-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/trench-group/vendors/trench-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trench-group-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trench-group.com/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/trench-group/security/trench-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trench-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trench-group.com
coverage:
  checked: '2026-12-14'
  detail: The provider's website offers no developer program or API documentation.
  evidence:
  - status: 200
    url: https://trench-group.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Trench Group is a sustainable high‑voltage products manufacturer with over 130 years of experience. It provides eco‑friendly instrument transformers, clean‑air, eco‑fluid and conventional‑fluid solutions for power grids worldwide. The company emphasizes sustainability, circular economy, and supports the global energy transition through innovative high‑voltage components.
layout: provider
modified: '2026-12-14'
name: Trench Group
nav: Providers
network: true
overview: Trench Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Sustainability, High Voltage, and Manufacturing.
random_paper: 6
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 13.2
      score: 10.2
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trench Group Domain Security
  slug: trench-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trench-group
tags:
- Company
- Energy
- Sustainability
- High Voltage
- Manufacturing
website: https://trench-group.com
---
