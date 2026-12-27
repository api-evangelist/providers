---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 228
  human_in_the_loop: 2
  name: 1Fort Agentic Access
  operation_count: 574
  slug: 1fort-agentic-access
  summary_line: 574 operations · 228 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort agent_runtime (v2) API
  phrasing_intents:
  - id: v2_broker_agent_businesses_create
    intent: Create a business from extracted data
    question: How do I create a business for a broker session from extracted document data?
  - id: v2_broker_agent_businesses_find_list
    intent: Find an existing business by name or address
    question: How do I find an existing business before creating one?
  - id: v2_broker_agent_businesses_update_create
    intent: Update an existing business with extracted data
    question: How do I update an existing business with details from a source document?
  - id: v2_broker_agent_quotes_read
    intent: Read a draft quote for the agent
    question: What does the draft quote already contain before I fill it?
  - id: v2_broker_agent_quotes_fill_create
    intent: Fill a draft broker quote with extracted data
    question: Can an agent's extracted data overwrite a broker draft quote?
  - id: v2_broker_agent_sessions_files_list
    intent: List files in a session
    question: Which files are in a broker agent session?
  - id: v2_broker_agent_sessions_files_content_list
    intent: List the content of a session file
    question: What content does a session file contain?
  phrasing_ops: 7
  slug: 1fort-agent-runtime-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Analytics API
  phrasing_intents:
  - id: analytics_list
    intent: List analytics across the platform
    question: How many applications, quotes and clients does the platform have overall?
  - id: analytics_broker_list
    intent: Get broker analytics counts
    question: How many applications, quotes and clients does a broker have?
  phrasing_ops: 2
  slug: 1fort-analytics-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort application: applications API'
  phrasing_intents:
  - id: applications_list
    intent: List insurance applications
    question: Which insurance applications have I submitted?
  - id: applications_count
    intent: Count insurance applications
    question: How many applications have I submitted?
  - id: applications_read
    intent: Retrieve an insurance application
    question: What carriers and markets are on a specific application?
  - id: applications_submit
    intent: Submit an insurance application
    question: How do I submit an application to carriers?
  phrasing_ops: 4
  slug: 1fort-application-applications-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort application: clients API'
  phrasing_intents:
  - id: broker_clients_applications_list
    intent: List a client's applications
    question: Which applications has a client submitted?
  - id: broker_clients_applications_create
    intent: Submit an application for a client
    question: How do I submit an application for a client?
  - id: broker_clients_applications_read
    intent: Retrieve an application
    question: What carriers and status does a specific application have?
  - id: broker_clients_applications_update
    intent: Replace an application's carriers
    question: How do I replace all carriers on an application?
  - id: broker_clients_applications_partial_update
    intent: Change selected markets on an application
    question: Can I change only the selected markets on an application?
  - id: broker_clients_applications_delete
    intent: Delete an application
    question: How do I delete an application?
  - id: broker_clients_applications_get_quotes
    intent: Get quotes for an application
    question: Which carriers have quoted an application?
  - id: broker_clients_applications_get_report
    intent: Get a report for an application
    question: Can I download a report for an application?
  phrasing_ops: 8
  slug: 1fort-application-clients-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort application (v2): applications API'
  phrasing_intents:
  - id: v2_applications_list
    intent: List applications
    question: Which applications have been submitted to 1Fort?
  - id: v2_applications_coverages_list
    intent: List coverages on an application
    question: What coverages are attached to a submitted application?
  - id: v2_applications_supplementary-documents_list
    intent: List supplementary documents on an application
    question: What supplementary documents have been uploaded to an application?
  - id: v2_applications_supplementary-documents_create
    intent: Upload a supplementary document to an application
    question: How do I upload a supporting document to an application?
  - id: v2_applications_supplementary-documents_read
    intent: Get a supplementary document on an application
    question: How do I view one supplementary document on an application?
  - id: v2_applications_supplementary-documents_delete
    intent: Delete a supplementary document from an application
    question: How do I remove a supplementary document from an application?
  - id: v2_applications_supplementary-documents_download
    intent: Download a supplementary document
    question: How do I download a supplementary document attached to an application?
  - id: v2_applications_read
    intent: Get an application
    question: What are the details of a submitted application?
  phrasing_ops: 38
  slug: 1fort-application-v2-applications-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort application (v2): coverages API'
  phrasing_intents:
  - id: v2_broker_coverages_list
    intent: List a broker's coverage applications
    question: Which coverage applications are held for broker review?
  - id: v2_broker_coverages_read
    intent: Retrieve a broker's coverage application
    question: What are the details of one coverage application held for broker review?
  - id: v2_broker_coverages_update
    intent: Replace a broker's coverage application
    question: Can I overwrite a broker's coverage application with new risk and coverage values?
  - id: v2_broker_coverages_partial_update
    intent: Update fields on a broker's coverage
    question: Can I change just the building limit on a broker-held coverage application?
  - id: v2_broker_coverages_accord-forms_accord_form_acroform_pdf
    intent: Download a broker's ACORD form PDF
    question: Can I download the blank ACORD form PDF for a broker-held coverage?
  - id: v2_broker_coverages_accord-forms_accord_form_mapping_file
    intent: Download a broker's ACORD mapping file
    question: Can I download the mapping file for a broker's ACORD form?
  - id: v2_broker_coverages_answer_with_ai
    intent: Ask AI to guess answers for a broker's coverage
    question: Can AI research answers for a broker-held coverage application?
  - id: v2_broker_coverages_answer_with_ai_result
    intent: Check AI answers for a broker's coverage
    question: Did the AI research finish for my broker-held coverage?
  phrasing_ops: 17
  slug: 1fort-application-v2-coverages-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Deprecated.** Legacy Ascend billing/payments; use the Billing (v2) endpoints instead. **Access:** mixed; some endpoints are public, others require JWT or an API key (per endpoint).'
  name: 1Fort Ascend API
  phrasing_intents:
  - id: ascend_invoice_download_list
    intent: Get a link to download an invoice PDF
    question: Can I get a download link for an invoice PDF from 1Fort?
  - id: ascend_invoice_download_create
    intent: Generate a custom invoice PDF
    question: How do I generate a custom invoice PDF instead of using the Ascend link?
  - id: ascend_invoice_receipt_list
    intent: Serve a receipt PDF for an invoice
    question: Where do I get the receipt PDF for an invoice?
  - id: ascend_invoice_receipt_create
    intent: Generate a custom receipt PDF
    question: How do I generate a custom receipt PDF for an invoice?
  - id: ascend_payouts_list
    intent: List payouts
    question: What payouts have been processed for my account?
  - id: ascend_payouts_export_csv
    intent: Export payouts to CSV
    question: Can I export all my payouts as a CSV file?
  - id: ascend_payouts_filter_options
    intent: Get payout filter options
    question: What filter values are available for payouts?
  - id: ascend_payouts_read
    intent: Retrieve a payout
    question: What are the amounts, status and timing of a specific payout?
  phrasing_ops: 11
  slug: 1fort-ascend-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Deprecated.** Legacy Ascend billing/payments; use the Billing (v2) endpoints instead. **Access:** requires a JWT access token.'
  name: 1Fort ascend (v2) API
  phrasing_intents:
  - id: v2_ascend_payments_list
    intent: List Ascend program payments
    question: Which insurance programs are on my Ascend billing list?
  - id: v2_ascend_payments_export_csv
    intent: Export Ascend program payments to CSV
    question: How do I download all my Ascend program payments as a CSV?
  - id: v2_ascend_payments_filter_options
    intent: Get filter options for Ascend payments
    question: What values can I filter the Ascend program payments by?
  - id: v2_ascend_payments_read
    intent: Get an Ascend program payment
    question: What premium and due date does a specific Ascend program payment show?
  - id: v2_ascend_payments_update_billable
    intent: Update a billable on an Ascend payment
    question: Can I change the insured or due date on a billable that hasn't been purchased yet?
  - id: v2_ascend_payments_update_due_date
    intent: Change the due date on an Ascend payment
    question: How do I change the due date on an Ascend program payment?
  phrasing_ops: 6
  slug: 1fort-ascend-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Sign in / sign up via Google or Office365 OAuth and refresh JWT access tokens. **Access:** mixed; some endpoints are public, others require JWT (per endpoint).
  name: 1Fort Auth API
  phrasing_intents:
  - id: auth_google_signin_create
    intent: Sign in with Google using an ID token
    question: How do I turn a Google ID token into a 1Fort session?
  - id: auth_google_signup_create
    intent: Sign up with Google using an ID token
    question: How do I create a 1Fort account from a Google ID token?
  - id: auth_logout_create
    intent: Log out the current user
    question: How do I log the current user out of 1Fort?
  - id: auth_office365_signin_list
    intent: Sign in with Office 365 via authorization code
    question: How do I sign in with Office 365 using an authorization code?
  - id: auth_office365_signin_create
    intent: Sign in with Office 365 using an access token
    question: How do I sign in with Office 365 using an access token?
  - id: auth_office365_signup_list
    intent: Sign up with Office 365 via authorization code
    question: How do I create a 1Fort account from an Office 365 authorization code?
  - id: auth_office365_signup_create
    intent: Sign up with Office 365 using an access token
    question: How do I create a 1Fort account from an Office 365 access token?
  - id: auth_token_refresh_create
    intent: Refresh an expired access token
    question: How do I get a new access token from a refresh token?
  phrasing_ops: 8
  slug: 1fort-auth-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: One-time-password (OTP) authentication. **Access:** public; no authentication required.
  name: 1Fort Authentication API
  phrasing_intents:
  - id: otp_create
    intent: Request or verify an email OTP
    question: How do I send a one-time code to a user's email for login or signup?
  phrasing_ops: 1
  slug: 1fort-authentication-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Billing and payments. Replaces the deprecated Ascend payment endpoints. **Access:** requires a JWT access token.
  name: 1Fort billing (v2) API
  phrasing_intents:
  - id: v2_billing_payments_list
    intent: List broker payments from insurance invoices
    question: Which payments has my broker collected on insurance invoices?
  - id: v2_billing_payments_export_csv
    intent: Export broker payments as CSV
    question: Can I download my broker's payment history as a CSV file?
  - id: v2_billing_payments_filter_options
    intent: Get filter options for broker payments
    question: What filters can I apply to the broker payments list?
  - id: v2_billing_payments_stats
    intent: Get billing dashboard payment stats
    question: How many payments are at risk on my billing dashboard?
  - id: v2_billing_payments_read
    intent: Get a broker payment from an invoice
    question: What is the status of a specific payment on an insurance invoice?
  - id: v2_billing_payments_partial_update
    intent: Update a payment
    question: How do I change the commission or min earned premium shown on a payment?
  - id: v2_billing_payments_stripe_receipt
    intent: Get a Stripe receipt for a payment
    question: Can I get the Stripe receipt details for a checkout payment?
  - id: v2_billing_refunds_list
    intent: List refunded payments
    question: Which payments have been refunded on my insurance invoices?
  phrasing_ops: 9
  slug: 1fort-billing-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: ai-customization-types API'
  phrasing_intents:
  - id: ai-customization-types_list
    intent: List AI customization types
    question: What kinds of AI customization types are available for brokers?
  - id: ai-customization-types_read
    intent: Get one AI customization type
    question: How do I look up a single AI customization type by ID?
  phrasing_ops: 2
  slug: 1fort-broker-ai-customization-types-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: ai-customizations API'
  phrasing_intents:
  - id: broker_ai-customizations_list
    intent: List AI customizations for a broker
    question: Which AI customizations are set up for my broker agency?
  - id: broker_ai-customizations_create
    intent: Create an AI customization for a broker
    question: How do I add a new AI customization to a broker agency?
  - id: broker_ai-customizations_read
    intent: Get one AI customization for a broker
    question: What value is set for a specific AI customization on a broker?
  - id: broker_ai-customizations_update
    intent: Replace a broker AI customization
    question: How do I overwrite a broker's AI customization entirely?
  - id: broker_ai-customizations_partial_update
    intent: Change part of a broker AI customization
    question: Can I change just the value of a broker AI customization?
  - id: broker_ai-customizations_delete
    intent: Delete a broker AI customization
    question: How do I remove an AI customization from a broker?
  phrasing_ops: 6
  slug: 1fort-broker-ai-customizations-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Broker Ams Integration API
  phrasing_intents:
  - id: v2_broker_integrations_ams_list
    intent: List AMS integrations
    question: Which AMS integrations are set up for my broker?
  - id: v2_broker_integrations_ams_create
    intent: Add an AMS integration
    question: How do I connect my broker account to an AMS provider?
  - id: v2_broker_integrations_ams_read
    intent: Get an AMS integration
    question: What are the details of one AMS integration?
  - id: v2_broker_integrations_ams_update
    intent: Replace an AMS integration
    question: How do I overwrite all fields of an AMS integration?
  - id: v2_broker_integrations_ams_partial_update
    intent: Update fields of an AMS integration
    question: Can I change just the email on an AMS integration?
  - id: v2_broker_integrations_ams_delete
    intent: Delete an AMS integration
    question: How do I disconnect an AMS integration?
  phrasing_ops: 6
  slug: 1fort-broker-ams-integration-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** mixed; some endpoints are public, others require JWT (per endpoint).'
  name: 1Fort Broker API
  phrasing_intents:
  - id: broker_list
    intent: List brokers
    question: Which brokers are set up in 1Fort?
  - id: broker_create
    intent: Create a broker
    question: How do I set up a new broker account?
  - id: broker_accept-invite_create
    intent: Accept a broker invite
    question: How does a broker user accept an invite to join an agency?
  - id: broker_clients_list
    intent: List a broker's clients
    question: Who are the clients of a broker?
  - id: broker_clients_create
    intent: Create a broker client
    question: How do I add a new client to a broker?
  - id: broker_clients_invites_list
    intent: List client invites
    question: Which invites have been sent to a client?
  - id: broker_clients_invites_create
    intent: Send an invite to a broker client
    question: How do I send an invitation to one of my broker's clients?
  - id: broker_clients_invites_cancel_invite
    intent: Cancel a client invite
    question: How do I withdraw an invitation sent to a client?
  phrasing_ops: 27
  slug: 1fort-broker-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: clients API'
  phrasing_intents:
  - id: broker_clients_agents_list
    intent: List agents for a client
    question: Which agents are assigned to a particular client?
  - id: broker_clients_users_list
    intent: List users for a client
    question: Who are the users set up on a client's account?
  - id: broker_clients_add_agents
    intent: Add an agent to a client
    question: How do I add a new agent to a client's account?
  - id: broker_clients_client_invite_remind
    intent: Remind a client to accept their invite
    question: How do I send a reminder to a client who hasn't accepted their invite?
  - id: broker_clients_add_prefilled_forms
    intent: Add prefilled forms to a client
    question: How do I upload prefilled forms for a client?
  phrasing_ops: 5
  slug: 1fort-broker-clients-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: email_preferences API'
  phrasing_intents:
  - id: broker_email_preferences_read
    intent: Get a broker agency's email preferences
    question: Which automated emails are sent to brokers and insureds in my agency?
  - id: broker_email_preferences_partial_update
    intent: Update a broker agency's email preferences
    question: How do I stop all automated emails to brokers in my agency?
  phrasing_ops: 2
  slug: 1fort-broker-email-preferences-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: 1Fort Broker Google API
  phrasing_intents:
  - id: google_workspace_broker_oauth_permissions_list
    intent: Complete a Google Workspace integration
    question: How do I finish setting up a Google Workspace integration for a broker?
  phrasing_ops: 1
  slug: 1fort-broker-google-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Broker Groups API
  phrasing_intents:
  - id: broker_groups_list
    intent: List a broker's user groups
    question: Which user groups does a broker have?
  - id: broker_groups_create
    intent: Create a broker user group
    question: How do I create a new user group for a broker?
  - id: broker_groups_members_list
    intent: List a broker group's memberships
    question: Who are the members of a particular broker group?
  - id: broker_groups_members_create
    intent: Add a user to a broker group
    question: How do I put a broker user into a group?
  - id: broker_groups_members_delete
    intent: Remove a user from a broker group
    question: How do I take a user out of a broker group?
  - id: broker_groups_read
    intent: Get a broker user group
    question: What are the details of one broker group?
  - id: broker_groups_update
    intent: Replace a broker group's details
    question: How do I overwrite all the fields of a broker group?
  - id: broker_groups_partial_update
    intent: Partially update a broker group
    question: Can I change just a broker group's phone number without resending everything?
  phrasing_ops: 9
  slug: 1fort-broker-groups-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: 1Fort Broker Office365 API
  phrasing_intents:
  - id: office365_broker_permissions_list
    intent: Set Office 365 admin permissions for brokers
    question: How does an Office 365 admin grant permissions to the broker integration?
  phrasing_ops: 1
  slug: 1fort-broker-office365-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: 1Fort Broker Office365 Individual API
  phrasing_intents:
  - id: office365_broker_individual_permissions_list
    intent: Complete Office 365 OAuth for an individual
    question: How do I finish the individual user Office 365 login with an OAuth code?
  phrasing_ops: 1
  slug: 1fort-broker-office365-individual-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: proposal-preferences API'
  phrasing_intents:
  - id: broker_proposal-preferences_read
    intent: Get a broker's proposal branding
    question: What branding style and colors are set for a broker's executive proposals?
  - id: broker_proposal-preferences_partial_update
    intent: Update a broker's proposal branding
    question: How do I change the proposal design style for a broker?
  phrasing_ops: 2
  slug: 1fort-broker-proposal-preferences-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Broker Settings API
  phrasing_intents:
  - id: broker_domain-authentications_list
    intent: List a broker's domain authentication records
    question: What DNS records does my agency need to authenticate its email domain?
  - id: broker_domain-authentications_verify
    intent: Verify a broker's domain authentication
    question: How do I confirm my agency's DNS records are set up correctly?
  phrasing_ops: 2
  slug: 1fort-broker-settings-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: take-rates API'
  phrasing_intents:
  - id: broker_take-rates_list
    intent: List a broker's take rates
    question: What take rates does a broker apply to its customers?
  - id: broker_take-rates_read
    intent: Get a broker take rate
    question: What financing and card take rates does a broker set?
  - id: broker_take-rates_update
    intent: Set a broker take rate
    question: How do I overwrite a broker's take rate for a financing range?
  - id: broker_take-rates_partial_update
    intent: Change a broker take rate
    question: Can I change just the wire take rate for a broker?
  phrasing_ops: 4
  slug: 1fort-broker-take-rates-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: user-ai-customizations API'
  phrasing_intents:
  - id: broker_user-ai-customizations_list
    intent: List my personal AI customizations
    question: What personal AI customizations have I saved?
  - id: broker_user-ai-customizations_create
    intent: Save a personal AI customization
    question: How do I save my own AI customization for an agency?
  - id: broker_user-ai-customizations_read
    intent: Get one of my personal AI customizations
    question: How do I read a single personal AI customization?
  - id: broker_user-ai-customizations_update
    intent: Replace a personal AI customization
    question: How do I overwrite a personal AI customization entirely?
  - id: broker_user-ai-customizations_partial_update
    intent: Change part of a personal AI customization
    question: Can I change just the value of a personal AI customization?
  - id: broker_user-ai-customizations_delete
    intent: Delete a personal AI customization
    question: How do I delete a personal AI customization I no longer need?
  phrasing_ops: 6
  slug: 1fort-broker-user-ai-customizations-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker: users API'
  phrasing_intents:
  - id: broker_users_me_notification-preferences_read
    intent: Get my notification preferences
    question: Which email notifications am I currently receiving?
  - id: broker_users_me_notification-preferences_partial_update
    intent: Update my broker email notifications
    question: How do I stop follow-up emails to underwriters but keep other notifications?
  - id: broker_users_me_proposal-preferences_read
    intent: Get my proposal download defaults
    question: What does my proposal download include by default?
  - id: broker_users_me_proposal-preferences_partial_update
    intent: Set default proposal download settings
    question: How do I make every broker proposal include recommended coverages?
  phrasing_ops: 4
  slug: 1fort-broker-users-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): applications API'
  phrasing_intents:
  - id: v2_broker_applications_list
    intent: List applications for a broker
    question: Which applications has a broker submitted?
  - id: v2_broker_applications_read
    intent: Get a broker application
    question: What are the details of one application?
  phrasing_ops: 2
  slug: 1fort-broker-v2-applications-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): clients API'
  phrasing_intents:
  - id: v2_broker_clients_list
    intent: List insured businesses
    question: Which insured businesses are assigned to a particular broker user?
  - id: v2_broker_clients_read
    intent: Retrieve an insured business
    question: What details are stored for one insured business?
  - id: v2_broker_clients_archive
    intent: Archive an insured business
    question: Can I archive an insured business that still has active applications or quotes?
  - id: v2_broker_clients_toggle_favorite
    intent: Favorite or unfavorite an insured business
    question: How do I mark an insured business as a favorite?
  - id: v2_broker_clients_unarchive
    intent: Restore an archived insured business
    question: Can I bring an archived insured business back into the active list?
  phrasing_ops: 5
  slug: 1fort-broker-v2-clients-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): coverages API'
  phrasing_intents:
  - id: v2_broker_coverages_list
    intent: List broker coverages
    question: Which coverages are active for a given insured?
  - id: v2_broker_coverages_read
    intent: Get a coverage
    question: What are the details of one coverage?
  phrasing_ops: 2
  slug: 1fort-broker-v2-coverages-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): email-templates API'
  phrasing_intents:
  - id: v2_broker_email-templates_manual-application-multi-coverage-template_list
    intent: Render the combined underwriter email template
    question: How does the combined underwriter email show every coverage in one message?
  phrasing_ops: 1
  slug: 1fort-broker-v2-email-templates-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): quote-policies API'
  phrasing_intents:
  - id: v2_broker_quote-policies_list
    intent: List quote policies for a broker
    question: Which quote policies has my broker issued?
  - id: v2_broker_quote-policies_export_csv
    intent: Export quote policies to CSV
    question: How do I download all my quote policies as a CSV?
  - id: v2_broker_quote-policies_read
    intent: Get a quote policy
    question: What are the details of one quote policy?
  - id: v2_broker_quote-policies_get_document
    intent: Get a document attached to a quote policy
    question: How do I download a document attached to a quote policy?
  phrasing_ops: 4
  slug: 1fort-broker-v2-quote-policies-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): quotes API'
  phrasing_intents:
  - id: v2_broker_quotes_list
    intent: List broker quotes
    question: Which quotes have tasks waiting on them?
  - id: v2_broker_quotes_filter_options
    intent: Get filter options for quotes
    question: Which carriers and wholesalers appear in my quotes?
  - id: v2_broker_quotes_read
    intent: Get a quote
    question: What are the details of one quote?
  - id: v2_broker_quotes_partial_update
    intent: Toggle underwriter follow-up emails
    question: Can I stop follow-up emails to underwriters for a quote?
  phrasing_ops: 4
  slug: 1fort-broker-v2-quotes-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): storefront API'
  phrasing_intents:
  - id: v2_broker_storefront_list
    intent: Get my broker storefront
    question: What does my broker storefront contain?
  phrasing_ops: 1
  slug: 1fort-broker-v2-storefront-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort broker (v2): team-users API'
  phrasing_intents:
  - id: v2_broker_team-users_list
    intent: List broker team members and mailbox users
    question: Who are the members of my broker team?
  phrasing_ops: 1
  slug: 1fort-broker-v2-team-users-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Business Admin API
  phrasing_intents:
  - id: broker_clients_admin-users_list
    intent: List a client's business admin users
    question: Which business admin users are set up for a client?
  phrasing_ops: 1
  slug: 1fort-business-admin-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Business API
  phrasing_intents:
  - id: business_list
    intent: Get my business details
    question: What are my business details in 1Fort?
  - id: business_business_agents
    intent: List my business agents
    question: Who are the agents assigned to my business?
  - id: business_business_broker
    intent: Get my business broker
    question: Which broker is assigned to my business?
  - id: business_notify_business_broker
    intent: Notify my business broker
    question: How do I notify my business broker of a change?
  phrasing_ops: 4
  slug: 1fort-business-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Business Broker Users API
  phrasing_intents:
  - id: business-broker-users_list
    intent: List broker users in my business
    question: Which users are set up as brokers in my business?
  phrasing_ops: 1
  slug: 1fort-business-broker-users-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Business User API
  phrasing_intents:
  - id: business-employee-type-permission_list
    intent: List employee type permissions
    question: Which employee types have what permissions in my business?
  - id: business-employee-type-permission_create
    intent: Grant an employee type a set of permissions
    question: How do I give a new employee type access to certain features?
  - id: business-employee-type-permission_read
    intent: Get one employee type permission
    question: What permissions does a specific employee type have?
  - id: business-employee-type-permission_partial_update
    intent: Change an employee type's permissions
    question: Can I change the permissions of an existing employee type?
  - id: business-employee-type-permission_delete
    intent: Revoke an employee type's permissions
    question: How do I remove an employee type's permissions?
  - id: business-group_list
    intent: List business user groups
    question: What user groups exist in my business?
  - id: business-group_create
    intent: Create a business user group
    question: How do I create a new group for my business users?
  - id: business-group_read
    intent: Get a business group's details
    question: What permissions does a particular business group have?
  phrasing_ops: 26
  slug: 1fort-business-user-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Carrier API
  phrasing_intents:
  - id: carriers_list
    intent: List carriers
    question: Which carriers are available to me?
  - id: carriers-wholesalers_list
    intent: List carriers and wholesalers together
    question: Can I see carriers and wholesalers in one list?
  - id: carriers_direct_products
    intent: List direct products of carriers
    question: Which direct carriers can I write business for?
  - id: wholesalers_list
    intent: List wholesalers
    question: Which wholesalers are available?
  phrasing_ops: 4
  slug: 1fort-carrier-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Checkout and payment session endpoints. **Access:** public; no authentication required.
  name: 1Fort Checkout API
  phrasing_intents:
  - id: checkout_invoices_list
    intent: Get invoices for the payment checkout
    question: Which invoices are shown in the payment checkout?
  - id: checkout_invoices_create_payment_intent
    intent: Start a Stripe payment for selected invoices
    question: How do I start a Stripe payment for several invoices at once?
  - id: checkout_invoices_search
    intent: Find payable checkout invoices
    question: Which checkout invoices are payable for my active storefront?
  - id: checkout_invoices_pdf
    intent: Download a checkout invoice PDF
    question: How do I download the PDF of a checkout invoice?
  - id: checkout_invoices_proposal
    intent: Generate a customer proposal PDF
    question: How does the customer see the insurance proposal PDF behind a checkout invoice?
  - id: checkout_invoices_receipt
    intent: Download a paid checkout invoice receipt
    question: How do I download the receipt PDF for a paid checkout invoice?
  - id: checkout_sessions_list
    intent: List checkout sessions
    question: What checkout sessions exist for my storefront?
  - id: checkout_sessions_read
    intent: Retrieve a checkout session
    question: How do I look up one checkout session by ID?
  phrasing_ops: 11
  slug: 1fort-checkout-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent API
  phrasing_intents:
  - id: agent_get_attachment
    intent: Get an email attachment's metadata
    question: What is the size and MIME type of an attachment on an email?
  - id: agent_get_attachment_content
    intent: Download an email attachment's content
    question: How do I download the actual file behind an email attachment?
  - id: agent_get_email
    intent: Get a full email with its attachments
    question: Who sent an email, and who was it to?
  - id: agent_update_email
    intent: Set an email's classification or status
    question: How do I mark an email as personal insurance?
  - id: agent_get_email_content
    intent: Get an email's full body content
    question: How do I get the complete email body for processing?
  phrasing_ops: 5
  slug: 1fort-email-ai-agent-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Attachments API
  phrasing_intents:
  - id: agent_update_attachment_metadata
    intent: Update an email attachment's metadata
    question: How do I record the document type and processing status on an email attachment?
  - id: patchV2BrokerAgentEmailsByEmailPkAttachmentsByIdMetadata
    intent: Patch an email attachment's metadata
    question: Can I patch an email attachment's metadata without resending unchanged fields?
  phrasing_ops: 2
  slug: 1fort-email-ai-agent-attachments-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Businesses API
  phrasing_intents:
  - id: agent_search_businesses
    intent: Search businesses for linking profiles
    question: How do I find a business by name or domain to link an EmailInsured profile?
  - id: agent_get_business
    intent: Get a business with its linked profiles
    question: What details are stored for a business and which profiles are linked?
  phrasing_ops: 2
  slug: 1fort-email-ai-agent-businesses-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Entities API
  phrasing_intents:
  - id: agent_search_entities
    intent: Search a broker's business entities
    question: How do I find the active policies and quotes for a broker's business?
  phrasing_ops: 1
  slug: 1fort-email-ai-agent-entities-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Markets API
  phrasing_intents:
  - id: agent_create_market_transaction
    intent: Log a market transaction attempt
    question: Did the agent's attempt to upsert a market succeed or fail?
  - id: agent_upsert_market
    intent: Create or update a broker market
    question: How do I add a new market for my broker?
  phrasing_ops: 2
  slug: 1fort-email-ai-agent-markets-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Profiles API
  phrasing_intents:
  - id: agent_get_profile
    intent: Get a profile's details
    question: How do I see the full details of an insured profile?
  - id: agent_create_profile_v2
    intent: Create an insured profile
    question: How do I create a new insured profile from extracted data?
  - id: agent_update_profile_v2
    intent: Replace a profile's data
    question: How do I overwrite an entire profile's data?
  - id: agent_search_profiles
    intent: Search broker profiles with an OpenSearch query
    question: How do I search a broker's insured profiles with a full-text query?
  - id: getV2BrokerAgentProfilesById
    intent: Get a profile by ID
    question: How do I fetch one profile by its ID?
  - id: postV2BrokerAgentProfilesById
    intent: Create a profile by ID
    question: How do I create a profile using a specific profile ID?
  - id: putV2BrokerAgentProfilesById
    intent: Replace a profile by ID
    question: How do I overwrite a profile's data when I have its ID?
  - id: agent_get_business_candidates
    intent: Get business candidates for a profile
    question: Which existing businesses match this profile best?
  phrasing_ops: 11
  slug: 1fort-email-ai-agent-profiles-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI Agent - Reference Data API
  phrasing_intents:
  - id: agent_search_carriers
    intent: Search carriers with an OpenSearch query
    question: How do I find carriers by name with a fuzzy search?
  - id: agent_search_coverage_types
    intent: Search coverage types with an OpenSearch query
    question: How do I find a coverage type by its code?
  - id: agent_search_wholesalers
    intent: Search wholesalers and MGAs with an OpenSearch query
    question: How do I find a wholesaler or MGA by name?
  phrasing_ops: 3
  slug: 1fort-email-ai-agent-reference-data-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Email AI API
  phrasing_intents:
  - id: v2_broker_users_list
    intent: List email users for a broker
    question: Which mailboxes has my broker set up for email integration?
  - id: v2_broker_users_read
    intent: Get an email user
    question: What details are stored for one email user?
  - id: v2_broker_attachments_list
    intent: List email attachments for a business
    question: Which attachments have been linked to emails for a business?
  - id: v2_broker_emails_list
    intent: List emails linked to a business
    question: Which emails are linked to a business?
  phrasing_ops: 4
  slug: 1fort-email-ai-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): attachments API'
  phrasing_intents:
  - id: v2_broker_attachments_read
    intent: Get an email attachment
    question: How do I see the details of an email attachment?
  - id: v2_broker_attachments_download
    intent: Download an email attachment
    question: How do I download the file behind an email attachment?
  phrasing_ops: 2
  slug: 1fort-email-ai-v2-attachments-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): carriers API'
  phrasing_intents:
  - id: v2_broker_agent_carriers_match_create
    intent: Match a carrier name to records
    question: How do I match a carrier name to the carrier database?
  - id: v2_broker_agent_carriers_match_schema_list
    intent: Get the carrier match schema
    question: What fields does the carrier name match endpoint expect?
  - id: v2_broker_agent_carriers_search_schema_list
    intent: Get the OpenSearch schema for carriers
    question: What does the OpenSearch query schema for carriers look like?
  phrasing_ops: 3
  slug: 1fort-email-ai-v2-carriers-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): coverage-types API'
  phrasing_intents:
  - id: v2_broker_agent_coverage-types_match_create
    intent: Match a coverage type name to records
    question: How do I map a coverage type name to the database records?
  - id: v2_broker_agent_coverage-types_match_schema_list
    intent: Get the coverage type match schema
    question: What fields does the coverage type match endpoint expect?
  - id: v2_broker_agent_coverage-types_search_schema_list
    intent: Get the OpenSearch coverage type search schema
    question: What does the OpenSearch query schema look like for coverage type search?
  phrasing_ops: 3
  slug: 1fort-email-ai-v2-coverage-types-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): emails API'
  phrasing_intents:
  - id: v2_broker_agent_emails_attachments_metadata_schema_list
    intent: Get an email attachment's metadata schema
    question: What fields does an email attachment's metadata record expect?
  - id: v2_broker_agent_emails_schema_list
    intent: Get an email's metadata schema
    question: What metadata fields does a broker email record expect?
  - id: v2_broker_emails_read
    intent: Retrieve a broker email with attachments
    question: How do I fetch a broker email along with its attachments?
  phrasing_ops: 3
  slug: 1fort-email-ai-v2-emails-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: '1Fort email_ai (v2): gmail API'
  phrasing_intents:
  - id: v2_broker_gmail_webhook_create
    intent: Process a Gmail push notification
    question: How does a broker receive Gmail push notifications from Pub/Sub?
  phrasing_ops: 1
  slug: 1fort-email-ai-v2-gmail-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: '1Fort email_ai (v2): office365 API'
  phrasing_intents:
  - id: v2_broker_office365_webhook_create
    intent: Subscribe to Office 365 push changes
    question: How does a broker subscribe 1Fort to push email notifications from Outlook?
  phrasing_ops: 1
  slug: 1fort-email-ai-v2-office365-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): profiles API'
  phrasing_intents:
  - id: v2_broker_agent_profiles_schema_list
    intent: Get the agent profile schema
    question: What fields does an agent profile need?
  - id: v2_broker_agent_profiles_search_schema_list
    intent: Get the OpenSearch query schema for profiles
    question: What fields can I search broker agent profiles on?
  - id: v2_broker_agent_profiles_create-business_schema_list
    intent: Get the schema for creating a business on a profile
    question: What does a new business need when created on an agent profile?
  - id: v2_broker_agent_profiles_link-business_schema_list
    intent: Get the schema for linking a business to a profile
    question: What does a business need when linked to an agent profile?
  - id: v2_broker_agent_profiles_link-email_schema_list
    intent: Get the schema for linking an email to a profile
    question: What does an email need when linked to an agent profile?
  - id: getV2BrokerAgentProfilesByIdSchema
    intent: Get the schema for a single agent profile
    question: What fields does a specific broker agent profile have?
  - id: v2_broker_agent_profiles_binders_list
    intent: List binders on an agent profile
    question: Which binders are on this broker agent profile?
  - id: v2_broker_agent_profiles_binders_create
    intent: Create a binder on an agent profile
    question: How do I create a binder on a broker agent profile?
  phrasing_ops: 51
  slug: 1fort-email-ai-v2-profiles-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort email_ai (v2): wholesalers API'
  phrasing_intents:
  - id: v2_broker_agent_wholesalers_match_create
    intent: Match a wholesaler name to records
    question: How do I match a wholesaler or MGA name to the wholesaler database?
  - id: v2_broker_agent_wholesalers_match_schema_list
    intent: Get the wholesaler match schema
    question: What fields does the wholesaler name match endpoint expect?
  - id: v2_broker_agent_wholesalers_search_schema_list
    intent: Get the OpenSearch schema for wholesaler search
    question: What does the OpenSearch query schema look like for wholesaler search?
  phrasing_ops: 3
  slug: 1fort-email-ai-v2-wholesalers-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort google_workspace (v2) API
  phrasing_intents:
  - id: v2_broker_integrations_google_dwd_list
    intent: List Google Workspace DWD integrations
    question: Which Google Workspace domains have DWD integrations set up?
  - id: v2_broker_integrations_google_dwd_connect
    intent: Set up a Google Workspace DWD integration
    question: How do I connect a Google Workspace domain with Domain-Wide Delegation?
  - id: v2_broker_integrations_google_dwd_read
    intent: Get a Google Workspace DWD integration
    question: What scopes and super admin does a DWD integration use?
  - id: v2_broker_integrations_google_dwd_update
    intent: Update a Google Workspace DWD integration
    question: Can I change the super admin email on an existing DWD integration?
  - id: v2_broker_integrations_google_dwd_partial_update
    intent: Update a Google Workspace DWD integration
    question: Can I change the scopes on a DWD integration?
  - id: v2_broker_integrations_google_dwd_verify
    intent: Verify a Google Workspace DWD integration
    question: How do I confirm the Domain-Wide Delegation setup in the Google Admin Console?
  - id: v2_broker_integrations_google_oauth_list
    intent: List Google OAuth integrations
    question: Which Google OAuth integrations exist for my broker?
  - id: v2_broker_integrations_google_oauth_connect
    intent: Start a Google OAuth integration
    question: How do I begin the OAuth consent flow for a Google Workspace domain?
  phrasing_ops: 10
  slug: 1fort-google-workspace-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** mixed; some endpoints are public, others require JWT or an API key (per endpoint).'
  name: 1Fort herald (v2) API
  phrasing_intents:
  - id: v2_broker_coverage-types_list
    intent: List broker coverage types
    question: What coverage types does a broker have access to?
  - id: v2_broker_coverage-types_read
    intent: Get a broker coverage type
    question: What does a particular broker coverage type include?
  - id: v2_broker_quotes_proposal-content_list
    intent: List a quote's proposal content
    question: What proposal content has been set for a quote?
  - id: v2_broker_quotes_proposal-content_update
    intent: Update a quote's proposal content
    question: Can I change the proposal content on a quote?
  - id: v2_broker_quotes_proposal-pdf_list
    intent: Generate a proposal PDF for a quote
    question: How do I generate a proposal PDF for an insurance quote?
  - id: v2_coverage-types_list
    intent: List coverage types
    question: Which coverage types are available?
  - id: v2_coverage-types_read
    intent: Look up a coverage type
    question: What does a particular coverage type cover?
  - id: v2_herald_webhook_create
    intent: Create a Herald webhook
    question: How do I set up a webhook for Herald events?
  phrasing_ops: 11
  slug: 1fort-herald-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort indications (v2) API
  phrasing_intents:
  - id: v2_broker_indications_list
    intent: List and filter a broker's indications
    question: Which indications does a broker have, and can I page through them?
  - id: v2_broker_indications_create_quote
    intent: Add an external quote to a broker
    question: How do I add a competitor's quote to a broker's application?
  - id: v2_broker_indications_get_overview
    intent: Get an overview of a broker's indications
    question: What does the overall indications overview look like for a broker?
  - id: v2_broker_indications_read
    intent: Retrieve one indication
    question: How do I view a single indication?
  - id: v2_broker_indications_get_file
    intent: Download a file from an indication
    question: How do I download a file attached to an indication?
  - id: v2_broker_indications_get_surplus_file
    intent: Get a surplus file from an indication
    question: Can I download the surplus file attached to an indication?
  phrasing_ops: 6
  slug: 1fort-indications-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort insurance (v2) API
  phrasing_intents:
  - id: v2_broker_insurance-coverage-types_list
    intent: List insurance coverage types
    question: What coverage types can I offer brokers?
  - id: v2_broker_insurance-coverage-types_read
    intent: Get an insurance coverage type
    question: What does a specific insurance coverage type include?
  - id: v2_broker_coverage-terms_list
    intent: List a broker's coverage terms
    question: What coverage terms has my broker set up?
  - id: v2_broker_coverage-terms_create
    intent: Create a broker's coverage terms
    question: How do I add a new coverage term for a broker?
  - id: v2_broker_coverage-terms_read
    intent: Get a broker's coverage terms
    question: What lines, limits and deductibles are in a broker's coverage terms?
  phrasing_ops: 5
  slug: 1fort-insurance-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Invitations for broker and business users. **Access:** mixed; some endpoints are public, others require JWT (per endpoint).
  name: 1Fort Invite API
  phrasing_intents:
  - id: invite_list
    intent: List pending business user invites
    question: Who has been invited to my business but hasn't accepted yet?
  - id: invite_create
    intent: Send an invite to a new business user
    question: How do I invite a new person to my business?
  - id: invite_accept_accept_business_user
    intent: Accept a business user invite by email
    question: How do I accept an email invite to a business?
  - id: invite_accept_accept_business_user_google
    intent: Accept a business user invite with Google
    question: Can I accept a business invite using my Google account?
  - id: invite_accept_accept_business_user_office_365
    intent: Accept a business user invite with Office 365
    question: Can I accept a business invite through my Microsoft account?
  - id: invite_validate_create
    intent: Validate a business invite token
    question: Can I check whether a business invite token is still valid?
  - id: invite_delete
    intent: Cancel a business user invite
    question: How do I withdraw an invitation I sent by mistake?
  phrasing_ops: 7
  slug: 1fort-invite-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Legal documents and agreements. **Access:** requires a JWT access token.
  name: 1Fort Legal API
  phrasing_intents:
  - id: legal-documents_list
    intent: List legal documents
    question: Which terms and conditions does my account need to sign?
  - id: legal-documents_read
    intent: Read a legal document
    question: Can I read the terms of service or privacy policy before signing?
  - id: legal-documents_sign
    intent: Sign a legal document
    question: How do I accept the terms and conditions?
  phrasing_ops: 3
  slug: 1fort-legal-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort market (v2) API
  phrasing_intents:
  - id: v2_broker_markets_list
    intent: List markets a broker can submit to
    question: Which carriers and wholesalers can my broker submit to?
  - id: v2_broker_markets_create
    intent: Add a carrier or wholesaler market
    question: How do I add a carrier to my broker account's list of markets?
  - id: v2_broker_markets_read
    intent: Get a market's details
    question: What carrier and wholesaler does a given market belong to?
  - id: v2_broker_markets_update
    intent: Replace a market's details
    question: Can I overwrite every field of an existing market record in one call?
  - id: v2_broker_markets_partial_update
    intent: Change selected fields of a market
    question: Can I change just the commission percentage on an existing market?
  - id: v2_broker_markets_delete
    intent: Remove a market from the broker list
    question: How do I stop a carrier or wholesaler from appearing in my broker markets?
  - id: v2_broker_markets_documents_download_document
    intent: Download a market's appetite or restrictions document
    question: How do I download the appetite or restrictions document for a market?
  - id: v2_broker_producers_list
    intent: List producers my broker manages
    question: Which producers has my broker set up for submitting to markets?
  phrasing_ops: 13
  slug: 1fort-market-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Markets API
  phrasing_intents:
  - id: v2_broker_markets_available_markets
    intent: List markets available for a submission
    question: Which insurance markets can I submit an application to?
  - id: v2_broker_markets_broker_submit
    intent: Submit an application to markets as a broker
    question: How does a broker submit an application to markets?
  phrasing_ops: 2
  slug: 1fort-markets-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Markets - Business API
  phrasing_intents:
  - id: v2_markets_submit
    intent: Submit a business insurance application to markets
    question: How do I submit a business coverage application to insurance markets?
  phrasing_ops: 1
  slug: 1fort-markets-business-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort office365 (v2) API
  phrasing_intents:
  - id: v2_broker_integrations_office365_list
    intent: List broker Office365 integrations
    question: Which broker agencies have an Office365 integration set up?
  - id: v2_broker_integrations_office365_connect
    intent: Start broker Office365 integration
    question: How do I start the Office365 integration for my broker agency?
  - id: v2_broker_integrations_office365_individual_list
    intent: List individual Office365 integrations
    question: Which individual users have their Office365 accounts integrated?
  - id: v2_broker_integrations_office365_individual_connect
    intent: Start an individual's Office365 OAuth flow
    question: How do I start the Office365 OAuth flow for a single user?
  - id: v2_broker_integrations_office365_individual_read
    intent: Get an individual Office365 integration
    question: What status is a specific individual's Office365 integration in?
  - id: v2_broker_integrations_office365_individual_delete
    intent: Disconnect an individual Office365 integration
    question: How do I disconnect a single user's Office365 account?
  - id: v2_broker_integrations_office365_read
    intent: Get a broker Office365 integration
    question: What is the status of my broker agency's Office365 integration?
  - id: v2_broker_integrations_office365_reconnect
    intent: Reconnect a broker Office365 integration
    question: How do I reconnect a broker agency's Office365 integration?
  phrasing_ops: 8
  slug: 1fort-office365-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort premium_finance (v2) API
  phrasing_intents:
  - id: v2_broker_insurance-invoices_premium-finance-plans_list
    intent: List premium finance plans for an invoice
    question: Which premium finance plans are set up for a particular insurance invoice?
  - id: v2_broker_insurance-invoices_premium-finance-plans_create
    intent: Create a premium finance plan for an invoice
    question: How do I set up a premium finance plan for an insurance invoice?
  - id: v2_broker_premium-finance-plans_read
    intent: Retrieve a premium finance plan
    question: What are the details of one premium finance plan?
  - id: v2_broker_premium-finance-plans_cancel
    intent: Cancel a premium finance plan
    question: How do I cancel a premium finance plan?
  phrasing_ops: 4
  slug: 1fort-premium-finance-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort quote_ai (v2) API
  phrasing_intents:
  - id: v2_broker_coverages_analyze-quotes_list
    intent: List AI analysis quotes for a coverage application
    question: What AI-generated quotes were returned for a coverage application?
  - id: v2_broker_coverages_analyze-quotes_read
    intent: Retrieve one AI analysis quote
    question: How do I read a single analysis quote for a coverage application?
  - id: v2_broker_coverages_chat_list
    intent: List messages in a coverage application chat
    question: What messages have been sent in the chat for a coverage application?
  - id: v2_broker_coverages_chat_create
    intent: Send a message in a coverage application chat
    question: How do I send a message to the chat on a coverage application?
  - id: v2_broker_coverages_chat_uploaded_files
    intent: List files uploaded to a coverage application chat
    question: Which files have been uploaded to the chat on a coverage application?
  - id: v2_broker_policy-chat_list
    intent: List messages in a policy chat
    question: What messages have been sent in the policy chat?
  - id: v2_broker_policy-chat_create
    intent: Send a message in a policy chat
    question: How do I send a message to the policy chat?
  - id: v2_broker_policy-chat_uploaded_files
    intent: List files uploaded to a policy chat
    question: Which files have been uploaded to the policy chat?
  phrasing_ops: 20
  slug: 1fort-quote-ai-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote: applications API'
  phrasing_intents:
  - id: applications_quotes_list
    intent: List quotes for an application
    question: What quotes have been issued for a business application?
  - id: applications_quotes_read
    intent: Retrieve a quote on an application
    question: How do I look up one quote on a business application?
  phrasing_ops: 2
  slug: 1fort-quote-applications-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote: clients API'
  phrasing_intents:
  - id: broker_clients_quotes_list
    intent: List quotes for a client
    question: What quotes have been issued to a particular client?
  - id: broker_clients_quotes_read
    intent: Retrieve one quote for a client
    question: How do I look up a single quote issued to a client?
  - id: broker_clients_quotes_request_to_bind
    intent: Request to bind a quote
    question: How do I bind a quote so it turns into a policy?
  - id: broker_clients_quotes_download_pdf
    intent: Download a quote as a PDF
    question: Can I download a client's quote as a PDF?
  - id: broker_clients_quotes_download_quote_file
    intent: Download a file attached to a quote
    question: Can I download an attachment that came with a quote?
  - id: broker_clients_quotes_invoice
    intent: Get invoices for a quote
    question: Which invoices were generated from a quote?
  - id: clients_quote-change-requests_create
    intent: Request changes to a quote
    question: How do I ask the carrier to change a quote I sent?
  phrasing_ops: 7
  slug: 1fort-quote-clients-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote: quotes API'
  phrasing_intents:
  - id: quotes_list
    intent: List business insurance quotes
    question: What quotes have I issued to my business?
  - id: quotes_read
    intent: Retrieve a business insurance quote
    question: How do I view the details of one quote?
  - id: quotes_download_pdf
    intent: Download a business quote as PDF
    question: Can I download a quote as a PDF?
  phrasing_ops: 3
  slug: 1fort-quote-quotes-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): application API'
  phrasing_intents:
  - id: v2_broker_application_visible-tasks_list
    intent: List tasks visible to a business on an application
    question: Which tasks does a business need to complete on an application?
  - id: v2_broker_application_visible-tasks_read
    intent: Get one visible task on an application
    question: How do I read a single task a business can see on an application?
  phrasing_ops: 2
  slug: 1fort-quote-v2-application-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): binders API'
  phrasing_intents:
  - id: v2_broker_binders_list
    intent: List binders for a broker
    question: Which binders have I issued as a broker?
  - id: v2_broker_binders_read
    intent: Retrieve a binder
    question: How do I look up one binder by its ID?
  - id: v2_broker_binders_get_document
    intent: Get a binder document
    question: How do I download a document attached to a binder?
  phrasing_ops: 3
  slug: 1fort-quote-v2-binders-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** public; no authentication required.'
  name: '1Fort quote (v2): checkout API'
  phrasing_intents:
  - id: v2_checkout_read
    intent: Check out a quote
    question: How do I check out a quote to start the policy purchase?
  phrasing_ops: 1
  slug: 1fort-quote-v2-checkout-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): cios API'
  phrasing_intents:
  - id: v2_broker_cios_list
    intent: List brokers' certificates of insurance
    question: Which certificates of insurance does a broker hold?
  - id: v2_broker_cios_read
    intent: Retrieve one certificate of insurance
    question: How do I look up a single CIO by its ID?
  - id: v2_broker_cios_get_document
    intent: Download a CIO document
    question: Can I download a specific document attached to a CIO?
  phrasing_ops: 3
  slug: 1fort-quote-v2-cios-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): coverages API'
  phrasing_intents:
  - id: v2_broker_coverages_quotes_list
    intent: List quotes on a coverage application
    question: What quotes have been submitted for a coverage application?
  - id: v2_broker_coverages_quotes_create_quote
    intent: Add a broker quote to a coverage application
    question: How do I add a competitor quote to a coverage application?
  - id: v2_broker_coverages_quotes_get_overview
    intent: Get an overview of quotes on a coverage application
    question: What does the quote overview look like for a coverage application?
  - id: v2_broker_coverages_quotes_read
    intent: Retrieve a quote on a coverage application
    question: What details are on a specific quote for a coverage application?
  - id: v2_broker_coverages_quotes_get_file
    intent: Download a quote file
    question: How do I download a quote document attached to a coverage application quote?
  - id: v2_broker_coverages_quotes_get_surplus_file
    intent: Download a surplus lines file
    question: How do I download a surplus lines document attached to a quote?
  phrasing_ops: 6
  slug: 1fort-quote-v2-coverages-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): quote-policies API'
  phrasing_intents:
  - id: v2_broker_quote-policies_list
    intent: List a broker's quote policies
    question: Which insurance quote policies does a broker have?
  - id: v2_broker_quote-policies_read
    intent: Retrieve a quote policy
    question: How do I look up one quote policy by ID?
  - id: v2_broker_quote-policies_get_document
    intent: Download a quote policy document
    question: How do I download a document attached to a quote policy?
  - id: v2_broker_quote-policies_renew_application
    intent: Renew a quote policy
    question: How do I renew a quote policy with a new coverage application?
  phrasing_ops: 4
  slug: 1fort-quote-v2-quote-policies-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): quotes API'
  phrasing_intents:
  - id: v2_broker_quotes_list
    intent: List a broker's quotes
    question: What quotes has a broker received for a business?
  - id: v2_broker_quotes_create_quote
    intent: Add an external quote to a broker
    question: How do I add a competitor quote a broker obtained outside Herald?
  - id: v2_broker_quotes_get_overview
    intent: Get a broker's quote overview
    question: What does a broker's quote overview show?
  - id: v2_broker_quotes_read
    intent: Retrieve a broker quote
    question: How do I view one quote a broker received?
  - id: v2_broker_quotes_get_file
    intent: Download a quote file
    question: How do I download a file attached to a broker quote?
  - id: v2_broker_quotes_get_surplus_file
    intent: Download a surplus lines quote file
    question: How do I download a surplus lines file attached to a broker quote?
  - id: v2_broker_quotes_bind_list
    intent: List bind requests for a broker quote
    question: What bind requests have been made on a broker quote?
  - id: v2_broker_quotes_bind_create
    intent: Bind a broker quote
    question: How do I bind a quote a broker received?
  phrasing_ops: 20
  slug: 1fort-quote-v2-quotes-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort quote (v2): tasks API'
  phrasing_intents:
  - id: v2_broker_tasks_list
    intent: List all quote tasks for my agency
    question: What tasks are still open across all my quotes?
  - id: v2_broker_tasks_create
    intent: Resolve quote tasks with comments
    question: How do I mark a quote task as done and attach a comment?
  - id: v2_broker_tasks_count
    intent: Count quote tasks for my agency
    question: How many quote tasks does my agency have?
  - id: v2_broker_tasks_read
    intent: Get one quote task
    question: What are the details of a specific quote task?
  - id: getV2BrokerByBusinessPkTasks
    intent: List quote tasks for one business
    question: What tasks are outstanding on the quotes for a particular business?
  - id: getV2BrokerByBusinessPkTasksById
    intent: Get one quote task for a business
    question: Can I fetch a single task from a specific business's quotes?
  phrasing_ops: 6
  slug: 1fort-quote-v2-tasks-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Reports API
  phrasing_intents:
  - id: analytics_reports_list
    intent: List reports dashboard charts
    question: What chart data is available on the 1Fort reports dashboard?
  phrasing_ops: 1
  slug: 1fort-reports-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Reward API
  phrasing_intents:
  - id: rewards_list
    intent: List rewards
    question: What rewards are available to users?
  - id: rewards_leaderboard
    intent: Show the rewards leaderboard
    question: Who is leading in rewards?
  phrasing_ops: 2
  slug: 1fort-reward-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Risk Manager API
  phrasing_intents:
  - id: financial-risk_create
    intent: Calculate a business's winnability for coverage
    question: How likely is a broker's business to win a cyber insurance quote?
  - id: risks_list
    intent: List risks for my business
    question: What risks has the risk manager flagged for my business?
  - id: risks_assessment_status
    intent: Check the latest risk assessment status
    question: Has the latest risk assessment for my business finished?
  - id: risks_chat_list
    intent: List chat messages with the risk manager
    question: What has the risk manager chat said about my risks?
  - id: risks_chat_create
    intent: Ask the risk manager a question
    question: Can I ask the risk manager chat to explain a risk?
  - id: risks_overview_list
    intent: Get a risk overview by type
    question: How many risks does each risk type have, and what are their completion scores?
  - id: risks_read
    intent: Get a risk's details
    question: What are the likelihood, impact and remediation for a specific risk?
  - id: risks_update
    intent: Replace a risk's details
    question: Can I overwrite a risk's category and likelihood in one call?
  phrasing_ops: 9
  slug: 1fort-risk-manager-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort Sanity Check AI API
  phrasing_intents:
  - id: sanity_check_ai_create
    intent: Run an AI sanity check on a coverage application
    question: How do I get an AI sanity check on a life insurance coverage application?
  - id: sanity_check_ai_match
    intent: Match sanity check AI results to a coverage app
    question: Which sanity check AI rows match a coverage application?
  - id: sanity_check_ai_read
    intent: Retrieve a sanity check AI result
    question: What did the AI say in a sanity check?
  - id: sanity_check_ai_update
    intent: Replace a sanity check AI result
    question: How do I overwrite a sanity check AI result completely?
  - id: sanity_check_ai_partial_update
    intent: Dismiss fields from a sanity check AI result
    question: Can I dismiss fields from an AI sanity check result?
  phrasing_ops: 5
  slug: 1fort-sanity-check-ai-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: Insured-facing storefront endpoints. Access is scoped by storefront identity (public links, API key, or storefront permission) rather than a user JWT. **Access:** mixed; some endpoints are public, oth
  name: 1Fort storefront (v2) API
  phrasing_intents:
  - id: v2_storefront-agencies_brokers_read
    intent: Get a broker's contact card on the storefront
    question: How do I show a broker's email and phone on the storefront?
  - id: v2_storefront-agencies_read
    intent: Resolve a storefront agency from its slug
    question: How do I find a broker agency's storefront page from its slug?
  - id: v2_storefront-applications_create
    intent: Create a new storefront application
    question: How do I start a new storefront application?
  - id: v2_storefront-applications_read
    intent: Retrieve a storefront application
    question: How do I read the details of a storefront application?
  - id: v2_storefront-applications_update
    intent: Replace a storefront application
    question: How do I overwrite a StoreFront application's details?
  - id: v2_storefront-applications_partial_update
    intent: Update fields on a storefront application
    question: How do I change just some fields on a StoreFront application?
  - id: v2_storefront-applications_parameters
    intent: Update a storefront application's parameters
    question: How do I change the parameters of a StoreFront application?
  - id: v2_storefront-applications_add_prefilled_forms
    intent: Add prefilled forms to a storefront application
    question: How do I attach prefilled forms to a StoreFront application?
  phrasing_ops: 37
  slug: 1fort-storefront-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** mixed; some endpoints are public, others require JWT (per endpoint).'
  name: 1Fort Stripe API
  phrasing_intents:
  - id: stripe_cnct-wbhk_create
    intent: Create a Connect webhook
    question: How do I create a webhook for a connected account?
  - id: stripe_connect_list
    intent: List connected accounts
    question: Which connected accounts does the broker have?
  - id: stripe_connect_create_account
    intent: Create a connected account
    question: How do I create a connected account for a broker?
  - id: stripe_connect_account_session
    intent: Mint an account session secret
    question: How do I get a client secret for embedded onboarding?
  - id: stripe_connect_dashboard_link
    intent: Get a dashboard link for a connected account
    question: How do I get a dashboard link for a connected account?
  - id: stripe_connect_onboarding_link
    intent: Get an onboarding link for a connected account
    question: How do I get an onboarding link for a connected account?
  - id: stripe_connect_transfers
    intent: List transfers to a connected account
    question: Which transfers have gone to a connected account?
  - id: stripe_wbhk_create
    intent: Create a webhook
    question: How do I create a webhook for a Stripe account?
  phrasing_ops: 8
  slug: 1fort-stripe-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token or an API key.'
  name: 1Fort Suggestion AI API
  phrasing_intents:
  - id: suggestion_ai_create
    intent: Submit a suggestion AI request
    question: How do I ask AI to suggest a value for a field on an object?
  - id: suggestion_ai_classify
    intent: Classify a business for coverage
    question: Can I get a coverage classification suggestion from raw business details without an application?
  - id: suggestion_ai_read
    intent: Get a suggestion AI request
    question: What did a suggestion AI request return?
  phrasing_ops: 3
  slug: 1fort-suggestion-ai-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort treasury (v2) API
  phrasing_intents:
  - id: v2_treasury_activity_list
    intent: List the broker's treasury activity feed
    question: Where is my broker's money movement history in one feed?
  - id: v2_treasury_balances_list
    intent: Get the broker's Treasury balances
    question: What balances does the broker hold in its Treasury accounts?
  - id: v2_treasury_transactions_list
    intent: List the broker's Treasury transactions
    question: Which transactions moved money in the broker's Treasury accounts?
  - id: v2_treasury_transactions_read
    intent: Get a Treasury transaction
    question: Can I look up one Treasury transaction by ID?
  - id: v2_treasury_transactions_receipt
    intent: Get a Treasury transaction's receipt
    question: Where do I get the regulatory receipt for a Treasury transaction?
  phrasing_ops: 5
  slug: 1fort-treasury-v2-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: 1Fort User API
  phrasing_intents:
  - id: user_list
    intent: List team members
    question: Who are the team members in my 1Fort account?
  - id: user_update
    intent: Replace a team member's details
    question: How do I change a team member's name or title?
  - id: user_partial_update
    intent: Change a team member's details
    question: Can I change just a team member's email without resending the rest?
  phrasing_ops: 3
  slug: 1fort-user-api
- baseURL: https://api.1fort.com/apis/
  baseurl_source: declared
  description: '**Access:** requires a JWT access token.'
  name: '1Fort user: default-access-role API'
  phrasing_intents:
  - id: default-access-role_list
    intent: List default access roles
    question: What default access roles are available to users?
  phrasing_ops: 1
  slug: 1fort-user-default-access-role-api
artifact_total: 193
asyncapis:
- description: ''
  name: 1Fort Webhooks
  slug: 1fort-webhooks
collections:
- collection_type: open
  name: 1Fort API Documentation agent_runtime (v2) agent_runtime (v2) API
  slug: open-1fort-agent-runtime-v2-api
- collection_type: open
  name: 1Fort API Documentation Analytics API
  slug: open-1fort-analytics-api
- collection_type: open
  name: '1Fort API Documentation application: applications API'
  slug: open-1fort-application-applications-api
- collection_type: open
  name: '1Fort API Documentation application: clients API'
  slug: open-1fort-application-clients-api
- collection_type: open
  name: '1Fort API Documentation application (v2): applications API'
  slug: open-1fort-application-v2-applications-api
- collection_type: open
  name: '1Fort API Documentation application (v2): coverages API'
  slug: open-1fort-application-v2-coverages-api
- collection_type: open
  name: 1Fort API Documentation Ascend API
  slug: open-1fort-ascend-api
- collection_type: open
  name: 1Fort API Documentation ascend (v2) ascend (v2) API
  slug: open-1fort-ascend-v2-api
- collection_type: open
  name: 1Fort API Documentation Auth API
  slug: open-1fort-auth-api
- collection_type: open
  name: 1Fort API Documentation Authentication API
  slug: open-1fort-authentication-api
- collection_type: open
  name: 1Fort API Documentation billing (v2) billing (v2) API
  slug: open-1fort-billing-v2-api
- collection_type: open
  name: '1Fort API Documentation broker: ai-customization-types API'
  slug: open-1fort-broker-ai-customization-types-api
- collection_type: open
  name: '1Fort API Documentation broker: ai-customizations API'
  slug: open-1fort-broker-ai-customizations-api
- collection_type: open
  name: 1Fort API Documentation Broker Ams Integration API
  slug: open-1fort-broker-ams-integration-api
- collection_type: open
  name: 1Fort API Documentation Broker API
  slug: open-1fort-broker-api
- collection_type: open
  name: '1Fort API Documentation broker: clients API'
  slug: open-1fort-broker-clients-api
- collection_type: open
  name: '1Fort API Documentation broker: email_preferences API'
  slug: open-1fort-broker-email-preferences-api
- collection_type: open
  name: 1Fort API Documentation Broker Google API
  slug: open-1fort-broker-google-api
- collection_type: open
  name: 1Fort API Documentation Broker Groups API
  slug: open-1fort-broker-groups-api
- collection_type: open
  name: 1Fort API Documentation Broker Office365 API
  slug: open-1fort-broker-office365-api
- collection_type: open
  name: 1Fort API Documentation Broker Office365 Individual API
  slug: open-1fort-broker-office365-individual-api
- collection_type: open
  name: '1Fort API Documentation broker: proposal-preferences API'
  slug: open-1fort-broker-proposal-preferences-api
- collection_type: open
  name: 1Fort API Documentation Broker Settings API
  slug: open-1fort-broker-settings-api
- collection_type: open
  name: '1Fort API Documentation broker: take-rates API'
  slug: open-1fort-broker-take-rates-api
- collection_type: open
  name: '1Fort API Documentation broker: user-ai-customizations API'
  slug: open-1fort-broker-user-ai-customizations-api
- collection_type: open
  name: '1Fort API Documentation broker: users API'
  slug: open-1fort-broker-users-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): applications API'
  slug: open-1fort-broker-v2-applications-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): clients API'
  slug: open-1fort-broker-v2-clients-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): coverages API'
  slug: open-1fort-broker-v2-coverages-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): email-templates API'
  slug: open-1fort-broker-v2-email-templates-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): quote-policies API'
  slug: open-1fort-broker-v2-quote-policies-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): quotes API'
  slug: open-1fort-broker-v2-quotes-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): storefront API'
  slug: open-1fort-broker-v2-storefront-api
- collection_type: open
  name: '1Fort API Documentation broker (v2): team-users API'
  slug: open-1fort-broker-v2-team-users-api
- collection_type: open
  name: 1Fort API Documentation Business Admin API
  slug: open-1fort-business-admin-api
- collection_type: open
  name: 1Fort API Documentation Business API
  slug: open-1fort-business-api
- collection_type: open
  name: 1Fort API Documentation Business Broker Users API
  slug: open-1fort-business-broker-users-api
- collection_type: open
  name: 1Fort API Documentation Business User API
  slug: open-1fort-business-user-api
- collection_type: open
  name: 1Fort API Documentation Carrier API
  slug: open-1fort-carrier-api
- collection_type: open
  name: 1Fort API Documentation Checkout API
  slug: open-1fort-checkout-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent API
  slug: open-1fort-email-ai-agent-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Attachments API
  slug: open-1fort-email-ai-agent-attachments-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Businesses API
  slug: open-1fort-email-ai-agent-businesses-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Entities API
  slug: open-1fort-email-ai-agent-entities-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Markets API
  slug: open-1fort-email-ai-agent-markets-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Profiles API
  slug: open-1fort-email-ai-agent-profiles-api
- collection_type: open
  name: 1Fort API Documentation Email AI Agent - Reference Data API
  slug: open-1fort-email-ai-agent-reference-data-api
- collection_type: open
  name: 1Fort API Documentation Email AI API
  slug: open-1fort-email-ai-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): attachments API'
  slug: open-1fort-email-ai-v2-attachments-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): carriers API'
  slug: open-1fort-email-ai-v2-carriers-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): coverage-types API'
  slug: open-1fort-email-ai-v2-coverage-types-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): emails API'
  slug: open-1fort-email-ai-v2-emails-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): gmail API'
  slug: open-1fort-email-ai-v2-gmail-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): office365 API'
  slug: open-1fort-email-ai-v2-office365-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): profiles API'
  slug: open-1fort-email-ai-v2-profiles-api
- collection_type: open
  name: '1Fort API Documentation email_ai (v2): wholesalers API'
  slug: open-1fort-email-ai-v2-wholesalers-api
- collection_type: open
  name: 1Fort API Documentation google_workspace (v2) google_workspace (v2) API
  slug: open-1fort-google-workspace-v2-api
- collection_type: open
  name: 1Fort API Documentation herald (v2) herald (v2) API
  slug: open-1fort-herald-v2-api
- collection_type: open
  name: 1Fort API Documentation indications (v2) indications (v2) API
  slug: open-1fort-indications-v2-api
- collection_type: open
  name: 1Fort API Documentation insurance (v2) insurance (v2) API
  slug: open-1fort-insurance-v2-api
- collection_type: open
  name: 1Fort API Documentation Invite API
  slug: open-1fort-invite-api
- collection_type: open
  name: 1Fort API Documentation Legal API
  slug: open-1fort-legal-api
- collection_type: open
  name: 1Fort API Documentation market (v2) market (v2) API
  slug: open-1fort-market-v2-api
- collection_type: open
  name: 1Fort API Documentation Markets API
  slug: open-1fort-markets-api
- collection_type: open
  name: 1Fort API Documentation Markets - Business API
  slug: open-1fort-markets-business-api
- collection_type: open
  name: 1Fort API Documentation office365 (v2) office365 (v2) API
  slug: open-1fort-office365-v2-api
- collection_type: open
  name: 1Fort API Documentation premium_finance (v2) premium_finance (v2) API
  slug: open-1fort-premium-finance-v2-api
- collection_type: open
  name: 1Fort API Documentation quote_ai (v2) quote_ai (v2) API
  slug: open-1fort-quote-ai-v2-api
- collection_type: open
  name: '1Fort API Documentation quote: applications API'
  slug: open-1fort-quote-applications-api
- collection_type: open
  name: '1Fort API Documentation quote: clients API'
  slug: open-1fort-quote-clients-api
- collection_type: open
  name: '1Fort API Documentation quote: quotes API'
  slug: open-1fort-quote-quotes-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): application API'
  slug: open-1fort-quote-v2-application-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): binders API'
  slug: open-1fort-quote-v2-binders-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): checkout API'
  slug: open-1fort-quote-v2-checkout-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): cios API'
  slug: open-1fort-quote-v2-cios-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): coverages API'
  slug: open-1fort-quote-v2-coverages-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): quote-policies API'
  slug: open-1fort-quote-v2-quote-policies-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): quotes API'
  slug: open-1fort-quote-v2-quotes-api
- collection_type: open
  name: '1Fort API Documentation quote (v2): tasks API'
  slug: open-1fort-quote-v2-tasks-api
- collection_type: open
  name: 1Fort API Documentation Reports API
  slug: open-1fort-reports-api
- collection_type: open
  name: 1Fort API Documentation Reward API
  slug: open-1fort-reward-api
- collection_type: open
  name: 1Fort API Documentation Risk Manager API
  slug: open-1fort-risk-manager-api
- collection_type: open
  name: 1Fort API Documentation Sanity Check AI API
  slug: open-1fort-sanity-check-ai-api
- collection_type: open
  name: 1Fort API Documentation storefront (v2) storefront (v2) API
  slug: open-1fort-storefront-v2-api
- collection_type: open
  name: 1Fort API Documentation Stripe API
  slug: open-1fort-stripe-api
- collection_type: open
  name: 1Fort API Documentation Suggestion AI API
  slug: open-1fort-suggestion-ai-api
- collection_type: open
  name: 1Fort API Documentation treasury (v2) treasury (v2) API
  slug: open-1fort-treasury-v2-api
- collection_type: open
  name: 1Fort API Documentation User API
  slug: open-1fort-user-api
- collection_type: open
  name: '1Fort API Documentation user: default-access-role API'
  slug: open-1fort-user-default-access-role-api
common:
- group: commercial
  href: https://artifacts.apis.io/1fort/plans/1fort-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1fort-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/1fort/capabilities/1fort-capability-edges.yml
  title: 1Fort Business Capability Map
  type: CapabilityMap
  url: capabilities/1fort-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/1fort/mcp/1fort-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/1fort-mcp.yml
- group: other
  href: https://artifacts.apis.io/1fort/overlays/1fort-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/1fort-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/1fort/agentic-access/1fort-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1fort-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/1fort/security/1fort-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/1fort-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/1fort/security/1fort-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1fort-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1fort.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://api.1fort.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.1fort.com/api-docs
- group: operate
  title: ''
  type: Support
  url: https://help.1fort.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.1fort.com/en/
- group: company
  title: ''
  type: Blog
  url: https://1fort.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://1fort.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://1fort.ai/demo
- group: start
  title: ''
  type: Login
  url: https://app.1fort.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1fort.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1fort.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.1fort.com/
- group: auth
  title: ''
  type: Security
  url: https://1fort.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://security.1fort.com/
- group: agent
  href: https://artifacts.apis.io/1fort/llms/1fort-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1fort-llms.txt
- group: agent
  href: https://artifacts.apis.io/1fort/well-known/1fort-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1fort-well-known.yml
- group: auth
  href: https://artifacts.apis.io/1fort/well-known/1fort-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1fort-security.txt
- group: auth
  href: https://artifacts.apis.io/1fort/security/1fort-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/1fort-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/1fort/lifecycle/1fort-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1fort-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/1fort/lifecycle/1fort-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/1fort-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1fort/conformance/1fort-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1fort-conformance.yml
- group: agent
  href: https://artifacts.apis.io/1fort/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/1fort/authentication/1fort-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1fort-authentication.yml
- group: design
  href: https://artifacts.apis.io/1fort/conventions/1fort-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1fort-conventions.yml
- group: design
  href: https://artifacts.apis.io/1fort/errors/1fort-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1fort-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/1fort/rate-limits/1fort-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1fort-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/1fort/data-model/1fort-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1fort-data-model.yml
- group: design
  href: https://artifacts.apis.io/1fort/asyncapi/1fort-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/1fort-webhooks.yml
- group: company
  title: ''
  type: Careers
  url: https://1fort.ai/careers
- group: company
  title: ''
  type: About
  url: https://1fort.ai/about
- group: company
  title: ''
  type: Partners
  url: https://1fort.ai/partners
- group: commercial
  href: https://artifacts.apis.io/1fort/terms/1fort-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1fort-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1fort/privacy/1fort-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1fort-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1fort/eligibility/1fort-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1fort-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/1fort/ai-preferences/1fort-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/1fort-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/1fort/data-license/1fort-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1fort-data-license.yml
created: '2026-08-05'
description: 1Fort is a New York City based insurtech platform that automates the commercial insurance workflow for brokers and agencies. Its AI "copilot" autofills submissions across 300+ coverages, quotes direct and wholesale markets, generates white-labeled proposals with side-by-side coverage comparisons and cross-sell recommendations, then processes binders, invoicing, premium finance, payments and payables through to ongoing policy servicing. Coverage lines span cyber, technology errors and omissions, professional liability, management liability, general liability and workers compensation. The platform runs on AWS, holds SOC 2 Type II, HIPAA and CCPA attestations, and exposes a large REST API at api.1fort.com whose Swagger 2.0 definition is published publicly at /api-docs — 574 operations across broker, application, quote, market, billing, checkout, storefront and Email AI Agent surfaces, plus inbound webhook receivers for Stripe, Ascend, Herald, Gmail and Office 365.
finops:
- has_sources: true
  method: derived
  name: 1Fort Finops
  primary_unit: add-on
  service_category: ''
  slug: 1fort-finops
  template: false
image: https://1fort.ai/favicon.ico
layout: provider
modified: '2026-08-05'
name: 1Fort
nav: Providers
network: true
overview: '1Fort publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 89 APIs, including agent_runtime (v2) API, Analytics API, application: applications API, and 86 more. Tagged areas include Insurance, Insurtech, Commercial Insurance, Cyber Insurance, and Insurance Broker.


  The 1Fort catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  1Fort''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 36 more developer resources.'
plans:
- name: 1Fort Plans Pricing
  plan_count: 6
  slug: 1fort-plans-pricing
- name: 1Fort Price Estimates
  plan_count: 0
  slug: 1fort-price-estimates
random_paper: 12
rate_limits:
- limit_count: 4
  name: 1Fort Rate Limits
  slug: 1fort-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: 1Fort API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 13
  slug: 1fort-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 16.6
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 56.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.56
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 53.7
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 89
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/1fort/1fort-2026-08-07T160647.png
security:
- kind: authentication
  name: 1Fort Authentication
  slug: 1fort-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: 1Fort Domain Security
  slug: 1fort-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 1Fort Vulnerability Disclosure
  slug: 1fort-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: 1Fort Trust Center
  slug: 1fort-trust-center
  summary_line: SOC 2 Type II, HIPAA, CCPA
skill_count: 4
skills:
- name: Drive the 1Fort agent runtime to resolve a business and autofill a draft quote
  slug: 1fort-agent-runtime-autofill
  url: https://artifacts.apis.io/1fort/skills/1fort-agent-runtime-autofill.md
- name: Reconcile billing and renew a policy
  slug: 1fort-billing-and-renewal
  url: https://artifacts.apis.io/1fort/skills/1fort-billing-and-renewal.md
- name: Compare quotes, build the proposal, and bind
  slug: 1fort-quote-to-bind-and-proposal
  url: https://artifacts.apis.io/1fort/skills/1fort-quote-to-bind-and-proposal.md
- name: Submit a commercial insurance application for quotes
  slug: 1fort-submit-application-for-quotes
  url: https://artifacts.apis.io/1fort/skills/1fort-submit-application-for-quotes.md
slug: 1fort
tags:
- Insurance
- Insurtech
- Commercial Insurance
- Cyber Insurance
- Insurance Broker
- Quoting
- Policy Management
- Premium Finance
- Payments
- Workflow Automation
- Artificial Intelligence
- AI Agents
website: https://1fort.ai/
---
