---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: TariffChart provides a US import duty stack and landed‑cost calculator via its API.
  name: TariffChart API
  slug: tariffchart-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tariffschart-com/plans/tariffschart-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tariffschart-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tariffschart-com/llms/tariffschart-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tariffschart-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tariffschart-com/hosts/tariffschart-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tariffschart-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tariffschart-com/vendors/tariffschart-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tariffschart-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tariffschart-com/security/tariffschart-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tariffschart-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tariffschart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tariffschart.com/docs
- group: company
  title: ''
  type: Blog
  url: https://tariffschart.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tariffschart.com/pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@tariffschart.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tariffschart.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tariffschart.com/terms-of-service
coverage:
  checked: '2026-11-26'
  detail: TariffChart documentation provides no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract despite a Docs page.
  evidence:
  - status: 0
    url: https://api.tariffschart.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TariffChart provides a US import duty stack and landed‑cost calculator, offering country‑by‑country tariff rates, HS/HTS lookup, and policy alerts. Users can explore tariff data, run quick cost checks, and access official source research, helping importers, cross‑border sellers, and finance teams estimate duties and compliance requirements.
image: https://tariffschart.com/api/og?title=US+Import+Duty+Stack+%26+Landed+Cost+Calculator+2026&description=Enter+an+HTS+code+and+origin+to+resolve+source-backed+US+duty+layers%2C+expose+unresolved+Chapter+99+and+trade-remedy+questions%2C+and+carry+the+result+into+a+landed-cost+model.&locale=en
layout: provider
modified: '2026-11-26'
name: TariffChart
nav: Providers
network: true
overview: 'TariffChart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tariffs, Landed Cost, Import Duty, and HS Lookup.


  TariffChart''s developer surface includes documentation, engineering blog, pricing, support, and 8 more developer resources.'
plans:
- name: TariffChart Plans Pricing
  plan_count: 4
  slug: tariffschart-com-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TariffChart Domain Security
  slug: tariffschart-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tariffschart-com
tags:
- Tariffs
- Landed Cost
- Import Duty
- HS Lookup
website: https://tariffschart.com/
---
