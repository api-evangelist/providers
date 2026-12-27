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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Renogy provides solar products but does not publish a public developer API.
  name: Renogy API
  slug: renogy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/renogy/llms/renogy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renogy-llms.txt
- group: agent
  href: https://artifacts.apis.io/renogy/well-known/renogy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/renogy-well-known.yml
- group: other
  href: https://artifacts.apis.io/renogy/hosts/renogy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/renogy-hosts.yml
- group: other
  href: https://artifacts.apis.io/renogy/vendors/renogy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/renogy-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.renogy.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/renogy/security/renogy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renogy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renogy.com/
coverage:
  checked: '2026-11-17'
  detail: Renogy's website provides product information but no public developer API or documentation.
  evidence:
  - status: 200
    url: https://www.renogy.com
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: Renogy is a leading provider of solar power solutions, offering a wide range of products including solar panels, charge controllers, inverters, batteries, and complete solar kits for residential, commercial, and off‑grid applications. Founded to make renewable energy accessible, Renogy serves customers worldwide through its e‑commerce platform and extensive dealer network, emphasizing quality, affordability, and customer support. The company’s mission is to empower individuals and businesses to adopt clean energy and achieve energy independence.
layout: provider
modified: '2026-11-16'
name: Renogy
nav: Providers
network: true
overview: Renogy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Renewable Energy, Off-Grid, and Energy Solutions.
random_paper: 20
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance:
    mcp: unknown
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
  name: Renogy Domain Security
  slug: renogy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: renogy
tags:
- Company
- Solar
- Renewable Energy
- Off-Grid
- Energy Solutions
website: https://renogy.com/
---
