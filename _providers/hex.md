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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Hex Agentic Access
  operation_count: 58
  slug: hex-agentic-access
  summary_line: 58 operations · 33 acting
api_count: 1
apis:
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Cells API from Hex — 4 operation(s) for cells.
  name: Hex Cells API
  phrasing_intents:
  - id: GetCell
    intent: Get a cell by ID
    question: How do I fetch a single cell's source and data connection?
  - id: UpdateCell
    intent: Update a cell's source or data connection
    question: How do I change the SQL source or data connection of a SQL cell?
  - id: DeleteCell
    intent: Delete a cell from the draft
    question: How do I remove a cell from the draft version of a project?
  - id: GetCellOutput
    intent: Preview a SQL cell's output
    question: How do I see the latest output preview of a SQL cell?
  - id: CreateCell
    intent: Create a cell in a draft project
    question: How do I add a new SQL cell to a project?
  - id: ListCells
    intent: List cells in a draft project
    question: What cells are in the draft version of my project?
  - id: GetChartImageFromLogic
    intent: Get a chart cell's rendered image
    question: How do I get a PNG of a chart cell's rendered output?
  phrasing_ops: 7
  slug: hex-cells-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Collections API from Hex — 2 operation(s) for collections.
  name: Hex Collections API
  phrasing_intents:
  - id: GetCollection
    intent: Get a collection
    question: How do I look up one Hex collection by ID?
  - id: EditCollection
    intent: Edit a collection's name or sharing
    question: How do I rename a collection or change its sharing settings?
  - id: ListCollections
    intent: List collections
    question: Which collections do I have in Hex?
  - id: CreateCollection
    intent: Create a collection
    question: How do I create a new collection?
  phrasing_ops: 4
  slug: hex-collections-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Context API from Hex — 1 operation(s) for context.
  name: Hex Context API
  phrasing_intents:
  - id: ListTopics
    intent: List thread topics in the workspace
    question: What conversation topics are available in my Hex workspace?
  phrasing_ops: 1
  slug: hex-context-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Data Connections API from Hex — 3 operation(s) for data connections.
  name: Hex Data Connections API
  phrasing_intents:
  - id: CreateDataConnection
    intent: Create a data connection
    question: How do I connect a warehouse so analysts can query it?
  - id: ListDataConnections
    intent: List data connections
    question: Which data connections exist in my workspace?
  - id: EditDataConnection
    intent: Edit a data connection
    question: How do I rename an existing data connection?
  - id: GetDataConnection
    intent: Get a data connection
    question: What type and status does a specific data connection have?
  - id: UpdateDataConnectionSchema
    intent: Add or remove endorsements on a data connection's schema
    question: How do I endorse a table so analysts know it's a source of truth?
  phrasing_ops: 5
  slug: hex-data-connections-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Embedding API from Hex — 1 operation(s) for embedding.
  name: Hex Embedding API
  phrasing_intents:
  - id: CreatePresignedUrl
    intent: Create an embed link for a project
    question: How do I generate a link to embed a Hex project?
  phrasing_ops: 1
  slug: hex-embedding-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Groups API from Hex — 2 operation(s) for groups.
  name: Hex Groups API
  phrasing_intents:
  - id: GetGroup
    intent: Get a group
    question: How do I look up a group by its ID?
  - id: DeleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: EditGroup
    intent: Rename or change a group's members
    question: How do I rename a group?
  - id: ListGroups
    intent: List groups
    question: Which groups exist in Hex?
  - id: CreateGroup
    intent: Create a group
    question: How do I create a new group?
  phrasing_ops: 5
  slug: hex-groups-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Guides API from Hex — 4 operation(s) for guides.
  name: Hex Guides API
  phrasing_intents:
  - id: UpsertGuideDraft
    intent: Create or update a guide draft
    question: How do I write a new draft for a guide file?
  - id: PublishGuideDrafts
    intent: Publish all guide drafts
    question: How do I publish every guide draft at once?
  - id: DeleteGuideDraft
    intent: Delete a guide draft
    question: How do I remove a guide draft?
  - id: ListDraftGuides
    intent: List guide drafts
    question: Which guides have drafts waiting to be published?
  phrasing_ops: 4
  slug: hex-guides-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Projects API from Hex — 11 operation(s) for projects.
  name: Hex Projects API
  phrasing_intents:
  - id: ListProjects
    intent: List projects
    question: Which Hex projects do I have access to?
  - id: CreateProject
    intent: Create a project
    question: How do I create a new project with a title and description?
  - id: GetQueriedTables
    intent: List tables queried in a project
    question: Which warehouse tables has a project queried?
  - id: EditProjectSharingCollections
    intent: Add or remove a project from sharing collections
    question: How do I add a project to a sharing collection?
  - id: CancelRun
    intent: Cancel a project run
    question: How do I cancel a running project run?
  - id: GetRunStatus
    intent: Get the status of a project run
    question: Has a particular project run finished?
  - id: BatchUpdateComputeProfile
    intent: Change kernel image or size on several projects
    question: How do I change the kernel image on many projects at once?
  - id: EditProjectSharingGroups
    intent: Share a project with groups
    question: How do I share a project with a group of users?
  phrasing_ops: 16
  slug: hex-projects-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Semantic (projects|models) API from Hex — 2 operation(s) for semantic (projects|models).
  name: Hex Semantic (projects|models) API
  phrasing_intents:
  - id: IngestSemanticProject
    intent: Ingest a semantic project from a zip
    question: How do I load a semantic project into Hex from a zip file?
  - id: UpdateSemanticProject
    intent: Add or remove status on a semantic project
    question: How do I endorse a dataset or view in a semantic project?
  phrasing_ops: 2
  slug: hex-semantic-projects-models-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Threads API from Hex — 4 operation(s) for threads.
  name: Hex Threads API
  phrasing_intents:
  - id: CreateThread
    intent: Start an agent thread with a prompt
    question: How do I get the Hex agent to analyze my data and answer a prompt?
  - id: ListThreads
    intent: List agent threads in the workspace
    question: Which agent threads have been created in my Hex workspace?
  - id: GetThread
    intent: Get an agent thread's response
    question: What did the agent return in a finished thread?
  - id: GetThreadMessages
    intent: List the messages in an agent thread
    question: How do I read the full conversation history of an agent thread?
  - id: ContinueThread
    intent: Continue an agent thread with a follow-up prompt
    question: Can I ask the agent a follow-up question on a thread that's already running?
  phrasing_ops: 5
  slug: hex-threads-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Users API from Hex — 3 operation(s) for users.
  name: Hex Users API
  phrasing_intents:
  - id: Me
    intent: Get the current logged-in user
    question: Who am I logged in as in Hex?
  - id: ListUsers
    intent: List users in the workspace
    question: Which users are in my Hex workspace?
  - id: DeactivateUser
    intent: Deactivate a user
    question: How do I deactivate a user who left the company?
  phrasing_ops: 3
  slug: hex-users-api
- baseURL: https://app.hex.tech/api/v1
  baseurl_source: declared
  description: The Suggestions API from Hex — 4 operation(s) for suggestions.
  name: Hex Suggestions API
  phrasing_intents:
  - id: GetSuggestion
    intent: Get a context suggestion
    question: What evidence sources and proposed changes does a context suggestion include?
  - id: UpdateSuggestion
    intent: Accept or dismiss a context suggestion
    question: How do I accept a context suggestion?
  - id: ListSuggestions
    intent: List context suggestions
    question: Which context suggestions exist in my workspace?
  - id: UpdateSuggestionChange
    intent: Accept or dismiss a proposed change
    question: How do I accept a single proposed change inside a suggestion?
  - id: TriggerSuggestionReview
    intent: Run a background review on a suggestion
    question: How do I kick off a background review for a suggestion?
  phrasing_ops: 5
  slug: hex-suggestions-api
artifact_total: 68
collections:
- collection_type: open
  name: Hex Cells API
  slug: open-hex-cells-api
- collection_type: open
  name: Hex Cells Collections API
  slug: open-hex-collections-api
- collection_type: open
  name: Hex Cells Context API
  slug: open-hex-context-api
- collection_type: open
  name: Hex Cells Data Connections API
  slug: open-hex-data-connections-api
- collection_type: open
  name: Hex Cells Embedding API
  slug: open-hex-embedding-api
- collection_type: open
  name: Hex Cells Groups API
  slug: open-hex-groups-api
- collection_type: open
  name: Hex Cells Guides API
  slug: open-hex-guides-api
- collection_type: open
  name: Hex Cells Projects API
  slug: open-hex-projects-api
- collection_type: open
  name: Hex Cells Semantic (projects|models) API
  slug: open-hex-semantic-projects-models-api
- collection_type: open
  name: Hex Cells Threads API
  slug: open-hex-threads-api
- collection_type: open
  name: Hex Cells Users API
  slug: open-hex-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/hex/finops/hex-finops.yml
  title: ''
  type: FinOps
  url: finops/hex-finops.yml
- group: design
  href: https://artifacts.apis.io/hex/rules/hex-rules.yml
  title: ''
  type: Spectral
  url: rules/hex-rules.yml
- group: design
  href: https://artifacts.apis.io/hex/json-ld/hex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hex-context.jsonld
- group: design
  href: https://artifacts.apis.io/hex/vocabulary/hex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hex-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hex/llms/hex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hex-llms.txt
- group: build
  href: https://artifacts.apis.io/hex/mcp/hex-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hex-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/hex/hosts/hex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hex-hosts.yml
- group: build
  href: https://artifacts.apis.io/hex/integrations/hex-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hex-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hex/vendors/hex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hex-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/hex/plans/hex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hex-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hex/capabilities/hex-capability-edges.yml
  title: Hex Business Capability Map
  type: CapabilityMap
  url: capabilities/hex-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.hex.tech/
- group: other
  href: https://artifacts.apis.io/hex/overlays/hex-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hex-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hex/agentic-access/hex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hex-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.hex.tech/docs
- group: docs
  title: ''
  type: Documentation
  url: https://learn.hex.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://learn.hex.tech/docs/api-integrations/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.hex.tech/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://hex.tech/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://hex.tech/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.hex.tech/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://learn.hex.tech/docs/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://learn.hex.tech/docs/trust/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hex-inc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hex.tech/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.hex.tech/changelog
- group: build
  href: https://artifacts.apis.io/hex/packages/hex-packages.yml
  title: ''
  type: Packages
  url: packages/hex-packages.yml
- group: build
  href: https://artifacts.apis.io/hex/packages/hex-packages.yml
  title: ''
  type: SDKs
  url: packages/hex-packages.yml
- group: build
  href: https://artifacts.apis.io/hex/cli/hex-cli.yml
  title: ''
  type: CLI
  url: cli/hex-cli.yml
- group: agent
  href: https://artifacts.apis.io/hex/mcp/hex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hex/well-known/hex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hex/well-known/hex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hex-security.txt
- group: auth
  href: https://artifacts.apis.io/hex/authentication/hex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hex-authentication.yml
- group: design
  href: https://artifacts.apis.io/hex/conventions/hex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hex-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hex/changelog/hex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hex-changelog.yml
- group: design
  href: https://artifacts.apis.io/hex/lifecycle/hex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hex/conformance/hex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hex-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hex/security/hex-trust-center.yml
  title: ''
  type: Compliance
  url: security/hex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hex/security/hex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hex/security/hex-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hex/security/hex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hex/security/hex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hex-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hex/data-model/hex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hex-data-model.yml
- group: design
  href: https://artifacts.apis.io/hex/errors/hex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hex-problem-types.yml
- group: other
  href: https://artifacts.apis.io/hex/privacy/hex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hex/compliance/hex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hex-compliance.yml
created: '2026-07-17'
description: Hex is an AI-powered analytics platform that combines agentic notebooks, interactive data apps, and conversational self-serve analytics so teams can go from ad-hoc exploration to published, governed data apps. The Hex External API (bearer-token authenticated, base https://app.hex.tech/api/v1) lets you programmatically run and schedule projects, manage projects, collections, groups, cells, and data connections, ingest semantic models, drive AI agent Threads (create, continue, read messages), export projects, and administer workspace users. Hex also ships a first-party CLI, a hosted remote MCP server, Airflow and Dagster integrations, and published Claude Agent Skills. Surfaced as an a16z portfolio company and enriched with its real public developer surface.
finops:
- has_sources: true
  method: derived
  name: Hex Finops
  primary_unit: editor
  service_category: ''
  slug: hex-finops
  template: false
image: https://cdn.sanity.io/images/e92memrj/production/57eeccd836f0d6188862a55186ab48521fe1034b-1200x630.png
json_schemas:
- name: AccessLevelEnum
  property_count: 0
  slug: hex-access-level-enum
- name: CollectionApiResource
  property_count: 5
  slug: hex-collection-api-resource
- name: CollectionApiResourceSharing
  property_count: 3
  slug: hex-collection-api-resource-sharing
- name: CreateConnectionDetails
  property_count: 0
  slug: hex-create-connection-details
- name: CreateGroupResponse
  property_count: 3
  slug: hex-create-group-response
- name: DataConnectionBasic
  property_count: 5
  slug: hex-data-connection-basic
- name: DataConnection
  property_count: 13
  slug: hex-data-connection
- name: DataConnectionWithSensitiveFieldsApiResource
  property_count: 13
  slug: hex-data-connection-with-sensitive-fields-api-resource
- name: EditConnectionDetails
  property_count: 0
  slug: hex-edit-connection-details
- name: EmbeddingRequest
  property_count: 6
  slug: hex-embedding-request
- name: EmbeddingResponse
  property_count: 1
  slug: hex-embedding-response
- name: GroupApiResource
  property_count: 3
  slug: hex-group-api-resource
- name: GroupMembers
  property_count: 1
  slug: hex-group-members
- name: ListCollectionsResponse
  property_count: 2
  slug: hex-list-collections-response
- name: ListGroupsResponse
  property_count: 2
  slug: hex-list-groups-response
- name: Name
  property_count: 0
  slug: hex-name
- name: Pagination
  property_count: 2
  slug: hex-pagination
- name: ProjectQueriedTablesApiResource
  property_count: 3
  slug: hex-project-queried-tables-api-resource
- name: ProjectRunNotificationRecipient
  property_count: 7
  slug: hex-project-run-notification-recipient
- name: ProjectRun
  property_count: 13
  slug: hex-project-run
- name: Project
  property_count: 17
  slug: hex-project
- name: PublishGuidesRequestBody
  property_count: 2
  slug: hex-publish-guides-request-body
- name: PublishGuidesResponsePayload
  property_count: 3
  slug: hex-publish-guides-response-payload
- name: ReviewAgentStatus
  property_count: 0
  slug: hex-review-agent-status
- name: RunProjectRequestBody
  property_count: 7
  slug: hex-run-project-request-body
- name: SchemaRefreshScheduleApiResource
  property_count: 6
  slug: hex-schema-refresh-schedule-api-resource
- name: SemanticProjectsSyncResponsePayload
  property_count: 6
  slug: hex-semantic-projects-sync-response-payload
- name: UpdateSemanticProjectRequest
  property_count: 1
  slug: hex-update-semantic-project-request
- name: UpdateSemanticProjectResponse
  property_count: 1
  slug: hex-update-semantic-project-response
- name: UpsertGuideDraftRequestBody
  property_count: 2
  slug: hex-upsert-guide-draft-request-body
- name: UpsertGuideDraftResponsePayload
  property_count: 3
  slug: hex-upsert-guide-draft-response-payload
jsonld:
- class_count: 75
  name: Hex Context
  property_count: 119
  slug: hex-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.hex.tech over HTTP requiring OAuth; 4 tools listed.
  name: Hex MCP Server
  slug: hex
modified: '2026-07-19'
name: Hex
nav: Providers
network: true
overview: 'Hex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Cells API, Collections API, Context API, and 9 more. Tagged areas include Company, Analytics, Data Science, Notebooks, and Business Intelligence.


  The Hex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hex''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 40 more developer resources.'
plans:
- name: Hex Plans Pricing
  plan_count: 10
  slug: hex-plans-pricing
- name: Hex Price Estimates
  plan_count: 0
  slug: hex-price-estimates
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Hex API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 10
  slug: hex-rules
score:
  band: exemplar
  composite: 72.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 66.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.99
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 35.6
    contract_quality: 77.7
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 72.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/hex/hex-2026-07-25T221110.png
security:
- kind: authentication
  name: Hex Authentication
  slug: hex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hex Domain Security
  slug: hex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hex Vulnerability Disclosure
  slug: hex-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Hex Trust Center
  slug: hex-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 3
skills:
- name: ask-the-hex-agent-via-a-thread
  slug: hex-ask-agent-thread
  url: https://artifacts.apis.io/hex/skills/hex-ask-agent-thread.md
- name: manage-hex-project-sharing
  slug: hex-manage-project-sharing
  url: https://artifacts.apis.io/hex/skills/hex-manage-project-sharing.md
- name: run-a-hex-project-and-collect-results
  slug: hex-run-project
  url: https://artifacts.apis.io/hex/skills/hex-run-project.md
slug: hex
tags:
- Company
- Analytics
- Data Science
- Notebooks
- Business Intelligence
- Data Apps
- Artificial Intelligence
- Agents
- Semantic Layer
- Developer Tools
website: https://www.hex.tech/
---
