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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: LanceDB Agentic Access
  operation_count: 50
  slug: lancedb-agentic-access
  summary_line: 50 operations · 38 acting
api_count: 3
apis:
- description: Distributed, multi-tenant multimodal lakehouse. Adds curation and deduplication, Python UDF feature engineering, materialized views, GPU-accelerated index build via cuVS, distributed query, and direct
  name: LanceDB Enterprise
  slug: enterprise
- description: Apache 2.0 open lakehouse format for multimodal AI. Columnar Parquet replacement offering 100x faster random access, zero-copy reads, vector indexes, and automatic data versioning. Convertible from Pa
  name: Lance Format
  slug: lance-format
- description: Primary client library. First-class Arrow, Pandas, Polars, and Pydantic integration; pluggable embedding functions covering OpenAI, Cohere, Jina, Hugging Face, Ollama, Bedrock, Sentence Transformers a
  name: LanceDB Python SDK
  slug: python-sdk
- description: Node.js / TypeScript / JavaScript client library for LanceDB OSS, Cloud, and Enterprise. Bundles native bindings via napi-rs.
  name: LanceDB TypeScript SDK
  slug: typescript-sdk
- description: Native Rust client library; the LanceDB core and storage layer are written in Rust.
  name: LanceDB Rust SDK
  slug: rust-sdk
- description: Official Go client library for LanceDB OSS, Cloud, and Enterprise.
  name: LanceDB Go SDK
  slug: go-sdk
- description: C ABI bindings for LanceDB enabling embedding into C, C++, and other FFI-capable hosts.
  name: LanceDB C Bindings
  slug: c-sdk
- description: Model Context Protocol (MCP) server exposing LanceDB tables as retrieval tools for MCP-aware agents and IDEs.
  name: LanceDB MCP Server
  slug: mcp-server
- baseURL: https://github.com/lancedb/lancedb
  baseurl_source: declared
  description: The MaterializedView API from LanceDB — 2 operation(s) for materializedview.
  name: LanceDB MaterializedView API
  phrasing_intents:
  - id: RefreshMaterializedView
    intent: Refresh a materialized view
    question: How do I kick off a background refresh of a materialized view?
  - id: CreateMaterializedView
    intent: Create a materialized view
    question: How do I create a materialized view from a query?
  phrasing_ops: 2
  slug: lancedb-materializedview-api
- baseURL: https://github.com/lancedb/lancedb
  baseurl_source: declared
  description: Operations that are related to a namespace
  name: LanceDB Namespace API
  phrasing_intents:
  - id: CreateNamespace
    intent: Create a namespace
    question: How do I create a new namespace in Lance?
  - id: ListNamespaces
    intent: List child namespaces
    question: Which child namespaces exist under a given namespace?
  - id: DescribeNamespace
    intent: Describe a namespace
    question: What are the details of a namespace?
  - id: DropNamespace
    intent: Drop a namespace
    question: How do I drop a namespace?
  - id: NamespaceExists
    intent: Check whether a namespace exists
    question: Does a namespace exist?
  - id: ListTables
    intent: List tables in a namespace
    question: Which tables are in a namespace?
  phrasing_ops: 6
  slug: lancedb-namespace-api
- baseURL: https://github.com/lancedb/lancedb
  baseurl_source: declared
  description: Operations that are related to a table
  name: LanceDB Table API
  phrasing_intents:
  - id: ListAllTables
    intent: List all tables across namespaces
    question: Which tables exist across all my Lance namespaces?
  - id: RegisterTable
    intent: Register an existing table in a namespace
    question: How do I register a table that already exists at a storage location?
  - id: DescribeTable
    intent: Describe a table's information
    question: What is the location and schema of a table?
  - id: TableExists
    intent: Check whether a table exists
    question: Does a table exist in my namespace?
  - id: DropTable
    intent: Delete a table and its data
    question: How do I permanently delete a table and all its data?
  - id: DeregisterTable
    intent: Deregister a table from its namespace
    question: How do I remove a table from its namespace without deleting its data?
  - id: RestoreTable
    intent: Restore a table to a specific version
    question: Can I roll back a table to an earlier version?
  - id: RenameTable
    intent: Rename a table
    question: How do I rename a table to a new name?
  phrasing_ops: 40
  slug: lancedb-table-api
- baseURL: https://github.com/lancedb/lancedb
  baseurl_source: declared
  description: Operations that are related to a transaction
  name: LanceDB Transaction API
  phrasing_intents:
  - id: DescribeTransaction
    intent: Describe a transaction
    question: What status and properties does a given transaction have?
  - id: AlterTransaction
    intent: Alter a transaction
    question: Can I change the status or properties of a transaction in one atomic request?
  phrasing_ops: 2
  slug: lancedb-transaction-api
- baseURL: https://github.com/lance-format/lance
  baseurl_source: declared
  description: The Data API from LanceDB, for data.
  name: LanceDB Data API
  slug: lancedb-data-api
- baseURL: https://github.com/lance-format/lance
  baseurl_source: declared
  description: The Tables API from LanceDB, for tables.
  name: LanceDB Tables API
  slug: lancedb-tables-api
artifact_total: 60
collections:
- collection_type: open
  name: Lance Namespace Specification Data API
  slug: open-lancedb-data-api
- collection_type: open
  name: Lance Namespace Specification Data Index API
  slug: open-lancedb-index-api
- collection_type: open
  name: Lance Namespace Specification Data MaterializedView API
  slug: open-lancedb-materializedview-api
- collection_type: open
  name: Lance Namespace Specification Data Metadata API
  slug: open-lancedb-metadata-api
- collection_type: open
  name: Lance Specification Data Namespace API
  slug: open-lancedb-namespace-api
- collection_type: open
  name: Lance Namespace Specification Data Table API
  slug: open-lancedb-table-api
- collection_type: open
  name: Lance Namespace Specification Data Tag API
  slug: open-lancedb-tag-api
- collection_type: open
  name: Lance Namespace Specification Data Transaction API
  slug: open-lancedb-transaction-api
common:
- group: design
  href: https://artifacts.apis.io/lancedb/rules/lancedb-rules.yml
  title: ''
  type: Spectral
  url: rules/lancedb-rules.yml
- group: design
  href: https://artifacts.apis.io/lancedb/rules/lancedb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lancedb-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lancedb/json-ld/lancedb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lancedb-context.jsonld
- group: design
  href: https://artifacts.apis.io/lancedb/vocabulary/lancedb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lancedb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lancedb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lancedb/data-model/lancedb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lancedb-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lancedb.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.lancedb.com
- group: design
  href: https://artifacts.apis.io/lancedb/errors/lancedb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lancedb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lancedb/conformance/lancedb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lancedb-conformance.yml
- group: other
  href: https://artifacts.apis.io/lancedb/overlays/lancedb-materializedview-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lancedb-materializedview-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lancedb/llms/lancedb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lancedb-llms.txt
- group: other
  href: https://artifacts.apis.io/lancedb/a2a/lancedb-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lancedb-a2a.yml
- group: auth
  href: https://artifacts.apis.io/lancedb/well-known/lancedb-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lancedb-www-security.txt
- group: auth
  href: https://artifacts.apis.io/lancedb/well-known/lancedb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lancedb-security.txt
- group: agent
  href: https://artifacts.apis.io/lancedb/well-known/lancedb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lancedb-well-known.yml
- group: other
  href: https://artifacts.apis.io/lancedb/hosts/lancedb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lancedb-hosts.yml
- group: build
  href: https://artifacts.apis.io/lancedb/integrations/lancedb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lancedb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lancedb/vendors/lancedb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lancedb-vendors.yml
- group: build
  href: https://artifacts.apis.io/lancedb/packages/lancedb-packages.yml
  title: ''
  type: SDKs
  url: packages/lancedb-packages.yml
- group: build
  href: https://artifacts.apis.io/lancedb/packages/lancedb-packages.yml
  title: ''
  type: Packages
  url: packages/lancedb-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lancedb.com/enterprise/v1-16-1/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rs/lancedb/latest/lancedb/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lancedb.com/enterprise/v1-16-1/api-reference/rest
- group: auth
  href: https://artifacts.apis.io/lancedb/security/lancedb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lancedb-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/lancedb/plans/lancedb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lancedb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lancedb/rate-limits/lancedb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lancedb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lancedb/finops/lancedb-finops.yml
  title: ''
  type: FinOps
  url: finops/lancedb-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/lance-format/lance/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/lance-format/lance/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/lancedb/agentic-access/lancedb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lancedb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lancedb/security/lancedb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lancedb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lancedb/security/lancedb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lancedb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lancedb/authentication/lancedb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lancedb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lancedb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lancedb.com/
- group: company
  title: ''
  type: Blog
  url: https://lancedb.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/lancedb
- group: build
  title: ''
  type: GitHubFormat
  url: https://github.com/lance-format
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/G5DcmnZWKB
- group: auth
  title: ''
  type: Trust
  url: https://trust.lancedb.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@lancedb.com
- group: operate
  title: ''
  type: Contact
  url: https://lancedb.com/contact
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.lancedb.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/lancedb/terms/lancedb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lancedb-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/lancedb/data-license/lancedb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lancedb-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lancedb/lancedb-agent-plugins
coverage:
  checked: '2026-12-09'
  detail: Docs are served as a JavaScript-rendered site; the OpenAPI spec is only a placeholder with localhost URLs.
  evidence:
  - status: 200
    url: https://docs.lancedb.com/enterprise/v1-16-1/api-reference/rest
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: LanceDB is the AI-Native multimodal lakehouse built on the open-source Lance columnar storage format. It pairs an Apache 2.0 licensed embedded retrieval library (Python, TypeScript, Rust, Go, C, Java SDKs) with a managed cloud service (LanceDB Cloud) and an enterprise lakehouse (LanceDB Enterprise) that unify vector, full-text, hybrid, and SQL search across billions of multimodal records. The REST surface is governed by the open Lance Namespace specification (OpenAPI 3.1) covering namespace, table, index, tag, and transaction operations with first-class support for materialized views, schema evolution, and time-travel versioning. LanceDB is used in production by Midjourney, Runway, World Labs, Netflix, Character.AI, Uber, NVIDIA, ByteDance, Databricks, and others for RAG, agent memory, training data curation, feature engineering, and large-scale retrieval.
examples:
- key_count: 4
  name: LanceDB Create Table Example
  slug: lancedb-create-table-example
- key_count: 3
  name: LanceDB Create Tag Example
  slug: lancedb-create-tag-example
- key_count: 8
  name: LanceDB Create Vector Index Example
  slug: lancedb-create-vector-index-example
- key_count: 13
  name: LanceDB Hybrid Query Example
  slug: lancedb-hybrid-query-example
- key_count: 5
  name: LanceDB Merge Insert Example
  slug: lancedb-merge-insert-example
finops:
- has_sources: false
  method: generated
  name: LanceDB Finops
  primary_unit: ''
  service_category: ''
  slug: lancedb-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-network/lancedb/lancedb-logo.png
json_schemas:
- name: AlterTableBackfillColumnsRequest
  property_count: 16
  slug: lancedb-alter-table-backfill-columns-request
- name: AlterTransactionRequest
  property_count: 4
  slug: lancedb-alter-transaction-request
- name: AnalyzeTableQueryPlanRequest
  property_count: 21
  slug: lancedb-analyze-table-query-plan-request
- name: CreateMaterializedViewRequest
  property_count: 8
  slug: lancedb-create-materialized-view-request
- name: CreateNamespaceRequest
  property_count: 5
  slug: lancedb-create-namespace-request
- name: CreateTableIndexRequest
  property_count: 15
  slug: lancedb-create-table-index-request
- name: CreateTableVersionRequest
  property_count: 9
  slug: lancedb-create-table-version-request
- name: DescribeNamespaceRequest
  property_count: 3
  slug: lancedb-describe-namespace-request
- name: DescribeTableRequest
  property_count: 8
  slug: lancedb-describe-table-request
- name: DescribeTransactionRequest
  property_count: 3
  slug: lancedb-describe-transaction-request
- name: DropNamespaceRequest
  property_count: 5
  slug: lancedb-drop-namespace-request
- name: NamespaceExistsRequest
  property_count: 3
  slug: lancedb-namespace-exists-request
- name: Lance Namespace
  property_count: 5
  slug: lancedb-namespace
- name: LanceDB Query Request
  property_count: 13
  slug: lancedb-query
- name: QueryTableRequest
  property_count: 21
  slug: lancedb-query-table-request
- name: RefreshMaterializedViewRequest
  property_count: 9
  slug: lancedb-refresh-materialized-view-request
- name: LanceDB Table
  property_count: 9
  slug: lancedb-table
json_structures:
- name: LanceDB Table Structure
  property_count: 10
  slug: lancedb-table-structure
jsonld:
- class_count: 26
  name: Lancedb Context
  property_count: 5
  slug: lancedb-context
layout: provider
modified: '2026-05-25'
name: LanceDB
nav: Providers
network: true
overview: 'LanceDB publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including MaterializedView API, Namespace API, Table API, and 11 more. Tagged areas include Vector Search, Multi-Modal, Lance Format, Lakehouse, and RAG.


  The LanceDB catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  LanceDB''s developer surface includes getting-started guide, API reference, authentication, documentation, engineering blog, GitHub presence, support, and 40 more developer resources.'
plans:
- name: LanceDB Plans Pricing
  plan_count: 4
  slug: lancedb-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: LanceDB Rate Limits
  slug: lancedb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: LanceDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: lancedb-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: LanceDB API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: lancedb-rules
scopes:
- name: LanceDB Scopes
  scope_count: 0
  slug: lancedb-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 17.9
      score: 35.9
      weight: 0.15
    - against: base
      contribution: -0.04
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.6
  coverage:
    artifact_dirs: 39
    catalog_earned: 61.5
    catalog_earned_first_party: 0.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 71.5
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 50.0
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/lancedb/lancedb-2026-06-20T184404.png
security:
- kind: authentication
  name: LanceDB Authentication
  slug: lancedb-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LanceDB Domain Security
  slug: lancedb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LanceDB Vulnerability Disclosure
  slug: lancedb-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LanceDB Trust Center
  slug: lancedb-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: lancedb-insert-into-table
  slug: lancedb-insert-into-table
  url: https://artifacts.apis.io/lancedb/skills/lancedb-insert-into-table.md
- name: lancedb-materialized-view-create-and-refresh
  slug: lancedb-materialized-view-create-and-refresh
  url: https://artifacts.apis.io/lancedb/skills/lancedb-materialized-view-create-and-refresh.md
- name: lancedb-transaction-update
  slug: lancedb-transaction-update
  url: https://artifacts.apis.io/lancedb/skills/lancedb-transaction-update.md
slug: lancedb
tags:
- Vector Search
- Multi-Modal
- Lance Format
- Lakehouse
- RAG
- Agent Memory
- Open Source
- Embeddings
- Full-Text Search
- Hybrid Search
- Columnar Storage
- Arrow
- AI Infrastructure
website: https://lancedb.com/
---
