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
  href: https://artifacts.apis.io/orbital-marine-power/hosts/orbital-marine-power-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbital-marine-power-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orbitalmarine.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbitalmarine.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.orbitalmarine.com/news/
- group: auth
  href: https://artifacts.apis.io/orbital-marine-power/security/orbital-marine-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbital-marine-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orbitalmarine.com
coverage:
  checked: '2026-12-17'
  detail: Orbital Marine Power provides tidal energy technology and has no developer API.
  evidence:
  - status: 200
    url: https://www.orbitalmarine.com/
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: Orbital Marine Power aims to deliver clean, predictable tidal energy at scale, providing low‑carbon electricity to millions of homes and businesses. The company develops innovative floating turbine platforms that capture dense tidal currents, offering a reliable renewable power source that operates 24/7 regardless of weather. Their mission is to unlock a new source of sustainable energy, supporting climate goals and enabling a new industry around tidal power.
image: https://www.orbitalmarine.com/wp-content/uploads/2020/11/About-panel-1.jpg
layout: provider
modified: '2026-12-17'
name: Orbital Marine Power
nav: Providers
network: true
overview: Orbital Marine Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tidal Energy, Renewable Energy, Floating Platform, Energy Technology, and Clean Power.
random_paper: 32
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbital Marine Power Domain Security
  slug: orbital-marine-power-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orbital-marine-power
tags:
- Tidal Energy
- Renewable Energy
- Floating Platform
- Energy Technology
- Clean Power
website: https://www.orbitalmarine.com
---
