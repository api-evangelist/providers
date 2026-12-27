---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Looker Agentic Access
  operation_count: 29
  slug: looker-agentic-access
  summary_line: 29 operations · 13 acting
api_count: 6
apis:
- description: API for programmatically managing LookML projects, models, and views.
  name: LookML API
  slug: lookml
- description: The Looker Action API enables developers to define custom actions, or destinations, to which Looker can send query results, dashboard results, or user interactions via a webhook-like API.
  name: Looker Action API
  slug: action
- description: The Looker Embed SDK is a JavaScript library for embedding Looker content such as dashboards, Looks, Explores, reports, and extensions into web applications, with support for signed SSO and cookieless
  name: Looker Embed SDK
  slug: embed-sdk
- description: The Looker Extension Framework provides APIs and SDKs for building custom extensions that run inside the Looker UI, with access to the Looker API, Looker components library, and the Embed SDK.
  name: Looker Extension Framework API
  slug: extension-framework
- description: The Looker (Google Cloud core) REST API provides management capabilities for Looker instances running on Google Cloud, including instance lifecycle management, backups, and operations.
  name: Looker (Google Cloud core) API
  slug: google-cloud-core
- baseURL: https://looker.googleapis.com
  baseurl_source: declared
  description: The Projects API from Looker — 14 operation(s) for projects.
  name: Looker Projects API
  phrasing_intents:
  - id: looker.projects.locations.get
    intent: Get a Looker location
    question: What details are available for one Looker location?
  - id: looker.projects.locations.list
    intent: List Looker locations
    question: Which Looker locations are available in my project?
  - id: looker.projects.locations.operations.get
    intent: Get a long-running operation
    question: Has my long-running Looker operation finished?
  - id: looker.projects.locations.operations.delete
    intent: Delete a long-running operation
    question: Can I delete a Looker operation record I no longer care about?
  - id: looker.projects.locations.operations.cancel
    intent: Cancel a long-running operation
    question: Can I cancel a Looker operation that is still running?
  - id: looker.projects.locations.operations.list
    intent: List long-running operations
    question: What long-running operations are in progress for my Looker instance?
  - id: looker.projects.locations.instances.get
    intent: Get a Looker instance
    question: What are the details of one Looker instance?
  - id: looker.projects.locations.instances.delete
    intent: Delete a Looker instance
    question: Can I delete a Looker instance?
  phrasing_ops: 20
  slug: looker-projects-api
artifact_total: 140
collections:
- collection_type: postman
  name: Looker Auth API
  slug: postman-looker-auth-api
- collection_type: postman
  name: Looker Auth Dashboard API
  slug: postman-looker-dashboard-api
- collection_type: postman
  name: Looker Auth Look API
  slug: postman-looker-look-api
- collection_type: postman
  name: Looker Auth Query API
  slug: postman-looker-query-api
- collection_type: postman
  name: Looker Auth User API
  slug: postman-looker-user-api
- collection_type: open
  name: Looker API
  slug: open-looker-api
- collection_type: open
  name: Looker Auth API
  slug: open-looker-auth-api
- collection_type: open
  name: Looker Auth Dashboard API
  slug: open-looker-dashboard-api
- collection_type: open
  name: Looker Auth Look API
  slug: open-looker-look-api
- collection_type: open
  name: Looker Auth Query API
  slug: open-looker-query-api
- collection_type: open
  name: Looker Auth User API
  slug: open-looker-user-api
common:
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/support
- group: design
  href: https://artifacts.apis.io/looker/rules/looker-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/looker-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/looker/rules/looker-rules.yml
  title: ''
  type: Spectral
  url: rules/looker-rules.yml
- group: design
  href: https://artifacts.apis.io/looker/rules/looker-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/looker-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/looker/vocabulary/looker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/looker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/looker/data-model/looker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/looker-data-model.yml
- group: design
  href: https://artifacts.apis.io/looker/conventions/looker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/looker-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloud.google.com/looker/docs/api-3x-deprecation
- group: design
  href: https://artifacts.apis.io/looker/lifecycle/looker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/looker-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/looker/errors/looker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/looker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/looker/conformance/looker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/looker-conformance.yml
- group: build
  href: https://artifacts.apis.io/looker/mcp/looker-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/looker-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/looker/mcp/looker-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/looker-mcp.yml
- group: other
  href: https://artifacts.apis.io/looker/hosts/looker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/looker-hosts.yml
- group: build
  href: https://artifacts.apis.io/looker/integrations/looker-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/looker-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/looker/packages/looker-packages.yml
  title: ''
  type: Packages
  url: packages/looker-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://cloud.google.com/security/products/iam
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/looker/docs/reference/available-apis
- group: auth
  href: https://artifacts.apis.io/looker/scopes/looker-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/looker-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/looker/finops/looker-finops.yml
  title: ''
  type: FinOps
  url: finops/looker-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/
- group: operate
  href: https://artifacts.apis.io/looker/rate-limits/looker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/looker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/looker/plans/looker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/looker-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://looker.com
- group: other
  href: https://artifacts.apis.io/looker/capabilities/looker-capability-edges.yml
  title: Looker Business Capability Map
  type: CapabilityMap
  url: capabilities/looker-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/looker-open-source/actions/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/looker-open-source/actions/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/looker-open-source/actions/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/looker-open-source/actions/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/looker/overview
- group: agent
  href: https://artifacts.apis.io/looker/agentic-access/looker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/looker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/looker/security/looker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/looker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/looker/authentication/looker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/looker-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/looker
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.looker.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/looker-open-source
- group: operate
  title: ''
  type: StatusPage
  url: https://status.looker.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://looker.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://looker.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://docs.cloud.google.com/looker/docs/api-sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/looker-open-source/sdk-codegen/blob/main/CHANGELOG.md
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.cloud.google.com/looker/docs/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/looker/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/looker/docs/api-getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.cloud.google.com/looker/docs/api-auth
- group: learn
  title: ''
  type: Tutorials
  url: https://developers.looker.com/api/tutorials/interactive-api-docs-whats-next/
- group: docs
  href: https://artifacts.apis.io/looker/json-schema/looker-dashboard-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/looker-dashboard-schema.json
- group: design
  href: https://artifacts.apis.io/looker/json-ld/looker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/looker-context.jsonld
- group: other
  href: https://artifacts.apis.io/looker/privacy/looker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/looker-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/looker/terms/looker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/looker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/looker/eligibility/looker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/looker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/looker/ai-preferences/looker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/looker-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/looker/data-license/looker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/looker-data-license.yml
created: '2024-01-01'
description: Looker is a business intelligence and data analytics platform that enables organizations to explore, analyze, and share real-time business analytics.
examples:
- key_count: 4
  name: Looker Access Token Example
  slug: looker-access-token-example
- key_count: 6
  name: Looker Credentials Api3 Example
  slug: looker-credentials-api3-example
- key_count: 5
  name: Looker Credentials Email Example
  slug: looker-credentials-email-example
- key_count: 14
  name: Looker Dashboard Element Example
  slug: looker-dashboard-element-example
- key_count: 28
  name: Looker Dashboard Example
  slug: looker-dashboard-example
- key_count: 13
  name: Looker Dashboard Filter Example
  slug: looker-dashboard-filter-example
- key_count: 7
  name: Looker Dashboard Layout Component Example
  slug: looker-dashboard-layout-component-example
- key_count: 7
  name: Looker Dashboard Layout Example
  slug: looker-dashboard-layout-example
- key_count: 2
  name: Looker Error Response Example
  slug: looker-error-response-example
- key_count: 7
  name: Looker Folder Base Example
  slug: looker-folder-base-example
- key_count: 18
  name: Looker Look Example
  slug: looker-look-example
- key_count: 2
  name: Looker Look Model Example
  slug: looker-look-model-example
- key_count: 6
  name: Looker Model Set Example
  slug: looker-model-set-example
- key_count: 6
  name: Looker Permission Set Example
  slug: looker-permission-set-example
- key_count: 22
  name: Looker Query Example
  slug: looker-query-example
- key_count: 6
  name: Looker Role Example
  slug: looker-role-example
- key_count: 14
  name: Looker Session Example
  slug: looker-session-example
- key_count: 6
  name: Looker Space Base Example
  slug: looker-space-base-example
- key_count: 25
  name: Looker User Example
  slug: looker-user-example
- key_count: 13
  name: Looker Write Dashboard Example
  slug: looker-write-dashboard-example
- key_count: 7
  name: Looker Write Look With Query Example
  slug: looker-write-look-with-query-example
- key_count: 16
  name: Looker Write Query Example
  slug: looker-write-query-example
- key_count: 5
  name: Looker Write User Example
  slug: looker-write-user-example
features:
- description: Enable business users to explore data, build visualizations, and create dashboards without SQL knowledge using LookML models.
  name: Self-Service Analytics
- description: Define reusable data models in LookML that provide a semantic layer between databases and end-user analytics.
  name: Data Modeling with LookML
- description: Embed interactive dashboards, reports, and data explorations directly into web applications using SSO and cookieless authentication.
  name: Embedded Analytics
- description: Schedule and deliver reports and dashboards via email, Slack, S3, or custom action destinations.
  name: Scheduled Reports
- description: Build webhook-based actions to send query results to any external destination or trigger workflows.
  name: Custom Actions
- description: Programmatically manage users, roles, dashboards, queries, and platform settings through the Looker API.
  name: API-Driven Administration
finops:
- has_sources: true
  method: derived
  name: Looker Finops
  primary_unit: 1m input data tokens
  service_category: ''
  slug: looker-finops
  template: false
image: https://looker.com/assets/img/images/logos/looker-logo.png
integrations:
- description: Native optimized connector for querying and analyzing data in Google BigQuery data warehouse.
  name: Google BigQuery
- description: High-performance connector for Snowflake cloud data warehouse with push-down query optimization.
  name: Snowflake
- description: Native connector for querying and visualizing data in Amazon Redshift data warehouse.
  name: Amazon Redshift
- description: Deliver scheduled reports and dashboard snapshots to Slack channels with interactive query capabilities.
  name: Slack
- description: Export query results and dashboard data directly to Google Sheets for collaborative analysis.
  name: Google Sheets
- description: Connect to Salesforce data for CRM analytics and combine with other data sources for unified views.
  name: Salesforce
json_schemas:
- name: AccessToken
  property_count: 4
  slug: looker-access-token
- name: AccessToken
  property_count: 4
  slug: looker-accesstoken
- name: CredentialsApi3
  property_count: 6
  slug: looker-credentials-api3
- name: CredentialsEmail
  property_count: 5
  slug: looker-credentials-email
- name: CredentialsApi3
  property_count: 6
  slug: looker-credentialsapi3
- name: CredentialsEmail
  property_count: 5
  slug: looker-credentialsemail
- name: DashboardElement
  property_count: 14
  slug: looker-dashboard-element
- name: DashboardFilter
  property_count: 13
  slug: looker-dashboard-filter
- name: DashboardLayoutComponent
  property_count: 7
  slug: looker-dashboard-layout-component
- name: DashboardLayout
  property_count: 7
  slug: looker-dashboard-layout
- name: Dashboard
  property_count: 28
  slug: looker-dashboard
- name: DashboardElement
  property_count: 16
  slug: looker-dashboardelement
- name: DashboardFilter
  property_count: 13
  slug: looker-dashboardfilter
- name: DashboardLayout
  property_count: 7
  slug: looker-dashboardlayout
- name: DashboardLayoutComponent
  property_count: 7
  slug: looker-dashboardlayoutcomponent
- name: ErrorResponse
  property_count: 2
  slug: looker-error-response
- name: ErrorResponse
  property_count: 2
  slug: looker-errorresponse
- name: FolderBase
  property_count: 7
  slug: looker-folder-base
- name: FolderBase
  property_count: 7
  slug: looker-folderbase
- name: InstanceBackup
  property_count: 5
  slug: looker-instance-backup
- name: Instance
  property_count: 41
  slug: looker-instance
- name: ListInstanceBackupsResponse
  property_count: 3
  slug: looker-list-instance-backups-response
- name: ListOperationsResponse
  property_count: 3
  slug: looker-list-operations-response
- name: Location
  property_count: 5
  slug: looker-location
- name: LookModel
  property_count: 2
  slug: looker-look-model
- name: Look
  property_count: 18
  slug: looker-look
- name: LookModel
  property_count: 2
  slug: looker-lookmodel
- name: ModelSet
  property_count: 6
  slug: looker-model-set
- name: ModelSet
  property_count: 6
  slug: looker-modelset
- name: Operation
  property_count: 5
  slug: looker-operation
- name: PermissionSet
  property_count: 6
  slug: looker-permission-set
- name: PermissionSet
  property_count: 6
  slug: looker-permissionset
- name: Query
  property_count: 22
  slug: looker-query
- name: Role
  property_count: 6
  slug: looker-role
- name: Session
  property_count: 14
  slug: looker-session
- name: SpaceBase
  property_count: 6
  slug: looker-space-base
- name: SpaceBase
  property_count: 6
  slug: looker-spacebase
- name: User
  property_count: 25
  slug: looker-user
- name: WriteDashboard
  property_count: 13
  slug: looker-write-dashboard
- name: WriteLookWithQuery
  property_count: 7
  slug: looker-write-look-with-query
- name: WriteQuery
  property_count: 16
  slug: looker-write-query
- name: WriteUser
  property_count: 5
  slug: looker-write-user
- name: WriteDashboard
  property_count: 13
  slug: looker-writedashboard
- name: WriteLookWithQuery
  property_count: 8
  slug: looker-writelookwithquery
- name: WriteQuery
  property_count: 16
  slug: looker-writequery
- name: WriteUser
  property_count: 5
  slug: looker-writeuser
json_structures:
- name: Looker Access Token Structure
  property_count: 4
  slug: looker-access-token-structure
- name: Looker Credentials Api3 Structure
  property_count: 6
  slug: looker-credentials-api3-structure
- name: Looker Credentials Email Structure
  property_count: 5
  slug: looker-credentials-email-structure
- name: Looker Dashboard Element Structure
  property_count: 14
  slug: looker-dashboard-element-structure
- name: Looker Dashboard Filter Structure
  property_count: 13
  slug: looker-dashboard-filter-structure
- name: Looker Dashboard Layout Component Structure
  property_count: 7
  slug: looker-dashboard-layout-component-structure
- name: Looker Dashboard Layout Structure
  property_count: 7
  slug: looker-dashboard-layout-structure
- name: Looker Dashboard Structure
  property_count: 28
  slug: looker-dashboard-structure
- name: Looker Error Response Structure
  property_count: 2
  slug: looker-error-response-structure
- name: Looker Folder Base Structure
  property_count: 7
  slug: looker-folder-base-structure
- name: Looker Look Model Structure
  property_count: 2
  slug: looker-look-model-structure
- name: Looker Look Structure
  property_count: 18
  slug: looker-look-structure
- name: Looker Model Set Structure
  property_count: 6
  slug: looker-model-set-structure
- name: Looker Permission Set Structure
  property_count: 6
  slug: looker-permission-set-structure
- name: Looker Query Structure
  property_count: 22
  slug: looker-query-structure
- name: Looker Role Structure
  property_count: 6
  slug: looker-role-structure
- name: Looker Session Structure
  property_count: 14
  slug: looker-session-structure
- name: Looker Space Base Structure
  property_count: 6
  slug: looker-space-base-structure
- name: Looker Structure
  property_count: 0
  slug: looker-structure
- name: Looker User Structure
  property_count: 25
  slug: looker-user-structure
- name: Looker Write Dashboard Structure
  property_count: 13
  slug: looker-write-dashboard-structure
- name: Looker Write Look With Query Structure
  property_count: 7
  slug: looker-write-look-with-query-structure
- name: Looker Write Query Structure
  property_count: 16
  slug: looker-write-query-structure
- name: Looker Write User Structure
  property_count: 5
  slug: looker-write-user-structure
jsonld:
- class_count: 0
  name: Looker Context
  property_count: 0
  slug: looker-context
layout: provider
mcp_servers:
- description: Looker-managed MCP server built into Looker-hosted Looker (original) and Looker (Google Cloud core) instances; an admin enables tools on the Admin > Platform > MCP page and registers AI clients as OAu
  name: Looker-managed MCP server
  slug: looker-managed-mcp-server
modified: '2026-10-06'
name: Looker
nav: Providers
network: true
overview: 'Looker is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Projects API, and 5 more. Tagged areas include Analytics, BI Platform, Business Intelligence, Data Analytics, and Data Visualization.


  The Looker catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Looker''s developer surface includes support, API reference, engineering blog, authentication, changelog, release notes, pricing, and 46 more developer resources.'
plans:
- name: Looker Plans Pricing
  plan_count: 5
  slug: looker-plans-pricing
- name: Looker Price Estimates
  plan_count: 0
  slug: looker-price-estimates
random_paper: 12
rate_limits:
- limit_count: 3
  name: Looker Rate Limits
  slug: looker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Looker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: looker-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Looker API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: looker-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Looker API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 8
  slug: looker-spectral-rules
scopes:
- name: Looker Scopes
  scope_count: 1
  slug: looker-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: base
      contribution: -2.21
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.98
  coverage:
    artifact_dirs: 46
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 82.2
    developer_ergonomics: 57.7
    discoverability: 58.3
    operational_transparency: 71.4
  open_source:
    applies: true
    score: 40.0
  previous_composite: 61.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/looker/looker-2026-06-20T184712.png
security:
- kind: authentication
  name: Looker Authentication
  slug: looker-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Looker Domain Security
  slug: looker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: looker
tags:
- Analytics
- BI Platform
- Business Intelligence
- Data Analytics
- Data Visualization
use_cases:
- description: Build real-time executive dashboards aggregating KPIs from multiple data sources for leadership visibility.
  name: Executive Dashboards
- description: Embed analytics into SaaS products to provide customers with self-service reporting and data exploration.
  name: Customer-Facing Analytics
- description: Monitor data quality, usage patterns, and access controls across the organization through audit reports.
  name: Data Governance Reporting
- description: Analyze campaign performance, attribution, and ROI across marketing channels with unified data models.
  name: Marketing Performance Analytics
- description: Track operational metrics and KPIs in real time with automated alerting and scheduled report delivery.
  name: Operational Monitoring
website: https://looker.com
---
