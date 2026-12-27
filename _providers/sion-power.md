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
  href: https://artifacts.apis.io/sion-power/security/sion-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sion-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sionpower.com/
- group: company
  title: ''
  type: About
  url: https://sionpower.com/company/
- group: other
  title: ''
  type: Product
  url: https://sionpower.com/product/
- group: other
  title: ''
  type: Technology
  url: https://sionpower.com/technology/
- group: company
  title: ''
  type: Partners
  url: https://sionpower.com/partners/
- group: company
  title: ''
  type: News
  url: https://sionpower.com/news/
- group: company
  title: ''
  type: Careers
  url: https://sionpower.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://sionpower.com/contact/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/sion-power_stock/
coverage:
  checked: '2026-08-27'
  detail: Sion Power manufactures physical lithium-metal battery cells under OEM development agreements; sionpower.com is an eight-page WordPress marketing site with no developer, docs or API section, and every contract-discovery probe (/openapi.json, /swagger.json, /api-docs, /graphql, /.well-known/*) returned the theme's 404 page, leaving the WordPress /wp-json/ CMS endpoint (401 rest_api_authentication_required) as the only API-shaped surface on the domain.
  evidence:
  - status: 404
    url: https://sionpower.com/openapi.json
  - status: 404
    url: https://sionpower.com/graphql
  - status: 404
    url: https://sionpower.com/.well-known/agent-card.json
  - status: 401
    url: https://sionpower.com/wp-json/
  - status: 200
    url: https://sionpower.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-27'
description: Sion Power Corporation is a Tucson, Arizona lithium-metal battery developer and manufacturer, spun out of Brookhaven National Laboratory in 1989. Its Licerion platform pairs a protected lithium-metal anode with proprietary electrolyte and cell engineering to deliver rechargeable cells with roughly double the gravimetric energy density of conventional lithium-ion, targeting defense and aerospace systems, uncrewed aircraft, and electrified mobility. The company operates a 115,000-square-foot R&D and pilot manufacturing facility, holds more than 430 international patents and applications, and has raised over $230 million from investors including LG Energy Solution. Sion Power sells physical battery cells under development agreements with OEMs; it publishes no developer program, public API, SDK, or machine-readable API contract of any kind.
layout: provider
modified: '2026-08-27'
name: Sion Power
nav: Providers
network: true
overview: 'Sion Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Batteries, Energy Storage, Lithium Metal, and Manufacturing.


  Sion Power''s developer surface includes product news and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.95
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
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 2.9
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
screenshot: https://apis.io/screenshots/sion-power/sion-power-2026-09-02T155637.png
security:
- kind: domain-security
  name: Sion Power Domain Security
  slug: sion-power-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sion-power
tags:
- Company
- Batteries
- Energy Storage
- Lithium Metal
- Manufacturing
- Advanced Materials
- Defense
- Aerospace
- Electric Vehicles
- Hardware
website: https://sionpower.com/
---
