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
- group: company
  title: ''
  type: Newsroom
  url: https://www.zerocarbonsystems.com/news
- group: other
  href: https://artifacts.apis.io/global-thermostat/hosts/global-thermostat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/global-thermostat-hosts.yml
- group: auth
  href: https://artifacts.apis.io/global-thermostat/security/global-thermostat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/global-thermostat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globalthermostat.com
coverage:
  checked: '2026-12-22'
  detail: No public API documentation or machine‑readable contract was found for Global Thermostat.
  evidence:
  - status: 200
    url: https://globalthermostat.com
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Global Thermostat is a climate‑tech company focused on developing innovative solutions to reduce building energy consumption and carbon emissions. Their platform integrates smart thermostats, advanced analytics, and AI‑driven optimization to help commercial and residential properties achieve zero‑carbon goals while maintaining comfort and reducing costs. The company collaborates with building owners, utilities, and technology partners to accelerate the adoption of sustainable heating and cooling systems worldwide.
image: http://static1.squarespace.com/static/6590c1bc81c3aa523303f971/t/65ee4d1ef85f6115941abcc2/1710116126947/ZCS%2BLogo.png?format=1500w
layout: provider
modified: '2026-12-02'
name: Global Thermostat
nav: Providers
network: true
overview: Global Thermostat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Energy, Sustainability, and IoT.
random_paper: 9
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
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
  previous_composite: 2.9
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/global-thermostat/global-thermostat-2026-12-08T212510.png
security:
- kind: domain-security
  name: Global Thermostat Domain Security
  slug: global-thermostat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: global-thermostat
tags:
- Company
- Climate Tech
- Energy
- Sustainability
- IoT
website: https://globalthermostat.com
---
