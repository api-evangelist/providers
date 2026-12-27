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
  href: https://artifacts.apis.io/emrgy/hosts/emrgy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emrgy-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://emrgy.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://emrgy.com/news/
- group: auth
  href: https://artifacts.apis.io/emrgy/security/emrgy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emrgy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emrgy.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable at the provider's API host.
  evidence:
  - status: 0
    url: https://api.emrgy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Emrgy is a clean‑energy technology company that transforms existing water infrastructure into distributed renewable power sources. By integrating innovative hardware and software, Emrgy enables low‑cost, low‑impact hydro‑generation for utilities, municipalities and private owners, helping to balance intermittent renewables, reduce carbon emissions and increase grid resilience. The company offers modular, scalable solutions that can be retrofitted into canals, pipelines and other water flows, delivering continuous clean energy while preserving water resources.
image: https://emrgy.com/wp-content/uploads/2017/10/logo-trans.png
layout: provider
modified: '2026-12-01'
name: Emrgy
nav: Providers
network: true
overview: 'Emrgy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Hydro Power, Renewable Energy, and Distributed Generation.


  Emrgy''s developer surface includes pricing and 4 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance:
    mcp: unknown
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
  name: Emrgy Domain Security
  slug: emrgy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: emrgy
tags:
- Company
- Clean Energy
- Hydro Power
- Renewable Energy
- Distributed Generation
website: https://emrgy.com
---
