---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Public dataset API providing access to financial, crypto, and economic datasets via JSON endpoints.
  name: Mostly Right API
  slug: mostly-right-api
- baseURL: https://api.mostlyright.md
  baseurl_source: declared
  description: 'Mostly Right guides API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mostly Right guides API
  slug: guides-api
- baseURL: https://api.mostlyright.md
  baseurl_source: declared
  description: 'Mostly Right Overview API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mostly Right Overview API
  slug: reference-api
- baseURL: https://api.mostlyright.md
  baseurl_source: declared
  description: 'Mostly Right start API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mostly Right start API
  slug: start-api
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/mostlyright-md/plans/mostlyright-md-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mostlyright-md-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mostlyright-md/rules/mostlyright-md-rules.yml
  title: ''
  type: Spectral
  url: rules/mostlyright-md-rules.yml
- group: design
  href: https://artifacts.apis.io/mostlyright-md/json-ld/mostlyright-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mostlyright-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/mostlyright-md/vocabulary/mostlyright-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mostlyright-md-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mostlyright-md/data-model/mostlyright-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mostlyright-md-data-model.yml
- group: build
  href: https://artifacts.apis.io/mostlyright-md/cli/mostlyright-md-cli.yml
  title: ''
  type: CLI
  url: cli/mostlyright-md-cli.yml
- group: design
  href: https://artifacts.apis.io/mostlyright-md/conventions/mostlyright-md-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mostlyright-md-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mostlyright-md/authentication/mostlyright-md-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mostlyright-md-authentication.yml
- group: design
  href: https://artifacts.apis.io/mostlyright-md/conformance/mostlyright-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mostlyright-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mostlyright-md/llms/mostlyright-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mostlyright-md-llms.txt
- group: agent
  href: https://artifacts.apis.io/mostlyright-md/mcp/mostlyright-md-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mostlyright-md-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mostlyright-md/well-known/mostlyright-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mostlyright-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/mostlyright-md/hosts/mostlyright-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mostlyright-md-hosts.yml
- group: build
  href: https://artifacts.apis.io/mostlyright-md/packages/mostlyright-md-packages.yml
  title: ''
  type: SDKs
  url: packages/mostlyright-md-packages.yml
- group: build
  href: https://artifacts.apis.io/mostlyright-md/packages/mostlyright-md-packages.yml
  title: ''
  type: Packages
  url: packages/mostlyright-md-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://mostlyright.md/pricing/
- group: start
  title: ''
  type: Login
  url: https://mostlyright.md/login
- group: auth
  href: https://artifacts.apis.io/mostlyright-md/security/mostlyright-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mostlyright-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mostlyright.md/
- group: docs
  title: ''
  type: Documentation
  url: https://mostlyright.md/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://mostlyright.md/docs/reference/public-dataset-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://mostlyright.md/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mostlyright.md/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mostlyright.md/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://mostlyright.md/status
coverage:
  checked: '2026-11-18'
  detail: Provider docs list API reference but no OpenAPI or other machine-readable contract is available.
  evidence:
  - status: 200
    url: https://mostlyright.md/docs/reference/public-dataset-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mostly Right builds datasets for investment and trading using AI agents. It aggregates data from various sources, cleans, enriches, and serves them via an API. Founded by Vu Hoang Anh, Robert Tarabcak, and Vojtech Havlicek, the team operates between Prague and New York. The platform offers over 60 public datasets across finance, crypto, economics, and more, accessible as Parquet downloads or JSON API queries.
image: https://mostlyright.md/og-image.png?v=c4d415edb10d
json_schemas:
- name: GetApiDemoSourcesRefreshCsvResponse
  property_count: 1
  slug: mostlyright-md-get-api-demo-sources-refresh-csv-response
- name: PostApiV2PublicSearchRequest
  property_count: 3
  slug: mostlyright-md-post-api-v2-public-search-request
- name: PostApiV2PublicSearchResponse
  property_count: 6
  slug: mostlyright-md-post-api-v2-public-search-response
- name: PostApiV2PublicTablesRequest
  property_count: 2
  slug: mostlyright-md-post-api-v2-public-tables-request
- name: PostApiV2PublicTablesResponse
  property_count: 2
  slug: mostlyright-md-post-api-v2-public-tables-response
- name: PostApiV2PublicTablesTableidQueryRequest
  property_count: 7
  slug: mostlyright-md-post-api-v2-public-tables-tableid-query-request
- name: PostApiV2PublicTablesTableidQueryResponse
  property_count: 7
  slug: mostlyright-md-post-api-v2-public-tables-tableid-query-response
- name: PostApiV2PublicTablesTableidSearchRequest
  property_count: 10
  slug: mostlyright-md-post-api-v2-public-tables-tableid-search-request
- name: PostApiV2PublicTablesTableidSearchResponse
  property_count: 6
  slug: mostlyright-md-post-api-v2-public-tables-tableid-search-response
- name: PostRequest
  property_count: 4
  slug: mostlyright-md-post-request
jsonld:
- class_count: 16
  name: Mostlyright Md Context
  property_count: 30
  slug: mostlyright-md-context
layout: provider
mcp_servers:
- description: Remote MCP server at mostlyright.md.
  name: Mostly Right MCP Server
  slug: mostlyright-md-mcp-yml
modified: '2026-11-18'
name: Mostly Right
nav: Providers
network: true
overview: 'Mostly Right is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including guides API, Overview API, start API, and 1 more. Tagged areas include Data, Finance, Artificial Intelligence, Datasets, and Investment.


  The Mostly Right catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mostly Right''s developer surface includes CLI, authentication, pricing, documentation, API reference, getting-started guide, and 19 more developer resources.'
plans:
- name: Mostly Right Plans Pricing
  plan_count: 2
  slug: mostlyright-md-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Mostly Right API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: mostlyright-md-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 40.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 71.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mostly Right Authentication
  slug: mostlyright-md-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mostly Right Domain Security
  slug: mostlyright-md-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mostlyright-md
tags:
- Data
- Finance
- Artificial Intelligence
- Datasets
- Investment
website: https://mostlyright.md/
---
