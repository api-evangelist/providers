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
  - security
  - sandbox
  trial: false
  try_now: true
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 136
  human_in_the_loop: 11
  name: infinihash-com Agentic Access
  operation_count: 282
  slug: infinihash-com-agentic-access
  summary_line: 282 operations · 136 acting · 11 human-in-the-loop
api_count: 2
apis:
- description: Transaction monitoring and sanctions screening.
  name: KYT API
  slug: kyt-api
- description: Settlement infrastructure and private LTE networks.
  name: Rails API
  slug: rails-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Account API from infinihash-com — 1 operation(s) for account.
  name: infinihash-com Account API
  phrasing_intents:
  - id: account_page_account_get
    intent: Open the account page
    question: Where is my account page?
  phrasing_ops: 1
  slug: infinihash-com-account-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Admin API from infinihash-com — 20 operation(s) for admin.
  name: infinihash-com Admin API
  phrasing_intents:
  - id: admin_org_members_api_admin_orgs__org_id__members_get
    intent: List members of an organization
    question: Who are the members of a particular organization?
  - id: admin_add_org_member_api_admin_orgs__org_id__members_post
    intent: Add a user to an organization
    question: How do I add a user to an organization?
  - id: admin_remove_org_member_api_admin_orgs__org_id__members__user_id__delete
    intent: Remove a user from an organization
    question: How do I remove a member from an organization?
  - id: admin_user_orgs_api_admin_users__user_id__orgs_get
    intent: List organizations a user belongs to
    question: Which organizations is a given user a member of?
  - id: admin_list_orgs_api_admin_orgs_get
    intent: List all organizations
    question: What organizations exist in the system?
  - id: admin_create_org_api_admin_orgs_post
    intent: Create an organization
    question: How do I create a new organization?
  - id: admin_get_org_api_admin_orgs__org_id__get
    intent: Get an organization
    question: What are the details of one organization?
  - id: admin_update_org_api_admin_orgs__org_id__patch
    intent: Update an organization
    question: How do I rename an organization or change its logo?
  phrasing_ops: 25
  slug: infinihash-com-admin-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Alerts API from infinihash-com — 3 operation(s) for alerts.
  name: infinihash-com Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List SAR alerts
    question: Which SAR alerts are open or in progress?
  - id: getAlertsSummary
    intent: Summarize SAR alert counts
    question: How many SAR alerts do I have in total?
  - id: exportAlerts
    intent: Export SAR alerts
    question: Can I export SAR alerts as JSON?
  phrasing_ops: 3
  slug: infinihash-com-alerts-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The API Keys API from infinihash-com — 2 operation(s) for api keys.
  name: infinihash-com API Keys API
  phrasing_intents:
  - id: listKeys
    intent: List my tenant's API keys
    question: Which API keys does my tenant own?
  - id: createKey
    intent: Mint a new API key for my tenant
    question: How do I mint a new API key for my tenant?
  - id: revokeKey
    intent: Revoke an API key
    question: How do I revoke an API key my tenant owns?
  phrasing_ops: 3
  slug: infinihash-com-api-keys-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Approvals API from infinihash-com — 2 operation(s) for approvals.
  name: infinihash-com Approvals API
  phrasing_intents:
  - id: post_kyc_submissionId_signoff
    intent: Record a four-eyes sign-off on a KYC submission
    question: How do I approve or reject a KYC submission with a four-eyes check?
  - id: get_kyc_submissionId_signoff
    intent: Get the sign-off state of a KYC submission
    question: Has the first or second line signed off on a KYC submission?
  - id: recordSignoff
    intent: Approve or reject a KYC submission
    question: How does a KYC approver reject a submission?
  - id: getSignoff
    intent: Check sign-off status on a KYC submission
    question: Has both line1 and line2 approved a KYC submission yet?
  phrasing_ops: 4
  slug: infinihash-com-approvals-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Audit API from infinihash-com — 6 operation(s) for audit.
  name: infinihash-com Audit API
  phrasing_intents:
  - id: getSubmissionAudit
    intent: Get the audit trail of a KYC submission
    question: What did my team do on a specific KYC submission?
  - id: get_kyc_key_apiKeyId
    intent: Get the audit trail of an API key
    question: Which actions were attributed to a particular API key?
  - id: get_audit_submissionId_audit
    intent: Get the audit trail of a KYC submission (audit path)
    question: Is there an audit path that starts with /audit for a submission?
  - id: getApiKeyAudit
    intent: Get the audit trail of an API key (audit path)
    question: Is there an audit path that starts with /audit for an API key?
  - id: setLegalHold
    intent: Place a legal hold on a KYC submission
    question: How do I freeze a KYC submission so retention skips its documents?
  - id: getLegalHold
    intent: Check the legal hold status of a submission
    question: Is a KYC submission currently under legal hold?
  - id: releaseLegalHold
    intent: Release a legal hold on a KYC submission
    question: How do I lift a legal hold so retention can resume?
  phrasing_ops: 7
  slug: infinihash-com-audit-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Auth API from infinihash-com — 3 operation(s) for auth.
  name: infinihash-com Auth API
  phrasing_intents:
  - id: createAuthKey
    intent: Create an API key for a tenant
    question: How do I create a new API key for a tenant?
  - id: listAuthKeys
    intent: List all API keys across tenants
    question: Which API keys exist across every tenant?
  - id: revokeAuthKey
    intent: Revoke an API key
    question: How do I revoke an API key?
  - id: getAuthSession
    intent: Resolve a session to org and API key
    question: How does the frontend bootstrap with the user's org and API key?
  phrasing_ops: 4
  slug: infinihash-com-auth-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Batch API from infinihash-com — 4 operation(s) for batch.
  name: infinihash-com Batch API
  phrasing_intents:
  - id: getBatchEodSpec
    intent: Get the end-of-day reconciliation file contract
    question: What column names and types does the end-of-day reconciliation file expect?
  - id: ingestBatchEod
    intent: Reconcile an end-of-day POS file
    question: How do I reconcile a day's point-of-sale transactions with the end-of-day file?
  - id: get_batch_eod_spec
    intent: Describe the end-of-day reconciliation file
    question: What columns and row limit does the end-of-day reconciliation file need?
  - id: post_batch_eod
    intent: Reconcile a daily POS file
    question: How do I discharge drivers' license images from a daily transaction file?
  phrasing_ops: 4
  slug: infinihash-com-batch-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Checklists API from infinihash-com — 2 operation(s) for checklists.
  name: infinihash-com Checklists API
  phrasing_intents:
  - id: getChecklistMatrix
    intent: List the KYC check matrix
    question: What checks are required for each entity type and risk tier?
  - id: getChecklist
    intent: Get checks for an entity type and risk tier
    question: Which checks are required for a medium-risk private company?
  phrasing_ops: 2
  slug: infinihash-com-checklists-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The ClosedLoop API from infinihash-com — 2 operation(s) for closedloop.
  name: infinihash-com Closed Loop API
  phrasing_intents:
  - id: createClosedloopSession
    intent: Issue a ClosedLoop verify token
    question: How do I send a user a link to verify their identity?
  - id: getClosedloopSession
    intent: Resolve a ClosedLoop verify token
    question: Is a ClosedLoop verify token still valid?
  phrasing_ops: 2
  slug: infinihash-com-closedloop-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Config API from infinihash-com — 1 operation(s) for config.
  name: infinihash-com Config API
  phrasing_intents:
  - id: getBrandConfig
    intent: Get the white-label brand config
    question: What logo and colors are shown in the KYC portal for my API key?
  - id: upsertBrandConfig
    intent: Set the white-label brand config
    question: How do I change the logo and colors in the KYC portal?
  phrasing_ops: 2
  slug: infinihash-com-config-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Demo API from infinihash-com — 1 operation(s) for demo.
  name: infinihash-com Demo API
  phrasing_intents:
  - id: runDemoExtract
    intent: Run the live demo document extraction
    question: Can I run the live demo extraction against a sample passport?
  - id: demoExtractGet
    intent: Check the demo extract endpoint
    question: Is the GET endpoint for the demo extract allowed?
  phrasing_ops: 2
  slug: infinihash-com-demo-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Docs API from infinihash-com — 2 operation(s) for docs.
  name: infinihash-com Docs API
  phrasing_intents:
  - id: getOpenApiSpec
    intent: Get the OpenAPI spec
    question: Where is the OpenAPI 3 document for the KYC API?
  - id: getApiDocs
    intent: Open the Swagger UI reference
    question: How do I browse the KYC API reference in Swagger UI?
  phrasing_ops: 2
  slug: infinihash-com-docs-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Documents API from infinihash-com — 9 operation(s) for documents.
  name: infinihash-com Documents API
  phrasing_intents:
  - id: createMobileUploadToken
    intent: Issue a phone upload QR token
    question: How does a user upload a document from their phone to the desktop session?
  - id: getMobileUploadStatus
    intent: Poll a phone upload token
    question: Has the user's phone uploaded the document yet?
  - id: uploadFromMobile
    intent: Receive a document from the phone
    question: How does the phone hand a document to the desktop session?
  - id: get_kyc_id_extraction
    intent: Get CIS extraction results
    question: What fields were extracted from a KYC submission's CIS document?
  - id: post_documents_extract
    intent: Extract fields from a document without a submission
    question: Can I extract fields from a passport image without creating a KYC submission?
  - id: post_documents_submissionId
    intent: Upload a document to a KYC submission (legacy)
    question: Can I upload an ID image to a legacy KYC submission through the bare /documents/ endpoint?
  - id: get_documents_submissionId
    intent: List a submission's documents
    question: Which documents have been uploaded to a KYC submission?
  - id: getKycExtraction
    intent: Get CIS extraction results (API path)
    question: Is there an API path that returns CIS extraction results with confidence?
  phrasing_ops: 11
  slug: infinihash-com-documents-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The EDD API from infinihash-com — 3 operation(s) for edd.
  name: infinihash-com EDD API
  phrasing_intents:
  - id: evaluateEdd
    intent: Run enhanced due diligence rules on a submission
    question: How do I run the enhanced due diligence rule set against a KYC submission?
  - id: listEdd
    intent: List enhanced due diligence triggers
    question: Which enhanced due diligence triggers have been raised on a submission?
  - id: updateEdd
    intent: Update an enhanced due diligence trigger
    question: How do I change the status of an EDD trigger?
  phrasing_ops: 3
  slug: infinihash-com-edd-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Entities API from infinihash-com — 4 operation(s) for entities.
  name: infinihash-com Entities API
  phrasing_intents:
  - id: get_entity_lei_lei
    intent: Look up a legal entity by LEI (legacy path)
    question: Can I look up a company's legal entity record by its LEI using the legacy path?
  - id: get_entity_crd_crd
    intent: Look up a firm by FINRA CRD number (legacy path)
    question: Can I look up a broker or investment firm by its FINRA CRD number on the legacy path?
  - id: lookupLei
    intent: Look up a legal entity by LEI
    question: How do I find a company's legal entity record by its LEI through the API?
  - id: lookupCrd
    intent: Look up a firm by FINRA CRD number
    question: Can I look up a broker's details by its FINRA CRD number?
  phrasing_ops: 4
  slug: infinihash-com-entities-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Forgot Password API from infinihash-com — 1 operation(s) for forgot password.
  name: infinihash-com Forgot Password API
  phrasing_intents:
  - id: forgot_password_api_forgot_password_post
    intent: Send a password reset email
    question: How do I send a password reset email to a user?
  phrasing_ops: 1
  slug: infinihash-com-forgot-password-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Health API from infinihash-com — 1 operation(s) for health.
  name: infinihash-com Health API
  phrasing_intents:
  - id: health_api_health_get
    intent: Check the service health endpoint
    question: Is the Infinihash service up right now?
  phrasing_ops: 1
  slug: infinihash-com-health-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Infinihash Auth API from infinihash-com — 1 operation(s) for infinihash auth.
  name: infinihash-com Infinihash Auth API
  phrasing_intents:
  - id: root__get
    intent: Check the auth service root
    question: Is the Infinihash auth service up?
  phrasing_ops: 1
  slug: infinihash-com-infinihash-auth-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Internal API from infinihash-com — 1 operation(s) for internal.
  name: infinihash-com Internal API
  phrasing_intents:
  - id: resolve_api_key_api_internal_resolve_api_key_post
    intent: Resolve a KYC/KYT API key to its org
    question: Which organization owns a KYC or KYT API key?
  phrasing_ops: 1
  slug: infinihash-com-internal-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: Business verification and registry lookups.
  name: infinihash-com KYB / Business API
  phrasing_intents:
  - id: post_documents_smart_extract
    intent: Extract fields from a corporate document
    question: How do I pull the company name and registration number out of a PDF filing with AI?
  - id: post_kyb
    intent: Verify a business's legal name and registry match
    question: How do I check whether a company's name matches its official registry record?
  - id: get_kyb_id
    intent: Get a KYB verification case
    question: What is the status of a KYB verification I started earlier?
  - id: createKybCase
    intent: Verify a company's legal registration (KYB)
    question: Can I verify a foreign company's registration against its country's public registry?
  - id: getKybCase
    intent: Get a business verification case
    question: What is the status of a company verification case I submitted?
  - id: smartExtract
    intent: Extract entity fields from a corporate document
    question: Can I pull a company's name and address out of its filing document into structured fields?
  phrasing_ops: 6
  slug: infinihash-com-kyb-business-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: Create and manage individual/entity verification submissions.
  name: infinihash-com KYC Submissions API
  phrasing_intents:
  - id: post_kyc
    intent: Submit an individual or entity for KYC
    question: How do I submit a company for identity verification?
  - id: get_kyc
    intent: List recent KYC submissions
    question: What KYC submissions has my API key made recently?
  - id: post_kyc_id_run
    intent: Run verification checks on a submission
    question: How do I kick off sanctions, PEP and registry checks on a KYC submission?
  - id: get_kyc_watchlist
    intent: List high-risk or in-review submissions
    question: Which of my KYC submissions are flagged as high risk or in review?
  - id: get_kyc_reports
    intent: Get summary rows for recent KYC submissions
    question: Can I get summary rows for my 200 most recent KYC submissions?
  - id: get_kyc_id
    intent: Get a KYC submission's full record
    question: What is the full record of a KYC submission, including checks and documents?
  - id: post_kyc_id_crypto_link
    intent: Screen a crypto wallet for a submission
    question: How do I screen a cryptocurrency wallet for a KYC submission?
  - id: get_kyc_id_crypto_link_status
    intent: Check a crypto wallet screening status
    question: Has the wallet screening for my KYC submission finished?
  phrasing_ops: 36
  slug: infinihash-com-kyc-submissions-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Leads API from infinihash-com — 1 operation(s) for leads.
  name: infinihash-com Leads API
  phrasing_intents:
  - id: submit_lead_api_leads_post
    intent: Capture a lead from a landing page
    question: How do I capture a visitor's contact details as a lead?
  phrasing_ops: 1
  slug: infinihash-com-leads-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: Selfie liveness challenges and face matching.
  name: infinihash-com Liveness & Biometrics API
  phrasing_intents:
  - id: post_kyc_id_liveness_check
    intent: Start a liveness session for a KYC submission
    question: How do I start a liveness session for a KYC submission?
  - id: recordConsent
    intent: Record biometric consent for a KYC submission
    question: How do I record that a user consented to biometric processing?
  - id: getConsentStatus
    intent: Check biometric consent for a KYC submission
    question: Has the primary subject consented to biometric processing for this KYC submission?
  - id: post_kyc_submissionId_biometric
    intent: Face match and passive liveness for a KYC submission
    question: How do I compare a user's selfie to their ID document?
  - id: get_kyc_liveness_html
    intent: Get the legacy liveness capture page
    question: Where is the legacy face-api.js liveness capture page?
  - id: get_kyc_liveness_js
    intent: Get the legacy liveness capture script
    question: Where is the legacy liveness capture script?
  - id: post_kyc_id_liveness
    intent: Submit a selfie for ID face match
    question: How do I check that a selfie matches the user's ID?
  - id: get_kyc_id_liveness_status
    intent: Check liveness and face match status for the older endpoint
    question: What did the liveness check and face match say on the older endpoint for a KYC submission?
  phrasing_ops: 14
  slug: infinihash-com-liveness-biometrics-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Login API from infinihash-com — 4 operation(s) for login.
  name: infinihash-com Login API
  phrasing_intents:
  - id: login_api_login_post
    intent: Log in with email and password
    question: How do I sign in to Infinihash with my email and password?
  - id: login_page_alt_login_get
    intent: Open the login page
    question: What does the login page look like?
  - id: headLogin
    intent: Check whether the login page exists
    question: Is the login page up?
  - id: request_magic_link_api_login_magic_link_post
    intent: Request a magic sign-in link
    question: How do I get a magic sign-in link sent to my email?
  - id: consume_magic_link_api_login_magic_link_consume_get
    intent: Open a magic sign-in link
    question: What happens when I click a magic sign-in link?
  phrasing_ops: 5
  slug: infinihash-com-login-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Logout API from infinihash-com — 1 operation(s) for logout.
  name: infinihash-com Logout API
  phrasing_intents:
  - id: logout_api_logout_post
    intent: Log out of the Infinihash app
    question: How do I sign out of the Infinihash app?
  phrasing_ops: 1
  slug: infinihash-com-logout-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Me API from infinihash-com — 1 operation(s) for me.
  name: infinihash-com Me API
  phrasing_intents:
  - id: me_api_me_get
    intent: Get the current user's profile
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: infinihash-com-me-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Mfa API from infinihash-com — 3 operation(s) for mfa.
  name: infinihash-com Mfa API
  phrasing_intents:
  - id: mfa_setup_api_mfa_setup_post
    intent: Generate a TOTP secret for MFA
    question: How do I set up two-factor authentication with a time-based one-time password?
  - id: mfa_verify_api_mfa_verify_post
    intent: Confirm and activate MFA setup
    question: How do I confirm my first TOTP code to activate MFA?
  - id: mfa_disable_api_mfa_disable_post
    intent: Disable MFA after password check
    question: How do I turn off multi-factor authentication for my account if I know the password?
  phrasing_ops: 3
  slug: infinihash-com-mfa-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Mfa Login API from infinihash-com — 1 operation(s) for mfa login.
  name: infinihash-com Mfa Login API
  phrasing_intents:
  - id: mfa_login_complete_api_mfa_login_post
    intent: Complete MFA sign-in with a code
    question: How do I finish logging in with a TOTP after the MFA challenge?
  phrasing_ops: 1
  slug: infinihash-com-mfa-login-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Mobile API from infinihash-com — 3 operation(s) for mobile.
  name: infinihash-com Mobile API
  phrasing_intents:
  - id: mobile_oauth_start_api_mobile_oauth_start_get
    intent: Start mobile OAuth login
    question: How do I start the mobile app login flow with a social provider?
  - id: mobile_oauth_finish_api_mobile_oauth_finish_get
    intent: Finish mobile OAuth login
    question: How do I complete the mobile login once the app returns a code?
  - id: mobile_token_api_mobile_token_post
    intent: Exchange a mobile OAuth code for a token
    question: How do I exchange the code from the mobile app for an access token?
  phrasing_ops: 3
  slug: infinihash-com-mobile-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Oauth API from infinihash-com — 4 operation(s) for oauth.
  name: infinihash-com OAuth API
  phrasing_intents:
  - id: google_start_oauth_google_get
    intent: Start Google OAuth login
    question: How do I send a user to Google to sign in with OAuth?
  - id: google_callback_oauth_google_callback_get
    intent: Complete Google OAuth login
    question: How does the user finish signing in with Google?
  - id: github_start_oauth_github_get
    intent: Start GitHub OAuth login
    question: How do I send a user to GitHub to sign in with OAuth?
  - id: github_callback_oauth_github_callback_get
    intent: Complete GitHub OAuth login
    question: How does the user finish signing in with GitHub?
  phrasing_ops: 4
  slug: infinihash-com-oauth-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Obligations API from infinihash-com — 8 operation(s) for obligations.
  name: infinihash-com Obligations API
  phrasing_intents:
  - id: listObligations
    intent: List deferred verification obligations
    question: Which verification obligations are still pending for my API key?
  - id: getObligation
    intent: Get one verification obligation
    question: What are the details of a specific verification obligation?
  - id: satisfyObligation
    intent: Satisfy an obligation with evidence
    question: How do I close a verification obligation by uploading evidence?
  - id: waiveObligation
    intent: Waive an obligation (admin only)
    question: Can an admin close a verification obligation without evidence?
  - id: get_obligations
    intent: List obligations (legacy root path)
    question: Is there an older root-path version of the obligations list?
  - id: get_obligations_id
    intent: Get an obligation (legacy root path)
    question: Is there a legacy root-path version of the obligation lookup?
  - id: post_obligations_id_satisfy
    intent: Attach evidence to close an obligation
    question: How do I attach an uploaded document to a KYC obligation to mark it complete?
  - id: post_obligations_id_waive
    intent: Waive an obligation as an admin
    question: How does an admin close an obligation without evidence?
  phrasing_ops: 8
  slug: infinihash-com-obligations-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Passkey API from infinihash-com — 6 operation(s) for passkey.
  name: infinihash-com Passkey API
  phrasing_intents:
  - id: passkey_register_begin_api_passkey_register_begin_post
    intent: Start registering a passkey
    question: How do I begin registering a passkey for a user?
  - id: passkey_register_complete_api_passkey_register_complete_post
    intent: Complete a passkey registration
    question: How do I finish registering a passkey after the device challenge?
  - id: passkey_login_begin_api_passkey_login_begin_post
    intent: Start passkey login
    question: How do I start a passkey login for a user?
  - id: passkey_login_complete_api_passkey_login_complete_post
    intent: Complete a passkey login
    question: How do I finish a passkey login after the device challenge?
  - id: passkey_list_api_passkey_list_get
    intent: List a user's registered passkeys
    question: Which passkeys are registered on my account?
  - id: passkey_delete_api_passkey__passkey_id__delete
    intent: Delete a passkey
    question: How do I remove a registered passkey?
  phrasing_ops: 6
  slug: infinihash-com-passkey-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Periodic Review API from infinihash-com — 5 operation(s) for periodic review.
  name: infinihash-com Periodic Review API
  phrasing_intents:
  - id: createReviewSchedule
    intent: Reset a submission's review schedule
    question: How do I reset a submission's review schedule to its risk tier interval?
  - id: getReviewSchedule
    intent: Get a submission's periodic review schedule
    question: When is the next periodic review scheduled for a submission?
  - id: completeReviewSchedule
    intent: Complete a review and roll the schedule forward
    question: How do I mark a scheduled review as completed and schedule the next one?
  - id: getReKyc
    intent: Preview a submission's next review cycle
    question: What will a submission's next review cycle look like?
  - id: startReKyc
    intent: Start a re-KYC cycle
    question: How do I kick off a re-KYC cycle for a submission?
  - id: post_review_schedule_submissionId_review_schedule
    intent: Reset a review schedule (legacy path)
    question: Is there a legacy /review-schedule path for resetting a review schedule?
  - id: get_review_schedule_submissionId_review_schedule
    intent: Get a submission's review schedule (legacy path)
    question: Is there an older /review-schedule path for a submission's review schedule?
  - id: patch_review_schedule_submissionId_review_schedule
    intent: Complete a review (legacy path)
    question: Is there a legacy /review-schedule path for completing a review?
  phrasing_ops: 11
  slug: infinihash-com-periodic-review-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Policy API from infinihash-com — 6 operation(s) for policy.
  name: infinihash-com Policy API
  phrasing_intents:
  - id: post_kyc_policy_evaluate
    intent: Evaluate a transaction against the step-up policy (legacy)
    question: How do I decide whether a card transaction needs step-up verification with the legacy endpoint?
  - id: get_kyc_policy
    intent: Get the step-up ruleset (legacy)
    question: What step-up rules does my tenant currently use, via the legacy endpoint?
  - id: put_kyc_policy
    intent: Publish a step-up ruleset version (legacy)
    question: How do I publish a new step-up ruleset version with the legacy endpoint?
  - id: get_kyc_policy_decisions
    intent: List recent step-up decisions (legacy)
    question: What step-up decisions has my key made recently, via the legacy endpoint?
  - id: evaluateStepupPolicy
    intent: Decide a step-up verification for a transaction
    question: Does this card transaction need SMS confirmation or a driver's licence?
  - id: getStepupPolicy
    intent: Get the active step-up ruleset
    question: Which step-up rules does my tenant use?
  - id: publishStepupPolicy
    intent: Publish a step-up ruleset version
    question: How do I publish a new step-up ruleset version?
  - id: listStepupDecisions
    intent: List recent step-up decisions
    question: What step-up verification did I approve for my card today?
  phrasing_ops: 8
  slug: infinihash-com-policy-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Portal API from infinihash-com — 1 operation(s) for portal.
  name: infinihash-com Portal API
  phrasing_intents:
  - id: portal_page_portal_get
    intent: Open the Infinihash portal
    question: How do I open the Infinihash portal page?
  phrasing_ops: 1
  slug: infinihash-com-portal-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Register API from infinihash-com — 2 operation(s) for register.
  name: infinihash-com Register API
  phrasing_intents:
  - id: register_api_register_post
    intent: Register a new user
    question: How do I sign up a new user with an email and password?
  - id: register_page_register_get
    intent: Open the user registration page
    question: Where do I go to sign up a new user?
  - id: headRegister
    intent: Check that the registration page exists
    question: Is the registration page up and reachable?
  phrasing_ops: 3
  slug: infinihash-com-register-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Reset Password API from infinihash-com — 1 operation(s) for reset password.
  name: infinihash-com Reset Password API
  phrasing_intents:
  - id: reset_password_api_reset_password_post
    intent: Reset a password using a reset token
    question: How do I reset a user's password when I have a reset token?
  phrasing_ops: 1
  slug: infinihash-com-reset-password-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Risk Config API from infinihash-com — 3 operation(s) for risk config.
  name: infinihash-com Risk Config API
  phrasing_intents:
  - id: listRiskWeights
    intent: List risk factor weights
    question: Which risk factors does my account have weights configured for?
  - id: setRiskWeight
    intent: Set a risk factor weight
    question: How do I raise the weight of a risk factor?
  - id: calculateRiskScore
    intent: Score a KYC submission
    question: What risk score does a KYC submission get?
  phrasing_ops: 3
  slug: infinihash-com-risk-config-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  conformant_ops: 1
  description: Sanctions, PEP and adverse-media screening.
  name: infinihash-com Sanctions & Screening API
  phrasing_intents:
  - id: post_kyc_screen
    intent: Screen a name against sanctions (legacy path)
    question: Can I screen a name against sanctions using the older /kyc/screen endpoint?
  - id: get_kyc_id_sanctions
    intent: Get sanctions screening for a submission
    question: Has the screening reported any sanctions hits for this KYC submission?
  - id: post_kyc_id_rescreen
    intent: Re-run sanctions screening on a submission (legacy path)
    question: Can I re-run sanctions screening on a KYC submission with the older /kyc endpoint?
  - id: get_sanctions_thresholds
    intent: Get the published sanctions match thresholds
    question: What name-match thresholds does the sanctions screening engine actually use?
  - id: post_sanctions_screen
    intent: Screen a name against sanctions and PEP lists
    question: Can I screen a name against OFAC, UN, EU, UK and PEP lists in one call?
  - id: post_sanctions_validate_iban
    intent: Validate an IBAN structure
    question: Can I check an IBAN's country, length and checksum without storing anything?
  - id: get_sanctions_results_submissionId
    intent: List stored sanctions matches for a submission
    question: Which sanctions matches were saved for a KYC submission?
  - id: patch_sanctions_results_resultId
    intent: Disposition a stored sanctions match
    question: Can I record a reviewer's decision on a stored sanctions match?
  phrasing_ops: 18
  slug: infinihash-com-sanctions-screening-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: Free self-serve test environment on the production API. A sandbox key (kyc_sbx_...) runs the real create/run/poll/export lifecycle with deterministic results and is never billed; no provider is called
  name: infinihash-com Sandbox API
  slug: infinihash-com-sandbox-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The SAR API from infinihash-com — 7 operation(s) for sar.
  name: infinihash-com SAR API
  phrasing_intents:
  - id: createSar
    intent: Generate a suspicious-activity alert
    question: How do I file a suspicious-activity alert for a transaction?
  - id: listSar
    intent: List suspicious-activity alerts
    question: Which suspicious-activity alerts have been generated for my API key?
  - id: getSar
    intent: Get a suspicious-activity alert
    question: What stage and details does one SAR alert have?
  - id: updateSarStage
    intent: Advance a suspicious-activity alert stage
    question: How do I move a SAR alert to under review or filed?
  - id: createSarNarrative
    intent: Add a SAR narrative version
    question: How do I draft a narrative for a suspicious-activity alert?
  - id: listSarNarratives
    intent: List narrative versions for a SAR
    question: What narrative drafts have been written for a suspicious-activity alert?
  - id: approveSarNarrative
    intent: Approve a SAR narrative version
    question: How do I approve a SAR narrative draft?
  - id: post_team_sarId_narrative
    intent: Add a SAR narrative via the /team path
    question: Can I append a SAR narrative draft through the /team endpoint?
  phrasing_ops: 10
  slug: infinihash-com-sar-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Send Verification API from infinihash-com — 1 operation(s) for send verification.
  name: infinihash-com Send Verification API
  phrasing_intents:
  - id: send_verification_api_send_verification_post
    intent: Send an email verification link
    question: How do I send a verification email to the current user?
  phrasing_ops: 1
  slug: infinihash-com-send-verification-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Session API from infinihash-com — 1 operation(s) for session.
  name: infinihash-com Session API
  phrasing_intents:
  - id: get_session_api_session_get
    intent: Get the current session
    question: What does my current session include?
  phrasing_ops: 1
  slug: infinihash-com-session-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Signup API from infinihash-com — 2 operation(s) for signup.
  name: infinihash-com Signup API
  phrasing_intents:
  - id: signup_api_signup_post
    intent: Sign up a new user and organization
    question: How do I sign up a new user and organization in one transaction?
  - id: signup_page_signup_get
    intent: Open the signup page
    question: Where do I go to sign up a new user?
  - id: headSignup
    intent: Check whether the signup page is available
    question: Is the signup page up?
  phrasing_ops: 3
  slug: infinihash-com-signup-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Sso API from infinihash-com — 3 operation(s) for sso.
  name: infinihash-com SSO API
  phrasing_intents:
  - id: sso_authorize_api_sso_authorize_get
    intent: Start single sign-on for an organization
    question: How do I send a user to the SSO login for my organization?
  - id: sso_callback_api_sso_callback_get
    intent: Complete the SSO login callback
    question: What happens after a user logs in through SSO?
  - id: sso_list_organizations_api_sso_organizations_get
    intent: List SSO organizations
    question: Which organizations have SSO configured in this instance?
  phrasing_ops: 3
  slug: infinihash-com-sso-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: Health and service status.
  name: infinihash-com Status API
  phrasing_intents:
  - id: get_kyc_status
    intent: Check KYC status for an email
    question: Has this person passed KYC verification?
  - id: getKycStatus
    intent: Check KYC status for an email (v1)
    question: Is a given email KYC-complete, using the v1 endpoint?
  - id: getHealth
    intent: Check the KYC service health
    question: Is the KYC service up?
  phrasing_ops: 3
  slug: infinihash-com-status-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Team API from infinihash-com — 1 operation(s) for team.
  name: infinihash-com Team API
  phrasing_intents:
  - id: listTeam
    intent: List platform users
    question: Who are the admin users on the platform?
  phrasing_ops: 1
  slug: infinihash-com-team-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: Ultimate beneficial owner collection and orchestration.
  name: infinihash-com UBO API
  phrasing_intents:
  - id: get_ubos_normalized_entities
    intent: Find submissions where a person owns or controls
    question: Which of my submissions list a person as an owner or officer?
  - id: createBeneficialOwner
    intent: Add a beneficial owner to a submission
    question: How do I record a beneficial owner with 25% or more ownership?
  - id: listBeneficialOwners
    intent: List beneficial owners on a submission
    question: Who are the beneficial owners on a KYC submission?
  - id: updateBeneficialOwner
    intent: Update a beneficial owner
    question: Can I change a beneficial owner's name or ownership percentage?
  - id: deleteBeneficialOwner
    intent: Delete a beneficial owner
    question: How do I remove a beneficial owner from a submission?
  - id: initiateUboVerification
    intent: Start liveness verification for beneficial owners
    question: How do I email beneficial owners a liveness verification link?
  - id: getUboVerificationStatus
    intent: Check liveness verification progress
    question: Have all beneficial owners completed liveness verification?
  - id: resendUboInvitation
    intent: Resend a liveness verification invitation
    question: How do I re-send the liveness invitation to one beneficial owner?
  phrasing_ops: 19
  slug: infinihash-com-ubo-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Validate API from infinihash-com — 1 operation(s) for validate.
  name: infinihash-com Validate API
  phrasing_intents:
  - id: validate_token_api_validate_get
    intent: Validate a JWT bearer or cookie token
    question: How do I check whether a user's JWT bearer token is still valid?
  phrasing_ops: 1
  slug: infinihash-com-validate-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: The Verification API from infinihash-com — 4 operation(s) for verification.
  name: infinihash-com Verification API
  phrasing_intents:
  - id: verifyDocument
    intent: Verify an identity document
    question: How do I extract the name and date of birth from a passport or ID photo?
  - id: verifyHistoryRoot
    intent: List recent verification history (stub)
    question: What has my user recently verified?
  - id: verifyDocumentViaHistory
    intent: Verify an identity document via the /history route
    question: Can I send an ID photo to /history and get the name and DOB back?
  - id: verifyHistoryAlias
    intent: List recent verification history (stub)
    question: Is there a history endpoint that returns an empty array for me?
  - id: post_verify_signatory
    intent: Gate a signatory on a completed KYC
    question: How do I check whether a person named in a KYC submission can sign?
  - id: verifySignatory
    intent: Gate a signatory on a completed KYC via /api
    question: Does the /api/verify-signatory endpoint check a risk score before allowing a signature?
  phrasing_ops: 6
  slug: infinihash-com-verification-api
- baseURL: https://kyc.infinihash.com
  baseurl_source: declared
  description: The Verify Email API from infinihash-com — 1 operation(s) for verify email.
  name: infinihash-com Verify Email API
  phrasing_intents:
  - id: verify_email_api_verify_email_get
    intent: Verify an email address via token
    question: How do I confirm an email address using the verification token?
  phrasing_ops: 1
  slug: infinihash-com-verify-email-api
- baseURL: https://kyc-api.infinihash.com
  baseurl_source: declared
  description: Register endpoints and receive signed event callbacks.
  name: infinihash-com Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I get KYC results pushed to my server?
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which URLs am I receiving KYC events on?
  - id: listWebhookBlocklist
    intent: List blocked webhook hosts
    question: Which host patterns are blocked from my webhooks?
  - id: addWebhookBlocklist
    intent: Block a webhook host pattern
    question: How do I stop webhooks from calling a specific domain?
  - id: removeWebhookBlocklist
    intent: Unblock a webhook host pattern
    question: How do I allow webhooks to call a host I blocked?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop receiving KYC events at a URL?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I send a test kyc.test event to my webhook?
  - id: listWebhookOutbox
    intent: List webhook delivery attempts
    question: Which webhook deliveries failed or are still retrying?
  phrasing_ops: 12
  slug: infinihash-com-webhooks-api
artifact_total: 138
common:
- group: other
  href: https://artifacts.apis.io/infinihash-com/capabilities/infinihash-com-capability-edges.yml
  title: infinihash-com Business Capability Map
  type: CapabilityMap
  url: capabilities/infinihash-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/infinihash-com/mcp/infinihash-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/infinihash-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/infinihash-com/agentic-access/infinihash-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infinihash-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/infinihash-com/plans/infinihash-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infinihash-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infinihash-com/rules/infinihash-com-rules.yml
  title: ''
  type: Spectral
  url: rules/infinihash-com-rules.yml
- group: design
  href: https://artifacts.apis.io/infinihash-com/json-ld/infinihash-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infinihash-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/infinihash-com/vocabulary/infinihash-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infinihash-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/infinihash-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infinihash-com/data-model/infinihash-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infinihash-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://infinihash.com/trust
- group: auth
  href: https://artifacts.apis.io/infinihash-com/authentication/infinihash-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinihash-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/infinihash-com/errors/infinihash-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infinihash-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infinihash-com/conformance/infinihash-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinihash-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infinihash-com/llms/infinihash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinihash-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/infinihash-com/well-known/infinihash-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infinihash-com-security.txt
- group: auth
  href: https://artifacts.apis.io/infinihash-com/well-known/infinihash-com-kyt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infinihash-com-kyt-security.txt
- group: auth
  href: https://artifacts.apis.io/infinihash-com/well-known/infinihash-com-kyc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infinihash-com-kyc-security.txt
- group: agent
  href: https://artifacts.apis.io/infinihash-com/well-known/infinihash-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinihash-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/infinihash-com/hosts/infinihash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinihash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinihash-com/vendors/infinihash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infinihash-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infinihash.com
- group: auth
  title: ''
  type: Security
  url: https://infinihash.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://kyt.infinihash.com/playground
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Infinihash
- group: docs
  title: ''
  type: APIReference
  url: https://kyt.infinihash.com/docs
- group: auth
  href: https://artifacts.apis.io/infinihash-com/security/infinihash-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infinihash-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infinihash-com/security/infinihash-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infinihash-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infinihash-com/security/infinihash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinihash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infinihash.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kyc.infinihash.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://kyc.infinihash.com/docs#getting-started
- group: operate
  title: ''
  type: Support
  url: https://infinihash.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infinihash.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infinihash.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kyt.infinihash.com/pricing?tab=kyc
- group: start
  title: ''
  type: SignUp
  url: https://auth.infinihash.com/signup?redirect=https%3A%2F%2Fkyc.infinihash.com%2Fkyc
- group: commercial
  href: https://artifacts.apis.io/infinihash-com/terms/infinihash-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infinihash-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infinihash-com/privacy/infinihash-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infinihash-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infinihash-com/eligibility/infinihash-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infinihash-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/infinihash-com/ai-preferences/infinihash-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/infinihash-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/infinihash-com/data-license/infinihash-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infinihash-com-data-license.yml
created: '2026-10-30'
description: Infinihash LLC builds compliance and infrastructure software for digital assets, offering institutional‑grade KYC, KYT, settlement rails, GPU compute, and private LTE networks. Their platform serves exchanges, OTC desks, DeFi protocols, and regulated financial institutions, providing identity verification, transaction monitoring, on‑chain screening, and customizable settlement solutions. Products are offered as separate services, allowing customers to use compliance tools without the full suite or integrate settlement infrastructure as needed. The company also provides private cellular coverage and GPU compute resources for high‑performance workloads.
finops:
- has_sources: true
  method: derived
  name: infinihash-com Finops
  primary_unit: subscription
  service_category: ''
  slug: infinihash-com-finops
  template: false
image: https://infinihash.com/brand/logo-200.png
json_schemas:
- name: AdminCreateUser
  property_count: 8
  slug: infinihash-com-admin-create-user
- name: AdminUpdateUser
  property_count: 8
  slug: infinihash-com-admin-update-user
- name: AlertDashList
  property_count: 4
  slug: infinihash-com-alert-dash-list
- name: AlertDashSarAlert
  property_count: 17
  slug: infinihash-com-alert-dash-sar-alert
- name: AlertDashSummary
  property_count: 3
  slug: infinihash-com-alert-dash-summary
- name: ApiKeyCreated
  property_count: 7
  slug: infinihash-com-api-key-created
- name: ApiKeyRevoked
  property_count: 2
  slug: infinihash-com-api-key-revoked
- name: ApiKeySummary
  property_count: 6
  slug: infinihash-com-api-key-summary
- name: AuditEvent
  property_count: 12
  slug: infinihash-com-audit-event
- name: AuthSession
  property_count: 6
  slug: infinihash-com-auth-session
- name: BatchEodResult
  property_count: 11
  slug: infinihash-com-batch-eod-result
- name: BatchEodRow
  property_count: 9
  slug: infinihash-com-batch-eod-row
- name: BioFaceMatchRequest
  property_count: 3
  slug: infinihash-com-bio-face-match-request
- name: BrandConfigSaved
  property_count: 2
  slug: infinihash-com-brand-config-saved
- name: BrandConfig
  property_count: 7
  slug: infinihash-com-brand-config
- name: BrandConfigWrite
  property_count: 8
  slug: infinihash-com-brand-config-write
- name: ChecklistEntry
  property_count: 5
  slug: infinihash-com-checklist-entry
- name: ChecklistMatrix
  property_count: 3
  slug: infinihash-com-checklist-matrix
- name: ClosedloopSessionCreated
  property_count: 3
  slug: infinihash-com-closedloop-session-created
- name: ClosedloopSessionRequest
  property_count: 1
  slug: infinihash-com-closedloop-session-request
- name: ClosedloopSessionState
  property_count: 6
  slug: infinihash-com-closedloop-session-state
- name: ConsentRecord
  property_count: 8
  slug: infinihash-com-consent-record
- name: ConsentRequest
  property_count: 2
  slug: infinihash-com-consent-request
- name: ConsentStatus
  property_count: 3
  slug: infinihash-com-consent-status
- name: CreateSubmission
  property_count: 26
  slug: infinihash-com-create-submission
- name: DemoExtractResult
  property_count: 9
  slug: infinihash-com-demo-extract-result
- name: DisableMFAReq
  property_count: 1
  slug: infinihash-com-disable-mfareq
- name: DocExtractRequest
  property_count: 6
  slug: infinihash-com-doc-extract-request
- name: DocExtractResult
  property_count: 11
  slug: infinihash-com-doc-extract-result
- name: DocSmartExtractResult
  property_count: 17
  slug: infinihash-com-doc-smart-extract-result
- name: DocUploadAccepted
  property_count: 8
  slug: infinihash-com-doc-upload-accepted
- name: EddEvaluateResult
  property_count: 3
  slug: infinihash-com-edd-evaluate-result
- name: EddTrigger
  property_count: 9
  slug: infinihash-com-edd-trigger
- name: EddUpdateRequest
  property_count: 3
  slug: infinihash-com-edd-update-request
- name: EntityCrd
  property_count: 5
  slug: infinihash-com-entity-crd
- name: EntityLei
  property_count: 7
  slug: infinihash-com-entity-lei
- name: ForgotPasswordReq
  property_count: 1
  slug: infinihash-com-forgot-password-req
- name: KycExtraction
  property_count: 8
  slug: infinihash-com-kyc-extraction
- name: LeadRequest
  property_count: 4
  slug: infinihash-com-lead-request
- name: LegalHoldApplied
  property_count: 5
  slug: infinihash-com-legal-hold-applied
- name: LegalHoldReleaseRequest
  property_count: 2
  slug: infinihash-com-legal-hold-release-request
- name: LegalHoldReleased
  property_count: 4
  slug: infinihash-com-legal-hold-released
- name: LegalHoldSetRequest
  property_count: 2
  slug: infinihash-com-legal-hold-set-request
- name: LegalHoldStatus
  property_count: 8
  slug: infinihash-com-legal-hold-status
- name: LiveFaceMatchResult
  property_count: 5
  slug: infinihash-com-live-face-match-result
- name: LiveStatus
  property_count: 8
  slug: infinihash-com-live-status
- name: LivenessCallbackRequest
  property_count: 11
  slug: infinihash-com-liveness-callback-request
- name: LoginReq
  property_count: 3
  slug: infinihash-com-login-req
- name: MagicLinkReq
  property_count: 2
  slug: infinihash-com-magic-link-req
- name: MobileTokenReq
  property_count: 2
  slug: infinihash-com-mobile-token-req
- name: MobileUploadResult
  property_count: 2
  slug: infinihash-com-mobile-upload-result
- name: MobileUploadStatus
  property_count: 2
  slug: infinihash-com-mobile-upload-status
- name: Obligation
  property_count: 20
  slug: infinihash-com-obligation
- name: OrgCreate
  property_count: 6
  slug: infinihash-com-org-create
- name: OrgUpdate
  property_count: 6
  slug: infinihash-com-org-update
- name: PasskeyRegisterCompleteReq
  property_count: 3
  slug: infinihash-com-passkey-register-complete-req
- name: PolicyDecisionList
  property_count: 2
  slug: infinihash-com-policy-decision-list
- name: PolicyDecision
  property_count: 9
  slug: infinihash-com-policy-decision
- name: PolicyEvaluateRequest
  property_count: 11
  slug: infinihash-com-policy-evaluate-request
- name: PolicyPublishRequest
  property_count: 2
  slug: infinihash-com-policy-publish-request
- name: RekycCompleteRequest
  property_count: 1
  slug: infinihash-com-rekyc-complete-request
- name: RekycPrefill
  property_count: 10
  slug: infinihash-com-rekyc-prefill
- name: RekycReviewScheduleListItem
  property_count: 11
  slug: infinihash-com-rekyc-review-schedule-list-item
- name: RekycReviewSchedule
  property_count: 10
  slug: infinihash-com-rekyc-review-schedule
- name: RekycStartRequest
  property_count: 5
  slug: infinihash-com-rekyc-start-request
- name: RekycStarted
  property_count: 9
  slug: infinihash-com-rekyc-started
- name: ResolveApiKeyReq
  property_count: 1
  slug: infinihash-com-resolve-api-key-req
- name: SignoffRequest
  property_count: 5
  slug: infinihash-com-signoff-request
- name: SignoffResult
  property_count: 2
  slug: infinihash-com-signoff-result
- name: SignoffState
  property_count: 4
  slug: infinihash-com-signoff-state
- name: SignupReq
  property_count: 4
  slug: infinihash-com-signup-req
- name: VerifyMFAReq
  property_count: 2
  slug: infinihash-com-verify-mfareq
jsonld:
- class_count: 120
  name: Infinihash Com Context
  property_count: 292
  slug: infinihash-com-context
layout: provider
modified: '2026-10-30'
name: infinihash-com
nav: Providers
network: true
overview: 'infinihash-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Account API, Admin API, Alerts API, and 52 more. Tagged areas include Company, Fintech, Cryptocurrency, Compliance, and KYC.


  The infinihash-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  infinihash-com''s developer surface includes authentication, sandbox, API reference, documentation, getting-started guide, support, pricing, and 34 more developer resources.'
plans:
- name: infinihash-com Plans Pricing
  plan_count: 4
  slug: infinihash-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: infinihash-com Rate Limits
  slug: infinihash-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: infinihash-com API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 3
    warn: 3
  slug: infinihash-com-rules
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 62.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.31
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 57.4
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 56.6
      derived: 0
      marker_coverage: 0.0
      total: 53
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/infinihash-com/infinihash-com-2026-11-03T133752.png
security:
- kind: authentication
  name: infinihash-com Authentication
  slug: infinihash-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: infinihash-com Domain Security
  slug: infinihash-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: infinihash-com Vulnerability Disclosure
  slug: infinihash-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: infinihash-com Trust Center
  slug: infinihash-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: create-kyc-submission
  slug: infinihash-com-create-kyc-submission
  url: https://artifacts.apis.io/infinihash-com/skills/infinihash-com-create-kyc-submission.md
slug: infinihash-com
tags:
- Company
- Fintech
- Cryptocurrency
- Compliance
- KYC
- Transaction Monitoring
- Infrastructure
website: https://infinihash.com/
---
