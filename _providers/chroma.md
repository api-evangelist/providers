---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Chroma Agentic Access
  operation_count: 39
  slug: chroma-agentic-access
  summary_line: 39 operations · 18 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: The Chroma Python Client is a first-party SDK for interacting with both self-hosted Chroma servers and Chroma Cloud. It provides a simple, developer-friendly interface with a core API of just four fun
  name: Chroma Python Client
  slug: python-client
- description: The Chroma JavaScript and TypeScript Client is a first-party SDK for interacting with Chroma from JavaScript or TypeScript applications. The v3 rewrite focused on reducing bundle size and improving de
  name: Chroma JavaScript Client
  slug: javascript-client
- baseURL: https://api.trychroma.com
  baseurl_source: declared
  description: System-level endpoints for health checks, version information, and server diagnostics.
  name: Chroma System API
  phrasing_intents:
  - id: healthcheck
    intent: Check the service health
    question: Is the Chroma service up right now?
  - id: heartbeat
    intent: Get a nanosecond timestamp
    question: What is the current nanosecond timestamp from the service?
  - id: pre_flight_checks
    intent: Run basic readiness checks
    question: Are the basic readiness checks passing before I connect?
  - id: reset
    intent: Reset the database
    question: How do I reset the Chroma database?
  - id: version
    intent: Get the server version
    question: Which version of the server am I connected to?
  phrasing_ops: 5
  slug: chroma-system-api
- baseURL: https://api.trychroma.com
  baseurl_source: declared
  description: The Authentication API from Chroma — 1 operation(s) for authentication.
  name: Chroma Authentication API
  phrasing_intents:
  - id: get_user_identity
    intent: Get the current user's identity
    question: Which user am I logged in as?
  phrasing_ops: 1
  slug: chroma-authentication-api
- baseURL: https://api.trychroma.com
  baseurl_source: declared
  description: The Collection API from Chroma — 7 operation(s) for collection.
  name: Chroma Collection API
  phrasing_intents:
  - id: get_collection_by_crn
    intent: Look up a collection by CRN
    question: How do I resolve a Chroma Resource Name to a collection?
  - id: list_collections
    intent: List collections in a database
    question: Which collections exist in my Chroma database?
  - id: create_collection
    intent: Create a collection in a database
    question: How do I create a new collection in a Chroma database?
  - id: get_collection_by_id
    intent: Look up a collection by UUID
    question: How do I fetch a collection using its UUID?
  - id: get_collection
    intent: Get a vector collection
    question: How do I look up a Chroma collection by ID?
  - id: update_collection
    intent: Rename or update a collection's metadata
    question: How do I rename an existing collection?
  - id: delete_collection
    intent: Delete a collection
    question: How do I delete a collection from a database?
  - id: fork_collection
    intent: Fork an existing collection
    question: How do I create a fork of an existing collection?
  phrasing_ops: 10
  slug: chroma-collection-api
- baseURL: https://api.trychroma.com
  baseurl_source: declared
  description: The Database API from Chroma — 3 operation(s) for database.
  name: Chroma Database API
  phrasing_intents:
  - id: list_databases
    intent: List a tenant's databases
    question: Which databases exist for my tenant?
  - id: create_database
    intent: Create a database for a tenant
    question: How do I create a new database for my tenant?
  - id: get_database_by_id
    intent: Get a database by ID
    question: Can I fetch a database using its ID?
  - id: get_database
    intent: Get a database
    question: Can I look up a Chroma database by name?
  - id: delete_database
    intent: Delete a database by name
    question: How do I delete a database by name?
  phrasing_ops: 5
  slug: chroma-database-api
- baseURL: https://api.trychroma.com
  baseurl_source: declared
  description: The Function API from Chroma — 4 operation(s) for function.
  name: Chroma Function API
  phrasing_intents:
  - id: add_attached_function_input
    intent: Add an input collection to an async attached function
    question: How do I feed another collection into an async attached function?
  - id: detach_function
    intent: Detach an async attached function from a collection
    question: How do I stop an async attached function from running on a collection?
  - id: attach_function
    intent: Attach a function to a collection
    question: How do I attach a function to a collection so it runs on new data?
  - id: get_attached_function
    intent: Get an attached function on a collection
    question: Which function is attached to a collection and what does it output?
  phrasing_ops: 4
  slug: chroma-function-api
- baseURL: https://api.trychroma.com
  baseurl_source: declared
  description: The Record API from Chroma — 11 operation(s) for record.
  name: Chroma Record API
  phrasing_intents:
  - id: collection_add
    intent: Add records to a collection
    question: How do I add new documents and embeddings to a collection?
  - id: collection_conditional_commit
    intent: Commit buffered writes to a collection
    question: How do I commit buffered writes to a collection using its read token?
  - id: collection_conditional_get
    intent: Get records with a read token
    question: How do I read records from a collection and get its OCC read token?
  - id: collection_count
    intent: Count records in a collection
    question: How many records are in a collection?
  - id: collection_delete
    intent: Delete records from a collection
    question: How do I delete records from a collection by ID?
  - id: collection_get
    intent: Fetch records from a collection by ID or filter
    question: How do I pull specific records out of a Chroma collection by their IDs or a metadata filter?
  - id: indexing_status
    intent: Check a collection's indexing status
    question: Is a collection's index built yet?
  - id: collection_query
    intent: Query a collection with vector search
    question: How do I find records in a collection by vector embedding?
  phrasing_ops: 11
  slug: chroma-record-api
- baseURL: https://api.trychroma.com
  baseurl_source: declared
  description: The Tenant API from Chroma — 2 operation(s) for tenant.
  name: Chroma Tenant API
  phrasing_intents:
  - id: create_tenant
    intent: Create a tenant
    question: How do I create a new tenant in Chroma?
  - id: get_tenant
    intent: Get a tenant
    question: How do I look up a tenant by name?
  - id: update_tenant
    intent: Rename a tenant
    question: How do I rename an existing tenant?
  phrasing_ops: 3
  slug: chroma-tenant-api
artifact_total: 90
collections:
- collection_type: postman
  name: Chroma Cloud Collections API
  slug: postman-chroma-collections-api
- collection_type: postman
  name: Chroma Cloud Collections Databases API
  slug: postman-chroma-databases-api
- collection_type: postman
  name: Chroma Cloud Collections Records API
  slug: postman-chroma-records-api
- collection_type: postman
  name: Chroma Cloud Collections Search API
  slug: postman-chroma-search-api
- collection_type: postman
  name: Chroma Cloud Collections System API
  slug: postman-chroma-system-api
- collection_type: postman
  name: Chroma Cloud Collections Tenants API
  slug: postman-chroma-tenants-api
- collection_type: open
  name: Chroma Cloud API
  slug: open-chroma-cloud-api
- collection_type: open
  name: Chroma Cloud Collections API
  slug: open-chroma-collections-api
- collection_type: open
  name: Chroma Cloud Collections Databases API
  slug: open-chroma-databases-api
- collection_type: open
  name: Chroma Server API (v2)
  slug: open-chroma-db
- collection_type: open
  name: Chroma Cloud Collections Records API
  slug: open-chroma-records-api
- collection_type: open
  name: Chroma Cloud Collections Search API
  slug: open-chroma-search-api
- collection_type: open
  name: Chroma Server API
  slug: open-chroma-server-api
- collection_type: open
  name: Chroma Cloud Collections System API
  slug: open-chroma-system-api
- collection_type: open
  name: Chroma Cloud Collections Tenants API
  slug: open-chroma-tenants-api
common:
- group: design
  href: https://artifacts.apis.io/chroma/rules/chroma-rules.yml
  title: ''
  type: Spectral
  url: rules/chroma-rules.yml
- group: design
  href: https://artifacts.apis.io/chroma/rules/chroma-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/chroma-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/chroma/json-ld/chroma-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chroma-context.jsonld
- group: design
  href: https://artifacts.apis.io/chroma/vocabulary/chroma-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chroma-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chroma/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chroma/data-model/chroma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chroma-data-model.yml
- group: build
  href: https://artifacts.apis.io/chroma/cli/chroma-cli.yml
  title: ''
  type: CLI
  url: cli/chroma-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.trychroma.com/security
- group: design
  href: https://artifacts.apis.io/chroma/errors/chroma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chroma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chroma/conformance/chroma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chroma-conformance.yml
- group: other
  href: https://artifacts.apis.io/chroma/overlays/chroma-authentication-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chroma-authentication-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chroma/llms/chroma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chroma-llms.txt
- group: other
  href: https://artifacts.apis.io/chroma/a2a/chroma-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chroma-a2a.yml
- group: agent
  href: https://artifacts.apis.io/chroma/mcp/chroma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chroma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chroma/well-known/chroma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chroma-well-known.yml
- group: other
  href: https://artifacts.apis.io/chroma/hosts/chroma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chroma-hosts.yml
- group: build
  href: https://artifacts.apis.io/chroma/integrations/chroma-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chroma-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chroma/vendors/chroma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chroma-vendors.yml
- group: build
  href: https://artifacts.apis.io/chroma/packages/chroma-packages.yml
  title: ''
  type: SDKs
  url: packages/chroma-packages.yml
- group: build
  href: https://artifacts.apis.io/chroma/packages/chroma-packages.yml
  title: ''
  type: Packages
  url: packages/chroma-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.trychroma.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trychroma.com/docs/overview/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trychroma.com/reference/overview
- group: other
  href: https://artifacts.apis.io/chroma/capabilities/chroma-capability-edges.yml
  title: Chroma Business Capability Map
  type: CapabilityMap
  url: capabilities/chroma-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/chroma/rate-limits/chroma-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chroma-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chroma/finops/chroma-finops.yml
  title: ''
  type: FinOps
  url: finops/chroma-finops.yml
- group: commercial
  href: https://artifacts.apis.io/chroma/plans/chroma-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chroma-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/chroma-core/chroma/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/chroma-core/chroma/releases
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/chroma/overview
- group: agent
  href: https://artifacts.apis.io/chroma/agentic-access/chroma-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chroma-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chroma/security/chroma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chroma-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chroma/security/chroma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chroma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chroma/security/chroma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chroma-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chroma/authentication/chroma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chroma-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trychroma
- group: company
  title: ''
  type: Website
  url: https://www.trychroma.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trychroma.com/docs/overview/introduction
- group: start
  title: ''
  type: Portal
  url: https://docs.trychroma.com/
- group: start
  title: ''
  type: Login
  url: https://cloud.trychroma.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.trychroma.com/cloud/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.trychroma.com/blog
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/chroma-core
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/chroma-core/chroma
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/MMeYNTmh3x
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/trychroma
- group: commercial
  title: Apache License 2.0
  type: License
  url: https://github.com/chroma-core/chroma/blob/main/LICENSE
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trychroma.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trychroma.com/privacy
- group: design
  href: https://artifacts.apis.io/chroma/json-ld/chroma-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/chroma-context.jsonld
- group: docs
  href: https://artifacts.apis.io/chroma/json-schema/chroma-collection-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/chroma-collection-schema.json
- group: docs
  href: https://artifacts.apis.io/chroma/json-schema/chroma-record-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/chroma-record-schema.json
- group: design
  href: https://artifacts.apis.io/chroma/spectral/chroma-spectral.yml
  title: ''
  type: Spectral
  url: spectral/chroma-spectral.yml
- group: other
  title: EmbeddingProviders
  type: EmbeddingProviders
  url: ''
- group: other
  title: Standards
  type: Standards
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.trychroma.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/chroma/terms/chroma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chroma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chroma/privacy/chroma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chroma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chroma/compliance/chroma-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chroma-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/chroma/data-license/chroma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chroma-data-license.yml
created: '2025-03-07'
description: Chroma (Chroma DB) is an open-source AI-native embedding database designed to make it easy to build LLM applications by providing storage, retrieval, and management for vector embeddings, full-text search, regex search, and multi-modal retrieval (text, image, audio). Distributed under the Apache 2.0 license, Chroma can be self-hosted (single-node Python or distributed Rust-based deployment) or consumed via Chroma Cloud, a managed serverless vector database service offering usage-based pricing. Chroma is the open-source data infrastructure for AI agents and RAG (Retrieval-Augmented Generation) applications, with first-party SDKs for Python and JavaScript/TypeScript and integrations with leading embedding providers (OpenAI, Cohere, Hugging Face, sentence-transformers).
features:
- name: Document and Metadata Storage
- name: Vector Similarity Search (Dense, Sparse, Hybrid)
- name: Full-Text and Regex Search
- name: Metadata Filtering
- name: Multi-Modal Retrieval (Text, Image, Audio)
- name: Automatic Tokenization and Embedding
- name: Collection Management
- name: Embedding Function Plugins
- name: Self-Hosted and Cloud Deployments
- name: Apache 2.0 Open Source License
finops:
- has_sources: true
  method: derived
  name: Chroma Finops
  primary_unit: logical gib written
  service_category: ''
  slug: chroma-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chroma.png
json_schemas:
- name: AddAttachedFunctionInputRequest
  property_count: 1
  slug: chroma-add-attached-function-input-request
- name: AddAttachedFunctionInputResponse
  property_count: 2
  slug: chroma-add-attached-function-input-response
- name: AddCollectionRecordsPayload
  property_count: 5
  slug: chroma-add-collection-records-payload
- name: AttachFunctionRequest
  property_count: 4
  slug: chroma-attach-function-request
- name: AttachFunctionResponse
  property_count: 2
  slug: chroma-attach-function-response
- name: ChecklistResponse
  property_count: 2
  slug: chroma-checklist-response
- name: Chroma Collection
  property_count: 5
  slug: chroma-collection
- name: ConditionalGetResponse
  property_count: 7
  slug: chroma-conditional-get-response
- name: CreateCollectionPayload
  property_count: 5
  slug: chroma-create-collection-payload
- name: CreateDatabasePayload
  property_count: 1
  slug: chroma-create-database-payload
- name: CreateDatabaseResponse
  property_count: 0
  slug: chroma-create-database-response
- name: CreateTenantPayload
  property_count: 1
  slug: chroma-create-tenant-payload
- name: CreateTenantResponse
  property_count: 0
  slug: chroma-create-tenant-response
- name: Database
  property_count: 3
  slug: chroma-database
- name: DeleteDatabaseResponse
  property_count: 0
  slug: chroma-delete-database-response
- name: DetachFunctionRequest
  property_count: 1
  slug: chroma-detach-function-request
- name: ForkCollectionPayload
  property_count: 1
  slug: chroma-fork-collection-payload
- name: ForkCountResponse
  property_count: 1
  slug: chroma-fork-count-response
- name: GetAttachedFunctionResponse
  property_count: 1
  slug: chroma-get-attached-function-response
- name: GetTenantResponse
  property_count: 2
  slug: chroma-get-tenant-response
- name: GetUserIdentityResponse
  property_count: 3
  slug: chroma-get-user-identity-response
- name: HeartbeatResponse
  property_count: 1
  slug: chroma-heartbeat-response
- name: QueryResponse
  property_count: 7
  slug: chroma-query-response
- name: Chroma Record
  property_count: 5
  slug: chroma-record
- name: SearchResponse
  property_count: 6
  slug: chroma-search-response
- name: UpdateCollectionPayload
  property_count: 3
  slug: chroma-update-collection-payload
- name: UpdateCollectionRecordsPayload
  property_count: 5
  slug: chroma-update-collection-records-payload
- name: UpdateTenantPayload
  property_count: 1
  slug: chroma-update-tenant-payload
- name: UpdateTenantResponse
  property_count: 0
  slug: chroma-update-tenant-response
- name: UpsertCollectionRecordsPayload
  property_count: 5
  slug: chroma-upsert-collection-records-payload
- name: Vec
  property_count: 0
  slug: chroma-vec
jsonld:
- class_count: 0
  name: Chroma Context
  property_count: 6
  slug: chroma-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.trychroma.com over HTTP; 3 tools listed.
  name: Chroma MCP Server
  slug: chroma
modified: '2026-05-19'
name: Chroma
nav: Providers
network: true
overview: 'Chroma publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including System API, Authentication API, Collection API, and 6 more. Tagged areas include Artificial Intelligence, AI-native, Apache 2.0, Cloud, and Embeddings.


  The Chroma catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Chroma''s developer surface includes CLI, getting-started guide, API reference, authentication, documentation, developer portal, pricing, and 51 more developer resources.'
plans:
- name: Chroma Plans Pricing
  plan_count: 9
  slug: chroma-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Chroma Rate Limits
  slug: chroma-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Chroma — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: chroma-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Chroma API Rules
  rule_count: 58
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 17
  slug: chroma-rules
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 17.9
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 64.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.0
  coverage:
    artifact_dirs: 44
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 67.4
    developer_ergonomics: 75.0
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 73.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/chroma/chroma-2026-06-20T174327.png
security:
- kind: authentication
  name: Chroma Authentication
  slug: chroma-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Chroma Domain Security
  slug: chroma-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Chroma Vulnerability Disclosure
  slug: chroma-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Chroma Trust Center
  slug: chroma-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 5
skills:
- name: chroma-add-and-query-records
  slug: chroma-add-and-query-records
  url: https://artifacts.apis.io/chroma/skills/chroma-add-and-query-records.md
- name: chroma-attach-function-with-input
  slug: chroma-attach-function-with-input
  url: https://artifacts.apis.io/chroma/skills/chroma-attach-function-with-input.md
- name: chroma-collection-create-and-retrieve
  slug: chroma-collection-create-and-retrieve
  url: https://artifacts.apis.io/chroma/skills/chroma-collection-create-and-retrieve.md
- name: chroma-database-create-and-list
  slug: chroma-database-create-and-list
  url: https://artifacts.apis.io/chroma/skills/chroma-database-create-and-list.md
- name: chroma-tenant-create-get-update
  slug: chroma-tenant-create-get-update
  url: https://artifacts.apis.io/chroma/skills/chroma-tenant-create-get-update.md
slug: chroma
tags:
- Artificial Intelligence
- AI-native
- Apache 2.0
- Cloud
- Embeddings
- Hybrid Search
- JavaScript
- LLM
- Machine Learning
- Multi-Modal
- Open Source
- Python
- RAG
- Retrieval
- SDK
- Search
- Serverless
- TypeScript
- Vector Search
- Database
use_cases:
- name: RAG (Retrieval Augmented Generation)
- name: Semantic Search
- name: AI Agent Memory
- name: Code Search (AST-Aware Chunking)
- name: Recommendation Systems
- name: Multi-Modal Search (Text + Images)
- name: Question Answering Systems
- name: Knowledge Base Querying
website: https://www.trychroma.com/
---
