---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CKAN Action API for Acre Open Data, ~20 datasets. Base URL https://dados.ac.gov.br/api/3/action/.
  name: Acre Open Data CKAN Action API
  slug: catalog
- baseURL: http://demo.ckan.org
  baseurl_source: declared
  description: Acre Open Data API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Acre Open Data API
  slug: dados-ac-gov-br-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/dados-ac-gov-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dados-ac-gov-br/rules/dados-ac-gov-br-rules.yml
  title: ''
  type: Spectral
  url: rules/dados-ac-gov-br-rules.yml
- group: design
  href: https://artifacts.apis.io/dados-ac-gov-br/json-ld/dados-ac-gov-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dados-ac-gov-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/dados-ac-gov-br/vocabulary/dados-ac-gov-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dados-ac-gov-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dados-ac-gov-br/data-model/dados-ac-gov-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dados-ac-gov-br-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dados-ac-gov-br/changelog/dados-ac-gov-br-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dados-ac-gov-br-changelog.yml
- group: design
  href: https://artifacts.apis.io/dados-ac-gov-br/conformance/dados-ac-gov-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dados-ac-gov-br-conformance.yml
- group: other
  href: https://artifacts.apis.io/dados-ac-gov-br/hosts/dados-ac-gov-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dados-ac-gov-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/dados-ac-gov-br/vendors/dados-ac-gov-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dados-ac-gov-br-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dados.ac.gov.br/user/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ckan.org/en/latest/maintaining/getting-started.html
- group: auth
  href: https://artifacts.apis.io/dados-ac-gov-br/security/dados-ac-gov-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dados-ac-gov-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dados.ac.gov.br
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/dados-ac-gov-br/plans/dados-ac-gov-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dados-ac-gov-br-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/dados-ac-gov-br/finops/dados-ac-gov-br-finops.yml
  title: ''
  type: FinOps
  url: finops/dados-ac-gov-br-finops.yml
- group: other
  href: https://artifacts.apis.io/dados-ac-gov-br/review.yml
  title: ''
  type: Review
  url: review.yml
coverage:
  detail: Documentation is provided but no machine‑readable OpenAPI/AsyncAPI/GraphQL/WSDL contract was found.
  evidence:
  - status: 200
    url: https://docs.ckan.org/en/latest/api/
  - status: 200
    url: https://dados.ac.gov.br/api/3/action
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-07'
description: O Dados AC é uma iniciativa do Governo do Estado do Acre que busca promover a transparência, disponibilizando os dados no âmbito do Estado visando disseminar toda e qualquer informação de interesse público, de forma a facilitar a localização e reutilização desses dados e informações. O objetivo é fomentar o desenvolvimento colaborativo de soluções inovadoras junto aos cidadãos, setor privado, universidades e organizações não governamentais, podendo impactar positivamente a sociedade acreana.
finops:
- has_sources: false
  method: generated
  name: Acre Open Data Finops
  primary_unit: ''
  service_category: ''
  slug: dados-ac-gov-br-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dados-ac-gov-br.png
json_schemas:
- name: GetApiActionResourceUpdateResponse
  property_count: 1
  slug: dados-ac-gov-br-get-api-action-resource-update-response
- name: GetApiSearchDatasetResponse
  property_count: 1
  slug: dados-ac-gov-br-get-api-search-dataset-response
- name: GetApi3ActionGroupListResponse
  property_count: 3
  slug: dados-ac-gov-br-get-api3-action-group-list-response
- name: GetResponse
  property_count: 3
  slug: dados-ac-gov-br-get-response
jsonld:
- class_count: 4
  name: Dados Ac Gov Br Context
  property_count: 5
  slug: dados-ac-gov-br-context
layout: provider
modified: '2026-06-07'
name: Acre Open Data
nav: Providers
network: true
overview: 'Acre Open Data is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  The Acre Open Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Acre Open Data''s developer surface includes changelog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Acre Open Data Plans Pricing
  plan_count: 1
  slug: dados-ac-gov-br-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Acre Open Data Rate Limits
  slug: dados-ac-gov-br-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Acre Open Data API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: dados-ac-gov-br-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 23.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.22
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 23.1
    developer_ergonomics: 27.2
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 22.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dados-ac-gov-br/dados-ac-gov-br-2026-06-20T175422.png
security:
- kind: domain-security
  name: Acre Open Data Domain Security
  slug: dados-ac-gov-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get
  slug: dados-ac-gov-br-get
  url: https://artifacts.apis.io/dados-ac-gov-br/skills/dados-ac-gov-br-get.md
slug: dados-ac-gov-br
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Open Data Portal
- State Government
- Brazil
website: https://dados.ac.gov.br
---
