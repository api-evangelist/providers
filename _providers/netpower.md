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
- description: Netpower does not expose a public API; no developer documentation or contracts were found.
  name: Netpower API
  slug: netpower-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/netpower/hosts/netpower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netpower-hosts.yml
- group: other
  href: https://artifacts.apis.io/netpower/vendors/netpower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netpower-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netpower.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://netpower.com/news
- group: company
  title: ''
  type: Blog
  url: https://netpower.com/blog/why-net-power-is-adding-post-combustion-capture-to-its-suite-of-carbon-capture-solutions/
- group: auth
  href: https://artifacts.apis.io/netpower/security/netpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netpower.com
coverage:
  checked: '2026-12-16'
  detail: No public API documentation or machine‑readable contract was found on netpower.com or its subdomains.
  evidence:
  - status: 200
    url: https://netpower.com
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Net Power is an energy technology and infrastructure company developing power generation projects to meet the rapidly growing demand for reliable, scalable power. Their mission is to transform natural gas into the lowest cost form of clean firm power, with designs that are carbon capture‑ready for future decarbonization pathways. Net Power delivers clean and reliable energy while committing to community improvement and pioneering advancements in the energy landscape.
image: https://netpower2dev.wpenginepowered.com/wp-content/uploads/2025/07/icon-arrow.svg
layout: provider
modified: '2026-12-16'
name: Netpower
nav: Providers
network: true
overview: 'Netpower is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Cleantech, Power Generation, Carbon Capture, and Infrastructure.


  Netpower''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 8.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Netpower Domain Security
  slug: netpower-domain-security
  summary_line: TLSv1.3 · DMARC
slug: netpower
tags:
- Energy
- Cleantech
- Power Generation
- Carbon Capture
- Infrastructure
website: https://netpower.com
---
