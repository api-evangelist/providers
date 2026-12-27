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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 179
  human_in_the_loop: 18
  name: Stytch Agentic Access
  operation_count: 244
  slug: stytch-agentic-access
  summary_line: 244 operations · 179 acting · 18 human-in-the-loop
api_count: 3
apis:
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Application API from Stytch — 2 operation(s) for application.
  name: Stytch Application API
  phrasing_intents:
  - id: pwa_application_v3_Create
    intent: Create a new project
    question: How do I create a new project with its own live and test environments?
  - id: pwa_application_v3_GetAll
    intent: List all projects in a workspace
    question: Which projects exist in my Stytch workspace?
  - id: pwa_application_v3_Get
    intent: Get a project
    question: What are the details of one project?
  - id: pwa_application_v3_Update
    intent: Rename a project
    question: Can I rename an existing project?
  - id: pwa_application_v3_Delete
    intent: Delete a project and its environments
    question: How do I delete a project and everything in it?
  phrasing_ops: 5
  slug: stytch-application-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B IDP API from Stytch — 2 operation(s) for b2b idp.
  name: Stytch B2B IDP API
  phrasing_intents:
  - id: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeStart
    intent: Start an OAuth consent screen for a connected app
    question: How do I show a member the OAuth consent screen before a connected app gets access?
  - id: api_b2b_idp_v1_b2b_idp_oauth_Authorize
    intent: Complete an OAuth authorization
    question: How do I finish authorizing a connected app after the member consents?
  phrasing_ops: 2
  slug: stytch-b2b-idp-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B Impersonation API from Stytch — 1 operation(s) for b2b impersonation.
  name: Stytch B2B Impersonation API
  phrasing_intents:
  - id: api_b2b_impersonation_v1_Authenticate
    intent: Authenticate an impersonation token
    question: How do I impersonate a member with an impersonation token?
  phrasing_ops: 1
  slug: stytch-b2b-impersonation-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B Magic Links API from Stytch — 4 operation(s) for b2b magic links.
  name: Stytch B2B Magic Links API
  phrasing_intents:
  - id: api_b2b_magic_v1_Authenticate
    intent: Log in a member with a magic link
    question: How do I turn a magic link token into a session for a B2B member?
  - id: api_b2b_magic_v1_b2b_magic_links_email_LoginOrSignup
    intent: Send a login or signup magic link
    question: How do I send a magic link to a member so they can log in or sign up?
  - id: api_b2b_magic_v1_b2b_magic_links_email_Invite
    intent: Invite a member to an organization
    question: How do I invite a new member to my organization by email?
  - id: api_b2b_magic_v1_b2b_magic_links_discovery_Authenticate
    intent: Authenticate a discovery magic link
    question: How do I exchange a discovery magic link token for an intermediate session?
  phrasing_ops: 4
  slug: stytch-b2b-magic-links-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B OAuth API from Stytch — 2 operation(s) for b2b oauth.
  name: Stytch B2B OAuth API
  phrasing_intents:
  - id: api_b2b_oauth_v1_Authenticate
    intent: Complete OAuth login for a B2B member
    question: How does a member finish the OAuth flow and get a session after signing in?
  - id: api_b2b_oauth_v1_b2b_oauth_discovery_Authenticate
    intent: Authenticate a Discovery OAuth token
    question: How do I exchange a Discovery OAuth token for an intermediate session?
  phrasing_ops: 2
  slug: stytch-b2b-oauth-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B OTP API from Stytch — 4 operation(s) for b2b otp.
  name: Stytch B2B OTP API
  phrasing_intents:
  - id: api_b2b_otp_v1_b2b_otp_sms_Send
    intent: Send an SMS one-time passcode
    question: How do I send a text message code to a member's phone for login?
  - id: api_b2b_otp_v1_b2b_otp_sms_Authenticate
    intent: Authenticate an SMS one-time passcode
    question: How do I verify a text message code a member received?
  - id: api_b2b_otp_v1_b2b_otp_email_LoginOrSignup
    intent: Send a login or signup email OTP
    question: How do I send a magic-link-style email code to a member?
  - id: api_b2b_otp_v1_b2b_otp_email_Authenticate
    intent: Authenticate an email one-time passcode
    question: How do I verify an email code a member received?
  phrasing_ops: 4
  slug: stytch-b2b-otp-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B Passwords API from Stytch — 6 operation(s) for b2b passwords.
  name: Stytch B2B Passwords API
  phrasing_intents:
  - id: api_b2b_password_v1_b2b_passwords_email_ResetStart
    intent: Start a password reset by email
    question: How do I send a member a magic link to reset their password?
  - id: api_b2b_password_v1_b2b_passwords_email_Reset
    intent: Set a new password via email link
    question: How do I let a member set a new password from an email reset link?
  - id: api_b2b_password_v1_b2b_passwords_email_RequireReset
    intent: Force a member to reset their password
    question: How do I force a member to change their password at next login?
  - id: api_b2b_password_v1_b2b_passwords_session_Reset
    intent: Reset a password using an existing session
    question: How do I change my password while still logged in?
  - id: api_b2b_password_v1_b2b_passwords_existing_password_Reset
    intent: Change a password using the old one
    question: How do I change a member's password when I know their current password?
  - id: api_b2b_password_v1_b2b_passwords_discovery_Authenticate
    intent: Authenticate across organizations with email and password
    question: How do I sign in a member whose password is shared across organizations?
  phrasing_ops: 6
  slug: stytch-b2b-passwords-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B RBAC API from Stytch — 2 operation(s) for b2b rbac.
  name: Stytch B2B RBAC API
  phrasing_intents:
  - id: api_b2b_rbac_v1_Policy
    intent: Get the project-wide RBAC policy
    question: What roles and resources are defined at the project level for RBAC?
  - id: api_b2b_rbac_v1_b2b_rbac_organizations_GetOrgPolicy
    intent: Get an organization's RBAC policy
    question: Can I see the roles defined for one organization?
  - id: api_b2b_rbac_v1_b2b_rbac_organizations_SetOrgPolicy
    intent: Set an organization's RBAC policy
    question: How do I define roles scoped to one organization?
  phrasing_ops: 3
  slug: stytch-b2b-rbac-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B Recovery Codes API from Stytch — 3 operation(s) for b2b recovery codes.
  name: Stytch B2B Recovery Codes API
  phrasing_intents:
  - id: api_b2b_recovery_codes_v1_Recover
    intent: Consume a recovery code to finish MFA
    question: How does a member sign in with a recovery code when their second factor is unavailable?
  - id: api_b2b_recovery_codes_v1_Get
    intent: List a member's active recovery codes
    question: What recovery codes are still active for a member?
  - id: api_b2b_recovery_codes_v1_Rotate
    intent: Rotate a member's recovery codes
    question: How do I replace a member's recovery codes because they were leaked?
  phrasing_ops: 3
  slug: stytch-b2b-recovery-codes-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B SCIM API from Stytch — 5 operation(s) for b2b scim.
  name: Stytch B2B SCIM API
  phrasing_intents:
  - id: api_b2b_scim_v1_b2b_scim_connection_Update
    intent: Update a SCIM connection
    question: How do I rename a SCIM connection or change its identity provider?
  - id: api_b2b_scim_v1_b2b_scim_connection_Delete
    intent: Delete a SCIM connection
    question: How do I remove a SCIM connection that's no longer in use?
  - id: api_b2b_scim_v1_b2b_scim_connection_GetGroups
    intent: List SCIM groups for a connection
    question: Which SCIM groups are provisioned for my identity provider connection?
  - id: api_b2b_scim_v1_b2b_scim_connection_RotateStart
    intent: Start rotating a SCIM connection's token
    question: How do I rotate the token on a SCIM connection?
  - id: api_b2b_scim_v1_b2b_scim_connection_RotateComplete
    intent: Complete a SCIM connection's token rotation
    question: How do I finish a SCIM token rotation and activate the new token?
  - id: api_b2b_scim_v1_b2b_scim_connection_RotateCancel
    intent: Cancel a SCIM connection's token rotation
    question: How do I cancel a SCIM token rotation and keep the old token?
  - id: api_b2b_scim_v1_b2b_scim_connection_Create
    intent: Create a SCIM connection
    question: How do I set up a new SCIM connection for my identity provider?
  - id: api_b2b_scim_v1_b2b_scim_connection_Get
    intent: Get the SCIM connection for an org
    question: What configuration does my organization's SCIM connection have?
  phrasing_ops: 8
  slug: stytch-b2b-scim-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The B2B TOTP API from Stytch — 3 operation(s) for b2b totp.
  name: Stytch B2B TOTP API
  phrasing_intents:
  - id: api_b2b_totp_v1_Create
    intent: Create a TOTP factor for a member
    question: How does a member set up TOTP two-factor authentication?
  - id: api_b2b_totp_v1_Authenticate
    intent: Authenticate a member with a TOTP code
    question: How does a member sign in with a TOTP code?
  - id: api_b2b_totp_v1_Migrate
    intent: Migrate an existing TOTP factor
    question: How do I import an existing TOTP secret and recovery codes?
  phrasing_ops: 3
  slug: stytch-b2b-totp-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Clients API from Stytch — 6 operation(s) for clients.
  name: Stytch Clients API
  phrasing_intents:
  - id: api_connectedapps_v1_connected_apps_clients_secrets_RotateStart
    intent: Start rotating a connected app client secret
    question: How do I rotate a connected app client secret so both old and new ones work?
  - id: api_connectedapps_v1_connected_apps_clients_secrets_RotateCancel
    intent: Cancel a connected app client secret rotation
    question: Can I stop a connected app client secret rotation before it finishes?
  - id: api_connectedapps_v1_connected_apps_clients_secrets_Rotate
    intent: Complete a connected app client secret rotation
    question: How do I finish rotating a connected app client secret?
  - id: api_m2m_v1_m2m_clients_secrets_RotateStart
    intent: Start rotating an M2M client secret
    question: How do I rotate an M2M client secret so both old and new ones work?
  - id: api_m2m_v1_m2m_clients_secrets_RotateCancel
    intent: Cancel an M2M client secret rotation
    question: Can I stop an M2M client secret rotation before it finishes?
  - id: api_m2m_v1_m2m_clients_secrets_Rotate
    intent: Complete an M2M client secret rotation
    question: How do I finish rotating an M2M client secret?
  phrasing_ops: 6
  slug: stytch-clients-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Connected Apps API from Stytch — 3 operation(s) for connected apps.
  name: Stytch Connected Apps API
  phrasing_intents:
  - id: api_connectedapps_v1_connected_apps_clients_Get
    intent: Get a Connected App client
    question: What redirect URLs and expiry are set on one of my Connected Apps?
  - id: api_connectedapps_v1_connected_apps_clients_Update
    intent: Update a Connected App client
    question: Can I change the redirect URLs on an existing Connected App?
  - id: api_connectedapps_v1_connected_apps_clients_Delete
    intent: Delete a Connected App client
    question: How do I remove a Connected App I no longer use?
  - id: api_connectedapps_v1_connected_apps_clients_Search
    intent: Search Connected App clients
    question: Which Connected Apps have I registered?
  - id: api_connectedapps_v1_connected_apps_clients_Create
    intent: Create a Connected App client
    question: How do I register a new Connected App for OAuth?
  phrasing_ops: 5
  slug: stytch-connected-apps-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Consumer RBAC API from Stytch — 1 operation(s) for consumer rbac.
  name: Stytch Consumer RBAC API
  phrasing_intents:
  - id: api_consumer_rbac_v1_Policy
    intent: Get the active RBAC policy
    question: What roles and resources are defined in my RBAC policy?
  phrasing_ops: 1
  slug: stytch-consumer-rbac-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Country Code Allowlist API from Stytch — 2 operation(s) for country code allowlist.
  name: Stytch Country Code Allowlist API
  phrasing_intents:
  - id: pwa_country_code_allowlist_v3_GetAllowedSMSCountryCodes
    intent: Get allowed SMS country codes
    question: Which country codes can receive SMS messages in my environment?
  - id: pwa_country_code_allowlist_v3_SetAllowedSMSCountryCodes
    intent: Set allowed SMS country codes
    question: How do I restrict which countries can receive SMS?
  - id: pwa_country_code_allowlist_v3_GetAllowedWhatsAppCountryCodes
    intent: Get allowed WhatsApp country codes
    question: Which country codes can receive WhatsApp messages in my environment?
  - id: pwa_country_code_allowlist_v3_SetAllowedWhatsAppCountryCodes
    intent: Set allowed WhatsApp country codes
    question: How do I restrict which countries can receive WhatsApp messages?
  phrasing_ops: 4
  slug: stytch-country-code-allowlist-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Crypto Wallet API from Stytch — 2 operation(s) for crypto wallet.
  name: Stytch Crypto Wallet API
  phrasing_intents:
  - id: api_crypto_wallet_v1_AuthenticateStart
    intent: Start a crypto wallet login
    question: How do I get a user to sign in with their Ethereum or Solana wallet?
  - id: api_crypto_wallet_v1_Authenticate
    intent: Complete a crypto wallet login
    question: How do I finish a wallet login once the user signs the challenge?
  phrasing_ops: 2
  slug: stytch-crypto-wallet-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Debug API from Stytch — 1 operation(s) for debug.
  name: Stytch Debug API
  phrasing_intents:
  - id: api_debug_v1_Whoami
    intent: See which account I'm authenticated as
    question: Which Stytch account am I currently authenticated against?
  phrasing_ops: 1
  slug: stytch-debug-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Discovery API from Stytch — 5 operation(s) for discovery.
  name: Stytch Discovery API
  phrasing_intents:
  - id: api_discovery_v1_discovery_intermediate_sessions_Exchange
    intent: Exchange an intermediate session into a member session
    question: How do I turn an intermediate session into a member session for an organization?
  - id: api_discovery_v1_discovery_organizations_Create
    intent: Create an organization from a discovery session
    question: How do I create a new organization from a discovery session?
  - id: api_discovery_v1_discovery_organizations_List
    intent: List organizations a session can join
    question: Which organizations can a member session join?
  - id: api_b2b_password_v1_b2b_passwords_discovery_email_ResetStart
    intent: Start a cross-org password reset by email
    question: How do I start a password reset for a user across organizations?
  - id: api_b2b_password_v1_b2b_passwords_discovery_email_Reset
    intent: Reset a cross-org password
    question: How do I reset a user's password across organizations?
  phrasing_ops: 5
  slug: stytch-discovery-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Email API from Stytch — 3 operation(s) for email.
  name: Stytch Email API
  phrasing_intents:
  - id: api_b2b_magic_v1_b2b_magic_links_email_discovery_Send
    intent: Send a discovery magic link to an email
    question: How does a member discover their organization by email magic link?
  - id: api_b2b_otp_v1_b2b_otp_email_discovery_Send
    intent: Send a discovery OTP to an email
    question: How do I send a one-time code to a member's email for discovery?
  - id: api_b2b_otp_v1_b2b_otp_email_discovery_Authenticate
    intent: Authenticate a discovery OTP
    question: How do I verify the code a member typed in during discovery?
  phrasing_ops: 3
  slug: stytch-email-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Email Template API from Stytch — 3 operation(s) for email template.
  name: Stytch Email Template API
  phrasing_intents:
  - id: pwa_email_template_v3_Create
    intent: Create an email template
    question: How do I create a new email template for my project?
  - id: pwa_email_template_v3_GetAll
    intent: List email templates in a project
    question: What email templates are available in my Stytch project?
  - id: pwa_email_template_v3_Get
    intent: Get an email template
    question: What sender and customization does a specific email template have?
  - id: pwa_email_template_v3_Update
    intent: Update an email template
    question: Can I change the sender name on an existing email template?
  - id: pwa_email_template_v3_Delete
    intent: Delete an email template
    question: How do I remove an email template I no longer use?
  - id: pwa_email_template_v3_SetDefault
    intent: Set a project's default email template
    question: How do I make a specific email template the default for a type?
  - id: pwa_email_template_v3_GetDefault
    intent: Get a project's default email template
    question: Which email template is the default for a given type in my project?
  - id: pwa_email_template_v3_UnsetDefault
    intent: Remove a project's default email template
    question: How do I clear the default email template for a type?
  phrasing_ops: 8
  slug: stytch-email-template-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Environment API from Stytch — 3 operation(s) for environment.
  name: Stytch Environment API
  phrasing_intents:
  - id: pwa_environment_v3_Create
    intent: Create an environment in a project
    question: How do I add a new environment to a project?
  - id: pwa_environment_v3_GetAll
    intent: List environments in a project
    question: What environments exist in my Stytch project?
  - id: pwa_environment_v3_Get
    intent: Get an environment
    question: What settings does a specific environment have?
  - id: pwa_environment_v3_Update
    intent: Update an environment
    question: Can I change the user lock settings on an existing environment?
  - id: pwa_environment_v3_Delete
    intent: Delete an environment
    question: How do I remove an environment from a project?
  - id: pwa_environment_v3_GetMetrics
    intent: Get metrics for an environment
    question: How many logins has an environment had?
  phrasing_ops: 6
  slug: stytch-environment-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Event Log Streaming API from Stytch — 4 operation(s) for event log streaming.
  name: Stytch Event Log Streaming API
  phrasing_intents:
  - id: pwa_event_log_streaming_v3_Get
    intent: Get an event log streaming config
    question: What event log destinations are configured for my Stytch environment?
  - id: pwa_event_log_streaming_v3_Update
    intent: Update an event log streaming config
    question: How do I change where my environment's event logs are streamed to?
  - id: pwa_event_log_streaming_v3_Delete
    intent: Delete an event log streaming config
    question: How do I remove an event log streaming destination from an environment?
  - id: pwa_event_log_streaming_v3_Create
    intent: Create an event log streaming config
    question: How do I start streaming my environment's event logs to a destination?
  - id: pwa_event_log_streaming_v3_Enable
    intent: Start streaming event logs to a destination
    question: How do I turn on event log streaming to a destination?
  - id: pwa_event_log_streaming_v3_Disable
    intent: Stop streaming event logs to a destination
    question: How do I stop event log streaming to a destination?
  phrasing_ops: 6
  slug: stytch-event-log-streaming-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Fraud API from Stytch — 6 operation(s) for fraud.
  name: Stytch Fraud API
  phrasing_intents:
  - id: api_fraud_v1_fraud_fingerprint_Lookup
    intent: Look up a device fingerprint by telemetry ID
    question: How do I find out what verdict a telemetry ID got from device fingerprinting?
  - id: api_fraud_v1_fraud_rules_Set
    intent: Set a fraud rule for a fingerprint
    question: How do I block a specific IP address from logging in?
  - id: api_fraud_v1_fraud_rules_List
    intent: List fraud rules
    question: Which IP ranges and countries have been blocked in my project?
  - id: api_fraud_v1_fraud_verdict_reasons_Override
    intent: Override a verdict reason
    question: How do I stop device fingerprinting from challenging users on virtual machines?
  - id: api_fraud_v1_fraud_verdict_reasons_List
    intent: List verdict reasons and overrides
    question: Which verdict reasons have overrides set?
  - id: api_fraud_v1_fraud_email_Risk
    intent: Check the risk of an email address
    question: Is a particular email address likely to be fraudulent?
  phrasing_ops: 6
  slug: stytch-fraud-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The IDP API from Stytch — 2 operation(s) for idp.
  name: Stytch IDP API
  phrasing_intents:
  - id: api_idp_v1_idp_oauth_AuthorizeStart
    intent: Start an OAuth consent screen for a connected app
    question: How do I show a user the scopes a connected app wants before authorizing it?
  - id: api_idp_v1_idp_oauth_Authorize
    intent: Complete an OAuth authorization
    question: How do I finish authorizing a connected app and get an authorization code?
  phrasing_ops: 2
  slug: stytch-idp-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Impersonation API from Stytch — 1 operation(s) for impersonation.
  name: Stytch Impersonation API
  phrasing_intents:
  - id: api_impersonation_v1_Authenticate
    intent: Authenticate an impersonation token
    question: How do I impersonate a user with an impersonation token?
  phrasing_ops: 1
  slug: stytch-impersonation-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Jwt Template API from Stytch — 1 operation(s) for jwt template.
  name: Stytch Jwt Template API
  phrasing_intents:
  - id: pwa_jwt_template_v3_Get
    intent: Get a project's JWT template
    question: What claims does a project's JWT template include?
  - id: pwa_jwt_template_v3_Set
    intent: Update a project's JWT template
    question: How do I change the claims a project's JWT template issues?
  phrasing_ops: 2
  slug: stytch-jwt-template-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The M2M API from Stytch — 3 operation(s) for m2m.
  name: Stytch M2M API
  phrasing_intents:
  - id: api_m2m_v1_m2m_clients_Get
    intent: Get an M2M client
    question: What scopes and status does a given machine-to-machine client have?
  - id: api_m2m_v1_m2m_clients_Update
    intent: Activate, deactivate or rename an M2M client
    question: How do I deactivate a machine-to-machine client so it can't get new tokens?
  - id: api_m2m_v1_m2m_clients_Delete
    intent: Delete an M2M client
    question: How do I permanently delete a machine-to-machine client?
  - id: api_m2m_v1_m2m_clients_Search
    intent: Search M2M clients
    question: Which machine-to-machine clients exist in my Stytch project?
  - id: api_m2m_v1_m2m_clients_Create
    intent: Create an M2M client
    question: How do I create a machine-to-machine client with its own scopes?
  phrasing_ops: 5
  slug: stytch-m2m-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Magic Links API from Stytch — 6 operation(s) for magic links.
  name: Stytch Magic Links API
  phrasing_intents:
  - id: api_magic_v1_Authenticate
    intent: Authenticate a user with a magic link
    question: How do I verify a magic link token and log a user in?
  - id: api_magic_v1_Create
    intent: Create an embeddable magic link
    question: Can I generate a magic link token that I embed in my app?
  - id: api_magic_v1_magic_links_email_Send
    intent: Send a magic link to an existing user's email
    question: How do I send a magic link to a user who already exists?
  - id: api_magic_v1_magic_links_email_LoginOrCreate
    intent: Send a login or signup magic link by email
    question: How do I send a magic link that signs up a new user or logs in an existing one?
  - id: api_magic_v1_magic_links_email_Invite
    intent: Invite a new user by email
    question: How do I invite a new user to my app by email?
  - id: api_magic_v1_magic_links_email_RevokeInvite
    intent: Revoke a pending user invite
    question: How do I cancel a pending invite sent by email?
  phrasing_ops: 6
  slug: stytch-magic-links-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Members API from Stytch — 6 operation(s) for members.
  name: Stytch Members API
  phrasing_intents:
  - id: api_organization_v1_organizations_members_oauth_providers_Google
    intent: Get a member's Google OAuth tokens
    question: How do I get the Google access and ID tokens saved for a member?
  - id: api_organization_v1_organizations_members_oauth_providers_Microsoft
    intent: Get a member's Microsoft OAuth tokens
    question: Where can I read the Microsoft access and ID tokens saved for a member?
  - id: api_organization_v1_organizations_members_oauth_providers_Slack
    intent: Get a member's Slack OAuth tokens
    question: How do I retrieve the Slack access and ID tokens for a member?
  - id: api_organization_v1_organizations_members_oauth_providers_Hubspot
    intent: Get a member's HubSpot OAuth tokens
    question: Can I read the HubSpot access and ID tokens saved for a member?
  - id: api_organization_v1_organizations_members_oauth_providers_Github
    intent: Get a member's GitHub access token
    question: How do I read the GitHub access token saved for a member?
  - id: api_organization_v1_organizations_members_connected_apps_Revoke
    intent: Revoke a connected app's access to a member
    question: How do I revoke a connected app's access to a member?
  phrasing_ops: 6
  slug: stytch-members-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Organization API from Stytch — 7 operation(s) for organization.
  name: Stytch Organization API
  phrasing_intents:
  - id: api_organization_v1_Create
    intent: Create a B2B organization
    question: How do I create a new organization for my B2B app?
  - id: api_organization_v1_Get
    intent: Get a B2B organization
    question: How do I look up an organization's details by its ID?
  - id: api_organization_v1_Update
    intent: Update a B2B organization
    question: How do I change the allowed email domains on an organization?
  - id: api_organization_v1_Delete
    intent: Delete a B2B organization
    question: What happens to members when I delete an organization?
  - id: api_organization_v1_Search
    intent: Search B2B organizations
    question: How do I find organizations by name?
  - id: api_organization_v1_Metrics
    intent: Get metrics for a B2B organization
    question: What metrics are available for an organization?
  - id: api_organization_v1_ConnectedApps
    intent: List connected apps for an organization
    question: Which connected apps have been installed by members of my organization?
  - id: api_organization_v1_GetConnectedApp
    intent: Get a connected app for an organization
    question: Which members have installed a particular connected app?
  phrasing_ops: 9
  slug: stytch-organization-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Organizations API from Stytch — 14 operation(s) for organizations.
  name: Stytch Organizations API
  phrasing_intents:
  - id: api_organization_v1_organizations_members_Update
    intent: Update a member's profile or MFA
    question: How do I change a member's name or email address?
  - id: api_organization_v1_organizations_members_Delete
    intent: Delete a member from an organization
    question: How do I remove a member from my organization?
  - id: api_organization_v1_organizations_members_Reactivate
    intent: Reactivate a deleted member
    question: How do I bring back a member I deleted by mistake?
  - id: api_organization_v1_organizations_members_DeleteMFAPhoneNumber
    intent: Remove a member's MFA phone number
    question: How do I remove a member's phone number from their MFA?
  - id: api_organization_v1_organizations_members_DeleteTOTP
    intent: Remove a member's TOTP MFA registration
    question: How do I remove a member's TOTP registration so they can set up a new one?
  - id: api_organization_v1_organizations_members_Search
    intent: Search members across organizations
    question: How do I find members across several organizations by email?
  - id: api_organization_v1_organizations_members_DeletePassword
    intent: Delete a member's organization password
    question: How do I remove a member's password so they must reset it at next login?
  - id: api_organization_v1_organizations_members_DangerouslyGet
    intent: Get a member by member ID across organizations
    question: How do I look up a member's record without knowing their organization?
  phrasing_ops: 15
  slug: stytch-organizations-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The OTP API from Stytch — 7 operation(s) for otp.
  name: Stytch OTP API
  phrasing_intents:
  - id: api_otp_v1_Authenticate
    intent: Authenticate a user with an OTP code
    question: How do I verify a one-time passcode a user typed in?
  - id: api_otp_v1_otp_sms_Send
    intent: Send an SMS one-time passcode
    question: How do I send a one-time passcode to a user's phone number?
  - id: api_otp_v1_otp_sms_LoginOrCreate
    intent: Send an SMS OTP and create the user if needed
    question: How do I send a phone number one-time passcode and create the user if they don't exist?
  - id: api_otp_v1_otp_whatsapp_Send
    intent: Send a WhatsApp one-time passcode to a number
    question: How do I send a one-time passcode to a WhatsApp number?
  - id: api_otp_v1_otp_whatsapp_LoginOrCreate
    intent: Send an OTP to a WhatsApp number and create a user
    question: Can I send a WhatsApp passcode to a phone number that isn't a user yet?
  - id: api_otp_v1_otp_email_Send
    intent: Send an email one-time passcode
    question: How do I send a one-time passcode to a user's email address?
  - id: api_otp_v1_otp_email_LoginOrCreate
    intent: Email a passcode, creating the user if new
    question: Can I email a login code to someone who may not have an account yet and have them signed up automatically?
  phrasing_ops: 7
  slug: stytch-otp-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Passwords API from Stytch — 4 operation(s) for passwords.
  name: Stytch Passwords API
  phrasing_intents:
  - id: api_password_v1_passwords_email_ResetStart
    intent: Start an email password reset
    question: How do I send a magic link so a user can reset their password by email?
  - id: api_password_v1_passwords_email_Reset
    intent: Complete a password reset with a magic link
    question: How do I set a new password after clicking the magic link in the reset email?
  - id: api_password_v1_passwords_existing_password_Reset
    intent: Reset a password using the existing one
    question: How do I change a user's password when I already know their current one?
  - id: api_password_v1_passwords_session_Reset
    intent: Reset a password using an existing session
    question: How do I reset a password for a user who is already signed in with a session?
  phrasing_ops: 4
  slug: stytch-passwords-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Project API from Stytch — 1 operation(s) for project.
  name: Stytch Project API
  phrasing_intents:
  - id: api_project_v1_Metrics
    intent: Get project authentication metrics
    question: How many magic links and OTPs has my project sent?
  phrasing_ops: 1
  slug: stytch-project-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Public Token API from Stytch — 2 operation(s) for public token.
  name: Stytch Public Token API
  phrasing_intents:
  - id: pwa_public_token_v3_Create
    intent: Create a public token for an environment
    question: How do I issue a new public token for my staging environment?
  - id: pwa_public_token_v3_GetAll
    intent: List public tokens for an environment
    question: Which public tokens are defined for my staging environment?
  - id: pwa_public_token_v3_Get
    intent: Get a public token
    question: What are the details of one public token?
  - id: pwa_public_token_v3_Delete
    intent: Delete a public token
    question: How do I revoke a public token from an environment?
  phrasing_ops: 4
  slug: stytch-public-token-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Rbac API from Stytch — 1 operation(s) for rbac.
  name: Stytch Rbac API
  phrasing_intents:
  - id: pwa_rbac_v3_Get
    intent: Get an environment's RBAC policy
    question: What roles and scopes does my Stytch environment currently allow?
  - id: pwa_rbac_v3_Set
    intent: Set an environment's RBAC policy
    question: How do I change who can manage an environment?
  phrasing_ops: 2
  slug: stytch-rbac-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Redirect Url API from Stytch — 2 operation(s) for redirect url.
  name: Stytch Redirect Url API
  phrasing_intents:
  - id: pwa_redirect_url_v3_Create
    intent: Create a redirect URL for an environment
    question: How do I add a redirect URL to a project environment?
  - id: pwa_redirect_url_v3_Get
    intent: Get a redirect URL for an environment
    question: How do I look up one redirect URL in a project environment?
  - id: pwa_redirect_url_v3_Update
    intent: Update a redirect URL's valid types
    question: Can I change which valid types a redirect URL accepts?
  - id: pwa_redirect_url_v3_Delete
    intent: Delete a redirect URL from an environment
    question: How do I remove a redirect URL from a project environment?
  - id: pwa_redirect_url_v3_GetAll
    intent: List all redirect URLs for an environment
    question: Which redirect URLs are configured for a project environment?
  phrasing_ops: 5
  slug: stytch-redirect-url-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Sdk API from Stytch — 2 operation(s) for sdk.
  name: Stytch Sdk API
  phrasing_intents:
  - id: pwa_sdk_v3_GetConsumerConfig
    intent: Get the B2C SDK config for an environment
    question: What are the B2C SDK settings for my Stytch project environment?
  - id: pwa_sdk_v3_SetConsumerConfig
    intent: Update the B2C SDK config for an environment
    question: How do I change the B2B SDK settings for an environment?
  - id: pwa_sdk_v3_GetB2BConfig
    intent: Get a B2B project's web SDK config
    question: What B2B web SDK configuration is my project using?
  - id: pwa_sdk_v3_SetB2BConfig
    intent: Update a B2B project's web SDK config
    question: How do I change the B2B web SDK configuration for an environment?
  phrasing_ops: 4
  slug: stytch-sdk-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Secret API from Stytch — 2 operation(s) for secret.
  name: Stytch Secret API
  phrasing_intents:
  - id: pwa_secret_v3_Create
    intent: Create a secret for an environment
    question: How do I add a new secret to an environment?
  - id: pwa_secret_v3_GetAll
    intent: List an environment's secrets
    question: Which API keys and secrets are stored in an environment?
  - id: pwa_secret_v3_Get
    intent: Get one secret
    question: How do I read a single secret's value?
  - id: pwa_secret_v3_Delete
    intent: Delete a secret
    question: How do I remove a secret from an environment?
  phrasing_ops: 4
  slug: stytch-secret-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The SSO API from Stytch — 12 operation(s) for sso.
  name: Stytch SSO API
  phrasing_intents:
  - id: api_sso_v1_GetConnections
    intent: List SSO connections for an organization
    question: Which SSO connections are configured for my organization?
  - id: api_sso_v1_DeleteConnection
    intent: Delete an SSO connection
    question: How do I remove an OIDC or SAML connection from an organization?
  - id: api_sso_v1_Authenticate
    intent: Authenticate a user with an SSO token
    question: How do I verify an SSO login token and create a session?
  - id: api_sso_v1_sso_oidc_CreateConnection
    intent: Add an OIDC identity provider connection
    question: How do I connect my organization to an OpenID Connect identity provider?
  - id: api_sso_v1_sso_oidc_UpdateConnection
    intent: Update an OIDC connection
    question: How do I change the issuer URL of an existing OIDC connection?
  - id: api_sso_v1_sso_saml_CreateConnection
    intent: Create a SAML connection
    question: How do I add a SAML connection to an organization?
  - id: api_sso_v1_sso_saml_UpdateConnection
    intent: Update a SAML connection
    question: How do I update the SSO URL and certificate of an existing SAML connection?
  - id: api_sso_v1_sso_saml_UpdateByURL
    intent: Update a SAML connection from an IdP metadata URL
    question: Can I load a SAML connection's settings from an IdP metadata URL?
  phrasing_ops: 12
  slug: stytch-sso-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The TOTP API from Stytch — 4 operation(s) for totp.
  name: Stytch TOTP API
  phrasing_intents:
  - id: api_totp_v1_Create
    intent: Register a user for TOTP
    question: How do I set up two-factor authentication with a QR code for a user?
  - id: api_totp_v1_Authenticate
    intent: Authenticate a TOTP code
    question: How do I verify a six-digit TOTP code a user typed in?
  - id: api_totp_v1_RecoveryCodes
    intent: Get a user's TOTP recovery codes
    question: What recovery codes did I generate for a user's TOTP?
  - id: api_totp_v1_Recover
    intent: Authenticate a TOTP recovery code
    question: Can I use a recovery code to log in if I lost my authenticator?
  phrasing_ops: 4
  slug: stytch-totp-api
- baseURL: https://management.stytch.com
  baseurl_source: contract
  description: The Trusted Token Profile API from Stytch — 4 operation(s) for trusted token profile.
  name: Stytch Trusted Token Profile API
  phrasing_intents:
  - id: pwa_trusted_token_profile_v3_Create
    intent: Create a trusted token profile
    question: How do I trust a JWT issuer for my environment?
  - id: pwa_trusted_token_profile_v3_GetAll
    intent: List trusted token profiles
    question: Which JWT audience and issuer profiles are trusted in my environment?
  - id: pwa_trusted_token_profile_v3_Get
    intent: Get a trusted token profile
    question: What audience and issuer does a specific trusted token profile use?
  - id: pwa_trusted_token_profile_v3_Update
    intent: Update a trusted token profile
    question: Can I change the audience or issuer of an existing trusted token profile?
  - id: pwa_trusted_token_profile_v3_Delete
    intent: Delete a trusted token profile
    question: How do I stop trusting a JWT issuer in my environment?
  - id: pwa_trusted_token_profile_v3_CreatePEMFile
    intent: Add a PEM file to a trusted token profile
    question: How do I add a public key to a JWT trust profile?
  - id: pwa_trusted_token_profile_v3_DeletePEMFile
    intent: Remove a PEM file from a trusted token profile
    question: How do I remove a public key from a JWT trust profile?
  - id: pwa_trusted_token_profile_v3_GetPEMFile
    intent: Get a PEM file from a trusted token profile
    question: Can I download one PEM file from a JWT trust profile?
  phrasing_ops: 8
  slug: stytch-trusted-token-profile-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The User API from Stytch — 15 operation(s) for user.
  name: Stytch User API
  phrasing_intents:
  - id: api_user_v1_Create
    intent: Create a user
    question: How do I add a new user to Stytch with an email or phone number?
  - id: api_user_v1_Get
    intent: Get a user
    question: What attributes and roles does a particular user have?
  - id: api_user_v1_Update
    intent: Update a user's attributes
    question: How do I change a user's name or roles?
  - id: api_user_v1_Delete
    intent: Delete a user
    question: How do I remove a user from Stytch entirely?
  - id: api_user_v1_Search
    intent: Search users
    question: How do I find users by email or phone number?
  - id: api_user_v1_ExchangePrimaryFactor
    intent: Exchange a user's primary factor
    question: How do I change a user's email to a phone number?
  - id: api_user_v1_DeleteEmail
    intent: Delete a user's email
    question: How do I remove an email from a user?
  - id: api_user_v1_DeletePhoneNumber
    intent: Delete a user's phone number
    question: How do I remove a phone number from a user?
  phrasing_ops: 17
  slug: stytch-user-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The WebAuthn API from Stytch — 6 operation(s) for webauthn.
  name: Stytch WebAuthn API
  phrasing_intents:
  - id: api_webauthn_v1_RegisterStart
    intent: Start a WebAuthn or Passkey registration
    question: How do I start registering a passkey for a user?
  - id: api_webauthn_v1_Register
    intent: Complete a WebAuthn or Passkey registration
    question: How do I finish registering a passkey after the browser creates it?
  - id: api_webauthn_v1_AuthenticateStart
    intent: Start a WebAuthn or Passkey sign-in
    question: How does a Passkey user sign in with WebAuthn?
  - id: api_webauthn_v1_Authenticate
    intent: Complete a WebAuthn or Passkey login
    question: How do I finish logging in with a passkey?
  - id: api_webauthn_v1_Update
    intent: Rename a WebAuthn or Passkey registration
    question: How do I rename a registered passkey?
  - id: api_webauthn_v1_ListCredentials
    intent: List a user's WebAuthn credentials
    question: Which passkeys or WebAuthn credentials are registered to a user?
  phrasing_ops: 6
  slug: stytch-webauthn-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The OAuth API from Stytch — 2 operation(s) for oauth.
  name: Stytch O Auth API
  phrasing_intents:
  - id: api_oauth_v1_Attach
    intent: Pre-associate an OAuth login with an existing user
    question: How do I attach an OAuth flow to a user who already has a Stytch account?
  - id: api_oauth_v1_Authenticate
    intent: Authenticate via an OAuth token
    question: How does a user finish the OAuth flow with a token and get a session?
  phrasing_ops: 2
  slug: stytch-oauth-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Password API from Stytch, for password.
  name: Stytch Password API
  phrasing_intents:
  - id: api_b2b_password_v1_StrengthCheck
    intent: Check a password's strength for a B2B user
    question: How strong is a password a B2B user wants to set?
  - id: api_b2b_password_v1_Migrate
    intent: Migrate an existing password hash into a B2B user
    question: How do I add a legacy password hash to a B2B user who has none yet?
  - id: api_b2b_password_v1_Authenticate
    intent: Authenticate a B2B user with email and password
    question: How do I sign in a B2B user with their email and password?
  - id: api_password_v1_Create
    intent: Create a new password user
    question: How do I create a new user with a password in my Stytch project?
  - id: api_password_v1_Authenticate
    intent: Log a user in with email and password
    question: How does a user sign in to my site with a password?
  - id: api_password_v1_StrengthCheck
    intent: Check a password's strength for a consumer user
    question: How strong is a password a consumer user wants to set?
  - id: api_password_v1_Migrate
    intent: Migrate an existing password hash to a Stytch email
    question: Can I let users move an existing password hash to my Stytch project?
  - id: pwa_password_v3_Get
    intent: Get the password strength config for an environment
    question: What password strength rules are set for my project's environment?
  phrasing_ops: 9
  slug: stytch-password-api
- baseURL: https://api.stytch.com
  baseurl_source: declared
  description: The Session API from Stytch, for session.
  name: Stytch Session API
  phrasing_intents:
  - id: api_b2b_session_v1_Get
    intent: List active B2B sessions for a member
    question: Which active sessions does a B2B member have right now?
  - id: api_b2b_session_v1_Authenticate
    intent: Authenticate a B2B session and extend its lifetime
    question: How do I extend a B2B session's lifetime by a set number of minutes?
  - id: api_b2b_session_v1_Revoke
    intent: Revoke a B2B session
    question: How do I immediately invalidate a B2B session token?
  - id: api_b2b_session_v1_Exchange
    intent: Exchange a session into another B2B organization
    question: How do I accept an organization invite by exchanging my current session?
  - id: api_b2b_session_v1_ExchangeAccessToken
    intent: Exchange a connected apps access token for a B2B session
    question: How do I turn a connected apps access token into a B2B session?
  - id: api_b2b_session_v1_Attest
    intent: Attest a trusted auth token to a B2B session
    question: How do I add a trusted identity provider token as an authentication factor on a B2B session?
  - id: api_b2b_session_v1_Migrate
    intent: Migrate a B2B session from an external OIDC endpoint
    question: How do I migrate a B2B session from my external OIDC endpoint?
  - id: api_b2b_session_v1_GetJWKS
    intent: Get the B2B session JWKS for a project
    question: Where do I get the JSON Web Key Set for validating B2B session JWTs?
  phrasing_ops: 15
  slug: stytch-session-api
arazzos:
- description: Create a B2B organization and email a magic link invite to a new member.
  name: Stytch B2B Create Organization and Invite Member
  slug: stytch-b2b-create-org-invite-member-workflow
- description: Authenticate a discovery magic link, list discovered organizations, then exchange into one.
  name: Stytch B2B Discovery Intermediate Session Exchange
  slug: stytch-b2b-discovery-intermediate-exchange-workflow
- description: Send a discovery magic link, authenticate it, and create an organization from the intermediate session.
  name: Stytch B2B Email Magic Link Discovery and Organization Create
  slug: stytch-b2b-email-magic-link-discovery-workflow
- description: Send a discovery email OTP, authenticate the code, then exchange into an organization.
  name: Stytch B2B Email OTP Discovery and Exchange
  slug: stytch-b2b-email-otp-discovery-workflow
- description: Send an email OTP to an organization member and authenticate the code.
  name: Stytch B2B Email OTP Login
  slug: stytch-b2b-email-otp-login-workflow
- description: Send an organization-scoped email magic link and authenticate the clicked token.
  name: Stytch B2B Organization Magic Link Login
  slug: stytch-b2b-magic-link-org-login-workflow
- description: Create a B2B organization, add a member to it, and read the member back.
  name: Stytch B2B Create Organization and Member
  slug: stytch-b2b-org-create-member-workflow
- description: Authenticate a member's organization password, then validate the resulting session.
  name: Stytch B2B Password Authenticate and Session
  slug: stytch-b2b-password-auth-session-workflow
- description: Read a member's MFA recovery codes, then rotate them to a fresh set.
  name: Stytch B2B Recovery Codes Get and Rotate
  slug: stytch-b2b-recovery-codes-rotate-workflow
- description: Send an SMS OTP to a member and authenticate the code to complete MFA.
  name: Stytch B2B SMS OTP Multi-Factor Authentication
  slug: stytch-b2b-sms-otp-mfa-workflow
- description: Register a TOTP authenticator for a member and authenticate the first code.
  name: Stytch B2B TOTP Authenticator Enrollment
  slug: stytch-b2b-totp-enrollment-workflow
- description: Create a Stytch user, send them an email magic link, and authenticate the resulting token.
  name: Stytch Create User and Send Email Magic Link
  slug: stytch-create-user-magic-link-workflow
- description: Start a crypto wallet challenge and authenticate the signed message.
  name: Stytch Crypto Wallet Authentication
  slug: stytch-crypto-wallet-auth-workflow
- description: Send an email one-time passcode, authenticate the code, and read the session.
  name: Stytch Email One-Time Passcode Login
  slug: stytch-email-otp-login-workflow
- description: Send a login-or-create email magic link and authenticate the clicked token.
  name: Stytch Magic Link Login or Create
  slug: stytch-magic-link-login-or-create-workflow
- description: Authenticate an OAuth token returned from a provider redirect and read the session.
  name: Stytch OAuth Authenticate and Session
  slug: stytch-oauth-authenticate-session-workflow
- description: Start an email password reset, complete it with the token, and read the new session.
  name: Stytch Password Reset by Email
  slug: stytch-password-reset-email-workflow
- description: Create a password-based user, authenticate the credentials, and read the resulting session.
  name: Stytch Password Signup to Session
  slug: stytch-password-signup-session-workflow
- description: List a user's connected apps and revoke the first authorized app's access.
  name: Stytch Revoke a User's Connected App
  slug: stytch-revoke-connected-app-workflow
- description: Validate a session token, read the user's active sessions, then revoke the session.
  name: Stytch Session Authenticate and Revoke
  slug: stytch-session-authenticate-revoke-workflow
- description: Send an SMS one-time passcode and authenticate the code the user enters.
  name: Stytch SMS One-Time Passcode Login
  slug: stytch-sms-otp-login-workflow
- description: Create a user, register a TOTP authenticator, and authenticate the first code.
  name: Stytch TOTP Authenticator Enrollment
  slug: stytch-totp-enrollment-workflow
- description: Create a user, find them again by email search, then delete the matched user.
  name: Stytch User Create, Search, and Delete
  slug: stytch-user-create-search-delete-workflow
- description: Send a WhatsApp one-time passcode and authenticate the code the user enters.
  name: Stytch WhatsApp One-Time Passcode Login
  slug: stytch-whatsapp-otp-login-workflow
artifact_total: 1374
asyncapis:
- description: ''
  name: Stytch Webhooks
  slug: stytch-webhooks
collections:
- collection_type: postman
  name: Stytch B2B Authentication API
  slug: postman-stytch-b2b
- collection_type: postman
  name: Stytch Consumer Authentication API
  slug: postman-stytch-consumer
- collection_type: postman
  name: Stytch Management API
  slug: postman-stytch-management
- collection_type: open
  name: Stytch B2B Authentication Application API
  slug: open-stytch-application-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B IDP API
  slug: open-stytch-b2b-idp-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B Impersonation API
  slug: open-stytch-b2b-impersonation-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B Magic Links API
  slug: open-stytch-b2b-magic-links-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B OAuth API
  slug: open-stytch-b2b-oauth-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B OTP API
  slug: open-stytch-b2b-otp-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B Passwords API
  slug: open-stytch-b2b-passwords-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B RBAC API
  slug: open-stytch-b2b-rbac-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B Recovery Codes API
  slug: open-stytch-b2b-recovery-codes-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B SCIM API
  slug: open-stytch-b2b-scim-api
- collection_type: open
  name: Stytch B2B Authentication Application B2B TOTP API
  slug: open-stytch-b2b-totp-api
- collection_type: open
  name: Stytch B2B Authentication API
  slug: open-stytch-b2b
- collection_type: open
  name: Stytch B2B Authentication Application Clients API
  slug: open-stytch-clients-api
- collection_type: open
  name: Stytch B2B Authentication Application Connected Apps API
  slug: open-stytch-connected-apps-api
- collection_type: open
  name: Stytch B2B Authentication Application Consumer RBAC API
  slug: open-stytch-consumer-rbac-api
- collection_type: open
  name: Stytch Consumer Authentication API
  slug: open-stytch-consumer
- collection_type: open
  name: Stytch B2B Authentication Application Country Code Allowlist API
  slug: open-stytch-country-code-allowlist-api
- collection_type: open
  name: Stytch B2B Authentication Application Crypto Wallet API
  slug: open-stytch-crypto-wallet-api
- collection_type: open
  name: Stytch B2B Authentication Application Debug API
  slug: open-stytch-debug-api
- collection_type: open
  name: Stytch B2B Authentication Application Discovery API
  slug: open-stytch-discovery-api
- collection_type: open
  name: Stytch B2B Authentication Application Email API
  slug: open-stytch-email-api
- collection_type: open
  name: Stytch B2B Authentication Application Email Template API
  slug: open-stytch-email-template-api
- collection_type: open
  name: Stytch B2B Authentication Application Environment API
  slug: open-stytch-environment-api
- collection_type: open
  name: Stytch B2B Authentication Application Event Log Streaming API
  slug: open-stytch-event-log-streaming-api
- collection_type: open
  name: Stytch B2B Authentication Application Fraud API
  slug: open-stytch-fraud-api
- collection_type: open
  name: Stytch B2B Authentication Application IDP API
  slug: open-stytch-idp-api
- collection_type: open
  name: Stytch B2B Authentication Application Impersonation API
  slug: open-stytch-impersonation-api
- collection_type: open
  name: Stytch B2B Authentication Application Jwt Template API
  slug: open-stytch-jwt-template-api
- collection_type: open
  name: Stytch B2B Authentication Application M2M API
  slug: open-stytch-m2m-api
- collection_type: open
  name: Stytch B2B Authentication Application Magic Links API
  slug: open-stytch-magic-links-api
- collection_type: open
  name: Stytch Management API
  slug: open-stytch-management
- collection_type: open
  name: Stytch B2B Authentication Application Members API
  slug: open-stytch-members-api
- collection_type: open
  name: Stytch B2B Authentication Application OAuth API
  slug: open-stytch-oauth-api
- collection_type: open
  name: Stytch B2B Authentication Application Organization API
  slug: open-stytch-organization-api
- collection_type: open
  name: Stytch B2B Authentication Application Organizations API
  slug: open-stytch-organizations-api
- collection_type: open
  name: Stytch B2B Authentication Application OTP API
  slug: open-stytch-otp-api
- collection_type: open
  name: Stytch B2B Authentication Application Password API
  slug: open-stytch-password-api
- collection_type: open
  name: Stytch B2B Authentication Application Passwords API
  slug: open-stytch-passwords-api
- collection_type: open
  name: Stytch B2B Authentication Application Project API
  slug: open-stytch-project-api
- collection_type: open
  name: Stytch B2B Authentication Application Public Token API
  slug: open-stytch-public-token-api
- collection_type: open
  name: Stytch B2B Authentication Application Rbac API
  slug: open-stytch-rbac-api
- collection_type: open
  name: Stytch B2B Authentication Application Redirect Url API
  slug: open-stytch-redirect-url-api
- collection_type: open
  name: Stytch B2B Authentication Application Sdk API
  slug: open-stytch-sdk-api
- collection_type: open
  name: Stytch B2B Authentication Application Secret API
  slug: open-stytch-secret-api
- collection_type: open
  name: Stytch B2B Authentication Application Session API
  slug: open-stytch-session-api
- collection_type: open
  name: Stytch B2B Authentication Application SSO API
  slug: open-stytch-sso-api
- collection_type: open
  name: Stytch B2B Authentication Application TOTP API
  slug: open-stytch-totp-api
- collection_type: open
  name: Stytch B2B Authentication Application Trusted Token Profile API
  slug: open-stytch-trusted-token-profile-api
- collection_type: open
  name: Stytch B2B Authentication Application User API
  slug: open-stytch-user-api
- collection_type: open
  name: Stytch B2B Authentication Application WebAuthn API
  slug: open-stytch-webauthn-api
common:
- group: design
  href: https://artifacts.apis.io/stytch/asyncapi/stytch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stytch-webhooks.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stytch.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stytch.com/legal/privacy-policy
- group: design
  href: https://artifacts.apis.io/stytch/rules/stytch-rules.yml
  title: ''
  type: Spectral
  url: rules/stytch-rules.yml
- group: design
  href: https://artifacts.apis.io/stytch/rules/stytch-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/stytch-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/stytch/json-ld/stytch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stytch-context.jsonld
- group: agent
  href: https://artifacts.apis.io/stytch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stytch/data-model/stytch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stytch-data-model.yml
- group: operate
  href: https://artifacts.apis.io/stytch/changelog/stytch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stytch-changelog.yml
- group: start
  href: https://artifacts.apis.io/stytch/sandbox/stytch-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stytch-sandbox.yml
- group: design
  href: https://artifacts.apis.io/stytch/errors/stytch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stytch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stytch/conformance/stytch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stytch-conformance.yml
- group: other
  href: https://artifacts.apis.io/stytch/overlays/stytch-application-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stytch-application-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/stytch/llms/stytch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stytch-llms.txt
- group: other
  href: https://artifacts.apis.io/stytch/hosts/stytch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stytch-hosts.yml
- group: build
  href: https://artifacts.apis.io/stytch/integrations/stytch-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/stytch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stytch/vendors/stytch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stytch-vendors.yml
- group: build
  href: https://artifacts.apis.io/stytch/packages/stytch-packages.yml
  title: ''
  type: Packages
  url: packages/stytch-packages.yml
- group: start
  title: ''
  type: Login
  url: https://stytch.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://stytch.com/docs/resources/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://stytch.com/blog/onboarding-the-next-web3-wave-with-crossmint-stytch/
- group: other
  href: https://artifacts.apis.io/stytch/vendor-facets/stytch-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/stytch-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/stytch/capabilities/stytch-capability-edges.yml
  title: Stytch Business Capability Map
  type: CapabilityMap
  url: capabilities/stytch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stytch/agentic-access/stytch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stytch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stytch/security/stytch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stytch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stytch/authentication/stytch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stytch-authentication.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-create-org-invite-member-workflow.yml
  title: Stytch B2B Create Organization and Invite Member
  type: Arazzo
  url: arazzo/stytch-b2b-create-org-invite-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-discovery-intermediate-exchange-workflow.yml
  title: Stytch B2B Discovery Intermediate Session Exchange
  type: Arazzo
  url: arazzo/stytch-b2b-discovery-intermediate-exchange-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-email-magic-link-discovery-workflow.yml
  title: Stytch B2B Email Magic Link Discovery and Organization Create
  type: Arazzo
  url: arazzo/stytch-b2b-email-magic-link-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-email-otp-discovery-workflow.yml
  title: Stytch B2B Email OTP Discovery and Exchange
  type: Arazzo
  url: arazzo/stytch-b2b-email-otp-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-email-otp-login-workflow.yml
  title: Stytch B2B Email OTP Login
  type: Arazzo
  url: arazzo/stytch-b2b-email-otp-login-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-magic-link-org-login-workflow.yml
  title: Stytch B2B Organization Magic Link Login
  type: Arazzo
  url: arazzo/stytch-b2b-magic-link-org-login-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-org-create-member-workflow.yml
  title: Stytch B2B Create Organization and Member
  type: Arazzo
  url: arazzo/stytch-b2b-org-create-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-password-auth-session-workflow.yml
  title: Stytch B2B Password Authenticate and Session
  type: Arazzo
  url: arazzo/stytch-b2b-password-auth-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-recovery-codes-rotate-workflow.yml
  title: Stytch B2B Recovery Codes Get and Rotate
  type: Arazzo
  url: arazzo/stytch-b2b-recovery-codes-rotate-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-sms-otp-mfa-workflow.yml
  title: Stytch B2B SMS OTP Multi-Factor Authentication
  type: Arazzo
  url: arazzo/stytch-b2b-sms-otp-mfa-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-b2b-totp-enrollment-workflow.yml
  title: Stytch B2B TOTP Authenticator Enrollment
  type: Arazzo
  url: arazzo/stytch-b2b-totp-enrollment-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-create-user-magic-link-workflow.yml
  title: Stytch Create User and Send Email Magic Link
  type: Arazzo
  url: arazzo/stytch-create-user-magic-link-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-crypto-wallet-auth-workflow.yml
  title: Stytch Crypto Wallet Authentication
  type: Arazzo
  url: arazzo/stytch-crypto-wallet-auth-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-email-otp-login-workflow.yml
  title: Stytch Email One-Time Passcode Login
  type: Arazzo
  url: arazzo/stytch-email-otp-login-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-magic-link-login-or-create-workflow.yml
  title: Stytch Magic Link Login or Create
  type: Arazzo
  url: arazzo/stytch-magic-link-login-or-create-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-oauth-authenticate-session-workflow.yml
  title: Stytch OAuth Authenticate and Session
  type: Arazzo
  url: arazzo/stytch-oauth-authenticate-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-password-reset-email-workflow.yml
  title: Stytch Password Reset by Email
  type: Arazzo
  url: arazzo/stytch-password-reset-email-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-password-signup-session-workflow.yml
  title: Stytch Password Signup to Session
  type: Arazzo
  url: arazzo/stytch-password-signup-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-revoke-connected-app-workflow.yml
  title: Stytch Revoke a User's Connected App
  type: Arazzo
  url: arazzo/stytch-revoke-connected-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-session-authenticate-revoke-workflow.yml
  title: Stytch Session Authenticate and Revoke
  type: Arazzo
  url: arazzo/stytch-session-authenticate-revoke-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-sms-otp-login-workflow.yml
  title: Stytch SMS One-Time Passcode Login
  type: Arazzo
  url: arazzo/stytch-sms-otp-login-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-totp-enrollment-workflow.yml
  title: Stytch TOTP Authenticator Enrollment
  type: Arazzo
  url: arazzo/stytch-totp-enrollment-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-user-create-search-delete-workflow.yml
  title: Stytch User Create, Search, and Delete
  type: Arazzo
  url: arazzo/stytch-user-create-search-delete-workflow.yml
- group: design
  href: https://artifacts.apis.io/stytch/arazzo/stytch-whatsapp-otp-login-workflow.yml
  title: Stytch WhatsApp One-Time Passcode Login
  type: Arazzo
  url: arazzo/stytch-whatsapp-otp-login-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://stytch.com
- group: docs
  title: ''
  type: Documentation
  url: https://stytch.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://stytch.com/docs/api
- group: start
  title: ''
  type: Signup
  url: https://app.stytch.com/register
- group: start
  title: ''
  type: Portal
  url: https://app.stytch.com
- group: auth
  title: ''
  type: Authentication
  url: https://stytch.com/docs/guides/authentication
- group: other
  title: ''
  type: Sessions
  url: https://stytch.com/docs/guides/sessions
- group: other
  title: ''
  type: ConnectedApps
  url: https://stytch.com/docs/guides/connected-apps/overview
- group: agent
  href: https://artifacts.apis.io/stytch/mcp/stytch-workspace-mcp.yml
  title: Stytch MCP Server
  type: MCPServer
  url: mcp/stytch-workspace-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stytch/mcp/stytch-mcp.yml
  title: Stytch Docs MCP Server
  type: MCPServer
  url: mcp/stytch-mcp.yml
- group: agent
  title: Example consumer MCP server (open source)
  type: MCPServer
  url: https://github.com/stytchauth/mcp-stytch-consumer-todo-list
- group: other
  title: ''
  type: AIAgentDetection
  url: https://github.com/stytchauth/is-agent
- group: build
  title: ''
  type: SDKs
  url: https://stytch.com/docs/sdks
- group: commercial
  title: ''
  type: Pricing
  url: https://stytch.com/pricing
- group: design
  title: ''
  type: Webhooks
  url: https://stytch.com/docs/guides/webhooks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stytchauth
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/stytch/stytch-public-workspace/overview
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stytch
- group: build
  title: ''
  type: Node.js SDK
  url: https://github.com/stytchauth/stytch-node
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/stytchauth/stytch-python
- group: build
  title: ''
  type: Java SDK
  url: https://github.com/stytchauth/stytch-java
- group: build
  title: ''
  type: Go SDK
  url: https://github.com/stytchauth/stytch-go
- group: build
  title: ''
  type: Ruby SDK
  url: https://github.com/stytchauth/stytch-ruby
- group: build
  title: ''
  type: PHP SDK
  url: https://github.com/stytchauth/stytch-php
- group: build
  title: ''
  type: .NET SDK
  url: https://github.com/stytchauth/stytch-dotnet
- group: build
  title: ''
  type: Rust SDK
  url: https://github.com/stytchauth/stytch-rust
- group: build
  title: ''
  type: iOS SDK
  url: https://github.com/stytchauth/stytch-ios
- group: build
  title: ''
  type: Android SDK
  url: https://github.com/stytchauth/stytch-android
- group: build
  title: ''
  type: Browser SDK
  url: https://github.com/stytchauth/stytch-browser
- group: build
  title: ''
  type: Mobile SDK
  url: https://github.com/stytchauth/stytch-mobile
- group: build
  title: ''
  type: CLI
  url: https://github.com/stytchauth/stytch-cli
- group: other
  title: ''
  type: TerraformProvider
  url: https://github.com/stytchauth/terraform-provider-stytch
- group: build
  title: ''
  type: ManagementSDK
  url: https://github.com/stytchauth/stytch-management-node
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stytch.com
- group: company
  title: ''
  type: Blog
  url: https://stytch.com/blog
- group: design
  href: https://artifacts.apis.io/stytch/rules/stytch-rules.yml
  title: ''
  type: SpectralRules
  url: rules/stytch-rules.yml
- group: design
  href: https://artifacts.apis.io/stytch/vocabulary/stytch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stytch-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/stytch/json-schema/stytch-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stytch-user-schema.json
- group: docs
  href: https://artifacts.apis.io/stytch/json-schema/stytch-organization-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stytch-organization-schema.json
- group: docs
  href: https://artifacts.apis.io/stytch/json-schema/stytch-member-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stytch-member-schema.json
- group: docs
  href: https://artifacts.apis.io/stytch/json-schema/stytch-connected-app-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stytch-connected-app-schema.json
- group: docs
  href: https://artifacts.apis.io/stytch/json-schema/stytch-m2m-client-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stytch-m2m-client-schema.json
- group: design
  href: https://artifacts.apis.io/stytch/json-structure/stytch-session-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/stytch-session-structure.json
- group: design
  href: https://artifacts.apis.io/stytch/json-structure/stytch-connected-app-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/stytch-connected-app-structure.json
- group: design
  href: https://artifacts.apis.io/stytch/json-ld/stytch-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/stytch-context.jsonld
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-send-magic-link-example.json
  title: ''
  type: Examples
  url: examples/stytch-send-magic-link-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-create-organization-example.json
  title: ''
  type: Examples
  url: examples/stytch-create-organization-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-consumer-magic-links-login-or-create-example.json
  title: ''
  type: Examples
  url: examples/stytch-consumer-magic-links-login-or-create-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-consumer-otps-sms-send-example.json
  title: ''
  type: Examples
  url: examples/stytch-consumer-otps-sms-send-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-consumer-oauth-authenticate-example.json
  title: ''
  type: Examples
  url: examples/stytch-consumer-oauth-authenticate-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-consumer-sessions-authenticate-example.json
  title: ''
  type: Examples
  url: examples/stytch-consumer-sessions-authenticate-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-consumer-webauthn-register-start-example.json
  title: ''
  type: Examples
  url: examples/stytch-consumer-webauthn-register-start-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-consumer-connected-apps-create-example.json
  title: ''
  type: Examples
  url: examples/stytch-consumer-connected-apps-create-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-consumer-fingerprint-lookup-example.json
  title: ''
  type: Examples
  url: examples/stytch-consumer-fingerprint-lookup-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-consumer-users-create-example.json
  title: ''
  type: Examples
  url: examples/stytch-consumer-users-create-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-b2b-organizations-create-example.json
  title: ''
  type: Examples
  url: examples/stytch-b2b-organizations-create-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-b2b-members-create-example.json
  title: ''
  type: Examples
  url: examples/stytch-b2b-members-create-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-b2b-sso-saml-create-connection-example.json
  title: ''
  type: Examples
  url: examples/stytch-b2b-sso-saml-create-connection-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-b2b-discovery-organizations-example.json
  title: ''
  type: Examples
  url: examples/stytch-b2b-discovery-organizations-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-b2b-magic-links-email-login-or-signup-example.json
  title: ''
  type: Examples
  url: examples/stytch-b2b-magic-links-email-login-or-signup-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-b2b-sessions-authenticate-example.json
  title: ''
  type: Examples
  url: examples/stytch-b2b-sessions-authenticate-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-b2b-rbac-policy-get-example.json
  title: ''
  type: Examples
  url: examples/stytch-b2b-rbac-policy-get-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-management-create-project-example.json
  title: ''
  type: Examples
  url: examples/stytch-management-create-project-example.json
- group: build
  href: https://artifacts.apis.io/stytch/examples/stytch-management-create-redirect-url-example.json
  title: ''
  type: Examples
  url: examples/stytch-management-create-redirect-url-example.json
- group: commercial
  href: https://artifacts.apis.io/stytch/plans/stytch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stytch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stytch/rate-limits/stytch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stytch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stytch/finops/stytch-finops.yml
  title: ''
  type: FinOps
  url: finops/stytch-finops.yml
created: '2024-11-15'
description: Stytch is an authentication and identity infrastructure provider. Its Consumer and B2B APIs cover passwordless authentication (Magic Links, OTP, OAuth, WebAuthn / Passkeys, TOTP), enterprise SSO (SAML / OIDC) and SCIM, sessions, M2M client-credentials tokens, and Device Fingerprinting / fraud defense. Connected Apps lets a Stytch-secured product act as an OAuth 2.0 / OIDC Authorization Server for third-party integrations, desktop apps, AI agents, and MCP servers — a posture Stytch describes as "agent-ready". A separate Management API plus a Terraform provider handle workspace configuration as code.
examples:
- key_count: 6
  name: Stytch Api B2B Idp V1 B2B Idp Oauth Authorize Example
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorize-example
- key_count: 6
  name: Stytch Api B2B Idp V1 B2B Idp Oauth Authorizestart Example
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorizestart-example
- key_count: 6
  name: Stytch Api B2B Impersonation V1 Authenticate Example
  slug: stytch-api-b2b-impersonation-v1-authenticate-example
- key_count: 6
  name: Stytch Api B2B Magic V1 Authenticate Example
  slug: stytch-api-b2b-magic-v1-authenticate-example
- key_count: 6
  name: Stytch Api B2B Magic V1 B2B Magic Links Discovery Authenticate Example
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-discovery-authenticate-example
- key_count: 6
  name: Stytch Api B2B Magic V1 B2B Magic Links Email Discovery Send Example
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-discovery-send-example
- key_count: 6
  name: Stytch Api B2B Magic V1 B2B Magic Links Email Invite Example
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-invite-example
- key_count: 6
  name: Stytch Api B2B Magic V1 B2B Magic Links Email Loginorsignup Example
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-loginorsignup-example
- key_count: 6
  name: Stytch Api B2B Oauth V1 Authenticate Example
  slug: stytch-api-b2b-oauth-v1-authenticate-example
- key_count: 6
  name: Stytch Api B2B Oauth V1 B2B Oauth Discovery Authenticate Example
  slug: stytch-api-b2b-oauth-v1-b2b-oauth-discovery-authenticate-example
- key_count: 6
  name: Stytch Api B2B Otp V1 B2B Otp Email Authenticate Example
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-authenticate-example
- key_count: 6
  name: Stytch Api B2B Otp V1 B2B Otp Email Discovery Authenticate Example
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-authenticate-example
- key_count: 6
  name: Stytch Api B2B Otp V1 B2B Otp Email Discovery Send Example
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-send-example
- key_count: 6
  name: Stytch Api B2B Otp V1 B2B Otp Email Loginorsignup Example
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-loginorsignup-example
- key_count: 6
  name: Stytch Api B2B Otp V1 B2B Otp Sms Authenticate Example
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-authenticate-example
- key_count: 6
  name: Stytch Api B2B Otp V1 B2B Otp Sms Send Example
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-send-example
- key_count: 6
  name: Stytch Api B2B Password V1 Authenticate Example
  slug: stytch-api-b2b-password-v1-authenticate-example
- key_count: 6
  name: Stytch Api B2B Password V1 B2B Passwords Discovery Authenticate Example
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-authenticate-example
- key_count: 6
  name: Stytch Api B2B Password V1 B2B Passwords Discovery Email Reset Example
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-email-reset-example
- key_count: 6
  name: Stytch Api B2B Password V1 B2B Passwords Discovery Email Resetstart Example
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-email-resetstart-example
- key_count: 6
  name: Stytch Api B2B Password V1 B2B Passwords Email Requirereset Example
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-requirereset-example
- key_count: 6
  name: Stytch Api B2B Password V1 B2B Passwords Email Reset Example
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-reset-example
- key_count: 6
  name: Stytch Api B2B Password V1 B2B Passwords Email Resetstart Example
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-resetstart-example
- key_count: 6
  name: Stytch Api B2B Password V1 B2B Passwords Existing Password Reset Example
  slug: stytch-api-b2b-password-v1-b2b-passwords-existing-password-reset-example
- key_count: 6
  name: Stytch Api B2B Password V1 B2B Passwords Session Reset Example
  slug: stytch-api-b2b-password-v1-b2b-passwords-session-reset-example
- key_count: 6
  name: Stytch Api B2B Password V1 Migrate Example
  slug: stytch-api-b2b-password-v1-migrate-example
- key_count: 6
  name: Stytch Api B2B Password V1 Strengthcheck Example
  slug: stytch-api-b2b-password-v1-strengthcheck-example
- key_count: 6
  name: Stytch Api B2B Rbac V1 B2B Rbac Organizations Getorgpolicy Example
  slug: stytch-api-b2b-rbac-v1-b2b-rbac-organizations-getorgpolicy-example
- key_count: 6
  name: Stytch Api B2B Rbac V1 B2B Rbac Organizations Setorgpolicy Example
  slug: stytch-api-b2b-rbac-v1-b2b-rbac-organizations-setorgpolicy-example
- key_count: 6
  name: Stytch Api B2B Rbac V1 Policy Example
  slug: stytch-api-b2b-rbac-v1-policy-example
- key_count: 6
  name: Stytch Api B2B Recovery Codes V1 Get Example
  slug: stytch-api-b2b-recovery-codes-v1-get-example
- key_count: 6
  name: Stytch Api B2B Recovery Codes V1 Recover Example
  slug: stytch-api-b2b-recovery-codes-v1-recover-example
- key_count: 6
  name: Stytch Api B2B Recovery Codes V1 Rotate Example
  slug: stytch-api-b2b-recovery-codes-v1-rotate-example
- key_count: 6
  name: Stytch Api B2B Scim V1 B2B Scim Connection Create Example
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-create-example
- key_count: 6
  name: Stytch Api B2B Scim V1 B2B Scim Connection Delete Example
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-delete-example
- key_count: 6
  name: Stytch Api B2B Scim V1 B2B Scim Connection Get Example
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-get-example
- key_count: 6
  name: Stytch Api B2B Scim V1 B2B Scim Connection Getgroups Example
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-getgroups-example
- key_count: 6
  name: Stytch Api B2B Scim V1 B2B Scim Connection Rotatecancel Example
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatecancel-example
- key_count: 6
  name: Stytch Api B2B Scim V1 B2B Scim Connection Rotatecomplete Example
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatecomplete-example
- key_count: 6
  name: Stytch Api B2B Scim V1 B2B Scim Connection Rotatestart Example
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatestart-example
- key_count: 6
  name: Stytch Api B2B Scim V1 B2B Scim Connection Update Example
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-update-example
- key_count: 6
  name: Stytch Api B2B Session V1 Attest Example
  slug: stytch-api-b2b-session-v1-attest-example
- key_count: 6
  name: Stytch Api B2B Session V1 Authenticate Example
  slug: stytch-api-b2b-session-v1-authenticate-example
- key_count: 6
  name: Stytch Api B2B Session V1 Exchange Example
  slug: stytch-api-b2b-session-v1-exchange-example
- key_count: 6
  name: Stytch Api B2B Session V1 Exchangeaccesstoken Example
  slug: stytch-api-b2b-session-v1-exchangeaccesstoken-example
- key_count: 6
  name: Stytch Api B2B Session V1 Get Example
  slug: stytch-api-b2b-session-v1-get-example
- key_count: 6
  name: Stytch Api B2B Session V1 Getjwks Example
  slug: stytch-api-b2b-session-v1-getjwks-example
- key_count: 6
  name: Stytch Api B2B Session V1 Migrate Example
  slug: stytch-api-b2b-session-v1-migrate-example
- key_count: 6
  name: Stytch Api B2B Session V1 Revoke Example
  slug: stytch-api-b2b-session-v1-revoke-example
- key_count: 6
  name: Stytch Api B2B Totp V1 Authenticate Example
  slug: stytch-api-b2b-totp-v1-authenticate-example
- key_count: 6
  name: Stytch Api B2B Totp V1 Create Example
  slug: stytch-api-b2b-totp-v1-create-example
- key_count: 6
  name: Stytch Api B2B Totp V1 Migrate Example
  slug: stytch-api-b2b-totp-v1-migrate-example
- key_count: 6
  name: Stytch Api Connectedapps V1 Connected Apps Clients Create Example
  slug: stytch-api-connectedapps-v1-connected-apps-clients-create-example
- key_count: 6
  name: Stytch Api Connectedapps V1 Connected Apps Clients Delete Example
  slug: stytch-api-connectedapps-v1-connected-apps-clients-delete-example
- key_count: 6
  name: Stytch Api Connectedapps V1 Connected Apps Clients Get Example
  slug: stytch-api-connectedapps-v1-connected-apps-clients-get-example
- key_count: 6
  name: Stytch Api Connectedapps V1 Connected Apps Clients Search Example
  slug: stytch-api-connectedapps-v1-connected-apps-clients-search-example
- key_count: 6
  name: Stytch Api Connectedapps V1 Connected Apps Clients Secrets Rotate Example
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotate-example
- key_count: 6
  name: Stytch Api Connectedapps V1 Connected Apps Clients Secrets Rotateca Example
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotateca-example
- key_count: 6
  name: Stytch Api Connectedapps V1 Connected Apps Clients Secrets Rotatest Example
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotatest-example
- key_count: 6
  name: Stytch Api Connectedapps V1 Connected Apps Clients Update Example
  slug: stytch-api-connectedapps-v1-connected-apps-clients-update-example
- key_count: 6
  name: Stytch Api Consumer Rbac V1 Policy Example
  slug: stytch-api-consumer-rbac-v1-policy-example
- key_count: 6
  name: Stytch Api Crypto Wallet V1 Authenticate Example
  slug: stytch-api-crypto-wallet-v1-authenticate-example
- key_count: 6
  name: Stytch Api Crypto Wallet V1 Authenticatestart Example
  slug: stytch-api-crypto-wallet-v1-authenticatestart-example
- key_count: 6
  name: Stytch Api Debug V1 Whoami Example
  slug: stytch-api-debug-v1-whoami-example
- key_count: 6
  name: Stytch Api Discovery V1 Discovery Intermediate Sessions Exchange Example
  slug: stytch-api-discovery-v1-discovery-intermediate-sessions-exchange-example
- key_count: 6
  name: Stytch Api Discovery V1 Discovery Organizations Create Example
  slug: stytch-api-discovery-v1-discovery-organizations-create-example
- key_count: 6
  name: Stytch Api Discovery V1 Discovery Organizations List Example
  slug: stytch-api-discovery-v1-discovery-organizations-list-example
- key_count: 6
  name: Stytch Api Fraud V1 Fraud Email Risk Example
  slug: stytch-api-fraud-v1-fraud-email-risk-example
- key_count: 6
  name: Stytch Api Fraud V1 Fraud Fingerprint Lookup Example
  slug: stytch-api-fraud-v1-fraud-fingerprint-lookup-example
- key_count: 6
  name: Stytch Api Fraud V1 Fraud Rules List Example
  slug: stytch-api-fraud-v1-fraud-rules-list-example
- key_count: 6
  name: Stytch Api Fraud V1 Fraud Rules Set Example
  slug: stytch-api-fraud-v1-fraud-rules-set-example
- key_count: 6
  name: Stytch Api Fraud V1 Fraud Verdict Reasons List Example
  slug: stytch-api-fraud-v1-fraud-verdict-reasons-list-example
- key_count: 6
  name: Stytch Api Fraud V1 Fraud Verdict Reasons Override Example
  slug: stytch-api-fraud-v1-fraud-verdict-reasons-override-example
- key_count: 6
  name: Stytch Api Idp V1 Idp Oauth Authorize Example
  slug: stytch-api-idp-v1-idp-oauth-authorize-example
- key_count: 6
  name: Stytch Api Idp V1 Idp Oauth Authorizestart Example
  slug: stytch-api-idp-v1-idp-oauth-authorizestart-example
- key_count: 6
  name: Stytch Api Impersonation V1 Authenticate Example
  slug: stytch-api-impersonation-v1-authenticate-example
- key_count: 6
  name: Stytch Api M2M V1 M2M Clients Create Example
  slug: stytch-api-m2m-v1-m2m-clients-create-example
- key_count: 6
  name: Stytch Api M2M V1 M2M Clients Delete Example
  slug: stytch-api-m2m-v1-m2m-clients-delete-example
- key_count: 6
  name: Stytch Api M2M V1 M2M Clients Get Example
  slug: stytch-api-m2m-v1-m2m-clients-get-example
- key_count: 6
  name: Stytch Api M2M V1 M2M Clients Search Example
  slug: stytch-api-m2m-v1-m2m-clients-search-example
- key_count: 6
  name: Stytch Api M2M V1 M2M Clients Secrets Rotate Example
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotate-example
- key_count: 6
  name: Stytch Api M2M V1 M2M Clients Secrets Rotatecancel Example
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotatecancel-example
- key_count: 6
  name: Stytch Api M2M V1 M2M Clients Secrets Rotatestart Example
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotatestart-example
- key_count: 6
  name: Stytch Api M2M V1 M2M Clients Update Example
  slug: stytch-api-m2m-v1-m2m-clients-update-example
- key_count: 6
  name: Stytch Api Magic V1 Authenticate Example
  slug: stytch-api-magic-v1-authenticate-example
- key_count: 6
  name: Stytch Api Magic V1 Create Example
  slug: stytch-api-magic-v1-create-example
- key_count: 6
  name: Stytch Api Magic V1 Magic Links Email Invite Example
  slug: stytch-api-magic-v1-magic-links-email-invite-example
- key_count: 6
  name: Stytch Api Magic V1 Magic Links Email Loginorcreate Example
  slug: stytch-api-magic-v1-magic-links-email-loginorcreate-example
- key_count: 6
  name: Stytch Api Magic V1 Magic Links Email Revokeinvite Example
  slug: stytch-api-magic-v1-magic-links-email-revokeinvite-example
- key_count: 6
  name: Stytch Api Magic V1 Magic Links Email Send Example
  slug: stytch-api-magic-v1-magic-links-email-send-example
- key_count: 6
  name: Stytch Api Oauth V1 Attach Example
  slug: stytch-api-oauth-v1-attach-example
- key_count: 6
  name: Stytch Api Oauth V1 Authenticate Example
  slug: stytch-api-oauth-v1-authenticate-example
- key_count: 6
  name: Stytch Api Organization V1 Connectedapps Example
  slug: stytch-api-organization-v1-connectedapps-example
- key_count: 6
  name: Stytch Api Organization V1 Create Example
  slug: stytch-api-organization-v1-create-example
- key_count: 6
  name: Stytch Api Organization V1 Delete Example
  slug: stytch-api-organization-v1-delete-example
- key_count: 6
  name: Stytch Api Organization V1 Deleteexternalid Example
  slug: stytch-api-organization-v1-deleteexternalid-example
- key_count: 6
  name: Stytch Api Organization V1 Get Example
  slug: stytch-api-organization-v1-get-example
- key_count: 6
  name: Stytch Api Organization V1 Getconnectedapp Example
  slug: stytch-api-organization-v1-getconnectedapp-example
- key_count: 6
  name: Stytch Api Organization V1 Metrics Example
  slug: stytch-api-organization-v1-metrics-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Connected Apps Rev Example
  slug: stytch-api-organization-v1-organizations-members-connected-apps-rev-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Create Example
  slug: stytch-api-organization-v1-organizations-members-create-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Dangerouslyget Example
  slug: stytch-api-organization-v1-organizations-members-dangerouslyget-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Delete Example
  slug: stytch-api-organization-v1-organizations-members-delete-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Deleteexternalid Example
  slug: stytch-api-organization-v1-organizations-members-deleteexternalid-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Deletemfaphonenumb Example
  slug: stytch-api-organization-v1-organizations-members-deletemfaphonenumb-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Deletepassword Example
  slug: stytch-api-organization-v1-organizations-members-deletepassword-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Deletetotp Example
  slug: stytch-api-organization-v1-organizations-members-deletetotp-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Get Example
  slug: stytch-api-organization-v1-organizations-members-get-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Getconnectedapps Example
  slug: stytch-api-organization-v1-organizations-members-getconnectedapps-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Oauth Providers Gi Example
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-gi-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Oauth Providers Go Example
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-go-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Oauth Providers Hu Example
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-hu-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Oauth Providers Mi Example
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-mi-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Oauth Providers Sl Example
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-sl-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Oidcproviders Example
  slug: stytch-api-organization-v1-organizations-members-oidcproviders-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Reactivate Example
  slug: stytch-api-organization-v1-organizations-members-reactivate-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Search Example
  slug: stytch-api-organization-v1-organizations-members-search-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Startemailupdate Example
  slug: stytch-api-organization-v1-organizations-members-startemailupdate-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Unlinkretiredemail Example
  slug: stytch-api-organization-v1-organizations-members-unlinkretiredemail-example
- key_count: 6
  name: Stytch Api Organization V1 Organizations Members Update Example
  slug: stytch-api-organization-v1-organizations-members-update-example
- key_count: 6
  name: Stytch Api Organization V1 Search Example
  slug: stytch-api-organization-v1-search-example
- key_count: 6
  name: Stytch Api Organization V1 Update Example
  slug: stytch-api-organization-v1-update-example
- key_count: 6
  name: Stytch Api Otp V1 Authenticate Example
  slug: stytch-api-otp-v1-authenticate-example
- key_count: 6
  name: Stytch Api Otp V1 Otp Email Loginorcreate Example
  slug: stytch-api-otp-v1-otp-email-loginorcreate-example
- key_count: 6
  name: Stytch Api Otp V1 Otp Email Send Example
  slug: stytch-api-otp-v1-otp-email-send-example
- key_count: 6
  name: Stytch Api Otp V1 Otp Sms Loginorcreate Example
  slug: stytch-api-otp-v1-otp-sms-loginorcreate-example
- key_count: 6
  name: Stytch Api Otp V1 Otp Sms Send Example
  slug: stytch-api-otp-v1-otp-sms-send-example
- key_count: 6
  name: Stytch Api Otp V1 Otp Whatsapp Loginorcreate Example
  slug: stytch-api-otp-v1-otp-whatsapp-loginorcreate-example
- key_count: 6
  name: Stytch Api Otp V1 Otp Whatsapp Send Example
  slug: stytch-api-otp-v1-otp-whatsapp-send-example
- key_count: 6
  name: Stytch Api Password V1 Authenticate Example
  slug: stytch-api-password-v1-authenticate-example
- key_count: 6
  name: Stytch Api Password V1 Create Example
  slug: stytch-api-password-v1-create-example
- key_count: 6
  name: Stytch Api Password V1 Migrate Example
  slug: stytch-api-password-v1-migrate-example
- key_count: 6
  name: Stytch Api Password V1 Passwords Email Reset Example
  slug: stytch-api-password-v1-passwords-email-reset-example
- key_count: 6
  name: Stytch Api Password V1 Passwords Email Resetstart Example
  slug: stytch-api-password-v1-passwords-email-resetstart-example
- key_count: 6
  name: Stytch Api Password V1 Passwords Existing Password Reset Example
  slug: stytch-api-password-v1-passwords-existing-password-reset-example
- key_count: 6
  name: Stytch Api Password V1 Passwords Session Reset Example
  slug: stytch-api-password-v1-passwords-session-reset-example
- key_count: 6
  name: Stytch Api Password V1 Strengthcheck Example
  slug: stytch-api-password-v1-strengthcheck-example
- key_count: 6
  name: Stytch Api Project V1 Metrics Example
  slug: stytch-api-project-v1-metrics-example
- key_count: 6
  name: Stytch Api Session V1 Attest Example
  slug: stytch-api-session-v1-attest-example
- key_count: 6
  name: Stytch Api Session V1 Authenticate Example
  slug: stytch-api-session-v1-authenticate-example
- key_count: 6
  name: Stytch Api Session V1 Exchangeaccesstoken Example
  slug: stytch-api-session-v1-exchangeaccesstoken-example
- key_count: 6
  name: Stytch Api Session V1 Get Example
  slug: stytch-api-session-v1-get-example
- key_count: 6
  name: Stytch Api Session V1 Getjwks Example
  slug: stytch-api-session-v1-getjwks-example
- key_count: 6
  name: Stytch Api Session V1 Migrate Example
  slug: stytch-api-session-v1-migrate-example
- key_count: 6
  name: Stytch Api Session V1 Revoke Example
  slug: stytch-api-session-v1-revoke-example
- key_count: 6
  name: Stytch Api Sso V1 Authenticate Example
  slug: stytch-api-sso-v1-authenticate-example
- key_count: 6
  name: Stytch Api Sso V1 Deleteconnection Example
  slug: stytch-api-sso-v1-deleteconnection-example
- key_count: 6
  name: Stytch Api Sso V1 Getconnections Example
  slug: stytch-api-sso-v1-getconnections-example
- key_count: 6
  name: Stytch Api Sso V1 Sso External Createconnection Example
  slug: stytch-api-sso-v1-sso-external-createconnection-example
- key_count: 6
  name: Stytch Api Sso V1 Sso External Updateconnection Example
  slug: stytch-api-sso-v1-sso-external-updateconnection-example
- key_count: 6
  name: Stytch Api Sso V1 Sso Oidc Createconnection Example
  slug: stytch-api-sso-v1-sso-oidc-createconnection-example
- key_count: 6
  name: Stytch Api Sso V1 Sso Oidc Updateconnection Example
  slug: stytch-api-sso-v1-sso-oidc-updateconnection-example
- key_count: 6
  name: Stytch Api Sso V1 Sso Saml Createconnection Example
  slug: stytch-api-sso-v1-sso-saml-createconnection-example
- key_count: 6
  name: Stytch Api Sso V1 Sso Saml Deleteencryptionprivatekey Example
  slug: stytch-api-sso-v1-sso-saml-deleteencryptionprivatekey-example
- key_count: 6
  name: Stytch Api Sso V1 Sso Saml Deleteverificationcertificate Example
  slug: stytch-api-sso-v1-sso-saml-deleteverificationcertificate-example
- key_count: 6
  name: Stytch Api Sso V1 Sso Saml Updatebyurl Example
  slug: stytch-api-sso-v1-sso-saml-updatebyurl-example
- key_count: 6
  name: Stytch Api Sso V1 Sso Saml Updateconnection Example
  slug: stytch-api-sso-v1-sso-saml-updateconnection-example
- key_count: 6
  name: Stytch Api Totp V1 Authenticate Example
  slug: stytch-api-totp-v1-authenticate-example
- key_count: 6
  name: Stytch Api Totp V1 Create Example
  slug: stytch-api-totp-v1-create-example
- key_count: 6
  name: Stytch Api Totp V1 Recover Example
  slug: stytch-api-totp-v1-recover-example
- key_count: 6
  name: Stytch Api Totp V1 Recoverycodes Example
  slug: stytch-api-totp-v1-recoverycodes-example
- key_count: 6
  name: Stytch Api User V1 Connectedapps Example
  slug: stytch-api-user-v1-connectedapps-example
- key_count: 6
  name: Stytch Api User V1 Create Example
  slug: stytch-api-user-v1-create-example
- key_count: 6
  name: Stytch Api User V1 Delete Example
  slug: stytch-api-user-v1-delete-example
- key_count: 6
  name: Stytch Api User V1 Deletebiometricregistration Example
  slug: stytch-api-user-v1-deletebiometricregistration-example
- key_count: 6
  name: Stytch Api User V1 Deletecryptowallet Example
  slug: stytch-api-user-v1-deletecryptowallet-example
- key_count: 6
  name: Stytch Api User V1 Deleteemail Example
  slug: stytch-api-user-v1-deleteemail-example
- key_count: 6
  name: Stytch Api User V1 Deleteexternalid Example
  slug: stytch-api-user-v1-deleteexternalid-example
- key_count: 6
  name: Stytch Api User V1 Deleteoauthregistration Example
  slug: stytch-api-user-v1-deleteoauthregistration-example
- key_count: 6
  name: Stytch Api User V1 Deletepassword Example
  slug: stytch-api-user-v1-deletepassword-example
- key_count: 6
  name: Stytch Api User V1 Deletephonenumber Example
  slug: stytch-api-user-v1-deletephonenumber-example
- key_count: 6
  name: Stytch Api User V1 Deletetotp Example
  slug: stytch-api-user-v1-deletetotp-example
- key_count: 6
  name: Stytch Api User V1 Deletewebauthnregistration Example
  slug: stytch-api-user-v1-deletewebauthnregistration-example
- key_count: 6
  name: Stytch Api User V1 Exchangeprimaryfactor Example
  slug: stytch-api-user-v1-exchangeprimaryfactor-example
- key_count: 6
  name: Stytch Api User V1 Get Example
  slug: stytch-api-user-v1-get-example
- key_count: 6
  name: Stytch Api User V1 Revoke Example
  slug: stytch-api-user-v1-revoke-example
- key_count: 6
  name: Stytch Api User V1 Search Example
  slug: stytch-api-user-v1-search-example
- key_count: 6
  name: Stytch Api User V1 Update Example
  slug: stytch-api-user-v1-update-example
- key_count: 6
  name: Stytch Api Webauthn V1 Authenticate Example
  slug: stytch-api-webauthn-v1-authenticate-example
- key_count: 6
  name: Stytch Api Webauthn V1 Authenticatestart Example
  slug: stytch-api-webauthn-v1-authenticatestart-example
- key_count: 6
  name: Stytch Api Webauthn V1 Listcredentials Example
  slug: stytch-api-webauthn-v1-listcredentials-example
- key_count: 6
  name: Stytch Api Webauthn V1 Register Example
  slug: stytch-api-webauthn-v1-register-example
- key_count: 6
  name: Stytch Api Webauthn V1 Registerstart Example
  slug: stytch-api-webauthn-v1-registerstart-example
- key_count: 6
  name: Stytch Api Webauthn V1 Update Example
  slug: stytch-api-webauthn-v1-update-example
- key_count: 5
  name: Stytch B2B Discovery Organizations Example
  slug: stytch-b2b-discovery-organizations-example
- key_count: 5
  name: Stytch B2B Magic Links Email Login Or Signup Example
  slug: stytch-b2b-magic-links-email-login-or-signup-example
- key_count: 5
  name: Stytch B2B Members Create Example
  slug: stytch-b2b-members-create-example
- key_count: 5
  name: Stytch B2B Organizations Create Example
  slug: stytch-b2b-organizations-create-example
- key_count: 5
  name: Stytch B2B Rbac Policy Get Example
  slug: stytch-b2b-rbac-policy-get-example
- key_count: 5
  name: Stytch B2B Sessions Authenticate Example
  slug: stytch-b2b-sessions-authenticate-example
- key_count: 5
  name: Stytch B2B Sso Saml Create Connection Example
  slug: stytch-b2b-sso-saml-create-connection-example
- key_count: 5
  name: Stytch Consumer Connected Apps Create Example
  slug: stytch-consumer-connected-apps-create-example
- key_count: 5
  name: Stytch Consumer Fingerprint Lookup Example
  slug: stytch-consumer-fingerprint-lookup-example
- key_count: 5
  name: Stytch Consumer Magic Links Login Or Create Example
  slug: stytch-consumer-magic-links-login-or-create-example
- key_count: 5
  name: Stytch Consumer Oauth Authenticate Example
  slug: stytch-consumer-oauth-authenticate-example
- key_count: 5
  name: Stytch Consumer Otps Sms Send Example
  slug: stytch-consumer-otps-sms-send-example
- key_count: 5
  name: Stytch Consumer Sessions Authenticate Example
  slug: stytch-consumer-sessions-authenticate-example
- key_count: 5
  name: Stytch Consumer Users Create Example
  slug: stytch-consumer-users-create-example
- key_count: 5
  name: Stytch Consumer Webauthn Register Start Example
  slug: stytch-consumer-webauthn-register-start-example
- key_count: 2
  name: Stytch Create Organization Example
  slug: stytch-create-organization-example
- key_count: 5
  name: Stytch Management Create Project Example
  slug: stytch-management-create-project-example
- key_count: 5
  name: Stytch Management Create Redirect Url Example
  slug: stytch-management-create-redirect-url-example
- key_count: 6
  name: Stytch Pwa Application V3 Create Example
  slug: stytch-pwa-application-v3-create-example
- key_count: 6
  name: Stytch Pwa Application V3 Delete Example
  slug: stytch-pwa-application-v3-delete-example
- key_count: 6
  name: Stytch Pwa Application V3 Get Example
  slug: stytch-pwa-application-v3-get-example
- key_count: 6
  name: Stytch Pwa Application V3 Getall Example
  slug: stytch-pwa-application-v3-getall-example
- key_count: 6
  name: Stytch Pwa Application V3 Update Example
  slug: stytch-pwa-application-v3-update-example
- key_count: 6
  name: Stytch Pwa Country Code Allowlist V3 Getallowedsmscountrycodes Example
  slug: stytch-pwa-country-code-allowlist-v3-getallowedsmscountrycodes-example
- key_count: 6
  name: Stytch Pwa Country Code Allowlist V3 Getallowedwhatsappcountrycodes Example
  slug: stytch-pwa-country-code-allowlist-v3-getallowedwhatsappcountrycodes-example
- key_count: 6
  name: Stytch Pwa Country Code Allowlist V3 Setallowedsmscountrycodes Example
  slug: stytch-pwa-country-code-allowlist-v3-setallowedsmscountrycodes-example
- key_count: 6
  name: Stytch Pwa Country Code Allowlist V3 Setallowedwhatsappcountrycodes Example
  slug: stytch-pwa-country-code-allowlist-v3-setallowedwhatsappcountrycodes-example
- key_count: 6
  name: Stytch Pwa Email Template V3 Create Example
  slug: stytch-pwa-email-template-v3-create-example
- key_count: 6
  name: Stytch Pwa Email Template V3 Delete Example
  slug: stytch-pwa-email-template-v3-delete-example
- key_count: 6
  name: Stytch Pwa Email Template V3 Get Example
  slug: stytch-pwa-email-template-v3-get-example
- key_count: 6
  name: Stytch Pwa Email Template V3 Getall Example
  slug: stytch-pwa-email-template-v3-getall-example
- key_count: 6
  name: Stytch Pwa Email Template V3 Getdefault Example
  slug: stytch-pwa-email-template-v3-getdefault-example
- key_count: 6
  name: Stytch Pwa Email Template V3 Setdefault Example
  slug: stytch-pwa-email-template-v3-setdefault-example
- key_count: 6
  name: Stytch Pwa Email Template V3 Unsetdefault Example
  slug: stytch-pwa-email-template-v3-unsetdefault-example
- key_count: 6
  name: Stytch Pwa Email Template V3 Update Example
  slug: stytch-pwa-email-template-v3-update-example
- key_count: 6
  name: Stytch Pwa Environment V3 Create Example
  slug: stytch-pwa-environment-v3-create-example
- key_count: 6
  name: Stytch Pwa Environment V3 Delete Example
  slug: stytch-pwa-environment-v3-delete-example
- key_count: 6
  name: Stytch Pwa Environment V3 Get Example
  slug: stytch-pwa-environment-v3-get-example
- key_count: 6
  name: Stytch Pwa Environment V3 Getall Example
  slug: stytch-pwa-environment-v3-getall-example
- key_count: 6
  name: Stytch Pwa Environment V3 Getmetrics Example
  slug: stytch-pwa-environment-v3-getmetrics-example
- key_count: 6
  name: Stytch Pwa Environment V3 Update Example
  slug: stytch-pwa-environment-v3-update-example
- key_count: 6
  name: Stytch Pwa Event Log Streaming V3 Create Example
  slug: stytch-pwa-event-log-streaming-v3-create-example
- key_count: 6
  name: Stytch Pwa Event Log Streaming V3 Delete Example
  slug: stytch-pwa-event-log-streaming-v3-delete-example
- key_count: 6
  name: Stytch Pwa Event Log Streaming V3 Disable Example
  slug: stytch-pwa-event-log-streaming-v3-disable-example
- key_count: 6
  name: Stytch Pwa Event Log Streaming V3 Enable Example
  slug: stytch-pwa-event-log-streaming-v3-enable-example
- key_count: 6
  name: Stytch Pwa Event Log Streaming V3 Get Example
  slug: stytch-pwa-event-log-streaming-v3-get-example
- key_count: 6
  name: Stytch Pwa Event Log Streaming V3 Update Example
  slug: stytch-pwa-event-log-streaming-v3-update-example
- key_count: 6
  name: Stytch Pwa Jwt Template V3 Get Example
  slug: stytch-pwa-jwt-template-v3-get-example
- key_count: 6
  name: Stytch Pwa Jwt Template V3 Set Example
  slug: stytch-pwa-jwt-template-v3-set-example
- key_count: 6
  name: Stytch Pwa Password V3 Get Example
  slug: stytch-pwa-password-v3-get-example
- key_count: 6
  name: Stytch Pwa Password V3 Set Example
  slug: stytch-pwa-password-v3-set-example
- key_count: 6
  name: Stytch Pwa Public Token V3 Create Example
  slug: stytch-pwa-public-token-v3-create-example
- key_count: 6
  name: Stytch Pwa Public Token V3 Delete Example
  slug: stytch-pwa-public-token-v3-delete-example
- key_count: 6
  name: Stytch Pwa Public Token V3 Get Example
  slug: stytch-pwa-public-token-v3-get-example
- key_count: 6
  name: Stytch Pwa Public Token V3 Getall Example
  slug: stytch-pwa-public-token-v3-getall-example
- key_count: 6
  name: Stytch Pwa Rbac V3 Get Example
  slug: stytch-pwa-rbac-v3-get-example
- key_count: 6
  name: Stytch Pwa Rbac V3 Set Example
  slug: stytch-pwa-rbac-v3-set-example
- key_count: 6
  name: Stytch Pwa Redirect Url V3 Create Example
  slug: stytch-pwa-redirect-url-v3-create-example
- key_count: 6
  name: Stytch Pwa Redirect Url V3 Delete Example
  slug: stytch-pwa-redirect-url-v3-delete-example
- key_count: 6
  name: Stytch Pwa Redirect Url V3 Get Example
  slug: stytch-pwa-redirect-url-v3-get-example
- key_count: 6
  name: Stytch Pwa Redirect Url V3 Getall Example
  slug: stytch-pwa-redirect-url-v3-getall-example
- key_count: 6
  name: Stytch Pwa Redirect Url V3 Update Example
  slug: stytch-pwa-redirect-url-v3-update-example
- key_count: 6
  name: Stytch Pwa Sdk V3 Getb2Bconfig Example
  slug: stytch-pwa-sdk-v3-getb2bconfig-example
- key_count: 6
  name: Stytch Pwa Sdk V3 Getconsumerconfig Example
  slug: stytch-pwa-sdk-v3-getconsumerconfig-example
- key_count: 6
  name: Stytch Pwa Sdk V3 Setb2Bconfig Example
  slug: stytch-pwa-sdk-v3-setb2bconfig-example
- key_count: 6
  name: Stytch Pwa Sdk V3 Setconsumerconfig Example
  slug: stytch-pwa-sdk-v3-setconsumerconfig-example
- key_count: 6
  name: Stytch Pwa Secret V3 Create Example
  slug: stytch-pwa-secret-v3-create-example
- key_count: 6
  name: Stytch Pwa Secret V3 Delete Example
  slug: stytch-pwa-secret-v3-delete-example
- key_count: 6
  name: Stytch Pwa Secret V3 Get Example
  slug: stytch-pwa-secret-v3-get-example
- key_count: 6
  name: Stytch Pwa Secret V3 Getall Example
  slug: stytch-pwa-secret-v3-getall-example
- key_count: 6
  name: Stytch Pwa Trusted Token Profile V3 Create Example
  slug: stytch-pwa-trusted-token-profile-v3-create-example
- key_count: 6
  name: Stytch Pwa Trusted Token Profile V3 Createpemfile Example
  slug: stytch-pwa-trusted-token-profile-v3-createpemfile-example
- key_count: 6
  name: Stytch Pwa Trusted Token Profile V3 Delete Example
  slug: stytch-pwa-trusted-token-profile-v3-delete-example
- key_count: 6
  name: Stytch Pwa Trusted Token Profile V3 Deletepemfile Example
  slug: stytch-pwa-trusted-token-profile-v3-deletepemfile-example
- key_count: 6
  name: Stytch Pwa Trusted Token Profile V3 Get Example
  slug: stytch-pwa-trusted-token-profile-v3-get-example
- key_count: 6
  name: Stytch Pwa Trusted Token Profile V3 Getall Example
  slug: stytch-pwa-trusted-token-profile-v3-getall-example
- key_count: 6
  name: Stytch Pwa Trusted Token Profile V3 Getpemfile Example
  slug: stytch-pwa-trusted-token-profile-v3-getpemfile-example
- key_count: 6
  name: Stytch Pwa Trusted Token Profile V3 Update Example
  slug: stytch-pwa-trusted-token-profile-v3-update-example
- key_count: 2
  name: Stytch Send Magic Link Example
  slug: stytch-send-magic-link-example
features:
- One integration for authentication, authorization, and security, making your app "enterprise-ready and agent-ready" (stytch.com)
- Consumer Authentication API (Magic Links, OTP, OAuth, Passwords, TOTP, WebAuthn / Passkeys, Crypto Wallets, Sessions, Users)
- B2B Authentication API (Organizations, Members, SSO SAML/OIDC, SCIM, Discovery, RBAC, Magic Links, OTP, OAuth, Sessions)
- Connected Apps — turn your product into an OAuth 2.0 / OIDC Authorization Server for third-party integrations, AI agents, and MCP servers
- MCP server demos (mcp-stytch-consumer-todo-list, stytch-connected-apps-b2b-demo, mcp-stytch-b2b-okr-manager) on the GitHub org
- is-agent SDK for detecting AI agents / bots client-side
- M2M client credentials with short-lived JWTs and secret rotation
- Device Fingerprinting (DFP), verdict reasons, adaptive MFA, fraud rules
- Workspace Management API (management.stytch.com) and Terraform provider for config-as-code
- SDKs for Node, Python, Go, Ruby, Java/Kotlin, PHP, .NET, Rust, iOS, Android, Browser, Mobile
- SAML Shield open-source library to harden SAML assertion validation
- Pay-as-you-go pricing — $0 base, 10K MAUs + AI agents included, 5 SSO/SCIM included ($125/mo additional), 1K M2M tokens, 10K fingerprints free ($0.005 thereafter)
- Enterprise tier — 99.99% SLA, HIPAA/BAA, dedicated Slack support, custom volume pricing
- Webhooks for auth events
- Default API rate limit ~100 req/sec/project
finops:
- has_sources: true
  method: derived
  name: Stytch Finops
  primary_unit: monthly active user
  service_category: ''
  slug: stytch-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stytch.png
json_schemas:
- name: account_manager_project_v1_JWTTemplateType
  property_count: 0
  slug: stytch-account-manager-project-v1-jwttemplatetype
- name: account_manager_project_v1_ValidationPolicy
  property_count: 0
  slug: stytch-account-manager-project-v1-validationpolicy
- name: api_attribute_v1_Attributes
  property_count: 2
  slug: stytch-api-attribute-v1-attributes
- name: api_attribute_v1_Vertical
  property_count: 0
  slug: stytch-api-attribute-v1-vertical
- name: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeRequest
  property_count: 14
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorize-request
- name: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeResponse
  property_count: 4
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorize-response
- name: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeStartRequest
  property_count: 9
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorize-start-request
- name: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeStartResponse
  property_count: 8
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorize-start-response
- name: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeRequest
  property_count: 14
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorizerequest
- name: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeResponse
  property_count: 4
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorizeresponse
- name: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeStartRequest
  property_count: 9
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorizestartrequest
- name: api_b2b_idp_v1_b2b_idp_oauth_AuthorizeStartResponse
  property_count: 8
  slug: stytch-api-b2b-idp-v1-b2b-idp-oauth-authorizestartresponse
- name: api_b2b_idp_v1_ScopeResult
  property_count: 3
  slug: stytch-api-b2b-idp-v1-scoperesult
- name: api_b2b_impersonation_v1_AuthenticateRequest
  property_count: 1
  slug: stytch-api-b2b-impersonation-v1-authenticate-request
- name: api_b2b_impersonation_v1_AuthenticateResponse
  property_count: 12
  slug: stytch-api-b2b-impersonation-v1-authenticate-response
- name: api_b2b_impersonation_v1_AuthenticateRequest
  property_count: 1
  slug: stytch-api-b2b-impersonation-v1-authenticaterequest
- name: api_b2b_impersonation_v1_AuthenticateResponse
  property_count: 12
  slug: stytch-api-b2b-impersonation-v1-authenticateresponse
- name: api_b2b_magic_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-b2b-magic-v1-authenticate-request
- name: api_b2b_magic_v1_AuthenticateResponse
  property_count: 16
  slug: stytch-api-b2b-magic-v1-authenticate-response
- name: api_b2b_magic_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-b2b-magic-v1-authenticaterequest
- name: api_b2b_magic_v1_AuthenticateRequestLocale
  property_count: 0
  slug: stytch-api-b2b-magic-v1-authenticaterequestlocale
- name: api_b2b_magic_v1_AuthenticateResponse
  property_count: 16
  slug: stytch-api-b2b-magic-v1-authenticateresponse
- name: api_b2b_magic_v1_b2b_magic_links_discovery_AuthenticateResponse
  property_count: 5
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-discovery-authenticate-response
- name: api_b2b_magic_v1_b2b_magic_links_discovery_AuthenticateRequest
  property_count: 2
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-discovery-authenticatereque
- name: api_b2b_magic_v1_b2b_magic_links_discovery_AuthenticateResponse
  property_count: 5
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-discovery-authenticaterespo
- name: api_b2b_magic_v1_b2b_magic_links_email_discovery_SendRequest
  property_count: 6
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-discovery-send-request
- name: api_b2b_magic_v1_b2b_magic_links_email_discovery_SendResponse
  property_count: 2
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-discovery-send-response
- name: api_b2b_magic_v1_b2b_magic_links_email_discovery_SendRequest
  property_count: 6
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-discovery-sendrequest
- name: api_b2b_magic_v1_b2b_magic_links_email_discovery_SendResponse
  property_count: 2
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-discovery-sendrespons
- name: api_b2b_magic_v1_b2b_magic_links_email_InviteRequest
  property_count: 11
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-invite-request
- name: api_b2b_magic_v1_b2b_magic_links_email_InviteRequest
  property_count: 11
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-inviterequest
- name: api_b2b_magic_v1_b2b_magic_links_email_InviteResponse
  property_count: 5
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-inviteresponse
- name: api_b2b_magic_v1_b2b_magic_links_email_LoginOrSignupRequest
  property_count: 10
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-login-or-signup-request
- name: api_b2b_magic_v1_b2b_magic_links_email_LoginOrSignupResponse
  property_count: 6
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-login-or-signup-response
- name: api_b2b_magic_v1_b2b_magic_links_email_LoginOrSignupRequest
  property_count: 10
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-loginorsignuprequest
- name: api_b2b_magic_v1_b2b_magic_links_email_LoginOrSignupResponse
  property_count: 6
  slug: stytch-api-b2b-magic-v1-b2b-magic-links-email-loginorsignupresponse
- name: api_b2b_magic_v1_InviteRequestLocale
  property_count: 0
  slug: stytch-api-b2b-magic-v1-inviterequestlocale
- name: api_b2b_magic_v1_LoginOrSignupRequestLocale
  property_count: 0
  slug: stytch-api-b2b-magic-v1-loginorsignuprequestlocale
- name: api_b2b_magic_v1_SendRequestLocale
  property_count: 0
  slug: stytch-api-b2b-magic-v1-sendrequestlocale
- name: api_b2b_mfa_v1_MemberOptions
  property_count: 2
  slug: stytch-api-b2b-mfa-v1-memberoptions
- name: api_b2b_mfa_v1_MfaRequired
  property_count: 2
  slug: stytch-api-b2b-mfa-v1-mfarequired
- name: api_b2b_oauth_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-b2b-oauth-v1-authenticate-request
- name: api_b2b_oauth_v1_AuthenticateResponse
  property_count: 18
  slug: stytch-api-b2b-oauth-v1-authenticate-response
- name: api_b2b_oauth_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-b2b-oauth-v1-authenticaterequest
- name: api_b2b_oauth_v1_AuthenticateRequestLocale
  property_count: 0
  slug: stytch-api-b2b-oauth-v1-authenticaterequestlocale
- name: api_b2b_oauth_v1_AuthenticateResponse
  property_count: 18
  slug: stytch-api-b2b-oauth-v1-authenticateresponse
- name: api_b2b_oauth_v1_b2b_oauth_discovery_AuthenticateRequest
  property_count: 6
  slug: stytch-api-b2b-oauth-v1-b2b-oauth-discovery-authenticate-request
- name: api_b2b_oauth_v1_b2b_oauth_discovery_AuthenticateResponse
  property_count: 9
  slug: stytch-api-b2b-oauth-v1-b2b-oauth-discovery-authenticate-response
- name: api_b2b_oauth_v1_b2b_oauth_discovery_AuthenticateRequest
  property_count: 6
  slug: stytch-api-b2b-oauth-v1-b2b-oauth-discovery-authenticaterequest
- name: api_b2b_oauth_v1_b2b_oauth_discovery_AuthenticateResponse
  property_count: 9
  slug: stytch-api-b2b-oauth-v1-b2b-oauth-discovery-authenticateresponse
- name: api_b2b_oauth_v1_ProviderValues
  property_count: 5
  slug: stytch-api-b2b-oauth-v1-providervalues
- name: api_b2b_otp_v1_AuthenticateRequestLocale
  property_count: 0
  slug: stytch-api-b2b-otp-v1-authenticaterequestlocale
- name: api_b2b_otp_v1_b2b_otp_email_AuthenticateRequest
  property_count: 10
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-authenticate-request
- name: api_b2b_otp_v1_b2b_otp_email_AuthenticateResponse
  property_count: 15
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-authenticate-response
- name: api_b2b_otp_v1_b2b_otp_email_AuthenticateRequest
  property_count: 10
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-authenticaterequest
- name: api_b2b_otp_v1_b2b_otp_email_AuthenticateResponse
  property_count: 15
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-authenticateresponse
- name: api_b2b_otp_v1_b2b_otp_email_discovery_AuthenticateRequest
  property_count: 2
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-authenticate-request
- name: api_b2b_otp_v1_b2b_otp_email_discovery_AuthenticateResponse
  property_count: 5
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-authenticate-response
- name: api_b2b_otp_v1_b2b_otp_email_discovery_AuthenticateRequest
  property_count: 2
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-authenticaterequest
- name: api_b2b_otp_v1_b2b_otp_email_discovery_AuthenticateResponse
  property_count: 5
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-authenticateresponse
- name: api_b2b_otp_v1_b2b_otp_email_discovery_SendRequest
  property_count: 4
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-send-request
- name: api_b2b_otp_v1_b2b_otp_email_discovery_SendResponse
  property_count: 2
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-send-response
- name: api_b2b_otp_v1_b2b_otp_email_discovery_SendRequest
  property_count: 4
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-sendrequest
- name: api_b2b_otp_v1_b2b_otp_email_discovery_SendResponse
  property_count: 2
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-discovery-sendresponse
- name: api_b2b_otp_v1_b2b_otp_email_LoginOrSignupRequest
  property_count: 7
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-login-or-signup-request
- name: api_b2b_otp_v1_b2b_otp_email_LoginOrSignupRequest
  property_count: 7
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-loginorsignuprequest
- name: api_b2b_otp_v1_b2b_otp_email_LoginOrSignupResponse
  property_count: 6
  slug: stytch-api-b2b-otp-v1-b2b-otp-email-loginorsignupresponse
- name: api_b2b_otp_v1_b2b_otp_sms_AuthenticateRequest
  property_count: 11
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-authenticate-request
- name: api_b2b_otp_v1_b2b_otp_sms_AuthenticateResponse
  property_count: 9
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-authenticate-response
- name: api_b2b_otp_v1_b2b_otp_sms_AuthenticateRequest
  property_count: 11
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-authenticaterequest
- name: api_b2b_otp_v1_b2b_otp_sms_AuthenticateResponse
  property_count: 9
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-authenticateresponse
- name: api_b2b_otp_v1_b2b_otp_sms_SendRequest
  property_count: 7
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-send-request
- name: api_b2b_otp_v1_b2b_otp_sms_SendRequest
  property_count: 7
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-sendrequest
- name: api_b2b_otp_v1_b2b_otp_sms_SendResponse
  property_count: 5
  slug: stytch-api-b2b-otp-v1-b2b-otp-sms-sendresponse
- name: api_b2b_otp_v1_LoginOrSignupRequestLocale
  property_count: 0
  slug: stytch-api-b2b-otp-v1-loginorsignuprequestlocale
- name: api_b2b_otp_v1_SendRequestLocale
  property_count: 0
  slug: stytch-api-b2b-otp-v1-sendrequestlocale
- name: api_b2b_password_v1_AuthenticateRequest
  property_count: 10
  slug: stytch-api-b2b-password-v1-authenticate-request
- name: api_b2b_password_v1_AuthenticateResponse
  property_count: 14
  slug: stytch-api-b2b-password-v1-authenticate-response
- name: api_b2b_password_v1_AuthenticateRequest
  property_count: 10
  slug: stytch-api-b2b-password-v1-authenticaterequest
- name: api_b2b_password_v1_AuthenticateRequestLocale
  property_count: 0
  slug: stytch-api-b2b-password-v1-authenticaterequestlocale
- name: api_b2b_password_v1_AuthenticateResponse
  property_count: 14
  slug: stytch-api-b2b-password-v1-authenticateresponse
- name: api_b2b_password_v1_b2b_passwords_discovery_AuthenticateRequest
  property_count: 2
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-authenticaterequ
- name: api_b2b_password_v1_b2b_passwords_discovery_AuthenticateResponse
  property_count: 5
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-authenticateresp
- name: api_b2b_password_v1_b2b_passwords_discovery_email_ResetResponse
  property_count: 5
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-email-reset-response
- name: api_b2b_password_v1_b2b_passwords_discovery_email_ResetStartRequest
  property_count: 8
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-email-reset-start-request
- name: api_b2b_password_v1_b2b_passwords_discovery_email_ResetRequest
  property_count: 3
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-email-resetreque
- name: api_b2b_password_v1_b2b_passwords_discovery_email_ResetResponse
  property_count: 5
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-email-resetrespo
- name: api_b2b_password_v1_b2b_passwords_discovery_email_ResetStartRequest
  property_count: 8
  slug: stytch-api-b2b-password-v1-b2b-passwords-discovery-email-resetstart
- name: api_b2b_password_v1_b2b_passwords_email_RequireResetRequest
  property_count: 3
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-requireresetrequest
- name: api_b2b_password_v1_b2b_passwords_email_RequireResetResponse
  property_count: 5
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-requireresetresponse
- name: api_b2b_password_v1_b2b_passwords_email_ResetRequest
  property_count: 10
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-reset-request
- name: api_b2b_password_v1_b2b_passwords_email_ResetResponse
  property_count: 15
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-reset-response
- name: api_b2b_password_v1_b2b_passwords_email_ResetStartRequest
  property_count: 9
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-reset-start-request
- name: api_b2b_password_v1_b2b_passwords_email_ResetRequest
  property_count: 10
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-resetrequest
- name: api_b2b_password_v1_b2b_passwords_email_ResetResponse
  property_count: 15
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-resetresponse
- name: api_b2b_password_v1_b2b_passwords_email_ResetStartRequest
  property_count: 9
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-resetstartrequest
- name: api_b2b_password_v1_b2b_passwords_email_ResetStartResponse
  property_count: 5
  slug: stytch-api-b2b-password-v1-b2b-passwords-email-resetstartresponse
- name: api_b2b_password_v1_b2b_passwords_existing_password_ResetRequest
  property_count: 10
  slug: stytch-api-b2b-password-v1-b2b-passwords-existing-password-reset-request
- name: api_b2b_password_v1_b2b_passwords_existing_password_ResetRequest
  property_count: 10
  slug: stytch-api-b2b-password-v1-b2b-passwords-existing-password-resetreq
- name: api_b2b_password_v1_b2b_passwords_existing_password_ResetResponse
  property_count: 13
  slug: stytch-api-b2b-password-v1-b2b-passwords-existing-password-resetres
- name: api_b2b_password_v1_b2b_passwords_session_ResetRequest
  property_count: 8
  slug: stytch-api-b2b-password-v1-b2b-passwords-session-reset-request
- name: api_b2b_password_v1_b2b_passwords_session_ResetResponse
  property_count: 12
  slug: stytch-api-b2b-password-v1-b2b-passwords-session-reset-response
- name: api_b2b_password_v1_b2b_passwords_session_ResetRequest
  property_count: 8
  slug: stytch-api-b2b-password-v1-b2b-passwords-session-resetrequest
- name: api_b2b_password_v1_b2b_passwords_session_ResetResponse
  property_count: 12
  slug: stytch-api-b2b-password-v1-b2b-passwords-session-resetresponse
- name: api_b2b_password_v1_LudsFeedback
  property_count: 6
  slug: stytch-api-b2b-password-v1-ludsfeedback
- name: api_b2b_password_v1_MigrateRequest
  property_count: 18
  slug: stytch-api-b2b-password-v1-migrate-request
- name: api_b2b_password_v1_MigrateRequest
  property_count: 18
  slug: stytch-api-b2b-password-v1-migraterequest
- name: api_b2b_password_v1_MigrateRequestHashType
  property_count: 0
  slug: stytch-api-b2b-password-v1-migraterequesthashtype
- name: api_b2b_password_v1_MigrateResponse
  property_count: 6
  slug: stytch-api-b2b-password-v1-migrateresponse
- name: api_b2b_password_v1_ResetRequestLocale
  property_count: 0
  slug: stytch-api-b2b-password-v1-resetrequestlocale
- name: api_b2b_password_v1_ResetStartRequestLocale
  property_count: 0
  slug: stytch-api-b2b-password-v1-resetstartrequestlocale
- name: api_b2b_password_v1_StrengthCheckResponse
  property_count: 9
  slug: stytch-api-b2b-password-v1-strength-check-response
- name: api_b2b_password_v1_StrengthCheckRequest
  property_count: 2
  slug: stytch-api-b2b-password-v1-strengthcheckrequest
- name: api_b2b_password_v1_StrengthCheckResponse
  property_count: 9
  slug: stytch-api-b2b-password-v1-strengthcheckresponse
- name: api_b2b_password_v1_ZxcvbnFeedback
  property_count: 2
  slug: stytch-api-b2b-password-v1-zxcvbnfeedback
- name: api_b2b_rbac_v1_b2b_rbac_organizations_GetOrgPolicyResponse
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-b2b-rbac-organizations-get-org-policy-response
- name: api_b2b_rbac_v1_b2b_rbac_organizations_GetOrgPolicyResponse
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-b2b-rbac-organizations-getorgpolicyresponse
- name: api_b2b_rbac_v1_b2b_rbac_organizations_SetOrgPolicyRequest
  property_count: 1
  slug: stytch-api-b2b-rbac-v1-b2b-rbac-organizations-set-org-policy-request
- name: api_b2b_rbac_v1_b2b_rbac_organizations_SetOrgPolicyResponse
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-b2b-rbac-organizations-set-org-policy-response
- name: api_b2b_rbac_v1_b2b_rbac_organizations_SetOrgPolicyRequest
  property_count: 1
  slug: stytch-api-b2b-rbac-v1-b2b-rbac-organizations-setorgpolicyrequest
- name: api_b2b_rbac_v1_b2b_rbac_organizations_SetOrgPolicyResponse
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-b2b-rbac-organizations-setorgpolicyresponse
- name: api_b2b_rbac_v1_OrgPolicy
  property_count: 1
  slug: stytch-api-b2b-rbac-v1-orgpolicy
- name: api_b2b_rbac_v1_PolicyResponse
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-policy-response
- name: api_b2b_rbac_v1_Policy
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-policy
- name: api_b2b_rbac_v1_PolicyResource
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-policyresource
- name: api_b2b_rbac_v1_PolicyResponse
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-policyresponse
- name: api_b2b_rbac_v1_PolicyRole
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-policyrole
- name: api_b2b_rbac_v1_PolicyRolePermission
  property_count: 2
  slug: stytch-api-b2b-rbac-v1-policyrolepermission
- name: api_b2b_rbac_v1_PolicyScope
  property_count: 3
  slug: stytch-api-b2b-rbac-v1-policyscope
- name: api_b2b_rbac_v1_PolicyScopePermission
  property_count: 2
  slug: stytch-api-b2b-rbac-v1-policyscopepermission
- name: api_b2b_recovery_codes_v1_GetResponse
  property_count: 6
  slug: stytch-api-b2b-recovery-codes-v1-get-response
- name: api_b2b_recovery_codes_v1_GetResponse
  property_count: 6
  slug: stytch-api-b2b-recovery-codes-v1-getresponse
- name: api_b2b_recovery_codes_v1_RecoverRequest
  property_count: 9
  slug: stytch-api-b2b-recovery-codes-v1-recover-request
- name: api_b2b_recovery_codes_v1_RecoverResponse
  property_count: 10
  slug: stytch-api-b2b-recovery-codes-v1-recover-response
- name: api_b2b_recovery_codes_v1_RecoverRequest
  property_count: 9
  slug: stytch-api-b2b-recovery-codes-v1-recoverrequest
- name: api_b2b_recovery_codes_v1_RecoverResponse
  property_count: 10
  slug: stytch-api-b2b-recovery-codes-v1-recoverresponse
- name: api_b2b_recovery_codes_v1_RotateRequest
  property_count: 2
  slug: stytch-api-b2b-recovery-codes-v1-rotate-request
- name: api_b2b_recovery_codes_v1_RotateResponse
  property_count: 6
  slug: stytch-api-b2b-recovery-codes-v1-rotate-response
- name: api_b2b_recovery_codes_v1_RotateRequest
  property_count: 2
  slug: stytch-api-b2b-recovery-codes-v1-rotaterequest
- name: api_b2b_recovery_codes_v1_RotateResponse
  property_count: 6
  slug: stytch-api-b2b-recovery-codes-v1-rotateresponse
- name: api_b2b_scim_v1_Address
  property_count: 8
  slug: stytch-api-b2b-scim-v1-address
- name: api_b2b_scim_v1_b2b_scim_connection_CreateResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-create-response
- name: api_b2b_scim_v1_b2b_scim_connection_CreateRequest
  property_count: 2
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-createrequest
- name: api_b2b_scim_v1_b2b_scim_connection_CreateResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-createresponse
- name: api_b2b_scim_v1_b2b_scim_connection_DeleteResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-deleteresponse
- name: api_b2b_scim_v1_b2b_scim_connection_GetResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-get-response
- name: api_b2b_scim_v1_b2b_scim_connection_GetGroupsResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-getgroupsresponse
- name: api_b2b_scim_v1_b2b_scim_connection_GetResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-getresponse
- name: api_b2b_scim_v1_b2b_scim_connection_RotateCancelResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotate-cancel-response
- name: api_b2b_scim_v1_b2b_scim_connection_RotateCompleteResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotate-complete-response
- name: api_b2b_scim_v1_b2b_scim_connection_RotateStartResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotate-start-response
- name: api_b2b_scim_v1_b2b_scim_connection_RotateCancelRequest
  property_count: 0
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatecancelrequest
- name: api_b2b_scim_v1_b2b_scim_connection_RotateCancelResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatecancelresponse
- name: api_b2b_scim_v1_b2b_scim_connection_RotateCompleteRequest
  property_count: 0
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatecompleterequest
- name: api_b2b_scim_v1_b2b_scim_connection_RotateCompleteResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatecompleteresponse
- name: api_b2b_scim_v1_b2b_scim_connection_RotateStartRequest
  property_count: 0
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatestartrequest
- name: api_b2b_scim_v1_b2b_scim_connection_RotateStartResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-rotatestartresponse
- name: api_b2b_scim_v1_b2b_scim_connection_UpdateResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-update-response
- name: api_b2b_scim_v1_b2b_scim_connection_UpdateRequest
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-updaterequest
- name: api_b2b_scim_v1_b2b_scim_connection_UpdateResponse
  property_count: 3
  slug: stytch-api-b2b-scim-v1-b2b-scim-connection-updateresponse
- name: api_b2b_scim_v1_CreateRequestIdentityProvider
  property_count: 0
  slug: stytch-api-b2b-scim-v1-createrequestidentityprovider
- name: api_b2b_scim_v1_Email
  property_count: 3
  slug: stytch-api-b2b-scim-v1-email
- name: api_b2b_scim_v1_EnterpriseExtension
  property_count: 6
  slug: stytch-api-b2b-scim-v1-enterpriseextension
- name: api_b2b_scim_v1_Entitlement
  property_count: 3
  slug: stytch-api-b2b-scim-v1-entitlement
- name: api_b2b_scim_v1_Group
  property_count: 2
  slug: stytch-api-b2b-scim-v1-group
- name: api_b2b_scim_v1_IMs
  property_count: 3
  slug: stytch-api-b2b-scim-v1-ims
- name: api_b2b_scim_v1_Manager
  property_count: 3
  slug: stytch-api-b2b-scim-v1-manager
- name: api_b2b_scim_v1_Name
  property_count: 6
  slug: stytch-api-b2b-scim-v1-name
- name: api_b2b_scim_v1_PhoneNumber
  property_count: 3
  slug: stytch-api-b2b-scim-v1-phonenumber
- name: api_b2b_scim_v1_Photo
  property_count: 3
  slug: stytch-api-b2b-scim-v1-photo
- name: api_b2b_scim_v1_Role
  property_count: 3
  slug: stytch-api-b2b-scim-v1-role
- name: api_b2b_scim_v1_SCIMAttributes
  property_count: 23
  slug: stytch-api-b2b-scim-v1-scimattributes
- name: api_b2b_scim_v1_SCIMConnection
  property_count: 11
  slug: stytch-api-b2b-scim-v1-scimconnection
- name: api_b2b_scim_v1_SCIMConnectionWithNextToken
  property_count: 11
  slug: stytch-api-b2b-scim-v1-scimconnectionwithnexttoken
- name: api_b2b_scim_v1_SCIMConnectionWithToken
  property_count: 9
  slug: stytch-api-b2b-scim-v1-scimconnectionwithtoken
- name: api_b2b_scim_v1_SCIMGroup
  property_count: 4
  slug: stytch-api-b2b-scim-v1-scimgroup
- name: api_b2b_scim_v1_SCIMGroupImplicitRoleAssignments
  property_count: 3
  slug: stytch-api-b2b-scim-v1-scimgroupimplicitroleassignments
- name: api_b2b_scim_v1_UpdateRequestIdentityProvider
  property_count: 0
  slug: stytch-api-b2b-scim-v1-updaterequestidentityprovider
- name: api_b2b_scim_v1_X509Certificate
  property_count: 3
  slug: stytch-api-b2b-scim-v1-x509certificate
- name: api_b2b_session_v1_AttestRequest
  property_count: 8
  slug: stytch-api-b2b-session-v1-attest-request
- name: api_b2b_session_v1_AttestRequest
  property_count: 8
  slug: stytch-api-b2b-session-v1-attestrequest
- name: api_b2b_session_v1_AttestResponse
  property_count: 9
  slug: stytch-api-b2b-session-v1-attestresponse
- name: api_b2b_session_v1_AuthenticateRequest
  property_count: 5
  slug: stytch-api-b2b-session-v1-authenticate-request
- name: api_b2b_session_v1_AuthenticateRequest
  property_count: 5
  slug: stytch-api-b2b-session-v1-authenticaterequest
- name: api_b2b_session_v1_AuthenticateResponse
  property_count: 8
  slug: stytch-api-b2b-session-v1-authenticateresponse
- name: api_b2b_session_v1_AuthorizationCheck
  property_count: 3
  slug: stytch-api-b2b-session-v1-authorizationcheck
- name: api_b2b_session_v1_AuthorizationVerdict
  property_count: 2
  slug: stytch-api-b2b-session-v1-authorizationverdict
- name: api_b2b_session_v1_ExchangeAccessTokenRequest
  property_count: 4
  slug: stytch-api-b2b-session-v1-exchange-access-token-request
- name: api_b2b_session_v1_ExchangeRequest
  property_count: 7
  slug: stytch-api-b2b-session-v1-exchange-request
- name: api_b2b_session_v1_ExchangeResponse
  property_count: 13
  slug: stytch-api-b2b-session-v1-exchange-response
- name: api_b2b_session_v1_ExchangeAccessTokenRequest
  property_count: 4
  slug: stytch-api-b2b-session-v1-exchangeaccesstokenrequest
- name: api_b2b_session_v1_ExchangeAccessTokenResponse
  property_count: 9
  slug: stytch-api-b2b-session-v1-exchangeaccesstokenresponse
- name: api_b2b_session_v1_ExchangeRequest
  property_count: 7
  slug: stytch-api-b2b-session-v1-exchangerequest
- name: api_b2b_session_v1_ExchangeRequestLocale
  property_count: 0
  slug: stytch-api-b2b-session-v1-exchangerequestlocale
- name: api_b2b_session_v1_ExchangeResponse
  property_count: 13
  slug: stytch-api-b2b-session-v1-exchangeresponse
- name: api_b2b_session_v1_GetJWKSResponse
  property_count: 3
  slug: stytch-api-b2b-session-v1-getjwksresponse
- name: api_b2b_session_v1_GetResponse
  property_count: 3
  slug: stytch-api-b2b-session-v1-getresponse
- name: api_b2b_session_v1_MemberSession
  property_count: 10
  slug: stytch-api-b2b-session-v1-membersession
- name: api_b2b_session_v1_MigrateRequest
  property_count: 4
  slug: stytch-api-b2b-session-v1-migraterequest
- name: api_b2b_session_v1_MigrateResponse
  property_count: 8
  slug: stytch-api-b2b-session-v1-migrateresponse
- name: api_b2b_session_v1_PrimaryRequired
  property_count: 1
  slug: stytch-api-b2b-session-v1-primaryrequired
- name: api_b2b_session_v1_RevokeRequest
  property_count: 4
  slug: stytch-api-b2b-session-v1-revokerequest
- name: api_b2b_session_v1_RevokeResponse
  property_count: 2
  slug: stytch-api-b2b-session-v1-revokeresponse
- name: api_b2b_totp_v1_AuthenticateRequest
  property_count: 11
  slug: stytch-api-b2b-totp-v1-authenticate-request
- name: api_b2b_totp_v1_AuthenticateResponse
  property_count: 9
  slug: stytch-api-b2b-totp-v1-authenticate-response
- name: api_b2b_totp_v1_AuthenticateRequest
  property_count: 11
  slug: stytch-api-b2b-totp-v1-authenticaterequest
- name: api_b2b_totp_v1_AuthenticateResponse
  property_count: 9
  slug: stytch-api-b2b-totp-v1-authenticateresponse
- name: api_b2b_totp_v1_CreateRequest
  property_count: 6
  slug: stytch-api-b2b-totp-v1-create-request
- name: api_b2b_totp_v1_CreateResponse
  property_count: 9
  slug: stytch-api-b2b-totp-v1-create-response
- name: api_b2b_totp_v1_CreateRequest
  property_count: 6
  slug: stytch-api-b2b-totp-v1-createrequest
- name: api_b2b_totp_v1_CreateResponse
  property_count: 9
  slug: stytch-api-b2b-totp-v1-createresponse
- name: api_b2b_totp_v1_MigrateRequest
  property_count: 4
  slug: stytch-api-b2b-totp-v1-migrate-request
- name: api_b2b_totp_v1_MigrateResponse
  property_count: 7
  slug: stytch-api-b2b-totp-v1-migrate-response
- name: api_b2b_totp_v1_MigrateRequest
  property_count: 4
  slug: stytch-api-b2b-totp-v1-migraterequest
- name: api_b2b_totp_v1_MigrateResponse
  property_count: 7
  slug: stytch-api-b2b-totp-v1-migrateresponse
- name: api_connectedapps_v1_connected_apps_clients_CreateRequest
  property_count: 11
  slug: stytch-api-connectedapps-v1-connected-apps-clients-create-request
- name: api_connectedapps_v1_connected_apps_clients_CreateResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-create-response
- name: api_connectedapps_v1_connected_apps_clients_CreateRequest
  property_count: 11
  slug: stytch-api-connectedapps-v1-connected-apps-clients-createrequest
- name: api_connectedapps_v1_connected_apps_clients_CreateResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-createresponse
- name: api_connectedapps_v1_connected_apps_clients_DeleteResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-deleteresponse
- name: api_connectedapps_v1_connected_apps_clients_GetResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-get-response
- name: api_connectedapps_v1_connected_apps_clients_GetResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-getresponse
- name: api_connectedapps_v1_connected_apps_clients_SearchRequest
  property_count: 2
  slug: stytch-api-connectedapps-v1-connected-apps-clients-search-request
- name: api_connectedapps_v1_connected_apps_clients_SearchResponse
  property_count: 4
  slug: stytch-api-connectedapps-v1-connected-apps-clients-search-response
- name: api_connectedapps_v1_connected_apps_clients_SearchRequest
  property_count: 2
  slug: stytch-api-connectedapps-v1-connected-apps-clients-searchrequest
- name: api_connectedapps_v1_connected_apps_clients_SearchResponse
  property_count: 4
  slug: stytch-api-connectedapps-v1-connected-apps-clients-searchresponse
- name: api_connectedapps_v1_connected_apps_clients_secrets_RotateCancelResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotate-cancel-response
- name: api_connectedapps_v1_connected_apps_clients_secrets_RotateResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotate-response
- name: api_connectedapps_v1_connected_apps_clients_secrets_RotateStartResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotate-start-response
- name: api_connectedapps_v1_connected_apps_clients_secrets_RotateCancelRequest
  property_count: 0
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotateca
- name: api_connectedapps_v1_connected_apps_clients_secrets_RotateRequest
  property_count: 0
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotatere
- name: api_connectedapps_v1_connected_apps_clients_secrets_RotateStartRequest
  property_count: 0
  slug: stytch-api-connectedapps-v1-connected-apps-clients-secrets-rotatest
- name: api_connectedapps_v1_connected_apps_clients_UpdateRequest
  property_count: 10
  slug: stytch-api-connectedapps-v1-connected-apps-clients-update-request
- name: api_connectedapps_v1_connected_apps_clients_UpdateRequest
  property_count: 10
  slug: stytch-api-connectedapps-v1-connected-apps-clients-updaterequest
- name: api_connectedapps_v1_connected_apps_clients_UpdateResponse
  property_count: 3
  slug: stytch-api-connectedapps-v1-connected-apps-clients-updateresponse
- name: api_connectedapps_v1_ConnectedApp
  property_count: 17
  slug: stytch-api-connectedapps-v1-connectedapp
- name: api_connectedapps_v1_ConnectedAppPublic
  property_count: 5
  slug: stytch-api-connectedapps-v1-connectedapppublic
- name: api_connectedapps_v1_ConnectedAppWithClientSecret
  property_count: 17
  slug: stytch-api-connectedapps-v1-connectedappwithclientsecret
- name: api_connectedapps_v1_ConnectedAppWithNextClientSecret
  property_count: 17
  slug: stytch-api-connectedapps-v1-connectedappwithnextclientsecret
- name: api_connectedapps_v1_CreateRequestClientType
  property_count: 0
  slug: stytch-api-connectedapps-v1-createrequestclienttype
- name: api_connectedapps_v1_ResultsMetadata
  property_count: 2
  slug: stytch-api-connectedapps-v1-resultsmetadata
- name: api_consumer_rbac_v1_PolicyResponse
  property_count: 3
  slug: stytch-api-consumer-rbac-v1-policy-response
- name: api_consumer_rbac_v1_Policy
  property_count: 3
  slug: stytch-api-consumer-rbac-v1-policy
- name: api_consumer_rbac_v1_PolicyResource
  property_count: 3
  slug: stytch-api-consumer-rbac-v1-policyresource
- name: api_consumer_rbac_v1_PolicyResponse
  property_count: 3
  slug: stytch-api-consumer-rbac-v1-policyresponse
- name: api_consumer_rbac_v1_PolicyRole
  property_count: 3
  slug: stytch-api-consumer-rbac-v1-policyrole
- name: api_consumer_rbac_v1_PolicyRolePermission
  property_count: 2
  slug: stytch-api-consumer-rbac-v1-policyrolepermission
- name: api_consumer_rbac_v1_PolicyScope
  property_count: 3
  slug: stytch-api-consumer-rbac-v1-policyscope
- name: api_consumer_rbac_v1_PolicyScopePermission
  property_count: 2
  slug: stytch-api-consumer-rbac-v1-policyscopepermission
- name: api_crypto_wallet_v1_AuthenticateRequest
  property_count: 8
  slug: stytch-api-crypto-wallet-v1-authenticate-request
- name: api_crypto_wallet_v1_AuthenticateResponse
  property_count: 9
  slug: stytch-api-crypto-wallet-v1-authenticate-response
- name: api_crypto_wallet_v1_AuthenticateStartRequest
  property_count: 6
  slug: stytch-api-crypto-wallet-v1-authenticate-start-request
- name: api_crypto_wallet_v1_AuthenticateStartResponse
  property_count: 5
  slug: stytch-api-crypto-wallet-v1-authenticate-start-response
- name: api_crypto_wallet_v1_AuthenticateRequest
  property_count: 8
  slug: stytch-api-crypto-wallet-v1-authenticaterequest
- name: api_crypto_wallet_v1_AuthenticateResponse
  property_count: 9
  slug: stytch-api-crypto-wallet-v1-authenticateresponse
- name: api_crypto_wallet_v1_AuthenticateStartRequest
  property_count: 6
  slug: stytch-api-crypto-wallet-v1-authenticatestartrequest
- name: api_crypto_wallet_v1_AuthenticateStartResponse
  property_count: 5
  slug: stytch-api-crypto-wallet-v1-authenticatestartresponse
- name: api_crypto_wallet_v1_SIWEParams
  property_count: 8
  slug: stytch-api-crypto-wallet-v1-siweparams
- name: api_crypto_wallet_v1_SIWEParamsResponse
  property_count: 7
  slug: stytch-api-crypto-wallet-v1-siweparamsresponse
- name: api_debug_v1_WhoamiResponse
  property_count: 4
  slug: stytch-api-debug-v1-whoami-response
- name: api_debug_v1_WhoamiResponse
  property_count: 4
  slug: stytch-api-debug-v1-whoamiresponse
- name: api_device_history_v1_DeviceAttributeDetails
  property_count: 3
  slug: stytch-api-device-history-v1-deviceattributedetails
- name: api_device_history_v1_DeviceInfo
  property_count: 8
  slug: stytch-api-device-history-v1-deviceinfo
- name: api_discovery_v1_CreateRequestFirstPartyConnectedAppsAllowedType
  property_count: 0
  slug: stytch-api-discovery-v1-createrequestfirstpartyconnectedappsallowed
- name: api_discovery_v1_CreateRequestThirdPartyConnectedAppsAllowedType
  property_count: 0
  slug: stytch-api-discovery-v1-createrequestthirdpartyconnectedappsallowed
- name: api_discovery_v1_DiscoveredOrganization
  property_count: 5
  slug: stytch-api-discovery-v1-discoveredorganization
- name: api_discovery_v1_discovery_intermediate_sessions_ExchangeRequest
  property_count: 6
  slug: stytch-api-discovery-v1-discovery-intermediate-sessions-exchange-request
- name: api_discovery_v1_discovery_intermediate_sessions_ExchangeResponse
  property_count: 13
  slug: stytch-api-discovery-v1-discovery-intermediate-sessions-exchange-response
- name: api_discovery_v1_discovery_intermediate_sessions_ExchangeRequest
  property_count: 6
  slug: stytch-api-discovery-v1-discovery-intermediate-sessions-exchangereq
- name: api_discovery_v1_discovery_intermediate_sessions_ExchangeResponse
  property_count: 13
  slug: stytch-api-discovery-v1-discovery-intermediate-sessions-exchangeres
- name: api_discovery_v1_discovery_ListRequest
  property_count: 3
  slug: stytch-api-discovery-v1-discovery-listrequest
- name: api_discovery_v1_discovery_ListResponse
  property_count: 5
  slug: stytch-api-discovery-v1-discovery-listresponse
- name: api_discovery_v1_discovery_organizations_CreateRequest
  property_count: 25
  slug: stytch-api-discovery-v1-discovery-organizations-create-request
- name: api_discovery_v1_discovery_organizations_CreateResponse
  property_count: 13
  slug: stytch-api-discovery-v1-discovery-organizations-create-response
- name: api_discovery_v1_discovery_organizations_CreateRequest
  property_count: 25
  slug: stytch-api-discovery-v1-discovery-organizations-createrequest
- name: api_discovery_v1_discovery_organizations_CreateResponse
  property_count: 13
  slug: stytch-api-discovery-v1-discovery-organizations-createresponse
- name: api_discovery_v1_ExchangeRequestLocale
  property_count: 0
  slug: stytch-api-discovery-v1-exchangerequestlocale
- name: api_discovery_v1_Membership
  property_count: 3
  slug: stytch-api-discovery-v1-membership
- name: api_fraud_v1_AddressInformation
  property_count: 5
  slug: stytch-api-fraud-v1-addressinformation
- name: api_fraud_v1_ASNProperties
  property_count: 3
  slug: stytch-api-fraud-v1-asnproperties
- name: api_fraud_v1_BrowserProperties
  property_count: 1
  slug: stytch-api-fraud-v1-browserproperties
- name: api_fraud_v1_DomainInformation
  property_count: 2
  slug: stytch-api-fraud-v1-domaininformation
- name: api_fraud_v1_Fingerprints
  property_count: 6
  slug: stytch-api-fraud-v1-fingerprints
- name: api_fraud_v1_fraud_email_RiskResponse
  property_count: 6
  slug: stytch-api-fraud-v1-fraud-email-risk-response
- name: api_fraud_v1_fraud_email_RiskRequest
  property_count: 1
  slug: stytch-api-fraud-v1-fraud-email-riskrequest
- name: api_fraud_v1_fraud_email_RiskResponse
  property_count: 6
  slug: stytch-api-fraud-v1-fraud-email-riskresponse
- name: api_fraud_v1_fraud_fingerprint_LookupResponse
  property_count: 10
  slug: stytch-api-fraud-v1-fraud-fingerprint-lookup-response
- name: api_fraud_v1_fraud_fingerprint_LookupRequest
  property_count: 2
  slug: stytch-api-fraud-v1-fraud-fingerprint-lookuprequest
- name: api_fraud_v1_fraud_fingerprint_LookupResponse
  property_count: 10
  slug: stytch-api-fraud-v1-fraud-fingerprint-lookupresponse
- name: api_fraud_v1_fraud_rules_ListRequest
  property_count: 2
  slug: stytch-api-fraud-v1-fraud-rules-list-request
- name: api_fraud_v1_fraud_rules_ListResponse
  property_count: 4
  slug: stytch-api-fraud-v1-fraud-rules-list-response
- name: api_fraud_v1_fraud_rules_ListRequest
  property_count: 2
  slug: stytch-api-fraud-v1-fraud-rules-listrequest
- name: api_fraud_v1_fraud_rules_ListResponse
  property_count: 4
  slug: stytch-api-fraud-v1-fraud-rules-listresponse
- name: api_fraud_v1_fraud_rules_SetRequest
  property_count: 12
  slug: stytch-api-fraud-v1-fraud-rules-set-request
- name: api_fraud_v1_fraud_rules_SetResponse
  property_count: 13
  slug: stytch-api-fraud-v1-fraud-rules-set-response
- name: api_fraud_v1_fraud_rules_SetRequest
  property_count: 12
  slug: stytch-api-fraud-v1-fraud-rules-setrequest
- name: api_fraud_v1_fraud_rules_SetResponse
  property_count: 13
  slug: stytch-api-fraud-v1-fraud-rules-setresponse
- name: api_fraud_v1_fraud_verdict_reasons_ListRequest
  property_count: 1
  slug: stytch-api-fraud-v1-fraud-verdict-reasons-listrequest
- name: api_fraud_v1_fraud_verdict_reasons_ListResponse
  property_count: 3
  slug: stytch-api-fraud-v1-fraud-verdict-reasons-listresponse
- name: api_fraud_v1_fraud_verdict_reasons_OverrideRequest
  property_count: 3
  slug: stytch-api-fraud-v1-fraud-verdict-reasons-overriderequest
- name: api_fraud_v1_fraud_verdict_reasons_OverrideResponse
  property_count: 3
  slug: stytch-api-fraud-v1-fraud-verdict-reasons-overrideresponse
- name: api_fraud_v1_IPGeoProperties
  property_count: 3
  slug: stytch-api-fraud-v1-ipgeoproperties
- name: api_fraud_v1_Metadata
  property_count: 3
  slug: stytch-api-fraud-v1-metadata
- name: api_fraud_v1_NetworkProperties
  property_count: 5
  slug: stytch-api-fraud-v1-networkproperties
- name: api_fraud_v1_OverrideRequestAction
  property_count: 0
  slug: stytch-api-fraud-v1-overriderequestaction
- name: api_fraud_v1_Properties
  property_count: 2
  slug: stytch-api-fraud-v1-properties
- name: api_fraud_v1_RiskResponseAction
  property_count: 0
  slug: stytch-api-fraud-v1-riskresponseaction
- name: api_fraud_v1_Rule
  property_count: 15
  slug: stytch-api-fraud-v1-rule
- name: api_fraud_v1_RuleAction
  property_count: 0
  slug: stytch-api-fraud-v1-ruleaction
- name: api_fraud_v1_RuleType
  property_count: 0
  slug: stytch-api-fraud-v1-ruletype
- name: api_fraud_v1_Verdict
  property_count: 7
  slug: stytch-api-fraud-v1-verdict
- name: api_fraud_v1_VerdictAction
  property_count: 0
  slug: stytch-api-fraud-v1-verdictaction
- name: api_fraud_v1_VerdictReasonAction
  property_count: 5
  slug: stytch-api-fraud-v1-verdictreasonaction
- name: api_fraud_v1_VerdictReasonActionAction
  property_count: 0
  slug: stytch-api-fraud-v1-verdictreasonactionaction
- name: api_fraud_v1_VerdictReasonOverride
  property_count: 2
  slug: stytch-api-fraud-v1-verdictreasonoverride
- name: api_fraud_v1_VerdictReasonOverrideAction
  property_count: 0
  slug: stytch-api-fraud-v1-verdictreasonoverrideaction
- name: api_idp_v1_idp_oauth_AuthorizeRequest
  property_count: 13
  slug: stytch-api-idp-v1-idp-oauth-authorize-request
- name: api_idp_v1_idp_oauth_AuthorizeResponse
  property_count: 4
  slug: stytch-api-idp-v1-idp-oauth-authorize-response
- name: api_idp_v1_idp_oauth_AuthorizeStartRequest
  property_count: 8
  slug: stytch-api-idp-v1-idp-oauth-authorize-start-request
- name: api_idp_v1_idp_oauth_AuthorizeStartResponse
  property_count: 7
  slug: stytch-api-idp-v1-idp-oauth-authorize-start-response
- name: api_idp_v1_idp_oauth_AuthorizeRequest
  property_count: 13
  slug: stytch-api-idp-v1-idp-oauth-authorizerequest
- name: api_idp_v1_idp_oauth_AuthorizeResponse
  property_count: 4
  slug: stytch-api-idp-v1-idp-oauth-authorizeresponse
- name: api_idp_v1_idp_oauth_AuthorizeStartRequest
  property_count: 8
  slug: stytch-api-idp-v1-idp-oauth-authorizestartrequest
- name: api_idp_v1_idp_oauth_AuthorizeStartResponse
  property_count: 7
  slug: stytch-api-idp-v1-idp-oauth-authorizestartresponse
- name: api_idp_v1_ScopeResult
  property_count: 3
  slug: stytch-api-idp-v1-scoperesult
- name: api_impersonation_v1_AuthenticateRequest
  property_count: 1
  slug: stytch-api-impersonation-v1-authenticate-request
- name: api_impersonation_v1_AuthenticateResponse
  property_count: 7
  slug: stytch-api-impersonation-v1-authenticate-response
- name: api_impersonation_v1_AuthenticateRequest
  property_count: 1
  slug: stytch-api-impersonation-v1-authenticaterequest
- name: api_impersonation_v1_AuthenticateResponse
  property_count: 7
  slug: stytch-api-impersonation-v1-authenticateresponse
- name: api_m2m_v1_m2m_clients_CreateRequest
  property_count: 6
  slug: stytch-api-m2m-v1-m2m-clients-create-request
- name: api_m2m_v1_m2m_clients_CreateResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-create-response
- name: api_m2m_v1_m2m_clients_CreateRequest
  property_count: 6
  slug: stytch-api-m2m-v1-m2m-clients-createrequest
- name: api_m2m_v1_m2m_clients_CreateResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-createresponse
- name: api_m2m_v1_m2m_clients_DeleteResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-deleteresponse
- name: api_m2m_v1_m2m_clients_GetResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-get-response
- name: api_m2m_v1_m2m_clients_GetResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-getresponse
- name: api_m2m_v1_m2m_clients_SearchRequest
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-search-request
- name: api_m2m_v1_m2m_clients_SearchResponse
  property_count: 4
  slug: stytch-api-m2m-v1-m2m-clients-search-response
- name: api_m2m_v1_m2m_clients_SearchRequest
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-searchrequest
- name: api_m2m_v1_m2m_clients_SearchResponse
  property_count: 4
  slug: stytch-api-m2m-v1-m2m-clients-searchresponse
- name: api_m2m_v1_m2m_clients_secrets_RotateCancelResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotate-cancel-response
- name: api_m2m_v1_m2m_clients_secrets_RotateStartResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotate-start-response
- name: api_m2m_v1_m2m_clients_secrets_RotateCancelRequest
  property_count: 0
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotatecancelrequest
- name: api_m2m_v1_m2m_clients_secrets_RotateCancelResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotatecancelresponse
- name: api_m2m_v1_m2m_clients_secrets_RotateRequest
  property_count: 0
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotaterequest
- name: api_m2m_v1_m2m_clients_secrets_RotateResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotateresponse
- name: api_m2m_v1_m2m_clients_secrets_RotateStartRequest
  property_count: 0
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotatestartrequest
- name: api_m2m_v1_m2m_clients_secrets_RotateStartResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-secrets-rotatestartresponse
- name: api_m2m_v1_m2m_clients_UpdateRequest
  property_count: 5
  slug: stytch-api-m2m-v1-m2m-clients-update-request
- name: api_m2m_v1_m2m_clients_UpdateRequest
  property_count: 5
  slug: stytch-api-m2m-v1-m2m-clients-updaterequest
- name: api_m2m_v1_m2m_clients_UpdateResponse
  property_count: 3
  slug: stytch-api-m2m-v1-m2m-clients-updateresponse
- name: api_m2m_v1_M2MClient
  property_count: 8
  slug: stytch-api-m2m-v1-m2mclient
- name: api_m2m_v1_M2MClientWithClientSecret
  property_count: 9
  slug: stytch-api-m2m-v1-m2mclientwithclientsecret
- name: api_m2m_v1_M2MClientWithNextClientSecret
  property_count: 9
  slug: stytch-api-m2m-v1-m2mclientwithnextclientsecret
- name: api_m2m_v1_M2MSearchQuery
  property_count: 2
  slug: stytch-api-m2m-v1-m2msearchquery
- name: api_m2m_v1_M2MSearchQueryOperator
  property_count: 0
  slug: stytch-api-m2m-v1-m2msearchqueryoperator
- name: api_m2m_v1_ResultsMetadata
  property_count: 2
  slug: stytch-api-m2m-v1-resultsmetadata
- name: api_m2m_v1_UpdateRequestStatus
  property_count: 0
  slug: stytch-api-m2m-v1-updaterequeststatus
- name: api_magic_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-magic-v1-authenticate-request
- name: api_magic_v1_AuthenticateResponse
  property_count: 10
  slug: stytch-api-magic-v1-authenticate-response
- name: api_magic_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-magic-v1-authenticaterequest
- name: api_magic_v1_AuthenticateResponse
  property_count: 10
  slug: stytch-api-magic-v1-authenticateresponse
- name: api_magic_v1_CreateRequest
  property_count: 3
  slug: stytch-api-magic-v1-createrequest
- name: api_magic_v1_CreateResponse
  property_count: 4
  slug: stytch-api-magic-v1-createresponse
- name: api_magic_v1_InviteRequestLocale
  property_count: 0
  slug: stytch-api-magic-v1-inviterequestlocale
- name: api_magic_v1_LoginOrCreateRequestLocale
  property_count: 0
  slug: stytch-api-magic-v1-loginorcreaterequestlocale
- name: api_magic_v1_magic_links_email_InviteRequest
  property_count: 9
  slug: stytch-api-magic-v1-magic-links-email-invite-request
- name: api_magic_v1_magic_links_email_InviteRequest
  property_count: 9
  slug: stytch-api-magic-v1-magic-links-email-inviterequest
- name: api_magic_v1_magic_links_email_InviteResponse
  property_count: 4
  slug: stytch-api-magic-v1-magic-links-email-inviteresponse
- name: api_magic_v1_magic_links_email_LoginOrCreateRequest
  property_count: 11
  slug: stytch-api-magic-v1-magic-links-email-login-or-create-request
- name: api_magic_v1_magic_links_email_LoginOrCreateResponse
  property_count: 5
  slug: stytch-api-magic-v1-magic-links-email-login-or-create-response
- name: api_magic_v1_magic_links_email_LoginOrCreateRequest
  property_count: 11
  slug: stytch-api-magic-v1-magic-links-email-loginorcreaterequest
- name: api_magic_v1_magic_links_email_LoginOrCreateResponse
  property_count: 5
  slug: stytch-api-magic-v1-magic-links-email-loginorcreateresponse
- name: api_magic_v1_magic_links_email_RevokeInviteRequest
  property_count: 1
  slug: stytch-api-magic-v1-magic-links-email-revokeinviterequest
- name: api_magic_v1_magic_links_email_RevokeInviteResponse
  property_count: 2
  slug: stytch-api-magic-v1-magic-links-email-revokeinviteresponse
- name: api_magic_v1_magic_links_email_SendRequest
  property_count: 13
  slug: stytch-api-magic-v1-magic-links-email-send-request
- name: api_magic_v1_magic_links_email_SendRequest
  property_count: 13
  slug: stytch-api-magic-v1-magic-links-email-sendrequest
- name: api_magic_v1_magic_links_email_SendResponse
  property_count: 4
  slug: stytch-api-magic-v1-magic-links-email-sendresponse
- name: api_magic_v1_Options
  property_count: 2
  slug: stytch-api-magic-v1-options
- name: api_magic_v1_SendRequestLocale
  property_count: 0
  slug: stytch-api-magic-v1-sendrequestlocale
- name: api_oauth_v1_AttachRequest
  property_count: 4
  slug: stytch-api-oauth-v1-attach-request
- name: api_oauth_v1_AttachResponse
  property_count: 3
  slug: stytch-api-oauth-v1-attach-response
- name: api_oauth_v1_AttachRequest
  property_count: 4
  slug: stytch-api-oauth-v1-attachrequest
- name: api_oauth_v1_AttachResponse
  property_count: 3
  slug: stytch-api-oauth-v1-attachresponse
- name: api_oauth_v1_AuthenticateRequest
  property_count: 7
  slug: stytch-api-oauth-v1-authenticate-request
- name: api_oauth_v1_AuthenticateResponse
  property_count: 13
  slug: stytch-api-oauth-v1-authenticate-response
- name: api_oauth_v1_AuthenticateRequest
  property_count: 7
  slug: stytch-api-oauth-v1-authenticaterequest
- name: api_oauth_v1_AuthenticateResponse
  property_count: 13
  slug: stytch-api-oauth-v1-authenticateresponse
- name: api_oauth_v1_ProviderValues
  property_count: 5
  slug: stytch-api-oauth-v1-providervalues
- name: api_organization_v1_ActiveSCIMConnection
  property_count: 4
  slug: stytch-api-organization-v1-activescimconnection
- name: api_organization_v1_ActiveSSOConnection
  property_count: 3
  slug: stytch-api-organization-v1-activessoconnection
- name: api_organization_v1_ConnectedAppsResponse
  property_count: 3
  slug: stytch-api-organization-v1-connectedappsresponse
- name: api_organization_v1_CreateRequest
  property_count: 22
  slug: stytch-api-organization-v1-create-request
- name: api_organization_v1_CreateRequest
  property_count: 22
  slug: stytch-api-organization-v1-createrequest
- name: api_organization_v1_CreateRequestFirstPartyConnectedAppsAllowedType
  property_count: 0
  slug: stytch-api-organization-v1-createrequestfirstpartyconnectedappsallo
- name: api_organization_v1_CreateRequestThirdPartyConnectedAppsAllowedType
  property_count: 0
  slug: stytch-api-organization-v1-createrequestthirdpartyconnectedappsallo
- name: api_organization_v1_CreateResponse
  property_count: 3
  slug: stytch-api-organization-v1-createresponse
- name: api_organization_v1_CustomRole
  property_count: 3
  slug: stytch-api-organization-v1-customrole
- name: api_organization_v1_CustomRolePermission
  property_count: 2
  slug: stytch-api-organization-v1-customrolepermission
- name: api_organization_v1_DeleteResponse
  property_count: 3
  slug: stytch-api-organization-v1-delete-response
- name: api_organization_v1_DeleteExternalIdResponse
  property_count: 3
  slug: stytch-api-organization-v1-deleteexternalidresponse
- name: api_organization_v1_DeleteResponse
  property_count: 3
  slug: stytch-api-organization-v1-deleteresponse
- name: api_organization_v1_EmailImplicitRoleAssignment
  property_count: 2
  slug: stytch-api-organization-v1-emailimplicitroleassignment
- name: api_organization_v1_GetConnectedAppResponse
  property_count: 7
  slug: stytch-api-organization-v1-get-connected-app-response
- name: api_organization_v1_GetConnectedAppResponse
  property_count: 7
  slug: stytch-api-organization-v1-getconnectedappresponse
- name: api_organization_v1_GetResponse
  property_count: 3
  slug: stytch-api-organization-v1-getresponse
- name: api_organization_v1_GithubProviderInfo
  property_count: 4
  slug: stytch-api-organization-v1-githubproviderinfo
- name: api_organization_v1_HubspotProviderInfo
  property_count: 6
  slug: stytch-api-organization-v1-hubspotproviderinfo
- name: api_organization_v1_Member
  property_count: 27
  slug: stytch-api-organization-v1-member
- name: api_organization_v1_MemberConnectedApp
  property_count: 6
  slug: stytch-api-organization-v1-memberconnectedapp
- name: api_organization_v1_MemberRole
  property_count: 2
  slug: stytch-api-organization-v1-memberrole
- name: api_organization_v1_MemberRoleSource
  property_count: 2
  slug: stytch-api-organization-v1-memberrolesource
- name: api_organization_v1_MetricsResponse
  property_count: 3
  slug: stytch-api-organization-v1-metricsresponse
- name: api_organization_v1_OAuthRegistration
  property_count: 5
  slug: stytch-api-organization-v1-oauthregistration
- name: api_organization_v1_OIDCProviderInfo
  property_count: 7
  slug: stytch-api-organization-v1-oidcproviderinfo
- name: api_organization_v1_Organization
  property_count: 30
  slug: stytch-api-organization-v1-organization
- name: api_organization_v1_OrganizationConnectedApp
  property_count: 5
  slug: stytch-api-organization-v1-organizationconnectedapp
- name: api_organization_v1_OrganizationConnectedAppActiveMember
  property_count: 2
  slug: stytch-api-organization-v1-organizationconnectedappactivemember
- name: api_organization_v1_organizations_members_connected_apps_RevokeRequest
  property_count: 0
  slug: stytch-api-organization-v1-organizations-members-connected-apps-rev
- name: api_organization_v1_organizations_members_connected_apps_RevokeResponse
  property_count: 2
  slug: stytch-api-organization-v1-organizations-members-connected-apps-revoke-response
- name: api_organization_v1_organizations_members_CreateRequest
  property_count: 10
  slug: stytch-api-organization-v1-organizations-members-create-request
- name: api_organization_v1_organizations_members_CreateRequest
  property_count: 10
  slug: stytch-api-organization-v1-organizations-members-createrequest
- name: api_organization_v1_organizations_members_CreateResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-createresponse
- name: api_organization_v1_organizations_members_DeleteExternalIdResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-deleteexternalidre
- name: api_organization_v1_organizations_members_DeleteMFAPhoneNumberResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-deletemfaphonenumb
- name: api_organization_v1_organizations_members_DeletePasswordResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-deletepasswordresp
- name: api_organization_v1_organizations_members_DeleteResponse
  property_count: 3
  slug: stytch-api-organization-v1-organizations-members-deleteresponse
- name: api_organization_v1_organizations_members_DeleteTOTPResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-deletetotpresponse
- name: api_organization_v1_organizations_members_GetConnectedAppsResponse
  property_count: 3
  slug: stytch-api-organization-v1-organizations-members-getconnectedappsre
- name: api_organization_v1_organizations_members_GetResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-getresponse
- name: api_organization_v1_organizations_members_oauth_providers_GithubResponse
  property_count: 4
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-gi
- name: api_organization_v1_organizations_members_oauth_providers_GithubResponse
  property_count: 4
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-github-response
- name: api_organization_v1_organizations_members_oauth_providers_GoogleResponse
  property_count: 9
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-go
- name: api_organization_v1_organizations_members_oauth_providers_GoogleResponse
  property_count: 9
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-google-response
- name: api_organization_v1_organizations_members_oauth_providers_HubspotResponse
  property_count: 4
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-hu
- name: api_organization_v1_organizations_members_oauth_providers_HubspotResponse
  property_count: 4
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-hubspot-response
- name: api_organization_v1_organizations_members_oauth_providers_MicrosoftResponse
  property_count: 9
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-mi
- name: api_organization_v1_organizations_members_oauth_providers_MicrosoftResponse
  property_count: 9
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-microsoft-response
- name: api_organization_v1_organizations_members_oauth_providers_SlackResponse
  property_count: 4
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-sl
- name: api_organization_v1_organizations_members_oauth_providers_SlackResponse
  property_count: 4
  slug: stytch-api-organization-v1-organizations-members-oauth-providers-slack-response
- name: api_organization_v1_organizations_members_OIDCProvidersResponse
  property_count: 3
  slug: stytch-api-organization-v1-organizations-members-oidcprovidersrespo
- name: api_organization_v1_organizations_members_ReactivateRequest
  property_count: 0
  slug: stytch-api-organization-v1-organizations-members-reactivaterequest
- name: api_organization_v1_organizations_members_ReactivateResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-reactivateresponse
- name: api_organization_v1_organizations_members_SearchRequest
  property_count: 4
  slug: stytch-api-organization-v1-organizations-members-search-request
- name: api_organization_v1_organizations_members_SearchResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-search-response
- name: api_organization_v1_organizations_members_SearchRequest
  property_count: 4
  slug: stytch-api-organization-v1-organizations-members-searchrequest
- name: api_organization_v1_organizations_members_SearchResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-searchresponse
- name: api_organization_v1_organizations_members_StartEmailUpdateRequest
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-start-email-update-request
- name: api_organization_v1_organizations_members_StartEmailUpdateRequest
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-startemailupdatere
- name: api_organization_v1_organizations_members_UnlinkRetiredEmailResponse
  property_count: 6
  slug: stytch-api-organization-v1-organizations-members-unlink-retired-email-response
- name: api_organization_v1_organizations_members_UnlinkRetiredEmailRequest
  property_count: 2
  slug: stytch-api-organization-v1-organizations-members-unlinkretiredemail
- name: api_organization_v1_organizations_members_UpdateRequest
  property_count: 12
  slug: stytch-api-organization-v1-organizations-members-update-request
- name: api_organization_v1_organizations_members_UpdateRequest
  property_count: 12
  slug: stytch-api-organization-v1-organizations-members-updaterequest
- name: api_organization_v1_organizations_members_UpdateResponse
  property_count: 5
  slug: stytch-api-organization-v1-organizations-members-updateresponse
- name: api_organization_v1_ResultsMetadata
  property_count: 2
  slug: stytch-api-organization-v1-resultsmetadata
- name: api_organization_v1_RetiredEmail
  property_count: 2
  slug: stytch-api-organization-v1-retiredemail
- name: api_organization_v1_SCIMRegistration
  property_count: 4
  slug: stytch-api-organization-v1-scimregistration
- name: api_organization_v1_SearchRequest
  property_count: 3
  slug: stytch-api-organization-v1-search-request
- name: api_organization_v1_SearchResponse
  property_count: 4
  slug: stytch-api-organization-v1-search-response
- name: api_organization_v1_SearchQuery
  property_count: 2
  slug: stytch-api-organization-v1-searchquery
- name: api_organization_v1_SearchQueryOperator
  property_count: 0
  slug: stytch-api-organization-v1-searchqueryoperator
- name: api_organization_v1_SearchRequest
  property_count: 3
  slug: stytch-api-organization-v1-searchrequest
- name: api_organization_v1_SearchResponse
  property_count: 4
  slug: stytch-api-organization-v1-searchresponse
- name: api_organization_v1_SlackProviderInfo
  property_count: 6
  slug: stytch-api-organization-v1-slackproviderinfo
- name: api_organization_v1_SSORegistration
  property_count: 4
  slug: stytch-api-organization-v1-ssoregistration
- name: api_organization_v1_StartEmailUpdateRequestDeliveryMethod
  property_count: 0
  slug: stytch-api-organization-v1-startemailupdaterequestdeliverymethod
- name: api_organization_v1_StartEmailUpdateRequestLocale
  property_count: 0
  slug: stytch-api-organization-v1-startemailupdaterequestlocale
- name: api_organization_v1_UpdateRequest
  property_count: 24
  slug: stytch-api-organization-v1-update-request
- name: api_organization_v1_UpdateRequest
  property_count: 24
  slug: stytch-api-organization-v1-updaterequest
- name: api_organization_v1_UpdateRequestFirstPartyConnectedAppsAllowedType
  property_count: 0
  slug: stytch-api-organization-v1-updaterequestfirstpartyconnectedappsallo
- name: api_organization_v1_UpdateRequestThirdPartyConnectedAppsAllowedType
  property_count: 0
  slug: stytch-api-organization-v1-updaterequestthirdpartyconnectedappsallo
- name: api_organization_v1_UpdateResponse
  property_count: 3
  slug: stytch-api-organization-v1-updateresponse
- name: api_otp_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-otp-v1-authenticate-request
- name: api_otp_v1_AuthenticateResponse
  property_count: 10
  slug: stytch-api-otp-v1-authenticate-response
- name: api_otp_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-otp-v1-authenticaterequest
- name: api_otp_v1_AuthenticateResponse
  property_count: 10
  slug: stytch-api-otp-v1-authenticateresponse
- name: api_otp_v1_LoginOrCreateRequestLocale
  property_count: 0
  slug: stytch-api-otp-v1-loginorcreaterequestlocale
- name: api_otp_v1_otp_email_LoginOrCreateRequest
  property_count: 7
  slug: stytch-api-otp-v1-otp-email-login-or-create-request
- name: api_otp_v1_otp_email_LoginOrCreateRequest
  property_count: 7
  slug: stytch-api-otp-v1-otp-email-loginorcreaterequest
- name: api_otp_v1_otp_email_LoginOrCreateResponse
  property_count: 5
  slug: stytch-api-otp-v1-otp-email-loginorcreateresponse
- name: api_otp_v1_otp_email_SendRequest
  property_count: 9
  slug: stytch-api-otp-v1-otp-email-send-request
- name: api_otp_v1_otp_email_SendRequest
  property_count: 9
  slug: stytch-api-otp-v1-otp-email-sendrequest
- name: api_otp_v1_otp_email_SendResponse
  property_count: 4
  slug: stytch-api-otp-v1-otp-email-sendresponse
- name: api_otp_v1_otp_sms_LoginOrCreateRequest
  property_count: 5
  slug: stytch-api-otp-v1-otp-sms-login-or-create-request
- name: api_otp_v1_otp_sms_LoginOrCreateRequest
  property_count: 5
  slug: stytch-api-otp-v1-otp-sms-loginorcreaterequest
- name: api_otp_v1_otp_sms_LoginOrCreateResponse
  property_count: 5
  slug: stytch-api-otp-v1-otp-sms-loginorcreateresponse
- name: api_otp_v1_otp_sms_SendRequest
  property_count: 7
  slug: stytch-api-otp-v1-otp-sms-sendrequest
- name: api_otp_v1_otp_sms_SendResponse
  property_count: 4
  slug: stytch-api-otp-v1-otp-sms-sendresponse
- name: api_otp_v1_otp_whatsapp_LoginOrCreateRequest
  property_count: 5
  slug: stytch-api-otp-v1-otp-whatsapp-login-or-create-request
- name: api_otp_v1_otp_whatsapp_LoginOrCreateRequest
  property_count: 5
  slug: stytch-api-otp-v1-otp-whatsapp-loginorcreaterequest
- name: api_otp_v1_otp_whatsapp_LoginOrCreateResponse
  property_count: 5
  slug: stytch-api-otp-v1-otp-whatsapp-loginorcreateresponse
- name: api_otp_v1_otp_whatsapp_SendRequest
  property_count: 7
  slug: stytch-api-otp-v1-otp-whatsapp-sendrequest
- name: api_otp_v1_otp_whatsapp_SendResponse
  property_count: 4
  slug: stytch-api-otp-v1-otp-whatsapp-sendresponse
- name: api_otp_v1_SendRequestLocale
  property_count: 0
  slug: stytch-api-otp-v1-sendrequestlocale
- name: api_password_v1_Argon2Config
  property_count: 5
  slug: stytch-api-password-v1-argon2config
- name: api_password_v1_AuthenticateRequest
  property_count: 7
  slug: stytch-api-password-v1-authenticaterequest
- name: api_password_v1_AuthenticateResponse
  property_count: 8
  slug: stytch-api-password-v1-authenticateresponse
- name: api_password_v1_CreateRequest
  property_count: 8
  slug: stytch-api-password-v1-create-request
- name: api_password_v1_CreateRequest
  property_count: 8
  slug: stytch-api-password-v1-createrequest
- name: api_password_v1_CreateResponse
  property_count: 9
  slug: stytch-api-password-v1-createresponse
- name: api_password_v1_Feedback
  property_count: 3
  slug: stytch-api-password-v1-feedback
- name: api_password_v1_LUDSRequirements
  property_count: 6
  slug: stytch-api-password-v1-ludsrequirements
- name: api_password_v1_MD5Config
  property_count: 2
  slug: stytch-api-password-v1-md5config
- name: api_password_v1_MigrateRequest
  property_count: 17
  slug: stytch-api-password-v1-migrate-request
- name: api_password_v1_MigrateRequest
  property_count: 17
  slug: stytch-api-password-v1-migraterequest
- name: api_password_v1_MigrateRequestHashType
  property_count: 0
  slug: stytch-api-password-v1-migraterequesthashtype
- name: api_password_v1_MigrateResponse
  property_count: 6
  slug: stytch-api-password-v1-migrateresponse
- name: api_password_v1_passwords_email_ResetRequest
  property_count: 10
  slug: stytch-api-password-v1-passwords-email-reset-request
- name: api_password_v1_passwords_email_ResetResponse
  property_count: 8
  slug: stytch-api-password-v1-passwords-email-reset-response
- name: api_password_v1_passwords_email_ResetStartRequest
  property_count: 8
  slug: stytch-api-password-v1-passwords-email-reset-start-request
- name: api_password_v1_passwords_email_ResetRequest
  property_count: 10
  slug: stytch-api-password-v1-passwords-email-resetrequest
- name: api_password_v1_passwords_email_ResetResponse
  property_count: 8
  slug: stytch-api-password-v1-passwords-email-resetresponse
- name: api_password_v1_passwords_email_ResetStartRequest
  property_count: 8
  slug: stytch-api-password-v1-passwords-email-resetstartrequest
- name: api_password_v1_passwords_email_ResetStartResponse
  property_count: 4
  slug: stytch-api-password-v1-passwords-email-resetstartresponse
- name: api_password_v1_passwords_existing_password_ResetRequest
  property_count: 8
  slug: stytch-api-password-v1-passwords-existing-password-reset-request
- name: api_password_v1_passwords_existing_password_ResetResponse
  property_count: 8
  slug: stytch-api-password-v1-passwords-existing-password-reset-response
- name: api_password_v1_passwords_existing_password_ResetRequest
  property_count: 8
  slug: stytch-api-password-v1-passwords-existing-password-resetrequest
- name: api_password_v1_passwords_existing_password_ResetResponse
  property_count: 8
  slug: stytch-api-password-v1-passwords-existing-password-resetresponse
- name: api_password_v1_passwords_session_ResetRequest
  property_count: 6
  slug: stytch-api-password-v1-passwords-session-reset-request
- name: api_password_v1_passwords_session_ResetRequest
  property_count: 6
  slug: stytch-api-password-v1-passwords-session-resetrequest
- name: api_password_v1_passwords_session_ResetResponse
  property_count: 8
  slug: stytch-api-password-v1-passwords-session-resetresponse
- name: api_password_v1_PBKDF2Config
  property_count: 4
  slug: stytch-api-password-v1-pbkdf2config
- name: api_password_v1_ResetStartRequestLocale
  property_count: 0
  slug: stytch-api-password-v1-resetstartrequestlocale
- name: api_password_v1_ScryptConfig
  property_count: 5
  slug: stytch-api-password-v1-scryptconfig
- name: api_password_v1_SHA1Config
  property_count: 2
  slug: stytch-api-password-v1-sha1config
- name: api_password_v1_SHA512Config
  property_count: 2
  slug: stytch-api-password-v1-sha512config
- name: api_password_v1_StrengthCheckRequest
  property_count: 2
  slug: stytch-api-password-v1-strengthcheckrequest
- name: api_password_v1_StrengthCheckResponse
  property_count: 8
  slug: stytch-api-password-v1-strengthcheckresponse
- name: api_project_v1_MetricsResponse
  property_count: 4
  slug: stytch-api-project-v1-metrics-response
- name: api_project_v1_MetricsResponse
  property_count: 4
  slug: stytch-api-project-v1-metricsresponse
- name: api_project_v1_ProjectMetric
  property_count: 2
  slug: stytch-api-project-v1-projectmetric
- name: api_project_v1_ProjectMetricMetricType
  property_count: 0
  slug: stytch-api-project-v1-projectmetricmetrictype
- name: api_session_v1_AmazonOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-amazonoauthfactor
- name: api_session_v1_AppleOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-appleoauthfactor
- name: api_session_v1_AttestRequest
  property_count: 7
  slug: stytch-api-session-v1-attest-request
- name: api_session_v1_AttestRequest
  property_count: 7
  slug: stytch-api-session-v1-attestrequest
- name: api_session_v1_AttestResponse
  property_count: 8
  slug: stytch-api-session-v1-attestresponse
- name: api_session_v1_AuthenticateRequest
  property_count: 5
  slug: stytch-api-session-v1-authenticaterequest
- name: api_session_v1_AuthenticateResponse
  property_count: 7
  slug: stytch-api-session-v1-authenticateresponse
- name: api_session_v1_AuthenticationFactor
  property_count: 46
  slug: stytch-api-session-v1-authenticationfactor
- name: api_session_v1_AuthenticationFactorDeliveryMethod
  property_count: 0
  slug: stytch-api-session-v1-authenticationfactordeliverymethod
- name: api_session_v1_AuthenticationFactorType
  property_count: 0
  slug: stytch-api-session-v1-authenticationfactortype
- name: api_session_v1_AuthenticatorAppFactor
  property_count: 1
  slug: stytch-api-session-v1-authenticatorappfactor
- name: api_session_v1_AuthorizationCheck
  property_count: 2
  slug: stytch-api-session-v1-authorizationcheck
- name: api_session_v1_AuthorizationVerdict
  property_count: 2
  slug: stytch-api-session-v1-authorizationverdict
- name: api_session_v1_BiometricFactor
  property_count: 1
  slug: stytch-api-session-v1-biometricfactor
- name: api_session_v1_BitbucketOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-bitbucketoauthfactor
- name: api_session_v1_CoinbaseOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-coinbaseoauthfactor
- name: api_session_v1_CryptoWalletFactor
  property_count: 3
  slug: stytch-api-session-v1-cryptowalletfactor
- name: api_session_v1_DiscordOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-discordoauthfactor
- name: api_session_v1_EmailFactor
  property_count: 2
  slug: stytch-api-session-v1-emailfactor
- name: api_session_v1_EmbeddableMagicLinkFactor
  property_count: 1
  slug: stytch-api-session-v1-embeddablemagiclinkfactor
- name: api_session_v1_ExchangeAccessTokenRequest
  property_count: 4
  slug: stytch-api-session-v1-exchangeaccesstokenrequest
- name: api_session_v1_ExchangeAccessTokenResponse
  property_count: 8
  slug: stytch-api-session-v1-exchangeaccesstokenresponse
- name: api_session_v1_FacebookOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-facebookoauthfactor
- name: api_session_v1_FigmaOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-figmaoauthfactor
- name: api_session_v1_GetJWKSResponse
  property_count: 3
  slug: stytch-api-session-v1-getjwksresponse
- name: api_session_v1_GetResponse
  property_count: 3
  slug: stytch-api-session-v1-getresponse
- name: api_session_v1_GithubOAuthExchangeFactor
  property_count: 1
  slug: stytch-api-session-v1-githuboauthexchangefactor
- name: api_session_v1_GithubOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-githuboauthfactor
- name: api_session_v1_GitLabOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-gitlaboauthfactor
- name: api_session_v1_GoogleOAuthExchangeFactor
  property_count: 1
  slug: stytch-api-session-v1-googleoauthexchangefactor
- name: api_session_v1_GoogleOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-googleoauthfactor
- name: api_session_v1_HubspotOAuthExchangeFactor
  property_count: 1
  slug: stytch-api-session-v1-hubspotoauthexchangefactor
- name: api_session_v1_HubspotOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-hubspotoauthfactor
- name: api_session_v1_ImpersonatedFactor
  property_count: 2
  slug: stytch-api-session-v1-impersonatedfactor
- name: api_session_v1_InstagramOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-instagramoauthfactor
- name: api_session_v1_JWK
  property_count: 9
  slug: stytch-api-session-v1-jwk
- name: api_session_v1_LinkedInOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-linkedinoauthfactor
- name: api_session_v1_MicrosoftOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-microsoftoauthfactor
- name: api_session_v1_MigrateRequest
  property_count: 4
  slug: stytch-api-session-v1-migraterequest
- name: api_session_v1_MigrateResponse
  property_count: 8
  slug: stytch-api-session-v1-migrateresponse
- name: api_session_v1_OAuthAccessTokenExchangeFactor
  property_count: 1
  slug: stytch-api-session-v1-oauthaccesstokenexchangefactor
- name: api_session_v1_OIDCSSOFactor
  property_count: 3
  slug: stytch-api-session-v1-oidcssofactor
- name: api_session_v1_PhoneNumberFactor
  property_count: 2
  slug: stytch-api-session-v1-phonenumberfactor
- name: api_session_v1_RecoveryCodeFactor
  property_count: 1
  slug: stytch-api-session-v1-recoverycodefactor
- name: api_session_v1_RevokeRequest
  property_count: 3
  slug: stytch-api-session-v1-revokerequest
- name: api_session_v1_RevokeResponse
  property_count: 2
  slug: stytch-api-session-v1-revokeresponse
- name: api_session_v1_SalesforceOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-salesforceoauthfactor
- name: api_session_v1_SAMLSSOFactor
  property_count: 3
  slug: stytch-api-session-v1-samlssofactor
- name: api_session_v1_Session
  property_count: 9
  slug: stytch-api-session-v1-session
- name: api_session_v1_ShopifyOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-shopifyoauthfactor
- name: api_session_v1_SlackOAuthExchangeFactor
  property_count: 1
  slug: stytch-api-session-v1-slackoauthexchangefactor
- name: api_session_v1_SlackOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-slackoauthfactor
- name: api_session_v1_SnapchatOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-snapchatoauthfactor
- name: api_session_v1_SpotifyOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-spotifyoauthfactor
- name: api_session_v1_SteamOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-steamoauthfactor
- name: api_session_v1_TikTokOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-tiktokoauthfactor
- name: api_session_v1_TrustedAuthTokenFactor
  property_count: 1
  slug: stytch-api-session-v1-trustedauthtokenfactor
- name: api_session_v1_TwitchOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-twitchoauthfactor
- name: api_session_v1_TwitterOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-twitteroauthfactor
- name: api_session_v1_WebAuthnFactor
  property_count: 3
  slug: stytch-api-session-v1-webauthnfactor
- name: api_session_v1_YahooOAuthFactor
  property_count: 3
  slug: stytch-api-session-v1-yahoooauthfactor
- name: api_sso_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-sso-v1-authenticate-request
- name: api_sso_v1_AuthenticateResponse
  property_count: 15
  slug: stytch-api-sso-v1-authenticate-response
- name: api_sso_v1_AuthenticateRequest
  property_count: 9
  slug: stytch-api-sso-v1-authenticaterequest
- name: api_sso_v1_AuthenticateRequestLocale
  property_count: 0
  slug: stytch-api-sso-v1-authenticaterequestlocale
- name: api_sso_v1_AuthenticateResponse
  property_count: 15
  slug: stytch-api-sso-v1-authenticateresponse
- name: api_sso_v1_Connection
  property_count: 8
  slug: stytch-api-sso-v1-connection
- name: api_sso_v1_ConnectionImplicitRoleAssignment
  property_count: 1
  slug: stytch-api-sso-v1-connectionimplicitroleassignment
- name: api_sso_v1_CreateConnectionRequestIdentityProvider
  property_count: 0
  slug: stytch-api-sso-v1-createconnectionrequestidentityprovider
- name: api_sso_v1_DeleteConnectionResponse
  property_count: 3
  slug: stytch-api-sso-v1-deleteconnectionresponse
- name: api_sso_v1_EncryptionPrivateKey
  property_count: 3
  slug: stytch-api-sso-v1-encryptionprivatekey
- name: api_sso_v1_GetConnectionsResponse
  property_count: 5
  slug: stytch-api-sso-v1-get-connections-response
- name: api_sso_v1_GetConnectionsResponse
  property_count: 5
  slug: stytch-api-sso-v1-getconnectionsresponse
- name: api_sso_v1_GroupImplicitRoleAssignment
  property_count: 2
  slug: stytch-api-sso-v1-groupimplicitroleassignment
- name: api_sso_v1_OIDCConnection
  property_count: 15
  slug: stytch-api-sso-v1-oidcconnection
- name: api_sso_v1_SAMLConnection
  property_count: 20
  slug: stytch-api-sso-v1-samlconnection
- name: api_sso_v1_SAMLConnectionImplicitRoleAssignment
  property_count: 1
  slug: stytch-api-sso-v1-samlconnectionimplicitroleassignment
- name: api_sso_v1_SAMLGroupImplicitRoleAssignment
  property_count: 2
  slug: stytch-api-sso-v1-samlgroupimplicitroleassignment
- name: api_sso_v1_sso_external_CreateConnectionRequest
  property_count: 5
  slug: stytch-api-sso-v1-sso-external-createconnectionrequest
- name: api_sso_v1_sso_external_CreateConnectionResponse
  property_count: 3
  slug: stytch-api-sso-v1-sso-external-createconnectionresponse
- name: api_sso_v1_sso_external_UpdateConnectionRequest
  property_count: 3
  slug: stytch-api-sso-v1-sso-external-update-connection-request
- name: api_sso_v1_sso_external_UpdateConnectionRequest
  property_count: 3
  slug: stytch-api-sso-v1-sso-external-updateconnectionrequest
- name: api_sso_v1_sso_external_UpdateConnectionResponse
  property_count: 3
  slug: stytch-api-sso-v1-sso-external-updateconnectionresponse
- name: api_sso_v1_sso_oidc_CreateConnectionRequest
  property_count: 2
  slug: stytch-api-sso-v1-sso-oidc-createconnectionrequest
- name: api_sso_v1_sso_oidc_CreateConnectionResponse
  property_count: 3
  slug: stytch-api-sso-v1-sso-oidc-createconnectionresponse
- name: api_sso_v1_sso_oidc_UpdateConnectionRequest
  property_count: 11
  slug: stytch-api-sso-v1-sso-oidc-update-connection-request
- name: api_sso_v1_sso_oidc_UpdateConnectionRequest
  property_count: 11
  slug: stytch-api-sso-v1-sso-oidc-updateconnectionrequest
- name: api_sso_v1_sso_oidc_UpdateConnectionResponse
  property_count: 4
  slug: stytch-api-sso-v1-sso-oidc-updateconnectionresponse
- name: api_sso_v1_sso_saml_CreateConnectionRequest
  property_count: 2
  slug: stytch-api-sso-v1-sso-saml-createconnectionrequest
- name: api_sso_v1_sso_saml_CreateConnectionResponse
  property_count: 3
  slug: stytch-api-sso-v1-sso-saml-createconnectionresponse
- name: api_sso_v1_sso_saml_DeleteEncryptionPrivateKeyResponse
  property_count: 3
  slug: stytch-api-sso-v1-sso-saml-deleteencryptionprivatekeyresponse
- name: api_sso_v1_sso_saml_DeleteVerificationCertificateResponse
  property_count: 3
  slug: stytch-api-sso-v1-sso-saml-deleteverificationcertificateresponse
- name: api_sso_v1_sso_saml_UpdateConnectionRequest
  property_count: 15
  slug: stytch-api-sso-v1-sso-saml-update-connection-request
- name: api_sso_v1_sso_saml_UpdateByURLRequest
  property_count: 1
  slug: stytch-api-sso-v1-sso-saml-updatebyurlrequest
- name: api_sso_v1_sso_saml_UpdateByURLResponse
  property_count: 3
  slug: stytch-api-sso-v1-sso-saml-updatebyurlresponse
- name: api_sso_v1_sso_saml_UpdateConnectionRequest
  property_count: 15
  slug: stytch-api-sso-v1-sso-saml-updateconnectionrequest
- name: api_sso_v1_sso_saml_UpdateConnectionResponse
  property_count: 3
  slug: stytch-api-sso-v1-sso-saml-updateconnectionresponse
- name: api_sso_v1_UpdateConnectionRequestIdentityProvider
  property_count: 0
  slug: stytch-api-sso-v1-updateconnectionrequestidentityprovider
- name: api_sso_v1_X509Certificate
  property_count: 6
  slug: stytch-api-sso-v1-x509certificate
- name: api_totp_v1_AuthenticateRequest
  property_count: 7
  slug: stytch-api-totp-v1-authenticate-request
- name: api_totp_v1_AuthenticateResponse
  property_count: 9
  slug: stytch-api-totp-v1-authenticate-response
- name: api_totp_v1_AuthenticateRequest
  property_count: 7
  slug: stytch-api-totp-v1-authenticaterequest
- name: api_totp_v1_AuthenticateResponse
  property_count: 9
  slug: stytch-api-totp-v1-authenticateresponse
- name: api_totp_v1_CreateResponse
  property_count: 8
  slug: stytch-api-totp-v1-create-response
- name: api_totp_v1_CreateRequest
  property_count: 2
  slug: stytch-api-totp-v1-createrequest
- name: api_totp_v1_CreateResponse
  property_count: 8
  slug: stytch-api-totp-v1-createresponse
- name: api_totp_v1_RecoverRequest
  property_count: 7
  slug: stytch-api-totp-v1-recover-request
- name: api_totp_v1_RecoverResponse
  property_count: 9
  slug: stytch-api-totp-v1-recover-response
- name: api_totp_v1_RecoverRequest
  property_count: 7
  slug: stytch-api-totp-v1-recoverrequest
- name: api_totp_v1_RecoverResponse
  property_count: 9
  slug: stytch-api-totp-v1-recoverresponse
- name: api_totp_v1_RecoveryCodesResponse
  property_count: 4
  slug: stytch-api-totp-v1-recovery-codes-response
- name: api_totp_v1_RecoveryCodesRequest
  property_count: 1
  slug: stytch-api-totp-v1-recoverycodesrequest
- name: api_totp_v1_RecoveryCodesResponse
  property_count: 4
  slug: stytch-api-totp-v1-recoverycodesresponse
- name: api_totp_v1_TOTP
  property_count: 3
  slug: stytch-api-totp-v1-totp
- name: api_user_v1_BiometricRegistration
  property_count: 2
  slug: stytch-api-user-v1-biometricregistration
- name: api_user_v1_ConnectedAppsResponse
  property_count: 3
  slug: stytch-api-user-v1-connectedappsresponse
- name: api_user_v1_CreateRequest
  property_count: 9
  slug: stytch-api-user-v1-create-request
- name: api_user_v1_CreateResponse
  property_count: 7
  slug: stytch-api-user-v1-create-response
- name: api_user_v1_CreateRequest
  property_count: 9
  slug: stytch-api-user-v1-createrequest
- name: api_user_v1_CreateResponse
  property_count: 7
  slug: stytch-api-user-v1-createresponse
- name: api_user_v1_CryptoWallet
  property_count: 4
  slug: stytch-api-user-v1-cryptowallet
- name: api_user_v1_DeleteBiometricRegistrationResponse
  property_count: 4
  slug: stytch-api-user-v1-deletebiometricregistrationresponse
- name: api_user_v1_DeleteCryptoWalletResponse
  property_count: 4
  slug: stytch-api-user-v1-deletecryptowalletresponse
- name: api_user_v1_DeleteEmailResponse
  property_count: 4
  slug: stytch-api-user-v1-deleteemailresponse
- name: api_user_v1_DeleteExternalIdResponse
  property_count: 4
  slug: stytch-api-user-v1-deleteexternalidresponse
- name: api_user_v1_DeleteOAuthRegistrationResponse
  property_count: 4
  slug: stytch-api-user-v1-deleteoauthregistrationresponse
- name: api_user_v1_DeletePasswordResponse
  property_count: 4
  slug: stytch-api-user-v1-deletepasswordresponse
- name: api_user_v1_DeletePhoneNumberResponse
  property_count: 4
  slug: stytch-api-user-v1-deletephonenumberresponse
- name: api_user_v1_DeleteResponse
  property_count: 3
  slug: stytch-api-user-v1-deleteresponse
- name: api_user_v1_DeleteTOTPResponse
  property_count: 4
  slug: stytch-api-user-v1-deletetotpresponse
- name: api_user_v1_DeleteWebAuthnRegistrationResponse
  property_count: 4
  slug: stytch-api-user-v1-deletewebauthnregistrationresponse
- name: api_user_v1_Email
  property_count: 3
  slug: stytch-api-user-v1-email
- name: api_user_v1_ExchangePrimaryFactorRequest
  property_count: 2
  slug: stytch-api-user-v1-exchangeprimaryfactorrequest
- name: api_user_v1_ExchangePrimaryFactorResponse
  property_count: 4
  slug: stytch-api-user-v1-exchangeprimaryfactorresponse
- name: api_user_v1_GetResponse
  property_count: 21
  slug: stytch-api-user-v1-get-response
- name: api_user_v1_GetResponse
  property_count: 21
  slug: stytch-api-user-v1-getresponse
- name: api_user_v1_Name
  property_count: 3
  slug: stytch-api-user-v1-name
- name: api_user_v1_OAuthProvider
  property_count: 5
  slug: stytch-api-user-v1-oauthprovider
- name: api_user_v1_Password
  property_count: 2
  slug: stytch-api-user-v1-password
- name: api_user_v1_PhoneNumber
  property_count: 3
  slug: stytch-api-user-v1-phonenumber
- name: api_user_v1_ResultsMetadata
  property_count: 2
  slug: stytch-api-user-v1-resultsmetadata
- name: api_user_v1_RevokeRequest
  property_count: 0
  slug: stytch-api-user-v1-revokerequest
- name: api_user_v1_RevokeResponse
  property_count: 2
  slug: stytch-api-user-v1-revokeresponse
- name: api_user_v1_SearchRequest
  property_count: 3
  slug: stytch-api-user-v1-search-request
- name: api_user_v1_SearchRequest
  property_count: 3
  slug: stytch-api-user-v1-searchrequest
- name: api_user_v1_SearchResponse
  property_count: 4
  slug: stytch-api-user-v1-searchresponse
- name: api_user_v1_SearchUsersQuery
  property_count: 2
  slug: stytch-api-user-v1-searchusersquery
- name: api_user_v1_SearchUsersQueryOperator
  property_count: 0
  slug: stytch-api-user-v1-searchusersqueryoperator
- name: api_user_v1_TOTP
  property_count: 2
  slug: stytch-api-user-v1-totp
- name: api_user_v1_UpdateRequest
  property_count: 6
  slug: stytch-api-user-v1-update-request
- name: api_user_v1_UpdateResponse
  property_count: 7
  slug: stytch-api-user-v1-update-response
- name: api_user_v1_UpdateRequest
  property_count: 6
  slug: stytch-api-user-v1-updaterequest
- name: api_user_v1_UpdateResponse
  property_count: 7
  slug: stytch-api-user-v1-updateresponse
- name: api_user_v1_User
  property_count: 19
  slug: stytch-api-user-v1-user
- name: api_user_v1_UserConnectedApp
  property_count: 6
  slug: stytch-api-user-v1-userconnectedapp
- name: api_user_v1_WebAuthnRegistration
  property_count: 6
  slug: stytch-api-user-v1-webauthnregistration
- name: api_webauthn_v1_AuthenticateRequest
  property_count: 6
  slug: stytch-api-webauthn-v1-authenticate-request
- name: api_webauthn_v1_AuthenticateResponse
  property_count: 9
  slug: stytch-api-webauthn-v1-authenticate-response
- name: api_webauthn_v1_AuthenticateStartRequest
  property_count: 4
  slug: stytch-api-webauthn-v1-authenticate-start-request
- name: api_webauthn_v1_AuthenticateRequest
  property_count: 6
  slug: stytch-api-webauthn-v1-authenticaterequest
- name: api_webauthn_v1_AuthenticateResponse
  property_count: 9
  slug: stytch-api-webauthn-v1-authenticateresponse
- name: api_webauthn_v1_AuthenticateStartRequest
  property_count: 4
  slug: stytch-api-webauthn-v1-authenticatestartrequest
- name: api_webauthn_v1_AuthenticateStartResponse
  property_count: 4
  slug: stytch-api-webauthn-v1-authenticatestartresponse
- name: api_webauthn_v1_ListCredentialsResponse
  property_count: 3
  slug: stytch-api-webauthn-v1-listcredentialsresponse
- name: api_webauthn_v1_RegisterRequest
  property_count: 7
  slug: stytch-api-webauthn-v1-register-request
- name: api_webauthn_v1_RegisterResponse
  property_count: 9
  slug: stytch-api-webauthn-v1-register-response
- name: api_webauthn_v1_RegisterStartRequest
  property_count: 9
  slug: stytch-api-webauthn-v1-register-start-request
- name: api_webauthn_v1_RegisterRequest
  property_count: 7
  slug: stytch-api-webauthn-v1-registerrequest
- name: api_webauthn_v1_RegisterResponse
  property_count: 9
  slug: stytch-api-webauthn-v1-registerresponse
- name: api_webauthn_v1_RegisterStartRequest
  property_count: 9
  slug: stytch-api-webauthn-v1-registerstartrequest
- name: api_webauthn_v1_RegisterStartResponse
  property_count: 4
  slug: stytch-api-webauthn-v1-registerstartresponse
- name: api_webauthn_v1_UpdateRequest
  property_count: 1
  slug: stytch-api-webauthn-v1-updaterequest
- name: api_webauthn_v1_UpdateResponse
  property_count: 3
  slug: stytch-api-webauthn-v1-updateresponse
- name: api_webauthn_v1_WebAuthnCredential
  property_count: 4
  slug: stytch-api-webauthn-v1-webauthncredential
- name: Stytch Connected App (OAuth Client)
  property_count: 13
  slug: stytch-connected-app
- name: Stytch M2M Client
  property_count: 9
  slug: stytch-m2m-client
- name: Stytch B2B Member
  property_count: 13
  slug: stytch-member
- name: Stytch B2B Organization
  property_count: 11
  slug: stytch-organization
- name: pwa_application_v3_CreateRequest
  property_count: 3
  slug: stytch-pwa-application-v3-create-request
- name: pwa_application_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-application-v3-create-response
- name: pwa_application_v3_CreateRequest
  property_count: 3
  slug: stytch-pwa-application-v3-createrequest
- name: pwa_application_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-application-v3-createresponse
- name: pwa_application_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-application-v3-delete-response
- name: pwa_application_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-application-v3-deleteresponse
- name: pwa_application_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-application-v3-get-all-response
- name: pwa_application_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-application-v3-get-response
- name: pwa_application_v3_GetAllRequest
  property_count: 0
  slug: stytch-pwa-application-v3-getallrequest
- name: pwa_application_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-application-v3-getallresponse
- name: pwa_application_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-application-v3-getrequest
- name: pwa_application_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-application-v3-getresponse
- name: pwa_application_v3_Project
  property_count: 4
  slug: stytch-pwa-application-v3-project
- name: pwa_application_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-application-v3-update-response
- name: pwa_application_v3_UpdateRequest
  property_count: 1
  slug: stytch-pwa-application-v3-updaterequest
- name: pwa_application_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-application-v3-updateresponse
- name: pwa_country_code_allowlist_v3_GetAllowedSMSCountryCodesResponse
  property_count: 3
  slug: stytch-pwa-country-code-allowlist-v3-get-allowed-smscountry-codes-response
- name: pwa_country_code_allowlist_v3_GetAllowedWhatsAppCountryCodesResponse
  property_count: 3
  slug: stytch-pwa-country-code-allowlist-v3-get-allowed-whats-app-country-codes-response
- name: pwa_country_code_allowlist_v3_GetAllowedSMSCountryCodesRequest
  property_count: 0
  slug: stytch-pwa-country-code-allowlist-v3-getallowedsmscountrycodesreque
- name: pwa_country_code_allowlist_v3_GetAllowedSMSCountryCodesResponse
  property_count: 3
  slug: stytch-pwa-country-code-allowlist-v3-getallowedsmscountrycodesrespo
- name: pwa_country_code_allowlist_v3_GetAllowedWhatsAppCountryCodesRequest
  property_count: 0
  slug: stytch-pwa-country-code-allowlist-v3-getallowedwhatsappcountrycodes
- name: pwa_country_code_allowlist_v3_SetAllowedSMSCountryCodesRequest
  property_count: 1
  slug: stytch-pwa-country-code-allowlist-v3-set-allowed-smscountry-codes-request
- name: pwa_country_code_allowlist_v3_SetAllowedSMSCountryCodesResponse
  property_count: 3
  slug: stytch-pwa-country-code-allowlist-v3-set-allowed-smscountry-codes-response
- name: pwa_country_code_allowlist_v3_SetAllowedWhatsAppCountryCodesRequest
  property_count: 1
  slug: stytch-pwa-country-code-allowlist-v3-set-allowed-whats-app-country-codes-request
- name: pwa_country_code_allowlist_v3_SetAllowedWhatsAppCountryCodesResponse
  property_count: 3
  slug: stytch-pwa-country-code-allowlist-v3-set-allowed-whats-app-country-codes-response
- name: pwa_country_code_allowlist_v3_SetAllowedSMSCountryCodesRequest
  property_count: 1
  slug: stytch-pwa-country-code-allowlist-v3-setallowedsmscountrycodesreque
- name: pwa_country_code_allowlist_v3_SetAllowedSMSCountryCodesResponse
  property_count: 3
  slug: stytch-pwa-country-code-allowlist-v3-setallowedsmscountrycodesrespo
- name: pwa_country_code_allowlist_v3_SetAllowedWhatsAppCountryCodesRequest
  property_count: 1
  slug: stytch-pwa-country-code-allowlist-v3-setallowedwhatsappcountrycodes
- name: pwa_email_template_v3_CreateRequest
  property_count: 5
  slug: stytch-pwa-email-template-v3-create-request
- name: pwa_email_template_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-create-response
- name: pwa_email_template_v3_CreateRequest
  property_count: 5
  slug: stytch-pwa-email-template-v3-createrequest
- name: pwa_email_template_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-createresponse
- name: pwa_email_template_v3_CustomHTMLCustomization
  property_count: 4
  slug: stytch-pwa-email-template-v3-customhtmlcustomization
- name: pwa_email_template_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-email-template-v3-deleteresponse
- name: pwa_email_template_v3_EmailTemplate
  property_count: 5
  slug: stytch-pwa-email-template-v3-emailtemplate
- name: pwa_email_template_v3_FontFamily
  property_count: 0
  slug: stytch-pwa-email-template-v3-fontfamily
- name: pwa_email_template_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-get-all-response
- name: pwa_email_template_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-get-response
- name: pwa_email_template_v3_GetAllRequest
  property_count: 0
  slug: stytch-pwa-email-template-v3-getallrequest
- name: pwa_email_template_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-getallresponse
- name: pwa_email_template_v3_GetDefaultRequest
  property_count: 0
  slug: stytch-pwa-email-template-v3-getdefaultrequest
- name: pwa_email_template_v3_GetDefaultResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-getdefaultresponse
- name: pwa_email_template_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-email-template-v3-getrequest
- name: pwa_email_template_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-getresponse
- name: pwa_email_template_v3_PrebuiltCustomization
  property_count: 5
  slug: stytch-pwa-email-template-v3-prebuiltcustomization
- name: pwa_email_template_v3_SenderInformation
  property_count: 5
  slug: stytch-pwa-email-template-v3-senderinformation
- name: pwa_email_template_v3_SetDefaultRequest
  property_count: 1
  slug: stytch-pwa-email-template-v3-setdefaultrequest
- name: pwa_email_template_v3_SetDefaultResponse
  property_count: 2
  slug: stytch-pwa-email-template-v3-setdefaultresponse
- name: pwa_email_template_v3_TemplateType
  property_count: 0
  slug: stytch-pwa-email-template-v3-templatetype
- name: pwa_email_template_v3_TextAlignment
  property_count: 0
  slug: stytch-pwa-email-template-v3-textalignment
- name: pwa_email_template_v3_UnsetDefaultResponse
  property_count: 2
  slug: stytch-pwa-email-template-v3-unsetdefaultresponse
- name: pwa_email_template_v3_UpdateRequest
  property_count: 4
  slug: stytch-pwa-email-template-v3-update-request
- name: pwa_email_template_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-update-response
- name: pwa_email_template_v3_UpdateRequest
  property_count: 4
  slug: stytch-pwa-email-template-v3-updaterequest
- name: pwa_email_template_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-email-template-v3-updateresponse
- name: pwa_environment_v3_CreateRequest
  property_count: 12
  slug: stytch-pwa-environment-v3-create-request
- name: pwa_environment_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-create-response
- name: pwa_environment_v3_CreateRequest
  property_count: 12
  slug: stytch-pwa-environment-v3-createrequest
- name: pwa_environment_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-createresponse
- name: pwa_environment_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-environment-v3-deleteresponse
- name: pwa_environment_v3_Environment
  property_count: 17
  slug: stytch-pwa-environment-v3-environment
- name: pwa_environment_v3_EnvironmentType
  property_count: 0
  slug: stytch-pwa-environment-v3-environmenttype
- name: pwa_environment_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-get-all-response
- name: pwa_environment_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-get-response
- name: pwa_environment_v3_GetAllRequest
  property_count: 0
  slug: stytch-pwa-environment-v3-getallrequest
- name: pwa_environment_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-getallresponse
- name: pwa_environment_v3_GetMetricsRequest
  property_count: 0
  slug: stytch-pwa-environment-v3-getmetricsrequest
- name: pwa_environment_v3_GetMetricsResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-getmetricsresponse
- name: pwa_environment_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-environment-v3-getrequest
- name: pwa_environment_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-getresponse
- name: pwa_environment_v3_Metrics
  property_count: 4
  slug: stytch-pwa-environment-v3-metrics
- name: pwa_environment_v3_UpdateRequest
  property_count: 11
  slug: stytch-pwa-environment-v3-update-request
- name: pwa_environment_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-update-response
- name: pwa_environment_v3_UpdateRequest
  property_count: 11
  slug: stytch-pwa-environment-v3-updaterequest
- name: pwa_environment_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-environment-v3-updateresponse
- name: pwa_event_log_streaming_v3_CreateRequest
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-create-request
- name: pwa_event_log_streaming_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-create-response
- name: pwa_event_log_streaming_v3_CreateRequest
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-createrequest
- name: pwa_event_log_streaming_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-createresponse
- name: pwa_event_log_streaming_v3_DatadogConfig
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-datadogconfig
- name: pwa_event_log_streaming_v3_DatadogConfigMasked
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-datadogconfigmasked
- name: pwa_event_log_streaming_v3_DatadogSite
  property_count: 0
  slug: stytch-pwa-event-log-streaming-v3-datadogsite
- name: pwa_event_log_streaming_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-delete-response
- name: pwa_event_log_streaming_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-deleteresponse
- name: pwa_event_log_streaming_v3_DestinationConfig
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-destinationconfig
- name: pwa_event_log_streaming_v3_DestinationConfigMasked
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-destinationconfigmasked
- name: pwa_event_log_streaming_v3_DestinationType
  property_count: 0
  slug: stytch-pwa-event-log-streaming-v3-destinationtype
- name: pwa_event_log_streaming_v3_DisableResponse
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-disable-response
- name: pwa_event_log_streaming_v3_DisableRequest
  property_count: 0
  slug: stytch-pwa-event-log-streaming-v3-disablerequest
- name: pwa_event_log_streaming_v3_DisableResponse
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-disableresponse
- name: pwa_event_log_streaming_v3_EnableRequest
  property_count: 0
  slug: stytch-pwa-event-log-streaming-v3-enablerequest
- name: pwa_event_log_streaming_v3_EnableResponse
  property_count: 2
  slug: stytch-pwa-event-log-streaming-v3-enableresponse
- name: pwa_event_log_streaming_v3_EventLogStreaming
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-eventlogstreaming
- name: pwa_event_log_streaming_v3_EventLogStreamingMasked
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-eventlogstreamingmasked
- name: pwa_event_log_streaming_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-get-response
- name: pwa_event_log_streaming_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-event-log-streaming-v3-getrequest
- name: pwa_event_log_streaming_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-getresponse
- name: pwa_event_log_streaming_v3_GrafanaLokiConfig
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-grafanalokiconfig
- name: pwa_event_log_streaming_v3_GrafanaLokiConfigMasked
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-grafanalokiconfigmasked
- name: pwa_event_log_streaming_v3_StreamingStatus
  property_count: 0
  slug: stytch-pwa-event-log-streaming-v3-streamingstatus
- name: pwa_event_log_streaming_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-update-response
- name: pwa_event_log_streaming_v3_UpdateRequest
  property_count: 1
  slug: stytch-pwa-event-log-streaming-v3-updaterequest
- name: pwa_event_log_streaming_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-event-log-streaming-v3-updateresponse
- name: pwa_jwt_template_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-jwt-template-v3-get-response
- name: pwa_jwt_template_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-jwt-template-v3-getrequest
- name: pwa_jwt_template_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-jwt-template-v3-getresponse
- name: pwa_jwt_template_v3_JWTTemplate
  property_count: 3
  slug: stytch-pwa-jwt-template-v3-jwttemplate
- name: pwa_jwt_template_v3_SetRequest
  property_count: 2
  slug: stytch-pwa-jwt-template-v3-set-request
- name: pwa_jwt_template_v3_SetResponse
  property_count: 3
  slug: stytch-pwa-jwt-template-v3-set-response
- name: pwa_jwt_template_v3_SetRequest
  property_count: 2
  slug: stytch-pwa-jwt-template-v3-setrequest
- name: pwa_jwt_template_v3_SetResponse
  property_count: 3
  slug: stytch-pwa-jwt-template-v3-setresponse
- name: pwa_password_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-password-v3-getrequest
- name: pwa_password_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-password-v3-getresponse
- name: pwa_password_v3_PasswordStrengthConfig
  property_count: 6
  slug: stytch-pwa-password-v3-passwordstrengthconfig
- name: pwa_password_v3_SetRequest
  property_count: 6
  slug: stytch-pwa-password-v3-setrequest
- name: pwa_password_v3_SetResponse
  property_count: 3
  slug: stytch-pwa-password-v3-setresponse
- name: pwa_public_token_v3_CreateRequest
  property_count: 0
  slug: stytch-pwa-public-token-v3-create-request
- name: pwa_public_token_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-public-token-v3-create-response
- name: pwa_public_token_v3_CreateRequest
  property_count: 0
  slug: stytch-pwa-public-token-v3-createrequest
- name: pwa_public_token_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-public-token-v3-createresponse
- name: pwa_public_token_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-public-token-v3-delete-response
- name: pwa_public_token_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-public-token-v3-deleteresponse
- name: pwa_public_token_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-public-token-v3-get-all-response
- name: pwa_public_token_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-public-token-v3-get-response
- name: pwa_public_token_v3_GetAllRequest
  property_count: 0
  slug: stytch-pwa-public-token-v3-getallrequest
- name: pwa_public_token_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-public-token-v3-getallresponse
- name: pwa_public_token_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-public-token-v3-getrequest
- name: pwa_public_token_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-public-token-v3-getresponse
- name: pwa_public_token_v3_PublicToken
  property_count: 2
  slug: stytch-pwa-public-token-v3-publictoken
- name: pwa_rbac_v3_DefaultRole
  property_count: 1
  slug: stytch-pwa-rbac-v3-defaultrole
- name: pwa_rbac_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-rbac-v3-get-response
- name: pwa_rbac_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-rbac-v3-getrequest
- name: pwa_rbac_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-rbac-v3-getresponse
- name: pwa_rbac_v3_Permission
  property_count: 2
  slug: stytch-pwa-rbac-v3-permission
- name: pwa_rbac_v3_Policy
  property_count: 7
  slug: stytch-pwa-rbac-v3-policy
- name: pwa_rbac_v3_Resource
  property_count: 3
  slug: stytch-pwa-rbac-v3-resource
- name: pwa_rbac_v3_Role
  property_count: 3
  slug: stytch-pwa-rbac-v3-role
- name: pwa_rbac_v3_Scope
  property_count: 3
  slug: stytch-pwa-rbac-v3-scope
- name: pwa_rbac_v3_SetRequest
  property_count: 6
  slug: stytch-pwa-rbac-v3-set-request
- name: pwa_rbac_v3_SetResponse
  property_count: 3
  slug: stytch-pwa-rbac-v3-set-response
- name: pwa_rbac_v3_SetRequest
  property_count: 6
  slug: stytch-pwa-rbac-v3-setrequest
- name: pwa_rbac_v3_SetResponse
  property_count: 3
  slug: stytch-pwa-rbac-v3-setresponse
- name: pwa_redirect_url_v3_CreateRequest
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-create-request
- name: pwa_redirect_url_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-create-response
- name: pwa_redirect_url_v3_CreateRequest
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-createrequest
- name: pwa_redirect_url_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-createresponse
- name: pwa_redirect_url_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-redirect-url-v3-deleteresponse
- name: pwa_redirect_url_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-get-all-response
- name: pwa_redirect_url_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-get-response
- name: pwa_redirect_url_v3_GetAllRequest
  property_count: 0
  slug: stytch-pwa-redirect-url-v3-getallrequest
- name: pwa_redirect_url_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-getallresponse
- name: pwa_redirect_url_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-redirect-url-v3-getrequest
- name: pwa_redirect_url_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-getresponse
- name: pwa_redirect_url_v3_RedirectUrl
  property_count: 2
  slug: stytch-pwa-redirect-url-v3-redirecturl
- name: pwa_redirect_url_v3_RedirectUrlType
  property_count: 0
  slug: stytch-pwa-redirect-url-v3-redirecturltype
- name: pwa_redirect_url_v3_UpdateRequest
  property_count: 2
  slug: stytch-pwa-redirect-url-v3-update-request
- name: pwa_redirect_url_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-update-response
- name: pwa_redirect_url_v3_UpdateRequest
  property_count: 2
  slug: stytch-pwa-redirect-url-v3-updaterequest
- name: pwa_redirect_url_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-redirect-url-v3-updateresponse
- name: pwa_redirect_url_v3_UrlType
  property_count: 2
  slug: stytch-pwa-redirect-url-v3-urltype
- name: pwa_sdk_v3_AuthorizedB2BDomain
  property_count: 2
  slug: stytch-pwa-sdk-v3-authorizedb2bdomain
- name: pwa_sdk_v3_B2BBasicConfig
  property_count: 5
  slug: stytch-pwa-sdk-v3-b2bbasicconfig
- name: pwa_sdk_v3_B2BConfig
  property_count: 10
  slug: stytch-pwa-sdk-v3-b2bconfig
- name: pwa_sdk_v3_B2BCookiesConfig
  property_count: 1
  slug: stytch-pwa-sdk-v3-b2bcookiesconfig
- name: pwa_sdk_v3_B2BCookiesConfigHttpOnly
  property_count: 0
  slug: stytch-pwa-sdk-v3-b2bcookiesconfighttponly
- name: pwa_sdk_v3_B2BDFPPAConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-b2bdfppaconfig
- name: pwa_sdk_v3_B2BMagicLinksConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-b2bmagiclinksconfig
- name: pwa_sdk_v3_B2BOAuthConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-b2boauthconfig
- name: pwa_sdk_v3_B2BOTPsConfig
  property_count: 3
  slug: stytch-pwa-sdk-v3-b2botpsconfig
- name: pwa_sdk_v3_B2BPasswordsConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-b2bpasswordsconfig
- name: pwa_sdk_v3_B2BSessionsConfig
  property_count: 1
  slug: stytch-pwa-sdk-v3-b2bsessionsconfig
- name: pwa_sdk_v3_B2BSSOConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-b2bssoconfig
- name: pwa_sdk_v3_B2BTOTPsConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-b2btotpsconfig
- name: pwa_sdk_v3_ConsumerBasicConfig
  property_count: 3
  slug: stytch-pwa-sdk-v3-consumerbasicconfig
- name: pwa_sdk_v3_ConsumerBiometricsConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-consumerbiometricsconfig
- name: pwa_sdk_v3_ConsumerConfig
  property_count: 12
  slug: stytch-pwa-sdk-v3-consumerconfig
- name: pwa_sdk_v3_ConsumerCookiesConfig
  property_count: 1
  slug: stytch-pwa-sdk-v3-consumercookiesconfig
- name: pwa_sdk_v3_ConsumerCookiesConfigHttpOnly
  property_count: 0
  slug: stytch-pwa-sdk-v3-consumercookiesconfighttponly
- name: pwa_sdk_v3_ConsumerCryptoWalletsConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-consumercryptowalletsconfig
- name: pwa_sdk_v3_ConsumerDFPPAConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-consumerdfppaconfig
- name: pwa_sdk_v3_ConsumerMagicLinksConfig
  property_count: 3
  slug: stytch-pwa-sdk-v3-consumermagiclinksconfig
- name: pwa_sdk_v3_ConsumerOAuthConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-consumeroauthconfig
- name: pwa_sdk_v3_ConsumerOTPsConfig
  property_count: 7
  slug: stytch-pwa-sdk-v3-consumerotpsconfig
- name: pwa_sdk_v3_ConsumerPasswordsConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-consumerpasswordsconfig
- name: pwa_sdk_v3_ConsumerSessionsConfig
  property_count: 1
  slug: stytch-pwa-sdk-v3-consumersessionsconfig
- name: pwa_sdk_v3_ConsumerTOTPsConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-consumertotpsconfig
- name: pwa_sdk_v3_ConsumerWebAuthnConfig
  property_count: 2
  slug: stytch-pwa-sdk-v3-consumerwebauthnconfig
- name: pwa_sdk_v3_DFPPAOnChallengeAction
  property_count: 0
  slug: stytch-pwa-sdk-v3-dfppaonchallengeaction
- name: pwa_sdk_v3_DFPPASetting
  property_count: 0
  slug: stytch-pwa-sdk-v3-dfppasetting
- name: pwa_sdk_v3_GetB2BConfigResponse
  property_count: 3
  slug: stytch-pwa-sdk-v3-get-b2-bconfig-response
- name: pwa_sdk_v3_GetConsumerConfigResponse
  property_count: 3
  slug: stytch-pwa-sdk-v3-get-consumer-config-response
- name: pwa_sdk_v3_GetB2BConfigRequest
  property_count: 0
  slug: stytch-pwa-sdk-v3-getb2bconfigrequest
- name: pwa_sdk_v3_GetB2BConfigResponse
  property_count: 3
  slug: stytch-pwa-sdk-v3-getb2bconfigresponse
- name: pwa_sdk_v3_GetConsumerConfigRequest
  property_count: 0
  slug: stytch-pwa-sdk-v3-getconsumerconfigrequest
- name: pwa_sdk_v3_GetConsumerConfigResponse
  property_count: 3
  slug: stytch-pwa-sdk-v3-getconsumerconfigresponse
- name: pwa_sdk_v3_SetB2BConfigRequest
  property_count: 1
  slug: stytch-pwa-sdk-v3-set-b2-bconfig-request
- name: pwa_sdk_v3_SetB2BConfigResponse
  property_count: 3
  slug: stytch-pwa-sdk-v3-set-b2-bconfig-response
- name: pwa_sdk_v3_SetConsumerConfigRequest
  property_count: 1
  slug: stytch-pwa-sdk-v3-set-consumer-config-request
- name: pwa_sdk_v3_SetConsumerConfigResponse
  property_count: 3
  slug: stytch-pwa-sdk-v3-set-consumer-config-response
- name: pwa_sdk_v3_SetB2BConfigRequest
  property_count: 1
  slug: stytch-pwa-sdk-v3-setb2bconfigrequest
- name: pwa_sdk_v3_SetB2BConfigResponse
  property_count: 3
  slug: stytch-pwa-sdk-v3-setb2bconfigresponse
- name: pwa_sdk_v3_SetConsumerConfigRequest
  property_count: 1
  slug: stytch-pwa-sdk-v3-setconsumerconfigrequest
- name: pwa_sdk_v3_SetConsumerConfigResponse
  property_count: 3
  slug: stytch-pwa-sdk-v3-setconsumerconfigresponse
- name: pwa_sdk_v3_SMSAutofillMetadata
  property_count: 3
  slug: stytch-pwa-sdk-v3-smsautofillmetadata
- name: pwa_sdk_v3_SMSAutofillMetadataMetadataType
  property_count: 0
  slug: stytch-pwa-sdk-v3-smsautofillmetadatametadatatype
- name: pwa_secret_v3_CreateRequest
  property_count: 0
  slug: stytch-pwa-secret-v3-create-request
- name: pwa_secret_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-secret-v3-create-response
- name: pwa_secret_v3_CreateRequest
  property_count: 0
  slug: stytch-pwa-secret-v3-createrequest
- name: pwa_secret_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-secret-v3-createresponse
- name: pwa_secret_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-secret-v3-delete-response
- name: pwa_secret_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-secret-v3-deleteresponse
- name: pwa_secret_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-secret-v3-get-all-response
- name: pwa_secret_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-secret-v3-get-response
- name: pwa_secret_v3_GetAllRequest
  property_count: 0
  slug: stytch-pwa-secret-v3-getallrequest
- name: pwa_secret_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-secret-v3-getallresponse
- name: pwa_secret_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-secret-v3-getrequest
- name: pwa_secret_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-secret-v3-getresponse
- name: pwa_secret_v3_MaskedSecret
  property_count: 4
  slug: stytch-pwa-secret-v3-maskedsecret
- name: pwa_secret_v3_Secret
  property_count: 3
  slug: stytch-pwa-secret-v3-secret
- name: pwa_trusted_token_profile_v3_CreatePEMFileResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-create-pemfile-response
- name: pwa_trusted_token_profile_v3_CreateRequest
  property_count: 8
  slug: stytch-pwa-trusted-token-profile-v3-create-request
- name: pwa_trusted_token_profile_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-create-response
- name: pwa_trusted_token_profile_v3_CreatePEMFileRequest
  property_count: 1
  slug: stytch-pwa-trusted-token-profile-v3-createpemfilerequest
- name: pwa_trusted_token_profile_v3_CreatePEMFileResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-createpemfileresponse
- name: pwa_trusted_token_profile_v3_CreateRequest
  property_count: 8
  slug: stytch-pwa-trusted-token-profile-v3-createrequest
- name: pwa_trusted_token_profile_v3_CreateResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-createresponse
- name: pwa_trusted_token_profile_v3_DeletePEMFileResponse
  property_count: 2
  slug: stytch-pwa-trusted-token-profile-v3-deletepemfileresponse
- name: pwa_trusted_token_profile_v3_DeleteResponse
  property_count: 2
  slug: stytch-pwa-trusted-token-profile-v3-deleteresponse
- name: pwa_trusted_token_profile_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-get-all-response
- name: pwa_trusted_token_profile_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-get-response
- name: pwa_trusted_token_profile_v3_GetAllRequest
  property_count: 0
  slug: stytch-pwa-trusted-token-profile-v3-getallrequest
- name: pwa_trusted_token_profile_v3_GetAllResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-getallresponse
- name: pwa_trusted_token_profile_v3_GetPEMFileRequest
  property_count: 0
  slug: stytch-pwa-trusted-token-profile-v3-getpemfilerequest
- name: pwa_trusted_token_profile_v3_GetPEMFileResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-getpemfileresponse
- name: pwa_trusted_token_profile_v3_GetRequest
  property_count: 0
  slug: stytch-pwa-trusted-token-profile-v3-getrequest
- name: pwa_trusted_token_profile_v3_GetResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-getresponse
- name: pwa_trusted_token_profile_v3_PEMFile
  property_count: 2
  slug: stytch-pwa-trusted-token-profile-v3-pemfile
- name: pwa_trusted_token_profile_v3_PublicKeyType
  property_count: 0
  slug: stytch-pwa-trusted-token-profile-v3-publickeytype
- name: pwa_trusted_token_profile_v3_TrustedTokenProfile
  property_count: 9
  slug: stytch-pwa-trusted-token-profile-v3-trustedtokenprofile
- name: pwa_trusted_token_profile_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-update-response
- name: pwa_trusted_token_profile_v3_UpdateRequest
  property_count: 6
  slug: stytch-pwa-trusted-token-profile-v3-updaterequest
- name: pwa_trusted_token_profile_v3_UpdateResponse
  property_count: 3
  slug: stytch-pwa-trusted-token-profile-v3-updateresponse
- name: Stytch Consumer User
  property_count: 9
  slug: stytch-user
json_structures:
- name: Stytch Connected App Structure
  property_count: 4
  slug: stytch-connected-app-structure
- name: Stytch Session Structure
  property_count: 8
  slug: stytch-session-structure
- name: Stytch Structure
  property_count: 0
  slug: stytch-structure
jsonld:
- class_count: 6
  name: Stytch Context
  property_count: 30
  slug: stytch-context
layout: provider
mcp_servers:
- description: Stytch-hosted MCP server for managing Stytch projects, API keys, project settings and project data from an AI assistant. Distinct from the documentation MCP server at stytch.com/docs/mcp (mcp/stytch-m
  name: Stytch MCP Server
  slug: stytch-mcp-server
- description: Remote MCP server at stytch.com requiring OAuth.
  name: Stytch Docs MCP Server
  slug: stytch-docs-mcp-server
- description: ''
  name: Example consumer MCP server (open source)
  slug: example-consumer-mcp-server-open-source
modified: '2026-09-16'
name: Stytch
nav: Providers
network: true
overview: 'Stytch publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Application API, B2B IDP API, B2B Impersonation API, and 44 more. Tagged areas include Authentication, Identity, Passwordless, Security, and B2B.


  The Stytch catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Stytch''s developer surface includes changelog, sandbox, getting-started guide, authentication, documentation, API reference, signup flow, and 110 more developer resources.'
plans:
- name: Stytch Plans Pricing
  plan_count: 3
  slug: stytch-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: Stytch Rate Limits
  slug: stytch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stytch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: stytch-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Stytch API Rules
  rule_count: 14
  severity_counts:
    error: 4
    hint: 4
    info: 0
    warn: 6
  slug: stytch-rules
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 67.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.9
  coverage:
    artifact_dirs: 49
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 45.5
    contract_quality: 78.2
    developer_ergonomics: 90.1
    discoverability: 80.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.5
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/stytch/stytch-2026-06-20T194631.png
security:
- kind: authentication
  name: Stytch Authentication
  slug: stytch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stytch Domain Security
  slug: stytch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: stytch-organizations-create-update-get-member
  slug: stytch-organizations-create-update-get-member
  url: https://artifacts.apis.io/stytch/skills/stytch-organizations-create-update-get-member.md
- name: stytch-session-authenticate-and-get
  slug: stytch-session-authenticate-and-get
  url: https://artifacts.apis.io/stytch/skills/stytch-session-authenticate-and-get.md
- name: stytch-user-create-and-retrieve
  slug: stytch-user-create-and-retrieve
  url: https://artifacts.apis.io/stytch/skills/stytch-user-create-and-retrieve.md
slug: stytch
tags:
- Authentication
- Identity
- Passwordless
- Security
- B2B
- Connected Apps
- MCP
- AI Agents
- Developer Tools
- Identity Federation
- OpenID Connect
website: https://stytch.com
---
