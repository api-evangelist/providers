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
  href: https://artifacts.apis.io/tsingstandard/hosts/tsingstandard-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tsingstandard-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tsingstandard/security/tsingstandard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsingstandard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tsingstandard.ai
coverage:
  checked: '2026-12-25'
  detail: No public API documentation or machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.tsingstandard.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tsingstandard, also known as 清研精准 (Tsing Standard), provides a Physical AI data platform for new energy and industrial sectors. The company offers multimodal data acquisition, cross‑ontology platforms, industrial data assets, engineering validation, benchmark suites, skill libraries, and brain‑inspired world models. Their solutions help enterprises transform real‑world industrial sites into trainable, reusable intelligent assets, accelerating AI‑driven innovation in manufacturing, energy storage, and advanced robotics.
layout: provider
modified: '2026-12-24'
name: Tsingstandard
nav: Providers
network: true
overview: Tsingstandard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Platform, Industrial, and Energy.
random_paper: 38
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 13.2
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.75
  coverage:
    artifact_dirs: 6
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
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tsingstandard Domain Security
  slug: tsingstandard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tsingstandard
tags:
- Company
- Artificial Intelligence
- Data Platform
- Industrial
- Energy
website: https://www.tsingstandard.ai
---
