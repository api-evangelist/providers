---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Sling CLI platform, documented at the SlingData documentation site.
  name: Sling CLI API
  slug: sling-cli-api
- baseURL: https://api.slingdata.io
  baseurl_source: declared
  description: Sling API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Sling API
  slug: slingdata-io-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/slingdata-io/rules/slingdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/slingdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/slingdata-io/json-ld/slingdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slingdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/slingdata-io/vocabulary/slingdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slingdata-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slingdata-io/data-model/slingdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slingdata-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/slingdata-io/cli/slingdata-io-cli.yml
  title: ''
  type: CLI
  url: cli/slingdata-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/slingdata-io/authentication/slingdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slingdata-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/slingdata-io/conformance/slingdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slingdata-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slingdata-io/llms/slingdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slingdata-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/slingdata-io/mcp/slingdata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slingdata-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/slingdata-io/well-known/slingdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slingdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/slingdata-io/hosts/slingdata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slingdata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/slingdata-io/vendors/slingdata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slingdata-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.slingdata.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slingdata-io/
- group: company
  title: ''
  type: Blog
  url: https://blog.slingdata.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.slingdata.io/sling-cli/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.slingdata.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.slingdata.io`
- group: auth
  href: https://artifacts.apis.io/slingdata-io/security/slingdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slingdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slingdata.io/
coverage:
  checked: '2026-12-24'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing common spec URLs.
  evidence:
  - status: 404
    url: https://api.slingdata.io/openapi.json
  - status: 404
    url: https://api.slingdata.io/openapi.yaml
  - status: 404
    url: https://api.slingdata.io/swagger.json
  - status: 404
    url: https://api.slingdata.io/v1/openapi.json
  - status: 404
    url: https://api.slingdata.io/api-docs
  - status: 404
    url: https://api.slingdata.io/docs
  - status: 404
    url: https://api.slingdata.io/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Sling provides an open‑source command‑line tool and a web platform for data integration, enabling ELT, replication, and quality checks across databases, files, and APIs. It supports full loads, incremental syncs, CDC, and transformations for customers moving data between sources such as PostgreSQL, MySQL, Snowflake, BigQuery, and cloud storage services.
json_schemas:
- name: GetConnectionGetResponse
  property_count: 9
  slug: slingdata-io-get-connection-get-response
- name: GetExecutionListResponse
  property_count: 1
  slug: slingdata-io-get-execution-list-response
- name: GetProjectJobGetResponse
  property_count: 6
  slug: slingdata-io-get-project-job-get-response
- name: PostConnectionSaveResponse
  property_count: 5
  slug: slingdata-io-post-connection-save-response
- name: PostConnectionTestRequest
  property_count: 2
  slug: slingdata-io-post-connection-test-request
- name: PostExecutionReplicationTasksResponse
  property_count: 1
  slug: slingdata-io-post-execution-replication-tasks-response
jsonld:
- class_count: 23
  name: Slingdata Io Context
  property_count: 34
  slug: slingdata-io-context
layout: provider
mcp_servers:
- description: ''
  name: Sling MCP Server
  slug: slingdata-io-mcp-yml
modified: '2026-12-24'
name: Sling
nav: Providers
network: true
overview: 'Sling is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data Integration, ELT, Data Replication, Data Pipeline, and Cloud Storage.


  The Sling catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sling''s developer surface includes CLI, authentication, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Sling API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 1
  slug: slingdata-io-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 29.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 53.5
    discoverability: 60.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sling Authentication
  slug: slingdata-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sling Domain Security
  slug: slingdata-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: slingdata-io
tags:
- Data Integration
- ELT
- Data Replication
- Data Pipeline
- Cloud Storage
- API Extraction
website: https://slingdata.io/
---
