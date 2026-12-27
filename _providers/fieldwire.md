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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Fieldwire Agentic Access
  operation_count: 43
  slug: fieldwire-agentic-access
  summary_line: 43 operations · 19 acting
api_count: 6
apis:
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: declared
  description: Actual cost entries logged against budget lines.
  name: Fieldwire Actual Costs API
  phrasing_intents:
  - id: getActualCostsInProject
    intent: List actual costs on a project
    question: What actual costs have been recorded on a project?
  - id: createActualCostInProject
    intent: Record an actual cost on a project
    question: How do I record a real cost, like a purchase, on a project?
  phrasing_ops: 2
  slug: fieldwire-actual-costs-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: declared
  description: Refresh-token / JWT exchange and session management.
  name: Fieldwire Authentication API
  phrasing_intents:
  - id: getApiKeyJwt
    intent: Exchange an API key for a JWT access token
    question: How do I turn my long-lived API key into a short-lived JWT for the Fieldwire API?
  phrasing_ops: 1
  slug: fieldwire-authentication-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Project budget line items tied to tier cost codes.
  name: Fieldwire Budget Line Items API
  phrasing_intents:
  - id: getBudgetLineItemsInProject
    intent: List a project's budget line items
    question: What line items are in my project budget?
  - id: createBudgetLineItemInProject
    intent: Add a budget line item
    question: How do I add a line item to a project budget?
  phrasing_ops: 2
  slug: fieldwire-budget-line-items-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: BIM and BIM versions attached to a project.
  name: Fieldwire Building Information Models API
  phrasing_intents:
  - id: getBuildingInformationModelsInProject
    intent: List a project's BIM models
    question: Which Building Information Models are attached to a project?
  phrasing_ops: 1
  slug: fieldwire-building-information-models-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Project change orders that adjust scope and budget.
  name: Fieldwire Change Orders API
  phrasing_intents:
  - id: getChangeOrdersInProject
    intent: List change orders in a project
    question: What change orders have been issued on a project?
  - id: createChangeOrderInProject
    intent: Create a change order on a project
    question: How do I issue a change order for a project?
  phrasing_ops: 2
  slug: fieldwire-change-orders-api
- baseURL: https://client-api.super.fieldwire.com
  baseurl_source: spec
  description: Account-level custom stamps used on markups across projects.
  name: Fieldwire Custom Stamps API
  phrasing_intents:
  - id: getAccountCustomStamps
    intent: List account custom stamps
    question: Which custom stamps are available to my account?
  - id: createAccountCustomStamp
    intent: Create an account custom stamp
    question: How do I upload a custom stamp for my account?
  phrasing_ops: 2
  slug: fieldwire-custom-stamps-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Inputs (text, number, photo, signature, choice, etc.) inside a section.
  name: Fieldwire Form Inputs API
  phrasing_intents:
  - id: getFormTemplateSectionInputs
    intent: List inputs in a form template section
    question: What inputs are in a specific section of a saved form template?
  - id: createFormTemplateSectionInput
    intent: Add an input to a form template section
    question: How do I add a new field to a section of a form template?
  phrasing_ops: 2
  slug: fieldwire-form-inputs-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Captured form responses per project.
  name: Fieldwire Form Records API
  phrasing_intents:
  - id: getFormsInProject
    intent: List forms in a project
    question: Which forms have been created in a project?
  - id: createFormInProject
    intent: Create a form in a project
    question: How do I create a new form in a project from a form template?
  - id: getFormById
    intent: Get a form record with its sections and signatures
    question: How do I read one form record with all its section values and signatures?
  phrasing_ops: 3
  slug: fieldwire-form-records-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Section structure within a form template.
  name: Fieldwire Form Sections API
  phrasing_intents:
  - id: getFormTemplateSections
    intent: List sections in a form template
    question: What sections make up a form template?
  - id: createFormTemplateSection
    intent: Add a section to a form template
    question: How do I add a new section to a form template?
  phrasing_ops: 2
  slug: fieldwire-form-sections-api
- baseURL: https://client-api.super.fieldwire.com
  baseurl_source: spec
  description: Account-level form template lifecycle, duplication, and transfer.
  name: Fieldwire Form Templates API
  phrasing_intents:
  - id: getAccountFormTemplates
    intent: List account form templates
    question: Which form templates are published at the account level?
  - id: createAccountFormTemplate
    intent: Create an account form template
    question: How do I create a reusable form template for my whole account?
  - id: getAccountFormTemplateById
    intent: Get an account form template
    question: How do I fetch one account form template by ID?
  - id: updateAccountFormTemplateById
    intent: Update an account form template
    question: Can I rename or unpublish an account form template?
  phrasing_ops: 4
  slug: fieldwire-form-templates-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Single and multi-hyperlink jumps between sheets.
  name: Fieldwire Hyperlinks API
  phrasing_intents:
  - id: getHyperlinksInProject
    intent: List hyperlinks in a project
    question: Which hyperlinks are attached to sheets in my project?
  phrasing_ops: 1
  slug: fieldwire-hyperlinks-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Requests for Information lifecycle.
  name: Fieldwire RFIs API
  phrasing_intents:
  - id: getRfisInProject
    intent: List RFIs in a project
    question: What RFIs are open on a construction project?
  - id: createRfiInProject
    intent: Open a new RFI
    question: How do I open a new request for information on a project?
  - id: getRfiById
    intent: Get an RFI
    question: What is the status of a specific RFI?
  - id: updateRfiById
    intent: Answer or update an RFI
    question: How do I answer an RFI that has been sent?
  phrasing_ops: 4
  slug: fieldwire-rfis-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Sheet upload and version management.
  name: Fieldwire Sheets API
  phrasing_intents:
  - id: getSheetsInProject
    intent: List sheets in a project
    question: What sheets are in a project?
  - id: createSheetInProject
    intent: Register a new sheet version
    question: How do I register a new version of a sheet?
  phrasing_ops: 2
  slug: fieldwire-sheets-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Specification sections used to organise submittals.
  name: Fieldwire Spec Sections API
  phrasing_intents:
  - id: getSpecSectionsInProject
    intent: List spec sections in a project
    question: What specification sections are in a construction project?
  phrasing_ops: 1
  slug: fieldwire-spec-sections-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Submittal lifecycle, approvals, and types.
  name: Fieldwire Submittals API
  phrasing_intents:
  - id: getSubmittalsInProject
    intent: List submittals in a project
    question: What submittals are open on a construction project?
  - id: createSubmittalInProject
    intent: Create a submittal in a project
    question: How do I log a new submittal on a project?
  phrasing_ops: 2
  slug: fieldwire-submittals-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Webhook subscription lifecycle.
  name: Fieldwire Subscriptions API
  phrasing_intents:
  - id: getSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my account?
  - id: createSubscription
    intent: Create a webhook subscription
    question: How do I get Fieldwire events delivered to my server in real time?
  - id: getSubscriptionById
    intent: Get a webhook subscription
    question: What URL and filters does one webhook subscription use?
  - id: updateSubscriptionById
    intent: Update a webhook subscription
    question: Can I change the URL a webhook subscription posts to?
  - id: deleteSubscriptionById
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription from receiving events?
  phrasing_ops: 5
  slug: fieldwire-subscriptions-api
- baseURL: https://client-api.super.fieldwire.com
  baseurl_source: spec
  description: Account-level user, role, and permission management.
  name: Fieldwire Users API
  phrasing_intents:
  - id: getAccountUsers
    intent: List users in my account
    question: Who are the users on my Fieldwire account?
  - id: getAccountUserById
    intent: Get an account user
    question: How do I look up one user on my account by ID?
  - id: updateAccountUserById
    intent: Change a user's role or status
    question: Can I change a user's role or deactivate them?
  phrasing_ops: 3
  slug: fieldwire-users-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: declared
  description: Floorplan lifecycle, hierarchy, and collections.
  name: Fieldwire Floor Plans API
  phrasing_intents:
  - id: getFloorplansInProject
    intent: List floorplans in a project
    question: Which floorplans are in my project?
  - id: createFloorplanInProject
    intent: Create a floorplan
    question: How do I add a new floorplan to a project?
  - id: getFloorplanById
    intent: Get a floorplan
    question: What are the details of one floorplan?
  - id: updateFloorplanById
    intent: Rename or move a floorplan
    question: Can I rename a floorplan?
  phrasing_ops: 4
  slug: fieldwire-floor-plans-api
artifact_total: 133
asyncapis:
- description: Outbound webhook events delivered by Fieldwire to subscriber `post_url` endpoints. Subscribers register through the Webhooks REST API; Fieldwire POSTs JSON payloads describing entity changes (created,
  name: Fieldwire Webhooks
  slug: fieldwire-webhooks-asyncapi
collections:
- collection_type: postman
  name: Fieldwire Account Actual Costs API
  slug: postman-fieldwire-actual-costs-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Attachments API
  slug: postman-fieldwire-attachments-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Authentication API
  slug: postman-fieldwire-authentication-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Bubbles API
  slug: postman-fieldwire-bubbles-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Budget Line Items API
  slug: postman-fieldwire-budget-line-items-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Building Information Models API
  slug: postman-fieldwire-building-information-models-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Change Orders API
  slug: postman-fieldwire-change-orders-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Custom Stamps API
  slug: postman-fieldwire-custom-stamps-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Floorplans API
  slug: postman-fieldwire-floorplans-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Form Inputs API
  slug: postman-fieldwire-form-inputs-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Form Records API
  slug: postman-fieldwire-form-records-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Form Sections API
  slug: postman-fieldwire-form-sections-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Form Templates API
  slug: postman-fieldwire-form-templates-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Hyperlinks API
  slug: postman-fieldwire-hyperlinks-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Markups API
  slug: postman-fieldwire-markups-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Project Stats API
  slug: postman-fieldwire-project-stats-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Project Teams API
  slug: postman-fieldwire-project-teams-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Project Users API
  slug: postman-fieldwire-project-users-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Projects API
  slug: postman-fieldwire-projects-api
- collection_type: postman
  name: Fieldwire Account Actual Costs RFIs API
  slug: postman-fieldwire-rfis-api
- collection_type: postman
  name: Fieldwire Account Actual Costs S3 Tokens API
  slug: postman-fieldwire-s3-tokens-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Sheets API
  slug: postman-fieldwire-sheets-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Spec Sections API
  slug: postman-fieldwire-spec-sections-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Submittals API
  slug: postman-fieldwire-submittals-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Subscriptions API
  slug: postman-fieldwire-subscriptions-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Task Check Items API
  slug: postman-fieldwire-task-check-items-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Task Relations API
  slug: postman-fieldwire-task-relations-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Tasks API
  slug: postman-fieldwire-tasks-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Users API
  slug: postman-fieldwire-users-api
- collection_type: open
  name: Fieldwire Account API
  slug: open-fieldwire-account-api
- collection_type: open
  name: Fieldwire Account Actual Costs API
  slug: open-fieldwire-actual-costs-api
- collection_type: open
  name: Fieldwire Account Actual Costs Attachments API
  slug: open-fieldwire-attachments-api
- collection_type: open
  name: Fieldwire Account Actual Costs Authentication API
  slug: open-fieldwire-authentication-api
- collection_type: open
  name: Fieldwire Account Actual Costs Bubbles API
  slug: open-fieldwire-bubbles-api
- collection_type: open
  name: Fieldwire Account Actual Costs Budget Line Items API
  slug: open-fieldwire-budget-line-items-api
- collection_type: open
  name: Fieldwire Account Actual Costs Building Information Models API
  slug: open-fieldwire-building-information-models-api
- collection_type: open
  name: Fieldwire Account Actual Costs Change Orders API
  slug: open-fieldwire-change-orders-api
- collection_type: open
  name: Fieldwire Account Actual Costs Custom Stamps API
  slug: open-fieldwire-custom-stamps-api
- collection_type: open
  name: Fieldwire Project Financials API
  slug: open-fieldwire-financials-api
- collection_type: open
  name: Fieldwire Account Actual Costs Floorplans API
  slug: open-fieldwire-floorplans-api
- collection_type: open
  name: Fieldwire Account Actual Costs Form Inputs API
  slug: open-fieldwire-form-inputs-api
- collection_type: open
  name: Fieldwire Account Actual Costs Form Records API
  slug: open-fieldwire-form-records-api
- collection_type: open
  name: Fieldwire Account Actual Costs Form Sections API
  slug: open-fieldwire-form-sections-api
- collection_type: open
  name: Fieldwire Account Actual Costs Form Templates API
  slug: open-fieldwire-form-templates-api
- collection_type: open
  name: Fieldwire Forms API
  slug: open-fieldwire-forms-api
- collection_type: open
  name: Fieldwire Account Actual Costs Hyperlinks API
  slug: open-fieldwire-hyperlinks-api
- collection_type: open
  name: Fieldwire Account Actual Costs Markups API
  slug: open-fieldwire-markups-api
- collection_type: open
  name: Fieldwire Plans and Sheets API
  slug: open-fieldwire-plans-api
- collection_type: open
  name: Fieldwire Account Actual Costs Project Stats API
  slug: open-fieldwire-project-stats-api
- collection_type: open
  name: Fieldwire Account Actual Costs Project Teams API
  slug: open-fieldwire-project-teams-api
- collection_type: open
  name: Fieldwire Account Actual Costs Project Users API
  slug: open-fieldwire-project-users-api
- collection_type: open
  name: Fieldwire Account Actual Costs Projects API
  slug: open-fieldwire-projects-api
- collection_type: open
  name: Fieldwire Account Actual Costs RFIs API
  slug: open-fieldwire-rfis-api
- collection_type: open
  name: Fieldwire RFIs and Submittals API
  slug: open-fieldwire-rfis-submittals-api
- collection_type: open
  name: Fieldwire Account Actual Costs S3 Tokens API
  slug: open-fieldwire-s3-tokens-api
- collection_type: open
  name: Fieldwire Account Actual Costs Sheets API
  slug: open-fieldwire-sheets-api
- collection_type: open
  name: Fieldwire Account Actual Costs Spec Sections API
  slug: open-fieldwire-spec-sections-api
- collection_type: open
  name: Fieldwire Account Actual Costs Submittals API
  slug: open-fieldwire-submittals-api
- collection_type: open
  name: Fieldwire Account Actual Costs Subscriptions API
  slug: open-fieldwire-subscriptions-api
- collection_type: open
  name: Fieldwire Account Actual Costs Task Check Items API
  slug: open-fieldwire-task-check-items-api
- collection_type: open
  name: Fieldwire Account Actual Costs Task Relations API
  slug: open-fieldwire-task-relations-api
- collection_type: open
  name: Fieldwire Account Actual Costs Tasks API
  slug: open-fieldwire-tasks-api
- collection_type: open
  name: Fieldwire Account Actual Costs Users API
  slug: open-fieldwire-users-api
- collection_type: open
  name: Fieldwire Webhooks API
  slug: open-fieldwire-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/fieldwire/rate-limits/fieldwire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fieldwire-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/rules/fieldwire-rules.yml
  title: ''
  type: Spectral
  url: rules/fieldwire-rules.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/rules/fieldwire-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fieldwire-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/rules/fieldwire-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fieldwire-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/json-ld/fieldwire-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fieldwire-context.jsonld
- group: design
  href: https://artifacts.apis.io/fieldwire/vocabulary/fieldwire-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fieldwire-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fieldwire/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/asyncapi/fieldwire-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/fieldwire-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/data-model/fieldwire-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fieldwire-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fieldwire/changelog/fieldwire-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fieldwire-changelog.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/conventions/fieldwire-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fieldwire-conventions.yml
- group: operate
  href: https://artifacts.apis.io/fieldwire/lifecycle/fieldwire-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fieldwire-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/lifecycle/fieldwire-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fieldwire-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/errors/fieldwire-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fieldwire-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fieldwire/conformance/fieldwire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fieldwire-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fieldwire/llms/fieldwire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fieldwire-llms.txt
- group: agent
  href: https://artifacts.apis.io/fieldwire/well-known/fieldwire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fieldwire-well-known.yml
- group: other
  href: https://artifacts.apis.io/fieldwire/hosts/fieldwire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fieldwire-hosts.yml
- group: other
  href: https://artifacts.apis.io/fieldwire/vendors/fieldwire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fieldwire-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fieldwire.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.fieldwire.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.fieldwire.com/reference
- group: commercial
  href: https://artifacts.apis.io/fieldwire/plans/fieldwire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fieldwire-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/fieldwire/finops/fieldwire-finops.yml
  title: ''
  type: FinOps
  url: finops/fieldwire-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.fieldwire.com/
- group: other
  href: https://artifacts.apis.io/fieldwire/capabilities/fieldwire-capability-edges.yml
  title: Fieldwire Business Capability Map
  type: CapabilityMap
  url: capabilities/fieldwire-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fieldwire/overview
- group: agent
  href: https://artifacts.apis.io/fieldwire/agentic-access/fieldwire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fieldwire-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fieldwire/security/fieldwire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fieldwire-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fieldwire/authentication/fieldwire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fieldwire-authentication.yml
- group: start
  title: Fieldwire
  type: Portal
  url: https://www.fieldwire.com
- group: docs
  title: Fieldwire Developer Portal
  type: Documentation
  url: https://developers.fieldwire.com
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://developers.fieldwire.com/docs/getting-started
- group: auth
  title: Authentication
  type: Authentication
  url: https://developers.fieldwire.com/docs/authentication
- group: operate
  title: Rate Limiting
  type: RateLimits
  url: https://developers.fieldwire.com/docs/rate-limiting
- group: docs
  title: Pagination
  type: Documentation
  url: https://developers.fieldwire.com/docs/pagination
- group: docs
  title: Filtering
  type: Documentation
  url: https://developers.fieldwire.com/docs/filtering
- group: design
  title: Versioning
  type: Versioning
  url: https://developers.fieldwire.com/docs/versioning
- group: operate
  title: API FAQ
  type: FAQ
  url: https://developers.fieldwire.com/docs/frequently-asked-questions
- group: operate
  title: API Changelog
  type: ChangeLog
  url: https://developers.fieldwire.com/changelog
- group: other
  title: API Changelog RSS
  type: RSS
  url: https://developers.fieldwire.com/changelog.rss
- group: operate
  title: Product Changelog
  type: ChangeLog
  url: https://www.fieldwire.com/changelog/
- group: operate
  title: Fieldwire Status
  type: StatusPage
  url: https://status.fieldwire.com/
- group: operate
  title: Help Center
  type: Support
  url: https://help.fieldwire.com/hc/en-us
- group: docs
  title: Introduction to the Fieldwire API
  type: Documentation
  url: https://help.fieldwire.com/hc/en-us/articles/205097173-Introduction-to-the-Fieldwire-API
- group: docs
  title: Integrations
  type: Documentation
  url: https://www.fieldwire.com/integrations/
- group: docs
  title: Fieldwire API Integration Page
  type: Documentation
  url: https://www.fieldwire.com/integrations/fieldwire/api/
- group: build
  title: Fieldwire on GitHub
  type: GitHubOrganization
  url: https://github.com/Fieldwire
- group: build
  title: Ruby Sample Client
  type: SDKs
  url: https://github.com/Fieldwire/fieldwire_ruby_sample
- group: build
  title: Java Sample Client
  type: SDKs
  url: https://github.com/Fieldwire/fieldwire_java_sample
- group: commercial
  title: Fieldwire Pricing
  type: Pricing
  url: https://www.fieldwire.com/pricing/
- group: commercial
  title: Plans
  type: Plans
  url: https://www.fieldwire.com/pricing/
- group: docs
  title: About Fieldwire
  type: Documentation
  url: https://www.fieldwire.com/about/
- group: auth
  title: Security
  type: Security
  url: https://www.fieldwire.com/security/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.fieldwire.com/privacy/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.fieldwire.com/terms/
- group: company
  title: Fieldwire on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/fieldwire
- group: company
  title: Fieldwire on X
  type: Twitter
  url: https://twitter.com/Fieldwire
- group: learn
  title: Fieldwire on YouTube
  type: YouTube
  url: https://www.youtube.com/@fieldwire
- group: docs
  title: Hilti (Parent Company)
  type: Documentation
  url: https://www.hilti.com
coverage:
  checked: '2026-12-09'
  detail: API documentation requires an API token for access, returning 401 on unauthenticated calls.
  evidence:
  - status: 200
    url: https://developers.fieldwire.com/docs/authentication
  reason: auth-required
  state: gated
created: '2026-05-25'
description: Fieldwire, a Hilti company, provides a comprehensive construction field‑management platform that streamlines project coordination, task tracking, and on‑site communication. Its robust API enables developers to integrate plans, drawings, punch lists, forms, change orders, budgeting, actual cost tracking, BIM models, and team management into custom workflows, supporting seamless data exchange across construction teams and software ecosystems.
examples:
- key_count: 4
  name: Fieldwire Create Task Example
  slug: fieldwire-create-task-example
finops:
- has_sources: true
  method: derived
  name: Fieldwire Finops
  primary_unit: user / month billed annually
  service_category: ''
  slug: fieldwire-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fieldwire.png
json_schemas:
- name: AccountUser
  property_count: 8
  slug: fieldwire-account-user
- name: AccountUserUpdate
  property_count: 4
  slug: fieldwire-account-user-update
- name: ActualCostCreate
  property_count: 5
  slug: fieldwire-actual-cost-create
- name: ActualCost
  property_count: 7
  slug: fieldwire-actual-cost
- name: BudgetLineItemCreate
  property_count: 4
  slug: fieldwire-budget-line-item-create
- name: BudgetLineItem
  property_count: 8
  slug: fieldwire-budget-line-item
- name: BuildingInformationModel
  property_count: 6
  slug: fieldwire-building-information-model
- name: ChangeOrderCreate
  property_count: 4
  slug: fieldwire-change-order-create
- name: ChangeOrder
  property_count: 11
  slug: fieldwire-change-order
- name: CustomStamp
  property_count: 5
  slug: fieldwire-custom-stamp
- name: FloorplanCreate
  property_count: 3
  slug: fieldwire-floorplan-create
- name: Floorplan
  property_count: 9
  slug: fieldwire-floorplan
- name: FloorplanUpdate
  property_count: 3
  slug: fieldwire-floorplan-update
- name: FormRecordCreate
  property_count: 2
  slug: fieldwire-form-record-create
- name: FormRecordFull
  property_count: 8
  slug: fieldwire-form-record-full
- name: FormRecord
  property_count: 7
  slug: fieldwire-form-record
- name: FormTemplateInput
  property_count: 7
  slug: fieldwire-form-template-input
- name: FormTemplate
  property_count: 7
  slug: fieldwire-form-template
- name: FormTemplateSection
  property_count: 5
  slug: fieldwire-form-template-section
- name: Hyperlink
  property_count: 5
  slug: fieldwire-hyperlink
- name: JwtRequest
  property_count: 1
  slug: fieldwire-jwt-request
- name: JwtResponse
  property_count: 2
  slug: fieldwire-jwt-response
- name: RfiCreate
  property_count: 6
  slug: fieldwire-rfi-create
- name: Rfi
  property_count: 13
  slug: fieldwire-rfi
- name: RfiUpdate
  property_count: 7
  slug: fieldwire-rfi-update
- name: SheetCreate
  property_count: 4
  slug: fieldwire-sheet-create
- name: Sheet
  property_count: 10
  slug: fieldwire-sheet
- name: SpecSection
  property_count: 6
  slug: fieldwire-spec-section
- name: SubmittalCreate
  property_count: 5
  slug: fieldwire-submittal-create
- name: Submittal
  property_count: 11
  slug: fieldwire-submittal
- name: SubscriptionCreate
  property_count: 6
  slug: fieldwire-subscription-create
- name: Subscription
  property_count: 9
  slug: fieldwire-subscription
- name: SubscriptionUpdate
  property_count: 6
  slug: fieldwire-subscription-update
- name: Fieldwire Task
  property_count: 18
  slug: fieldwire-task
jsonld:
- class_count: 0
  name: Fieldwire Context
  property_count: 9
  slug: fieldwire-context
layout: provider
modified: '2026-09-15'
name: Fieldwire
nav: Providers
network: true
overview: 'Fieldwire publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Actual Costs API, Authentication API, Budget Line Items API, and 15 more. Tagged areas include Construction, Construction Technology, Field Management, Punch List, and Plans.


  The Fieldwire catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Fieldwire''s developer surface includes changelog, engineering blog, API reference, authentication, developer portal, documentation, getting-started guide, and 53 more developer resources.'
plans:
- name: Fieldwire Plans Pricing
  plan_count: 5
  slug: fieldwire-plans-pricing
- name: Fieldwire Price Estimates
  plan_count: 0
  slug: fieldwire-price-estimates
random_paper: 35
rate_limits:
- limit_count: 1
  name: Fieldwire Rate Limits
  slug: fieldwire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Fieldwire — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: fieldwire-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fieldwire — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fieldwire-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Fieldwire API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: fieldwire-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.21
  coverage:
    artifact_dirs: 41
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 67.0
    developer_ergonomics: 65.7
    discoverability: 71.4
    operational_transparency: 61.9
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fieldwire/fieldwire-2026-06-20T181155.png
security:
- kind: authentication
  name: Fieldwire Authentication
  slug: fieldwire-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fieldwire Domain Security
  slug: fieldwire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: fieldwire-create-and-get-form
  slug: fieldwire-create-and-get-form
  url: https://artifacts.apis.io/fieldwire/skills/fieldwire-create-and-get-form.md
- name: fieldwire-create-and-retrieve-rfi
  slug: fieldwire-create-and-retrieve-rfi
  url: https://artifacts.apis.io/fieldwire/skills/fieldwire-create-and-retrieve-rfi.md
- name: fieldwire-manage-subscriptions
  slug: fieldwire-manage-subscriptions
  url: https://artifacts.apis.io/fieldwire/skills/fieldwire-manage-subscriptions.md
- name: fieldwire-submittals-create-and-list
  slug: fieldwire-submittals-create-and-list
  url: https://artifacts.apis.io/fieldwire/skills/fieldwire-submittals-create-and-list.md
slug: fieldwire
tags:
- Construction
- Construction Technology
- Field Management
- Punch List
- Plans
- Drawings
- BIM
- Forms
- Inspection
- Project Management
- Hilti
- Field Operations
- API
- Software
website: https://www.fieldwire.com/
---
