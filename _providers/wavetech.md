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
  href: https://artifacts.apis.io/wavetech/hosts/wavetech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wavetech-hosts.yml
- group: other
  href: https://artifacts.apis.io/wavetech/vendors/wavetech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wavetech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wavetech.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wavetech.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.wavetech.com/news/
- group: auth
  href: https://artifacts.apis.io/wavetech/security/wavetech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavetech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wavetech.com
coverage:
  checked: '2026-12-18'
  detail: No machine‑readable API specification was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.wavetech.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: WaveTech Group Inc. develops next‑generation battery‑enhancing technologies, aiming to realize the full potential of every battery. Their platform focuses on advanced battery management, performance optimization, and sustainable energy solutions for a wide range of industries, including automotive, consumer electronics, and grid storage. By integrating cutting‑edge hardware and software, WaveTech strives to extend battery life, improve safety, and accelerate the transition to clean energy.
layout: provider
modified: '2026-12-17'
name: WaveTech Group Inc.
nav: Providers
network: true
overview: WaveTech Group Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Battery, Energy, Sustainability, Technology, and Cleantech.
random_paper: 15
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WaveTech Group Inc. Domain Security
  slug: wavetech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wavetech
tags:
- Battery
- Energy
- Sustainability
- Technology
- Cleantech
- Company
website: https://wavetech.com
---
