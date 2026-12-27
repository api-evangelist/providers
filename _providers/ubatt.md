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
api_count: 1
apis:
- description: Public API not documented; no machine‑readable specification discovered.
  name: Ubatt API
  slug: ubatt-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ubatt/llms/ubatt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubatt-llms.txt
- group: other
  href: https://artifacts.apis.io/ubatt/hosts/ubatt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ubatt-hosts.yml
- group: other
  href: https://artifacts.apis.io/ubatt/vendors/ubatt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ubatt-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ubatt.co.kr/news
- group: auth
  href: https://artifacts.apis.io/ubatt/security/ubatt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubatt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ubatt.co.kr
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ubatt.co.kr
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Ubatt is a Korean technology company specializing in thick‑electrode platforms for high‑energy batteries. It develops advanced battery electrode solutions aimed at increasing energy density and performance for electric vehicles, consumer electronics, and grid storage applications. The company provides APIs for product information, technical specifications, and partnership programs, supporting developers and OEMs in integrating its battery technologies.
image: https://cdn.imweb.me/upload/S20230725ae506fdcacd31/fa6ad5a7961d7.png
layout: provider
modified: '2026-12-24'
name: Ubatt
nav: Providers
network: true
overview: Ubatt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery, Energy, and Technology.
random_paper: 24
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ubatt Domain Security
  slug: ubatt-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ubatt
tags:
- Company
- Battery
- Energy
- Technology
website: https://ubatt.co.kr
---
