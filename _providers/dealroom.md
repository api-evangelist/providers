---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dealroom Agentic Access
  operation_count: 66
  slug: dealroom-agentic-access
  summary_line: 66 operations
api_count: 1
apis:
- description: REST API for Dealroom data
  name: Dealroom API
  slug: dealroom-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  description: Composable single- and multi-metric aggregations across companies, universities, government bodies and NGOs, funding rounds, valuations, founders, investors, and entities of every type.
  name: Dealroom Aggregate API
  slug: dealroom-aggregate-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 3
  description: Company profiles — the `organization_subtype = company` subset of entities (excludes investors, universities, and gov/NGOs). Same response shape as the entity index, scoped to companies.
  name: Dealroom Companies API
  slug: dealroom-companies-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 4
  description: API root discovery and functional namespaces.
  name: Dealroom Discovery API
  slug: dealroom-discovery-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: Companies, investors, people, universities, and other organisations. Filter, sort, and paginate the unified entity index. The term `investor` refers to the investment firm; `fund` refers to the capita
  name: Dealroom Entities API
  slug: dealroom-entities-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  description: Filter registry discovery and value lookup. Use `/reference/filters` to discover available filters per scope and `/reference/filters/:key/values` to look up valid values.
  name: Dealroom Filters API
  slug: dealroom-filters-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  description: Founder profiles with company associations and education history. Subset of entities where `is_founder = true`.
  name: Dealroom Founders API
  slug: dealroom-founders-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: 'Funds — the capital vehicles investor firms raise (e.g. "Fund III", $200M, 2024). Browse/filter by manager, type, size, and vintage; each fund links to its manager (GP). Fund size (`amount`) converts '
  name: Dealroom Funds API
  slug: dealroom-funds-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: Government bodies and NGOs — the `organization_subtype = gov_ngo` subset of entities.
  name: Dealroom Government & NGO API
  slug: dealroom-government-ngo-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: Liveness probe (public, unauthenticated).
  name: Dealroom Health API
  slug: dealroom-health-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: 'Investor profiles (VCs, corporates, angels, family offices, governments). Subset of entities where `is_investor = true`. An investor is the firm that makes investments; the capital vehicles it raises '
  name: Dealroom Investors API
  slug: dealroom-investors-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: Active job openings posted by companies, with hiring-trend signals.
  name: Dealroom Jobs API
  slug: dealroom-jobs-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: Curated news articles about companies, funds, deals, sectors, and events.
  name: Dealroom News API
  slug: dealroom-news-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Notes API from Dealroom — 2 operation(s) for notes.
  name: Dealroom Notes API
  slug: dealroom-notes-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  description: Person profiles (founders, executives, angels, and others). Subset of entities where `entity_type = 'person'`. Same response shape as founders, with company associations, education, and tags.
  name: Dealroom People API
  slug: dealroom-people-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  description: Cross-resource fuzzy search across companies, investors, people, universities, and government & NGO bodies.
  name: Dealroom Search API
  slug: dealroom-search-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: Funding rounds, equity events, debt, grants, exits, and other company-level financial events.
  name: Dealroom Transactions API
  slug: dealroom-transactions-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 2
  description: University profiles — the `organization_subtype = university` subset of entities. The `university` sub-object carries alumni metrics.
  name: Dealroom Universities API
  slug: dealroom-universities-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  description: Company valuation history, by `valued_date`.
  name: Dealroom Valuations API
  slug: dealroom-valuations-api
- baseURL: https://api.dealroom.app
  baseurl_source: declared
  conformant_ops: 1
  description: Yearly entity metrics (employees, revenue, valuation).
  name: Dealroom Time Series API
  slug: dealroom-time-series-api
artifact_total: 77
common:
- group: agent
  href: https://artifacts.apis.io/dealroom/agentic-access/dealroom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dealroom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dealroom/scopes/dealroom-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dealroom-scopes.yml
- group: other
  href: https://artifacts.apis.io/dealroom/capabilities/dealroom-capability-edges.yml
  title: Dealroom Business Capability Map
  type: CapabilityMap
  url: capabilities/dealroom-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/dealroom/rules/dealroom-rules.yml
  title: ''
  type: Spectral
  url: rules/dealroom-rules.yml
- group: design
  href: https://artifacts.apis.io/dealroom/json-ld/dealroom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dealroom-context.jsonld
- group: design
  href: https://artifacts.apis.io/dealroom/vocabulary/dealroom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dealroom-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dealroom/conformance/dealroom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dealroom-conformance.yml
- group: operate
  href: https://artifacts.apis.io/dealroom/rate-limits/dealroom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealroom-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dealroom/data-model/dealroom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dealroom-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dealroom/changelog/dealroom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dealroom-changelog.yml
- group: design
  href: https://artifacts.apis.io/dealroom/conventions/dealroom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealroom-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://dealroom.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dealroom/authentication/dealroom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dealroom-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.dealroom.co/concepts/versioning.md#response-headers
- group: design
  href: https://artifacts.apis.io/dealroom/lifecycle/dealroom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dealroom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dealroom/errors/dealroom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dealroom-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/dealroom/llms/dealroom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealroom-llms.txt
- group: other
  href: https://artifacts.apis.io/dealroom/a2a/dealroom-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dealroom-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dealroom/mcp/dealroom-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dealroom-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dealroom/well-known/dealroom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dealroom-security.txt
- group: auth
  href: https://artifacts.apis.io/dealroom/well-known/dealroom-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dealroom-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/dealroom/well-known/dealroom-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dealroom-api-security.txt
- group: agent
  href: https://artifacts.apis.io/dealroom/well-known/dealroom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dealroom-well-known.yml
- group: other
  href: https://artifacts.apis.io/dealroom/hosts/dealroom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dealroom-hosts.yml
- group: other
  href: https://artifacts.apis.io/dealroom/vendors/dealroom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dealroom-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.dealroom.co/getting-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dealroom.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.dealroom.app/data/entities?sort=-launch_date&limit=1
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dealroom.co/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dealroom
- group: auth
  href: https://artifacts.apis.io/dealroom/security/dealroom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dealroom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dealroom/security/dealroom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealroom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dealroom.co
- group: operate
  href: https://artifacts.apis.io/dealroom/deprecation/dealroom-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/dealroom-deprecation-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dealroom/agent-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.dealroom.co/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.dealroom.co/.well-known/skills/index.json
created: '2026-10-14'
description: 'Dealroom is a company surfaced via the API Evangelist harvest backlog (source: tag-qc) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: AggregateResponse
  property_count: 3
  slug: dealroom-aggregate-response
- name: CompanyGeoResponse
  property_count: 2
  slug: dealroom-company-geo-response
- name: DiscoveryResponse
  property_count: 4
  slug: dealroom-discovery-response
- name: EntityDetailResponse
  property_count: 2
  slug: dealroom-entity-detail-response
- name: EntityFundsResponse
  property_count: 3
  slug: dealroom-entity-funds-response
- name: EntityInvestmentsResponse
  property_count: 3
  slug: dealroom-entity-investments-response
- name: EntityInvestorsResponse
  property_count: 3
  slug: dealroom-entity-investors-response
- name: EntityListResponse
  property_count: 0
  slug: dealroom-entity-list-response
- name: EntityLpFundsResponse
  property_count: 3
  slug: dealroom-entity-lp-funds-response
- name: EntityPatentsResponse
  property_count: 2
  slug: dealroom-entity-patents-response
- name: EntityTeamResponse
  property_count: 3
  slug: dealroom-entity-team-response
- name: EntityTransactionsResponse
  property_count: 3
  slug: dealroom-entity-transactions-response
- name: EntityValuationsResponse
  property_count: 3
  slug: dealroom-entity-valuations-response
- name: FilterSearchResponse
  property_count: 1
  slug: dealroom-filter-search-response
- name: FilterValuesResponse
  property_count: 2
  slug: dealroom-filter-values-response
- name: FiltersResponse
  property_count: 1
  slug: dealroom-filters-response
- name: FounderDetailResponse
  property_count: 2
  slug: dealroom-founder-detail-response
- name: FounderListResponse
  property_count: 0
  slug: dealroom-founder-list-response
- name: FundDetailResponse
  property_count: 2
  slug: dealroom-fund-detail-response
- name: FundListResponse
  property_count: 3
  slug: dealroom-fund-list-response
- name: GeoPointListResponse
  property_count: 2
  slug: dealroom-geo-point-list-response
- name: GovNgoDetailResponse
  property_count: 2
  slug: dealroom-gov-ngo-detail-response
- name: GovNgoGeoResponse
  property_count: 2
  slug: dealroom-gov-ngo-geo-response
- name: GovNgoListResponse
  property_count: 0
  slug: dealroom-gov-ngo-list-response
- name: HealthResponse
  property_count: 3
  slug: dealroom-health-response
- name: JobDetailResponse
  property_count: 2
  slug: dealroom-job-detail-response
- name: JobsListResponse
  property_count: 3
  slug: dealroom-jobs-list-response
- name: Totals (no grouping)
  property_count: 3
  slug: dealroom-multi-metric-flat-response
- name: Grouped by dimension
  property_count: 3
  slug: dealroom-multi-metric-grouped-response
- name: NamespaceDiscoveryResponse
  property_count: 6
  slug: dealroom-namespace-discovery-response
- name: NewsDetailResponse
  property_count: 2
  slug: dealroom-news-detail-response
- name: NewsListResponse
  property_count: 3
  slug: dealroom-news-list-response
- name: NoteDetailResponse
  property_count: 2
  slug: dealroom-note-detail-response
- name: NotesListResponse
  property_count: 3
  slug: dealroom-notes-list-response
- name: PersonCareerResponse
  property_count: 3
  slug: dealroom-person-career-response
- name: PersonDetailResponse
  property_count: 2
  slug: dealroom-person-detail-response
- name: PersonEducationResponse
  property_count: 3
  slug: dealroom-person-education-response
- name: PersonListResponse
  property_count: 0
  slug: dealroom-person-list-response
- name: SearchResponse
  property_count: 1
  slug: dealroom-search-response
- name: TimeseriesResponse
  property_count: 3
  slug: dealroom-timeseries-response
- name: TransactionDetailResponse
  property_count: 2
  slug: dealroom-transaction-detail-response
- name: TransactionListResponse
  property_count: 3
  slug: dealroom-transaction-list-response
- name: UniversityAlumniResponse
  property_count: 3
  slug: dealroom-university-alumni-response
- name: UniversityDetailResponse
  property_count: 2
  slug: dealroom-university-detail-response
- name: UniversityGeoResponse
  property_count: 2
  slug: dealroom-university-geo-response
- name: UniversityListResponse
  property_count: 0
  slug: dealroom-university-list-response
- name: ValuationDetailResponse
  property_count: 2
  slug: dealroom-valuation-detail-response
- name: ValuationListResponse
  property_count: 3
  slug: dealroom-valuation-list-response
jsonld:
- class_count: 120
  name: Dealroom Context
  property_count: 174
  slug: dealroom-context
layout: provider
mcp_servers:
- description: Remote MCP server at dealroomco-prod.main-kill-isr.mintlify.me.
  name: Dealroom MCP Server
  slug: dealroom-mcp-yml
modified: '2026-10-14'
name: Dealroom
nav: Providers
network: true
overview: 'Dealroom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Aggregate API, Companies API, Discovery API, and 17 more. Tagged areas include Company.


  The Dealroom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dealroom''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, and 32 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 1
  name: Dealroom Rate Limits
  slug: dealroom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Dealroom API Rules
  rule_count: 78
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 11
  slug: dealroom-rules
scopes:
- name: Dealroom Scopes
  scope_count: 12
  slug: dealroom-scopes
  summary_line: 12 scopes · clientCredentials
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 47.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.87
  coverage:
    artifact_dirs: 33
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 55.1
    discoverability: 65.0
    operational_transparency: 59.5
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dealroom/dealroom-2026-11-03T130405.png
security:
- kind: authentication
  name: Dealroom Authentication
  slug: dealroom-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dealroom Domain Security
  slug: dealroom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dealroom Vulnerability Disclosure
  slug: dealroom-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dealroom
tags:
- Company
website: https://dealroom.co
---
