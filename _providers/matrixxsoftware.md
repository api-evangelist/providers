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
- description: API for Matrixx Charging product, providing real‑time convergent charging capabilities as described on the product page.
  name: Matrixx Charging API
  slug: matrixx-charging-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/matrixxsoftware/vendors/matrixxsoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matrixxsoftware-vendors.yml
- group: other
  href: https://artifacts.apis.io/matrixxsoftware/hosts/matrixxsoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matrixxsoftware-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/matrixxsoftware
- group: auth
  href: https://artifacts.apis.io/matrixxsoftware/security/matrixxsoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matrixxsoftware-domain-security.yml
coverage:
  checked: '2026-12-15'
  detail: Matrixxsoftware is a product under Amdocs with no independent API surface.
  evidence:
  - status: 200
    url: https://www.amdocs.com/products-services/bss-oss/monetization/matrixx-charging?ref=matrixx-welcome
  reason: tenant-only
  state: none
created: '2026-12-15'
description: Matrixxsoftware appears to be a product offering under Amdocs, providing a real‑time convergent charging system for telecom and digital service providers. The solution enables unified usage, balance and charge management across multiple services, supporting flexible pricing models and rapid deployment of new offerings. It is positioned within Amdocs’s BSS/OSS portfolio for monetization and customer experience.
layout: provider
modified: '2026-12-15'
name: Matrixxsoftware
nav: Providers
network: true
overview: Matrixxsoftware is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, BSS, OSS, and Monetization.
random_paper: 16
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 5
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Matrixxsoftware Domain Security
  slug: matrixxsoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matrixxsoftware
tags:
- Company
- Telecommunications
- BSS
- OSS
- Monetization
website: https://equityzen.com/company/matrixxsoftware
---
