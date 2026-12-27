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
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 0
  name: Coperniq Agentic Access
  operation_count: 174
  slug: coperniq-agentic-access
  summary_line: 174 operations · 87 acting
api_count: 2
apis:
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The accounts API from Coperniq — 3 operation(s) for accounts.
  name: Coperniq Accounts API
  phrasing_intents:
  - id: list-accounts
    intent: List accounts
    question: Which accounts were updated last month?
  - id: create-account
    intent: Create an account
    question: How do I create a new account with a primary email?
  - id: search-accounts
    intent: Search accounts with two filters
    question: How do I find accounts where status is active and city is London?
  - id: get-account
    intent: Get an account
    question: What are the details of one account?
  - id: update-account
    intent: Update an account
    question: How do I deactivate an account?
  - id: delete-account
    intent: Delete an account
    question: How do I delete an account?
  phrasing_ops: 6
  slug: coperniq-accounts-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The ahJs API from Coperniq — 2 operation(s) for ahjs.
  name: Coperniq ahJs API
  phrasing_intents:
  - id: list-ahjs
    intent: Find Authorities Having Jurisdiction
    question: Which AHJs cover a given address?
  - id: get-ahj
    intent: Get an Authority Having Jurisdiction
    question: What catalog metadata and custom fields does an AHJ have?
  - id: update-ahj
    intent: Update an Authority Having Jurisdiction
    question: How do I change custom field values on an AHJ?
  phrasing_ops: 3
  slug: coperniq-ahjs-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The appointments API from Coperniq — 2 operation(s) for appointments.
  name: Coperniq Appointments API
  phrasing_intents:
  - id: get-opportunity-appointments
    intent: List appointments for an opportunity
    question: What appointments are scheduled for a sales opportunity?
  - id: create-opportunity-appointment
    intent: Schedule an appointment on an opportunity
    question: How do I schedule a follow-up appointment on a sales opportunity?
  - id: get-appointment
    intent: Get an appointment
    question: What are the details of a specific appointment?
  - id: update-appointment
    intent: Update an appointment
    question: How do I reschedule an appointment on an opportunity?
  - id: delete-appointment
    intent: Delete an appointment
    question: How do I remove an appointment from an opportunity?
  phrasing_ops: 5
  slug: coperniq-appointments-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The assets API from Coperniq — 2 operation(s) for assets.
  name: Coperniq Assets API
  phrasing_intents:
  - id: list-assets
    intent: List assets
    question: Which assets does a customer have across their sites?
  - id: create-asset
    intent: Create an asset
    question: How do I register a new piece of equipment as an asset?
  - id: get-asset
    intent: Get an asset
    question: What are the details of one asset?
  - id: update-asset
    intent: Update an asset
    question: Can I change the status or serial number of an existing asset?
  phrasing_ops: 4
  slug: coperniq-assets-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The authentication API from Coperniq — 1 operation(s) for authentication.
  name: Coperniq Authentication API
  phrasing_intents:
  - id: get-api-key
    intent: Get an API key for the API
    question: How do I get an API key to call the Coperniq API?
  phrasing_ops: 1
  slug: coperniq-authentication-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The bills API from Coperniq — 3 operation(s) for bills.
  name: Coperniq Bills API
  phrasing_intents:
  - id: list-bills
    intent: List bills
    question: Which bills have been updated recently?
  - id: create-bill
    intent: Create a bill for a project
    question: How do I bill a vendor for work done on a project?
  - id: get-bill
    intent: Get a bill
    question: What does a specific bill contain?
  - id: update-bill
    intent: Update a bill
    question: Can I change the due date on an existing bill?
  - id: delete-bill
    intent: Delete a bill
    question: Can I delete a bill I no longer need?
  - id: get-project-bills
    intent: List a project's bills
    question: What bills are attached to a project?
  phrasing_ops: 6
  slug: coperniq-bills-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The calls API from Coperniq — 3 operation(s) for calls.
  name: Coperniq Calls API
  phrasing_intents:
  - id: list-project-calls
    intent: List calls made on a project
    question: What phone calls were made on a given project?
  - id: create-project-call
    intent: Log a call made on a project
    question: How do I record a phone call made on a project?
  - id: list-opportunity-calls
    intent: List calls made on an opportunity
    question: What calls were made on a specific opportunity?
  - id: create-opportunity-call
    intent: Log a call made on an opportunity
    question: How do I record a phone call made on an opportunity?
  - id: list-account-calls
    intent: List calls made on an account
    question: What calls were made on a given account?
  - id: create-account-call
    intent: Log a call made on an account
    question: How do I record a phone call made on an account?
  phrasing_ops: 6
  slug: coperniq-calls-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The contacts API from Coperniq — 2 operation(s) for contacts.
  name: Coperniq Contacts API
  phrasing_intents:
  - id: list-contacts
    intent: List contacts
    question: How do I find contacts updated since a date?
  - id: create-contact
    intent: Create a contact
    question: How do I add a new contact with a phone number?
  - id: get-contact
    intent: Get a contact
    question: What are the details of a single contact?
  - id: update-contact
    intent: Update a contact
    question: How do I change an existing contact's phone number?
  - id: delete-contact
    intent: Delete a contact
    question: How do I remove a contact?
  phrasing_ops: 5
  slug: coperniq-contacts-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The files API from Coperniq — 6 operation(s) for files.
  name: Coperniq Files API
  phrasing_intents:
  - id: get-project-files
    intent: List files in a project
    question: Which files are attached to a project?
  - id: upload-project-file-from-url
    intent: Add a file to a project from a URL
    question: How do I upload a file to a project by its URL?
  - id: get-request-files
    intent: List files in an opportunity
    question: Which files are attached to an opportunity?
  - id: upload-request-file-from-url
    intent: Add a file to an opportunity from a URL
    question: How do I upload a file to an opportunity by its URL?
  - id: get-project-file
    intent: Get a file in a project
    question: How do I fetch one file from a project?
  - id: delete-project-file
    intent: Delete a file from a project
    question: How do I remove a file from a project?
  - id: get-request-file
    intent: Get a file in an opportunity
    question: How do I fetch one file from an opportunity?
  - id: delete-request-file
    intent: Delete a file from an opportunity
    question: How do I remove a file from an opportunity?
  phrasing_ops: 10
  slug: coperniq-files-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The forms API from Coperniq — 4 operation(s) for forms.
  name: Coperniq Forms API
  phrasing_intents:
  - id: list-project-forms
    intent: List a project's forms
    question: Which forms are attached to a project?
  - id: create-project-form
    intent: Create a form from a template
    question: How do I create a new form instance in a project?
  - id: list-opportunity-forms
    intent: List an opportunity's forms
    question: Which forms are associated with an opportunity?
  - id: get-form
    intent: Get a form with its layout
    question: How do I fetch a form along with its layout?
  - id: update-form
    intent: Update a form's status, due date and responses
    question: How do I change a form's due date or assignee?
  - id: attach-file-to-form-field-from-url
    intent: Upload a file from a URL into a form field
    question: How do I upload a file from a public URL into a form?
  phrasing_ops: 6
  slug: coperniq-forms-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The invoices API from Coperniq — 4 operation(s) for invoices.
  name: Coperniq Invoices API
  phrasing_intents:
  - id: list-invoices
    intent: List invoices
    question: Which invoices have been updated since a given date?
  - id: create-invoice
    intent: Create an invoice
    question: How do I create an invoice for a project?
  - id: get-invoice
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: update-invoice
    intent: Update an invoice
    question: Can I change the due date on an existing invoice?
  - id: delete-invoice
    intent: Delete an invoice
    question: How do I delete an invoice?
  - id: get-project-invoices
    intent: List invoices for a project
    question: Which invoices belong to a specific project?
  - id: get-account-invoices
    intent: List invoices for an account
    question: What invoices are on file for a customer account?
  phrasing_ops: 7
  slug: coperniq-invoices-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The labels API from Coperniq — 2 operation(s) for labels.
  name: Coperniq Labels API
  phrasing_intents:
  - id: list-labels
    intent: List active labels
    question: What labels have I created for work orders and assets?
  - id: create-label
    intent: Create a label
    question: How do I create a label for work orders?
  - id: get-label
    intent: Get a label
    question: How do I look up one label by ID?
  phrasing_ops: 3
  slug: coperniq-labels-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The notes API from Coperniq — 5 operation(s) for notes.
  name: Coperniq Notes API
  phrasing_intents:
  - id: list-project-notes
    intent: List notes on a project
    question: What notes have been left on a project?
  - id: create-project-note
    intent: Add a note to a project
    question: How do I leave a note on a project?
  - id: list-opportunity-notes
    intent: List notes on an opportunity
    question: What notes exist on an opportunity?
  - id: create-opportunity-note
    intent: Add a note to an opportunity
    question: How do I leave a note on an opportunity?
  - id: list-account-notes
    intent: List notes on an account
    question: What notes have been left on an account?
  - id: create-account-note
    intent: Add a note to an account
    question: How do I leave a note on an account?
  - id: list-work-order-notes
    intent: List notes on a work order
    question: What notes have been left on a work order?
  - id: create-work-order-note
    intent: Add a note to a work order
    question: How do I leave a note on a work order?
  phrasing_ops: 10
  slug: coperniq-notes-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The opportunities API from Coperniq — 3 operation(s) for opportunities.
  name: Coperniq Opportunities API
  phrasing_intents:
  - id: list-opportunities
    intent: List opportunities
    question: Which opportunities have been updated recently?
  - id: create-opportunity
    intent: Create an opportunity
    question: How do I create a new opportunity with a value and trades?
  - id: search-opportunities
    intent: Search opportunities with two filters
    question: Can I find opportunities where the status is cancelled and the value is over a certain amount?
  - id: get-opportunity
    intent: Get an opportunity
    question: What are the details of one opportunity?
  - id: update-opportunity
    intent: Update an opportunity
    question: Can I change the value or status of an existing opportunity?
  - id: delete-opportunity
    intent: Delete an opportunity
    question: How do I delete an opportunity?
  phrasing_ops: 6
  slug: coperniq-opportunities-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The payments API from Coperniq — 4 operation(s) for payments.
  name: Coperniq Payments API
  phrasing_intents:
  - id: list-invoice-payments
    intent: List payments on an invoice
    question: Which payments have been recorded against an invoice?
  - id: create-invoice-payment
    intent: Record a payment against an invoice
    question: How do I mark a customer's payment against an invoice?
  - id: get-invoice-payment
    intent: Get a payment on an invoice
    question: What are the details of one payment on an invoice?
  - id: list-bill-payments
    intent: List payments on a bill
    question: Which payments have been recorded against a bill?
  - id: create-bill-payment
    intent: Record a payment against a bill
    question: How do I mark a vendor payment against a bill?
  - id: get-bill-payment
    intent: Get a payment on a bill
    question: What are the details of one payment on a bill?
  phrasing_ops: 6
  slug: coperniq-payments-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The projects API from Coperniq — 3 operation(s) for projects.
  name: Coperniq Projects API
  phrasing_intents:
  - id: list-projects
    intent: List property projects
    question: Which projects are showing up on property listings?
  - id: create-project
    intent: Create a project
    question: How do I create a new project with a title and address?
  - id: search-projects
    intent: Search projects with two filters
    question: Can I search projects with two filters combined by AND or OR?
  - id: get-project
    intent: Get a project
    question: How do I look up one project by ID?
  - id: update-project
    intent: Update a project
    question: Can I change a project's status or value?
  - id: delete-project
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 6
  slug: coperniq-projects-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The properties API from Coperniq — 1 operation(s) for properties.
  name: Coperniq Properties API
  phrasing_intents:
  - id: list-properties
    intent: List properties by record type
    question: Which properties are available for a given record type?
  phrasing_ops: 1
  slug: coperniq-properties-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The quotes API from Coperniq — 5 operation(s) for quotes.
  name: Coperniq Quotes API
  phrasing_intents:
  - id: list-quotes
    intent: List quotes
    question: Which quotes have been updated recently?
  - id: create-quote
    intent: Create a quote on an opportunity
    question: How do I turn a project into a quote?
  - id: get-opportunity-quotes
    intent: List quotes for an opportunity
    question: What quotes exist for a given project?
  - id: get-quote
    intent: Get a quote
    question: How do I view one quote by ID?
  - id: update-quote
    intent: Update a quote
    question: Can I change the line items on an existing quote?
  - id: delete-quote
    intent: Delete a quote
    question: How do I delete a quote?
  - id: get-quote-pdf
    intent: Download a quote as PDF
    question: How do I get the PDF of a quote?
  - id: send-quote
    intent: Email a quote to the customer
    question: How do I email a quote to a customer?
  phrasing_ops: 8
  slug: coperniq-quotes-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The reminders API from Coperniq — 4 operation(s) for reminders.
  name: Coperniq Reminders API
  phrasing_intents:
  - id: get-project-reminders
    intent: List reminders for a project
    question: What reminders are set on a project?
  - id: create-project-reminder
    intent: Add a reminder to a project
    question: How do I add a reminder to a project?
  - id: get-opportunity-reminders
    intent: List reminders for an opportunity
    question: What reminders are set on an opportunity?
  - id: create-opportunity-reminder
    intent: Add a reminder to an opportunity
    question: How do I add a reminder to an opportunity?
  - id: get-account-reminders
    intent: List reminders for an account
    question: What reminders are set on an account?
  - id: create-account-reminder
    intent: Add a reminder to an account
    question: How do I add a reminder to an account?
  - id: get-reminder
    intent: Get a reminder
    question: How do I look up one reminder by ID?
  - id: update-reminder
    intent: Update a reminder
    question: How do I change the due date of a reminder?
  phrasing_ops: 9
  slug: coperniq-reminders-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The sites API from Coperniq — 3 operation(s) for sites.
  name: Coperniq Sites API
  phrasing_intents:
  - id: list-sites
    intent: List sites
    question: Which sites belong to an account?
  - id: create-site
    intent: Create a site
    question: How do I add a new site to an account?
  - id: get-site
    intent: Get a site
    question: What are the details of one site?
  - id: update-site
    intent: Update a site's details
    question: Can I change a site's address or timezone?
  - id: delete-site
    intent: Delete a site
    question: How do I delete a site?
  - id: move-site
    intent: Move a site to another account
    question: How do I move a site and its records to a different account?
  phrasing_ops: 6
  slug: coperniq-sites-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The taxes API from Coperniq — 1 operation(s) for taxes.
  name: Coperniq Taxes API
  phrasing_intents:
  - id: list-taxes
    intent: List tax rates configured for my company
    question: Which tax rates are configured for my company?
  phrasing_ops: 1
  slug: coperniq-taxes-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The users API from Coperniq — 3 operation(s) for users.
  name: Coperniq Users API
  phrasing_intents:
  - id: list-users
    intent: List users in the organization
    question: Who are the users in my organization?
  - id: invite-user
    intent: Invite a new user to the organization
    question: How do I add a new person to my organization?
  - id: list-roles
    intent: List user roles
    question: What roles can I assign to users?
  - id: list-teams
    intent: List teams
    question: Which teams exist in the organization?
  phrasing_ops: 4
  slug: coperniq-users-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The vendors API from Coperniq — 4 operation(s) for vendors.
  name: Coperniq Vendors API
  phrasing_intents:
  - id: list-vendors
    intent: List vendors
    question: Which vendors have been updated recently?
  - id: create-vendor
    intent: Create a vendor
    question: How do I add a new supplier to Coperniq?
  - id: search-vendors
    intent: Search vendors by field
    question: Can I find vendors whose name contains a keyword?
  - id: get-vendor
    intent: Get a vendor
    question: What details are stored for one vendor?
  - id: update-vendor
    intent: Update a vendor
    question: Can I deactivate a vendor without deleting it?
  - id: delete-vendor
    intent: Delete a vendor
    question: How do I permanently remove a vendor?
  - id: create-vendor-project-link
    intent: Link a vendor to a project
    question: How do I associate a vendor with a project?
  - id: delete-vendor-project-link
    intent: Unlink a vendor from a project
    question: How do I remove a vendor from a project?
  phrasing_ops: 8
  slug: coperniq-vendors-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The workflows API from Coperniq — 2 operation(s) for workflows.
  name: Coperniq Workflows API
  phrasing_intents:
  - id: list-workflows
    intent: List all workflows
    question: Which workflows are available in my Coperniq account?
  - id: get-workflow
    intent: Get a workflow
    question: What are the details of one workflow?
  phrasing_ops: 2
  slug: coperniq-workflows-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The Folders API from Coperniq — 5 operation(s) for folders.
  name: Coperniq Folders API
  phrasing_intents:
  - id: folders_getProjectFolders
    intent: List a project's top-level doc folders
    question: What doc folders sit at the root of a project's Docs tab?
  - id: folders_createProjectFolder
    intent: Create a folder in a project
    question: How do I create a new folder inside a project?
  - id: folders_getOpportunityFolders
    intent: List an opportunity's top-level doc folders
    question: What folders sit at the root of an opportunity's Docs tab?
  - id: folders_createOpportunityFolder
    intent: Create a folder in an opportunity
    question: How do I create a folder inside an opportunity?
  - id: folders_getFolderById
    intent: Get a doc folder
    question: How do I look up a single folder by its id?
  - id: folders_updateFolder
    intent: Rename, move or archive a folder
    question: How do I rename a folder?
  - id: folders_deleteFolder
    intent: Delete a doc folder
    question: How do I delete a folder and everything inside it?
  - id: folders_getFolderContents
    intent: List a folder's contents
    question: What files and subfolders sit directly inside a folder?
  phrasing_ops: 9
  slug: coperniq-folders-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The Measurements API from Coperniq — 2 operation(s) for measurements.
  name: Coperniq Measurements API
  phrasing_intents:
  - id: measurements_listMeasurements
    intent: List measurements and sub-measurements
    question: Which measurements can I set on a catalog item?
  - id: measurements_getMeasurement
    intent: Get a measurement by ID
    question: How do I look up one measurement by its ID?
  phrasing_ops: 2
  slug: coperniq-measurements-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The Timesheets API from Coperniq — 2 operation(s) for timesheets.
  name: Coperniq Timesheets API
  phrasing_intents:
  - id: timesheets_list-timesheets
    intent: List time entries
    question: Which time entries have been logged on a project?
  - id: timesheets_createTimesheet
    intent: Log a time entry
    question: How do I record hours a worker spent on a project?
  - id: timesheets_getTimesheet
    intent: Get a time sheet
    question: Can I fetch one time entry by ID?
  - id: timesheets_updateTimesheet
    intent: Update or archive a time sheet
    question: Can I change the date or worker on an existing time sheet?
  - id: timesheets_deleteTimesheet
    intent: Delete a time sheet
    question: How do I remove a time entry?
  phrasing_ops: 5
  slug: coperniq-timesheets-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The Utilities API from Coperniq — 2 operation(s) for utilities.
  name: Coperniq Utilities API
  phrasing_intents:
  - id: utilities_list-utilities
    intent: List utilities
    question: Which utilities serve a given location?
  - id: utilities_getUtility
    intent: Get a utility
    question: What are the details of one utility?
  - id: utilities_updateUtility
    intent: Update a utility's custom fields
    question: How do I change a utility's custom property values?
  phrasing_ops: 3
  slug: coperniq-utilities-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The Catalog Items API from Coperniq, for catalog items.
  name: Coperniq Catalog Items API
  phrasing_intents:
  - id: list-catalog-items
    intent: List products and services in the catalog
    question: What products and services are in our item catalog?
  - id: create-catalog-item
    intent: Add a product or service to the catalog
    question: How do I add a new product to the catalog?
  - id: get-catalog-item
    intent: Get a catalog item by ID
    question: How do I look up one catalog item by its ID?
  - id: update-catalog-item
    intent: Update a catalog item
    question: How do I change the price of an existing catalog item?
  - id: delete-catalog-item
    intent: Archive a catalog item
    question: How do I remove a product from the catalog without deleting it permanently?
  phrasing_ops: 5
  slug: coperniq-catalog-items-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The Form Templates API from Coperniq, for form templates.
  name: Coperniq Form Templates API
  phrasing_intents:
  - id: list-form-templates
    intent: List form templates
    question: Which reusable form templates exist for my company?
  - id: get-form-template-by-id
    intent: Get a form template
    question: How do I see the full field layout of one form template?
  - id: update-form-template
    intent: Update a form template
    question: How do I change the field layout of an existing form template?
  phrasing_ops: 3
  slug: coperniq-form-templates-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The Line Items API from Coperniq, for line items.
  name: Coperniq Line Items API
  phrasing_intents:
  - id: list-project-line-items
    intent: List a project's line items
    question: What line items are in a project?
  - id: replace-project-line-items
    intent: Replace a project's line items
    question: How do I replace all line items on a project?
  - id: replace-work-order-line-items
    intent: Replace a work order's line items
    question: How do I replace the line items on a service work order?
  phrasing_ops: 3
  slug: coperniq-line-items-api
- baseURL: https://api.coperniq.io/v1
  baseurl_source: declared
  description: The Work Orders API from Coperniq, for work orders.
  name: Coperniq Work Orders API
  phrasing_intents:
  - id: list-work-orders
    intent: List work orders across all projects
    question: Which work orders across every project were updated recently?
  - id: list-project-work-orders
    intent: List a project's work orders
    question: What work orders have been created for one project?
  - id: create-project-work-order
    intent: Create a work order in a project
    question: How do I create a work order inside a project using a template?
  - id: list-opportunity-work-orders
    intent: List an opportunity's work orders
    question: What work orders are attached to an opportunity?
  - id: create-opportunity-work-order
    intent: Create a work order on an opportunity
    question: How do I create a work order on an opportunity without a started phase?
  - id: list-account-work-orders
    intent: List an account's work orders
    question: Which work orders belong to a customer account?
  - id: create-account-work-order
    intent: Create a work order on an account
    question: How do I create a work order directly on an account?
  - id: get-work-order
    intent: Get a work order
    question: What are the details of one work order?
  phrasing_ops: 15
  slug: coperniq-work-orders-api
artifact_total: 178
asyncapis:
- description: ''
  name: Coperniq Webhooks
  slug: coperniq-webhooks
collections:
- collection_type: open
  name: API Key accounts API
  slug: open-coperniq-accounts-api
- collection_type: open
  name: API Key accounts ahJs API
  slug: open-coperniq-ahjs-api
- collection_type: open
  name: API Key accounts appointments API
  slug: open-coperniq-appointments-api
- collection_type: open
  name: API Key accounts assets API
  slug: open-coperniq-assets-api
- collection_type: open
  name: API Key accounts authentication API
  slug: open-coperniq-authentication-api
- collection_type: open
  name: API Key accounts bills API
  slug: open-coperniq-bills-api
- collection_type: open
  name: API Key accounts calls API
  slug: open-coperniq-calls-api
- collection_type: open
  name: API Key accounts catalogItems API
  slug: open-coperniq-catalogitems-api
- collection_type: open
  name: API Key accounts contacts API
  slug: open-coperniq-contacts-api
- collection_type: open
  name: API Key accounts files API
  slug: open-coperniq-files-api
- collection_type: open
  name: API Key accounts forms API
  slug: open-coperniq-forms-api
- collection_type: open
  name: API Key accounts formTemplates API
  slug: open-coperniq-formtemplates-api
- collection_type: open
  name: API Key accounts invoices API
  slug: open-coperniq-invoices-api
- collection_type: open
  name: API Key accounts labels API
  slug: open-coperniq-labels-api
- collection_type: open
  name: API Key accounts lineItems API
  slug: open-coperniq-lineitems-api
- collection_type: open
  name: API Key accounts notes API
  slug: open-coperniq-notes-api
- collection_type: open
  name: API Key accounts opportunities API
  slug: open-coperniq-opportunities-api
- collection_type: open
  name: API Key accounts payments API
  slug: open-coperniq-payments-api
- collection_type: open
  name: API Key accounts projects API
  slug: open-coperniq-projects-api
- collection_type: open
  name: API Key accounts properties API
  slug: open-coperniq-properties-api
- collection_type: open
  name: API Key accounts quotes API
  slug: open-coperniq-quotes-api
- collection_type: open
  name: API Key accounts reminders API
  slug: open-coperniq-reminders-api
- collection_type: open
  name: API Key accounts sites API
  slug: open-coperniq-sites-api
- collection_type: open
  name: API Key accounts taxes API
  slug: open-coperniq-taxes-api
- collection_type: open
  name: API Key accounts users API
  slug: open-coperniq-users-api
- collection_type: open
  name: API Key accounts vendors API
  slug: open-coperniq-vendors-api
- collection_type: open
  name: API Key accounts workflows API
  slug: open-coperniq-workflows-api
- collection_type: open
  name: API Key accounts workOrders API
  slug: open-coperniq-workorders-api
common:
- group: commercial
  href: https://artifacts.apis.io/coperniq/finops/coperniq-finops.yml
  title: ''
  type: FinOps
  url: finops/coperniq-finops.yml
- group: design
  href: https://artifacts.apis.io/coperniq/rules/coperniq-rules.yml
  title: ''
  type: Spectral
  url: rules/coperniq-rules.yml
- group: design
  href: https://artifacts.apis.io/coperniq/json-ld/coperniq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coperniq-context.jsonld
- group: design
  href: https://artifacts.apis.io/coperniq/vocabulary/coperniq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coperniq-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/coperniq/hosts/coperniq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coperniq-hosts.yml
- group: build
  href: https://artifacts.apis.io/coperniq/integrations/coperniq-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coperniq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coperniq/vendors/coperniq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coperniq-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/coperniq/plans/coperniq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coperniq-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/coperniq/capabilities/coperniq-capability-edges.yml
  title: Coperniq Business Capability Map
  type: X-CapabilityMap
  url: capabilities/coperniq-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/coperniq/overlays/coperniq-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coperniq-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coperniq.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coperniq.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coperniq.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coperniq.io/coperniq-api/quick-start
- group: auth
  href: https://artifacts.apis.io/coperniq/authentication/coperniq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coperniq-authentication.yml
- group: agent
  href: https://artifacts.apis.io/coperniq/mcp/coperniq-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coperniq-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coperniq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coperniq/agentic-access/coperniq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coperniq-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coperniq/asyncapi/coperniq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coperniq-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/coperniq/rate-limits/coperniq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coperniq-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coperniq/errors/coperniq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coperniq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coperniq/conventions/coperniq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coperniq-conventions.yml
- group: design
  href: https://artifacts.apis.io/coperniq/lifecycle/coperniq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coperniq-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.coperniq.io/coperniq-api/introduction
- group: operate
  href: https://artifacts.apis.io/coperniq/changelog/coperniq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coperniq-changelog.yml
- group: design
  href: https://artifacts.apis.io/coperniq/conformance/coperniq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coperniq-conformance.yml
- group: design
  href: https://artifacts.apis.io/coperniq/data-model/coperniq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coperniq-data-model.yml
- group: agent
  href: https://artifacts.apis.io/coperniq/well-known/coperniq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coperniq-well-known.yml
- group: other
  href: https://artifacts.apis.io/coperniq/well-known/coperniq-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/coperniq-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/coperniq/security/coperniq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coperniq-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coperniq/llms/coperniq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coperniq-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://support.coperniq.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coperniq
- group: operate
  title: ''
  type: Roadmap
  url: https://coperniq.canny.io/feature-requests
- group: build
  title: ''
  type: Integrations
  url: https://www.coperniq.io/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coperniq.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.coperniq.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.coperniq.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coperniq.io/msa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coperniq.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.coperniq.io/
- group: commercial
  href: https://artifacts.apis.io/coperniq/terms/coperniq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coperniq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coperniq/privacy/coperniq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coperniq-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/coperniq/deprecation/coperniq-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/coperniq-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/coperniq/eligibility/coperniq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coperniq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coperniq/ai-preferences/coperniq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coperniq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coperniq/data-license/coperniq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coperniq-data-license.yml
created: '2026-07-17'
description: 'Coperniq is an AI-powered operating system for residential and commercial contractors across solar, storage, HVAC, electrical, plumbing, and roofing trades, consolidating sales, project management, service operations, dispatch, and cashflow into one system. Its REST API (https://api.coperniq.io/v1) lets developers automate projects, opportunities, accounts, contacts, sites, assets, work orders, forms, quotes, invoices, bills, payments, and more, with API-key authentication, page-based pagination, per-key rate limiting, and outbound automation webhooks. Coperniq was surfaced as a portfolio company of Initialized Capital (sector: climate) and enriched into the API Evangelist network from its public developer surface.'
finops:
- has_sources: true
  method: derived
  name: Coperniq Finops
  primary_unit: user
  service_category: ''
  slug: coperniq-finops
  template: false
image: https://framerusercontent.com/assets/f2W0W5l9aLIr0KH47O4tLLBZnE.png
json_schemas:
- name: Account
  property_count: 15
  slug: coperniq-account
- name: AccountUpdate
  property_count: 9
  slug: coperniq-account-update
- name: AccountUpsert
  property_count: 8
  slug: coperniq-account-upsert
- name: AHJ
  property_count: 52
  slug: coperniq-ahj
- name: AHJUpdate
  property_count: 1
  slug: coperniq-ahjupdate
- name: ApiKeyResponse
  property_count: 6
  slug: coperniq-api-key-response
- name: AppointmentCreate
  property_count: 4
  slug: coperniq-appointment-create
- name: AppointmentListResponse
  property_count: 2
  slug: coperniq-appointment-list-response
- name: Appointment
  property_count: 11
  slug: coperniq-appointment
- name: AppointmentUpdate
  property_count: 5
  slug: coperniq-appointment-update
- name: AssetCreate
  property_count: 15
  slug: coperniq-asset-create
- name: Asset
  property_count: 21
  slug: coperniq-asset
- name: AssetUpdate
  property_count: 15
  slug: coperniq-asset-update
- name: BillCreate
  property_count: 9
  slug: coperniq-bill-create
- name: BillListResponse
  property_count: 4
  slug: coperniq-bill-list-response
- name: BillPaymentListResponse
  property_count: 0
  slug: coperniq-bill-payment-list-response
- name: BillPayment
  property_count: 12
  slug: coperniq-bill-payment
- name: Bill
  property_count: 20
  slug: coperniq-bill
- name: BillUpdate
  property_count: 7
  slug: coperniq-bill-update
- name: CallCreate
  property_count: 11
  slug: coperniq-call-create
- name: Call
  property_count: 15
  slug: coperniq-call
- name: CatalogItemCreate
  property_count: 11
  slug: coperniq-catalog-item-create
- name: CatalogItem
  property_count: 17
  slug: coperniq-catalog-item
- name: CatalogItemUpdate
  property_count: 9
  slug: coperniq-catalog-item-update
- name: CompanyTax
  property_count: 6
  slug: coperniq-company-tax
- name: ContactCreate
  property_count: 6
  slug: coperniq-contact-create
- name: Contact
  property_count: 7
  slug: coperniq-contact
- name: ContactUpdate
  property_count: 6
  slug: coperniq-contact-update
- name: CreateLabelRequest
  property_count: 3
  slug: coperniq-create-label-request
- name: File
  property_count: 10
  slug: coperniq-file
- name: FileUploadResponse
  property_count: 4
  slug: coperniq-file-upload-response
- name: Files_deleteProjectFile_Response_200
  property_count: 0
  slug: coperniq-files-delete-project-file-response-200
- name: Files_deleteRequestFile_Response_200
  property_count: 0
  slug: coperniq-files-delete-request-file-response-200
- name: FolderContentsItem
  property_count: 0
  slug: coperniq-folder-contents-item
- name: FolderCreateResponse
  property_count: 9
  slug: coperniq-folder-create-response
- name: Folder
  property_count: 10
  slug: coperniq-folder
- name: Folders_deleteFolder_Response_200
  property_count: 0
  slug: coperniq-folders-delete-folder-response-200
- name: FoldersListItem
  property_count: 0
  slug: coperniq-folders-list-item
- name: FormDetail
  property_count: 17
  slug: coperniq-form-detail
- name: Form
  property_count: 16
  slug: coperniq-form
- name: FormTemplateDetail
  property_count: 11
  slug: coperniq-form-template-detail
- name: FormTemplateSummary
  property_count: 8
  slug: coperniq-form-template-summary
- name: FormTemplateUpdate
  property_count: 10
  slug: coperniq-form-template-update
- name: FormUpdate
  property_count: 9
  slug: coperniq-form-update
- name: Forms_attachFileToFormFieldFromUrl_Response_200
  property_count: 6
  slug: coperniq-forms-attach-file-to-form-field-from-url-response-200
- name: Forms_createProjectForm_Response_201
  property_count: 6
  slug: coperniq-forms-create-project-form-response-201
- name: InvoiceCreate
  property_count: 9
  slug: coperniq-invoice-create
- name: InvoiceListResponse
  property_count: 4
  slug: coperniq-invoice-list-response
- name: Invoice
  property_count: 20
  slug: coperniq-invoice
- name: InvoiceUpdate
  property_count: 5
  slug: coperniq-invoice-update
- name: Label
  property_count: 6
  slug: coperniq-label
- name: LineItem
  property_count: 10
  slug: coperniq-line-item
- name: Measurement
  property_count: 7
  slug: coperniq-measurement
- name: NoteCreateOnWorkOrderResponse
  property_count: 4
  slug: coperniq-note-create-on-work-order-response
- name: NoteCreateResponse
  property_count: 4
  slug: coperniq-note-create-response
- name: NoteCreate
  property_count: 2
  slug: coperniq-note-create
- name: Note
  property_count: 5
  slug: coperniq-note
- name: NoteUpdate
  property_count: 1
  slug: coperniq-note-update
- name: Notes_listWorkOrderNotes_Response_200
  property_count: 2
  slug: coperniq-notes-list-work-order-notes-response-200
- name: OpportunityForm
  property_count: 14
  slug: coperniq-opportunity-form
- name: Opportunity
  property_count: 35
  slug: coperniq-opportunity
- name: OpportunityUpsert
  property_count: 12
  slug: coperniq-opportunity-upsert
- name: PaymentCreate
  property_count: 5
  slug: coperniq-payment-create
- name: PaymentListResponse
  property_count: 0
  slug: coperniq-payment-list-response
- name: Payment
  property_count: 12
  slug: coperniq-payment
- name: ProjectCreate
  property_count: 13
  slug: coperniq-project-create
- name: ProjectLineItemsPutRequest
  property_count: 2
  slug: coperniq-project-line-items-put-request
- name: Project
  property_count: 22
  slug: coperniq-project
- name: ProjectUpdate
  property_count: 12
  slug: coperniq-project-update
- name: ProjectWithPhaseInstances
  property_count: 10
  slug: coperniq-project-with-phase-instances
- name: Properties_listProperties_Response_200
  property_count: 7
  slug: coperniq-properties-list-properties-response-200
- name: QuoteCreate
  property_count: 12
  slug: coperniq-quote-create
- name: Quote
  property_count: 18
  slug: coperniq-quote
- name: QuoteUpdate
  property_count: 10
  slug: coperniq-quote-update
- name: Quotes_getQuotePdf_Response_200
  property_count: 2
  slug: coperniq-quotes-get-quote-pdf-response-200
- name: ReminderCreate
  property_count: 6
  slug: coperniq-reminder-create
- name: ReminderListResponse
  property_count: 2
  slug: coperniq-reminder-list-response
- name: Reminder
  property_count: 14
  slug: coperniq-reminder
- name: ReminderUpdate
  property_count: 6
  slug: coperniq-reminder-update
- name: Role
  property_count: 3
  slug: coperniq-role
- name: SiteCreate
  property_count: 8
  slug: coperniq-site-create
- name: Site
  property_count: 12
  slug: coperniq-site
- name: SiteUpdate
  property_count: 8
  slug: coperniq-site-update
- name: Team
  property_count: 3
  slug: coperniq-team
- name: TimesheetCreate
  property_count: 11
  slug: coperniq-timesheet-create
- name: Timesheet
  property_count: 19
  slug: coperniq-timesheet
- name: TimesheetUpdate
  property_count: 11
  slug: coperniq-timesheet-update
- name: UserInvite
  property_count: 5
  slug: coperniq-user-invite
- name: User
  property_count: 6
  slug: coperniq-user
- name: Users_inviteUser_Response_201
  property_count: 2
  slug: coperniq-users-invite-user-response-201
- name: Utility
  property_count: 14
  slug: coperniq-utility
- name: UtilityUpdate
  property_count: 1
  slug: coperniq-utility-update
- name: VendorCreate
  property_count: 9
  slug: coperniq-vendor-create
- name: Vendor
  property_count: 14
  slug: coperniq-vendor
- name: VendorUpdate
  property_count: 9
  slug: coperniq-vendor-update
- name: Vendors_createVendorProjectLink_Response_200
  property_count: 1
  slug: coperniq-vendors-create-vendor-project-link-response-200
- name: Vendors_deleteVendorProjectLink_Response_200
  property_count: 1
  slug: coperniq-vendors-delete-vendor-project-link-response-200
- name: WorkOrderCreateResponse
  property_count: 8
  slug: coperniq-work-order-create-response
- name: WorkOrderLineItem
  property_count: 9
  slug: coperniq-work-order-line-item
- name: WorkOrderLineItemsPutRequest
  property_count: 2
  slug: coperniq-work-order-line-items-put-request
- name: WorkOrder
  property_count: 26
  slug: coperniq-work-order
- name: WorkOrderTemplate
  property_count: 18
  slug: coperniq-work-order-template
- name: WorkOrderUpdate
  property_count: 12
  slug: coperniq-work-order-update
- name: Workflow
  property_count: 8
  slug: coperniq-workflow
jsonld:
- class_count: 120
  name: Coperniq Context
  property_count: 105
  slug: coperniq-context
layout: provider
mcp_servers:
- description: Coperniq publishes an official documentation MCP server (via Fern) so AI clients such as Claude Code and Cursor can query the Coperniq API documentation, endpoints, and schemas directly. This is a doc
  name: Coperniq MCP Server
  slug: coperniq-docs
modified: '2026-07-18'
name: Coperniq
nav: Providers
network: true
overview: 'Coperniq publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Accounts API, ahJs API, Appointments API, and 29 more. Tagged areas include Company, Climate, Solar, Construction, and Field Service Management.


  The Coperniq catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Coperniq''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, pricing, and 40 more developer resources.'
plans:
- name: Coperniq Plans Pricing
  plan_count: 2
  slug: coperniq-plans-pricing
- name: Coperniq Price Estimates
  plan_count: 0
  slug: coperniq-price-estimates
random_paper: 25
rate_limits:
- limit_count: 2
  name: Coperniq Rate Limits
  slug: coperniq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Coperniq API Rules
  rule_count: 57
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 15
  slug: coperniq-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.54
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 79.8
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 32
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coperniq/coperniq-2026-07-25T210410.png
security:
- kind: authentication
  name: Coperniq Authentication
  slug: coperniq-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Coperniq Domain Security
  slug: coperniq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: onboard-a-new-customer-project
  slug: coperniq-onboard-project
  url: https://artifacts.apis.io/coperniq/skills/coperniq-onboard-project.md
- name: quote-a-customer-and-collect-payment
  slug: coperniq-quote-to-invoice
  url: https://artifacts.apis.io/coperniq/skills/coperniq-quote-to-invoice.md
- name: sync-projects-into-an-external-system
  slug: coperniq-sync-projects
  url: https://artifacts.apis.io/coperniq/skills/coperniq-sync-projects.md
slug: coperniq
tags:
- Company
- Climate
- Solar
- Construction
- Field Service Management
- Project Management
- Contractors
- CRM
- Energy
website: https://www.coperniq.io/
---
