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
- description: Energy Vision provides sustainable energy management solutions for businesses and communities.
  name: Energy Vision API
  slug: energy-vision-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/energyvision/hosts/energyvision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energyvision-hosts.yml
- group: other
  href: https://artifacts.apis.io/energyvision/vendors/energyvision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/energyvision-vendors.yml
- group: auth
  href: https://artifacts.apis.io/energyvision/security/energyvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energyvision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://energyvision.net/
- group: company
  title: ''
  type: Blog
  url: https://energyvision.net/blog/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on the provider's domain.
  evidence:
  - status: 404
    url: https://energyvision.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Energy Vision provides sustainable energy management solutions for businesses and communities. The company offers consulting, technology integration, and ongoing support to help clients reduce energy consumption, lower costs, and meet sustainability goals. Their services include energy audits, renewable integration, data analytics, and compliance assistance, targeting commercial, industrial, and municipal sectors.
layout: provider
modified: '2026-12-01'
name: EnergyVision
nav: Providers
network: true
overview: 'EnergyVision is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Sustainability, Management, Consulting, and Renewables.


  EnergyVision''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 34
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
    base: 5.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance:
    mcp: derived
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
  name: EnergyVision Domain Security
  slug: energyvision-domain-security
  summary_line: TLSv1.3 · DMARC
slug: energyvision
tags:
- Energy
- Sustainability
- Management
- Consulting
- Renewables
website: https://energyvision.net/
---
