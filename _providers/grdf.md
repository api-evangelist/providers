---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: GRDF Agentic Access
  operation_count: 26
  slug: grdf-agentic-access
  summary_line: 26 operations · 4 acting
api_count: 4
apis:
- baseURL: https://opendata.grdf.fr/api/explore/v2.1
  baseurl_source: declared
  description: API to enumerate datasets
  name: GRDF Catalog API
  slug: grdf-catalog-api
- baseURL: https://opendata.grdf.fr/api/explore/v2.1
  baseurl_source: declared
  description: API to work on records
  name: GRDF Dataset API
  slug: grdf-dataset-api
- baseURL: https://api-digiconnect.grdf.net/adict/v2
  baseurl_source: declared
  description: The Données contractuelles API from GRDF — 1 operation(s) for données contractuelles.
  name: GRDF Données contractuelles API
  slug: grdf-donn-es-contractuelles-api
- baseURL: https://api-digiconnect.grdf.net/adict/v2
  baseurl_source: declared
  description: The Données d'injection API from GRDF — 1 operation(s) for données d'injection.
  name: GRDF Données d'injection API
  slug: grdf-donn-es-d-injection-api
- baseURL: https://api-digiconnect.grdf.net/adict/v2
  baseurl_source: declared
  description: The Données de consommation API from GRDF — 2 operation(s) for données de consommation.
  name: GRDF Données de consommation API
  slug: grdf-donn-es-de-consommation-api
- baseURL: https://api-digiconnect.grdf.net/adict/v2
  baseurl_source: declared
  description: The Données techniques API from GRDF — 1 operation(s) for données techniques.
  name: GRDF Données techniques API
  slug: grdf-donn-es-techniques-api
- baseURL: https://api-digiconnect.grdf.net/adict/v2
  baseurl_source: declared
  description: The Droits d'accès API from GRDF — 4 operation(s) for droits d'accès.
  name: GRDF Droits d'accès API
  slug: grdf-droits-d-acc-s-api
artifact_total: 21
collections:
- collection_type: postman
  name: API GRDF ADICT_postman_collection B2B_PROD_v1.9
  slug: postman-grdf-adict-b2b-prod-v1
- collection_type: postman
  name: API GRDF ADICT_postman_collection_BAS_v1.3
  slug: postman-grdf-adict-sandbox-v1
common:
- group: other
  href: https://artifacts.apis.io/grdf/capabilities/grdf-capability-edges.yml
  title: GRDF Business Capability Map
  type: CapabilityMap
  url: capabilities/grdf-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grdf/agentic-access/grdf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grdf-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/grdf/rules/grdf-rules.yml
  title: ''
  type: Spectral
  url: rules/grdf-rules.yml
- group: design
  href: https://artifacts.apis.io/grdf/json-ld/grdf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grdf-context.jsonld
- group: design
  href: https://artifacts.apis.io/grdf/vocabulary/grdf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grdf-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/grdf/data-model/grdf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grdf-data-model.yml
- group: start
  href: https://artifacts.apis.io/grdf/sandbox/grdf-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/grdf-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/grdf/scopes/grdf-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grdf-scopes.yml
- group: design
  href: https://artifacts.apis.io/grdf/errors/grdf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grdf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grdf/conformance/grdf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grdf-conformance.yml
- group: auth
  href: https://artifacts.apis.io/grdf/well-known/grdf-opendata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grdf-opendata-security.txt
- group: agent
  href: https://artifacts.apis.io/grdf/well-known/grdf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grdf-well-known.yml
- group: other
  href: https://artifacts.apis.io/grdf/hosts/grdf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grdf-hosts.yml
- group: auth
  href: https://artifacts.apis.io/grdf/authentication/grdf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grdf-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.grdf.fr/
- group: auth
  href: https://artifacts.apis.io/grdf/security/grdf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grdf-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sites.grdf.fr/web/portail-api-grdf-adict
- group: docs
  title: ''
  type: Documentation
  url: https://sites.grdf.fr/web/portail-api-grdf-adict/documentation
- group: operate
  title: ''
  type: Support
  url: https://sites.grdf.fr/web/portail-api-grdf-adict/support-utilisateurs
- group: operate
  title: ''
  type: FAQ
  url: https://sites.grdf.fr/web/portail-api-grdf-adict/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sites.grdf.fr/web/portail-api-grdf-adict/cgu
- group: operate
  title: ''
  type: StatusPage
  url: https://sites.grdf.fr/web/portail-api-grdf-adict/indisponibilites
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grdf
created: '2026-11-24'
description: GRDF (Gaz Réseau Distribution France) is the main natural gas distribution system operator in France, running the distribution network and gas meters. Its developer surface is the API GRDF ADICT, an OAuth-secured B2B API giving consented third parties access to individual gas consumption, injection, contractual and technical data per delivery point (PCE), documented with a downloadable Swagger and Postman kit plus a static sandbox, and an Opendatasoft-powered open data portal (opendata.grdf.fr) exposing the Explore API v2.1.
json_schemas:
- name: attachment
  property_count: 2
  slug: grdf-attachment
- name: dataset
  property_count: 9
  slug: grdf-dataset
- name: datasets
  property_count: 3
  slug: grdf-datasets
- name: links
  property_count: 2
  slug: grdf-links
- name: record
  property_count: 4
  slug: grdf-record
- name: records
  property_count: 3
  slug: grdf-records
jsonld:
- class_count: 9
  name: Grdf Context
  property_count: 21
  slug: grdf-context
layout: provider
modified: '2026-11-24'
name: GRDF
nav: Providers
network: true
overview: 'GRDF publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Dataset API, Données contractuelles API, and 4 more. Tagged areas include Company, Energy, Natural Gas, Utilities, and Smart Metering.


  The GRDF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GRDF''s developer surface includes sandbox, authentication, documentation, support, FAQ, and 18 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: GRDF API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 5
  slug: grdf-rules
scopes:
- name: GRDF Scopes
  scope_count: 2
  slug: grdf-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 46.0
    discoverability: 78.6
    operational_transparency: 28.6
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
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 28.6
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grdf/grdf-2026-12-08T213159.png
security:
- kind: authentication
  name: GRDF Authentication
  slug: grdf-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: GRDF Domain Security
  slug: grdf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grdf
tags:
- Company
- Energy
- Natural Gas
- Utilities
- Smart Metering
- Open Data
- Consumption Data
- France
website: https://www.grdf.fr/
---
