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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aikido-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/aikido-technologies/hosts/aikido-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aikido-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/aikido-technologies/vendors/aikido-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aikido-technologies-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.aikidotechnologies.com/news
- group: auth
  href: https://artifacts.apis.io/aikido-technologies/security/aikido-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aikido-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aikidotechnologies.com
coverage:
  checked: '2026-12-07'
  detail: No public API documentation or contracts were found on the company's website.
  evidence:
  - status: 200
    url: https://www.aikidotechnologies.com
  reason: tenant-only
  state: none
created: '2026-12-06'
description: Aikido Technologies provides clean marine datacenters, offering floating, GW‑scale compute platforms powered by offshore wind turbines and battery systems. Their modular, flat‑pack technology enables rapid deployment of secure, resilient data center infrastructure on offshore oil and gas platforms, delivering high availability and reduced supply‑chain risk. Aikido monitors the platforms 24/7, ensuring continuous operation for AI‑grade workloads while supporting sustainable energy use and community benefits.
image: https://cdn.prod.website-files.com/697136e66717cae20b39f5f4/69a60d117e131aed1308df4f_combo_sea_datahall-OG.png
layout: provider
modified: '2026-12-06'
name: Aikido Technologies
nav: Providers
network: true
overview: Aikido Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marine, Data Center, Clean Energy, and Offshore.
random_paper: 34
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 6.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 4.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aikido-technologies/aikido-technologies-2026-12-08T092148.png
security:
- kind: domain-security
  name: Aikido Technologies Domain Security
  slug: aikido-technologies-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aikido-technologies
tags:
- Company
- Marine
- Data Center
- Clean Energy
- Offshore
website: https://www.aikidotechnologies.com
---
