---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Autodesk Construction Cloud Agentic Access
  operation_count: 66
  slug: autodesk-construction-cloud-agentic-access
  summary_line: 66 operations · 27 acting
api_count: 5
apis:
- description: The ACC Cost Management API provides access to budget codes, contract lifecycle management, and expense tracking in Autodesk Construction Cloud. REST APIs enable ERP integration, change order manageme
  name: Autodesk Construction Cloud Cost Management API
  slug: acc-cost-management-api
- description: The ACC Model Coordination API enables access to model sets, clash detection results, and coordination issues in Autodesk Construction Cloud. REST APIs support automated BIM coordination workflows, cl
  name: Autodesk Construction Cloud Model Coordination API
  slug: acc-model-coordination-api
- description: The ACC RFIs API enables management of Requests for Information (RFIs) in Autodesk Construction Cloud. REST APIs support RFI creation, tracking, response workflows, and reporting for construction proj
  name: Autodesk Construction Cloud RFIs API
  slug: acc-rfis-api
- description: The ACC Submittals API provides programmatic access to submittal workflows in Autodesk Construction Cloud. REST APIs support submittal item creation, review routing, approval tracking, and specificati
  name: Autodesk Construction Cloud Submittals API
  slug: acc-submittals-api
- description: The ACC Data Connector API enables bulk extraction of project data from Autodesk Construction Cloud for analytics and reporting. REST APIs support scheduled and on-demand data exports across issues, R
  name: Autodesk Construction Cloud Data Connector API
  slug: acc-data-connector-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Company/business unit management
  name: Autodesk Construction Cloud Companies API
  phrasing_intents:
  - id: getAccountCompanies
    intent: List companies in an account
    question: Which business units exist in my account?
  - id: getCompanies
    intent: List partner companies in an account
    question: What partner companies are in a BIM 360 account?
  - id: createCompany
    intent: Create a partner company
    question: How do I add a new trade partner company to my account?
  - id: importCompanies
    intent: Bulk import partner companies
    question: Can I import many partner companies into the company directory at once?
  - id: getCompany
    intent: Get a partner company's details
    question: What are the details of one partner company?
  - id: patchCompanyDetails
    intent: Update a partner company's properties
    question: Can I change a partner company's phone number?
  - id: patchCompanyImage
    intent: Upload a company's image
    question: How do I upload a logo for a partner company?
  - id: searchCompanies
    intent: Search partner companies by name
    question: How do I find a partner company by name?
  phrasing_ops: 9
  slug: autodesk-construction-cloud-companies-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Construction issue management
  name: Autodesk Construction Cloud Issues API
  phrasing_intents:
  - id: listIssues
    intent: List issues in a project
    question: How do I list all issues in an ACC project?
  - id: createIssue
    intent: Create a construction issue
    question: How do I log a new construction issue, observation or punch list item?
  - id: getIssue
    intent: Get an issue by ID
    question: How do I see the full details of one issue, including comments and attachments?
  - id: updateIssue
    intent: Update an issue's status or assignment
    question: How do I change an issue's status or assign it to someone?
  - id: getIssues
    intent: List issues in a project (construction issues v1)
    question: How do I list all issues in a project using the construction issues v1 endpoint?
  - id: postConstructionIssuesV1ProjectsByProjectIdIssues
    intent: Create an issue via construction issues v1
    question: How do I create a new issue through the construction issues v1 endpoint?
  - id: getIssueDetails
    intent: Get an issue's details (construction issues v1)
    question: How do I get the full details of one issue with the construction issues v1 endpoint?
  - id: patchIssueDetails
    intent: Update an issue via construction issues v1
    question: How do I update an issue's status or assignee with the construction issues v1 endpoint?
  phrasing_ops: 8
  slug: autodesk-construction-cloud-issues-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: ACC project management
  name: Autodesk Construction Cloud Projects API
  phrasing_intents:
  - id: getAccountProjects
    intent: List projects in an account
    question: Which construction projects exist in my Autodesk Construction Cloud account?
  - id: createProject
    intent: Create a construction project
    question: How do I create a new construction project in ACC?
  - id: getProject
    intent: Get a project by ID
    question: What are the details of one project in my account?
  - id: updateProject
    intent: Update a project's status or dates
    question: How do I change a project's status or end date?
  - id: getConstructionAdminV1ProjectsByProjectId
    intent: Get a project by ID (legacy)
    question: Can I fetch a project by its ID using the older construction admin path?
  - id: createProjectImage
    intent: Set a project's image
    question: How do I upload a logo or photo for a project?
  phrasing_ops: 6
  slug: autodesk-construction-cloud-projects-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Project and account user management
  name: Autodesk Construction Cloud Users API
  phrasing_intents:
  - id: getProjectUsers
    intent: List users on an ACC project
    question: Who has access to a particular project?
  - id: addProjectUser
    intent: Add a user to an ACC project
    question: How do I give someone access to a project?
  - id: getAccountUsers
    intent: List users in an ACC account
    question: Which users are in my account?
  phrasing_ops: 3
  slug: autodesk-construction-cloud-users-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Issue type configuration
  name: Autodesk Construction Cloud Issue Types API
  phrasing_intents:
  - id: getIssuesTypes
    intent: List issue categories and types for a project
    question: What issue categories and types are configured on a project?
  - id: listIssueTypes
    intent: List issue types and subtypes for a project
    question: Which issue types and subtypes are configured on a project?
  phrasing_ops: 2
  slug: autodesk-construction-cloud-issue-types-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Account Users API from Autodesk Construction Cloud — 6 operation(s) for account users.
  name: Autodesk Construction Cloud Account Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in a BIM 360 account
    question: Who are the users in my BIM 360 account?
  - id: createUser
    intent: Add a user to the BIM 360 member directory
    question: How do I add a new person to the BIM 360 member directory?
  - id: importUsers
    intent: Bulk import users into the BIM 360 directory
    question: Can I import a batch of users into the BIM 360 member directory at once?
  - id: getUser
    intent: Get one user's details
    question: What are the details of a specific user in my BIM 360 account?
  - id: patchUserDetails
    intent: Update a user's status or default company
    question: How do I deactivate a user in BIM 360?
  - id: searchUsers
    intent: Search users in the BIM 360 directory
    question: How do I find a user in the BIM 360 member directory by email?
  - id: getUserProducts
    intent: List products a user has access to
    question: Which ACC products is a user assigned to across their projects?
  - id: getUserRoles
    intent: List a user's roles across projects
    question: What roles has a user been given across their projects?
  phrasing_ops: 8
  slug: autodesk-construction-cloud-account-users-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Business Units API from Autodesk Construction Cloud — 1 operation(s) for business units.
  name: Autodesk Construction Cloud Business Units API
  phrasing_intents:
  - id: getBusinessUnits
    intent: Get the business unit structure of an account
    question: What business units exist in my BIM 360 account?
  - id: createBusinessUnits
    intent: Create or replace the business unit structure of an account
    question: How do I set up business units for a new account?
  phrasing_ops: 2
  slug: autodesk-construction-cloud-business-units-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Create, retrieve, and update forms and their field values.
  name: Autodesk Construction Cloud Forms API
  phrasing_intents:
  - id: getFormsV2
    intent: List forms in a project
    question: Which forms were filled out on a project last month?
  - id: createForm
    intent: Create a form from a template
    question: How do I create a new form from a template?
  - id: patchForm
    intent: Update a form's details
    question: Can I change the assignee of an existing form?
  - id: batchUpdateFormValuesV2
    intent: Update many form fields at once
    question: How do I fill in several form fields in one request?
  - id: batchDeleteFormValues
    intent: Delete values from tabular fields
    question: Can I remove several rows from a work log table at once?
  - id: getFormValues
    intent: Get a form's non-tabular values
    question: What did the user answer on a web form's text and date fields?
  - id: getFormPdfValues
    intent: Get values extracted from a PDF form
    question: How do I read the answers from a PDF form that was filled out?
  - id: getTableValues
    intent: Get rows from a form table
    question: What work log entries are on a form?
  phrasing_ops: 8
  slug: autodesk-construction-cloud-forms-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attachments API from Autodesk Construction Cloud — 3 operation(s) for issue attachments.
  name: Autodesk Construction Cloud Issue Attachments API
  phrasing_intents:
  - id: add-attachments
    intent: Attach files to an issue
    question: How do I attach photos or documents to an issue in a project?
  - id: delete-attachment
    intent: Remove an attachment from an issue
    question: How do I remove a file from an issue?
  - id: get-attachments
    intent: List an issue's attachments
    question: What files are attached to an issue?
  phrasing_ops: 3
  slug: autodesk-construction-cloud-issue-attachments-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attribute Definitions API from Autodesk Construction Cloud — 1 operation(s) for issue attribute definitions.
  name: Autodesk Construction Cloud Issue Attribute Definitions API
  phrasing_intents:
  - id: getAttributeDefinitions
    intent: List issue custom attributes
    question: What custom fields are defined for issues on a project?
  phrasing_ops: 1
  slug: autodesk-construction-cloud-issue-attribute-definitions-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attribute Mappings API from Autodesk Construction Cloud — 1 operation(s) for issue attribute mappings.
  name: Autodesk Construction Cloud Issue Attribute Mappings API
  phrasing_intents:
  - id: getAttributeMappings
    intent: List issue custom attribute mappings
    question: Which custom attributes are mapped to issue categories and types on a project?
  phrasing_ops: 1
  slug: autodesk-construction-cloud-issue-attribute-mappings-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Comments API from Autodesk Construction Cloud — 1 operation(s) for issue comments.
  name: Autodesk Construction Cloud Issue Comments API
  phrasing_intents:
  - id: getComments
    intent: List comments on a project issue
    question: What has been said on a construction issue so far?
  - id: CreateComments
    intent: Comment on a project issue
    question: How do I add a comment to a construction issue?
  phrasing_ops: 2
  slug: autodesk-construction-cloud-issue-comments-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Root Cause Categories API from Autodesk Construction Cloud — 1 operation(s) for issue root cause categories.
  name: Autodesk Construction Cloud Issue Root Cause Categories API
  phrasing_intents:
  - id: getRootCauseCategories
    intent: List root cause categories for issues
    question: What root cause categories can I assign to an issue on a project?
  phrasing_ops: 1
  slug: autodesk-construction-cloud-issue-root-cause-categories-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issues Profile API from Autodesk Construction Cloud — 1 operation(s) for issues profile.
  name: Autodesk Construction Cloud Issues Profile API
  phrasing_intents:
  - id: getUserProfile
    intent: Get my permissions on an issues project
    question: What permissions do I have on an issues project?
  phrasing_ops: 1
  slug: autodesk-construction-cloud-issues-profile-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Project Users API from Autodesk Construction Cloud — 3 operation(s) for project users.
  name: Autodesk Construction Cloud Project Users API
  phrasing_intents:
  - id: getProjectUsers
    intent: List users assigned to a project
    question: Which users have been assigned to a project, and what roles do they hold?
  - id: assignProjectUser
    intent: Add a user to a project
    question: How do I add a new person to a project?
  - id: importProjectUsers
    intent: Bulk add users to a project
    question: Can I add many users to a project in one request?
  - id: getProjectUser
    intent: Get one user's project membership
    question: Has a specific user been activated on a project?
  - id: updateProjectUser
    intent: Change a user's roles or products in a project
    question: Can I change a user's roles in a project?
  - id: removeProjectUser
    intent: Remove a user from a project
    question: How do I take a person off a project?
  phrasing_ops: 6
  slug: autodesk-construction-cloud-project-users-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Retrieve form templates and their layouts and sections.
  name: Autodesk Construction Cloud Templates API
  phrasing_intents:
  - id: getFormTemplates
    intent: List form templates in a project
    question: Which form templates are available in my project?
  - id: getLayout
    intent: Get a form template's layout
    question: What sections and fields make up a form template?
  - id: getLayoutSection
    intent: Get one section of a form layout
    question: What fields are in a specific section of a form template?
  phrasing_ops: 3
  slug: autodesk-construction-cloud-templates-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The User Projects API from Autodesk Construction Cloud — 1 operation(s) for user projects.
  name: Autodesk Construction Cloud User Projects API
  phrasing_intents:
  - id: getUserProjects
    intent: List projects a user belongs to
    question: Which projects is a given user a member of in my account?
  phrasing_ops: 1
  slug: autodesk-construction-cloud-user-projects-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Retrieve weather data associated with a form.
  name: Autodesk Construction Cloud Weather API
  phrasing_intents:
  - id: getWeather
    intent: Get weather data from a form
    question: What temperature and wind conditions were recorded on a weather form?
  phrasing_ops: 1
  slug: autodesk-construction-cloud-weather-api
artifact_total: 112
asyncapis:
- description: Autodesk Construction Cloud (ACC) and APS Webhooks deliver event notifications for project activities including issue creation, document updates, RFI changes, submittal status changes, and model coord
  name: Autodesk Construction Cloud Webhooks
  slug: acc-webhooks-asyncapi
collections:
- collection_type: postman
  name: Autodesk Construction Cloud Admin Companies API
  slug: postman-autodesk-construction-cloud-companies-api
- collection_type: postman
  name: Autodesk Construction Cloud Admin Companies Issues API
  slug: postman-autodesk-construction-cloud-issues-api
- collection_type: postman
  name: Autodesk Construction Cloud Admin Companies IssueTypes API
  slug: postman-autodesk-construction-cloud-issuetypes-api
- collection_type: postman
  name: Autodesk Construction Cloud Admin Companies Projects API
  slug: postman-autodesk-construction-cloud-projects-api
- collection_type: postman
  name: Autodesk Construction Cloud Admin Companies Users API
  slug: postman-autodesk-construction-cloud-users-api
- collection_type: open
  name: Autodesk Construction Cloud Admin API
  slug: open-acc-admin
- collection_type: open
  name: Autodesk Construction Cloud Issues API
  slug: open-acc-issues
- collection_type: open
  name: Autodesk Construction Cloud Admin Companies API
  slug: open-autodesk-construction-cloud-companies-api
- collection_type: open
  name: Autodesk Construction Cloud Admin Companies Issues API
  slug: open-autodesk-construction-cloud-issues-api
- collection_type: open
  name: Autodesk Construction Cloud Admin Companies IssueTypes API
  slug: open-autodesk-construction-cloud-issuetypes-api
- collection_type: open
  name: Autodesk Construction Cloud Admin Companies Projects API
  slug: open-autodesk-construction-cloud-projects-api
- collection_type: open
  name: Autodesk Construction Cloud Admin Companies Users API
  slug: open-autodesk-construction-cloud-users-api
common:
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/rules/autodesk-construction-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/autodesk-construction-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/rules/autodesk-construction-cloud-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/autodesk-construction-cloud-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/rules/autodesk-construction-cloud-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/autodesk-construction-cloud-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/json-ld/autodesk-construction-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autodesk-construction-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/json-ld/acc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acc-context.jsonld
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/vocabulary/autodesk-construction-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autodesk-construction-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autodesk-construction-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/asyncapi/acc-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/acc-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/autodesk-construction-cloud/asyncapi/acc-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/acc-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/data-model/autodesk-construction-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autodesk-construction-cloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/autodesk-construction-cloud/changelog/autodesk-construction-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autodesk-construction-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/conventions/autodesk-construction-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autodesk-construction-cloud-conventions.yml
- group: operate
  href: https://artifacts.apis.io/autodesk-construction-cloud/lifecycle/autodesk-construction-cloud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/autodesk-construction-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/lifecycle/autodesk-construction-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autodesk-construction-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/errors/autodesk-construction-cloud-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/autodesk-construction-cloud-error-codes.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/errors/autodesk-construction-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autodesk-construction-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autodesk-construction-cloud/conformance/autodesk-construction-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autodesk-construction-cloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/autodesk-construction-cloud/overlays/autodesk-construction-cloud-construction-issues-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-construction-cloud-construction-issues-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/autodesk-construction-cloud/llms/autodesk-construction-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autodesk-construction-cloud-llms.txt
- group: build
  href: https://artifacts.apis.io/autodesk-construction-cloud/mcp/autodesk-construction-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autodesk-construction-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autodesk-construction-cloud/mcp/autodesk-construction-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autodesk-construction-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autodesk-construction-cloud/well-known/autodesk-construction-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autodesk-construction-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/autodesk-construction-cloud/hosts/autodesk-construction-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autodesk-construction-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/autodesk-construction-cloud/integrations/autodesk-construction-cloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/autodesk-construction-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autodesk-construction-cloud/vendors/autodesk-construction-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autodesk-construction-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/autodesk-construction-cloud/packages/autodesk-construction-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/autodesk-construction-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/autodesk-construction-cloud/packages/autodesk-construction-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/autodesk-construction-cloud-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: http://www.autodesk.com/company/newsroom/overview
- group: commercial
  href: https://artifacts.apis.io/autodesk-construction-cloud/plans/autodesk-construction-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autodesk-construction-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autodesk-construction-cloud/rate-limits/autodesk-construction-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autodesk-construction-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autodesk-construction-cloud/finops/autodesk-construction-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/autodesk-construction-cloud-finops.yml
- group: other
  href: https://artifacts.apis.io/autodesk-construction-cloud/capabilities/autodesk-construction-cloud-capability-edges.yml
  title: Autodesk Construction Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/autodesk-construction-cloud-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/autodesk-construction-cloud/overview
- group: agent
  href: https://artifacts.apis.io/autodesk-construction-cloud/agentic-access/autodesk-construction-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autodesk-construction-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/autodesk-construction-cloud/security/autodesk-construction-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autodesk-construction-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/autodesk-construction-cloud/authentication/autodesk-construction-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autodesk-construction-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autodesk-construction-cloud/scopes/autodesk-construction-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autodesk-construction-cloud-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autodesk-construction-cloud
- group: company
  title: ''
  type: Website
  url: https://construction.autodesk.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://construction.autodesk.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://construction.autodesk.com/blog/
- group: company
  title: ''
  type: Blog
  url: https://aps.autodesk.com/blog
- group: start
  title: ''
  type: Login
  url: https://acc.autodesk.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://construction.autodesk.com/support/
- group: learn
  title: ''
  type: Training
  url: https://learnacc.autodesk.com/
- group: auth
  title: ''
  type: Security
  url: https://www.autodesk.com/trust/overview
- group: company
  title: ''
  type: Twitter
  url: https://x.com/adsk_construct
- group: start
  title: ''
  type: Portal
  url: https://aps.autodesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aps.autodesk.com/developer/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://aps.autodesk.com/en/docs/acc/v1/tutorials/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://get-started.aps.autodesk.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autodesk.com/company/legal-notices-trademarks/terms-of-service-autodesk360-web-services/forge-platform-web-services-api-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autodesk.com/company/legal-notices-trademarks/privacy-statement
- group: operate
  title: ''
  type: StatusPage
  url: https://health.autodesk.com/
- group: operate
  title: ''
  type: Support
  url: https://aps.autodesk.com/get-help
- group: operate
  title: ''
  type: ChangeLog
  url: https://aps.autodesk.com/topics/platform-updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autodesk-platform-services
created: '2025-01-01'
description: Autodesk Construction Cloud (ACC) is Autodesk's unified construction management platform connecting workflows, teams, and data across the project lifecycle, integrating preconstruction, design collaboration, project management, cost control, and field execution. Autodesk now markets the platform as Autodesk Forma (formerly Autodesk Construction Cloud) at construction.autodesk.com. ACC provides REST APIs through Autodesk Platform Services (APS) at developer.api.autodesk.com for programmatic access to account and project administration, issues, RFIs, submittals, cost management, model coordination, webhooks, and Data Connector exports.
examples:
- key_count: 22
  name: Acc Issue Example
  slug: acc-issue-example
- key_count: 23
  name: Acc Project Example
  slug: acc-project-example
features:
- description: Programmatic management of ACC accounts, projects, users, and company settings with automation of project provisioning and user access control.
  name: Project Administration
- description: Creation, tracking, and management of construction issues, observations, punch lists, and quality control items through REST APIs.
  name: Issues and Field Management
- description: Budget tracking, contract lifecycle management, change order processing, and financial reporting for construction project portfolios.
  name: Cost Management
- description: Automated BIM coordination with clash detection, model set management, and coordination issue tracking across design disciplines.
  name: Model Coordination
- description: End-to-end management of Requests for Information and submittal review workflows with approval tracking and compliance reporting.
  name: RFI and Submittal Management
- description: Bulk extraction of project data for analytics and business intelligence, supporting scheduled and on-demand exports across all ACC modules.
  name: Data Connector
- description: Event-driven notifications via webhooks for real-time integration with external systems when project data changes in ACC.
  name: Webhooks
finops:
- has_sources: true
  method: derived
  name: Autodesk Construction Cloud Finops
  primary_unit: ''
  service_category: ''
  slug: autodesk-construction-cloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autodesk-construction-cloud.png
integrations:
- description: Full integration with the Autodesk Platform Services (APS) ecosystem including Data Management, Model Derivative, and Authentication APIs.
  name: Autodesk Platform Services
- description: Integration possibilities with Procore construction management platform for cross-platform project data synchronization.
  name: Procore
- description: Schedule data integration with Oracle Primavera P6 for project schedule management and reporting across enterprise construction portfolios.
  name: Primavera P6
- description: Enterprise ERP integration with SAP for financial data synchronization, purchase order management, and project accounting workflows.
  name: SAP
json_schemas:
- name: Autodesk Construction Cloud Issue
  property_count: 23
  slug: acc-issue
- name: Autodesk Construction Cloud Project
  property_count: 24
  slug: acc-project
- name: AccountUsersResponse
  property_count: 2
  slug: autodesk-construction-cloud-accountusersresponse
- name: attachmentspayload
  property_count: 2
  slug: autodesk-construction-cloud-attachments-payload
- name: attr_definition
  property_count: 2
  slug: autodesk-construction-cloud-attr-definition-page
- name: attr_mapping
  property_count: 2
  slug: autodesk-construction-cloud-attr-mapping-page
- name: BusinessUnitsPayload
  property_count: 1
  slug: autodesk-construction-cloud-business-units-payload
- name: BusinessUnitsResponse
  property_count: 1
  slug: autodesk-construction-cloud-business-units
- name: comment
  property_count: 10
  slug: autodesk-construction-cloud-comment
- name: CompaniesResponse
  property_count: 2
  slug: autodesk-construction-cloud-companiesresponse
- name: Error
  property_count: 3
  slug: autodesk-construction-cloud-error
- name: FormPatchPayload
  property_count: 9
  slug: autodesk-construction-cloud-form-patch-payload
- name: FormPayload
  property_count: 9
  slug: autodesk-construction-cloud-form-payload
- name: Form
  property_count: 23
  slug: autodesk-construction-cloud-form
- name: FormV2
  property_count: 26
  slug: autodesk-construction-cloud-form-v2
- name: issue_payload
  property_count: 18
  slug: autodesk-construction-cloud-issue-payload
- name: Issue
  property_count: 23
  slug: autodesk-construction-cloud-issue
- name: IssueRequest
  property_count: 9
  slug: autodesk-construction-cloud-issuerequest
- name: IssuesResponse
  property_count: 2
  slug: autodesk-construction-cloud-issuesresponse
- name: IssueType
  property_count: 5
  slug: autodesk-construction-cloud-issuetype
- name: IssueUpdateRequest
  property_count: 6
  slug: autodesk-construction-cloud-issueupdaterequest
- name: Pagination
  property_count: 4
  slug: autodesk-construction-cloud-pagination
- name: ProjectPatch
  property_count: 22
  slug: autodesk-construction-cloud-project-patch
- name: ProjectPayload
  property_count: 27
  slug: autodesk-construction-cloud-project-payload
- name: Project
  property_count: 24
  slug: autodesk-construction-cloud-project
- name: ProjectUserResponse
  property_count: 28
  slug: autodesk-construction-cloud-project-user-details
- name: ProjectUser
  property_count: 27
  slug: autodesk-construction-cloud-project-user
- name: ProjectRequest
  property_count: 11
  slug: autodesk-construction-cloud-projectrequest
- name: ProjectResponse
  property_count: 1
  slug: autodesk-construction-cloud-projectresponse
- name: ProjectsResponse
  property_count: 2
  slug: autodesk-construction-cloud-projectsresponse
- name: ProjectUpdateRequest
  property_count: 4
  slug: autodesk-construction-cloud-projectupdaterequest
- name: ProjectUser
  property_count: 10
  slug: autodesk-construction-cloud-projectuser
- name: ProjectUserRequest
  property_count: 3
  slug: autodesk-construction-cloud-projectuserrequest
- name: ProjectUsersResponse
  property_count: 2
  slug: autodesk-construction-cloud-projectusersresponse
- name: root-cause-categories-page
  property_count: 2
  slug: autodesk-construction-cloud-root-cause-categories-page
- name: SectionDetail
  property_count: 4
  slug: autodesk-construction-cloud-section-detail
- name: UserProjectsPage
  property_count: 2
  slug: autodesk-construction-cloud-user-projects-page
- name: User
  property_count: 27
  slug: autodesk-construction-cloud-user
- name: Weather
  property_count: 7
  slug: autodesk-construction-cloud-weather
json_structures:
- name: Acc Issue Structure
  property_count: 21
  slug: acc-issue-structure
- name: Acc Project Structure
  property_count: 23
  slug: acc-project-structure
- name: Autodesk Construction Cloud Structure
  property_count: 0
  slug: autodesk-construction-cloud-structure
jsonld:
- class_count: 0
  name: Acc Context
  property_count: 3
  slug: acc-context
- class_count: 120
  name: Autodesk Construction Cloud Context
  property_count: 298
  slug: autodesk-construction-cloud-context
layout: provider
mcp_servers:
- description: Autodesk does not publish a hosted (remote) MCP server for Autodesk Construction Cloud (ACC, renamed as part of Autodesk Forma in 2026). Autodesk's first "Autodesk Public MCPs" announced at DevCon 202
  name: Autodesk Construction Cloud MCP
  slug: aps-mcp-server-nodejs
modified: '2026-11-11'
name: Autodesk Construction Cloud
nav: Providers
network: true
overview: 'Autodesk Construction Cloud publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Companies API, Issues API, Projects API, and 20 more. Tagged areas include Construction, BIM, Project Management, AEC, and CAD.


  The Autodesk Construction Cloud catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 3 Spectral governance rulesets.


  Autodesk Construction Cloud''s developer surface includes changelog, authentication, pricing, engineering blog, training material, developer portal, documentation, and 50 more developer resources.'
plans:
- name: Autodesk Construction Cloud Plans Pricing
  plan_count: 3
  slug: autodesk-construction-cloud-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Autodesk Construction Cloud Rate Limits
  slug: autodesk-construction-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Autodesk Construction Cloud — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: autodesk-construction-cloud-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Autodesk Construction Cloud — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: autodesk-construction-cloud-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Autodesk Construction Cloud API Rules
  rule_count: 63
  severity_counts:
    error: 41
    hint: 0
    info: 9
    warn: 13
  slug: autodesk-construction-cloud-rules
scopes:
- name: Autodesk Construction Cloud Scopes
  scope_count: 16
  slug: autodesk-construction-cloud-scopes
  summary_line: 16 scopes · clientCredentials/implicit/authorizationCode
score:
  band: exemplar
  composite: 72.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 66.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.14
  coverage:
    artifact_dirs: 42
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 77.6
    developer_ergonomics: 65.7
    discoverability: 78.3
    operational_transparency: 85.7
  previous_composite: 72.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 77.8
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/autodesk-construction-cloud/autodesk-construction-cloud-2026-06-20T172629.png
security:
- kind: authentication
  name: Autodesk Construction Cloud Authentication
  slug: autodesk-construction-cloud-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: Autodesk Construction Cloud Domain Security
  slug: autodesk-construction-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: create-and-track-an-issue
  slug: autodesk-construction-cloud-create-and-track-an-issue
  url: https://artifacts.apis.io/autodesk-construction-cloud/skills/autodesk-construction-cloud-create-and-track-an-issue.md
- name: fill-in-a-form
  slug: autodesk-construction-cloud-fill-in-a-form
  url: https://artifacts.apis.io/autodesk-construction-cloud/skills/autodesk-construction-cloud-fill-in-a-form.md
- name: set-up-a-project-team
  slug: autodesk-construction-cloud-set-up-a-project-team
  url: https://artifacts.apis.io/autodesk-construction-cloud/skills/autodesk-construction-cloud-set-up-a-project-team.md
slug: autodesk-construction-cloud
tags:
- Construction
- BIM
- Project Management
- AEC
- CAD
- Architecture
- Engineering
- Field Management
- Construction Technology
use_cases:
- description: Connecting ACC cost management and project data with enterprise ERP systems for unified financial reporting and project accounting.
  name: ERP Integration
- description: Automating BIM coordination workflows including clash detection review, model set updates, and coordination issue resolution across teams.
  name: BIM Workflow Automation
- description: Building custom dashboards and reports using the Data Connector API to aggregate project data across issues, RFIs, submittals, and costs.
  name: Construction Project Reporting
- description: Integrating ACC issues and punch list management with mobile field apps, IoT sensors, and safety management platforms.
  name: Field Management Integration
- description: Automating RFI and submittal routing, review reminders, and approval tracking to reduce administrative burden on project document control teams.
  name: Document Control Automation
website: https://construction.autodesk.com/
---
