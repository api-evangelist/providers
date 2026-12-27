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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Read-only MCP server (Streamable HTTP, no key) over public geothermal records -- Project Red monthly regulator data, Zemanium's registered forecast, Nevada plant output and field temperatures, and sim
  name: Zemanium Geothermal Records MCP Server
  slug: zemanium-geothermal-records-mcp-server
- description: Monthly wellhead temperature and produced and injected volumes of Fervo Energy's Project Red well pair in Nevada, compiled from the state regulator record. Static JSON, no key, CC BY 4.0.
  name: Zemanium Project Red Monthly Record (JSON)
  slug: project-red-monthly
- description: Zemanium's registered, time-stamped monthly forecast for the Project Red well pair, scored each month against the regulator record. Static JSON, no key, CC BY 4.0.
  name: Zemanium Project Red Forecast (JSON)
  slug: project-red-forecast
- description: Nevada geothermal plant output records compiled from the state regulator. Static JSON, no key, CC BY 4.0.
  name: Zemanium Nevada Plant Output (JSON)
  slug: nevada-plant-output
- description: Produced-fluid temperature by Nevada geothermal field over time, compiled from the state regulator. Static JSON, no key, CC BY 4.0.
  name: Zemanium Nevada Field Temperature (JSON)
  slug: nevada-field-temperature
- description: Simulated geothermal power-cost (LCOE) cases from Zemanium's GEOPHIRES-based model, labelled SIMULATED. Static JSON, no key, CC BY 4.0.
  name: Zemanium Geothermal Cost Cases (JSON)
  slug: geothermal-lcoe-cases
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/zemanium-com/mcp/zemanium-com-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zemanium-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zemanium-com/llms/zemanium-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zemanium-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zemanium-com/hosts/zemanium-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zemanium-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zemanium-com/vendors/zemanium-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zemanium-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tonizemani2
- group: auth
  href: https://artifacts.apis.io/zemanium-com/security/zemanium-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zemanium-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zemanium.com
- group: docs
  title: ''
  type: Guides
  url: https://zemanium.com/guides/
- group: operate
  title: ''
  type: Support
  url: https://zemanium.com/#contact
- group: agent
  href: https://artifacts.apis.io/zemanium-com/mcp/zemanium-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zemanium-com-mcp.yml
- group: agent
  title: ''
  type: MCPServerCard
  url: https://zemanium.com/.well-known/mcp.json
- group: commercial
  title: CC BY 4.0 (text, figures, simulation records); MIT (code)
  type: License
  url: https://zemanium.com/llms.txt
created: '2026-12-02'
description: Zemanium is a Berlin‑based geothermal invention laboratory founded in 2026 by Toni Zemani. The company develops hardware and open‑source models for super‑hot geothermal wells, including the Durandal casing joint designed to operate at temperatures up to 500 °C. Zemanium publishes a range of open data sets such as monthly temperature and production records for Fervo Energy’s Project Red wells, Nevada geothermal plant output, field temperature histories, and simulated levelized cost of electricity cases generated with a GEOPHIRES‑based model. All data and software are released under CC BY 4.0 licenses, enabling researchers, engineers, and investors to explore enhanced geothermal systems without proprietary barriers.
image: https://zemanium.com/assets/og-image.png
layout: provider
modified: '2026-12-06'
name: Zemanium
nav: Providers
network: true
overview: 'Zemanium is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geothermal, Energy, Forecasting, and Open Data.


  Zemanium''s developer surface includes support and 11 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 80.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zemanium Domain Security
  slug: zemanium-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zemanium-com
tags:
- Company
- Geothermal
- Energy
- Forecasting
- Open Data
- MCP
website: https://zemanium.com
---
