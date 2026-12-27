---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Tinybird Agentic Access
  operation_count: 38
  slug: tinybird-agentic-access
  summary_line: 38 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Analyze files to generate data source schemas
  name: Tinybird Analyze API
  phrasing_intents:
  - id: analyzeFile
    intent: Analyze a file to generate a data source schema
    question: How do I generate a data source schema from a CSV or Parquet file?
  phrasing_ops: 1
  slug: tinybird-analyze-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Manage data source lifecycle and data operations
  name: Tinybird Data Sources API
  phrasing_intents:
  - id: listDataSources
    intent: List data sources in the workspace
    question: Which data sources exist in my Tinybird workspace?
  - id: createDataSource
    intent: Create, append or replace a data source
    question: How do I create a new data source to start ingesting data?
  - id: getDataSource
    intent: Get a data source's info and stats
    question: What are the details and statistics of one data source?
  - id: updateDataSource
    intent: Update a data source's attributes
    question: Can I rename a data source or change its connector settings?
  - id: deleteDataSource
    intent: Drop a data source and its data
    question: How do I permanently remove a data source and all of its data?
  - id: alterDataSource
    intent: Change a data source's schema or TTL
    question: Can I change the schema of an existing data source?
  - id: truncateDataSource
    intent: Empty a data source but keep its schema
    question: How do I clear all the data from a data source without dropping it?
  - id: deleteDataSourceRows
    intent: Delete rows from a data source matching a condition
    question: Can I delete rows from a data source that match a SQL condition?
  phrasing_ops: 8
  slug: tinybird-data-sources-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Create and manage workspace variables
  name: Tinybird Environment Variables API
  slug: tinybird-environment-variables-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Ingest NDJSON events via HTTP POST
  name: Tinybird Events API
  phrasing_intents:
  - id: ingestEvents
    intent: Ingest events into a data source
    question: How do I send events to a data source over HTTP?
  phrasing_ops: 1
  slug: tinybird-events-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Retrieve job details and historical records
  name: Tinybird Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List recent job history
    question: What jobs have run on my workspace in the last 48 hours?
  - id: getJob
    intent: Get a job's details
    question: What happened in a specific job?
  phrasing_ops: 2
  slug: tinybird-jobs-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Handle organization management, members, workspaces, and clusters
  name: Tinybird Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I belong to
    question: Which organizations does my API key have access to?
  - id: listOrganizationMembers
    intent: List members of an organization
    question: Who are the members of a given organization?
  - id: listOrganizationWorkspaces
    intent: List workspaces in an organization
    question: What workspaces exist inside an organization?
  phrasing_ops: 3
  slug: tinybird-organizations-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Manage pipes, API endpoints, and materialized views
  name: Tinybird Pipes API
  phrasing_intents:
  - id: listPipes
    intent: List all pipes in the workspace
    question: Which SQL transformation pipes exist in my workspace?
  - id: createPipe
    intent: Create a pipe with SQL nodes
    question: How do I build a new pipe that transforms my data with SQL?
  - id: getPipe
    intent: Get a pipe's details
    question: What nodes and SQL does a specific pipe contain?
  - id: updatePipe
    intent: Rename or redescribe a pipe
    question: Can I rename a pipe without recreating it?
  - id: deletePipe
    intent: Delete a pipe and its nodes
    question: How do I remove a pipe I no longer need?
  - id: createPipeNode
    intent: Add a SQL node to a pipe
    question: How do I add a new SQL transformation step to an existing pipe?
  - id: updatePipeNode
    intent: Update a node in a pipe
    question: How do I change the SQL of one node in a pipe?
  - id: deletePipeNode
    intent: Delete a node from a pipe
    question: How do I remove a single transformation step from a pipe?
  phrasing_ops: 9
  slug: tinybird-pipes-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Execute SQL queries against pipes and data sources
  name: Tinybird Query API
  phrasing_intents:
  - id: querySql
    intent: Run a SQL query via GET
    question: How do I run a SQL query against my sources with a GET request?
  - id: querySqlPost
    intent: Run a SQL query via POST
    question: Can I POST a long SQL query to the query engine?
  phrasing_ops: 2
  slug: tinybird-query-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Manage sink pipes with scheduling and triggering
  name: Tinybird Sink Pipes API
  phrasing_intents:
  - id: listSinkPipes
    intent: List sink pipes
    question: Which sink pipes are set up in my workspace?
  - id: createSinkPipe
    intent: Create a scheduled sink pipe
    question: How do I create a pipe that runs on a schedule?
  phrasing_ops: 2
  slug: tinybird-sink-pipes-api
- baseURL: https://api.tinybird.co
  baseurl_source: declared
  description: Manage authentication tokens
  name: Tinybird Tokens API
  phrasing_intents:
  - id: listTokens
    intent: List static API tokens
    question: Which static API tokens exist in my workspace?
  - id: createToken
    intent: Create a static API token
    question: How do I create a new static token with read and write scopes?
  - id: getToken
    intent: Get a static token
    question: What scopes does a specific static token have?
  - id: updateToken
    intent: Change a static token's scopes
    question: Can I change the scopes on an existing static token?
  - id: deleteToken
    intent: Revoke a static token
    question: How do I revoke a leaked static token immediately?
  - id: refreshToken
    intent: Rotate a static token's value
    question: Can I rotate a static token's value without changing its scopes?
  phrasing_ops: 6
  slug: tinybird-tokens-api
artifact_total: 55
asyncapis:
- description: ''
  name: Tinybird Webhooks
  slug: tinybird-webhooks
collections:
- collection_type: postman
  name: Tinybird Analyze API
  slug: postman-tinybird-analyze-api
- collection_type: postman
  name: Tinybird Analyze Data Sources API
  slug: postman-tinybird-data-sources-api
- collection_type: postman
  name: Tinybird Analyze Environment Variables API
  slug: postman-tinybird-environment-variables-api
- collection_type: postman
  name: Tinybird Analyze Events API
  slug: postman-tinybird-events-api
- collection_type: postman
  name: Tinybird Analyze Jobs API
  slug: postman-tinybird-jobs-api
- collection_type: postman
  name: Tinybird Analyze Organizations API
  slug: postman-tinybird-organizations-api
- collection_type: postman
  name: Tinybird Analyze Pipes API
  slug: postman-tinybird-pipes-api
- collection_type: postman
  name: Tinybird Analyze Query API
  slug: postman-tinybird-query-api
- collection_type: postman
  name: Tinybird Analyze Sink Pipes API
  slug: postman-tinybird-sink-pipes-api
- collection_type: postman
  name: Tinybird Analyze Tokens API
  slug: postman-tinybird-tokens-api
- collection_type: open
  name: Tinybird Analyze API
  slug: open-tinybird-analyze-api
- collection_type: open
  name: Tinybird Analyze Data Sources API
  slug: open-tinybird-data-sources-api
- collection_type: open
  name: Tinybird Analyze Environment Variables API
  slug: open-tinybird-environment-variables-api
- collection_type: open
  name: Tinybird Analyze Events API
  slug: open-tinybird-events-api
- collection_type: open
  name: Tinybird Analyze Jobs API
  slug: open-tinybird-jobs-api
- collection_type: open
  name: Tinybird Analyze Organizations API
  slug: open-tinybird-organizations-api
- collection_type: open
  name: Tinybird Analyze Pipes API
  slug: open-tinybird-pipes-api
- collection_type: open
  name: Tinybird Analyze Query API
  slug: open-tinybird-query-api
- collection_type: open
  name: Tinybird Analyze Sink Pipes API
  slug: open-tinybird-sink-pipes-api
- collection_type: open
  name: Tinybird Analyze Tokens API
  slug: open-tinybird-tokens-api
- collection_type: open
  name: Tinybird API
  slug: open-tinybird
common:
- group: design
  href: https://artifacts.apis.io/tinybird/rules/tinybird-rules.yml
  title: ''
  type: Spectral
  url: rules/tinybird-rules.yml
- group: design
  href: https://artifacts.apis.io/tinybird/rules/tinybird-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tinybird-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tinybird/json-ld/tinybird-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tinybird-context.jsonld
- group: agent
  href: https://artifacts.apis.io/tinybird/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tinybird/asyncapi/tinybird-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tinybird-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tinybird/data-model/tinybird-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tinybird-data-model.yml
- group: build
  href: https://artifacts.apis.io/tinybird/cli/tinybird-cli.yml
  title: ''
  type: CLI
  url: cli/tinybird-cli.yml
- group: operate
  href: https://artifacts.apis.io/tinybird/changelog/tinybird-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tinybird-changelog.yml
- group: design
  href: https://artifacts.apis.io/tinybird/conventions/tinybird-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tinybird-conventions.yml
- group: start
  href: https://artifacts.apis.io/tinybird/sandbox/tinybird-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tinybird-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/tinybird/lifecycle/tinybird-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tinybird-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tinybird/lifecycle/tinybird-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tinybird-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tinybird/errors/tinybird-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tinybird-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tinybird/errors/tinybird-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tinybird-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tinybird/conformance/tinybird-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tinybird-conformance.yml
- group: other
  href: https://artifacts.apis.io/tinybird/overlays/tinybird-analyze-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tinybird-analyze-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tinybird/llms/tinybird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tinybird-llms.txt
- group: build
  href: https://artifacts.apis.io/tinybird/mcp/tinybird-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tinybird-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tinybird/mcp/tinybird-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tinybird-mcp.yml
- group: other
  href: https://artifacts.apis.io/tinybird/hosts/tinybird-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tinybird-hosts.yml
- group: build
  href: https://artifacts.apis.io/tinybird/integrations/tinybird-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tinybird-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tinybird/vendors/tinybird-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tinybird-vendors.yml
- group: build
  href: https://artifacts.apis.io/tinybird/packages/tinybird-packages.yml
  title: ''
  type: Packages
  url: packages/tinybird-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.tinybird.co/glossary/sdks
- group: commercial
  href: https://artifacts.apis.io/tinybird/plans/tinybird-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tinybird-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tinybird/rate-limits/tinybird-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tinybird-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tinybird/finops/tinybird-finops.yml
  title: ''
  type: FinOps
  url: finops/tinybird-finops.yml
- group: other
  href: https://artifacts.apis.io/tinybird/capabilities/tinybird-capability-edges.yml
  title: Tinybird Business Capability Map
  type: X-CapabilityMap
  url: capabilities/tinybird-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tinybird/overview
- group: agent
  href: https://artifacts.apis.io/tinybird/agentic-access/tinybird-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tinybird-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tinybird/security/tinybird-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tinybird-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tinybird/security/tinybird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tinybird-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tinybird/authentication/tinybird-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tinybird-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tinybird-co
- group: company
  title: ''
  type: Website
  url: https://www.tinybird.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tinybird.co/docs/forward/quickstarts
- group: docs
  title: ''
  type: APIReference
  url: https://www.tinybird.co/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tinybird.co/docs/forward/quickstarts
- group: start
  title: ''
  type: SignUp
  url: https://cloud.tinybird.co/signup
- group: start
  title: ''
  type: Login
  url: https://cloud.tinybird.co/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tinybird.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.tinybird.co/docs/forward/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tinybird.co/docs/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tinybird.co/
- group: auth
  title: ''
  type: Security
  url: https://www.tinybird.co/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tinybird.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tinybird.co/privacy
- group: operate
  title: ''
  type: Community
  url: https://www.tinybird.co/docs/community
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tinybird
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCpaq31GdKM0sqDOiT30g0pg
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.tinybird.co/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.tinybird.co/blog
- group: design
  href: https://artifacts.apis.io/tinybird/vocabulary/tinybird-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tinybird-vocabulary.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tinybirdco
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tinybirdco/tinybird-agent-skills
- group: other
  href: https://artifacts.apis.io/tinybird/compliance/tinybird-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tinybird-compliance.yml
created: '2025-01-08'
description: Tinybird is a real-time data platform built on managed ClickHouse that gives developers the data infrastructure and tooling to ship enterprise-grade analytical features faster and at lower cost. Teams ingest streaming and batch data (Events API, Kafka, S3 and other connectors), transform it with SQL pipes, and publish the results as low-latency, high-concurrency REST API endpoints, connect BI tools, or let AI agents query the data through an MCP server.
examples:
- key_count: 2
  name: Tinybird Execute Sql Query Example
  slug: tinybird-execute-sql-query-example
- key_count: 2
  name: Tinybird Ingest Events Example
  slug: tinybird-ingest-events-example
- key_count: 2
  name: Tinybird List Data Sources Example
  slug: tinybird-list-data-sources-example
finops:
- has_sources: true
  method: derived
  name: Tinybird Finops
  primary_unit: subscription
  service_category: ''
  slug: tinybird-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tinybird.png
json_schemas:
- name: Tinybird Data Source
  property_count: 12
  slug: tinybird-data-source
- name: Tinybird Pipe
  property_count: 8
  slug: tinybird-pipe
- name: Tinybird Token
  property_count: 5
  slug: tinybird-token
json_structures:
- name: Tinybird Data Source Structure
  property_count: 0
  slug: tinybird-data-source-structure
jsonld:
- class_count: 35
  name: Tinybird Context
  property_count: 2
  slug: tinybird-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tinybird.co over streamable HTTP requiring an API key; 7 tools listed.
  name: Tinybird MCP Server
  slug: tinybird-mcp
modified: '2026-12-24'
name: Tinybird
nav: Providers
network: true
overview: 'Tinybird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analyze API, Data Sources API, Environment Variables API, and 7 more. Tagged areas include Analytics, Data, Real-Time, SQL, and Streaming.


  The Tinybird catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Tinybird''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 49 more developer resources.'
plans:
- name: Tinybird Plans Pricing
  plan_count: 5
  slug: tinybird-plans-pricing
- name: Tinybird Price Estimates
  plan_count: 0
  slug: tinybird-price-estimates
random_paper: 29
rate_limits:
- limit_count: 15
  name: Tinybird Rate Limits
  slug: tinybird-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tinybird — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tinybird-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Tinybird API Rules
  rule_count: 12
  severity_counts:
    error: 6
    hint: 2
    info: 0
    warn: 4
  slug: tinybird-rules
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.58
  coverage:
    artifact_dirs: 46
    catalog_earned: 81.9
    catalog_earned_first_party: 24.0
    catalog_gap: 33.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.4
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 68.6
    developer_ergonomics: 72.7
    discoverability: 75.0
    operational_transparency: 85.7
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tinybird/tinybird-2026-06-20T195408.png
security:
- kind: authentication
  name: Tinybird Authentication
  slug: tinybird-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Tinybird Domain Security
  slug: tinybird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tinybird Trust Center
  slug: tinybird-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: tinybird-cli-guidelines
  slug: tinybird-cli-guidelines
- name: tinybird-python-sdk-guidelines
  slug: tinybird-python-sdk-guidelines
- name: tinybird-typescript-sdk-guidelines
  slug: tinybird-typescript-sdk-guidelines
- name: tinybird
  slug: tinybird
slug: tinybird
tags:
- Analytics
- Data
- Real-Time
- SQL
- Streaming
- ClickHouse
- Database
- Ingestion
website: https://www.tinybird.co/
---
