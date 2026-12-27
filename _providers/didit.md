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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 149
  human_in_the_loop: 2
  name: Didit Agentic Access
  operation_count: 235
  slug: didit-agentic-access
  summary_line: 235 operations · 149 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Billing API from Didit — 2 operation(s) for billing.
  name: Didit Billing API
  phrasing_intents:
  - id: get_billing_balance
    intent: Check my pre-paid credit balance
    question: How much pre-paid credit do I have left?
  - id: billing_top_up
    intent: Top up my pre-paid credit balance
    question: How do I add more credits to my account?
  phrasing_ops: 2
  slug: didit-billing-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Businesses API from Didit — 5 operation(s) for businesses.
  name: Didit Businesses API
  phrasing_intents:
  - id: list_businesses
    intent: List businesses
    question: Which businesses have KYB sessions in my application?
  - id: get_business
    intent: Get a business by vendor data
    question: How do I look up a business using my own vendor data?
  - id: update_business
    intent: Update a business's details
    question: Can I change a business's legal name or registration number?
  - id: update_business_status
    intent: Block or unblock a business
    question: How do I block a business so it can't be verified?
  - id: batch_delete_businesses
    intent: Permanently delete businesses
    question: How do I permanently delete businesses from my application?
  - id: create_business
    intent: Pre-create a business without a KYB session
    question: Can I pre-create a business record before any KYB session?
  - id: toggle_vendor_businesses_ongoing_monitoring
    intent: Turn AML monitoring on or off for businesses
    question: How do I enable ongoing AML screening for all businesses?
  - id: get_vendor_businesses_ongoing_monitoring_job
    intent: Check a vendor KYC session monitoring job
    question: Has the AML monitoring job for vendor sessions finished?
  phrasing_ops: 10
  slug: didit-businesses-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Case Blueprints API from Didit — 4 operation(s) for case blueprints.
  name: Didit Case Blueprints API
  phrasing_intents:
  - id: list_case_blueprints
    intent: List case blueprints for an application
    question: What case blueprints are available for a KYC or AML investigation?
  - id: create_case_blueprint
    intent: Create a case blueprint
    question: How do I create a new investigation case blueprint?
  - id: get_case_blueprint
    intent: Get a case blueprint
    question: What settings and connected sources does a case blueprint have?
  - id: update_case_blueprint
    intent: Update a case blueprint
    question: How do I change the assignee pool on an existing case blueprint?
  - id: delete_case_blueprint
    intent: Delete a case blueprint
    question: Can I delete a case blueprint without affecting existing cases?
  - id: list_case_blueprint_presets
    intent: List built-in case blueprint presets
    question: What built-in case blueprints come with the application?
  - id: install_case_blueprint_presets
    intent: Install built-in case blueprint presets
    question: How do I copy the built-in screening hit or AML investigation presets into my application?
  phrasing_ops: 7
  slug: didit-case-blueprints-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Cases API from Didit — 24 operation(s) for cases.
  name: Didit Cases API
  phrasing_intents:
  - id: list_cases
    intent: List investigation cases for an application
    question: Which open cases are assigned to me in an application?
  - id: create_case
    intent: Create an investigation case
    question: How do I open a new case for a user or business?
  - id: get_case
    intent: Get an investigation case
    question: What subject, blueprint and checklist does a case have?
  - id: update_case
    intent: Update a case's title, priority or due date
    question: Can I change the due date or priority of an existing case?
  - id: delete_case
    intent: Delete an investigation case
    question: Is there a way to delete a case I opened by mistake?
  - id: assign_case
    intent: Assign or unassign a case
    question: How do I assign a case to a colleague?
  - id: resolve_case
    intent: Resolve a case as false positive or valid threat
    question: How do I mark a case as a false positive or a valid threat?
  - id: reopen_case
    intent: Reopen a resolved or awaiting-user case
    question: Can I reopen a case that was resolved or is awaiting user input?
  phrasing_ops: 26
  slug: didit-cases-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Customization API from Didit — 1 operation(s) for customization.
  name: Didit Customization API
  phrasing_intents:
  - id: get_customization
    intent: Get the white-label branding
    question: What colors, fonts and logo URLs are set for my white-label verification app?
  - id: update_customization
    intent: Update the white-label branding
    question: How do I change the primary color of my verification app?
  phrasing_ops: 2
  slug: didit-customization-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Questionnaires API from Didit — 2 operation(s) for questionnaires.
  name: Didit Questionnaires API
  phrasing_intents:
  - id: list_questionnaires
    intent: List questionnaires
    question: Which verification questionnaires do I have?
  - id: create_questionnaire
    intent: Create a verification questionnaire
    question: How do I build a simple linear questionnaire for identity verification?
  - id: get_questionnaire
    intent: Get a questionnaire version
    question: What questions and sections are in a specific questionnaire version?
  - id: update_questionnaire
    intent: Update a questionnaire version
    question: Can I edit the questions in an existing questionnaire?
  - id: delete_questionnaire
    intent: Delete a questionnaire version
    question: How do I permanently delete a questionnaire version?
  phrasing_ops: 5
  slug: didit-questionnaires-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Regulatory Reports API from Didit — 6 operation(s) for regulatory reports.
  name: Didit Regulatory Reports API
  phrasing_intents:
  - id: list_case_regulatory_reports
    intent: List FIU reports for a case
    question: Which FIU reports have been generated for a suspicious activity case?
  - id: create_case_regulatory_report
    intent: Draft a FIU report from a case
    question: Can I generate a draft SAR from a suspicious activity case?
  - id: list_regulatory_reports
    intent: List application-wide FIU reports
    question: What SARs and STRs has my application filed across all cases?
  - id: create_standalone_regulatory_report
    intent: Draft a standalone FIU report
    question: Can I create a SAR draft without linking it to a case?
  - id: get_regulatory_report
    intent: Get a FIU report
    question: What are the details of a specific SAR I filed?
  - id: update_regulatory_report
    intent: Edit a draft or validated FIU report
    question: Can I change the narrative on a SAR after it's validated but before finalizing?
  - id: delete_regulatory_report
    intent: Delete a draft FIU report
    question: Can I delete a draft SAR before it's finalized?
  - id: validate_regulatory_report
    intent: Validate a FIU report
    question: Can I check a draft SAR for missing goAML header fields before finalizing?
  phrasing_ops: 10
  slug: didit-regulatory-reports-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Report Templates API from Didit — 2 operation(s) for report templates.
  name: Didit Report Templates API
  phrasing_intents:
  - id: list_report_templates
    intent: List goAML report templates
    question: Which goAML report templates are available for my FIU application?
  - id: create_report_template
    intent: Create a goAML report template
    question: How do I create a reusable goAML header template for a jurisdiction?
  - id: get_report_template
    intent: Get a goAML report template
    question: What fields does a specific report template contain?
  - id: update_report_template
    intent: Update a goAML report template
    question: Can I change the jurisdiction on an existing report template?
  - id: delete_report_template
    intent: Delete a goAML report template
    question: Can I delete a report template I no longer use?
  phrasing_ops: 5
  slug: didit-report-templates-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Session API from Didit — 1 operation(s) for session.
  name: Didit Session API
  phrasing_intents:
  - id: get_v3_session_decision
    intent: Get a verification session's decision
    question: What did the verification session decide overall and per feature?
  - id: postV3SessionBySessionIdResubmissionPreview
    intent: Preview a resubmission email
    question: Can I see what a resubmission email would say without sending it?
  phrasing_ops: 2
  slug: didit-session-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Sessions API from Didit — 20 operation(s) for sessions.
  name: Didit Sessions API
  phrasing_intents:
  - id: post_v3_session_create
    intent: Start a KYC or KYB verification session
    question: How do I send a user to a hosted verification flow?
  - id: post_v3_session_imports_create
    intent: Import historical verification sessions
    question: How do I migrate old KYC sessions from another provider into Didit?
  - id: get_v3_session_imports_template
    intent: Download a verification import CSV template
    question: What column headers does a KYC session import need?
  - id: get_v3_session_imports_retrieve
    intent: Check a verification import job
    question: Has my verification import finished?
  - id: get_v3_session_imports_errors
    intent: List rows that failed in a verification import
    question: Which rows failed in my verification import?
  - id: delete_v3_session_by_id
    intent: Delete a KYC or KYB session
    question: How do I delete a finished KYC session?
  - id: get_v3_session_generate_pdf
    intent: Download a PDF report for a session
    question: Can I download a compliance report for a finished verification session?
  - id: post_v3_session_sandbox_arm
    intent: Arm a sandbox scenario on a session
    question: How do I set a sandbox outcome on a verification session before capture?
  phrasing_ops: 27
  slug: didit-sessions-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Standalone APIs API from Didit — 14 operation(s) for standalone apis.
  name: Didit Standalone APIs API
  phrasing_intents:
  - id: post_v3email_risk
    intent: Risk-score an email address
    question: Can I score an email for deliverability and disposable flags without sending an OTP?
  - id: post_v3ip_risk
    intent: Risk-score an IP address
    question: Can I check whether an IP address is a VPN, Tor or data center?
  - id: post_v3phone_risk
    intent: Risk-score a phone number
    question: How risky is a phone number before sending it an OTP?
  - id: post_v3id-verification
    intent: OCR an ID document and run fraud checks
    question: Can I OCR an identity document and get the MRZ and holder fields back?
  - id: post_v3face-match
    intent: Compare two face images for a match
    question: Can I compare a selfie against an ID photo and get a similarity score?
  - id: post_v3age-estimation
    intent: Estimate age and run passive liveness on a face
    question: Can I estimate a person's age from a selfie and check liveness at the same time?
  - id: post_v3poa
    intent: Extract and validate a proof of address
    question: Can I extract the address from a utility bill or bank statement?
  - id: post_v3document-ai
    intent: Extract custom fields from any document
    question: Can I extract specific fields from a payslip or contract in one call?
  phrasing_ops: 20
  slug: didit-standalone-apis-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from Didit — 1 operation(s) for system.
  name: Didit System API
  phrasing_intents:
  - id: get_system_healthcheck
    intent: Check service health
    question: Is the Didit service up right now?
  phrasing_ops: 1
  slug: didit-system-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Transactions API from Didit — 6 operation(s) for transactions.
  name: Didit Transactions API
  phrasing_intents:
  - id: screenWallet
    intent: Screen a crypto wallet address for AML risk
    question: How do I check whether a crypto wallet address is linked to a mixer or sanctions list?
  - id: screenWalletPdf
    intent: Render a wallet screening result as a PDF
    question: Can I turn a wallet screening result into a branded PDF for a customer?
  - id: listTransactions
    intent: List monitored transactions
    question: Which transactions have been monitored for AML risk?
  - id: createTransaction
    intent: Submit a transaction for AML monitoring
    question: How do I submit a transaction for AML and crypto screening?
  - id: getTransaction
    intent: Get a monitored transaction
    question: What is the current status of a transaction I submitted?
  - id: createTransactionSdkToken
    intent: Mint a scoped token for device-side transaction submission
    question: How can I let the app's device submit transactions without exposing my API key?
  - id: submitTransactionFromSdk
    intent: Submit a transaction from the end-user's device
    question: Can the app's device submit a transaction directly to Didit?
  - id: getTransactionFromSdk
    intent: Get a transaction submitted from the device
    question: What does the device-facing transaction endpoint return after an action flow?
  phrasing_ops: 17
  slug: didit-transactions-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Travel Rule API from Didit — 11 operation(s) for travel rule.
  name: Didit Travel Rule API
  phrasing_intents:
  - id: getTravelRuleSettings
    intent: Read Travel Rule settings
    question: What Travel Rule settings are configured for my VASP?
  - id: updateTravelRuleSettings
    intent: Update Travel Rule settings
    question: How do I enable Travel Rule and set my legal name?
  - id: sendTravelRuleComplianceEmailConfirmation
    intent: Send the compliance email confirmation
    question: How do I confirm my compliance email address?
  - id: listTravelRuleWalletAddresses
    intent: List wallet address book entries
    question: Which wallet addresses are in my address book?
  - id: createTravelRuleWalletAddress
    intent: Register a wallet address
    question: How do I register a wallet address for inbound transfers?
  - id: updateTravelRuleWalletAddress
    intent: Update wallet address holder metadata
    question: How do I change the holder name on an address book entry?
  - id: deleteTravelRuleWalletAddress
    intent: Delete a wallet address
    question: How do I remove a wallet address from my book?
  - id: listTravelRuleVasps
    intent: Search the VASP directory
    question: Which VASPs are in the VASP directory?
  phrasing_ops: 28
  slug: didit-travel-rule-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Users API from Didit — 6 operation(s) for users.
  name: Didit Users API
  phrasing_intents:
  - id: list_users
    intent: List users
    question: Which users have KYC sessions in my application?
  - id: get_user
    intent: Get a user
    question: What status and metadata does a particular user have?
  - id: update_user
    intent: Update a user's details
    question: Can I change a user's display name or date of birth?
  - id: get_user_generate_pdf
    intent: Download a user's verification history PDF
    question: Can I export a compliance-ready PDF of a user's verification history?
  - id: batch_delete_users
    intent: Permanently delete users
    question: How do I permanently remove users from my application?
  - id: update_user_status
    intent: Block or unblock a user
    question: How do I block a user so they can't verify?
  - id: create_user
    intent: Pre-create a user without a session
    question: Can I create a user record before any verification session?
  - id: upload_user_face
    intent: Upload a trusted face image to a user
    question: Can I import a trusted face image for a user?
  phrasing_ops: 10
  slug: didit-users-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Webhook API from Didit — 2 operation(s) for webhook.
  name: Didit Webhook API
  phrasing_intents:
  - id: list_webhook_destinations
    intent: List webhook destinations
    question: Which URLs am I receiving Didit webhooks at?
  - id: create_webhook_destination
    intent: Create a webhook destination
    question: How do I send Didit webhooks to my own endpoint?
  - id: get_webhook_destination
    intent: Get a webhook destination's signing secret
    question: Where do I find the HMAC signing secret for a webhook destination?
  - id: update_webhook_destination
    intent: Update a webhook destination
    question: How do I change the URL a webhook destination posts to?
  - id: delete_webhook_destination
    intent: Delete a webhook destination
    question: How do I stop webhooks being pushed to an endpoint?
  phrasing_ops: 5
  slug: didit-webhook-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Workflows API from Didit — 2 operation(s) for workflows.
  name: Didit Workflows API
  phrasing_intents:
  - id: list_workflows
    intent: List verification workflows
    question: Which verification workflows do I have set up?
  - id: create_workflow
    intent: Create a verification workflow
    question: How do I build a new ID verification workflow?
  - id: get_workflow
    intent: Get a verification workflow version
    question: What features and thresholds does a specific workflow version have?
  - id: update_workflow
    intent: Update a verification workflow version
    question: Can I change the features of an existing workflow?
  - id: delete_workflow
    intent: Delete a verification workflow version
    question: How do I permanently delete one workflow version?
  phrasing_ops: 5
  slug: didit-workflows-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The AML Ongoing Monitoring API from Didit — 3 operation(s) for aml ongoing monitoring.
  name: Didit AML Ongoing Monitoring API
  phrasing_intents:
  - id: toggle_users_aml_monitoring
    intent: Turn AML ongoing monitoring on or off for users
    question: How do I stop ongoing AML monitoring for my users?
  - id: toggle_businesses_aml_monitoring
    intent: Turn AML ongoing monitoring on or off for businesses
    question: Can I turn off ongoing AML screening for my businesses?
  - id: get_aml_monitoring_job
    intent: Check an AML monitoring toggle job
    question: Has my batch AML monitoring toggle finished?
  phrasing_ops: 3
  slug: didit-aml-ongoing-monitoring-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Biometric Templates API from Didit — 4 operation(s) for biometric templates.
  name: Didit Biometric Templates API
  phrasing_intents:
  - id: list_biometric_templates
    intent: List biometric templates retained for users
    question: Which face biometric templates has my app retained for users?
  - id: count_biometric_templates
    intent: Count biometric templates retained for users
    question: How many biometric templates does my app hold?
  - id: get_biometric_template
    intent: Get one retained biometric template
    question: What are the details of a single biometric template?
  - id: purge_biometric_template
    intent: Purge a retained biometric template
    question: How do I delete one biometric template?
  - id: bulk_purge_biometric_templates
    intent: Purge many retained biometric templates
    question: Can I delete several biometric templates at once?
  phrasing_ops: 5
  slug: didit-biometric-templates-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Case Assignment API from Didit — 6 operation(s) for case assignment.
  name: Didit Case Assignment API
  phrasing_intents:
  - id: list_case_teams
    intent: List review teams for a case application
    question: Which review teams are set up for my application's cases?
  - id: create_case_teams
    intent: Create a review team for a case application
    question: How do I create a new team that reviews cases in an application?
  - id: retrieve_case_routing_rules
    intent: Get a case routing rule
    question: Which conditions and team does a specific case routing rule use?
  - id: update_case_routing_rules
    intent: Update a case routing rule
    question: How do I change the conditions or priority of an existing case routing rule?
  - id: list_case_routing_rules
    intent: List case routing rules
    question: What routing rules are configured for my application's cases?
  - id: create_case_routing_rules
    intent: Create a case routing rule
    question: How do I route cases to a team based on conditions?
  - id: retrieve_case_teams
    intent: Get a review team
    question: Who are the members of a specific review team?
  - id: update_case_teams
    intent: Update a review team
    question: How do I add or remove members from a review team?
  phrasing_ops: 10
  slug: didit-case-assignment-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Case Management API from Didit — 15 operation(s) for case management.
  name: Didit Case Management API
  phrasing_intents:
  - id: apply_case_entity_action
    intent: Apply an action to a verification case subject
    question: How do I set the status of a verification case subject?
  - id: list_case_notes
    intent: List notes on a verification case
    question: What notes have been added to a verification case?
  - id: create_case_note
    intent: Add a note to a verification case
    question: How do I add a note to a verification case?
  - id: root_partial_update
    intent: Pin or unpin a case note
    question: How do I pin a note to the top of a verification case?
  - id: delete_case_note
    intent: Delete a note from a verification case
    question: How do I delete a note from a verification case?
  - id: organization_application_cases_requests_list
    intent: List requests on a verification case
    question: What requests have been sent on a verification case?
  - id: organization_application_cases_requests_create
    intent: Send a request to a verification case subject
    question: How do I ask a verification case subject to send an identity document?
  - id: organization_application_cases_requests_cancel_create
    intent: Cancel a request on a verification case
    question: How do I cancel a request sent to a verification case subject?
  phrasing_ops: 21
  slug: didit-case-management-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Digital ID wallets API from Didit — 29 operation(s) for digital id wallets.
  name: Didit Digital ID wallets API
  phrasing_intents:
  - id: list_wallets
    intent: List digital ID wallets
    question: Which digital ID wallets can my application start?
  - id: get_wallet_verification
    intent: Get a digital ID wallet verification
    question: Did the user's digital ID wallet verification succeed?
  - id: poll_wallet_verification
    intent: Poll a digital ID wallet verification
    question: Has the user confirmed or declined their digital ID wallet verification?
  - id: cancel_wallet_verification
    intent: Cancel a digital ID wallet verification
    question: Can I withdraw a pending digital ID wallet verification?
  - id: start_mitid_wallet_verification
    intent: Start a MitID sign-in
    question: How do I start a Danish MitID sign-in for a user?
  - id: start_bankid_se_wallet_verification
    intent: Start a Swedish BankID sign-in
    question: How do I start a Swedish BankID sign-in?
  - id: start_bankid_no_wallet_verification
    intent: Start a Norwegian BankID sign-in
    question: How do I start a Norwegian BankID sign-in?
  - id: start_vipps_wallet_verification
    intent: Start a Norwegian Vipps sign-in
    question: How do I start a Norwegian Vipps sign-in?
  phrasing_ops: 29
  slug: didit-digital-id-wallets-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The draft API from Didit — 1 operation(s) for draft.
  name: Didit Draft API
  phrasing_intents:
  - id: get_case_routing_rule_draft
    intent: Get a case routing rule draft
    question: What routing rule draft is waiting on a case?
  - id: save_case_routing_rule_draft
    intent: Save a case routing rule draft
    question: How do I save changes to a routing rule draft on a case?
  - id: discard_case_routing_rule_draft
    intent: Discard a case routing rule draft
    question: How do I throw away a routing rule draft on a case?
  phrasing_ops: 3
  slug: didit-draft-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Fraud Check API from Didit — 3 operation(s) for fraud check.
  name: Didit Fraud Check API
  phrasing_intents:
  - id: root_retrieve
    intent: Get a fraud check result
    question: What was the outcome of a fraud check I ran earlier?
  - id: create_fraud_check
    intent: Run a fraud check on an identifier
    question: How do I check whether an ID belongs to a real person?
  - id: plan_create
    intent: Estimate the price of fraud checks
    question: How much would a fraud check cost before I run it?
  phrasing_ops: 3
  slug: didit-fraud-check-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The history API from Didit — 1 operation(s) for history.
  name: Didit History API
  phrasing_intents:
  - id: list_case_routing_rule_history
    intent: List routing rule history for a case
    question: What routing rules were applied to a specific case over time?
  phrasing_ops: 1
  slug: didit-history-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The Networks API from Didit — 16 operation(s) for networks.
  name: Didit Networks API
  phrasing_intents:
  - id: list_networks
    intent: List fraud networks in an application
    question: Which fraud networks have been detected in my application?
  - id: get_network
    intent: Get a fraud network's details
    question: What are the risk signals and fraud tags in a particular network?
  - id: get_network_graph
    intent: Get a fraud network as a graph
    question: How are the members of a fraud network connected by shared signals?
  - id: list_network_members
    intent: List members of a fraud network
    question: Who are the vendor users and businesses in a given fraud network?
  - id: list_network_signals
    intent: List signals used to link network members
    question: What shared devices, IPs, emails or addresses link the members of a vendor network?
  - id: get_network_timeline
    intent: Get a fraud network's chronological events
    question: When was a fraud network detected and when did its signals first appear?
  - id: get_network_map
    intent: Get a fraud network's geographic map
    question: Where do the members of a fraud network live or operate?
  - id: list_session_network_memberships
    intent: List fraud networks a session belongs to
    question: Which fraud networks is the user behind a session part of?
  phrasing_ops: 17
  slug: didit-networks-api
- baseURL: https://verification.didit.me
  baseurl_source: declared
  description: The publish API from Didit — 1 operation(s) for publish.
  name: Didit Publish API
  phrasing_intents:
  - id: publish_case_routing_rule
    intent: Publish a case routing rule
    question: How do I publish a case routing rule to an application?
  phrasing_ops: 1
  slug: didit-publish-api
artifact_total: 59
asyncapis:
- description: ''
  name: Didit Webhooks
  slug: didit-webhooks
collections:
- collection_type: open
  name: Didit Verification Billing API
  slug: open-didit-billing-api
- collection_type: open
  name: Didit Verification Billing Businesses API
  slug: open-didit-businesses-api
- collection_type: open
  name: Didit Verification Billing Case Blueprints API
  slug: open-didit-case-blueprints-api
- collection_type: open
  name: Didit Verification Billing Cases API
  slug: open-didit-cases-api
- collection_type: open
  name: Didit Verification Billing Customization API
  slug: open-didit-customization-api
- collection_type: open
  name: Didit Verification Billing Questionnaires API
  slug: open-didit-questionnaires-api
- collection_type: open
  name: Didit Verification Billing Regulatory Reports API
  slug: open-didit-regulatory-reports-api
- collection_type: open
  name: Didit Verification Billing Report Templates API
  slug: open-didit-report-templates-api
- collection_type: open
  name: Didit Verification Billing Session API
  slug: open-didit-session-api
- collection_type: open
  name: Didit Verification Billing Sessions API
  slug: open-didit-sessions-api
- collection_type: open
  name: Didit Verification Billing Standalone APIs API
  slug: open-didit-standalone-apis-api
- collection_type: open
  name: Didit Verification Billing System API
  slug: open-didit-system-api
- collection_type: open
  name: Didit Verification Billing Transactions API
  slug: open-didit-transactions-api
- collection_type: open
  name: Didit Verification Billing Travel Rule API
  slug: open-didit-travel-rule-api
- collection_type: open
  name: Didit Verification Billing Users API
  slug: open-didit-users-api
- collection_type: open
  name: Didit Verification Billing Webhook API
  slug: open-didit-webhook-api
- collection_type: open
  name: Didit Verification Billing Workflows API
  slug: open-didit-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/didit/plans/didit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/didit-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.didit.me/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.didit.me
- group: docs
  title: ''
  type: Documentation
  url: https://docs.didit.me
- group: docs
  title: ''
  type: APIReference
  url: https://docs.didit.me/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.didit.me/getting-started/quick-start
- group: operate
  title: ''
  type: Support
  url: https://wa.me/+19544659728
- group: company
  title: ''
  type: Blog
  url: https://didit.me/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/didit-protocol
- group: commercial
  title: ''
  type: Pricing
  url: https://didit.me/pricing
- group: start
  title: ''
  type: SignUp
  url: https://business.didit.me
- group: commercial
  title: ''
  type: TermsOfService
  url: https://didit.me/terms/business
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://didit.me/terms/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.didit.me
- group: docs
  href: https://artifacts.apis.io/didit/openapi/_original/didit-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/didit-openapi.json
- group: auth
  href: https://artifacts.apis.io/didit/authentication/didit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/didit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/didit/scopes/didit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/didit-scopes.yml
- group: build
  href: https://artifacts.apis.io/didit/packages/didit-packages.yml
  title: ''
  type: Packages
  url: packages/didit-packages.yml
- group: build
  href: https://artifacts.apis.io/didit/packages/didit-packages.yml
  title: ''
  type: SDKs
  url: packages/didit-packages.yml
- group: agent
  href: https://artifacts.apis.io/didit/mcp/didit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/didit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/didit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/didit/llms/didit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/didit-llms.txt
- group: agent
  href: https://artifacts.apis.io/didit/well-known/didit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/didit-well-known.yml
- group: other
  href: https://artifacts.apis.io/didit/overlays/didit-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/didit-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/didit/conformance/didit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/didit-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.didit.me/getting-started/security-compliance
- group: design
  href: https://artifacts.apis.io/didit/errors/didit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/didit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/didit/lifecycle/didit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/didit-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/didit/changelog/didit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/didit-changelog.yml
- group: design
  href: https://artifacts.apis.io/didit/conventions/didit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/didit-conventions.yml
- group: start
  href: https://artifacts.apis.io/didit/sandbox/didit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/didit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/didit/components/didit-components.yml
  title: ''
  type: Components
  url: components/didit-components.yml
- group: design
  href: https://artifacts.apis.io/didit/data-model/didit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/didit-data-model.yml
- group: design
  href: https://artifacts.apis.io/didit/asyncapi/didit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/didit-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/didit/agentic-access/didit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/didit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/didit/security/didit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/didit-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/didit/terms/didit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/didit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/didit/privacy/didit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/didit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/didit/compliance/didit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/didit-compliance.yml
- group: other
  href: https://artifacts.apis.io/didit/eligibility/didit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/didit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/didit/ai-preferences/didit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/didit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/didit/data-license/didit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/didit-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/didit-protocol/skills
created: '2026-07-17'
description: Didit is a developer-first identity verification and fraud-prevention platform that exposes one unified API for KYC (ID verification, passive/active liveness, face match and search, age estimation, proof of address, NFC), KYB business verification (registry, UBO/ownership, officers, entity AML), AML sanctions/PEP screening, transaction monitoring (KYT), crypto wallet screening, and FATF/EU Travel Rule. It spans 220+ countries, 14,000+ document types and 50+ languages with sub-two-second inference, pay-per-call pricing from $0.30 and a 500-verification monthly free tier. The v3 REST API authenticates with an x-api-key header, ships Web/iOS/Android/React Native/Flutter SDKs, HMAC-signed webhooks, a live hosted MCP server, and Agent Skills. Backed by Y Combinator and Robinhood Ventures.
finops:
- has_sources: true
  method: derived
  name: Didit Finops
  primary_unit: workspace
  service_category: ''
  slug: didit-finops
  template: false
image: https://avatars.githubusercontent.com/u/131235139?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.didit.me over HTTP.
  name: Didit MCP Server
  slug: didit
modified: '2026-07-18'
name: Didit
nav: Providers
network: true
overview: 'Didit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Billing API, Businesses API, Case Blueprints API, and 24 more. Tagged areas include Identity, Identity Verification, KYC, KYB, and AML.


  The Didit catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Didit''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Didit Plans Pricing
  plan_count: 3
  slug: didit-plans-pricing
- name: Didit Price Estimates
  plan_count: 0
  slug: didit-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Didit API Rules
  rule_count: 55
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 12
  slug: didit-rules
scopes:
- name: Didit Scopes
  scope_count: 5
  slug: didit-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.26
      facet: regulatory
      mean: 17.9
      score: 39.6
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 65.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.39
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 62.5
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas2
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/didit/didit-2026-07-25T211951.png
security:
- kind: authentication
  name: Didit Authentication
  slug: didit-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Didit Domain Security
  slug: didit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Didit Vulnerability Disclosure
  slug: didit-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Didit Trust Center
  slug: didit-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Run a hosted KYC verification session
  slug: didit-hosted-kyc-session
  url: https://artifacts.apis.io/didit/skills/didit-hosted-kyc-session.md
- name: Business verification (KYB) lookup
  slug: didit-kyb-business-lookup
  url: https://artifacts.apis.io/didit/skills/didit-kyb-business-lookup.md
- name: Standalone ID verification + face match
  slug: didit-standalone-id-facematch
  url: https://artifacts.apis.io/didit/skills/didit-standalone-id-facematch.md
slug: didit
tags:
- Identity
- Identity Verification
- KYC
- KYB
- AML
- Fraud Prevention
- Compliance
- Biometrics
- Transaction Monitoring
- Cryptocurrency
website: https://www.didit.me/
---
