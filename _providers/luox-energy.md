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
- description: Luox Energy does not publish a public API; their platform is accessed via web portals and private integrations.
  name: Luox Energy API
  slug: luox-energy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/luox-energy/hosts/luox-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luox-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/luox-energy/vendors/luox-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luox-energy-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luox-energy.de/datenschutz
- group: auth
  href: https://artifacts.apis.io/luox-energy/security/luox-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luox-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luox-energy.de/
coverage:
  checked: '2026-11-17'
  detail: The provider’s website and portal contain no publicly accessible OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.luox-energy.de/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Luox Energy provides dynamic electricity tariffs and direct marketing services for commercial and residential customers in Germany. Their platform enables businesses to sell surplus photovoltaic and wind power directly on the electricity market, offering real‑time price calculations and revenue forecasts. The company also offers dynamic tariff models for industrial and small‑business consumers, integrating battery storage options and renewable energy management. Luox Energy’s services aim to increase transparency and profitability for energy producers and consumers alike.
image: https://cdn.prod.website-files.com/6832b2c85543d940f394cb0a/691b33ed62a0e2e260e810fe_Open-Graph-LUOX-Energy.png
layout: provider
modified: '2026-11-16'
name: Luox Energy
nav: Providers
network: true
overview: Luox Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewables, Tariffs, and Direct Marketing.
random_paper: 31
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luox-energy/luox-energy-2026-12-08T225544.png
security:
- kind: domain-security
  name: Luox Energy Domain Security
  slug: luox-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: luox-energy
tags:
- Company
- Energy
- Renewables
- Tariffs
- Direct Marketing
website: https://luox-energy.de/
---
