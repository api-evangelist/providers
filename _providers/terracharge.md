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
  href: https://artifacts.apis.io/terracharge/hosts/terracharge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/terracharge-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terra-charge.co.jp/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://terra-charge.co.jp/category/news/
- group: auth
  href: https://artifacts.apis.io/terracharge/security/terracharge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terracharge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://terra-charge.co.jp
coverage:
  checked: '2026-12-23'
  detail: No public API documentation or machine-readable contract was found on the provider's website.
  evidence:
  - status: 200
    url: https://terra-charge.co.jp
  reason: tenant-only
  state: none
created: '2026-12-23'
description: Terracharge provides electric vehicle (EV) charging infrastructure services across Japan. Their mission is to energize every person and EV by building a nationwide network of charging stations for residential, commercial, and municipal locations. They offer installation, planning, and management solutions for apartments, hotels, golf courses, and local governments, supporting both private and public sector customers.
image: https://terra-charge.co.jp/wp-content/uploads/2025/01/ogp.png
layout: provider
modified: '2026-12-23'
name: Terra Charge
nav: Providers
network: true
overview: Terra Charge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Infrastructure, Japan, and Renewable Energy.
random_paper: 0
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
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
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Terra Charge Domain Security
  slug: terracharge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: terracharge
tags:
- Company
- EV Charging
- Infrastructure
- Japan
- Renewable Energy
website: https://terra-charge.co.jp
---
