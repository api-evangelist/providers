---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Seismic Agentic Access
  operation_count: 60
  slug: seismic-agentic-access
  summary_line: 60 operations · 19 acting
api_count: 4
apis:
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Analytics on content usage, views, and engagement.
  name: Seismic Content Analytics API
  phrasing_intents:
  - id: getContentAnalytics
    intent: Get analytics for content items
    question: How many views and downloads have my content items had?
  - id: getContentItemAnalytics
    intent: Get analytics for one content item
    question: How has a specific piece of content been viewed over time?
  - id: getTopContent
    intent: Rank top-performing content
    question: Which content items perform best by views or engagement?
  phrasing_ops: 3
  slug: seismic-content-analytics-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing content items including documents, presentations, and other sales materials.
  name: Seismic Content API
  phrasing_intents:
  - id: listContentItems
    intent: List content items
    question: Which documents and presentations are in a particular folder?
  - id: createContentItem
    intent: Upload a file as a content item
    question: How do I upload a new document or presentation into Seismic?
  - id: getContentItem
    intent: Get a content item
    question: What are the details of one content item?
  - id: updateContentItem
    intent: Update a content item's metadata
    question: Can I rename a content item or change its description?
  - id: deleteContentItem
    intent: Delete a content item
    question: How do I remove a document from Seismic?
  - id: downloadContentFile
    intent: Download a content item's file
    question: How do I download the file behind a content item?
  - id: replaceContentFile
    intent: Replace a content item's file
    question: How do I upload a new version of a document?
  - id: listContentVersions
    intent: List versions of a content item
    question: What versions exist for a content item?
  phrasing_ops: 10
  slug: seismic-content-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing content profiles that define content configurations.
  name: Seismic Content Profiles API
  phrasing_intents:
  - id: listContentProfiles
    intent: List content profiles
    question: What content type configurations are defined in Seismic?
  - id: getContentProfile
    intent: Get a content profile
    question: How do I look up one content profile by ID?
  phrasing_ops: 2
  slug: seismic-content-profiles-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing content metadata properties and custom fields.
  name: Seismic Content Properties API
  phrasing_intents:
  - id: listContentProperties
    intent: List content property definitions
    question: Which content property definitions are configured in Seismic?
  - id: getContentProperty
    intent: Get a content property definition
    question: What type and options does a specific content property have?
  phrasing_ops: 2
  slug: seismic-content-properties-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing data source connections used in LiveDoc generation.
  name: Seismic Data Sources API
  phrasing_intents:
  - id: listDataSources
    intent: List data sources for LiveDoc generation
    question: Which CRM connections are configured as data sources for LiveDoc generation?
  - id: getDataSource
    intent: Get a LiveDoc data source
    question: What are the details of one LiveDoc data source configuration?
  phrasing_ops: 2
  slug: seismic-data-sources-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Analytics on content delivery and buyer engagement.
  name: Seismic Delivery Analytics API
  phrasing_intents:
  - id: getDeliveryAnalytics
    intent: Get analytics on content deliveries
    question: What is the open rate and view duration of a piece of content I sent?
  phrasing_ops: 1
  slug: seismic-delivery-analytics-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for delivering and sharing content with buyers and teams.
  name: Seismic Delivery API
  phrasing_intents:
  - id: getContentUrl
    intent: Get a temporary link to view content
    question: How do I get a shareable link to a document or presentation?
  phrasing_ops: 1
  slug: seismic-delivery-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing content folders and organizational structure.
  name: Seismic Folders API
  phrasing_intents:
  - id: listFolders
    intent: List content folders
    question: What folders exist in my Seismic content library?
  - id: createFolder
    intent: Create a content folder
    question: How do I create a new folder to organize content?
  - id: getFolder
    intent: Get a content folder
    question: What are the details of one folder?
  - id: updateFolder
    intent: Rename or move a content folder
    question: Can I rename a folder or move it under a different parent?
  - id: deleteFolder
    intent: Delete a content folder
    question: How do I delete a folder I no longer need?
  phrasing_ops: 5
  slug: seismic-folders-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing asynchronous LiveDoc generation jobs.
  name: Seismic Generation Jobs API
  phrasing_intents:
  - id: listGenerationJobs
    intent: List LiveDoc generation jobs
    question: Which LiveDoc generation jobs are still running?
  - id: getGenerationJob
    intent: Check a LiveDoc generation job
    question: Has my LiveDoc generation finished yet?
  phrasing_ops: 2
  slug: seismic-generation-jobs-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing user groups and teams.
  name: Seismic Groups API
  phrasing_intents:
  - id: getUserGroups
    intent: List the groups a user belongs to
    question: Which user groups does a particular user belong to?
  - id: setUserGroups
    intent: Replace a user's group memberships
    question: How do I replace a user's group memberships with a new set of groups?
  - id: listGroups
    intent: List user groups
    question: What user groups exist in the platform?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: getGroup
    intent: Get a group's details
    question: What are the details of a specific group?
  - id: updateGroup
    intent: Update a group's name or parent
    question: Can I rename a group or move it under a different parent?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a user group?
  - id: listGroupMembers
    intent: List the members of a group
    question: Who are the members of a particular group?
  phrasing_ops: 10
  slug: seismic-groups-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for generating and managing LiveDoc documents.
  name: Seismic LiveDocs API
  phrasing_intents:
  - id: generateLiveDoc
    intent: Generate a LiveDoc from a template
    question: How do I generate a personalized proposal by merging CRM data into a LiveDoc template?
  phrasing_ops: 1
  slug: seismic-livedocs-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for generating and retrieving analytical reports.
  name: Seismic Reports API
  phrasing_intents:
  - id: listReports
    intent: List available analytics reports
    question: Which analytics reports can I run on content usage?
  - id: getReport
    intent: Run and get an analytics report
    question: How do I run a content usage report for a date range?
  - id: exportReport
    intent: Export an analytics report
    question: How do I download a report as a CSV or PDF?
  phrasing_ops: 3
  slug: seismic-reports-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing roles and permissions.
  name: Seismic Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles in the platform
    question: What roles are available for assigning permissions?
  - id: getRole
    intent: Get a role by ID
    question: What permissions does a specific role grant?
  phrasing_ops: 2
  slug: seismic-roles-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing team structures.
  name: Seismic Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams exist in our Seismic account?
  - id: getTeam
    intent: Get a team
    question: What are the details of one team?
  - id: listTeamMembers
    intent: List the members of a team
    question: Who belongs to a particular team?
  phrasing_ops: 3
  slug: seismic-teams-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing LiveDoc templates.
  name: Seismic Templates API
  phrasing_intents:
  - id: listLiveDocTemplates
    intent: List LiveDoc templates
    question: Which LiveDoc templates are available for generating proposals?
  - id: getLiveDocTemplate
    intent: Get a LiveDoc template
    question: What input fields does a particular LiveDoc template expect?
  - id: getLiveDocTemplateInputs
    intent: List a LiveDoc template's input fields
    question: What data does a LiveDoc template need before I can generate a document from it?
  - id: previewLiveDocTemplate
    intent: Preview a LiveDoc template
    question: Can I see how a LiveDoc template will look before generating a full document?
  phrasing_ops: 4
  slug: seismic-templates-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Analytics on user activity and adoption metrics.
  name: Seismic User Analytics API
  phrasing_intents:
  - id: getUserAnalytics
    intent: Get user activity and adoption analytics
    question: How often do users log in and use content?
  - id: getUserActivityAnalytics
    intent: Get a user's activity history
    question: What has a particular user been doing in Seismic?
  phrasing_ops: 2
  slug: seismic-user-analytics-api
- baseURL: https://api.seismic.com/integration/v2
  baseurl_source: declared
  description: Operations for managing user accounts.
  name: Seismic Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the platform
    question: Who are the users in our Seismic platform?
  - id: createUser
    intent: Invite a new user
    question: How do I add a new person to the platform with an invitation email?
  - id: getUser
    intent: Get a user's profile
    question: What role and team does a specific user have?
  - id: updateUser
    intent: Update a user's profile
    question: Can I change a user's role or team after they are created?
  - id: deleteUser
    intent: Remove a user from the platform
    question: How do I deactivate and remove a user account?
  - id: getUserGroups
    intent: List a user's groups
    question: Which groups is a particular user a member of?
  - id: setUserGroups
    intent: Replace a user's group memberships
    question: How do I overwrite a user's group memberships entirely?
  phrasing_ops: 7
  slug: seismic-users-api
arazzos:
- description: Resolve a group by name, add a user to it, and confirm the membership.
  name: Seismic Add a User to a Group
  slug: seismic-add-user-to-group-workflow
- description: Resolve a team by name, read its detail, and list its members.
  name: Seismic Audit a Team Roster
  slug: seismic-audit-team-roster-workflow
- description: Resolve a content item, inspect its versions, and download a specific or latest version.
  name: Seismic Download a Content Version
  slug: seismic-download-content-version-workflow
- description: Resolve a report by type, read its data, and kick off an export job.
  name: Seismic Export an Analytics Report
  slug: seismic-export-analytics-report-workflow
- description: Resolve a template, inspect its inputs, generate a Livedoc async, and poll the job.
  name: Seismic Generate a Livedoc Asynchronously
  slug: seismic-generate-livedoc-async-workflow
- description: Pick a connected CRM data source and template, then merge a CRM record into a Livedoc.
  name: Seismic Generate a Livedoc from a CRM Data Source
  slug: seismic-livedoc-from-crm-datasource-workflow
- description: Create a user account, confirm it, and assign its group memberships.
  name: Seismic Onboard a User
  slug: seismic-onboard-user-workflow
- description: Create a destination folder and move a matching content item into it.
  name: Seismic Organize Content into a Folder
  slug: seismic-organize-content-into-folder-workflow
- description: Read a template, preview it with sample data, then generate the final document.
  name: Seismic Preview and Generate a Livedoc
  slug: seismic-preview-and-generate-livedoc-workflow
- description: Run a full-text content search, inspect the top hit, and get a shareable URL.
  name: Seismic Search and Inspect Content
  slug: seismic-search-and-inspect-content-workflow
- description: Find a content item in the library and produce a time-limited shareable URL.
  name: Seismic Share a Content Item
  slug: seismic-share-content-workflow
- description: Rank top content by a metric, read the leader's library detail, and pull its analytics.
  name: Seismic Top Content Performance Review
  slug: seismic-top-content-performance-workflow
- description: Rank user activity, resolve the top user's profile, and pull their detailed analytics.
  name: Seismic User Adoption Review
  slug: seismic-user-adoption-review-workflow
artifact_total: 81
asyncapis:
- description: ''
  name: Seismic Webhooks
  slug: seismic-webhooks
collections:
- collection_type: postman
  name: Seismic Analytics API
  slug: postman-seismic-analytics
- collection_type: postman
  name: Seismic Content API
  slug: postman-seismic-content
- collection_type: postman
  name: Seismic LiveDocs API
  slug: postman-seismic-livedocs
- collection_type: postman
  name: Seismic User Management API
  slug: postman-seismic-user-management
- collection_type: open
  name: Seismic Analytics API
  slug: open-seismic-analytics
- collection_type: open
  name: Seismic Analytics Content Analytics API
  slug: open-seismic-content-analytics-api
- collection_type: open
  name: Seismic Analytics Analytics Content API
  slug: open-seismic-content-api
- collection_type: open
  name: Seismic Analytics Content Analytics Content Profiles API
  slug: open-seismic-content-profiles-api
- collection_type: open
  name: Seismic Analytics Content Analytics Content Properties API
  slug: open-seismic-content-properties-api
- collection_type: open
  name: Seismic Content API
  slug: open-seismic-content
- collection_type: open
  name: Seismic Analytics Content Analytics Data Sources API
  slug: open-seismic-data-sources-api
- collection_type: open
  name: Seismic Analytics Content Analytics Delivery Analytics API
  slug: open-seismic-delivery-analytics-api
- collection_type: open
  name: Seismic Analytics Content Analytics Delivery API
  slug: open-seismic-delivery-api
- collection_type: open
  name: Seismic Analytics Content Analytics Folders API
  slug: open-seismic-folders-api
- collection_type: open
  name: Seismic Analytics Content Analytics Generation Jobs API
  slug: open-seismic-generation-jobs-api
- collection_type: open
  name: Seismic Analytics Content Analytics Groups API
  slug: open-seismic-groups-api
- collection_type: open
  name: Seismic Analytics Content Analytics LiveDocs API
  slug: open-seismic-livedocs-api
- collection_type: open
  name: Seismic LiveDocs API
  slug: open-seismic-livedocs
- collection_type: open
  name: Seismic Analytics Content Analytics Reports API
  slug: open-seismic-reports-api
- collection_type: open
  name: Seismic Analytics Content Analytics Roles API
  slug: open-seismic-roles-api
- collection_type: open
  name: Seismic Analytics Content Analytics Teams API
  slug: open-seismic-teams-api
- collection_type: open
  name: Seismic Analytics Content Analytics Templates API
  slug: open-seismic-templates-api
- collection_type: open
  name: Seismic Analytics Content Analytics User Analytics API
  slug: open-seismic-user-analytics-api
- collection_type: open
  name: Seismic User Management API
  slug: open-seismic-user-management
- collection_type: open
  name: Seismic Analytics Content Analytics Users API
  slug: open-seismic-users-api
common:
- group: other
  href: https://artifacts.apis.io/seismic/capabilities/seismic-capability-edges.yml
  title: Seismic Business Capability Map
  type: CapabilityMap
  url: capabilities/seismic-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/seismic/plans/seismic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seismic-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/seismic/finops/seismic-finops.yml
  title: ''
  type: FinOps
  url: finops/seismic-finops.yml
- group: auth
  href: https://artifacts.apis.io/seismic/security/seismic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seismic-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/seismic/agentic-access/seismic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seismic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/seismic/security/seismic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seismic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/seismic/authentication/seismic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seismic-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/seismic/overview
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-add-user-to-group-workflow.yml
  title: Seismic Add a User to a Group
  type: Arazzo
  url: arazzo/seismic-add-user-to-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-audit-team-roster-workflow.yml
  title: Seismic Audit a Team Roster
  type: Arazzo
  url: arazzo/seismic-audit-team-roster-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-download-content-version-workflow.yml
  title: Seismic Download a Content Version
  type: Arazzo
  url: arazzo/seismic-download-content-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-export-analytics-report-workflow.yml
  title: Seismic Export an Analytics Report
  type: Arazzo
  url: arazzo/seismic-export-analytics-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-generate-livedoc-async-workflow.yml
  title: Seismic Generate a Livedoc Asynchronously
  type: Arazzo
  url: arazzo/seismic-generate-livedoc-async-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-livedoc-from-crm-datasource-workflow.yml
  title: Seismic Generate a Livedoc from a CRM Data Source
  type: Arazzo
  url: arazzo/seismic-livedoc-from-crm-datasource-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-onboard-user-workflow.yml
  title: Seismic Onboard a User
  type: Arazzo
  url: arazzo/seismic-onboard-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-organize-content-into-folder-workflow.yml
  title: Seismic Organize Content into a Folder
  type: Arazzo
  url: arazzo/seismic-organize-content-into-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-preview-and-generate-livedoc-workflow.yml
  title: Seismic Preview and Generate a Livedoc
  type: Arazzo
  url: arazzo/seismic-preview-and-generate-livedoc-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-search-and-inspect-content-workflow.yml
  title: Seismic Search and Inspect Content
  type: Arazzo
  url: arazzo/seismic-search-and-inspect-content-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-share-content-workflow.yml
  title: Seismic Share a Content Item
  type: Arazzo
  url: arazzo/seismic-share-content-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-top-content-performance-workflow.yml
  title: Seismic Top Content Performance Review
  type: Arazzo
  url: arazzo/seismic-top-content-performance-workflow.yml
- group: design
  href: https://artifacts.apis.io/seismic/arazzo/seismic-user-adoption-review-workflow.yml
  title: Seismic User Adoption Review
  type: Arazzo
  url: arazzo/seismic-user-adoption-review-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seismic
- group: start
  title: ''
  type: Portal
  url: https://developer.seismic.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.seismic.com/seismicsoftware/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.seismic.com/seismicsoftware/docs/authentication
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seismic.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seismic.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seismic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.seismic.com/seismicsoftware/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.seismic.com/seismicsoftware/changelog
- group: company
  title: ''
  type: Website
  url: https://seismic.com
- group: design
  href: https://artifacts.apis.io/seismic/rules/seismic-rules.yml
  title: ''
  type: SpectralRules
  url: rules/seismic-rules.yml
- group: design
  href: https://artifacts.apis.io/seismic/json-ld/seismic-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/seismic-context.jsonld
- group: design
  href: https://artifacts.apis.io/seismic/vocabulary/seismic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seismic-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.seismic.com/platform/integrations/
- group: operate
  title: ''
  type: Support
  url: https://support.seismic.com/csm
- group: company
  title: ''
  type: Blog
  url: https://www.seismic.com/blog/
- group: start
  title: ''
  type: Login
  url: https://auth.seismic.com/
- group: operate
  href: https://artifacts.apis.io/seismic/rate-limits/seismic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seismic-rate-limits.yml
- group: operate
  title: Rate limiting (provider docs)
  type: RateLimits
  url: https://developer.seismic.com/seismicsoftware/reference/rate-limiting
- group: design
  href: https://artifacts.apis.io/seismic/asyncapi/seismic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/seismic-webhooks.yml
- group: design
  title: Webhooks overview (provider docs)
  type: Webhooks
  url: https://developer.seismic.com/seismicsoftware/docs/webhooksoverview
- group: agent
  href: https://artifacts.apis.io/seismic/llms/seismic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seismic-llms.txt
- group: agent
  href: https://artifacts.apis.io/seismic/well-known/seismic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seismic-well-known.yml
- group: other
  href: https://artifacts.apis.io/seismic/well-known/seismic-developer-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/seismic-developer-api-catalog.json
- group: other
  href: https://artifacts.apis.io/seismic/well-known/seismic-auth-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/seismic-auth-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/seismic/scopes/seismic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/seismic-scopes.yml
- group: design
  href: https://artifacts.apis.io/seismic/conformance/seismic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seismic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/seismic/conformance/seismic-conformance.yml
  title: ''
  type: Compliance
  url: conformance/seismic-conformance.yml
- group: design
  href: https://artifacts.apis.io/seismic/errors/seismic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seismic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seismic/lifecycle/seismic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seismic-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.seismic.com/seismicsoftware/reference/versioning
- group: design
  href: https://artifacts.apis.io/seismic/conventions/seismic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seismic-conventions.yml
- group: operate
  href: https://artifacts.apis.io/seismic/changelog/seismic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seismic-changelog.yml
- group: design
  href: https://artifacts.apis.io/seismic/components/seismic-components.yml
  title: ''
  type: Components
  url: components/seismic-components.yml
- group: design
  href: https://artifacts.apis.io/seismic/data-model/seismic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seismic-data-model.yml
- group: start
  href: https://artifacts.apis.io/seismic/sandbox/seismic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/seismic-sandbox.yml
- group: build
  href: https://artifacts.apis.io/seismic/packages/seismic-packages.yml
  title: ''
  type: Packages
  url: packages/seismic-packages.yml
- group: agent
  href: https://artifacts.apis.io/seismic/mcp/seismic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seismic-mcp.yml
- group: build
  href: https://artifacts.apis.io/seismic/mcp/seismic-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/seismic-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/seismic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/seismic/security/seismic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seismic-vulnerability-disclosure.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.seismic.com/seismicsoftware/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seismic
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.seismic.com/
- group: build
  title: Postman workspace (API Evangelist)
  type: Postman
  url: https://www.postman.com/kinlaneapi/seismic/overview
- group: commercial
  href: https://artifacts.apis.io/seismic/terms/seismic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seismic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seismic/privacy/seismic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seismic-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/seismic/deprecation/seismic-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/seismic-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/seismic/eligibility/seismic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seismic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seismic/data-license/seismic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seismic-data-license.yml
created: '2025-02-10'
description: Seismic is the global leader in enablement, helping organizations engage customers, enable teams, and ignite revenue growth. The Seismic platform provides content management, learning and coaching, dynamic document generation, and buyer engagement capabilities through a comprehensive suite of APIs.
examples:
- key_count: 6
  name: Seismic Generate Livedoc Example
  slug: seismic-generate-livedoc-example
- key_count: 6
  name: Seismic List Content Items Example
  slug: seismic-list-content-items-example
finops:
- has_sources: true
  method: derived
  name: Seismic Finops
  primary_unit: ''
  service_category: ''
  slug: seismic-finops
  template: true
image: https://seismic.com/wp-content/uploads/2023/02/seismic-logo.svg
json_schemas:
- name: Seismic Content Item
  property_count: 17
  slug: seismic-content-item
- name: Seismic Folder
  property_count: 11
  slug: seismic-folder
- name: Seismic Group
  property_count: 7
  slug: seismic-group
- name: Seismic LiveDoc Template
  property_count: 14
  slug: seismic-livedoc-template
- name: Seismic User
  property_count: 16
  slug: seismic-user
json_structures:
- name: Seismic Content Item Structure
  property_count: 0
  slug: seismic-content-item-structure
jsonld:
- class_count: 13
  name: Seismic Context
  property_count: 23
  slug: seismic-context
layout: provider
mcp_servers:
- description: Seismic ships a first-party REMOTE MCP server over Streamable HTTP. The endpoint and the tool surface below come from Seismic's own documentation; the endpoint, its auth challenge and its RFC 9728 met
  name: Seismic MCP Server
  slug: seismic
modified: '2026-09-17'
name: Seismic
nav: Providers
network: true
overview: 'Seismic publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Content Analytics API, Content API, Content Profiles API, and 14 more. Tagged areas include Sales Enablement, Content Management, Document Generation, Sales Content, and Buyer Engagement.


  The Seismic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Seismic''s developer surface includes authentication, developer portal, getting-started guide, documentation, changelog, support, engineering blog, and 64 more developer resources.'
plans:
- name: Seismic Plans Pricing
  plan_count: 1
  slug: seismic-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Seismic Rate Limits
  slug: seismic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Seismic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: seismic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Seismic API Rules
  rule_count: 14
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 8
  slug: seismic-rules
scopes:
- name: Seismic Scopes
  scope_count: 50
  slug: seismic-scopes
  summary_line: 50 scopes
score:
  band: exemplar
  composite: 76.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.71
  coverage:
    artifact_dirs: 48
    catalog_earned: 89.0
    catalog_earned_first_party: 20.0
    catalog_gap: 26.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 45.5
    contract_quality: 77.4
    developer_ergonomics: 65.1
    discoverability: 90.0
    operational_transparency: 90.5
  previous_composite: 76.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seismic/seismic-2026-06-20T193646.png
security:
- kind: authentication
  name: Seismic Authentication
  slug: seismic-authentication
  summary_line: oauth2/openIdConnect/http · 3 schemes
- kind: domain-security
  name: Seismic Domain Security
  slug: seismic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Seismic Vulnerability Disclosure
  slug: seismic-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Seismic Trust Center
  slug: seismic-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: seismic-generate-livedoc
  slug: seismic-generate-livedoc
  url: https://artifacts.apis.io/seismic/skills/seismic-generate-livedoc.md
- name: seismic-onboard-user
  slug: seismic-onboard-user
  url: https://artifacts.apis.io/seismic/skills/seismic-onboard-user.md
- name: seismic-publish-content
  slug: seismic-publish-content
  url: https://artifacts.apis.io/seismic/skills/seismic-publish-content.md
- name: seismic-pull-analytics
  slug: seismic-pull-analytics
  url: https://artifacts.apis.io/seismic/skills/seismic-pull-analytics.md
slug: seismic
tags:
- Sales Enablement
- Content Management
- Document Generation
- Sales Content
- Buyer Engagement
- Revenue Enablement
- Analytics
- Learning
- SCIM
- MCP
website: https://seismic.com
---
