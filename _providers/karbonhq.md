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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Karbon Agentic Access
  operation_count: 77
  slug: karbonhq-agentic-access
  summary_line: 77 operations · 34 acting
api_count: 1
apis:
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: List and view an Invoice and associated line items
  name: Karbon Billing API
  phrasing_intents:
  - id: getInvoices
    intent: List invoices
    question: Which invoices have been sent to my customers?
  - id: getInvoiceByKey
    intent: Get an invoice and its payment link
    question: Where can a customer pay an invoice?
  - id: getPayments
    intent: List payments
    question: What payments have been received?
  - id: createManualPayment
    intent: Record a manual payment against an invoice
    question: How do I record a payment a customer paid by bank transfer?
  - id: deleteManualPayment
    intent: Delete a manual payment
    question: Can I remove a manual payment I recorded by mistake?
  - id: reverseManualPayment
    intent: Reverse a manual payment
    question: How do I refund a manual payment?
  - id: getPaymentByPaymentKey
    intent: Get a payment
    question: What is the amount and date of a specific payment?
  - id: createExpense
    intent: Record an expense against a timeline item
    question: How do I record time spent on a client project as an expense?
  phrasing_ops: 8
  slug: karbonhq-billing-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: View or update the Business Card attached to a Contact and/or Organization
  name: Karbon Business Cards API
  phrasing_intents:
  - id: getBusinessCardByKey
    intent: Get a business card
    question: What does a business card contain?
  - id: updateBusinessCardByKey
    intent: Update a business card
    question: How do I change the email addresses on a business card?
  phrasing_ops: 2
  slug: karbonhq-business-cards-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Create a client group to manage related contacts, create work for them, and see all related jobs in a single view. [Read more](https://help.karbonhq.com/en/articles/5880261-manage-a-client-group)
  name: Karbon Client Groups API
  phrasing_intents:
  - id: getClientGroups
    intent: List client groups
    question: Which client groups exist in my tenant?
  - id: createClientGroup
    intent: Create a client group
    question: How do I create a new client group?
  - id: getClientGroupByUDI
    intent: Get a client group by user-defined ID
    question: How do I look up a client group using my own unique identifier?
  - id: getClientGroupByID
    intent: Get a client group by key
    question: What are the details of a client group given its key?
  - id: putClientGroupByID
    intent: Replace a client group's full details
    question: How do I overwrite all fields of a client group at once?
  - id: patchClientGroupByID
    intent: Rename a client group
    question: Can I change just the name of a client group?
  phrasing_ops: 6
  slug: karbonhq-client-groups-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Use comments on tasks to add notes or bring a colleague into the conversation to collaborate on the task. [Read more](https://help.karbonhq.com/en/articles/2111192-comment-and-collaborate-on-a-task)
  name: Karbon Comments API
  phrasing_intents:
  - id: getComment
    intent: Get a comment by its key
    question: How do I fetch the text of a comment when I have its comment key?
  phrasing_ops: 1
  slug: karbonhq-comments-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Manage your contacts and get the full overview over clients, whether they are individuals or organizations. [Read more](https://help.karbonhq.com/en/articles/5708609-overview-of-contacts)
  name: Karbon Contacts API
  phrasing_intents:
  - id: getAllContacts
    intent: List contacts
    question: How do I list all the contacts in my tenant?
  - id: createContact
    intent: Create a contact
    question: How do I add a new client contact to the system?
  - id: getContactByUDI
    intent: Look up a contact by user-defined ID
    question: How do I find a contact using the user-defined identifier I set?
  - id: getContactByID
    intent: Get a contact by key
    question: How do I fetch a contact's details from its contact key?
  - id: putContactByID
    intent: Replace a contact's full details
    question: How do I fully replace a contact's details with a new record?
  - id: patchContactsByID
    intent: Change a contact's name or title
    question: How do I change only a contact's first name or salutation?
  phrasing_ops: 6
  slug: karbonhq-contacts-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Endpoints to manage Custom Fields on Contacts and Organizations in Karbon, refer to the Karbon help and support content for more information on [creating custom fields](https://help.karbonhq.com/en/ar
  name: Karbon Custom Fields API
  phrasing_intents:
  - id: GetCustomFieldDefinitions
    intent: List custom fields in the account
    question: What custom fields have been created in my Karbon account?
  - id: CreateCustomFieldDefinition
    intent: Create a custom field
    question: How do I add a new custom field to contacts or organizations?
  - id: DeleteCustomFieldDefinition
    intent: Delete a custom field definition
    question: How do I remove a custom field I no longer use?
  - id: GetCustomFieldValues
    intent: Get custom field values for a contact or organization
    question: What custom field values are set on a contact or organization?
  - id: UpdateCustomFieldValues
    intent: Replace custom field values for an entity
    question: How do I update the custom field values on a contact or organization?
  phrasing_ops: 5
  slug: karbonhq-custom-fields-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Estimate and track time to understand jobs that are on-budget, allocate resources, and uncover performance insights to transform your firm. [Read more](https://help.karbonhq.com/en/articles/4439115-ov
  name: Karbon Estimate Summaries API
  phrasing_intents:
  - id: getEstimateSummariesByWorkItemKey
    intent: List estimate summaries for a work item
    question: What estimates are on a work item?
  - id: getEstimateSummaryByKey
    intent: Get one estimate summary on a work item
    question: How do I read a single estimate summary on a task?
  - id: updateEstimateSummary
    intent: Update an estimate summary on a work item
    question: How do I change the estimated minutes or amount on a task?
  phrasing_ops: 3
  slug: karbonhq-estimate-summaries-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Handle files and attachments. [Read more](https://help.karbonhq.com/en/articles/5714089-files-and-attachments)
  name: Karbon Files API
  phrasing_intents:
  - id: createFile
    intent: Upload and link a file
    question: How do I upload a file and link it to a contact or work item?
  - id: downloadFile
    intent: Download a file by its token
    question: How do I download a file when I only have its download token?
  - id: getFileDetailsByKey
    intent: Get a file's details by its key
    question: What are the details of a file when I only have its FileContextKey?
  - id: downloadFileDetailsByKey
    intent: Download a file by its key
    question: How do I download a file when I have its FileContextKey?
  - id: listFiles
    intent: List files linked to an entity
    question: Which files are linked to a given contact or work item?
  phrasing_ops: 5
  slug: karbonhq-files-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Endpoints that enable Karbon Integration Partners to manage integrated workflow tasks enabled for their integrations. Note that these endpoints cannot be used to access Tasks or Client Tasks. Access i
  name: Karbon Integrated Workflows API
  phrasing_intents:
  - id: ListIntegrationTaskDefintions
    intent: List integration task types
    question: Which integration task types have been defined for my integration?
  - id: ListIntegrationTasks
    intent: List integration tasks
    question: What integration tasks have been created in my account?
  - id: GetIntegrationTask
    intent: Get an integration task
    question: What are the details of one integration task?
  - id: UpdateIntegrationTask
    intent: Update an integration task
    question: Can I change the status or due date of an integration task?
  phrasing_ops: 4
  slug: karbonhq-integrated-workflows-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Hold a conversation internally within your company. Unlike an email, Notes are viewed only by members of your team. [Read more](https://help.karbonhq.com/en/s/articles/5919746-use-notes)
  name: Karbon Notes API
  phrasing_intents:
  - id: getNoteByNoteKey
    intent: Get a note by its ID
    question: How do I fetch a note when I know its NoteID?
  - id: createNote
    intent: Add a note to a work item or contact
    question: How do I add a note to a work item or contact?
  phrasing_ops: 2
  slug: karbonhq-notes-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Create an organization to represent marriages and couples and client groups to represent families. [Read more](https://help.karbonhq.com/en/articles/5708609-overview-of-contacts#h_8ee87bfcc1)
  name: Karbon Organizations API
  phrasing_intents:
  - id: getAllOrganizations
    intent: List organizations in the tenant
    question: Which organizations exist in my Karbon tenant?
  - id: createOrganization
    intent: Create an organization
    question: How do I add a new client organization to the tenant?
  - id: getOrganizationByUDI
    intent: Look up an organization by user-defined ID
    question: How do I find an organization using the user-defined identifier I set?
  - id: getOrganizationByID
    intent: Get an organization by its key
    question: What are the details of a client organization in my tenant?
  - id: putOrganizationByID
    intent: Replace an organization's full details
    question: How do I fully update an organization's details?
  - id: patchOrganizationByID
    intent: Update an organization's full name
    question: How do I rename an organization?
  phrasing_ops: 6
  slug: karbonhq-organizations-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Retrieve lists of valid Contact Types, Work Types and Work Statuses
  name: Karbon Tenant Settings API
  phrasing_intents:
  - id: getTenantSettings
    intent: Get a tenant's contact and work settings
    question: What work statuses, work types and service types does my tenant allow?
  phrasing_ops: 1
  slug: karbonhq-tenant-settings-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Retrieve individual (non-aggregated) time entries, each record represents a single time entry for a specific day, user, and work item. [Read more](https://help.karbonhq.com/en/s/articles/6022358-manag
  name: Karbon Timesheets and Time Entries API
  phrasing_intents:
  - id: getAllTimesheets
    intent: List timesheets
    question: Which timesheets have been submitted in my tenant?
  - id: getTimesheetByID
    intent: Get a timesheet
    question: How do I see the hours recorded on one timesheet?
  - id: getAllIndividualTimeEntries
    intent: List individual time entries
    question: Can I pull every individual time entry without aggregating them into timesheets?
  - id: GetIndividualTimeEntryByKey
    intent: Get an individual time entry
    question: How do I look up one time entry by its key?
  phrasing_ops: 4
  slug: karbonhq-timesheets-and-time-entries-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Create and view the basics & defaults for colleagues, teams and job roles to customize Karbon to represent the way you and your team work. [Read more](https://help.karbonhq.com/en/articles/3731216-edi
  name: Karbon Users API
  phrasing_intents:
  - id: getAllRoles
    intent: List roles in the tenant
    question: Which roles are configured in my Karbon tenant?
  - id: getAllTeams
    intent: List teams in the tenant
    question: What teams exist in my tenant?
  - id: getTeamByKey
    intent: Get a team and its members
    question: Who are the members of a specific team?
  - id: addTeamMembers
    intent: Add users to a team
    question: How do I add several users to a team at once?
  - id: removeTeamMember
    intent: Remove a user from a team
    question: How do I take a user off a team?
  - id: getAllUsers
    intent: List users in the tenant
    question: Who are the users in my tenant?
  - id: createUser
    intent: Create a new user
    question: How do I add a new user to my tenant?
  - id: getUserById
    intent: Get a single user
    question: What are the details of one specific user?
  phrasing_ops: 8
  slug: karbonhq-users-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Details of the different payloads sent for Karbon Webhook subscriptions
  name: Karbon Webhook Payloads API
  slug: karbonhq-webhook-payloads-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: 'Integrate your system with Karbon to receive changes made to your data in Karbon. Note: Webhook payloads take the following form: ```JSON { "ResourcePermaKey": "{EntityKey}", "ResourceType": "{EntityT'
  name: Karbon Webhook Subscriptions API
  phrasing_intents:
  - id: getWebhookSubscriptionsByWebhookType
    intent: Get a webhook subscription
    question: How do I check whether a webhook subscription exists for a Karbon entity?
  - id: delWebhookSubscriptionsByWebhookType
    intent: Delete a webhook subscription
    question: How do I remove a webhook subscription for an entity?
  - id: patchWebhookSubscription
    intent: Change which resource types a webhook subscription gets
    question: How do I change the list of resource types a webhook subscription receives?
  - id: createWebhookSubscription
    intent: Create a webhook subscription
    question: How do I start receiving webhook notifications for a Karbon entity?
  - id: delAllWebhookSubscriptions
    intent: Delete all webhook subscriptions
    question: How do I clear every webhook subscription at once?
  phrasing_ops: 5
  slug: karbonhq-webhook-subscriptions-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Manage a Work Item to best fit your workflow, including timelines, tasks and work teams. [Read more](https://help.karbonhq.com/en/articles/6057036-managing-work-items-and-teams)
  name: Karbon Work Items API
  phrasing_intents:
  - id: getAllWorkItems
    intent: List work items
    question: Which work items are assigned to a given person?
  - id: createWorkItem
    intent: Create a work item
    question: How do I create a new work item for a client?
  - id: getWorkItemByID
    intent: Get a work item
    question: What are the details of one work item?
  - id: putWorkItemByID
    intent: Replace a work item's details
    question: How do I overwrite all the fields of a work item?
  - id: patchWorkItemByID
    intent: Edit part of a work item
    question: Can I change just the due date of a work item without resending everything?
  phrasing_ops: 5
  slug: karbonhq-work-items-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Set a Work Item to repeat on a defined schedule. [Read more](https://help.karbonhq.com/en/articles/6096234-setup-repeating-work-on-a-schedule)
  name: Karbon Work Schedules API
  phrasing_intents:
  - id: createWorkSchedule
    intent: Create a recurring work schedule
    question: How do I set up a recurring work schedule that generates work items automatically?
  - id: getWorkScheduleByID
    intent: Get a work schedule
    question: What recurrence and due dates are set on a work schedule?
  - id: putWorkScheduleByID
    intent: Replace a work schedule's details
    question: How do I fully replace a work schedule's settings?
  - id: patchWorkScheduleByID
    intent: Extend or end a work schedule
    question: How do I stop a recurring work schedule after a certain date?
  phrasing_ops: 4
  slug: karbonhq-work-schedules-api
- baseURL: https://api.karbonhq.com
  baseurl_source: declared
  description: Find and review templates that you created to fit your firm's unique workflows. [Read more](https://help.karbonhq.com/en/articles/5325202-create-and-customize-work-templates)
  name: Karbon Work Templates API
  phrasing_intents:
  - id: getAllWorkTemplates
    intent: List work templates
    question: Which work templates exist in my tenant?
  - id: getWorkTemplateByID
    intent: Get a work template
    question: How do I look up one work template by its key?
  phrasing_ops: 2
  slug: karbonhq-work-templates-api
artifact_total: 78
asyncapis:
- description: ''
  name: Karbonhq Webhooks
  slug: karbonhq-webhooks
common:
- group: other
  href: https://artifacts.apis.io/karbonhq/capabilities/karbonhq-capability-edges.yml
  title: Karbon Business Capability Map
  type: CapabilityMap
  url: capabilities/karbonhq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/karbonhq/agentic-access/karbonhq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/karbonhq-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/karbonhq/rate-limits/karbonhq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/karbonhq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/karbonhq/plans/karbonhq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/karbonhq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/rules/karbonhq-rules.yml
  title: ''
  type: Spectral
  url: rules/karbonhq-rules.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/rules/karbonhq-karbon-api-reference-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/karbonhq-karbon-api-reference-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/json-ld/karbonhq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/karbonhq-context.jsonld
- group: design
  href: https://artifacts.apis.io/karbonhq/vocabulary/karbonhq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/karbonhq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/karbonhq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/asyncapi/karbonhq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/karbonhq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/data-model/karbonhq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/karbonhq-data-model.yml
- group: operate
  href: https://artifacts.apis.io/karbonhq/changelog/karbonhq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/karbonhq-changelog.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/conventions/karbonhq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/karbonhq-conventions.yml
- group: operate
  href: https://artifacts.apis.io/karbonhq/lifecycle/karbonhq-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/karbonhq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/lifecycle/karbonhq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/karbonhq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/errors/karbonhq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/karbonhq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/karbonhq/conformance/karbonhq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/karbonhq-conformance.yml
- group: other
  href: https://artifacts.apis.io/karbonhq/overlays/karbonhq-karbon-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/karbonhq-karbon-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/karbonhq/llms/karbonhq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karbonhq-llms.txt
- group: auth
  href: https://artifacts.apis.io/karbonhq/well-known/karbonhq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/karbonhq-security.txt
- group: agent
  href: https://artifacts.apis.io/karbonhq/well-known/karbonhq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/karbonhq-well-known.yml
- group: other
  href: https://artifacts.apis.io/karbonhq/hosts/karbonhq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karbonhq-hosts.yml
- group: other
  href: https://artifacts.apis.io/karbonhq/vendors/karbonhq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/karbonhq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/karbonhq/authentication/karbonhq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/karbonhq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/karbonhq/security/karbonhq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/karbonhq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/karbonhq/security/karbonhq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karbonhq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://karbonhq.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/karbonhq/karbon-api-reference/blob/57cc9814d7cc6bc697895d0bfe52b0c422684d3c/vacuum-rules.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.karbonhq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://karbonhq.github.io/karbon-api-reference/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.karbonhq.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.karbonhq.com/guides/authentication/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.karbonhq.com/release-notes/2026-09-23/
- group: operate
  title: ''
  type: Support
  url: https://help.karbonhq.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.karbonhq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/karbonhq
- group: commercial
  title: ''
  type: Pricing
  url: https://karbonhq.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://karbonhq.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app2.karbonhq.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://karbonhq.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karbonhq.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://karbonhq.com/security/
- group: other
  title: ''
  type: Leadership
  url: https://karbonhq.com/leadership/
- group: company
  title: ''
  type: About
  url: https://karbonhq.com/about/
- group: commercial
  href: https://artifacts.apis.io/karbonhq/terms/karbonhq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/karbonhq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/karbonhq/privacy/karbonhq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/karbonhq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/karbonhq/eligibility/karbonhq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/karbonhq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/karbonhq/ai-preferences/karbonhq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/karbonhq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/karbonhq/data-license/karbonhq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/karbonhq-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/karbonhq/Public-Claude-Skills
created: '2026-10-09'
description: Karbon is accounting practice management software for accounting firms, built to enhance visibility, efficiency, and connectivity for a firm no matter where its people are located. Through the Karbon Developer Center (developers.karbonhq.com) it publishes a public REST API reference plus guides covering authentication, pagination, rate limits, webhooks, work items, clients, custom fields, budgets and time, invoices and payments, and file uploads.
finops:
- has_sources: true
  method: derived
  name: Karbon Finops
  primary_unit: seat
  service_category: ''
  slug: karbonhq-finops
  template: false
image: https://karbonhq.com/images/og-default-image.jpg
json_schemas:
- name: AddTeamMembers
  property_count: 1
  slug: karbonhq-add-team-members
- name: BillingInvoice
  property_count: 14
  slug: karbonhq-billing-invoice
- name: BillingInvoiceWithPayment
  property_count: 19
  slug: karbonhq-billing-invoice-with-payment
- name: BillingPayment
  property_count: 9
  slug: karbonhq-billing-payment
- name: BusinessCardRequest
  property_count: 14
  slug: karbonhq-business-card-request
- name: BusinessCard
  property_count: 14
  slug: karbonhq-business-card
- name: CustomFieldDefinition
  property_count: 5
  slug: karbonhq-custom-field-definition
- name: CustomFieldDefinitions
  property_count: 3
  slug: karbonhq-custom-field-definitions
- name: CustomFieldValues
  property_count: 2
  slug: karbonhq-custom-field-values
- name: ExpenseRequest
  property_count: 5
  slug: karbonhq-expense-request
- name: ExpenseResponse
  property_count: 6
  slug: karbonhq-expense-response
- name: FileListItem
  property_count: 9
  slug: karbonhq-file-list-item
- name: FileList
  property_count: 4
  slug: karbonhq-file-list
- name: GetComment
  property_count: 6
  slug: karbonhq-get-comment
- name: GetIndividualTimeEntries
  property_count: 4
  slug: karbonhq-get-individual-time-entries
- name: GetIndividualTimeEntry
  property_count: 19
  slug: karbonhq-get-individual-time-entry
- name: GetRoles
  property_count: 4
  slug: karbonhq-get-roles
- name: GetSingleTimeSheet
  property_count: 7
  slug: karbonhq-get-single-time-sheet
- name: GetSingleUser
  property_count: 3
  slug: karbonhq-get-single-user
- name: GetSingleWorkTemplate
  property_count: 13
  slug: karbonhq-get-single-work-template
- name: GetTeams
  property_count: 4
  slug: karbonhq-get-teams
- name: GetTenantSettings
  property_count: 6
  slug: karbonhq-get-tenant-settings
- name: GetTimeSheets
  property_count: 4
  slug: karbonhq-get-time-sheets
- name: GetUserById
  property_count: 10
  slug: karbonhq-get-user-by-id
- name: GetUsers
  property_count: 4
  slug: karbonhq-get-users
- name: GetWebhookSubscriptions
  property_count: 6
  slug: karbonhq-get-webhook-subscriptions
- name: GetWorkItems
  property_count: 4
  slug: karbonhq-get-work-items
- name: GetWorkSchedule
  property_count: 26
  slug: karbonhq-get-work-schedule
- name: GetWorkTemplates
  property_count: 4
  slug: karbonhq-get-work-templates
- name: IntegrationTaskDefinitions
  property_count: 2
  slug: karbonhq-integration-task-definitions
- name: IntegrationTask
  property_count: 16
  slug: karbonhq-integration-task
- name: IntegrationTaskWriteable
  property_count: 9
  slug: karbonhq-integration-task-writeable
- name: IntegrationTasks
  property_count: 3
  slug: karbonhq-integration-tasks
- name: NoteRequest
  property_count: 7
  slug: karbonhq-note-request
- name: NoteResponse
  property_count: 10
  slug: karbonhq-note-response
- name: RequestCreateWorkItem
  property_count: 19
  slug: karbonhq-request-create-work-item
- name: ResponseCreateClientGroup
  property_count: 13
  slug: karbonhq-response-create-client-group
- name: ResponseCreateContact
  property_count: 21
  slug: karbonhq-response-create-contact
- name: UpdateWorkItem
  property_count: 0
  slug: karbonhq-update-work-item
- name: WorkItemWithFeeSettingsAndUserRoleAssignments
  property_count: 27
  slug: karbonhq-work-item-with-fee-settings-and-user-role-assignments
- name: WorkItemWithFeeSettings
  property_count: 26
  slug: karbonhq-work-item-with-fee-settings
- name: WorkScheduleRequest
  property_count: 19
  slug: karbonhq-work-schedule-request
jsonld:
- class_count: 88
  name: Karbonhq Context
  property_count: 272
  slug: karbonhq-context
layout: provider
mcp_servers:
- description: Karbon's official hosted MCP server. It lets AI agents connect to a user's Karbon account. Karbon's own llms.txt files announce it at https://mcp.karbonhq.com ("Karbon's MCP server, for AI agents to c
  name: Karbon MCP Server
  slug: karbonhq
modified: '2026-10-09'
name: Karbon
nav: Providers
network: true
overview: 'Karbon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Billing API, Business Cards API, Client Groups API, and 16 more. Tagged areas include Company, Accounting, Practice Management, Workflows, and Collaboration.


  The Karbon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Karbon''s developer surface includes changelog, authentication, API reference, documentation, support, pricing, getting-started guide, and 43 more developer resources.'
plans:
- name: Karbon Plans Pricing
  plan_count: 3
  slug: karbonhq-plans-pricing
- name: Karbon Price Estimates
  plan_count: 0
  slug: karbonhq-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: Karbon Rate Limits
  slug: karbonhq-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Karbon — karbon api reference rules
  rule_count: 0
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 0
  slug: karbonhq-karbon-api-reference-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Karbon API Rules
  rule_count: 18
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 4
  slug: karbonhq-rules
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 68.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.15
  coverage:
    artifact_dirs: 41
    catalog_earned: 83.3
    catalog_earned_first_party: 20.0
    catalog_gap: 31.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 28.0
    contract_quality: 78.3
    developer_ergonomics: 55.2
    discoverability: 86.7
    operational_transparency: 69.0
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/karbonhq/karbonhq-2026-10-11T110101.png
security:
- kind: authentication
  name: Karbon Authentication
  slug: karbonhq-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Karbon Domain Security
  slug: karbonhq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Karbon Vulnerability Disclosure
  slug: karbonhq-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: karbonhq-create-work-item
  slug: karbonhq-create-work-item
  url: https://artifacts.apis.io/karbonhq/skills/karbonhq-create-work-item.md
- name: karbonhq-find-client
  slug: karbonhq-find-client
  url: https://artifacts.apis.io/karbonhq/skills/karbonhq-find-client.md
- name: karbonhq-invoice-payments
  slug: karbonhq-invoice-payments
  url: https://artifacts.apis.io/karbonhq/skills/karbonhq-invoice-payments.md
- name: karbonhq-webhooks
  slug: karbonhq-webhooks
  url: https://artifacts.apis.io/karbonhq/skills/karbonhq-webhooks.md
slug: karbonhq
tags:
- Company
- Accounting
- Practice Management
- Workflows
- Collaboration
- Professional Services
- Software-as-a-Service
website: https://karbonhq.com/
---
