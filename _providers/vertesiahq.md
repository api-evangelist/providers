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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 240
  human_in_the_loop: 12
  name: Vertesia Agentic Access
  operation_count: 473
  slug: vertesiahq-agentic-access
  summary_line: 473 operations · 240 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Access Control Entry endpoints manage account-, project-, and app-level role assignments for users, groups, and API keys.
  name: Vertesia Access Control Entries API
  slug: vertesiahq-access-control-entries-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Account API from Vertesia — 2 operation(s) for account.
  name: Vertesia Account API
  slug: vertesiahq-account-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Account endpoints manage the current account, account membership, invites, onboarding state, and account-scoped integrations.
  name: Vertesia Accounts API
  slug: vertesiahq-accounts-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Agent runs are long-running conversational workflow executions with stable IDs, message streams, artifacts, child workflow inspection, lifecycle controls, and searchable metadata.
  name: Vertesia Agent Runs API
  slug: vertesiahq-agent-runs-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: API Key endpoints manage project and account API credentials used to authenticate automation and external clients.
  name: Vertesia API Keys API
  slug: vertesiahq-api-keys-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: App endpoints manage app manifests, project installations, installation settings, and installation-scoped tool visibility.
  name: Vertesia Apps API
  slug: vertesiahq-apps-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Audit Trail endpoints expose account and project audit events for administrative review and investigation.
  name: Vertesia Audit Trail API
  slug: vertesiahq-audit-trail-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Bulk Operation endpoints create, update, delete, or retag many content objects in a single request.
  name: Vertesia Bulk Operations API
  slug: vertesiahq-bulk-operations-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Collections organize content objects into searchable groups. Collections can be static or dynamic and can carry ACLs, child collections, and shared-property synchronization rules.
  name: Vertesia Collections API
  slug: vertesiahq-collections-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Command endpoints control project embeddings, Elasticsearch indexing, and operational content maintenance flows such as synchronous migrations.
  name: Vertesia Commands API
  slug: vertesiahq-commands-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Content object types define schema, layout, and metadata structure for content objects.
  name: Vertesia Content Object Types API
  slug: vertesiahq-content-object-types-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Content Query API from Vertesia — 1 operation(s) for content query.
  name: Vertesia Content Query API
  slug: vertesiahq-content-query-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Cost endpoints expose billing analytics, model pricing, and run-level metering for project and account usage.
  name: Vertesia Costs API
  slug: vertesiahq-costs-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Data endpoints manage versioned project data stores, SQL schema evolution, imports, snapshots, queries, and dashboards.
  name: Vertesia Data API
  slug: vertesiahq-data-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Delegation Grants API from Vertesia — 4 operation(s) for delegation grants.
  name: Vertesia Delegation Grants API
  slug: vertesiahq-delegation-grants-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Email API from Vertesia — 4 operation(s) for email.
  name: Vertesia Email API
  slug: vertesiahq-email-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Environments configure model providers, endpoints, credentials, enabled models, and provider-specific execution settings. Use these endpoints to list, create, update, inspect, and operate model enviro
  name: Vertesia Environments API
  slug: vertesiahq-environments-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Event Ingest Channels API from Vertesia — 2 operation(s) for event ingest channels.
  name: Vertesia Event Ingest Channels API
  slug: vertesiahq-event-ingest-channels-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Event Subscriptions API from Vertesia — 2 operation(s) for event subscriptions.
  name: Vertesia Event Subscriptions API
  slug: vertesiahq-event-subscriptions-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Events API from Vertesia — 4 operation(s) for events.
  name: Vertesia Events API
  slug: vertesiahq-events-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: File endpoints manage project-scoped object storage, including signed upload and download URLs, metadata updates, copies, and deletes.
  name: Vertesia Files API
  slug: vertesiahq-files-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Inference Profiles API from Vertesia — 3 operation(s) for inference profiles.
  name: Vertesia Inference Profiles API
  slug: vertesiahq-inference-profiles-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The `/runs` endpoints manage interaction execution records. Every interaction execution, whether synchronous, asynchronous, conversation-based, streamed, or batch, creates a run that tracks its input,
  name: Vertesia Interaction Runs API
  slug: vertesiahq-interaction-runs-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Interactions define executable GenAI tasks. Use these endpoints to create drafts, inspect and update definitions, publish immutable versions, fork interactions, resolve executable environment and mode
  name: Vertesia Interactions API
  slug: vertesiahq-interactions-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The OAuth API from Vertesia — 2 operation(s) for oauth.
  name: Vertesia OAuth API
  slug: vertesiahq-oauth-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: OAuth Client endpoints manage clients registered against the built-in OAuth server.
  name: Vertesia OAuth Clients API
  slug: vertesiahq-oauth-clients-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: OAuth Grant endpoints list granted OAuth access, inspect grant details, and revoke one or more OAuth grants.
  name: Vertesia OAuth Grants API
  slug: vertesiahq-oauth-grants-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: OAuth Provider endpoints manage project-scoped OAuth providers and the associated authorization flows and token lifecycle.
  name: Vertesia OAuth Providers API
  slug: vertesiahq-oauth-providers-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Content objects represent documents, files, images, and extracted data stored in Vertesia Content. Use these endpoints to search and retrieve content records for downstream processing and retrieval wo
  name: Vertesia Objects API
  slug: vertesiahq-objects-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The OIDC Federation API from Vertesia — 2 operation(s) for oidc federation.
  name: Vertesia OIDC Federation API
  slug: vertesiahq-oidc-federation-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Pending Asks API from Vertesia — 3 operation(s) for pending asks.
  name: Vertesia Pending Asks API
  slug: vertesiahq-pending-asks-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Process endpoints manage versioned process definitions, revisions, publishing, rollback, and isolated process test suites and test runs.
  name: Vertesia Processes API
  slug: vertesiahq-processes-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Project endpoints manage project records, configuration, integrations, enabled plugins, and project-scoped app assets.
  name: Vertesia Projects API
  slug: vertesiahq-projects-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Prompts are reusable template segments used by interactions. Use these endpoints to create draft prompts, update prompt content and schemas, inspect published versions, find interactions that use a pr
  name: Vertesia Prompt Templates API
  slug: vertesiahq-prompt-templates-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Quota API from Vertesia — 2 operation(s) for quota.
  name: Vertesia Quota API
  slug: vertesiahq-quota-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Remote MCP Connection endpoints manage OAuth discovery, authorization, connection status, and token access for third-party MCP tool collections installed through apps.
  name: Vertesia Remote MCP Connections API
  slug: vertesiahq-remote-mcp-connections-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Rendering endpoints convert markdown content or stored objects into rendered artifacts such as PDF and DOCX files through asynchronous workflows.
  name: Vertesia Rendering API
  slug: vertesiahq-rendering-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Role endpoints expose the built-in Vertesia role catalog and the permissions granted by each role.
  name: Vertesia Roles API
  slug: vertesiahq-roles-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Secrets API from Vertesia — 3 operation(s) for secrets.
  name: Vertesia Secrets API
  slug: vertesiahq-secrets-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Task endpoints manage durable human tasks used by process runs and agent asks.
  name: Vertesia Tasks API
  slug: vertesiahq-tasks-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Security Token Service endpoints issue short-lived project, user, environment, service-account, and agent tokens.
  name: Vertesia Token Service API
  slug: vertesiahq-token-service-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Tools API from Vertesia — 3 operation(s) for tools.
  name: Vertesia Tools API
  slug: vertesiahq-tools-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: User Group endpoints manage account-level groups and their membership for access control and app visibility.
  name: Vertesia User Groups API
  slug: vertesiahq-user-groups-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: User endpoints retrieve, update, and delete account members within the current account context.
  name: Vertesia Users API
  slug: vertesiahq-users-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Views API from Vertesia — 4 operation(s) for views.
  name: Vertesia Views API
  slug: vertesiahq-views-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Workflow definitions describe reusable DSL workflows and their activity graph.
  name: Vertesia Workflow Definitions API
  slug: vertesiahq-workflow-definitions-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Workflow rules bind named endpoints and execution defaults to workflow definitions so they can be triggered consistently.
  name: Vertesia Workflow Rules API
  slug: vertesiahq-workflow-rules-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Workflow run endpoints start workflows, inspect execution state, stream updates, and apply runtime actions such as signaling or cancellation.
  name: Vertesia Workflow Runs API
  slug: vertesiahq-workflow-runs-api
artifact_total: 126
asyncapis:
- description: ''
  name: Vertesiahq Webhooks
  slug: vertesiahq-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vertesiahq/capabilities/vertesiahq-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/vertesiahq-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/vertesiahq/well-known/vertesiahq-vertesia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vertesiahq-vertesia-security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://vertesiahq.com/getting-started
- group: agent
  href: https://artifacts.apis.io/vertesiahq/agentic-access/vertesiahq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vertesiahq-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/rules/vertesiahq-rules.yml
  title: ''
  type: Spectral
  url: rules/vertesiahq-rules.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/json-ld/vertesiahq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vertesiahq-context.jsonld
- group: design
  href: https://artifacts.apis.io/vertesiahq/vocabulary/vertesiahq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vertesiahq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vertesiahq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/asyncapi/vertesiahq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vertesiahq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/data-model/vertesiahq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vertesiahq-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vertesiahq/changelog/vertesiahq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vertesiahq-changelog.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/conventions/vertesiahq-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vertesiahq-conventions.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/conventions/vertesiahq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vertesiahq-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vertesiahq.com/security
- group: design
  href: https://artifacts.apis.io/vertesiahq/errors/vertesiahq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vertesiahq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/conformance/vertesiahq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vertesiahq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vertesiahq/llms/vertesiahq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertesiahq-llms.txt
- group: agent
  href: https://artifacts.apis.io/vertesiahq/well-known/vertesiahq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vertesiahq-well-known.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/hosts/vertesiahq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vertesiahq-hosts.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/vendors/vertesiahq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vertesiahq-vendors.yml
- group: build
  href: https://artifacts.apis.io/vertesiahq/packages/vertesiahq-packages.yml
  title: ''
  type: SDKs
  url: packages/vertesiahq-packages.yml
- group: build
  href: https://artifacts.apis.io/vertesiahq/packages/vertesiahq-packages.yml
  title: ''
  type: Packages
  url: packages/vertesiahq-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vertesiahq.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.vertesiahq.com/
- group: operate
  title: ''
  type: StatusPage
  url: http://vertesia.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://vertesiahq.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vertesiahq.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://vertesiahq.com/about/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vertesia
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.vertesiahq.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://vertesiahq.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vertesiahq.com/
- group: auth
  href: https://artifacts.apis.io/vertesiahq/scopes/vertesiahq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vertesiahq-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vertesiahq/authentication/vertesiahq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vertesiahq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vertesiahq/security/vertesiahq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vertesiahq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vertesiahq/security/vertesiahq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertesiahq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vertesiahq.com/
- group: commercial
  href: https://artifacts.apis.io/vertesiahq/terms/vertesiahq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vertesiahq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/privacy/vertesiahq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vertesiahq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/compliance/vertesiahq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vertesiahq-compliance.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/eligibility/vertesiahq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vertesiahq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vertesiahq/ai-preferences/vertesiahq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vertesiahq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vertesiahq/data-license/vertesiahq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vertesiahq-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vertesia/composableai
created: '2026-10-21'
description: Vertesia provides a comprehensive platform for managing and optimizing digital experiences, offering tools for content delivery, performance monitoring, and user engagement analytics. The company focuses on helping enterprises streamline their online presence, improve load times, and gain actionable insights through real-time data. Vertesia’s solutions are built on a scalable architecture that supports high traffic volumes and integrates with existing tech stacks, enabling businesses to deliver seamless experiences across web and mobile channels. With a commitment to security, compliance, and continuous innovation, Vertesia empowers organizations to stay ahead in the competitive digital landscape.
image: https://vertesiahq.com/hubfs/Vertesia-Featured-Image.jpg
json_schemas:
- name: AccessControlEntryArray
  property_count: 0
  slug: vertesiahq-access-control-entry-array
- name: AccessControlEntry
  property_count: 13
  slug: vertesiahq-access-control-entry
- name: AccountApiKeyArray
  property_count: 0
  slug: vertesiahq-account-api-key-array
- name: AccountApiKey
  property_count: 13
  slug: vertesiahq-account-api-key
- name: AccountApiKeyWithValue
  property_count: 14
  slug: vertesiahq-account-api-key-with-value
- name: AccountProjectsResponse
  property_count: 1
  slug: vertesiahq-account-projects-response
- name: Account
  property_count: 15
  slug: vertesiahq-account
- name: ACECreatePayload
  property_count: 10
  slug: vertesiahq-acecreate-payload
- name: ACEUpdatePayload
  property_count: 10
  slug: vertesiahq-aceupdate-payload
- name: AgentRun
  property_count: 55
  slug: vertesiahq-agent-run
- name: ApiKey
  property_count: 18
  slug: vertesiahq-api-key
- name: ApiKeyWithValue
  property_count: 19
  slug: vertesiahq-api-key-with-value
- name: AppManifestData
  property_count: 24
  slug: vertesiahq-app-manifest-data
- name: AppManifest
  property_count: 29
  slug: vertesiahq-app-manifest
- name: AuditAdoptionQuery
  property_count: 4
  slug: vertesiahq-audit-adoption-query
- name: AuditAdoptionResponse
  property_count: 15
  slug: vertesiahq-audit-adoption-response
- name: AuditAggregationQuery
  property_count: 7
  slug: vertesiahq-audit-aggregation-query
- name: AuditTrailResponse
  property_count: 4
  slug: vertesiahq-audit-trail-response
- name: AuditUsageQuery
  property_count: 4
  slug: vertesiahq-audit-usage-query
- name: AuditUsageResponse
  property_count: 4
  slug: vertesiahq-audit-usage-response
- name: AuthTokenResponse
  property_count: 1
  slug: vertesiahq-auth-token-response
- name: BulkOperationPayload
  property_count: 3
  slug: vertesiahq-bulk-operation-payload
- name: BulkOperationResponse
  property_count: 0
  slug: vertesiahq-bulk-operation-response
- name: Collection
  property_count: 24
  slug: vertesiahq-collection
- name: ComplexCollectionSearchQuery
  property_count: 9
  slug: vertesiahq-complex-collection-search-query
- name: ComplexSearchPayload
  property_count: 10
  slug: vertesiahq-complex-search-payload
- name: ContentObjectTypeCatalogEntryArray
  property_count: 0
  slug: vertesiahq-content-object-type-catalog-entry-array
- name: ContentObjectTypeCatalogEntry
  property_count: 17
  slug: vertesiahq-content-object-type-catalog-entry
- name: ContentObjectType
  property_count: 16
  slug: vertesiahq-content-object-type
- name: ContentQueryPayload
  property_count: 4
  slug: vertesiahq-content-query-payload
- name: ContentQueryResult
  property_count: 8
  slug: vertesiahq-content-query-result
- name: CostAnalyticsQuery
  property_count: 20
  slug: vertesiahq-cost-analytics-query
- name: CostAnalyticsResponse
  property_count: 7
  slug: vertesiahq-cost-analytics-response
- name: CostExportCsvResponse
  property_count: 0
  slug: vertesiahq-cost-export-csv-response
- name: CostRunPriceQuery
  property_count: 11
  slug: vertesiahq-cost-run-price-query
- name: CostRunPriceResponse
  property_count: 7
  slug: vertesiahq-cost-run-price-response
- name: CreateAccountApiKeyPayload
  property_count: 2
  slug: vertesiahq-create-account-api-key-payload
- name: CreateApiKeyPayload
  property_count: 8
  slug: vertesiahq-create-api-key-payload
- name: CreateCollectionPayload
  property_count: 16
  slug: vertesiahq-create-collection-payload
- name: CreateContentObjectTypePayload
  property_count: 10
  slug: vertesiahq-create-content-object-type-payload
- name: CreateDelegationGrantPayload
  property_count: 5
  slug: vertesiahq-create-delegation-grant-payload
- name: Dashboard
  property_count: 26
  slug: vertesiahq-dashboard
- name: DelegationGrantArray
  property_count: 0
  slug: vertesiahq-delegation-grant-array
- name: DelegationGrant
  property_count: 11
  slug: vertesiahq-delegation-grant
- name: DeleteByIdResult
  property_count: 1
  slug: vertesiahq-delete-by-id-result
- name: DeleteCountResult
  property_count: 2
  slug: vertesiahq-delete-count-result
- name: DeleteOperationResult
  property_count: 2
  slug: vertesiahq-delete-operation-result
- name: EmailRouteResponse
  property_count: 9
  slug: vertesiahq-email-route-response
- name: ExecutionEnvironment
  property_count: 17
  slug: vertesiahq-execution-environment
- name: ForwardEmailRequest
  property_count: 3
  slug: vertesiahq-forward-email-request
- name: ForwardEmailResponse
  property_count: 4
  slug: vertesiahq-forward-email-response
- name: IndexingStatusResponse
  property_count: 9
  slug: vertesiahq-indexing-status-response
- name: InviteUserRequestPayload
  property_count: 2
  slug: vertesiahq-invite-user-request-payload
- name: ModelPriceComparisonResponse
  property_count: 3
  slug: vertesiahq-model-price-comparison-response
- name: ObjectSearchResponse
  property_count: 3
  slug: vertesiahq-object-search-response
- name: OnboardingProgress
  property_count: 4
  slug: vertesiahq-onboarding-progress
- name: SendEmailRequest
  property_count: 9
  slug: vertesiahq-send-email-request
- name: SendEmailResponse
  property_count: 5
  slug: vertesiahq-send-email-response
- name: StripeBillingStatusResponse
  property_count: 0
  slug: vertesiahq-stripe-billing-status-response
- name: UpdateAccountApiKeyPayload
  property_count: 2
  slug: vertesiahq-update-account-api-key-payload
- name: UpdateAccountPayload
  property_count: 4
  slug: vertesiahq-update-account-payload
- name: UpdateApiKeyPayload
  property_count: 7
  slug: vertesiahq-update-api-key-payload
- name: UpdateAppPayload
  property_count: 25
  slug: vertesiahq-update-app-payload
- name: UpdateCollectionPayload
  property_count: 16
  slug: vertesiahq-update-collection-payload
- name: UpdateContentObjectTypePayload
  property_count: 11
  slug: vertesiahq-update-content-object-type-payload
- name: UpdateEmailRouteRequest
  property_count: 4
  slug: vertesiahq-update-email-route-request
jsonld:
- class_count: 120
  name: Vertesiahq Context
  property_count: 424
  slug: vertesiahq-context
layout: provider
modified: '2026-10-21'
name: Vertesia
nav: Providers
network: true
overview: 'Vertesia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Access Control Entries API, Account API, Accounts API, and 45 more. Tagged areas include Company, Digital Experience, Performance Monitoring, Analytics, and Content Delivery.


  The Vertesia catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vertesia''s developer surface includes getting-started guide, changelog, support, engineering blog, documentation, authentication, and 38 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Vertesia API Rules
  rule_count: 73
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 14
  slug: vertesiahq-rules
scopes:
- name: Vertesia Scopes
  scope_count: 33
  slug: vertesiahq-scopes
  summary_line: 33 scopes · authorizationCode
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.62
      facet: regulatory
      mean: 15.1
      score: 39.2
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 57.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.34
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 50.0
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/vertesiahq/vertesiahq-2026-11-03T145730.png
security:
- kind: authentication
  name: Vertesia Authentication
  slug: vertesiahq-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Vertesia Domain Security
  slug: vertesiahq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vertesia Trust Center
  slug: vertesiahq-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: vertesiahq-create-and-publish-interaction
  slug: vertesiahq-create-and-publish-interaction
- name: vertesiahq-event-delivery-management
  slug: vertesiahq-event-delivery-management
- name: vertesiahq-upload-and-set-text
  slug: vertesiahq-upload-and-set-text
- name: vertesiahq-view-account-details
  slug: vertesiahq-view-account-details
slug: vertesiahq
tags:
- Company
- Digital Experience
- Performance Monitoring
- Analytics
- Content Delivery
website: https://vertesiahq.com/
---
