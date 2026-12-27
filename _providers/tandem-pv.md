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
    consent_identity: signal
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tandem-pv/llms/tandem-pv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tandem-pv-llms.txt
- group: agent
  href: https://artifacts.apis.io/tandem-pv/well-known/tandem-pv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tandem-pv-well-known.yml
- group: other
  href: https://artifacts.apis.io/tandem-pv/hosts/tandem-pv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tandem-pv-hosts.yml
- group: other
  href: https://artifacts.apis.io/tandem-pv/vendors/tandem-pv-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tandem-pv-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.tandempv.com/news
- group: auth
  href: https://artifacts.apis.io/tandem-pv/security/tandem-pv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tandem-pv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tandempv.com/
coverage:
  checked: '2026-12-23'
  detail: Tandem PV provides solar modules and does not offer a public developer API.
  evidence:
  - status: 200
    url: https://www.tandempv.com/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Tandem PV is a leader in perovskite‑silicon tandem solar technology, founded in 2016 and based in Fremont, California. The company designs and manufactures high‑efficiency solar modules that combine perovskite and silicon layers, aiming to deliver superior efficiency, durability, and scalable production for utility‑scale and commercial energy projects. Backed by $100 million in venture funding and partnerships with U.S. government research agencies, Tandem PV is advancing U.S. solar manufacturing and supporting the transition to clean, reliable power.
layout: provider
modified: '2026-12-23'
name: Tandem PV
nav: Providers
network: true
overview: Tandem PV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Perovskite, Energy, and Manufacturing.
random_paper: 28
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tandem PV Domain Security
  slug: tandem-pv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tandem-pv
tags:
- Company
- Solar
- Perovskite
- Energy
- Manufacturing
website: https://www.tandempv.com/
---
