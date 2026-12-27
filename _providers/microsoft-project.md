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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Microsoft Project Agentic Access
  operation_count: 63
  slug: microsoft-project-agentic-access
  summary_line: 63 operations · 31 acting
api_count: 21
apis:
- description: 'Client-Side Object Model API for programmatic access to Project Online and Project Server. Provides .NET, Silverlight, Windows Phone, and JavaScript interfaces for CRUD operations on projects, tasks, '
  name: Microsoft Project Online CSOM API
  slug: csom-api
- description: OData-based reporting feed for read-only access to Project Server and Project Online reporting data. Provides access to project, task, resource, assignment, and timesheet reporting tables and views vi
  name: Microsoft Project OData Reporting API
  slug: odata-reporting-api
- description: JavaScript API for building Office Add-ins that extend Microsoft Project desktop client. Enables reading task, resource, and view data from the active project within a task pane add-in.
  name: Microsoft Project JavaScript API
  slug: javascript-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage resource assignments to tasks
  name: Microsoft Project Assignments API
  phrasing_intents:
  - id: listProjectAssignments
    intent: List published assignments on a project
    question: Which resources are assigned to tasks on a published project?
  - id: listDraftAssignments
    intent: List draft assignments on a project
    question: What assignments are still in the draft for a project?
  - id: createDraftAssignment
    intent: Assign a resource to a task in a project draft
    question: How do I assign a resource to a task before a project is published?
  - id: deleteDraftAssignment
    intent: Delete an assignment from a project draft
    question: How do I remove a resource assignment from a project draft?
  - id: listEnterpriseResourceAssignments
    intent: List assignments for an enterprise resource
    question: Which projects is a given enterprise resource assigned to?
  phrasing_ops: 5
  slug: microsoft-project-assignments-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage enterprise calendars
  name: Microsoft Project Calendars API
  phrasing_intents:
  - id: listCalendars
    intent: List enterprise calendars
    question: What enterprise calendars are defined in Project Server?
  - id: createCalendar
    intent: Create an enterprise calendar
    question: How do I add a new enterprise calendar for resources?
  - id: getCalendar
    intent: Get an enterprise calendar
    question: How do I look up one enterprise calendar by ID?
  - id: deleteCalendar
    intent: Delete an enterprise calendar
    question: How do I remove an enterprise calendar?
  phrasing_ops: 4
  slug: microsoft-project-calendars-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage enterprise custom field definitions
  name: Microsoft Project Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List enterprise custom fields
    question: What custom fields are defined in Project Online?
  - id: createCustomField
    intent: Create an enterprise custom field
    question: How do I add a custom field to projects in Project Online?
  - id: getCustomField
    intent: Get an enterprise custom field
    question: How do I look up one custom field definition by ID?
  - id: deleteCustomField
    intent: Delete an enterprise custom field
    question: How do I remove a custom field definition?
  phrasing_ops: 4
  slug: microsoft-project-custom-fields-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage enterprise project type configurations
  name: Microsoft Project Enterprise Project Types API
  phrasing_intents:
  - id: listEnterpriseProjectTypes
    intent: List enterprise project types
    question: What enterprise project types are configured in Project Server?
  - id: createEnterpriseProjectType
    intent: Create an enterprise project type
    question: How do I define a new enterprise project type?
  - id: getEnterpriseProjectType
    intent: Get an enterprise project type
    question: What settings does one enterprise project type have?
  - id: deleteEnterpriseProjectType
    intent: Delete an enterprise project type
    question: How do I remove an enterprise project type?
  phrasing_ops: 4
  slug: microsoft-project-enterprise-project-types-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage event handler subscriptions
  name: Microsoft Project Event Handlers API
  phrasing_intents:
  - id: listEventHandlers
    intent: List event handlers
    question: Which event handlers are registered in Project Server?
  - id: createEventHandler
    intent: Register an event handler
    question: How do I register a custom event handler for a Project Server event?
  - id: getEventHandler
    intent: Get an event handler
    question: What event handler is registered with a given GUID?
  - id: deleteEventHandler
    intent: Delete an event handler
    question: How do I unregister an event handler from Project Server?
  phrasing_ops: 4
  slug: microsoft-project-event-handlers-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage lookup table definitions and entries
  name: Microsoft Project Lookup Tables API
  phrasing_intents:
  - id: listLookupTables
    intent: List lookup tables
    question: What lookup tables are defined in Project Online?
  - id: createLookupTable
    intent: Create a lookup table
    question: How do I create a new lookup table for custom fields?
  - id: getLookupTable
    intent: Get a lookup table
    question: What entries does a particular lookup table contain?
  - id: deleteLookupTable
    intent: Delete a lookup table
    question: How do I delete a lookup table I no longer use?
  - id: listLookupTableEntries
    intent: List entries in a lookup table
    question: What values are in a given lookup table?
  - id: createLookupTableEntry
    intent: Add an entry to a lookup table
    question: How do I add a new value to an existing lookup table?
  phrasing_ops: 6
  slug: microsoft-project-lookup-tables-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage workflow phases
  name: Microsoft Project Phases API
  phrasing_intents:
  - id: listPhases
    intent: List workflow phases
    question: What workflow phases exist in my Project Online project?
  - id: createPhase
    intent: Create a workflow phase
    question: How do I add a new phase to a project's workflow?
  - id: getPhase
    intent: Get a workflow phase
    question: What are the details of one workflow phase?
  - id: deletePhase
    intent: Delete a workflow phase
    question: How do I remove a phase from a project's workflow?
  phrasing_ops: 4
  slug: microsoft-project-phases-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage projects and project lifecycle operations
  name: Microsoft Project Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in Project Online
    question: Which projects can I see in Project Online?
  - id: createProject
    intent: Create a new project
    question: How do I create a new project in Project Online?
  - id: getProject
    intent: Get a project by ID
    question: What are the details of a specific project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: checkOutProject
    intent: Check out a project for editing
    question: How do I check out a project so I can edit it?
  - id: checkInProject
    intent: Check in a project draft
    question: Can I check in a project draft when I'm done editing?
  - id: publishProject
    intent: Publish a project draft
    question: How do I publish a project draft so others can see it?
  - id: submitProjectToWorkflow
    intent: Submit a project to workflow
    question: How do I submit a project to its workflow?
  phrasing_ops: 9
  slug: microsoft-project-projects-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage enterprise resources and project resources
  name: Microsoft Project Resources API
  phrasing_intents:
  - id: listDraftProjectResources
    intent: List resources in a project draft
    question: Which resources are in the draft of my project?
  - id: addDraftProjectResource
    intent: Add a resource to a project draft
    question: How do I add an existing resource to a project draft?
  - id: listProjectResources
    intent: List resources assigned to a project
    question: Which resources are assigned to a given project in Project Online?
  - id: listEnterpriseResources
    intent: List all enterprise resources
    question: Who are all the enterprise resources in Project Online?
  - id: createEnterpriseResource
    intent: Create an enterprise resource
    question: How do I add a new resource to the enterprise resource pool?
  phrasing_ops: 5
  slug: microsoft-project-resources-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage workflow stages
  name: Microsoft Project Stages API
  phrasing_intents:
  - id: listStages
    intent: List workflow stages
    question: What workflow stages exist in my Project Online project?
  - id: createStage
    intent: Create a workflow stage
    question: How do I add a new stage to a workflow phase?
  - id: getStage
    intent: Get a workflow stage
    question: What are the details of one workflow stage?
  - id: deleteStage
    intent: Delete a workflow stage
    question: How do I remove a stage from a workflow phase?
  phrasing_ops: 4
  slug: microsoft-project-stages-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage project tasks and subtasks
  name: Microsoft Project Tasks API
  phrasing_intents:
  - id: listProjectTasks
    intent: List published tasks in a project
    question: What tasks are published in a Project Online project?
  - id: getProjectTask
    intent: Get a published task in a project
    question: How do I look up one task by its ID in a project?
  - id: listDraftTasks
    intent: List draft tasks in a project
    question: What tasks are in the draft of a project?
  - id: createDraftTask
    intent: Create a draft task in a project
    question: How do I add a new task to a project draft?
  - id: deleteDraftTask
    intent: Delete a draft task from a project
    question: How do I remove a task from a project draft?
  - id: updateDraftTask
    intent: Update a draft task in a project
    question: How do I change the percent complete of a draft task?
  - id: listDraftTaskLinks
    intent: List draft task dependencies in a project
    question: What task dependencies are in the draft of a project?
  - id: createDraftTaskLink
    intent: Create a draft task dependency link
    question: How do I link two tasks as predecessor and successor in the draft?
  phrasing_ops: 8
  slug: microsoft-project-tasks-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage timesheet periods, lines, and work entries
  name: Microsoft Project Timesheets API
  phrasing_intents:
  - id: listTimeSheetPeriods
    intent: List timesheet periods
    question: Which timesheet periods are available for timesheet entry?
  - id: getTimeSheet
    intent: Get a timesheet for a period
    question: How do I open my timesheet for a specific period?
  - id: listTimeSheetLines
    intent: List lines in a timesheet
    question: What hours have I entered in a timesheet period?
  - id: createTimeSheetLine
    intent: Add an hour line to a timesheet
    question: How do I add a day of hours to my timesheet?
  - id: submitTimeSheetForApproval
    intent: Submit a timesheet for approval
    question: How do I send my timesheet to my manager for approval?
  phrasing_ops: 5
  slug: microsoft-project-timesheets-api
- baseURL: https://{tenant}.sharepoint.com/sites/pwa/_api/ProjectServer
  baseurl_source: declared
  description: Manage workflow activities
  name: Microsoft Project Workflow Activities API
  phrasing_intents:
  - id: listWorkflowActivities
    intent: List workflow activities
    question: What workflow activities are defined for my project server?
  phrasing_ops: 1
  slug: microsoft-project-workflow-activities-api
- description: REST API for accessing and managing Project Online data, including projects, tasks, resources, and assignments.
  name: Microsoft Project Online API
  slug: microsoft-project-online-api
- description: Microsoft Graph API for Project for the web, enabling access to projects, tasks, and bucket management.
  name: Microsoft Graph Project API
  slug: microsoft-graph-project-api
- description: Client-Side Object Model (CSOM) API for Project Server, providing programmatic access to Project Server data.
  name: Microsoft Project Server CSOM API
  slug: microsoft-project-server-csom-api
- description: REST API for managing projects, tasks, resources, and assignments in Microsoft Project for the web.
  name: Microsoft Project for the Web API
  slug: microsoft-project-for-the-web-api
- description: Client-side object model for programmatically interacting with Microsoft Project desktop applications.
  name: Microsoft Project Desktop CSOM API
  slug: microsoft-project-desktop-csom-api
artifact_total: 133
collections:
- collection_type: postman
  name: Microsoft Project Online REST Assignments API
  slug: postman-microsoft-project-assignments-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Calendars API
  slug: postman-microsoft-project-calendars-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Custom Fields API
  slug: postman-microsoft-project-custom-fields-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Enterprise Project Types API
  slug: postman-microsoft-project-enterprise-project-types-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Event Handlers API
  slug: postman-microsoft-project-event-handlers-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Lookup Tables API
  slug: postman-microsoft-project-lookup-tables-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Phases API
  slug: postman-microsoft-project-phases-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Projects API
  slug: postman-microsoft-project-projects-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Resources API
  slug: postman-microsoft-project-resources-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Stages API
  slug: postman-microsoft-project-stages-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Tasks API
  slug: postman-microsoft-project-tasks-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Timesheets API
  slug: postman-microsoft-project-timesheets-api
- collection_type: postman
  name: Microsoft Project Online REST Assignments Workflow Activities API
  slug: postman-microsoft-project-workflow-activities-api
- collection_type: open
  name: Microsoft Project Online REST Assignments API
  slug: open-microsoft-project-assignments-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Calendars API
  slug: open-microsoft-project-calendars-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Custom Fields API
  slug: open-microsoft-project-custom-fields-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Enterprise Project Types API
  slug: open-microsoft-project-enterprise-project-types-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Event Handlers API
  slug: open-microsoft-project-event-handlers-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Lookup Tables API
  slug: open-microsoft-project-lookup-tables-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Phases API
  slug: open-microsoft-project-phases-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Projects API
  slug: open-microsoft-project-projects-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Resources API
  slug: open-microsoft-project-resources-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Stages API
  slug: open-microsoft-project-stages-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Tasks API
  slug: open-microsoft-project-tasks-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Timesheets API
  slug: open-microsoft-project-timesheets-api
- collection_type: open
  name: Microsoft Project Online REST Assignments Workflow Activities API
  slug: open-microsoft-project-workflow-activities-api
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-project/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/microsoft-project/overlays/microsoft-project-assignments-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-project-assignments-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/microsoft-project/capabilities/microsoft-project-capability-edges.yml
  title: Microsoft Project Business Capability Map
  type: X-CapabilityMap
  url: capabilities/microsoft-project-capability-edges.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/lifecycle/products/project-online
- group: design
  href: https://artifacts.apis.io/microsoft-project/lifecycle/microsoft-project-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-project-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-project/rules/microsoft-project-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-project-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-project/rules/microsoft-project-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-project-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-project/rules/microsoft-project-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-project-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-project/json-ld/microsoft-project-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-project-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-project/vocabulary/microsoft-project-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-project-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-project/data-model/microsoft-project-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-project-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-project/errors/microsoft-project-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-project-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-project/conformance/microsoft-project-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-project-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-project/llms/microsoft-project-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-project-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-project/well-known/microsoft-project-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-project-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-project/well-known/microsoft-project-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-project-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-project/hosts/microsoft-project-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/microsoft-project-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-project/vendors/microsoft-project-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/microsoft-project-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: auth
  href: https://artifacts.apis.io/microsoft-project/security/microsoft-project-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-project-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-project/plans/microsoft-project-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-project-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-project/rate-limits/microsoft-project-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-project-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-project/finops/microsoft-project-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-project-finops.yml
- group: start
  title: ''
  type: X-portal
  url: https://developer.microsoft.com/
- group: commercial
  title: ''
  type: X-pricing
  url: https://www.microsoft.com/en-us/microsoft-365/project/compare-microsoft-project-management-software
- group: operate
  title: ''
  type: X-status
  url: https://status.cloud.microsoft/
- group: company
  title: ''
  type: X-blog
  url: https://techcommunity.microsoft.com/t5/project-blog/bg-p/ProjectBlog
- group: commercial
  title: ''
  type: X-terms-of-service
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: X-privacy-policy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: StatusPage
  url: https://status.microsoft.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-project/overview
- group: agent
  href: https://artifacts.apis.io/microsoft-project/agentic-access/microsoft-project-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-project-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-project/security/microsoft-project-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-project-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-project/security/microsoft-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-project-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-project/authentication/microsoft-project-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-project-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-project/scopes/microsoft-project-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-project-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/en-us/microsoft-365
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.microsoft.com/en-us/office/client-developer/project/project-programming-tasks
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/project-blog/bg-p/ProjectBlog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/microsoft-365/project/compare-microsoft-project-management-software
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/OfficeDev/Project-Samples
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/ms-project
- group: learn
  title: ''
  type: Training
  url: https://support.microsoft.com/en-us/project
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/office/client-developer/project/getting-started-developing-project-server-workflows
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OfficeDev
- group: build
  title: Project Accelerator
  type: CodeExamples
  url: https://github.com/OfficeDev/Project-Accelerator
- group: build
  title: Dataverse Plugin Sample
  type: CodeExamples
  url: https://github.com/OfficeDev/Project-Dataverse-Plugin-Sample
- group: design
  href: https://artifacts.apis.io/microsoft-project/rules/microsoft-project-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/microsoft-project-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-project/vocabulary/microsoft-project-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-project-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/microsoft-project/terms/microsoft-project-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-project-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-project/privacy/microsoft-project-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-project-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-project/eligibility/microsoft-project-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-project-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-project/ai-preferences/microsoft-project-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-project-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-project/data-license/microsoft-project-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-project-data-license.yml
created: '2024-01-15'
description: Microsoft Project is a project management software product developed by Microsoft. It provides tools for developing plans, assigning resources to tasks, tracking progress, managing budgets, and analyzing workloads. Microsoft Project offers REST APIs via SharePoint/Project Online, a Client-Side Object Model (CSOM), OData reporting feeds, and JavaScript APIs for building add-ins and integrations.
examples:
- key_count: 10
  name: Rest Api Assignment Example
  slug: rest-api-assignment-example
- key_count: 5
  name: Rest Api Calendar Example
  slug: rest-api-calendar-example
- key_count: 10
  name: Rest Api Custom Field Example
  slug: rest-api-custom-field-example
- key_count: 11
  name: Rest Api Enterprise Resource Example
  slug: rest-api-enterprise-resource-example
- key_count: 12
  name: Rest Api Project Example
  slug: rest-api-project-example
- key_count: 18
  name: Rest Api Task Example
  slug: rest-api-task-example
- key_count: 5
  name: Rest Api Time Sheet Example
  slug: rest-api-time-sheet-example
features:
- description: Visual timeline charts for project scheduling with task dependencies, critical path analysis, and milestone tracking.
  name: Gantt Charts
- description: Create, assign, and track tasks with predecessors, successors, constraints, and deadlines.
  name: Task Management
- description: Assign resources to tasks, view workloads, and manage resource availability and capacity.
  name: Resource Management
- description: Manage multiple projects as a portfolio with prioritization, budgeting, and resource allocation across projects.
  name: Portfolio Management
- description: Track project costs, budgets, and earned value metrics for financial project management.
  name: Budgeting and Cost Tracking
- description: Automatic scheduling with task dependencies, resource leveling, and critical path calculation.
  name: Scheduling Engine
- description: Time tracking and approval workflows for resource hours and project progress reporting.
  name: Timesheets
- description: Define enterprise custom fields, lookup tables, and formulas for extended project metadata.
  name: Custom Fields
- description: Pre-built and custom reports with Power BI integration for project, resource, and portfolio analytics.
  name: Reporting and Dashboards
- description: Demand management workflows for project proposals, approvals, and stage-gate governance.
  name: Workflow Automation
- description: SharePoint-based project sites with document libraries, issue tracking, and team communication.
  name: Collaboration
- description: Integration with Power BI, Power Automate, and Power Apps for extended project management scenarios.
  name: Power Platform Integration
finops:
- has_sources: true
  method: generated
  name: Microsoft Project Finops
  primary_unit: seat-month
  service_category: Project Management
  slug: microsoft-project-finops
  template: false
image: /assets/icons/microsoft-project.png
integrations:
- description: View and manage project tasks directly within Microsoft Teams channels and tabs.
  name: Microsoft Teams
- description: Connect to Project Online data for interactive dashboards and portfolio analytics.
  name: Power BI
- description: SharePoint-based project sites for document management, collaboration, and task synchronization.
  name: SharePoint
- description: Deep integration with Outlook, Excel, Word, and other Microsoft 365 applications.
  name: Microsoft 365
- description: Automate project workflows, notifications, and approvals using Power Automate flows.
  name: Power Automate
- description: Build custom project management applications using Power Apps with Project data.
  name: Power Apps
- description: Connect project schedules with Azure DevOps work items for software development projects.
  name: Azure DevOps
- description: Integrate lightweight task planning in Planner with enterprise project management in Project.
  name: Microsoft Planner
- description: Project for the web stores data in Microsoft Dataverse, enabling custom integrations and extensions.
  name: Dataverse
- description: Export and import project data to Excel for custom analysis, reporting, and data manipulation.
  name: Excel
json_schemas:
- name: EnterpriseProjectTypeCollection
  property_count: 1
  slug: microsoft-project-enterprise-project-type-collection
- name: EnterpriseProjectTypeCreate
  property_count: 2
  slug: microsoft-project-enterprise-project-type-create
- name: EnterpriseProjectType
  property_count: 5
  slug: microsoft-project-enterprise-project-type
- name: EventHandlerCollection
  property_count: 1
  slug: microsoft-project-event-handler-collection
- name: EventHandlerCreate
  property_count: 5
  slug: microsoft-project-event-handler-create
- name: EventHandler
  property_count: 6
  slug: microsoft-project-event-handler
- name: LookupTableCollection
  property_count: 1
  slug: microsoft-project-lookup-table-collection
- name: LookupTableCreate
  property_count: 2
  slug: microsoft-project-lookup-table-create
- name: LookupTableEntryCollection
  property_count: 1
  slug: microsoft-project-lookup-table-entry-collection
- name: LookupTableEntryCreate
  property_count: 2
  slug: microsoft-project-lookup-table-entry-create
- name: LookupTable
  property_count: 4
  slug: microsoft-project-lookup-table
- name: PhaseCollection
  property_count: 1
  slug: microsoft-project-phase-collection
- name: PhaseCreate
  property_count: 2
  slug: microsoft-project-phase-create
- name: Phase
  property_count: 3
  slug: microsoft-project-phase
- name: StageCollection
  property_count: 1
  slug: microsoft-project-stage-collection
- name: StageCreate
  property_count: 3
  slug: microsoft-project-stage-create
- name: Stage
  property_count: 4
  slug: microsoft-project-stage
- name: WorkflowActivityCollection
  property_count: 1
  slug: microsoft-project-workflow-activity-collection
- name: Assignment
  property_count: 10
  slug: rest-api-assignment
- name: Calendar
  property_count: 5
  slug: rest-api-calendar
- name: CustomField
  property_count: 10
  slug: rest-api-custom-field
- name: EnterpriseResource
  property_count: 11
  slug: rest-api-enterprise-resource
- name: Project
  property_count: 12
  slug: rest-api-project
- name: Task
  property_count: 18
  slug: rest-api-task
- name: TimeSheet
  property_count: 5
  slug: rest-api-time-sheet
json_structures:
- name: Rest Api Assignment Structure
  property_count: 10
  slug: rest-api-assignment-structure
- name: Rest Api Calendar Structure
  property_count: 5
  slug: rest-api-calendar-structure
- name: Rest Api Custom Field Structure
  property_count: 10
  slug: rest-api-custom-field-structure
- name: Rest Api Enterprise Resource Structure
  property_count: 11
  slug: rest-api-enterprise-resource-structure
- name: Rest Api Project Structure
  property_count: 12
  slug: rest-api-project-structure
- name: Rest Api Task Structure
  property_count: 18
  slug: rest-api-task-structure
- name: Rest Api Time Sheet Structure
  property_count: 5
  slug: rest-api-time-sheet-structure
jsonld:
- class_count: 54
  name: Microsoft Project Context
  property_count: 77
  slug: microsoft-project-context
- class_count: 11
  name: Microsoft Project Rest Api Context
  property_count: 47
  slug: microsoft-project-rest-api-context
layout: provider
modified: '2026-05-19'
name: Microsoft Project
nav: Providers
network: true
overview: 'Microsoft Project is listed with 21 APIs on the [APIs.io](https://apis.io/) network, including Assignments API, Calendars API, Custom Fields API, and 18 more. Tagged areas include Budgeting, Gantt Charts, Microsoft, Project Management, and Resource Management.


  The Microsoft Project catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Microsoft Project''s developer surface includes documentation, changelog, authentication, developer portal, engineering blog, pricing, support, and 55 more developer resources.'
plans:
- name: Microsoft Project Plans Pricing
  plan_count: 6
  slug: microsoft-project-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Microsoft Project Rate Limits
  slug: microsoft-project-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Project — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: microsoft-project-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Microsoft Project API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: microsoft-project-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Microsoft Project API Rules
  rule_count: 42
  severity_counts:
    error: 23
    hint: 0
    info: 7
    warn: 12
  slug: microsoft-project-spectral-rules
scopes:
- name: Microsoft Project Scopes
  scope_count: 2
  slug: microsoft-project-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.52
  coverage:
    artifact_dirs: 44
    catalog_earned: 78.0
    catalog_earned_first_party: 0.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 34.8
    developer_ergonomics: 65.7
    discoverability: 91.1
    operational_transparency: 50.0
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 14
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-project/microsoft-project-2026-06-20T185526.png
security:
- kind: authentication
  name: Microsoft Project Authentication
  slug: microsoft-project-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Project Domain Security
  slug: microsoft-project-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Project Vulnerability Disclosure
  slug: microsoft-project-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Project Trust Center
  slug: microsoft-project-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: microsoft-project-create-draft-task
  slug: microsoft-project-create-draft-task
  url: https://artifacts.apis.io/microsoft-project/skills/microsoft-project-create-draft-task.md
- name: microsoft-project-manage-draft-assignments
  slug: microsoft-project-manage-draft-assignments
  url: https://artifacts.apis.io/microsoft-project/skills/microsoft-project-manage-draft-assignments.md
- name: microsoft-project-timesheet-submit
  slug: microsoft-project-timesheet-submit
  url: https://artifacts.apis.io/microsoft-project/skills/microsoft-project-timesheet-submit.md
slug: microsoft-project
tags:
- Budgeting
- Gantt Charts
- Microsoft
- Project Management
- Resource Management
- Scheduling
- Task Management
- Project Portfolio Management
use_cases:
- description: Plan and track IT infrastructure, software development, and digital transformation projects.
  name: IT Project Management
- description: Schedule construction phases, manage subcontractors, and track material costs.
  name: Construction Project Planning
- description: Coordinate product development timelines, milestones, and cross-functional team resources.
  name: Product Development
- description: Evaluate and prioritize project portfolios based on strategic alignment, ROI, and resource constraints.
  name: Portfolio Optimization
- description: Forecast resource demand, identify bottlenecks, and optimize resource allocation across projects.
  name: Resource Capacity Planning
- description: Manage interdependent projects as programs with shared resources and coordinated timelines.
  name: Program Management
- description: Track agile sprints, backlogs, and team velocity alongside traditional waterfall schedules.
  name: Agile Project Tracking
- description: Generate audit trails and compliance reports for project governance and regulatory requirements.
  name: Compliance Reporting
website: https://www.microsoft.com/
---
