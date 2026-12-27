---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 161
  human_in_the_loop: 4
  name: Bytebase Agentic Access
  operation_count: 279
  slug: bytebase-agentic-access
  summary_line: 279 operations · 161 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: Primary REST API for Bytebase.
  name: Bytebase Main API
  slug: bytebase-main-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: AccessGrantService manages temporary access grants within projects.
  name: Bytebase Access Grant Service API
  slug: bytebase-accessgrantservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: ActuatorService manages system health and operational information.
  name: Bytebase Actuator Service API
  slug: bytebase-actuatorservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: AIService provides AI chat capabilities for the page agent.
  name: Bytebase AI Service API
  slug: bytebase-aiservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: AuditLogService manages audit logs for system activities and API calls.
  name: Bytebase Audit Log Service API
  slug: bytebase-auditlogservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: CelService manages CEL (Common Expression Language) parsing and formatting operations.
  name: Bytebase Cel Service API
  slug: bytebase-celservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: ChangelogService manages database migration history.
  name: Bytebase Changelog Service API
  slug: bytebase-changelogservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: DatabaseCatalogService manages database schema metadata and classification.
  name: Bytebase Database Catalog Service API
  slug: bytebase-databasecatalogservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: DatabaseGroupService manages database groups for organizing databases by criteria.
  name: Bytebase Database Group Service API
  slug: bytebase-databasegroupservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: DatabaseService manages databases and their schemas.
  name: Bytebase Database Service API
  slug: bytebase-databaseservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: GroupService manages user groups for organizing users and permissions.
  name: Bytebase Group Service API
  slug: bytebase-groupservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: IdentityProviderService manages external identity providers for SSO authentication.
  name: Bytebase Identity Provider Service API
  slug: bytebase-identityproviderservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: InstanceRoleService manages database roles within instances.
  name: Bytebase Instance Role Service API
  slug: bytebase-instanceroleservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: InstanceService manages database instances and their connections.
  name: Bytebase Instance Service API
  slug: bytebase-instanceservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: IssueService manages issues for tracking database changes and tasks.
  name: Bytebase Issue Service API
  slug: bytebase-issueservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: OrgPolicyService manages organizational policies at various resource levels.
  name: Bytebase Org Policy Service API
  slug: bytebase-orgpolicyservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: PlanService manages deployment plans for database changes.
  name: Bytebase Plan Service API
  slug: bytebase-planservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: ProjectService manages projects that group databases and changes.
  name: Bytebase Project Service API
  slug: bytebase-projectservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: QueryHistoryService manages query history records of SQL Editor queries and exports.
  name: Bytebase Query History Service API
  slug: bytebase-queryhistoryservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: ReleaseService manages releases for coordinating deployments.
  name: Bytebase Release Service API
  slug: bytebase-releaseservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: ReviewConfigService manages approval flow configurations.
  name: Bytebase Review Config Service API
  slug: bytebase-reviewconfigservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: RevisionService manages schema revision history.
  name: Bytebase Revision Service API
  slug: bytebase-revisionservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: RoleService manages workspace roles and permissions.
  name: Bytebase Role Service API
  slug: bytebase-roleservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: RolloutService manages the execution of deployment plans.
  name: Bytebase Rollout Service API
  slug: bytebase-rolloutservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: 'SavedQueryService manages saved queries in the SQL Editor. A saved query is private to its creator until shared. Permissions come from three places: - The creator owns the saved query and holds every '
  name: Bytebase Saved Query Service API
  slug: bytebase-savedqueryservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: ServiceAccountService manages service accounts for API integrations.
  name: Bytebase Service Account Service API
  slug: bytebase-serviceaccountservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: SettingService manages workspace-level settings and configurations.
  name: Bytebase Setting Service API
  slug: bytebase-settingservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: SheetService manages SQL scripts and saved queries.
  name: Bytebase Sheet Service API
  slug: bytebase-sheetservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: SQLService executes SQL queries and manages query operations.
  name: Bytebase SQL Service API
  slug: bytebase-sqlservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: SubscriptionService manages enterprise subscriptions and licensing.
  name: Bytebase Subscription Service API
  slug: bytebase-subscriptionservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: UserService manages user accounts and authentication.
  name: Bytebase User Service API
  slug: bytebase-userservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: WorkloadIdentityService manages workload identities for external CI/CD integrations.
  name: Bytebase Workload Identity Service API
  slug: bytebase-workloadidentityservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: WorkspaceService manages workspace-level operations and profile.
  name: Bytebase Workspace Service API
  slug: bytebase-workspaceservice-api
- baseURL: https://demo.bytebase.com/v1
  baseurl_source: declared
  description: AuthService handles user authentication operations.
  name: Bytebase Auth Service API
  slug: bytebase-auth-service-api
artifact_total: 184
asyncapis:
- description: ''
  name: Bytebase Webhooks
  slug: bytebase-webhooks
collections:
- collection_type: open
  name: Bytebase Auth API
  slug: open-bytebase-auth-api
- collection_type: open
  name: Bytebase Auth Databases API
  slug: open-bytebase-databases-api
- collection_type: open
  name: Bytebase Auth Groups API
  slug: open-bytebase-groups-api
- collection_type: open
  name: Bytebase Auth Instances API
  slug: open-bytebase-instances-api
- collection_type: open
  name: Bytebase Auth Issues API
  slug: open-bytebase-issues-api
- collection_type: open
  name: Bytebase Auth Plans API
  slug: open-bytebase-plans-api
- collection_type: open
  name: Bytebase Auth Projects API
  slug: open-bytebase-projects-api
- collection_type: open
  name: Bytebase Auth Roles API
  slug: open-bytebase-roles-api
- collection_type: open
  name: Bytebase Auth Rollouts API
  slug: open-bytebase-rollouts-api
- collection_type: open
  name: Bytebase Auth Sheets API
  slug: open-bytebase-sheets-api
- collection_type: open
  name: Bytebase Auth Users API
  slug: open-bytebase-users-api
- collection_type: open
  name: Bytebase Auth Webhooks API
  slug: open-bytebase-webhooks-api
- collection_type: open
  name: Bytebase API
  slug: open-bytebase
common:
- group: build
  href: https://artifacts.apis.io/bytebase/packages/bytebase-packages.yml
  title: ''
  type: SDKs
  url: packages/bytebase-packages.yml
- group: build
  href: https://artifacts.apis.io/bytebase/packages/bytebase-packages.yml
  title: ''
  type: Packages
  url: packages/bytebase-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bytebase.com/
- group: design
  href: https://artifacts.apis.io/bytebase/rules/bytebase-rules.yml
  title: ''
  type: Spectral
  url: rules/bytebase-rules.yml
- group: design
  href: https://artifacts.apis.io/bytebase/json-ld/bytebase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bytebase-context.jsonld
- group: design
  href: https://artifacts.apis.io/bytebase/vocabulary/bytebase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bytebase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bytebase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bytebase/asyncapi/bytebase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bytebase-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bytebase/data-model/bytebase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bytebase-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bytebase/changelog/bytebase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bytebase-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bytebase.com/security/
- group: design
  href: https://artifacts.apis.io/bytebase/errors/bytebase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bytebase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bytebase/conformance/bytebase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bytebase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bytebase/llms/bytebase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bytebase-llms.txt
- group: other
  href: https://artifacts.apis.io/bytebase/a2a/bytebase-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bytebase-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bytebase/well-known/bytebase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bytebase-well-known.yml
- group: other
  href: https://artifacts.apis.io/bytebase/hosts/bytebase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bytebase-hosts.yml
- group: build
  href: https://artifacts.apis.io/bytebase/integrations/bytebase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bytebase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bytebase/vendors/bytebase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bytebase-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bytebase.com/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.bytebase.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bytebase.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bytebase.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bytebase.com/changelog/bytebase-3-25-1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bytebase.com/get-started/self-host/production-setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bytebase.com\
- group: docs
  title: ''
  type: APIReference
  url: https://api.bytebase.com
- group: company
  title: ''
  type: Blog
  url: https://www.bytebase.com/blog/
- group: other
  href: https://artifacts.apis.io/bytebase/capabilities/bytebase-capability-edges.yml
  title: Bytebase Business Capability Map
  type: CapabilityMap
  url: capabilities/bytebase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bytebase/agentic-access/bytebase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bytebase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bytebase/security/bytebase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bytebase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bytebase/security/bytebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bytebase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bytebase/authentication/bytebase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bytebase-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bytebase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bytebase
- group: company
  title: ''
  type: Website
  url: https://www.bytebase.com
- group: commercial
  href: https://artifacts.apis.io/bytebase/plans/bytebase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bytebase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bytebase/rate-limits/bytebase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bytebase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bytebase/finops/bytebase-finops.yml
  title: ''
  type: FinOps
  url: finops/bytebase-finops.yml
- group: other
  href: https://artifacts.apis.io/bytebase/compliance/bytebase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bytebase-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytebase/dbhub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytebase/bytebase
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytebase/oracle
created: '2026-06-21'
description: Bytebase is a production database governance platform that enables teams to manage schema migrations, change reviews, data fixes, and query access across a wide range of database engines including PostgreSQL, MySQL, SQL Server, Oracle, and over twenty others. It provides a GitOps‑style control plane with both Connect/gRPC and RESTful HTTP (via gRPC transcoding) APIs, secured by service‑account bearer tokens. Bytebase is offered as a self‑hosted open‑source solution with optional paid Pro and Enterprise tiers for additional features and support, helping organizations enforce best practices and compliance in their database lifecycle.
finops:
- has_sources: true
  method: generated
  name: Bytebase Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: bytebase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bytebase.png
json_schemas:
- name: AccessGrant
  property_count: 13
  slug: bytebase-bytebase-v1-access-grant
- name: ActuatorInfo
  property_count: 18
  slug: bytebase-bytebase-v1-actuator-info
- name: AIChatRequest
  property_count: 2
  slug: bytebase-bytebase-v1-aichat-request
- name: AIChatResponse
  property_count: 4
  slug: bytebase-bytebase-v1-aichat-response
- name: AuthenticationInfo
  property_count: 3
  slug: bytebase-bytebase-v1-authentication-info
- name: BatchCreateRevisionsResponse
  property_count: 1
  slug: bytebase-bytebase-v1-batch-create-revisions-response
- name: BatchCreateSheetsResponse
  property_count: 1
  slug: bytebase-bytebase-v1-batch-create-sheets-response
- name: BatchDeleteProjectsRequest
  property_count: 2
  slug: bytebase-bytebase-v1-batch-delete-projects-request
- name: BatchDeparseRequest
  property_count: 1
  slug: bytebase-bytebase-v1-batch-deparse-request
- name: BatchDeparseResponse
  property_count: 1
  slug: bytebase-bytebase-v1-batch-deparse-response
- name: BatchGetDatabasesResponse
  property_count: 1
  slug: bytebase-bytebase-v1-batch-get-databases-response
- name: BatchGetGroupsResponse
  property_count: 1
  slug: bytebase-bytebase-v1-batch-get-groups-response
- name: BatchGetUsersResponse
  property_count: 1
  slug: bytebase-bytebase-v1-batch-get-users-response
- name: BatchParseRequest
  property_count: 1
  slug: bytebase-bytebase-v1-batch-parse-request
- name: BatchParseResponse
  property_count: 1
  slug: bytebase-bytebase-v1-batch-parse-response
- name: BatchSyncInstancesRequest
  property_count: 2
  slug: bytebase-bytebase-v1-batch-sync-instances-request
- name: BatchUpdateInstancesRequest
  property_count: 2
  slug: bytebase-bytebase-v1-batch-update-instances-request
- name: CancelPlanCheckRunResponse
  property_count: 0
  slug: bytebase-bytebase-v1-cancel-plan-check-run-response
- name: CancelPurchaseRequest
  property_count: 2
  slug: bytebase-bytebase-v1-cancel-purchase-request
- name: Changelog
  property_count: 7
  slug: bytebase-bytebase-v1-changelog
- name: CheckReleaseResponse
  property_count: 3
  slug: bytebase-bytebase-v1-check-release-response
- name: CreatePurchaseRequest
  property_count: 3
  slug: bytebase-bytebase-v1-create-purchase-request
- name: CreateRevisionRequest
  property_count: 2
  slug: bytebase-bytebase-v1-create-revision-request
- name: CreateSheetRequest
  property_count: 2
  slug: bytebase-bytebase-v1-create-sheet-request
- name: CredentialProof
  property_count: 0
  slug: bytebase-bytebase-v1-credential-proof
- name: DataSource
  property_count: 48
  slug: bytebase-bytebase-v1-data-source
- name: DatabaseCatalog
  property_count: 2
  slug: bytebase-bytebase-v1-database-catalog
- name: DatabaseGroup
  property_count: 4
  slug: bytebase-bytebase-v1-database-group
- name: DatabaseMetadata
  property_count: 7
  slug: bytebase-bytebase-v1-database-metadata
- name: Database
  property_count: 12
  slug: bytebase-bytebase-v1-database
- name: DatabaseSDLSchema
  property_count: 2
  slug: bytebase-bytebase-v1-database-sdlschema
- name: EmailSetting
  property_count: 3
  slug: bytebase-bytebase-v1-email-setting
- name: ExportAuditLogsRequest
  property_count: 6
  slug: bytebase-bytebase-v1-export-audit-logs-request
- name: ExportAuditLogsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-export-audit-logs-response
- name: ExportFormat
  property_count: 0
  slug: bytebase-bytebase-v1-export-format
- name: Group
  property_count: 6
  slug: bytebase-bytebase-v1-group
- name: IamPolicy
  property_count: 2
  slug: bytebase-bytebase-v1-iam-policy
- name: IdentityProvider
  property_count: 5
  slug: bytebase-bytebase-v1-identity-provider
- name: Instance
  property_count: 14
  slug: bytebase-bytebase-v1-instance
- name: IssueComment
  property_count: 10
  slug: bytebase-bytebase-v1-issue-comment
- name: Issue
  property_count: 17
  slug: bytebase-bytebase-v1-issue
- name: ListAccessGrantsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-access-grants-response
- name: ListChangelogsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-changelogs-response
- name: ListDatabaseGroupsResponse
  property_count: 1
  slug: bytebase-bytebase-v1-list-database-groups-response
- name: ListDatabasesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-databases-response
- name: ListGroupsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-groups-response
- name: ListIdentityProvidersResponse
  property_count: 1
  slug: bytebase-bytebase-v1-list-identity-providers-response
- name: ListInstanceRolesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-instance-roles-response
- name: ListIssueCommentsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-issue-comments-response
- name: ListIssuesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-issues-response
- name: ListPlansResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-plans-response
- name: ListPoliciesResponse
  property_count: 1
  slug: bytebase-bytebase-v1-list-policies-response
- name: ListQueryHistoriesRequest
  property_count: 4
  slug: bytebase-bytebase-v1-list-query-histories-request
- name: ListQueryHistoriesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-query-histories-response
- name: ListReleaseCategoriesResponse
  property_count: 1
  slug: bytebase-bytebase-v1-list-release-categories-response
- name: ListReleasesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-releases-response
- name: ListReviewConfigsResponse
  property_count: 1
  slug: bytebase-bytebase-v1-list-review-configs-response
- name: ListRevisionsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-revisions-response
- name: ListRolesResponse
  property_count: 1
  slug: bytebase-bytebase-v1-list-roles-response
- name: ListRolloutsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-rollouts-response
- name: ListSavedQueriesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-saved-queries-response
- name: ListServiceAccountsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-service-accounts-response
- name: ListSettingsResponse
  property_count: 1
  slug: bytebase-bytebase-v1-list-settings-response
- name: ListTaskRunsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-task-runs-response
- name: ListUsersResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-users-response
- name: ListWorkloadIdentitiesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-list-workload-identities-response
- name: ListWorkspacesResponse
  property_count: 1
  slug: bytebase-bytebase-v1-list-workspaces-response
- name: LoginRequest
  property_count: 10
  slug: bytebase-bytebase-v1-login-request
- name: LoginResponse
  property_count: 4
  slug: bytebase-bytebase-v1-login-response
- name: MoveMySavedQueriesResponse
  property_count: 1
  slug: bytebase-bytebase-v1-move-my-saved-queries-response
- name: PaymentInfo
  property_count: 7
  slug: bytebase-bytebase-v1-payment-info
- name: PlanCheckRun
  property_count: 5
  slug: bytebase-bytebase-v1-plan-check-run
- name: Plan
  property_count: 15
  slug: bytebase-bytebase-v1-plan
- name: Policy
  property_count: 5
  slug: bytebase-bytebase-v1-policy
- name: Project
  property_count: 20
  slug: bytebase-bytebase-v1-project
- name: PurchaseResponse
  property_count: 2
  slug: bytebase-bytebase-v1-purchase-response
- name: QueryHistory
  property_count: 8
  slug: bytebase-bytebase-v1-query-history
- name: QueryOption
  property_count: 2
  slug: bytebase-bytebase-v1-query-option
- name: RegenerateRecoveryCodesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-regenerate-recovery-codes-response
- name: Release
  property_count: 8
  slug: bytebase-bytebase-v1-release
- name: RequestPasswordResetRequest
  property_count: 2
  slug: bytebase-bytebase-v1-request-password-reset-request
- name: ReviewConfig
  property_count: 5
  slug: bytebase-bytebase-v1-review-config
- name: ReviewRun
  property_count: 6
  slug: bytebase-bytebase-v1-review-run
- name: Revision
  property_count: 11
  slug: bytebase-bytebase-v1-revision
- name: Role
  property_count: 5
  slug: bytebase-bytebase-v1-role
- name: Rollout
  property_count: 5
  slug: bytebase-bytebase-v1-rollout
- name: RotateDirectorySyncTokenResponse
  property_count: 1
  slug: bytebase-bytebase-v1-rotate-directory-sync-token-response
- name: RunPlanChecksResponse
  property_count: 0
  slug: bytebase-bytebase-v1-run-plan-checks-response
- name: SavedQueryPolicy
  property_count: 2
  slug: bytebase-bytebase-v1-saved-query-policy
- name: SavedQuery
  property_count: 11
  slug: bytebase-bytebase-v1-saved-query
- name: SearchAuditLogsRequest
  property_count: 5
  slug: bytebase-bytebase-v1-search-audit-logs-request
- name: SearchAuditLogsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-search-audit-logs-response
- name: SearchIssuesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-search-issues-response
- name: SearchMyAccessGrantsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-search-my-access-grants-response
- name: SearchProjectsRequest
  property_count: 5
  slug: bytebase-bytebase-v1-search-projects-request
- name: SearchProjectsResponse
  property_count: 2
  slug: bytebase-bytebase-v1-search-projects-response
- name: SearchQueryHistoriesRequest
  property_count: 4
  slug: bytebase-bytebase-v1-search-query-histories-request
- name: SearchQueryHistoriesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-search-query-histories-response
- name: SearchSavedQueriesResponse
  property_count: 2
  slug: bytebase-bytebase-v1-search-saved-queries-response
- name: SearchSavedQueryFoldersResponse
  property_count: 1
  slug: bytebase-bytebase-v1-search-saved-query-folders-response
- name: SendEmailLoginCodeRequest
  property_count: 2
  slug: bytebase-bytebase-v1-send-email-login-code-request
- name: ServiceAccount
  property_count: 6
  slug: bytebase-bytebase-v1-service-account
- name: Setting
  property_count: 2
  slug: bytebase-bytebase-v1-setting
- name: Sheet
  property_count: 3
  slug: bytebase-bytebase-v1-sheet
- name: StartMFAEnrollmentResponse
  property_count: 4
  slug: bytebase-bytebase-v1-start-mfaenrollment-response
- name: Subscription
  property_count: 9
  slug: bytebase-bytebase-v1-subscription
- name: SwitchWorkspaceRequest
  property_count: 5
  slug: bytebase-bytebase-v1-switch-workspace-request
- name: SyncInstanceRequest
  property_count: 2
  slug: bytebase-bytebase-v1-sync-instance-request
- name: TaskRunLog
  property_count: 2
  slug: bytebase-bytebase-v1-task-run-log
- name: TaskRun
  property_count: 10
  slug: bytebase-bytebase-v1-task-run
- name: TaskRunSession
  property_count: 1
  slug: bytebase-bytebase-v1-task-run-session
- name: TestEmailSettingResponse
  property_count: 2
  slug: bytebase-bytebase-v1-test-email-setting-response
- name: TestIdentityProviderRequest
  property_count: 1
  slug: bytebase-bytebase-v1-test-identity-provider-request
- name: TestIdentityProviderResponse
  property_count: 2
  slug: bytebase-bytebase-v1-test-identity-provider-response
- name: UpdateDatabaseRequest
  property_count: 2
  slug: bytebase-bytebase-v1-update-database-request
- name: UpdateInstanceRequest
  property_count: 3
  slug: bytebase-bytebase-v1-update-instance-request
- name: UpdatePurchaseRequest
  property_count: 4
  slug: bytebase-bytebase-v1-update-purchase-request
- name: User
  property_count: 10
  slug: bytebase-bytebase-v1-user
- name: VCSUser
  property_count: 4
  slug: bytebase-bytebase-v1-vcsuser
- name: Webhook
  property_count: 7
  slug: bytebase-bytebase-v1-webhook
- name: WorkloadIdentity
  property_count: 6
  slug: bytebase-bytebase-v1-workload-identity
- name: Workspace
  property_count: 3
  slug: bytebase-bytebase-v1-workspace
- name: google.protobuf.Empty
  property_count: 0
  slug: bytebase-google-protobuf-empty
jsonld:
- class_count: 120
  name: Bytebase Context
  property_count: 288
  slug: bytebase-context
layout: provider
modified: '2026-10-06'
name: Bytebase
nav: Providers
network: true
overview: 'Bytebase publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Access Grant Service API, Actuator Service API, AI Service API, and 31 more. Tagged areas include Database, DevOps, Schema Migration, CI/CD, and DevSecOps.


  The Bytebase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bytebase''s developer surface includes documentation, changelog, pricing, getting-started guide, API reference, engineering blog, authentication, and 36 more developer resources.'
plans:
- name: Bytebase Plans Pricing
  plan_count: 3
  slug: bytebase-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Bytebase Rate Limits
  slug: bytebase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Bytebase API Rules
  rule_count: 46
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 14
  slug: bytebase-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.11
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 44.8
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 97.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bytebase/bytebase-2026-07-25T204142.png
security:
- kind: authentication
  name: Bytebase Authentication
  slug: bytebase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bytebase Domain Security
  slug: bytebase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bytebase Trust Center
  slug: bytebase-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 4
skills:
- name: bytebase-create-issue-with-comment
  slug: bytebase-create-issue-with-comment
  url: https://artifacts.apis.io/bytebase/skills/bytebase-create-issue-with-comment.md
- name: bytebase-login
  slug: bytebase-login
  url: https://artifacts.apis.io/bytebase/skills/bytebase-login.md
- name: bytebase-serviceaccount-create-and-retrieve
  slug: bytebase-serviceaccount-create-and-retrieve
  url: https://artifacts.apis.io/bytebase/skills/bytebase-serviceaccount-create-and-retrieve.md
- name: bytebase-workspace-management
  slug: bytebase-workspace-management
  url: https://artifacts.apis.io/bytebase/skills/bytebase-workspace-management.md
slug: bytebase
tags:
- Database
- DevOps
- Schema Migration
- CI/CD
- DevSecOps
- Developer Tools
website: https://www.bytebase.com
---
