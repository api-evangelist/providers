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
  href: https://artifacts.apis.io/powertap-hydrogen/security/powertap-hydrogen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powertap-hydrogen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.powertapfuels.com/
- group: company
  title: ''
  type: About
  url: https://www.powertapfuels.com/company-overview.php
- group: other
  title: ''
  type: Technology
  url: https://www.powertapfuels.com/powertap.php
- group: operate
  title: ''
  type: Contact
  url: https://www.powertapfuels.com/contact.php
- group: company
  title: ''
  type: InvestorRelations
  url: https://powertapcapital.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/powertap-hydrogen-fueling-corp
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/powertap-hydrogen-stock
- group: agent
  href: https://artifacts.apis.io/powertap-hydrogen/llms/powertap-hydrogen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powertap-hydrogen-llms.txt
coverage:
  checked: '2026-08-26'
  detail: PowerTap builds physical on-site hydrogen production and dispensing stations; its two corporate sites are a static PHP brochure and a WordPress investor site with no developer, API or documentation section, and every openapi/swagger/graphql/llms.txt/.well-known probe on both hosts returned a genuine 404.
  evidence:
  - status: 404
    url: https://www.powertapfuels.com/openapi.json
  - status: 404
    url: https://www.powertapfuels.com/.well-known/agent-card.json
  - status: 404
    url: https://powertapcapital.com/openapi.json
  - status: 404
    url: https://powertapcapital.com/llms.txt
  - status: 200
    url: https://powertapcapital.com/wp-json/
  - status: 200
    url: https://www.powertapfuels.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'PowerTap Hydrogen Fueling Corp. is an Aliso Viejo, California hydrogen fueling technology company founded in 2020 and operated as a wholly owned subsidiary of the publicly traded PowerTap Hydrogen Capital Corp. (NEO: MOVE, OTC: MOTNF, FWB: 2K6B). PowerTap designs and deploys distributed, on-site "blue hydrogen" production and dispensing stations built on a patented small-scale steam methane reforming (SMR) platform with embedded carbon capture, converting natural gas and municipal water into high-purity hydrogen at the point of use rather than trucking it in. The modular station design is marketed as deployable in weeks instead of months, and the company positions it for heavy-duty trucking and light-vehicle refueling as well as baseload power for data centers. PowerTap technology-based stations operate at private enterprise sites and at a public station near LAX, with additional deployments cited in California, Texas, Massachusetts and Maryland. The company publishes no developer
  program, no API, and no machine-readable contract of any kind; it is profiled here as an energy-infrastructure company, not an API provider.'
image: https://www.powertapfuels.com/img/logo.png
layout: provider
modified: '2026-08-26'
name: PowerTap Hydrogen
nav: Providers
network: true
overview: PowerTap Hydrogen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Hydrogen, Clean Energy, and Fueling Infrastructure.
random_paper: 31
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
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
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
screenshot: https://apis.io/screenshots/powertap-hydrogen/powertap-hydrogen-2026-09-02T151846.png
security:
- kind: domain-security
  name: PowerTap Hydrogen Domain Security
  slug: powertap-hydrogen-domain-security
  summary_line: TLSv1.3
slug: powertap-hydrogen
tags:
- Company
- Energy
- Hydrogen
- Clean Energy
- Fueling Infrastructure
- Transportation
- Carbon Capture
- Heavy Duty Trucking
website: https://www.powertapfuels.com/
---
