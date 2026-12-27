---
access_model:
  confidence: high
  label: Paid plans with 2-week free trial · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: true
  source:
  - https://www.datafiniti.co/data/property-data
  - plans
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Datafiniti Agentic Access
  operation_count: 9
  slug: datafiniti-agentic-access
  summary_line: 9 operations
api_count: 2
apis:
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: 'Search, look up and enrich U.S. property records: listings, ownership, tax and assessment data, transaction history and off-market inventory, aggregated from public records, licensed providers and the'
  name: Datafiniti Property Data API
  slug: property-data-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: 'Search, look up and enrich U.S. people records (names, addresses, emails, phones) from public sources, licensed partners and normalization. Field reference: https://docs.datafiniti.co/docs/people-data'
  name: Datafiniti People Data API
  slug: people-data-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: 'Search, look up and enrich business records (names, addresses, categories, contact details, hours, reviews) aggregated from public records, licensed providers and the web. Field reference: https://doc'
  name: Datafiniti Business Data API
  slug: business-data-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: 'Search, look up and enrich product records (prices, descriptions, images, reviews) from over 70,000 merchants. Field reference: https://docs.datafiniti.co/docs/product-data-schema. Coverage tables: ht'
  name: Datafiniti Product Data API
  slug: product-data-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: List, inspect and cancel downloads started by a search with download true or by an enrichment job. Completed downloads return result-file links in results[].url.
  name: Datafiniti Downloads API
  slug: downloads-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: 'Create and manage views: named field lists that control which fields a search, download or enrichment returns.'
  name: Datafiniti Views API
  slug: views-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: Request web data in real time and create targeted real-time updates of records.
  name: Datafiniti Real-time Data Requests API
  slug: real-time-data-requests-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: Exchange account email and password for the bearer token used by every other v4 endpoint. The same token is also available on the portal API settings page and in the downloadable Postman collection.
  name: Datafiniti Authentication API
  slug: datafiniti-authentication-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: Read and update your account, including per-data-type credit allotments and usage (free to check).
  name: Datafiniti Account API
  slug: account-api
- baseURL: https://api.datafiniti.co/v4
  baseurl_source: declared
  description: Check the operational status of the Datafiniti API.
  name: Datafiniti Status API
  slug: status-api
- description: 'Streamable HTTP MCP server at https://api.datafiniti.co/v4/mcp using the same bearer token as the REST API (OAuth sign-in from claude.ai). Six documented tools: df_count, df_search, df_start_download,'
  name: Datafiniti MCP Server
  slug: mcp-server
artifact_total: 68
collections:
- collection_type: open
  name: Datafiniti API
  slug: open-datafiniti-api
- collection_type: open
  name: Datafiniti Authentication API
  slug: open-datafiniti-authentication-api
- collection_type: open
  name: Datafiniti Authentication Businesses API
  slug: open-datafiniti-businesses-api
- collection_type: open
  name: Datafiniti Authentication People API
  slug: open-datafiniti-people-api
- collection_type: open
  name: Datafiniti Authentication Products API
  slug: open-datafiniti-products-api
- collection_type: open
  name: Datafiniti Authentication Properties API
  slug: open-datafiniti-properties-api
common:
- group: other
  href: https://artifacts.apis.io/datafiniti/a2a/datafiniti-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/datafiniti-a2a.yml
- group: other
  href: https://artifacts.apis.io/datafiniti/capabilities/datafiniti-capability-edges.yml
  title: Datafiniti Business Capability Map
  type: CapabilityMap
  url: capabilities/datafiniti-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/datafiniti/integrations/datafiniti-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datafiniti-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/rules/datafiniti-rules.yml
  title: ''
  type: Spectral
  url: rules/datafiniti-rules.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/rules/datafiniti-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/datafiniti-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/json-ld/datafiniti-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datafiniti-context.jsonld
- group: agent
  href: https://artifacts.apis.io/datafiniti/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/data-model/datafiniti-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datafiniti-data-model.yml
- group: operate
  href: https://artifacts.apis.io/datafiniti/changelog/datafiniti-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datafiniti-changelog.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/conventions/datafiniti-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datafiniti-conventions.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/lifecycle/datafiniti-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datafiniti-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/errors/datafiniti-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datafiniti-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/conformance/datafiniti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datafiniti-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datafiniti/llms/datafiniti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datafiniti-llms.txt
- group: build
  href: https://artifacts.apis.io/datafiniti/mcp/datafiniti-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/datafiniti-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/datafiniti/well-known/datafiniti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datafiniti-well-known.yml
- group: other
  href: https://artifacts.apis.io/datafiniti/hosts/datafiniti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datafiniti-hosts.yml
- group: other
  href: https://artifacts.apis.io/datafiniti/vendors/datafiniti-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datafiniti-vendors.yml
- group: build
  href: https://artifacts.apis.io/datafiniti/packages/datafiniti-packages.yml
  title: ''
  type: SDKs
  url: packages/datafiniti-packages.yml
- group: build
  href: https://artifacts.apis.io/datafiniti/packages/datafiniti-packages.yml
  title: ''
  type: Packages
  url: packages/datafiniti-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datafiniti.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datafiniti.co/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/datafiniti/plans/datafiniti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datafiniti-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datafiniti/rate-limits/datafiniti-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datafiniti-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datafiniti/finops/datafiniti-finops.yml
  title: ''
  type: FinOps
  url: finops/datafiniti-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.datafiniti.co/blog
- group: agent
  href: https://artifacts.apis.io/datafiniti/agentic-access/datafiniti-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datafiniti-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/datafiniti/security/datafiniti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datafiniti-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/datafiniti/authentication/datafiniti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datafiniti-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datafiniti
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datafiniti
- group: company
  title: ''
  type: Website
  url: https://www.datafiniti.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datafiniti.co/docs/api-introduction
- group: start
  title: ''
  type: Signup
  url: https://portal.datafiniti.co/sign-up
- group: start
  title: ''
  type: Login
  url: https://portal.datafiniti.co
- group: design
  href: https://artifacts.apis.io/datafiniti/vocabulary/datafiniti-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datafiniti-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datafiniti/rules/datafiniti-rules.yml
  title: ''
  type: Rules
  url: rules/datafiniti-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.datafiniti.co/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datafiniti.co/reference/search-and-downloads
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datafiniti.co/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.datafiniti.co/changelog/index
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datafiniti.co/data/property-data
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datafiniti.co/AI-Overview
- group: start
  title: ''
  type: Portal
  url: https://portal.datafiniti.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datafiniti.co/docs/api-introduction
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/datafiniti/default-views
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/datafiniti/use-cases
created: '2026-03-26'
description: Datafiniti aggregates, standardizes and deduplicates property, people, business and product data from public records, licensed providers and the web. It delivers the data through a REST API, an MCP server, a web portal and bulk downloads.
finops:
- has_sources: true
  method: searched
  name: Datafiniti Finops
  primary_unit: record
  service_category: Data as a Service
  slug: datafiniti-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datafiniti.png
json_schemas:
- name: AuthenticateRequest
  property_count: 2
  slug: datafiniti-authenticate-request
- name: AuthenticateResponse
  property_count: 1
  slug: datafiniti-authenticate-response
- name: AuthRequest
  property_count: 2
  slug: datafiniti-authrequest
- name: AuthResponse
  property_count: 1
  slug: datafiniti-authresponse
- name: CancelDownloadResponse
  property_count: 1
  slug: datafiniti-cancel-download-response
- name: CheckApiStatusResponse
  property_count: 1
  slug: datafiniti-check-api-status-response
- name: CreateRealTimeRequestRequest
  property_count: 2
  slug: datafiniti-create-real-time-request-request
- name: CreateRealTimeUpdateRequest
  property_count: 2
  slug: datafiniti-create-real-time-update-request
- name: CreateViewRequest
  property_count: 2
  slug: datafiniti-create-view-request
- name: CreateViewResponse
  property_count: 3
  slug: datafiniti-create-view-response
- name: EnrichBusinessesRequest
  property_count: 4
  slug: datafiniti-enrich-businesses-request
- name: EnrichBusinessesResponse
  property_count: 3
  slug: datafiniti-enrich-businesses-response
- name: EnrichPeopleRequest
  property_count: 4
  slug: datafiniti-enrich-people-request
- name: EnrichPeopleResponse
  property_count: 3
  slug: datafiniti-enrich-people-response
- name: EnrichProductsRequest
  property_count: 4
  slug: datafiniti-enrich-products-request
- name: EnrichProductsResponse
  property_count: 3
  slug: datafiniti-enrich-products-response
- name: EnrichPropertiesRequest
  property_count: 4
  slug: datafiniti-enrich-properties-request
- name: EnrichPropertiesResponse
  property_count: 3
  slug: datafiniti-enrich-properties-response
- name: GetAccountResponse
  property_count: 12
  slug: datafiniti-get-account-response
- name: GetAllDownloadsResponse
  property_count: 5
  slug: datafiniti-get-all-downloads-response
- name: GetAllViewsResponse
  property_count: 3
  slug: datafiniti-get-all-views-response
- name: GetDownloadResponse
  property_count: 5
  slug: datafiniti-get-download-response
- name: GetViewByNameResponse
  property_count: 3
  slug: datafiniti-get-view-by-name-response
- name: SearchBusinessesRequest
  property_count: 5
  slug: datafiniti-search-businesses-request
- name: SearchBusinessesResponse
  property_count: 4
  slug: datafiniti-search-businesses-response
- name: SearchPeopleRequest
  property_count: 5
  slug: datafiniti-search-people-request
- name: SearchPeopleResponse
  property_count: 4
  slug: datafiniti-search-people-response
- name: SearchProductsRequest
  property_count: 5
  slug: datafiniti-search-products-request
- name: SearchProductsResponse
  property_count: 4
  slug: datafiniti-search-products-response
- name: SearchPropertiesRequest
  property_count: 8
  slug: datafiniti-search-properties-request
- name: SearchPropertiesResponse
  property_count: 4
  slug: datafiniti-search-properties-response
- name: SearchRequest
  property_count: 5
  slug: datafiniti-searchrequest
- name: SearchResponse
  property_count: 5
  slug: datafiniti-searchresponse
- name: UpdateAccountRequest
  property_count: 4
  slug: datafiniti-update-account-request
- name: UpdateAccountResponse
  property_count: 12
  slug: datafiniti-update-account-response
- name: UpdateViewRequest
  property_count: 2
  slug: datafiniti-update-view-request
- name: UpdateViewResponse
  property_count: 3
  slug: datafiniti-update-view-response
- name: Datafiniti Search Request
  property_count: 5
  slug: search-request
json_structures:
- name: Datafiniti Structure
  property_count: 0
  slug: datafiniti-structure
jsonld:
- class_count: 1
  name: Datafiniti Context
  property_count: 4
  slug: datafiniti-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.datafiniti.co over streamable HTTP requiring an API key; 7 tools listed.
  name: Datafiniti MCP Server
  slug: datafiniti-mcp-server
modified: '2026-11-20'
name: Datafiniti
nav: Providers
network: true
overview: 'Datafiniti publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Property Data API, People Data API, Business Data API, and 8 more. Tagged areas include Business Data, Data Aggregation, Data as a Service, Data Enrichment, and MCP.


  The Datafiniti catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Datafiniti''s developer surface includes changelog, engineering blog, authentication, documentation, signup flow, API reference, pricing, and 40 more developer resources.'
plans:
- name: Datafiniti Plans Pricing
  plan_count: 25
  slug: datafiniti-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Datafiniti Rate Limits
  slug: datafiniti-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Datafiniti — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: datafiniti-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Datafiniti API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: datafiniti-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.37
  coverage:
    artifact_dirs: 37
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 57.4
  provenance:
    agentic_access: first-party
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 80.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datafiniti/datafiniti-2026-06-20T175637.png
security:
- kind: authentication
  name: Datafiniti Authentication
  slug: datafiniti-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Datafiniti Domain Security
  slug: datafiniti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: datafiniti-bulk-download
  slug: datafiniti-bulk-download
  url: https://artifacts.apis.io/datafiniti/skills/datafiniti-bulk-download.md
- name: datafiniti-count-then-search
  slug: datafiniti-count-then-search
  url: https://artifacts.apis.io/datafiniti/skills/datafiniti-count-then-search.md
slug: datafiniti
tags:
- Business Data
- Data Aggregation
- Data as a Service
- Data Enrichment
- MCP
- People Data
- Product Data
- Property Data
- Real Estate
website: https://www.datafiniti.co
---
