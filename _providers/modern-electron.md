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
- group: auth
  href: https://artifacts.apis.io/modern-electron/security/modern-electron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modern-electron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modernhydrogen.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/modernelectron
- group: agent
  href: https://artifacts.apis.io/modern-electron/llms/modern-electron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modern-electron-llms.txt
coverage:
  checked: '2026-08-25'
  detail: Modern Electron (now trading as Modern Hydrogen) sells physical energy hardware — thermionic converters and behind-the-meter methane-pyrolysis units installed at customer sites — and runs no developer program; its brand domain modernelectron.com 302s every path to modernhydrogen.com, which at probe time answered the Pantheon platform "404 - Unknown site" for the site root itself behind a default *.pantheonsite.io certificate that does not cover the domain.
  evidence:
  - status: 302
    url: http://modernelectron.com/
  - status: 404
    url: https://modernhydrogen.com/
  - status: 404
    url: https://modernhydrogen.com/openapi.json
  - status: 404
    url: https://modernhydrogen.com/.well-known/agent-card.json
  - status: 200
    url: https://github.com/modernelectron
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: Modern Electron is a Bothell, Washington energy-hardware company founded in 2015 by Tony Pan (CEO) and Max Mankin (CTO) as a spin-out of Intellectual Ventures. It was built to commercialize advanced thermionic energy converters — solid-state, direct heat-to-electricity devices intended to add on-site generation to combustion and thermal equipment. The company now operates publicly as Modern Hydrogen, applying methane pyrolysis behind the meter to crack natural gas into hydrogen and solid carbon before combustion, for industrial heat and steam, on-site power, data-center energy, asphalt products and heavy-duty fleet fueling. The product is physical equipment installed at customer sites; Modern Electron / Modern Hydrogen operates no developer program, publishes no public API, SDK or machine-readable specification, and its public GitHub organization holds only forks of open-source scientific-computing projects (WarpX, AMReX, PICMI, GPy) used in its own R&D.
layout: provider
modified: '2026-08-25'
name: Modern Electron
nav: Providers
network: true
overview: Modern Electron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Hydrogen, Clean Energy, and Hardware.
random_paper: 30
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Modern Electron Domain Security
  slug: modern-electron-domain-security
  summary_line: DMARC
slug: modern-electron
tags:
- Company
- Energy
- Hydrogen
- Clean Energy
- Hardware
- Manufacturing
- Climate Tech
- Thermionics
website: https://modernhydrogen.com/
---
