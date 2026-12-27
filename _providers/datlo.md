---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Datlo Agentic Access
  operation_count: 20
  slug: datlo-agentic-access
  summary_line: 20 operations · 10 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.datlo.com/data
  baseurl_source: declared
  description: The AdminBigQuery API from Datlo, for adminbigquery.
  name: Datlo Admin Big Query API
  slug: datlo-adminbigquery-api
- baseURL: https://api.datlo.com/data
  baseurl_source: declared
  description: The AdminDatasets API from Datlo, for admindatasets.
  name: Datlo Admin Datasets API
  slug: datlo-admindatasets-api
- baseURL: https://api.datlo.com/data
  baseurl_source: declared
  description: The AdminEndpoints API from Datlo, for adminendpoints.
  name: Datlo Admin Endpoints API
  slug: datlo-adminendpoints-api
- baseURL: https://api.datlo.com/data
  baseurl_source: declared
  description: The Datlo.Apicultor.Api API from Datlo, for datlo.apicultor.api.
  name: Datlo Datlo.Apicultor.Api API
  slug: datlo-datlo-apicultor-api-api
- baseURL: https://api.datlo.com/data
  baseurl_source: declared
  description: The Empresas Brasil API from Datlo, for empresas brasil.
  name: Datlo Empresas Brasil API
  slug: datlo-empresas-brasil-api
- baseURL: https://api.datlo.com/data
  baseurl_source: declared
  description: The empresas_situacao_cadastral_api API from Datlo, for empresas_situacao_cadastral_api.
  name: Datlo Empresas Situacao Cadastral API
  slug: datlo-empresas-situacao-cadastral-api-api
- baseURL: https://api.datlo.com/data
  baseurl_source: declared
  description: The Data Query API from Datlo, for data query.
  name: Datlo Data Query API
  slug: datlo-data-query-api
- baseURL: https://api.datlo.com/data
  baseurl_source: declared
  description: The Open API API from Datlo, for open api.
  name: Datlo Open API
  slug: datlo-open-api-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/datlo/agentic-access/datlo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datlo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/datlo/rules/datlo-rules.yml
  title: ''
  type: Spectral
  url: rules/datlo-rules.yml
- group: design
  href: https://artifacts.apis.io/datlo/json-ld/datlo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datlo-context.jsonld
- group: design
  href: https://artifacts.apis.io/datlo/vocabulary/datlo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datlo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datlo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datlo/data-model/datlo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datlo-data-model.yml
- group: design
  href: https://artifacts.apis.io/datlo/conventions/datlo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datlo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/datlo/lifecycle/datlo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/datlo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datlo/lifecycle/datlo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datlo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datlo/errors/datlo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/datlo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/datlo/errors/datlo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datlo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datlo/conformance/datlo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datlo-conformance.yml
- group: other
  href: https://artifacts.apis.io/datlo/overlays/datlo-apicultor-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/datlo-apicultor-admin-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/datlo/llms/datlo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datlo-llms.txt
- group: other
  href: https://artifacts.apis.io/datlo/hosts/datlo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datlo-hosts.yml
- group: build
  href: https://artifacts.apis.io/datlo/integrations/datlo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datlo-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/datlo/authentication/datlo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datlo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datlo/security/datlo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datlo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datlo.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.datlo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datlo.com/politica-de-privacidade/
- group: start
  title: ''
  type: Login
  url: https://map.datlo.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wearedatlo/
created: '2026-12-15'
description: Datlo is a Brazilian, Y Combinator-backed market intelligence platform for go-to-market teams. It combines geolocation, big data and AI to help companies map territories, size markets (TAM/SAM/SOM), estimate consumption potential and market share, and plan expansion across segments such as retail and franchising, financial services, agribusiness, energy, health, education and telecommunications. Its web map platform delivers analyses and datasets, and up-to-date data can be fed into BI and internal systems via API or file.
image: https://datlo.com/_astro/og-default.CWwlMs1b_YsO1Q.webp
json_schemas:
- name: ApiResponse_IReadOnlyList_EndpointResult
  property_count: 4
  slug: datlo-api-response-iread-only-list-endpoint-result
- name: ApiResponse_IReadOnlyList_GetDatasetResult
  property_count: 4
  slug: datlo-api-response-iread-only-list-get-dataset-result
- name: CreateDatasetCommand
  property_count: 5
  slug: datlo-create-dataset-command
- name: CreateEndpointCommand
  property_count: 9
  slug: datlo-create-endpoint-command
- name: DataQueryRequest
  property_count: 4
  slug: datlo-data-query-request
- name: UpdateEndpointRequest
  property_count: 8
  slug: datlo-update-endpoint-request
jsonld:
- class_count: 39
  name: Datlo Context
  property_count: 60
  slug: datlo-context
layout: provider
mcp_servers:
- description: Datlo runs a hosted, OAuth-protected MCP server named "Datlo Catalog MCP". Datlo's own Apicultor Swagger document (openapi/datlo-apicultor-admin-openapi.yml) publishes the route GET /.well-known/oauth
  name: Datlo Catalog MCP
  slug: datlo-catalog-mcp
modified: '2026-12-15'
name: Datlo
nav: Providers
network: true
overview: 'Datlo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Admin Big Query API, Admin Datasets API, Admin Endpoints API, and 5 more. Tagged areas include Company, Market Intelligence, Geolocation, Geomarketing, and Go-To-Market.


  The Datlo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Datlo''s developer surface includes authentication, engineering blog, and 21 more developer resources.'
plans:
- name: Datlo Plans Pricing
  plan_count: 0
  slug: datlo-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Datlo Rate Limits
  slug: datlo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Datlo API Rules
  rule_count: 32
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 2
  slug: datlo-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.33
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 75.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Datlo Authentication
  slug: datlo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Datlo Domain Security
  slug: datlo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: datlo-lookup-company-by-cnpj
  slug: datlo-lookup-company-by-cnpj
  url: https://artifacts.apis.io/datlo/skills/datlo-lookup-company-by-cnpj.md
- name: datlo-search-brazilian-companies
  slug: datlo-search-brazilian-companies
  url: https://artifacts.apis.io/datlo/skills/datlo-search-brazilian-companies.md
slug: datlo
tags:
- Company
- Market Intelligence
- Geolocation
- Geomarketing
- Go-To-Market
- Data
- Artificial Intelligence
- Brazil
website: https://www.datlo.com/
---
