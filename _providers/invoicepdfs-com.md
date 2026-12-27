---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 3
  name: invoicepdfs-com Agentic Access
  operation_count: 161
  slug: invoicepdfs-com-agentic-access
  summary_line: 161 operations · 87 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: The api-keys API from invoicepdfs-com — 3 operation(s) for api-keys.
  name: invoicepdfs-com API Keys API
  phrasing_intents:
  - id: list_api_keys
    intent: List API keys
    question: Which API keys exist on my account?
  - id: create_api_key
    intent: Create an API key
    question: How do I get a new API key to call the API?
  - id: revoke_api_key
    intent: Revoke an API key
    question: How do I stop an API key from working?
  - id: get_api_key
    intent: Get an API key's details
    question: When does an API key expire?
  - id: update_api_key
    intent: Rename an API key
    question: Can I rename an API key without changing its secret?
  - id: rotate_api_key
    intent: Replace an API key's secret
    question: How do I rotate an API key's secret?
  phrasing_ops: 6
  slug: invoicepdfs-com-api-keys-api
- description: The audit-log API from invoicepdfs-com — 2 operation(s) for audit-log.
  name: invoicepdfs-com Audit Log API
  phrasing_intents:
  - id: list_audit_events
    intent: List account audit events
    question: Who changed what on my account recently?
  - id: get_audit_event
    intent: Get one audit event
    question: What exactly changed in a specific audit event?
  phrasing_ops: 2
  slug: invoicepdfs-com-audit-log-api
- description: The auth API from invoicepdfs-com — 7 operation(s) for auth.
  name: invoicepdfs-com Auth API
  phrasing_intents:
  - id: get_current_user
    intent: See which account my credential belongs to
    question: Which InvoicePDFs account is my API key or Firebase token signed in as?
  - id: update_current_user
    intent: Change my account name or email
    question: How do I change the display name on my account?
  - id: register
    intent: Register a new account with a Firebase token
    question: How do I create an InvoicePDFs account from a Firebase ID token?
  - id: exchange_auth_token
    intent: Log in with a Firebase ID token
    question: How do I log in to InvoicePDFs with a Firebase ID token?
  - id: logout
    intent: Log out and revoke refresh tokens
    question: How do I sign out of InvoicePDFs and revoke all refresh tokens?
  - id: refresh_access_token
    intent: Refresh a Firebase ID token
    question: How do I get a new Firebase ID token from a refresh token?
  - id: request_password_reset
    intent: Request a password reset email
    question: How do I reset my password if I forgot it?
  - id: reset_password
    intent: Confirm a password reset
    question: How do I confirm a password reset with the code from the email?
  phrasing_ops: 8
  slug: invoicepdfs-com-auth-api
- description: The batches API from invoicepdfs-com — 5 operation(s) for batches.
  name: invoicepdfs-com Batches API
  phrasing_intents:
  - id: list_batches
    intent: List document rendering batches
    question: Which document rendering jobs have I queued recently?
  - id: create_batch
    intent: Queue a batch of documents to render
    question: How do I render many documents in one batch?
  - id: get_batch
    intent: Check a batch's status
    question: Has my document batch finished yet?
  - id: list_batch_items
    intent: List the items in a batch
    question: Which documents failed in my batch?
  - id: cancel_batch
    intent: Cancel a batch
    question: Can I stop a batch that hasn't finished?
  - id: download_batch
    intent: Download a completed batch as a ZIP
    question: Where do I get the rendered documents once a batch is done?
  phrasing_ops: 6
  slug: invoicepdfs-com-batches-api
- description: The billing API from invoicepdfs-com — 5 operation(s) for billing.
  name: invoicepdfs-com Billing API
  phrasing_intents:
  - id: get_subscription
    intent: Get my current subscription status
    question: What subscription plan is my account on?
  - id: list_plans
    intent: List purchasable plans
    question: Which plans can I buy?
  - id: update_overage_settings
    intent: Turn overage billing on or off
    question: Can I start being charged for renders past my monthly quota?
  - id: create_checkout_session
    intent: Start a subscription checkout
    question: How do I subscribe to a plan through Stripe Checkout?
  - id: create_portal_session
    intent: Open the customer portal
    question: How can my users manage their subscription themselves?
  phrasing_ops: 5
  slug: invoicepdfs-com-billing-api
- description: The branding-profiles API from invoicepdfs-com — 4 operation(s) for branding-profiles.
  name: invoicepdfs-com Branding Profiles API
  phrasing_intents:
  - id: list_branding_profiles
    intent: List branding profiles
    question: Which brand looks are available for my documents?
  - id: create_branding_profile
    intent: Create a branding profile
    question: How do I define a custom brand look with colours and fonts?
  - id: get_branding_profile
    intent: Get a branding profile
    question: What colours and fonts does a particular branding profile use?
  - id: update_branding_profile
    intent: Update a branding profile
    question: How do I change the footer text on an existing branding profile?
  - id: delete_branding_profile
    intent: Delete a branding profile
    question: Can I remove a branding profile I no longer use?
  - id: set_default_branding_profile
    intent: Make a branding profile the default
    question: How do I choose which branding profile a document uses when none is named?
  - id: upload_branding_logo
    intent: Upload a logo to a branding profile
    question: How do I add a company logo to a branding profile?
  - id: delete_branding_logo
    intent: Remove a branding profile's logo
    question: Can I remove the logo from a branding profile but keep its colours and text?
  phrasing_ops: 8
  slug: invoicepdfs-com-branding-profiles-api
- description: The business-profiles API from invoicepdfs-com — 2 operation(s) for business-profiles.
  name: invoicepdfs-com Business Profiles API
  phrasing_intents:
  - id: list_business_profiles
    intent: List business profiles
    question: Which identities can I issue invoices as?
  - id: create_business_profile
    intent: Create a business profile
    question: How do I add a new seller identity for issuing invoices?
  - id: get_business_profile
    intent: Get a business profile
    question: What address and bank account are on a business profile?
  - id: update_business_profile
    intent: Update a business profile
    question: Can I change the bank account on a business profile?
  - id: delete_business_profile
    intent: Delete a business profile
    question: How do I remove a business profile I no longer issue invoices from?
  phrasing_ops: 5
  slug: invoicepdfs-com-business-profiles-api
- description: The compliance API from invoicepdfs-com — 3 operation(s) for compliance.
  name: invoicepdfs-com Compliance API
  phrasing_intents:
  - id: validate_compliance
    intent: Check an invoice against e-invoicing rules
    question: How do I check an invoice against e-invoicing rules before sending it?
  - id: render_document_xml
    intent: Render an invoice as e-invoicing XML
    question: How do I get the e-invoicing XML for an invoice I just validated?
  - id: download_document_xml
    intent: Download stored e-invoicing XML
    question: How do I get the e-invoicing XML for an invoice I already stored?
  phrasing_ops: 3
  slug: invoicepdfs-com-compliance-api
- description: The customers API from invoicepdfs-com — 2 operation(s) for customers.
  name: invoicepdfs-com Customers API
  phrasing_intents:
  - id: list_customers
    intent: List customers you bill
    question: Who are my customers, newest first?
  - id: create_customer
    intent: Create a customer you can bill
    question: How do I store a customer's name and email for future invoices?
  - id: get_customer
    intent: Get a stored customer
    question: What details are stored for one customer?
  - id: update_customer
    intent: Update a stored customer
    question: Can I change a customer's email or address?
  - id: delete_customer
    intent: Delete a customer
    question: How do I remove a customer I no longer bill?
  phrasing_ops: 5
  slug: invoicepdfs-com-customers-api
- description: The deliveries API from invoicepdfs-com — 2 operation(s) for deliveries.
  name: invoicepdfs-com Deliveries API
  phrasing_intents:
  - id: get_delivery
    intent: Get an email delivery
    question: Did a particular customer email delivery go through?
  - id: retry_delivery
    intent: Retry a failed email delivery
    question: How do I resend a customer email that failed?
  phrasing_ops: 2
  slug: invoicepdfs-com-deliveries-api
- description: The document-attachments API from invoicepdfs-com — 2 operation(s) for document-attachments.
  name: invoicepdfs-com Document Attachments API
  phrasing_intents:
  - id: list_document_attachments
    intent: List files attached to a document
    question: Which files are attached to a document?
  - id: create_document_attachment
    intent: Attach an uploaded file to a document
    question: How do I attach an uploaded file to a document?
  - id: delete_document_attachment
    intent: Detach a file from a document
    question: How do I detach a file from a document?
  phrasing_ops: 3
  slug: invoicepdfs-com-document-attachments-api
- description: The documents API from invoicepdfs-com — 16 operation(s) for documents.
  name: invoicepdfs-com Documents API
  phrasing_intents:
  - id: list_documents
    intent: List documents on the account
    question: Which invoices and credit notes are on my account?
  - id: create_document
    intent: Create a draft invoice or credit note
    question: How do I create a draft invoice with line items and totals?
  - id: get_document
    intent: Get a document's totals and details
    question: What totals were stored when a document was created?
  - id: update_document
    intent: Edit a draft document
    question: How do I change the line items on a draft invoice?
  - id: delete_document
    intent: Delete a draft document
    question: Can I permanently delete a draft document?
  - id: duplicate_document
    intent: Copy a document into a new draft
    question: How do I make a copy of an existing invoice as a new draft?
  - id: finalize_document
    intent: Issue a draft document
    question: How do I issue a draft invoice so it becomes a record?
  - id: void_document
    intent: Cancel an issued document
    question: How do I cancel an invoice that was already issued?
  phrasing_ops: 19
  slug: invoicepdfs-com-documents-api
- description: The files API from invoicepdfs-com — 2 operation(s) for files.
  name: invoicepdfs-com Files API
  phrasing_intents:
  - id: upload_file
    intent: Upload a file to store
    question: How do I upload a logo or attachment so I can reference it later?
  - id: get_file
    intent: Get a stored file's metadata
    question: What is the name, type and size of a stored file?
  - id: delete_file
    intent: Delete a stored file
    question: How do I remove a file I no longer need?
  phrasing_ops: 3
  slug: invoicepdfs-com-files-api
- description: The health API from invoicepdfs-com — 3 operation(s) for health.
  name: invoicepdfs-com Health API
  phrasing_intents:
  - id: get_health
    intent: Check that the API process is alive
    question: Is the InvoicePDFs service process up right now?
  - id: get_version
    intent: Get the deployed build version
    question: Which build of the API is deployed?
  - id: get_readiness
    intent: Check whether the service can serve real traffic
    question: Are the database, storage and render service all working so the API can serve real traffic?
  phrasing_ops: 3
  slug: invoicepdfs-com-health-api
- description: The imports API from invoicepdfs-com — 4 operation(s) for imports.
  name: invoicepdfs-com Imports API
  phrasing_intents:
  - id: create_import
    intent: Upload rows for document review
    question: How do I upload rows of data to be turned into documents before committing them?
  - id: get_import
    intent: Check an import's status
    question: Has my uploaded import finished processing?
  - id: confirm_import
    intent: Commit a reviewed import
    question: How do I turn a reviewed import into actual documents?
  - id: cancel_import
    intent: Discard an import
    question: Can I throw away an import without creating documents?
  phrasing_ops: 4
  slug: invoicepdfs-com-imports-api
- description: The jobs API from invoicepdfs-com — 4 operation(s) for jobs.
  name: invoicepdfs-com Jobs API
  phrasing_intents:
  - id: list_jobs
    intent: List conversion jobs
    question: Which PDF conversion jobs have I queued?
  - id: get_job
    intent: Check a job's status
    question: Has my PDF conversion finished?
  - id: cancel_job
    intent: Cancel a pending job
    question: How do I stop a PDF conversion that hasn't finished?
  - id: retry_job
    intent: Retry a failed or cancelled job
    question: Can I re-run a PDF conversion that failed?
  phrasing_ops: 4
  slug: invoicepdfs-com-jobs-api
- description: The logs API from invoicepdfs-com — 1 operation(s) for logs.
  name: invoicepdfs-com Logs API
  phrasing_intents:
  - id: list_logs
    intent: List recent API request logs
    question: What did my API keys actually send in recent requests?
  phrasing_ops: 1
  slug: invoicepdfs-com-logs-api
- description: The numbering-sequences API from invoicepdfs-com — 4 operation(s) for numbering-sequences.
  name: invoicepdfs-com Numbering Sequences API
  phrasing_intents:
  - id: list_sequences
    intent: List document numbering sequences
    question: Which numbering schemes exist for invoices and credit notes?
  - id: create_sequence
    intent: Create a document numbering sequence
    question: How do I start issuing invoices with a prefix and zero-padded counter?
  - id: get_sequence
    intent: Get a numbering sequence
    question: What prefix and next number does a numbering sequence use?
  - id: update_sequence
    intent: Update a numbering sequence
    question: Can I change the prefix of an existing numbering sequence?
  - id: delete_sequence
    intent: Delete a numbering sequence
    question: How do I stop using a numbering scheme for invoices?
  - id: preview_sequence
    intent: Preview the next number without consuming it
    question: Can I see what the next document number would be without claiming it?
  - id: consume_sequence_number
    intent: Consume the next number from a sequence
    question: How do I claim the next document number from a sequence?
  phrasing_ops: 7
  slug: invoicepdfs-com-numbering-sequences-api
- description: The payments API from invoicepdfs-com — 2 operation(s) for payments.
  name: invoicepdfs-com Payments API
  phrasing_intents:
  - id: list_document_payments
    intent: List payments on an invoice
    question: Which payments have been recorded against an invoice?
  - id: create_document_payment
    intent: Record a payment against an invoice
    question: How do I record a customer's payment on an invoice?
  - id: get_payment
    intent: Get a recorded payment
    question: What amount and method were used for a recorded payment?
  - id: update_payment
    intent: Correct a recorded payment
    question: Can I fix the amount or date of a payment I already recorded?
  - id: delete_payment
    intent: Delete a recorded payment
    question: How do I remove a payment I recorded by mistake?
  phrasing_ops: 5
  slug: invoicepdfs-com-payments-api
- description: The recurring-invoices API from invoicepdfs-com — 5 operation(s) for recurring-invoices.
  name: invoicepdfs-com Recurring Invoices API
  phrasing_intents:
  - id: create_recurring_invoice
    intent: Create a recurring invoice schedule
    question: How do I set up a recurring invoice that issues invoices automatically?
  - id: list_recurring_invoices
    intent: List recurring invoice schedules
    question: Which recurring invoice schedules does my account have set up?
  - id: get_recurring_invoice
    intent: Get a recurring invoice schedule
    question: What frequency and template does a particular recurring schedule use?
  - id: update_recurring_invoice
    intent: Change a recurring invoice schedule
    question: Can I change the frequency of an existing recurring schedule?
  - id: cancel_recurring_invoice
    intent: Cancel a recurring invoice schedule
    question: How do I permanently stop a recurring schedule from issuing invoices?
  - id: pause_recurring_invoice
    intent: Pause a recurring invoice schedule
    question: How do I stop a recurring schedule from issuing invoices temporarily?
  - id: resume_recurring_invoice
    intent: Resume a paused recurring invoice
    question: How do I start a paused recurring invoice schedule again?
  - id: list_generated_invoices
    intent: List invoices a recurring schedule issued
    question: Which invoices has a recurring schedule actually produced?
  phrasing_ops: 8
  slug: invoicepdfs-com-recurring-invoices-api
- description: The reference API from invoicepdfs-com — 9 operation(s) for reference.
  name: invoicepdfs-com Reference API
  phrasing_intents:
  - id: list_currencies
    intent: List currencies a document can be issued in
    question: Which currency codes can I use when issuing an invoice?
  - id: list_countries
    intent: List countries an address can be given in
    question: Which country codes are accepted for an address?
  - id: list_locales
    intent: List locales a document or business profile can use
    question: Which locale codes can I set on a business profile?
  - id: list_timezones
    intent: List time zones a business profile can use
    question: Which time zone names can I set on a business profile?
  - id: list_page_sizes
    intent: List page sizes a render can use
    question: What page sizes can a rendered document use?
  - id: list_tax_categories
    intent: List VAT tax categories
    question: What VAT treatment categories can a line have?
  - id: list_tax_schemes
    intent: List tax schemes a document can carry
    question: Which tax regimes can a document be issued under?
  - id: list_unit_codes
    intent: List unit codes for line items
    question: Which unit codes can I measure a line item in?
  phrasing_ops: 9
  slug: invoicepdfs-com-reference-api
- description: The renders API from invoicepdfs-com — 2 operation(s) for renders.
  name: invoicepdfs-com Renders API
  phrasing_intents:
  - id: get_render
    intent: Check a PDF render's status
    question: Has my PDF render finished?
  - id: download_render
    intent: Download a rendered PDF
    question: How do I download the PDF once a render completes?
  phrasing_ops: 2
  slug: invoicepdfs-com-renders-api
- description: The stats API from invoicepdfs-com — 1 operation(s) for stats.
  name: invoicepdfs-com Stats API
  phrasing_intents:
  - id: get_stats
    intent: Get account totals and recent activity
    question: How many documents, customers and business profiles does my account have?
  phrasing_ops: 1
  slug: invoicepdfs-com-stats-api
- description: The tax-rates API from invoicepdfs-com — 2 operation(s) for tax-rates.
  name: invoicepdfs-com Tax Rates API
  phrasing_intents:
  - id: list_tax_rates
    intent: List stored tax rates
    question: Which tax rates have I stored for reuse?
  - id: create_tax_rate
    intent: Store a reusable tax rate
    question: How do I save a tax rate so I can apply it by name?
  - id: get_tax_rate
    intent: Get one stored tax rate
    question: What rate and jurisdiction does a stored tax rate have?
  - id: update_tax_rate
    intent: Change a stored tax rate
    question: How do I change a tax rate that's already stored?
  - id: delete_tax_rate
    intent: Delete a stored tax rate
    question: Can I remove a tax rate I no longer use?
  phrasing_ops: 5
  slug: invoicepdfs-com-tax-rates-api
- description: The template-versions API from invoicepdfs-com — 3 operation(s) for template-versions.
  name: invoicepdfs-com Template Versions API
  phrasing_intents:
  - id: list_template_versions
    intent: List a template's published versions
    question: Which versions of a custom template have been published?
  - id: create_template_version
    intent: Snapshot a template as a new version
    question: How do I save a template's current design as a new version?
  - id: get_template_version
    intent: Get one template version's config
    question: What does a specific version of a template contain?
  - id: restore_template_version
    intent: Restore a template to an earlier version
    question: How do I roll a template back to a version I saved earlier?
  phrasing_ops: 4
  slug: invoicepdfs-com-template-versions-api
- description: The templates API from invoicepdfs-com — 8 operation(s) for templates.
  name: invoicepdfs-com Templates API
  phrasing_intents:
  - id: list_templates
    intent: List the built-in templates
    question: Which built-in templates can every account render?
  - id: get_builtin_template
    intent: Get a built-in template
    question: What options does a built-in template accept?
  - id: create_template
    intent: Create a custom template
    question: How do I design my own template from a built-in?
  - id: list_custom_templates
    intent: List my custom templates
    question: Which templates have I designed myself?
  - id: get_custom_template
    intent: Get a custom template
    question: What does one of my custom templates contain?
  - id: update_template
    intent: Update a custom template
    question: Can I change the config of a custom template?
  - id: delete_template
    intent: Delete a custom template
    question: How do I remove a custom template I no longer use?
  - id: duplicate_template
    intent: Duplicate a custom template
    question: Can I copy a custom template into a new draft?
  phrasing_ops: 11
  slug: invoicepdfs-com-templates-api
- description: The usage API from invoicepdfs-com — 3 operation(s) for usage.
  name: invoicepdfs-com Usage API
  phrasing_intents:
  - id: get_usage
    intent: See this month's render usage against the plan quota
    question: How many renders have I used this billing month against my plan quota?
  - id: list_usage_events
    intent: List the individual renders behind usage
    question: Which specific renders make up my current usage count?
  - id: get_usage_limits
    intent: See every usage ceiling and overage
    question: What is my render quota and how many renders are left?
  phrasing_ops: 3
  slug: invoicepdfs-com-usage-api
- description: The webhooks API from invoicepdfs-com — 7 operation(s) for webhooks.
  name: invoicepdfs-com Webhooks API
  phrasing_intents:
  - id: list_webhook_endpoints
    intent: List webhook endpoints
    question: Which URLs have I registered to receive invoice events?
  - id: create_webhook_endpoint
    intent: Register a webhook endpoint
    question: How do I start receiving invoice events at my own URL?
  - id: get_webhook_endpoint
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook endpoint have?
  - id: update_webhook_endpoint
    intent: Update a webhook endpoint
    question: Can I change the URL or events of an existing webhook endpoint?
  - id: delete_webhook_endpoint
    intent: Delete a webhook endpoint
    question: How do I remove a webhook endpoint and its delivery history?
  - id: rotate_webhook_secret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I get a new signing secret for a webhook endpoint?
  - id: test_webhook_endpoint
    intent: Send a test event to a webhook endpoint
    question: How can I check my endpoint URL is reachable before real events arrive?
  - id: list_webhook_deliveries
    intent: List webhook delivery attempts
    question: Which webhook deliveries failed or are still pending?
  phrasing_ops: 10
  slug: invoicepdfs-com-webhooks-api
- description: The workspaces API from invoicepdfs-com — 4 operation(s) for workspaces.
  name: invoicepdfs-com Workspaces API
  phrasing_intents:
  - id: list_workspaces
    intent: List workspaces owned by this account
    question: Which workspaces does my account own?
  - id: create_workspace
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: get_workspace
    intent: Get a workspace
    question: What is the name of a workspace?
  - id: update_workspace
    intent: Rename a workspace
    question: Can I rename a workspace?
  - id: delete_workspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: list_workspace_members
    intent: List the members of a workspace
    question: Who are the members of a workspace?
  - id: add_workspace_member
    intent: Add a member to a workspace
    question: How do I invite someone to a workspace?
  - id: update_workspace_member
    intent: Change a workspace member's role
    question: Can I promote a member to admin?
  phrasing_ops: 9
  slug: invoicepdfs-com-workspaces-api
artifact_total: 105
common:
- group: other
  href: https://artifacts.apis.io/invoicepdfs-com/capabilities/invoicepdfs-com-capability-edges.yml
  title: invoicepdfs-com Business Capability Map
  type: CapabilityMap
  url: capabilities/invoicepdfs-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/invoicepdfs-com/agentic-access/invoicepdfs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invoicepdfs-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/invoicepdfs-com/rate-limits/invoicepdfs-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/invoicepdfs-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/invoicepdfs-com/plans/invoicepdfs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoicepdfs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/rules/invoicepdfs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/invoicepdfs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/json-ld/invoicepdfs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invoicepdfs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/vocabulary/invoicepdfs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invoicepdfs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/invoicepdfs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/data-model/invoicepdfs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invoicepdfs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/conventions/invoicepdfs-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/invoicepdfs-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/conventions/invoicepdfs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/invoicepdfs-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/invoicepdfs-com/authentication/invoicepdfs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invoicepdfs-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://invoicepdfs.com/docs/api-reference/health/
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/lifecycle/invoicepdfs-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/invoicepdfs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/errors/invoicepdfs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invoicepdfs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invoicepdfs-com/conformance/invoicepdfs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invoicepdfs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invoicepdfs-com/mcp/invoicepdfs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/invoicepdfs-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/invoicepdfs-com/well-known/invoicepdfs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invoicepdfs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/invoicepdfs-com/hosts/invoicepdfs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invoicepdfs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/invoicepdfs-com/vendors/invoicepdfs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invoicepdfs-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/invoicepdfs-com/packages/invoicepdfs-com-packages.yml
  title: ''
  type: SDKs
  url: packages/invoicepdfs-com-packages.yml
- group: build
  href: https://artifacts.apis.io/invoicepdfs-com/packages/invoicepdfs-com-packages.yml
  title: ''
  type: Packages
  url: packages/invoicepdfs-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://invoicepdfs.com/ui/login
- group: auth
  href: https://artifacts.apis.io/invoicepdfs-com/security/invoicepdfs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicepdfs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invoicepdfs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://invoicepdfs.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://invoicepdfs.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://invoicepdfs.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://invoicepdfs.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://invoicepdfs.com/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://invoicepdfs.com/docs/
created: '2026-10-30'
description: InvoicePDFs provides a RESTful API to generate, manage, and deliver invoices, quotes, receipts, credit notes, purchase orders, proformas, and delivery notes as PDF documents. The service supports both stateless rendering for applications that own the data and managed document lifecycle, storage, and delivery. It handles full payable lifecycle actions such as finalize, send, paid, void, and archive, covering preliminary billing documents with consistent lifecycle primitives.
finops:
- has_sources: true
  method: derived
  name: invoicepdfs-com Finops
  primary_unit: ''
  service_category: ''
  slug: invoicepdfs-com-finops
  template: true
image: https://invoicepdfs.com/static/favicon-512.png
json_schemas:
- name: ApiKeyCreateRequest
  property_count: 1
  slug: invoicepdfs-com-api-key-create-request
- name: ApiKeyCreateResponse
  property_count: 1
  slug: invoicepdfs-com-api-key-create-response
- name: ApiKeyDetailResponse
  property_count: 1
  slug: invoicepdfs-com-api-key-detail-response
- name: ApiKeyListResponse
  property_count: 2
  slug: invoicepdfs-com-api-key-list-response
- name: ApiKeyPatchRequest
  property_count: 1
  slug: invoicepdfs-com-api-key-patch-request
- name: ApiKeyRevokeResponse
  property_count: 1
  slug: invoicepdfs-com-api-key-revoke-response
- name: ApiRequestLogsListResponse
  property_count: 1
  slug: invoicepdfs-com-api-request-logs-list-response
- name: AuditEventResponse
  property_count: 1
  slug: invoicepdfs-com-audit-event-response
- name: AuditEventsListResponse
  property_count: 2
  slug: invoicepdfs-com-audit-events-list-response
- name: AuthForgotPasswordRequest
  property_count: 1
  slug: invoicepdfs-com-auth-forgot-password-request
- name: AuthMePatchRequest
  property_count: 2
  slug: invoicepdfs-com-auth-me-patch-request
- name: AuthRefreshRequest
  property_count: 1
  slug: invoicepdfs-com-auth-refresh-request
- name: AuthRegisterRequest
  property_count: 2
  slug: invoicepdfs-com-auth-register-request
- name: AuthResetPasswordRequest
  property_count: 2
  slug: invoicepdfs-com-auth-reset-password-request
- name: AuthTokenRequest
  property_count: 1
  slug: invoicepdfs-com-auth-token-request
- name: BatchCreateRequest
  property_count: 5
  slug: invoicepdfs-com-batch-create-request
- name: BatchItemsListResponse
  property_count: 2
  slug: invoicepdfs-com-batch-items-list-response
- name: BatchResponse
  property_count: 1
  slug: invoicepdfs-com-batch-response
- name: BatchesListResponse
  property_count: 2
  slug: invoicepdfs-com-batches-list-response
- name: BillingCheckoutRequest
  property_count: 1
  slug: invoicepdfs-com-billing-checkout-request
- name: BillingCheckoutResponse
  property_count: 1
  slug: invoicepdfs-com-billing-checkout-response
- name: BillingOverageRequest
  property_count: 1
  slug: invoicepdfs-com-billing-overage-request
- name: BillingOverageResponse
  property_count: 1
  slug: invoicepdfs-com-billing-overage-response
- name: BillingPlansListResponse
  property_count: 1
  slug: invoicepdfs-com-billing-plans-list-response
- name: BillingSubscriptionResponse
  property_count: 1
  slug: invoicepdfs-com-billing-subscription-response
- name: Body_upload_branding_logo
  property_count: 1
  slug: invoicepdfs-com-body-upload-branding-logo
- name: Body_upload_file
  property_count: 1
  slug: invoicepdfs-com-body-upload-file
- name: BrandingProfileCreateRequest
  property_count: 8
  slug: invoicepdfs-com-branding-profile-create-request
- name: BrandingProfilePatchRequest
  property_count: 8
  slug: invoicepdfs-com-branding-profile-patch-request
- name: BrandingProfileResponse
  property_count: 1
  slug: invoicepdfs-com-branding-profile-response
- name: BrandingProfilesListResponse
  property_count: 1
  slug: invoicepdfs-com-branding-profiles-list-response
- name: BusinessProfileCreate
  property_count: 14
  slug: invoicepdfs-com-business-profile-create
- name: CodeListResponse
  property_count: 3
  slug: invoicepdfs-com-code-list-response
- name: CurrenciesListResponse
  property_count: 1
  slug: invoicepdfs-com-currencies-list-response
- name: CustomerCreate
  property_count: 9
  slug: invoicepdfs-com-customer-create
- name: DeliveryResponse
  property_count: 1
  slug: invoicepdfs-com-delivery-response
- name: DocumentComplianceRequest
  property_count: 3
  slug: invoicepdfs-com-document-compliance-request
- name: DocumentComplianceResponse
  property_count: 1
  slug: invoicepdfs-com-document-compliance-response
- name: DocumentCreateRequest
  property_count: 23
  slug: invoicepdfs-com-document-create-request
- name: DocumentPatchRequest
  property_count: 22
  slug: invoicepdfs-com-document-patch-request
- name: DocumentRenderOptions
  property_count: 5
  slug: invoicepdfs-com-document-render-options
- name: DocumentTypesListResponse
  property_count: 1
  slug: invoicepdfs-com-document-types-list-response
- name: FileResponse
  property_count: 1
  slug: invoicepdfs-com-file-response
- name: HealthResponse
  property_count: 3
  slug: invoicepdfs-com-health-response
- name: ImportCreateRequest
  property_count: 2
  slug: invoicepdfs-com-import-create-request
- name: ImportResponse
  property_count: 1
  slug: invoicepdfs-com-import-response
- name: InvoiceAttachmentCreateRequest
  property_count: 2
  slug: invoicepdfs-com-invoice-attachment-create-request
- name: InvoiceAttachmentResponse
  property_count: 1
  slug: invoicepdfs-com-invoice-attachment-response
- name: InvoiceAttachmentsListResponse
  property_count: 1
  slug: invoicepdfs-com-invoice-attachments-list-response
- name: JobResponse
  property_count: 1
  slug: invoicepdfs-com-job-response
- name: JobsListResponse
  property_count: 2
  slug: invoicepdfs-com-jobs-list-response
- name: NumberingSequenceCreateRequest
  property_count: 7
  slug: invoicepdfs-com-numbering-sequence-create-request
- name: NumberingSequencePatchRequest
  property_count: 6
  slug: invoicepdfs-com-numbering-sequence-patch-request
- name: NumberingSequencePreviewResponse
  property_count: 1
  slug: invoicepdfs-com-numbering-sequence-preview-response
- name: NumberingSequenceResponse
  property_count: 1
  slug: invoicepdfs-com-numbering-sequence-response
- name: NumberingSequencesListResponse
  property_count: 2
  slug: invoicepdfs-com-numbering-sequences-list-response
- name: PageSizesListResponse
  property_count: 1
  slug: invoicepdfs-com-page-sizes-list-response
- name: PaymentCreateRequest
  property_count: 5
  slug: invoicepdfs-com-payment-create-request
- name: PaymentPatchRequest
  property_count: 5
  slug: invoicepdfs-com-payment-patch-request
- name: PaymentResponse
  property_count: 1
  slug: invoicepdfs-com-payment-response
- name: PaymentsListResponse
  property_count: 2
  slug: invoicepdfs-com-payments-list-response
- name: ReadyResponse
  property_count: 4
  slug: invoicepdfs-com-ready-response
- name: RecurringInvoiceCreateRequest
  property_count: 10
  slug: invoicepdfs-com-recurring-invoice-create-request
- name: SimpleBoolResponse
  property_count: 1
  slug: invoicepdfs-com-simple-bool-response
- name: TimezonesListResponse
  property_count: 1
  slug: invoicepdfs-com-timezones-list-response
- name: VersionResponse
  property_count: 1
  slug: invoicepdfs-com-version-response
jsonld:
- class_count: 120
  name: Invoicepdfs Com Context
  property_count: 195
  slug: invoicepdfs-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at invoicepdfs.com.
  name: invoicepdfs-com MCP Server
  slug: invoicepdfs-com-mcp-yml
modified: '2026-10-30'
name: invoicepdfs-com
nav: Providers
network: true
overview: 'invoicepdfs-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including API Keys API, Audit Log API, Auth API, and 26 more. Tagged areas include Company, Invoicing, PDF, and Software-as-a-Service.


  The invoicepdfs-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  invoicepdfs-com''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: invoicepdfs-com Plans Pricing
  plan_count: 4
  slug: invoicepdfs-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: invoicepdfs-com Rate Limits
  slug: invoicepdfs-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: invoicepdfs-com API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 1
  slug: invoicepdfs-com-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.88
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 64.4
    discoverability: 51.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invoicepdfs-com/invoicepdfs-com-2026-11-03T134004.png
security:
- kind: authentication
  name: invoicepdfs-com Authentication
  slug: invoicepdfs-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: invoicepdfs-com Domain Security
  slug: invoicepdfs-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: create-recurring-invoice
  slug: invoicepdfs-com-create-recurring-invoice
  url: https://artifacts.apis.io/invoicepdfs-com/skills/invoicepdfs-com-create-recurring-invoice.md
slug: invoicepdfs-com
tags:
- Company
- Invoicing
- PDF
- Software-as-a-Service
website: https://invoicepdfs.com/
---
