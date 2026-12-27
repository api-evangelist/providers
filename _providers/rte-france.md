---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://digital.iservices.rte-france.com/open_api/consumption/v1
  baseurl_source: declared
  description: Data on French electricity consumption in real time plus short-term, weekly and annual consumption forecasts (resources short_term, weekly_forecasts, annual_forecasts), each with a sandbox URL.
  name: RTE Consumption API
  slug: consumption-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/rte-france/rate-limits/rte-france-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rte-france-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rte-france/rules/rte-france-rules.yml
  title: ''
  type: Spectral
  url: rules/rte-france-rules.yml
- group: design
  href: https://artifacts.apis.io/rte-france/json-ld/rte-france-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rte-france-context.jsonld
- group: design
  href: https://artifacts.apis.io/rte-france/vocabulary/rte-france-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rte-france-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rte-france/data-model/rte-france-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rte-france-data-model.yml
- group: design
  href: https://artifacts.apis.io/rte-france/conventions/rte-france-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rte-france-conventions.yml
- group: start
  href: https://artifacts.apis.io/rte-france/sandbox/rte-france-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rte-france-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/rte-france/authentication/rte-france-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rte-france-authentication.yml
- group: design
  href: https://artifacts.apis.io/rte-france/errors/rte-france-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rte-france-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rte-france/conformance/rte-france-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rte-france-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rte-france/well-known/rte-france-opendata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rte-france-opendata-security.txt
- group: agent
  href: https://artifacts.apis.io/rte-france/well-known/rte-france-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rte-france-well-known.yml
- group: other
  href: https://artifacts.apis.io/rte-france/hosts/rte-france-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rte-france-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rte-france/security/rte-france-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rte-france-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.rte-france.com/
- group: docs
  title: ''
  type: APIReference
  url: https://data.rte-france.com/catalog
- group: start
  title: ''
  type: SignUp
  url: https://data.rte-france.com/create_account
- group: operate
  title: ''
  type: Support
  url: https://data.rte-france.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.rte-france.com/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.rte-france.com/dcp
- group: docs
  title: OAuth2 guide (PDF)
  type: Documentation
  url: https://data.rte-france.com/documents/20182/22648/FR_GuideOauth2_v5.1.pdf
- group: company
  title: ''
  type: Website
  url: https://www.rte-france.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.rte-france.com/
- group: docs
  title: ''
  type: APIReference
  url: https://data.rte-france.com/catalog
- group: start
  title: ''
  type: SignUp
  url: https://data.rte-france.com/create_account
- group: auth
  title: OAuth2 guide (PDF)
  type: Authentication
  url: https://data.rte-france.com/documents/20182/22648/EN_GuideOauth2_v5.1.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.rte-france.com/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.rte-france.com/dcp
- group: operate
  title: ''
  type: Support
  url: https://data.rte-france.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rte-france
- group: other
  title: ''
  type: OpenData
  url: https://opendata.rte-france.com/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://opendata.rte-france.com/mcp/v1
  - status: 200
    url: https://www.rte-france.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: RTE (Réseau de Transport d'Électricité) is the French electricity transmission system operator. Through its Data Portal at data.rte-france.com it publishes a catalog of REST/JSON APIs covering consumption (real-time and forecasts, Ecowatt signal, Tempo, demand response), generation, market, exchanges and partner data, served from digital.iservices.rte-france.com/open_api and secured with OAuth2 client credentials after free account and application registration; each API has a sandbox URL. RTE also publishes open data through its ODRE/opendata portal and open-source projects on GitHub.
image: https://data.rte-france.com/rte-digital-theme/images/favicon.ico
json_schemas:
- name: GetOpenApiConsumptionV1AnnualForecastsResponse
  property_count: 9
  slug: rte-france-get-open-api-consumption-v1-annual-forecasts-response
- name: GetOpenApiConsumptionV1WeeklyForecastsResponse
  property_count: 6
  slug: rte-france-get-open-api-consumption-v1-weekly-forecasts-response
jsonld:
- class_count: 2
  name: Rte France Context
  property_count: 12
  slug: rte-france-context
layout: provider
modified: '2026-11-24'
name: RTE
nav: Providers
network: true
overview: 'RTE is listed with 1 API on the [APIs.io](https://apis.io/) network: Consumption API. Tagged areas include Company, Energy, Electricity, Transmission System Operator, and Open Data.


  The RTE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RTE''s developer surface includes sandbox, authentication, API reference, signup flow, support, documentation, and 25 more developer resources.'
plans:
- name: RTE Plans Pricing
  plan_count: 0
  slug: rte-france-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: RTE Rate Limits
  slug: rte-france-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: RTE API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: rte-france-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 13.2
      score: 20.5
      weight: 0.15
    base: 36.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.57
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 48.8
    discoverability: 76.8
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RTE Authentication
  slug: rte-france-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RTE Domain Security
  slug: rte-france-domain-security
  summary_line: TLSv1.2 · DMARC
slug: rte-france
tags:
- Company
- Energy
- Electricity
- Transmission System Operator
- Open Data
- France
- Grid
website: https://www.rte-france.com/
---
