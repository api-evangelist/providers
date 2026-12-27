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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 0
  name: Daylite Agentic Access
  operation_count: 187
  slug: daylite-agentic-access
  summary_line: 187 operations · 83 acting
api_count: 1
apis:
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Api Settings API from Daylite — 1 operation(s) for api settings.
  name: Daylite Api Settings API
  phrasing_intents:
  - id: ping
    intent: Verify an access token
    question: Is my access token still valid?
  phrasing_ops: 1
  slug: daylite-api-settings-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Appointments API from Daylite — 6 operation(s) for appointments.
  name: Daylite Appointments API
  phrasing_intents:
  - id: appointments
    intent: List appointments
    question: What appointments are on my calendar?
  - id: appointment-create
    intent: Create an appointment
    question: How do I schedule a meeting with a location and time?
  - id: appointment-search
    intent: Search appointments
    question: Which appointments are on my calendar this week?
  - id: appointment-trash
    intent: List trashed appointments
    question: Which appointments have been moved to the trash?
  - id: appointment-trash-details
    intent: Get a trashed appointment
    question: What are the details of an appointment that was moved to the trash?
  - id: appointment
    intent: Get an appointment
    question: Can I look up one appointment by ID?
  - id: appointment-edit
    intent: Update an appointment
    question: How do I reschedule an existing appointment?
  - id: appointment-delete
    intent: Move an appointment to the trash
    question: How do I delete an appointment?
  phrasing_ops: 9
  slug: daylite-appointments-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Categories API from Daylite — 2 operation(s) for categories.
  name: Daylite Categories API
  phrasing_intents:
  - id: categories
    intent: List categories
    question: What categories are set up in Daylite?
  - id: category-details
    intent: Get a category's details
    question: What are the details of a category?
  - id: category-delete
    intent: Delete a category
    question: How do I permanently delete a category?
  phrasing_ops: 3
  slug: daylite-categories-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Companies API from Daylite — 14 operation(s) for companies.
  name: Daylite Companies API
  phrasing_intents:
  - id: companies
    intent: List companies
    question: How do I list all companies in my account?
  - id: company-create
    intent: Create a company
    question: How do I add a new company to my account?
  - id: company-search
    intent: Search companies
    question: How do I find companies by name or ticker symbol?
  - id: company-extra-fields
    intent: List custom company fields
    question: What custom fields are defined on companies?
  - id: company-extra-fields-edit
    intent: Rename custom company fields
    question: How do I rename a custom field on companies?
  - id: industries
    intent: List company industries
    question: Which industries are defined for companies?
  - id: industry-details
    intent: Get a company industry
    question: What does a specific company industry contain?
  - id: regions
    intent: List company regions
    question: Which regions are defined for companies?
  phrasing_ops: 20
  slug: daylite-companies-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Contacts API from Daylite — 8 operation(s) for contacts.
  name: Daylite Contacts API
  phrasing_intents:
  - id: contacts
    intent: List contacts
    question: Who are all my contacts?
  - id: contact-create
    intent: Create a contact
    question: How do I add a new person to my contacts?
  - id: contact-search
    intent: Search contacts
    question: How do I find a contact by email address?
  - id: contact-extra-fields
    intent: List custom contact fields
    question: What custom fields are defined on contacts?
  - id: contact-extra-fields-edit
    intent: Rename custom contact fields
    question: How do I rename a custom field on contacts?
  - id: contact-trash
    intent: List trashed contacts
    question: Which contacts have been moved to the trash?
  - id: contact-trash-details
    intent: Get a trashed contact
    question: What are the details of a contact I moved to the trash?
  - id: contact-details
    intent: Get a contact
    question: How do I view one contact's full record?
  phrasing_ops: 14
  slug: daylite-contacts-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Emails API from Daylite — 8 operation(s) for emails.
  name: Daylite Emails API
  phrasing_intents:
  - id: emails
    intent: List emails
    question: Which emails are in my Daylite account?
  - id: email-create
    intent: Create an email
    question: How do I import an email into Daylite from its Message-ID?
  - id: email-metadata
    intent: Count emails and total size
    question: How many emails do I have and what is their total size?
  - id: email-search
    intent: Search emails
    question: How do I find emails sent to a particular contact?
  - id: email-body-search
    intent: Search email bodies
    question: How do I find emails that contain certain words in their body?
  - id: email-trash
    intent: List trashed emails
    question: Which emails are currently in the trash?
  - id: email-trash-details
    intent: Get a trashed email
    question: How do I see the details of an email that is in the trash?
  - id: email
    intent: Get an email
    question: How do I see the full details of one email?
  phrasing_ops: 12
  slug: daylite-emails-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Files API from Daylite — 7 operation(s) for files.
  name: Daylite Files API
  phrasing_intents:
  - id: files
    intent: List all files
    question: Which files are stored in Daylite, including the ones in the trash?
  - id: file-create
    intent: Create a file record
    question: How do I create a file record before uploading its content?
  - id: file-search
    intent: Search files
    question: How do I find files whose name ends with .pdf?
  - id: file-trash
    intent: List trashed files
    question: What files are currently in the trash?
  - id: file-trash-details
    intent: Get a trashed file's details
    question: What are the details of a file that is already in the trash?
  - id: file
    intent: Get a file
    question: What are the details of a file by its ID?
  - id: file-edit
    intent: Update a file
    question: How do I rename an existing file or change its note?
  - id: file-remove
    intent: Move a file to the trash or delete it
    question: How do I move a file to the trash?
  phrasing_ops: 11
  slug: daylite-files-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Form Definitions API from Daylite — 4 operation(s) for form definitions.
  name: Daylite Form Definitions API
  phrasing_intents:
  - id: list-form-definitions
    intent: List form definitions
    question: Which forms can I add to my records?
  - id: create-form-definition
    intent: Create a form definition
    question: How do I create a new form definition?
  - id: form-definition-trash
    intent: List trashed form definitions
    question: Which form definitions are in the trash?
  - id: form-definition-trash-details
    intent: Get a trashed form definition
    question: What are the fields of a form definition in the trash?
  - id: form-definition
    intent: Get a form definition
    question: What fields does a form definition have?
  - id: form-definition-edit
    intent: Update a form definition
    question: How do I rename a form definition?
  - id: form-definition-delete
    intent: Move a form definition to the trash
    question: How do I delete a form definition?
  phrasing_ops: 7
  slug: daylite-form-definitions-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Forms API from Daylite — 6 operation(s) for forms.
  name: Daylite Forms API
  phrasing_intents:
  - id: forms-list
    intent: List all forms
    question: What forms are defined in my Daylite account?
  - id: form
    intent: Create a form from a definition
    question: How do I create a new form from a form definition?
  - id: post_forms_search
    intent: Search forms
    question: How do I find forms that have a particular keyword or field value?
  - id: form-trash
    intent: List trashed forms
    question: Which forms are currently in the trash?
  - id: form-trash-details
    intent: Get a trashed form's details
    question: What are the details of a form that was moved to the trash?
  - id: form-details
    intent: Get a form's details
    question: How do I view the full details of one form?
  - id: form-edit
    intent: Update a form
    question: How do I change the values on an existing form?
  - id: form-2
    intent: Move a form to the trash or delete it
    question: How do I move a form to the trash?
  phrasing_ops: 9
  slug: daylite-forms-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Groups API from Daylite — 7 operation(s) for groups.
  name: Daylite Groups API
  phrasing_intents:
  - id: groups
    intent: List contact groups
    question: Which contact groups exist in my Daylite account?
  - id: group-create
    intent: Create a contact group
    question: How do I create a new group to organize contacts, companies or appointments?
  - id: group-search
    intent: Search contact groups
    question: Can I find groups by name or by a keyword?
  - id: group-extra-fields
    intent: List custom fields on groups
    question: What custom fields are defined on contact groups?
  - id: group-extra-fields-edit
    intent: Rename custom fields on groups
    question: Can I rename a custom field that groups use?
  - id: group-trash
    intent: List trashed contact groups
    question: Which contact groups have been moved to the trash?
  - id: group-trash-details
    intent: Get a trashed group's details
    question: What are the details of a group that is in the trash?
  - id: group
    intent: Get a contact group's details
    question: What are the details of a specific contact group?
  phrasing_ops: 11
  slug: daylite-groups-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Info API from Daylite — 1 operation(s) for info.
  name: Daylite Info API
  phrasing_intents:
  - id: token-metadata
    intent: Inspect my current access token
    question: What scopes and user does my current access token have?
  phrasing_ops: 1
  slug: daylite-info-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Keywords API from Daylite — 2 operation(s) for keywords.
  name: Daylite Keywords API
  phrasing_intents:
  - id: keywords
    intent: List keywords
    question: What keywords are defined in my Daylite account?
  - id: keyword
    intent: Show a keyword
    question: How do I look up the details of one keyword?
  - id: keyword-delete
    intent: Delete a keyword
    question: How do I permanently remove a keyword from every record?
  phrasing_ops: 3
  slug: daylite-keywords-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Labels API from Daylite — 1 operation(s) for labels.
  name: Daylite Labels API
  phrasing_intents:
  - id: labels
    intent: List label names for a record type
    question: What labels are available for social profiles?
  phrasing_ops: 1
  slug: daylite-labels-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Notes API from Daylite — 6 operation(s) for notes.
  name: Daylite Notes API
  phrasing_intents:
  - id: notes
    intent: List all notes
    question: What notes do I have in Daylite?
  - id: note-create
    intent: Create a note
    question: How do I create a note with a title and details?
  - id: note-search
    intent: Search notes
    question: How do I find notes that mention a keyword or are linked to a contact?
  - id: note-trash
    intent: List trashed notes
    question: Which notes are currently in the trash?
  - id: note-trash-details
    intent: Get a trashed note
    question: How do I see the details of a note that is in the trash?
  - id: note-details
    intent: Get a note
    question: What title and details does a specific note have?
  - id: note-edit
    intent: Update a note
    question: How do I change the title or details of an existing note?
  - id: note-delete
    intent: Move a note to the trash or delete it
    question: How do I move a note to the trash?
  phrasing_ops: 9
  slug: daylite-notes-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Opportunities API from Daylite — 9 operation(s) for opportunities.
  name: Daylite Opportunities API
  phrasing_intents:
  - id: opportunities
    intent: List opportunities
    question: How do I see all my sales opportunities?
  - id: opportunity-create
    intent: Create an opportunity
    question: How do I create a new sales opportunity?
  - id: opportunity-search
    intent: Search opportunities
    question: How do I find opportunities by name or state?
  - id: opportunity-extra-fields
    intent: List custom opportunity fields
    question: What custom fields are defined on opportunities?
  - id: opportunity-extra-fields-edit
    intent: Rename custom opportunity fields
    question: How do I rename a custom field on opportunities?
  - id: opportunity-trash
    intent: List trashed opportunities
    question: Which opportunities have been deleted?
  - id: opportunity-trash-details
    intent: Get a trashed opportunity
    question: How do I see the details of an opportunity that was deleted?
  - id: opportunity_types
    intent: List opportunity types
    question: What opportunity types exist in my account?
  phrasing_ops: 13
  slug: daylite-opportunities-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Personal Token API from Daylite — 1 operation(s) for personal token.
  name: Daylite Personal Token API
  phrasing_intents:
  - id: get_personal-token-refresh-token
    intent: Renew an expired personal access token
    question: How do I get a new access token when my personal token expires?
  phrasing_ops: 1
  slug: daylite-personal-token-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Pipeline Stages API from Daylite — 2 operation(s) for pipeline stages.
  name: Daylite Pipeline Stages API
  phrasing_intents:
  - id: get_pipeline_stages
    intent: List all pipeline stages
    question: What pipeline stages exist across all my pipelines?
  - id: get_pipeline_stages{id}
    intent: Get a pipeline stage
    question: How do I look up one pipeline stage by ID?
  phrasing_ops: 2
  slug: daylite-pipeline-stages-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Pipelines API from Daylite — 2 operation(s) for pipelines.
  name: Daylite Pipelines API
  phrasing_intents:
  - id: get_pipelines
    intent: List pipelines
    question: What pipelines are set up in Daylite?
  - id: get_pipelines{id}
    intent: Get a pipeline and its stages
    question: What stages does a particular pipeline have?
  phrasing_ops: 2
  slug: daylite-pipelines-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Projects API from Daylite — 7 operation(s) for projects.
  name: Daylite Projects API
  phrasing_intents:
  - id: projects
    intent: List projects
    question: How do I list all projects in Daylite?
  - id: project-create
    intent: Create a project
    question: How do I create a new project with a due date and owner?
  - id: project-search
    intent: Search projects
    question: How do I find projects that are due this month?
  - id: project-extra-fields
    intent: List project custom fields
    question: What custom fields exist on projects?
  - id: project-extra-fields-edit
    intent: Rename project custom fields
    question: How do I rename a custom field on projects?
  - id: project-trash
    intent: List trashed projects
    question: Which projects have been moved to the trash?
  - id: project-trash-details
    intent: Get a trashed project's details
    question: How do I see the details of a project that was moved to the trash?
  - id: project
    intent: Get a project
    question: How do I view one project's details?
  phrasing_ops: 11
  slug: daylite-projects-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Relationship Types API from Daylite — 3 operation(s) for relationship types.
  name: Daylite Relationship Types API
  phrasing_intents:
  - id: relationship_types
    intent: List relationship types
    question: What relationship types are defined in Daylite?
  - id: relationship_type-create
    intent: Create a relationship type
    question: How do I define a new relationship type between contacts?
  - id: relationship_type-search
    intent: Search relationship types
    question: Can I search relationship types by their forward label?
  - id: relationship_type
    intent: Get a relationship type
    question: What are the details of one relationship type?
  - id: relationship_type-edit
    intent: Update a relationship type
    question: How do I change the forward label of an existing relationship type?
  phrasing_ops: 5
  slug: daylite-relationship-types-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Relationships API from Daylite — 3 operation(s) for relationships.
  name: Daylite Relationships API
  phrasing_intents:
  - id: relationships
    intent: List all relationships
    question: Which relationships exist between my contacts and companies?
  - id: relationship-create
    intent: Create a relationship between two contacts or companies
    question: How do I link two contacts together as a relationship?
  - id: relationship-search
    intent: Search relationships
    question: Can I find relationships where one contact is a parent of another?
  - id: relationship
    intent: Get a relationship
    question: What are the details of one specific relationship?
  - id: relationship-edit
    intent: Update a relationship
    question: Can I change the type of an existing relationship?
  - id: relationship-delete
    intent: Delete a relationship
    question: How do I permanently remove a relationship?
  phrasing_ops: 6
  slug: daylite-relationships-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Resources API from Daylite — 3 operation(s) for resources.
  name: Daylite Resources API
  phrasing_intents:
  - id: resources
    intent: List all resources
    question: What resources are available for booking?
  - id: resource-create
    intent: Create a resource
    question: How do I add a new room or equipment as a resource?
  - id: resource-search
    intent: Search resources
    question: How do I find a resource by name or location?
  - id: resource-details
    intent: Get a resource's details
    question: What are the details of a specific resource?
  - id: resource-edit
    intent: Update a resource
    question: How do I rename or change a resource's location?
  - id: resource-delete
    intent: Delete a resource
    question: How do I permanently remove a resource?
  phrasing_ops: 6
  slug: daylite-resources-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Role Types API from Daylite — 3 operation(s) for role types.
  name: Daylite Role Types API
  phrasing_intents:
  - id: role_types
    intent: List role types
    question: What role types are available for contacts?
  - id: role_type-create
    intent: Create a role type
    question: How do I add a new role type like Decision Maker?
  - id: role_type-search
    intent: Search role types
    question: Which role types are used with projects?
  - id: role_type
    intent: Show a role type
    question: What records can a specific role type be assigned to?
  - id: role_type-edit
    intent: Update a role type
    question: How do I rename an existing role type?
  - id: role_type-delete
    intent: Delete a role type
    question: How do I permanently remove a role type?
  phrasing_ops: 6
  slug: daylite-role-types-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Roles API from Daylite — 3 operation(s) for roles.
  name: Daylite Roles API
  phrasing_intents:
  - id: roles
    intent: List roles
    question: What roles exist in Daylite?
  - id: role-create
    intent: Create a role between records
    question: How do I record that a contact holds a role on a company?
  - id: role-search
    intent: Search roles
    question: Which roles have a given title?
  - id: role
    intent: Get a role
    question: What are the details of one role?
  - id: role-edit
    intent: Update a role
    question: How do I change a role's title or department?
  - id: role-delete
    intent: Move or permanently delete a role
    question: How do I remove a role?
  phrasing_ops: 6
  slug: daylite-roles-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Subscriptions API from Daylite — 2 operation(s) for subscriptions.
  name: Daylite Subscriptions API
  phrasing_intents:
  - id: list-subscriptions
    intent: List webhook subscriptions
    question: Which URLs am I currently subscribed to for webhooks?
  - id: create-subscription
    intent: Subscribe a URL to an event
    question: How do I get notified at my own URL when a contact is created?
  - id: get-subscription
    intent: Show a webhook subscription
    question: How do I look up one webhook subscription by ID?
  - id: delete-subscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook from notifying my URL?
  phrasing_ops: 4
  slug: daylite-subscriptions-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Tasks API from Daylite — 6 operation(s) for tasks.
  name: Daylite Tasks API
  phrasing_intents:
  - id: tasks
    intent: List my tasks
    question: What tasks do I have to do?
  - id: task-create
    intent: Create a task
    question: How do I create a to-do task with a due date?
  - id: task-search
    intent: Search tasks
    question: Which tasks are due today?
  - id: task-trash
    intent: List trashed tasks
    question: Which tasks are in my trash?
  - id: task-trash-details
    intent: Get a trashed task
    question: Can I see the details of a task that is in the trash?
  - id: task
    intent: Get a task
    question: What are the details of one specific task?
  - id: task-edit
    intent: Update a task
    question: How do I change a task's due date or mark it done?
  - id: task-delete
    intent: Move a task to the trash
    question: How do I move a task to the trash?
  phrasing_ops: 9
  slug: daylite-tasks-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Teams API from Daylite — 2 operation(s) for teams.
  name: Daylite Teams API
  phrasing_intents:
  - id: get_teams
    intent: List all teams
    question: Which teams exist in my Daylite account?
  - id: get_new-endpoint
    intent: Get a team's details
    question: Who are the members of a particular team?
  phrasing_ops: 2
  slug: daylite-teams-api
- baseURL: https://api.marketcircle.net/v1
  baseurl_source: spec
  description: The Users API from Daylite — 3 operation(s) for users.
  name: Daylite Users API
  phrasing_intents:
  - id: users
    intent: List all users
    question: Who are all the users in the account, including inactive ones?
  - id: user-search
    intent: Search users
    question: How do I find users whose login ends with a certain domain?
  - id: user-details
    intent: Get a user's details
    question: What are the details of a specific user?
  phrasing_ops: 3
  slug: daylite-users-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/daylite/capabilities/daylite-capability-edges.yml
  title: Daylite Business Capability Map
  type: CapabilityMap
  url: capabilities/daylite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/daylite/agentic-access/daylite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/daylite-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/daylite/rules/daylite-rules.yml
  title: ''
  type: Spectral
  url: rules/daylite-rules.yml
- group: design
  href: https://artifacts.apis.io/daylite/errors/daylite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daylite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daylite/conformance/daylite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daylite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/daylite/llms/daylite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daylite-llms.txt
- group: agent
  href: https://artifacts.apis.io/daylite/well-known/daylite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daylite-well-known.yml
- group: other
  href: https://artifacts.apis.io/daylite/hosts/daylite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daylite-hosts.yml
- group: other
  href: https://artifacts.apis.io/daylite/vendors/daylite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daylite-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.daylite.app/
- group: start
  title: ''
  type: SignUp
  url: https://www.daylite.app/signup/
- group: auth
  title: ''
  type: Security
  url: https://www.daylite.app/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.daylite.app/company/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.daylite.app/changelog
- group: auth
  href: https://artifacts.apis.io/daylite/authentication/daylite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daylite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daylite/security/daylite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daylite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daylite.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.daylite.app/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.daylite.app/reference/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.daylite.app/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.daylite.app/reference/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.daylite.app/help/
- group: company
  title: ''
  type: Blog
  url: https://www.daylite.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.daylite.app/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.daylite.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.daylite.app/privacy/
- group: commercial
  href: https://artifacts.apis.io/daylite/terms/daylite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daylite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daylite/privacy/daylite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daylite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daylite/eligibility/daylite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daylite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/daylite/ai-preferences/daylite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/daylite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/daylite/data-license/daylite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/daylite-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: Daylite provides API documentation pages but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts are publicly available.
  evidence:
  - status: 200
    url: https://www.daylite.app/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Daylite provides an award‑winning CRM solution for Mac users, combining sales pipeline, project tracking, and contact management in a single application. It offers a robust API that lets developers automate workflows, create custom reports, and integrate Daylite with other tools. The platform targets small businesses seeking a unified, Mac‑focused CRM with extensive customization and integration capabilities.
layout: provider
modified: '2026-10-26'
name: Daylite
nav: Providers
network: true
overview: 'Daylite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Api Settings API, Appointments API, Categories API, and 25 more. Tagged areas include Company, CRM, Mac, Small Business, and Integration.


  The Daylite catalog on APIs.io includes 1 Spectral governance ruleset.


  Daylite''s developer surface includes signup flow, changelog, authentication, documentation, API reference, getting-started guide, support, and 24 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Daylite API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 3
  slug: daylite-rules
score:
  band: developing
  composite: 47.0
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
    base: 46.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 29.5
    catalog_earned_first_party: 0.0
    catalog_gap: 85.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 67.7
    developer_ergonomics: 37.2
    discoverability: 53.6
    operational_transparency: 31.0
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: derived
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
screenshot: https://apis.io/screenshots/daylite/daylite-2026-11-03T130334.png
security:
- kind: authentication
  name: Daylite Authentication
  slug: daylite-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Daylite Domain Security
  slug: daylite-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: daylite
tags:
- Company
- CRM
- Mac
- Small Business
- Integration
website: https://daylite.app/
---
