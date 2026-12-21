---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    cli: three_quarters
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 143
  human_in_the_loop: 5
  name: ArangoDB Agentic Access
  operation_count: 254
  slug: arangodb-agentic-access
  summary_line: 254 operations · 143 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: The control-plane API of the Arango Managed Platform (formerly ArangoGraph Insights Platform / Oasis) — the managed ArangoDB cloud. It is a gRPC API defined in protocol buffers, covering organizations
  name: Arango Managed Platform (AMP) API
  slug: amp-api
- description: 'SCIM 2.0 user and group provisioning endpoint for Arango Managed Platform organizations, used to synchronize identities from an external identity provider into an AMP organization. Authenticated with '
  name: Arango Managed Platform SCIM API
  slug: amp-scim-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Get server information, manage licenses, shut down nodes, and more
  name: ArangoDB Administration API
  slug: arangodb-administration-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage Analyzers for transforming data
  name: ArangoDB Analyzers API
  slug: arangodb-analyzers-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage session tokens and JWT secrets
  name: ArangoDB Authentication API
  slug: arangodb-authentication-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Run multiple operations using a single request
  name: ArangoDB Batch Requests API
  slug: arangodb-batch-requests-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Get information, monitor, and administrate cluster deployments
  name: ArangoDB Cluster API
  slug: arangodb-cluster-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage collections for organizing documents
  name: ArangoDB Collections API
  slug: arangodb-collections-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage databases for organizing collections
  name: ArangoDB Databases API
  slug: arangodb-databases-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Perform CRUD operations on JSON-based records
  name: ArangoDB Documents API
  slug: arangodb-documents-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage microservices written in JavaScript
  name: ArangoDB Foxx API
  slug: arangodb-foxx-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage named graphs and query edges
  name: ArangoDB Graphs API
  slug: arangodb-graphs-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage incremental data backups
  name: ArangoDB Hot Backups API
  slug: arangodb-hot-backups-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Load JSON data in bulk
  name: ArangoDB Import API
  slug: arangodb-import-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Improve the performance of queries
  name: ArangoDB Indexes API
  slug: arangodb-indexes-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Execute requests asynchronously
  name: ArangoDB Jobs API
  slug: arangodb-jobs-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Access logs, statistics, and metrics
  name: ArangoDB Monitoring API
  slug: arangodb-monitoring-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Run, process, and manage AQL queries
  name: ArangoDB Queries API
  slug: arangodb-queries-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Control data replication for deployments
  name: ArangoDB Replication API
  slug: arangodb-replication-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Configure audit logging, encryption at rest and encryption in transit
  name: ArangoDB Security API
  slug: arangodb-security-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Set up JavaScript code to run periodically or timed
  name: ArangoDB Tasks API
  slug: arangodb-tasks-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Execute JavaScript and Stream Transactions
  name: ArangoDB Transactions API
  slug: arangodb-transactions-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage ArangoDB user accounts
  name: ArangoDB Users API
  slug: arangodb-users-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage Views to use ArangoSearch for information retrieval
  name: ArangoDB Views API
  slug: arangodb-views-api
artifact_total: 58
collections:
- collection_type: open
  name: ArangoDB Core Administration API
  slug: open-arangodb-administration-api
- collection_type: open
  name: ArangoDB Core Analyzers API
  slug: open-arangodb-analyzers-api
- collection_type: open
  name: ArangoDB Core Authentication API
  slug: open-arangodb-authentication-api
- collection_type: open
  name: ArangoDB Core Batch Requests API
  slug: open-arangodb-batch-requests-api
- collection_type: open
  name: ArangoDB Core Cluster API
  slug: open-arangodb-cluster-api
- collection_type: open
  name: ArangoDB Core Collections API
  slug: open-arangodb-collections-api
- collection_type: open
  name: ArangoDB Core Databases API
  slug: open-arangodb-databases-api
- collection_type: open
  name: ArangoDB Core Documents API
  slug: open-arangodb-documents-api
- collection_type: open
  name: ArangoDB Core Foxx API
  slug: open-arangodb-foxx-api
- collection_type: open
  name: ArangoDB Core Graphs API
  slug: open-arangodb-graphs-api
- collection_type: open
  name: ArangoDB Core Hot Backups API
  slug: open-arangodb-hot-backups-api
- collection_type: open
  name: ArangoDB Core Import API
  slug: open-arangodb-import-api
- collection_type: open
  name: ArangoDB Core Indexes API
  slug: open-arangodb-indexes-api
- collection_type: open
  name: ArangoDB Core Jobs API
  slug: open-arangodb-jobs-api
- collection_type: open
  name: ArangoDB Core Monitoring API
  slug: open-arangodb-monitoring-api
- collection_type: open
  name: ArangoDB Core Queries API
  slug: open-arangodb-queries-api
- collection_type: open
  name: ArangoDB Core Replication API
  slug: open-arangodb-replication-api
- collection_type: open
  name: ArangoDB Core Security API
  slug: open-arangodb-security-api
- collection_type: open
  name: ArangoDB Core Tasks API
  slug: open-arangodb-tasks-api
- collection_type: open
  name: ArangoDB Core Transactions API
  slug: open-arangodb-transactions-api
- collection_type: open
  name: ArangoDB Core Users API
  slug: open-arangodb-users-api
- collection_type: open
  name: ArangoDB Core Views API
  slug: open-arangodb-views-api
common:
- group: commercial
  href: https://artifacts.apis.io/arangodb/plans/arangodb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arangodb-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://arango.ai/feed/
- group: other
  href: https://artifacts.apis.io/arangodb/capabilities/arangodb-capability-edges.yml
  title: ArangoDB Business Capability Map
  type: CapabilityMap
  url: capabilities/arangodb-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/arangodb/overlays/arangodb-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arangodb-core-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://arango.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arango.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arango.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arango.ai/arangodb/stable/develop/http-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arango.ai/arangodb/stable/get-started/
- group: company
  title: ''
  type: Blog
  url: https://arango.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arangodb
- group: operate
  title: ''
  type: Support
  url: https://arango.ai/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://arango.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.arangodb.cloud/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arango.ai/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arangodb.cloud/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.arango.ai/arangodb/stable/release-notes/deprecated-and-removed-features/
- group: operate
  href: https://artifacts.apis.io/arangodb/changelog/arangodb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arangodb-changelog.yml
- group: design
  href: https://artifacts.apis.io/arangodb/lifecycle/arangodb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arangodb-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/arangodb/authentication/arangodb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arangodb-authentication.yml
- group: design
  href: https://artifacts.apis.io/arangodb/conventions/arangodb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arangodb-conventions.yml
- group: design
  href: https://artifacts.apis.io/arangodb/errors/arangodb-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/arangodb-error-codes.yml
- group: build
  href: https://artifacts.apis.io/arangodb/packages/arangodb-packages.yml
  title: ''
  type: Packages
  url: packages/arangodb-packages.yml
- group: build
  href: https://artifacts.apis.io/arangodb/packages/arangodb-packages.yml
  title: ''
  type: SDKs
  url: packages/arangodb-packages.yml
- group: build
  href: https://artifacts.apis.io/arangodb/cli/arangodb-cli.yml
  title: ''
  type: CLI
  url: cli/arangodb-cli.yml
- group: agent
  href: https://artifacts.apis.io/arangodb/mcp/arangodb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arangodb-mcp.yml
- group: build
  href: https://artifacts.apis.io/arangodb/mcp/arangodb-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/arangodb-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arangodb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/arangodb/llms/arangodb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arangodb-llms.txt
- group: agent
  href: https://artifacts.apis.io/arangodb/well-known/arangodb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arangodb-well-known.yml
- group: other
  href: https://artifacts.apis.io/arangodb/grpc/
  title: ''
  type: Protobuf
  url: grpc/
- group: design
  href: https://artifacts.apis.io/arangodb/conformance/arangodb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arangodb-conformance.yml
- group: design
  href: https://artifacts.apis.io/arangodb/data-model/arangodb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arangodb-data-model.yml
- group: auth
  href: https://artifacts.apis.io/arangodb/security/arangodb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arangodb-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arangodb/agentic-access/arangodb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arangodb-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/arangodb/privacy/arangodb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arangodb-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/arangodb/deprecation/arangodb-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/arangodb-deprecation-policy.yml
created: '2026-08-02'
description: ArangoDB (now operating as Arango) is the company behind the open-source, graph-native multi-model database of the same name, which unifies graph, document, key/value, vector and full-text search in a single core with one declarative query language, AQL. The database exposes its entire feature surface over a RESTful HTTP API documented with OpenAPI 3.1, and the company also runs the Arango Managed Platform (AMP, formerly ArangoGraph Insights Platform / Oasis) — a managed cloud on AWS, GCP and Azure whose control plane is a gRPC/Protobuf API at api.cloud.arangodb.com with a companion oasisctl CLI. Arango publishes official drivers for JavaScript, Python, Java, Go and PHP, an official Model Context Protocol server for AQL generation, and a Kubernetes operator.
finops:
- has_sources: true
  method: derived
  name: ArangoDB Finops
  primary_unit: ''
  service_category: ''
  slug: arangodb-finops
  template: true
image: https://arango.ai/wp-content/uploads/2026/03/arango-home-social-horz-2026.03-compress.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 4 tools listed.
  name: ArangoDB MCP Server
  slug: arangodb
modified: '2026-10-06'
name: ArangoDB
nav: Providers
network: true
overview: 'ArangoDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Administration API, Analyzers API, Authentication API, and 21 more. Tagged areas include Company, Database, Graph Database, Multi-Model Database, and NoSQL.


  The ArangoDB catalog on APIs.io includes 1 Spectral governance ruleset.


  ArangoDB''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: ArangoDB Plans Pricing
  plan_count: 4
  slug: arangodb-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ArangoDB API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 8
  slug: arangodb-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.16
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/arangodb/arangodb-2026-08-07T161603.png
security:
- kind: authentication
  name: ArangoDB Authentication
  slug: arangodb-authentication
  summary_line: http/apiKey · 0 schemes
- kind: domain-security
  name: ArangoDB Domain Security
  slug: arangodb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: Build a named graph and traverse it
  slug: arangodb-build-a-named-graph
- name: Provision an ArangoDB database and grant least-privilege access
  slug: arangodb-provision-database-and-access
- name: Run an AQL query against ArangoDB and page the whole result set
  slug: arangodb-run-aql-query
- name: Index a collection for search and vector similarity
  slug: arangodb-search-and-vector-index
- name: Create and update ArangoDB documents safely
  slug: arangodb-write-documents-safely
slug: arangodb
tags:
- Company
- Database
- Graph Database
- Multi-Model Database
- NoSQL
- Vector Search
- Knowledge Graph
- Developer Tools
- Cloud Infrastructure
- Artificial Intelligence
website: https://arango.ai/
---
