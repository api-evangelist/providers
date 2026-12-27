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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 291
  human_in_the_loop: 11
  name: Auth0 Agentic Access
  operation_count: 495
  slug: auth0-agentic-access
  summary_line: 495 operations · 291 acting · 11 human-in-the-loop
api_count: 5
apis:
- description: User self-service endpoints for managing authentication factors and account settings. Recently extended with ACR enforcement for sensitive scopes.
  name: Auth0 My Account API
  slug: auth0-my-account-api
- description: Organization-scoped endpoints for B2B customers to manage their own Organizations — IdP configuration, SCIM provisioning, and Home Realm Discovery.
  name: Auth0 My Organization API
  slug: auth0-my-organization-api
- description: Identity and authorization product line for AI agents. Bundles Token Vault (delegated API credentials for Google/GitHub/Slack etc.), asynchronous authorization (human-in-the-loop), Fine-Grained Author
  name: Auth0 for AI Agents
  slug: auth0-for-ai-agents
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The actions API from Auth0 — 16 operation(s) for actions.
  name: Auth0 Actions API
  phrasing_intents:
  - id: get_actions
    intent: List Actions in the tenant
    question: Which Actions do I have that run on the post-login trigger?
  - id: post_action
    intent: Create a new Action
    question: How do I write a custom Action that runs during login?
  - id: get_action_versions
    intent: List an Action's deployed versions
    question: What is the deployment history of one of my Actions?
  - id: get_action_version
    intent: Get one specific version of an Action
    question: What code was running in a particular earlier version of my Action?
  - id: post_deploy_draft_version
    intent: Roll an Action back to an earlier version
    question: How do I roll back an Action after a bad deploy?
  - id: get_action
    intent: Get an Action's details
    question: What triggers, runtime and code does a given Action have?
  - id: delete_action
    intent: Delete an Action and all its versions
    question: Why can't I delete an Action that's still bound to a trigger?
  - id: patch_action
    intent: Edit an Action's draft code or settings
    question: Will editing an Action's code affect live logins before I deploy it?
  phrasing_ops: 24
  slug: auth0-actions-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The anomaly API from Auth0 — 1 operation(s) for anomaly.
  name: Auth0 Anomaly API
  phrasing_intents:
  - id: get_ips_by_id
    intent: Check if an IP is blocked for suspicious activity
    question: Is a particular IP address being throttled because of suspicious login attempts?
  - id: delete_ips_by_id
    intent: Unblock an IP blocked for suspicious activity
    question: How do I lift a suspicious IP throttling block on an address?
  phrasing_ops: 2
  slug: auth0-anomaly-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Assertions API from Auth0 — 1 operation(s) for assertions.
  name: Auth0 Assertions API
  phrasing_intents:
  - id: ReadAssertions
    intent: Read the test assertions for an authorization model
    question: What test assertions are stored for a fine-grained authorization model?
  - id: WriteAssertions
    intent: Save test assertions for an authorization model
    question: How do I record expected allow/deny results to test my authorization model?
  phrasing_ops: 2
  slug: auth0-assertions-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The attack-protection API from Auth0 — 5 operation(s) for attack-protection.
  name: Auth0 Attack Protection API
  phrasing_intents:
  - id: get_bot-detection
    intent: Get bot detection settings
    question: What bot detection level is my tenant using?
  - id: patch_bot-detection
    intent: Update bot detection settings
    question: How do I raise the bot detection level for logins?
  - id: get_breached-password-detection
    intent: Get breached password detection settings
    question: Is breached password detection enabled on my tenant?
  - id: patch_breached-password-detection
    intent: Update breached password detection
    question: How do I turn on breached password detection?
  - id: get_brute-force-protection
    intent: Get brute-force protection settings
    question: How many failed login attempts trigger brute-force protection?
  - id: patch_brute-force-protection
    intent: Update brute-force protection
    question: Can I change the maximum failed attempts before an account is blocked?
  - id: get_captcha
    intent: Get the CAPTCHA configuration
    question: Which CAPTCHA provider is active on my login pages?
  - id: patch_captcha
    intent: Change the CAPTCHA provider or settings
    question: How do I switch the login CAPTCHA to hCaptcha or reCAPTCHA Enterprise?
  phrasing_ops: 10
  slug: auth0-attack-protection-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Authorization Models API from Auth0 — 2 operation(s) for authorization models.
  name: Auth0 Authorization Models API
  phrasing_intents:
  - id: ReadAuthorizationModels
    intent: List a store's authorization models
    question: What versions of the authorization model exist for my FGA store?
  - id: WriteAuthorizationModel
    intent: Create a new authorization model version
    question: How do I publish a new authorization model with my type definitions?
  - id: ReadAuthorizationModel
    intent: Get one authorization model version
    question: What type definitions are in a specific version of my authorization model?
  phrasing_ops: 3
  slug: auth0-authorization-models-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Authorize User API from Auth0 — 1 operation(s) for authorize user.
  name: Auth0 Authorize User API
  phrasing_intents:
  - id: authorize
    intent: Start a user login via the authorize endpoint
    question: How do I send users to log in with the authorization code flow and PKCE?
  phrasing_ops: 1
  slug: auth0-authorize-user-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The AuthZenService API from Auth0 — 6 operation(s) for authzenservice.
  name: Auth0 AuthZenService API
  phrasing_intents:
  - id: GetConfiguration
    intent: Get a store's AuthZEN PDP configuration
    question: Which AuthZEN endpoints and capabilities does my store's policy decision point support?
  - id: Evaluation
    intent: Decide if a subject may act on a resource
    question: Can I ask the AuthZEN endpoint whether one user may perform an action on a resource?
  - id: Evaluations
    intent: Run a batch of AuthZEN access evaluations
    question: Can I check many subject-action-resource combinations in one AuthZEN request?
  - id: ActionSearch
    intent: Find actions a subject can take on a resource
    question: What can a given user do with this document?
  - id: ResourceSearch
    intent: Find resources a subject can access
    question: Which documents can a user read?
  - id: SubjectSearch
    intent: Find subjects with access to a resource
    question: Who can read this document?
  phrasing_ops: 6
  slug: auth0-authzenservice-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The branding API from Auth0 — 12 operation(s) for branding.
  name: Auth0 Branding API
  phrasing_intents:
  - id: get_branding
    intent: Get tenant branding settings
    question: What logo, colors and favicon is my login page currently using?
  - id: patch_branding
    intent: Update tenant branding settings
    question: How do I change the logo shown on the hosted login page?
  - id: get_branding_phone_providers
    intent: List configured phone providers
    question: Which SMS phone providers are configured for my tenant?
  - id: create_phone_provider
    intent: Configure a phone messaging provider
    question: How do I set up an SMS provider for MFA and passwordless texts?
  - id: get_phone_provider
    intent: Get a phone provider's details
    question: Can I see the configuration of one phone provider by ID?
  - id: delete_phone_provider
    intent: Delete a phone provider
    question: How do I remove the configured SMS provider?
  - id: update_phone_provider
    intent: Update a phone provider
    question: Can I rotate the credentials of my existing SMS provider?
  - id: try_phone_provider
    intent: Send a test message through a phone provider
    question: Can I send a test SMS to check my phone provider works?
  phrasing_ops: 23
  slug: auth0-branding-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The client-grants API from Auth0 — 3 operation(s) for client-grants.
  name: Auth0 Client Grants API
  phrasing_intents:
  - id: get_client-grants
    intent: List client grants between apps and APIs
    question: Which machine-to-machine applications have been granted access to my API?
  - id: post_client-grants
    intent: Grant an application access to an API
    question: How do I authorize a machine-to-machine app to call my API with the client credentials flow?
  - id: get_client-grant
    intent: Get one client grant
    question: Which scopes does a specific client grant include?
  - id: delete_client-grants_by_id
    intent: Remove an application's access to an API
    question: How do I stop a machine-to-machine app from getting tokens for my API?
  - id: patch_client-grants_by_id
    intent: Change the scopes or org usage of a client grant
    question: Can I add or remove scopes on an existing client grant?
  - id: get_client-grant-organizations
    intent: List organizations tied to a client grant
    question: Which organizations are associated with a given client grant?
  phrasing_ops: 6
  slug: auth0-client-grants-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The clients API from Auth0 — 8 operation(s) for clients.
  name: Auth0 Clients API
  phrasing_intents:
  - id: get_clients
    intent: List applications in a tenant
    question: Which applications are registered in my tenant?
  - id: post_clients
    intent: Create an application
    question: How do I register a new application for login?
  - id: post_clients_cimd_preview
    intent: Preview a Client ID Metadata Document
    question: Can I validate a Client ID Metadata Document before registering it?
  - id: post_clients_cimd_register
    intent: Register or update a CIMD client
    question: How do I register a client from its Client ID Metadata Document URL?
  - id: get_credentials
    intent: List an application's credentials
    question: Which credentials, like public keys or certificates, does an application have?
  - id: post_credentials
    intent: Add a credential to an application
    question: How do I upload a public key for Private Key JWT authentication?
  - id: get_credentials_by_credential_id
    intent: Get one application credential
    question: Can I inspect one specific credential on an application?
  - id: delete_credentials_by_credential_id
    intent: Delete an application credential
    question: How do I remove an old public key from an application?
  phrasing_ops: 14
  slug: auth0-clients-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The connection-profiles API from Auth0 — 4 operation(s) for connection-profiles.
  name: Auth0 Connection Profiles API
  phrasing_intents:
  - id: get_connection-profiles
    intent: List connection profiles
    question: Which connection profiles exist in my tenant?
  - id: post_connection-profiles
    intent: Create a connection profile
    question: How do I create a connection profile to standardize new enterprise connections?
  - id: get_connection_profile_templates
    intent: List connection profile templates
    question: What connection profile templates are available to start from?
  - id: get_connection_profile_template
    intent: Get a connection profile template
    question: Can I look at what one connection profile template contains?
  - id: get_connection-profiles_by_id
    intent: Get a connection profile
    question: Can I see the details of one connection profile I created?
  - id: delete_connection-profiles_by_id
    intent: Delete a connection profile
    question: How do I delete a connection profile?
  - id: patch_connection-profiles_by_id
    intent: Update a connection profile
    question: Can I rename an existing connection profile or change its features?
  phrasing_ops: 7
  slug: auth0-connection-profiles-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The connections API from Auth0 — 15 operation(s) for connections.
  name: Auth0 Connections API
  phrasing_intents:
  - id: get_connections
    intent: List identity connections in the tenant
    question: Which identity provider connections are set up in my Auth0 tenant?
  - id: post_connections
    intent: Create an identity connection
    question: How do I add a new database or social login connection?
  - id: get_connections_by_id
    intent: Get a connection's configuration
    question: What options and identity provider settings does a specific connection have?
  - id: delete_connections_by_id
    intent: Delete a connection
    question: What happens to users when I delete a connection?
  - id: patch_connections_by_id
    intent: Update a connection's settings
    question: Does updating a connection's options replace the whole options object?
  - id: get_connection_clients
    intent: List applications that use a connection
    question: Which applications have a given connection enabled?
  - id: patch_clients
    intent: Change which applications use a connection
    question: Can I enable or disable a connection for several applications at once?
  - id: get_directory-provisioning
    intent: Get a connection's directory provisioning setup
    question: How is directory provisioning configured for one connection?
  phrasing_ops: 28
  slug: auth0-connections-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The connections-directory-provisionings API from Auth0 — 1 operation(s) for connections-directory-provisionings.
  name: Auth0 Connections Directory Provisionings API
  phrasing_intents:
  - id: get_connections-directory-provisionings
    intent: List directory provisioning configs across the tenant
    question: Which connections in my Auth0 tenant have directory provisioning configured?
  phrasing_ops: 1
  slug: auth0-connections-directory-provisionings-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The connections-scim-configurations API from Auth0 — 1 operation(s) for connections-scim-configurations.
  name: Auth0 Connections SCIM Configurations API
  phrasing_intents:
  - id: get_connections-scim-configurations
    intent: List SCIM configurations across connections
    question: Which connections in my tenant have SCIM provisioning configured?
  phrasing_ops: 1
  slug: auth0-connections-scim-configurations-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The custom-domains API from Auth0 — 5 operation(s) for custom-domains.
  name: Auth0 Custom Domains API
  phrasing_intents:
  - id: get_custom-domains
    intent: List custom domains
    question: Which custom domains are configured for my tenant?
  - id: post_custom-domains
    intent: Add a new custom domain
    question: How do I serve my login page from my own domain like login.example.com?
  - id: get_default
    intent: Get the tenant's default domain
    question: Which domain is the default for my tenant right now?
  - id: patch_default
    intent: Set the default custom domain
    question: How do I make one of my custom domains the default for emails and links?
  - id: get_custom-domains_by_id
    intent: Get a custom domain's configuration and status
    question: Has my custom domain finished verification yet?
  - id: delete_custom-domains_by_id
    intent: Delete a custom domain
    question: How do I stop serving login from a custom domain?
  - id: patch_custom-domains_by_id
    intent: Update a custom domain's TLS or client IP header
    question: Can I change the TLS policy on an existing custom domain?
  - id: post_test_domain
    intent: Test a custom domain
    question: Is there a way to run a test against my custom domain to see if it is serving correctly?
  phrasing_ops: 9
  slug: auth0-custom-domains-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The DB Connections API from Auth0 — 1 operation(s) for db connections.
  name: Auth0 DB Connections API
  phrasing_intents:
  - id: dbconnections_change_password
    intent: Send a password reset email
    question: How do I email a user a link to reset their password?
  - id: dbconnections_signup
    intent: Sign up a new user to a database connection
    question: Can I create a user account from my own signup form with an email and password?
  phrasing_ops: 2
  slug: auth0-db-connections-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Deprecated > Authenticate API from Auth0 — 2 operation(s) for deprecated > authenticate.
  name: Auth0 Deprecated > Authenticate API
  phrasing_intents:
  - id: oauth_access_token
    intent: Log in with a social provider's access token (deprecated)
    question: Can I exchange a social provider's access token for Auth0 tokens using the old deprecated endpoint?
  - id: tokeninfo
    intent: Get a user profile from an ID token (deprecated)
    question: Can I validate an ID token's signature and expiry and get back the user's profile?
  phrasing_ops: 2
  slug: auth0-deprecated-authenticate-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Deprecated > Delegated Authentication API from Auth0 — 1 operation(s) for deprecated > delegated authentication.
  name: Auth0 Deprecated > Delegated Authentication API
  phrasing_intents:
  - id: delegation
    intent: Get a delegation token (deprecated)
    question: Can I still exchange a refresh token for a new id_token through delegation?
  phrasing_ops: 1
  slug: auth0-deprecated-delegated-authentication-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Deprecated > Impersonation API from Auth0 — 1 operation(s) for deprecated > impersonation.
  name: Auth0 Deprecated > Impersonation API
  phrasing_intents:
  - id: impersonate
    intent: Get a URL to log in as another user
    question: How can a support admin log in as a user to troubleshoot their account?
  phrasing_ops: 1
  slug: auth0-deprecated-impersonation-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Deprecated > Link Accounts API from Auth0 — 1 operation(s) for deprecated > link accounts.
  name: Auth0 Deprecated > Link Accounts API
  phrasing_intents:
  - id: unlink
    intent: Unlink a user account (deprecated)
    question: Can I still unlink a secondary identity with the old Authentication API endpoint?
  phrasing_ops: 1
  slug: auth0-deprecated-link-accounts-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Deprecated > Passwordless API from Auth0 — 2 operation(s) for deprecated > passwordless.
  name: Auth0 Deprecated > Passwordless API
  phrasing_intents:
  - id: passwordless_verify
    intent: Log in with a passwordless code (legacy)
    question: How does a user log in with the code from a passwordless email or SMS on the old endpoint?
  - id: oauth_ro
    intent: Log in with username and password (legacy)
    question: Can I still get tokens with a username and password via the old resource owner endpoint?
  phrasing_ops: 2
  slug: auth0-deprecated-passwordless-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The device-credentials API from Auth0 — 2 operation(s) for device-credentials.
  name: Auth0 Device Credentials API
  phrasing_intents:
  - id: get_device-credentials
    intent: List a user's device credentials
    question: Which refresh tokens or device public keys does a user have?
  - id: post_device-credentials
    intent: Register a device public key
    question: How do I register a device's public key for refresh token rotation?
  - id: delete_device-credentials_by_id
    intent: Delete a device credential
    question: Can I revoke a refresh token stored as a device credential?
  phrasing_ops: 3
  slug: auth0-device-credentials-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Device Flow API from Auth0 — 1 operation(s) for device flow.
  name: Auth0 Device Flow API
  phrasing_intents:
  - id: oauth_device_code
    intent: Get a device code for device login
    question: How does a smart TV or CLI start the device authorization flow?
  phrasing_ops: 1
  slug: auth0-device-flow-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The email-templates API from Auth0 — 2 operation(s) for email-templates.
  name: Auth0 Email Templates API
  phrasing_intents:
  - id: post_email-templates
    intent: Create an email template
    question: How do I customize the verification email users receive?
  - id: get_email-templates_by_templateName
    intent: Get an email template by name
    question: What does my welcome email template currently say?
  - id: patch_email-templates_by_templateName
    intent: Edit parts of an email template
    question: Can I change just the subject line of an email template?
  - id: put_email-templates_by_templateName
    intent: Replace an email template entirely
    question: Can I overwrite an entire email template with a new version?
  phrasing_ops: 4
  slug: auth0-email-templates-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The emails API from Auth0 — 1 operation(s) for emails.
  name: Auth0 Emails API
  phrasing_intents:
  - id: get_provider
    intent: Get the email provider configuration
    question: Which email provider is my tenant sending verification and reset emails through?
  - id: delete_provider
    intent: Remove the email provider
    question: How do I remove my custom email provider configuration?
  - id: patch_provider
    intent: Update the email provider settings
    question: Can I change the from address on my existing email provider?
  - id: post_provider
    intent: Configure an email provider
    question: How do I send my tenant's emails through my own SMTP or email service?
  phrasing_ops: 4
  slug: auth0-emails-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The event-streams API from Auth0 — 7 operation(s) for event-streams.
  name: Auth0 Event Streams API
  phrasing_intents:
  - id: get_event-streams
    intent: List event streams
    question: Which event streams are set up in my tenant?
  - id: post_event-streams
    intent: Create an event stream
    question: How do I start streaming tenant events to a webhook or EventBridge?
  - id: get_event-streams_by_id
    intent: Get an event stream's configuration
    question: What destination and subscriptions does a given event stream have?
  - id: delete_event-streams_by_id
    intent: Delete an event stream
    question: How do I stop and remove an event stream permanently?
  - id: patch_event-streams_by_id
    intent: Update an event stream
    question: Can I pause an event stream without deleting it?
  - id: get_event_deliveries
    intent: List an event stream's delivery history
    question: Which events failed to deliver on my event stream this week?
  - id: get_deliveries_by_event_id
    intent: Get the delivery attempts for one event
    question: How many times was a specific event attempted on my stream?
  - id: post_redeliver
    intent: Redeliver failed events in bulk
    question: My webhook was down yesterday; can I resend every failed event from that window?
  phrasing_ops: 10
  slug: auth0-event-streams-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The events API from Auth0 — 1 operation(s) for events.
  name: Auth0 Events API
  phrasing_intents:
  - id: subscribe_events
    intent: Subscribe to tenant events over SSE
    question: Can I get a live server-sent events feed of tenant events?
  phrasing_ops: 1
  slug: auth0-events-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The flows API from Auth0 — 6 operation(s) for flows.
  name: Auth0 Flows API
  phrasing_intents:
  - id: get_flows
    intent: List automation flows
    question: Which Forms flows have I built in my Auth0 tenant?
  - id: post_flows
    intent: Create a flow
    question: How do I create a new flow with a sequence of actions?
  - id: get_flows_vault_connections
    intent: List Flows Vault connections
    question: Which third-party credentials are stored in my Flows Vault?
  - id: post_flows_vault_connections
    intent: Add a Flows Vault connection
    question: How do I store a service credential in the Flows Vault for my flows to use?
  - id: get_flows_vault_connections_by_id
    intent: Get a Flows Vault connection
    question: What are the details of a single Flows Vault connection?
  - id: delete_flows_vault_connections_by_id
    intent: Delete a Flows Vault connection
    question: Can I remove a stored credential from the Flows Vault?
  - id: patch_flows_vault_connections_by_id
    intent: Update a Flows Vault connection
    question: How do I rename or re-configure an existing vault connection?
  - id: get_flows_executions
    intent: List a flow's executions
    question: What runs has a specific flow had recently?
  phrasing_ops: 13
  slug: auth0-flows-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The forms API from Auth0 — 2 operation(s) for forms.
  name: Auth0 Forms API
  phrasing_intents:
  - id: get_forms
    intent: List Forms
    question: Which Forms have I built for my login flows?
  - id: create_form
    intent: Create a Form
    question: How do I build a custom form to collect extra info during signup?
  - id: get_form
    intent: Get a Form
    question: What nodes and messages does a specific Form contain?
  - id: delete_form
    intent: Delete a Form
    question: How do I remove a Form I no longer use?
  - id: patch_form
    intent: Update a Form
    question: Can I change the styling of an existing Form?
  phrasing_ops: 5
  slug: auth0-forms-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The grants API from Auth0 — 2 operation(s) for grants.
  name: Auth0 Grants API
  phrasing_intents:
  - id: get_grants
    intent: List user consent grants
    question: Which apps has a user granted consent to?
  - id: delete_grants_by_user_id
    intent: Delete all grants for a user
    question: How do I revoke every consent grant a user has given?
  - id: delete_grants_by_id
    intent: Delete a grant by ID
    question: Can I revoke one specific grant by its ID?
  phrasing_ops: 3
  slug: auth0-grants-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The groups API from Auth0 — 3 operation(s) for groups.
  name: Auth0 Groups API
  phrasing_intents:
  - id: get_groups
    intent: List groups in the tenant
    question: Which user groups exist in my Auth0 tenant?
  - id: get_group
    intent: Get a group
    question: What are the details of a specific group?
  - id: delete_group
    intent: Delete a group
    question: Can I delete a group I no longer need?
  - id: get_group_members
    intent: List the users in a group
    question: Who are the members of a particular group?
  phrasing_ops: 4
  slug: auth0-groups-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The guardian API from Auth0 — 18 operation(s) for guardian.
  name: Auth0 Guardian API
  phrasing_intents:
  - id: post_ticket
    intent: Create an MFA enrollment ticket for a user
    question: How do I send a user a link to enroll in multi-factor authentication?
  - id: get_enrollments_by_id
    intent: Get one MFA enrollment's status and type
    question: What status and factor type does a specific MFA enrollment have?
  - id: delete_enrollments_by_id
    intent: Remove an MFA enrollment so the user can re-enroll
    question: How do I reset a user's MFA so they can enroll a new device?
  - id: get_factors
    intent: List the tenant's MFA factors
    question: Which multi-factor authentication factors are available in my Auth0 tenant?
  - id: get_factor_duo_settings
    intent: Get the DUO MFA configuration
    question: What DUO integration key and API host is my MFA currently set up with?
  - id: patch_factor_duo_settings
    intent: Change individual DUO MFA settings
    question: Can I change just the DUO API hostname without re-entering the other keys?
  - id: put_factor_duo_settings
    intent: Set the full DUO MFA configuration
    question: How do I connect my DUO account to multi-factor authentication from scratch?
  - id: get_message-types
    intent: List enabled phone MFA delivery methods
    question: Are SMS codes, voice calls or both enabled for phone MFA?
  phrasing_ops: 36
  slug: auth0-guardian-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The hooks API from Auth0 — 3 operation(s) for hooks.
  name: Auth0 Hooks API
  phrasing_intents:
  - id: get_hooks
    intent: List hooks
    question: Which hooks are configured in my Auth0 tenant?
  - id: post_hooks
    intent: Create a hook
    question: How do I create a hook that runs on a specific extensibility point?
  - id: get_hooks_by_id
    intent: Get a hook
    question: What script does a particular hook run?
  - id: delete_hooks_by_id
    intent: Delete a hook
    question: Can I delete a hook I no longer use?
  - id: patch_hooks_by_id
    intent: Update a hook
    question: How do I disable a hook without deleting it?
  - id: get_secrets
    intent: Get a hook's secrets
    question: Which secrets are stored on a hook?
  - id: delete_secrets
    intent: Delete secrets from a hook
    question: Can I remove specific secrets from a hook by name?
  - id: patch_secrets
    intent: Update existing hook secrets
    question: How do I rotate the value of a secret a hook already has?
  phrasing_ops: 9
  slug: auth0-hooks-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The jobs API from Auth0 — 5 operation(s) for jobs.
  name: Auth0 Jobs API
  phrasing_intents:
  - id: post_users-exports
    intent: Export users to a file
    question: How do I export all my Auth0 users to a file?
  - id: post_users-imports
    intent: Bulk import users into a connection
    question: How do I bulk import users from a file into a database connection?
  - id: post_verification-email
    intent: Send a user an email verification email
    question: Can I resend the verify-your-email message to a user?
  - id: get_jobs_by_id
    intent: Check a job's status
    question: Has my user import or export job finished yet?
  - id: get_errors
    intent: Get error details for a failed job
    question: Why did my user import job fail?
  phrasing_ops: 5
  slug: auth0-jobs-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The keys API from Auth0 — 9 operation(s) for keys.
  name: Auth0 Keys API
  phrasing_intents:
  - id: get_custom_signing_keys
    intent: Get the custom signing keys JWKS
    question: What custom signing keys have I uploaded to my tenant?
  - id: delete_custom_signing_keys
    intent: Delete all custom signing keys
    question: How do I remove every custom signing key I uploaded?
  - id: put_custom_signing_keys
    intent: Create or replace the custom signing keys JWKS
    question: How do I upload my own public keys for custom token signing?
  - id: get_encryption_keys
    intent: List the tenant's encryption keys
    question: Which encryption keys does my tenant currently hold?
  - id: post_encryption
    intent: Create a pre-activated encryption key
    question: How do I start bringing my own encryption key to my tenant?
  - id: post_encryption_rekey
    intent: Rekey the encryption key hierarchy
    question: How do I rotate the whole encryption key hierarchy?
  - id: get_encryption_key
    intent: Get one encryption key by key ID
    question: What is the state and type of a specific encryption key?
  - id: delete_encryption_key
    intent: Delete a customer-provided encryption key
    question: How do I go back to native encryption after bringing my own key?
  phrasing_ops: 14
  slug: auth0-keys-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The log-streams API from Auth0 — 2 operation(s) for log-streams.
  name: Auth0 Log Streams API
  phrasing_intents:
  - id: get_log-streams
    intent: List log streams
    question: Which log streams are sending my tenant logs out?
  - id: post_log-streams
    intent: Create a log stream
    question: How do I stream tenant logs to an HTTP endpoint or EventBridge?
  - id: get_log-streams_by_id
    intent: Get a log stream by ID
    question: Can I check the configuration and status of one log stream?
  - id: delete_log-streams_by_id
    intent: Delete a log stream
    question: How do I delete a log stream?
  - id: patch_log-streams_by_id
    intent: Update a log stream
    question: Can I pause a log stream or resume a suspended one?
  phrasing_ops: 5
  slug: auth0-log-streams-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Logout API from Auth0 — 3 operation(s) for logout.
  name: Auth0 Logout API
  phrasing_intents:
  - id: logout
    intent: Log a user out and redirect with returnTo
    question: How do I log a user out of their session and send them back to my homepage?
  - id: oidc_logout
    intent: Log a user out via OIDC RP-initiated logout
    question: What is the OpenID Connect compliant way to end a user's session?
  - id: saml_logout
    intent: Log a user out of a SAML identity provider app
    question: How do I handle single logout when Auth0 acts as the SAML identity provider?
  phrasing_ops: 3
  slug: auth0-logout-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The logs API from Auth0 — 2 operation(s) for logs.
  name: Auth0 Logs API
  phrasing_intents:
  - id: get_logs
    intent: Search tenant log events
    question: Which failed logins happened in my tenant today?
  - id: get_logs_by_id
    intent: Get a single log event
    question: What are the full details of one specific log entry?
  phrasing_ops: 2
  slug: auth0-logs-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The MFA API from Auth0 — 4 operation(s) for mfa.
  name: Auth0 MFA API
  phrasing_intents:
  - id: mfa_challenge
    intent: Request an MFA challenge
    question: How do I trigger an SMS or push MFA challenge during login?
  - id: mfa_associate
    intent: Enroll a new MFA authenticator
    question: How does a user add a new authenticator like OTP or SMS for MFA?
  - id: mfa_authenticators
    intent: List a user's MFA authenticators
    question: Which authenticators has the signed-in user enrolled for MFA?
  - id: mfa_authenticators_delete
    intent: Delete an MFA authenticator
    question: Can a user remove one of their own MFA authenticators?
  phrasing_ops: 4
  slug: auth0-mfa-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The network-acls API from Auth0 — 2 operation(s) for network-acls.
  name: Auth0 Network Acls API
  phrasing_intents:
  - id: get_network-acls
    intent: List network access control entries
    question: Which network ACL rules are active on my Auth0 tenant?
  - id: post_network-acls
    intent: Create a network access control entry
    question: How do I block traffic from certain IP ranges?
  - id: get_network-acls_by_id
    intent: Get a network access control entry
    question: What does a specific network ACL rule allow or block?
  - id: delete_network-acls_by_id
    intent: Delete a network access control entry
    question: Can I remove an IP block rule I no longer need?
  - id: patch_network-acls_by_id
    intent: Partially update a network access control entry
    question: How do I deactivate a network ACL without rewriting its rule?
  - id: put_network-acls_by_id
    intent: Replace a network access control entry
    question: Can I overwrite an ACL entry completely with a new rule and description?
  phrasing_ops: 6
  slug: auth0-network-acls-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The OAuth Token API from Auth0 — 1 operation(s) for oauth token.
  name: Auth0 OAuth Token API
  phrasing_intents:
  - id: oauth_token
    intent: Get tokens via any supported OAuth grant
    question: Can I get an access token with client credentials for a machine-to-machine app?
  phrasing_ops: 1
  slug: auth0-oauth-token-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The OIDC API from Auth0 — 1 operation(s) for oidc.
  name: Auth0 OIDC API
  phrasing_intents:
  - id: oidc_register
    intent: Dynamically register an OIDC client
    question: Can I register a client dynamically without a management token?
  phrasing_ops: 1
  slug: auth0-oidc-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The organizations API from Auth0 — 16 operation(s) for organizations.
  name: Auth0 Organizations API
  phrasing_intents:
  - id: get_organizations
    intent: List all organizations in the tenant
    question: How do I list every organization in my Auth0 tenant?
  - id: post_organizations
    intent: Create an organization
    question: How do I create a new organization for a B2B customer in Auth0?
  - id: get_name_by_name
    intent: Look up an organization by its name
    question: How can I find an organization when I only know its name, not its ID?
  - id: get_organizations_by_id
    intent: Get an organization by ID
    question: Can I retrieve a single organization's details using its ID?
  - id: delete_organizations_by_id
    intent: Delete an organization
    question: What happens to members when I delete an organization?
  - id: patch_organizations_by_id
    intent: Update an organization's details
    question: How do I rename an existing organization or change its display name?
  - id: get_organization-client-grants
    intent: List client grants tied to an organization
    question: Which client grants are associated with a given organization?
  - id: create_organization-client-grants
    intent: Associate a client grant with an organization
    question: Is it possible to attach an existing client grant to an organization?
  phrasing_ops: 35
  slug: auth0-organizations-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Passwordless API from Auth0 — 1 operation(s) for passwordless.
  name: Auth0 Passwordless API
  phrasing_intents:
  - id: passwordless_start
    intent: Send a passwordless login code or magic link
    question: How do I let users log in with a one-time code sent to their email?
  phrasing_ops: 1
  slug: auth0-passwordless-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The prompts API from Auth0 — 5 operation(s) for prompts.
  name: Auth0 Prompts API
  phrasing_intents:
  - id: get_prompts
    intent: Get Universal Login prompt settings
    question: Is Identifier First authentication turned on for my Auth0 tenant?
  - id: patch_prompts
    intent: Update Universal Login prompt settings
    question: How do I enable Identifier First login?
  - id: get_all_rendering
    intent: List render settings for all login screens
    question: Which login screens use advanced rendering mode?
  - id: patch_bulk_rendering
    intent: Update render settings for many screens
    question: Can I update the render settings of several login screens in one request?
  - id: get_custom-text_by_language
    intent: Get a prompt's custom text for a language
    question: What custom wording is set on the login prompt in French?
  - id: put_custom-text_by_language
    intent: Set a prompt's custom text for a language
    question: How do I change the wording on the signup screen?
  - id: get_partials
    intent: Get template partials for a prompt
    question: What template partials are injected into a login prompt?
  - id: put_partials
    intent: Set template partials for a prompt
    question: How do I add custom fields to the signup prompt with partials?
  phrasing_ops: 10
  slug: auth0-prompts-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The refresh-tokens API from Auth0 — 3 operation(s) for refresh-tokens.
  name: Auth0 Refresh Tokens API
  phrasing_intents:
  - id: get_refresh_tokens
    intent: List a user's refresh tokens
    question: Which refresh tokens does a particular user currently hold?
  - id: revoke_refresh_tokens
    intent: Revoke refresh tokens in bulk
    question: How do I sign a user out of every device by killing all their refresh tokens?
  - id: get_refresh_token
    intent: Get details of a refresh token
    question: When was a specific refresh token created and which app is it for?
  - id: delete_refresh_token
    intent: Delete a single refresh token
    question: How do I invalidate one specific refresh token?
  - id: patch_refresh-tokens_by_id
    intent: Update a refresh token's metadata
    question: Can I attach custom metadata to an existing refresh token?
  phrasing_ops: 5
  slug: auth0-refresh-tokens-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Relationship Queries API from Auth0 — 6 operation(s) for relationship queries.
  name: Auth0 Relationship Queries API
  phrasing_intents:
  - id: BatchCheck
    intent: Check many relationships in one request
    question: Can I run a whole list of authorization checks in a single FGA call?
  - id: Check
    intent: Check if a user has a relation to an object
    question: Is user anne allowed to view document roadmap according to my FGA store?
  - id: Expand
    intent: Expand a relationship into its userset tree
    question: How can I debug why someone has a relation by seeing the userset tree?
  - id: ListObjects
    intent: List objects a user has a relation with
    question: Which documents can a user edit, returned all at once?
  - id: ListUsers
    intent: List users with a relation to an object
    question: Which users are viewers of a particular document?
  - id: StreamedListObjects
    intent: Stream objects a user has a relation with
    question: Can I stream accessible objects as they are found instead of waiting for the full list?
  phrasing_ops: 6
  slug: auth0-relationship-queries-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Relationship Tuples API from Auth0 — 3 operation(s) for relationship tuples.
  name: Auth0 Relationship Tuples API
  phrasing_intents:
  - id: ReadChanges
    intent: List relationship tuple changes in a store
    question: What relationship tuples were added or deleted in my FGA store recently?
  - id: Read
    intent: Query stored relationship tuples
    question: Which relationship tuples are stored for a given object or user?
  - id: Write
    intent: Add or delete relationship tuples
    question: How do I grant a user a relation on an object by writing a tuple?
  phrasing_ops: 3
  slug: auth0-relationship-tuples-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The resource-servers API from Auth0 — 2 operation(s) for resource-servers.
  name: Auth0 Resource Servers API
  phrasing_intents:
  - id: get_resource-servers
    intent: List APIs registered in the tenant
    question: Which APIs (resource servers) are registered in my Auth0 tenant?
  - id: post_resource-servers
    intent: Register a new API (resource server)
    question: How do I register my backend API so it can receive access tokens?
  - id: get_resource-servers_by_id
    intent: Get an API's settings
    question: What signing algorithm and token lifetime does one of my APIs use?
  - id: delete_resource-servers_by_id
    intent: Delete an API (resource server)
    question: Can I delete an API I registered by mistake?
  - id: patch_resource-servers_by_id
    intent: Update an API's settings
    question: How do I add new scopes to an existing API?
  phrasing_ops: 5
  slug: auth0-resource-servers-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Revoke Refresh Token API from Auth0 — 1 operation(s) for revoke refresh token.
  name: Auth0 Revoke Refresh Token API
  phrasing_intents:
  - id: oauth_revoke
    intent: Revoke a compromised refresh token
    question: What should I do if a user's refresh token has been leaked?
  phrasing_ops: 1
  slug: auth0-revoke-refresh-token-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The risk-assessments API from Auth0 — 2 operation(s) for risk-assessments.
  name: Auth0 Risk Assessments API
  phrasing_intents:
  - id: get_risk_assessments_settings
    intent: Get the tenant's risk assessment settings
    question: Are risk assessments turned on for my tenant?
  - id: patch_risk_assessments_settings
    intent: Turn risk assessments on or off
    question: How do I enable risk assessments on logins?
  - id: get_new-device
    intent: Get the new-device assessor settings
    question: How long does the new device assessor remember a user's device?
  - id: patch_new-device
    intent: Set how long devices are remembered
    question: Can I change how many days a device counts as known before it's flagged as new?
  phrasing_ops: 4
  slug: auth0-risk-assessments-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The roles API from Auth0 — 4 operation(s) for roles.
  name: Auth0 Roles API
  phrasing_intents:
  - id: get_roles
    intent: List roles in a tenant
    question: Which roles have I created in my tenant?
  - id: post_roles
    intent: Create a role
    question: How do I create a new role for role-based access control?
  - id: get_roles_by_id
    intent: Get a role by ID
    question: Can I see the name and description of one role?
  - id: delete_roles_by_id
    intent: Delete a role
    question: What happens to users who had a role when I delete it?
  - id: patch_roles_by_id
    intent: Rename or describe a role
    question: Can I rename an existing role?
  - id: get_role_permission
    intent: List permissions granted by a role
    question: Which permissions does a role grant?
  - id: delete_role_permission_assignment
    intent: Remove permissions from a role
    question: How do I take a permission away from a role?
  - id: post_role_permission_assignment
    intent: Add permissions to a role
    question: How do I add API permissions to a role?
  phrasing_ops: 10
  slug: auth0-roles-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The rules API from Auth0 — 2 operation(s) for rules.
  name: Auth0 Rules API
  phrasing_intents:
  - id: get_rules
    intent: List rules
    question: Which rules run during login in my tenant?
  - id: post_rules
    intent: Create a rule
    question: How do I add a rule script that runs on login?
  - id: get_rules_by_id
    intent: Get a rule by ID
    question: Can I read the script of a specific rule?
  - id: delete_rules_by_id
    intent: Delete a rule
    question: How do I delete a rule?
  - id: patch_rules_by_id
    intent: Update a rule
    question: Can I disable a rule without deleting it?
  phrasing_ops: 5
  slug: auth0-rules-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The rules-configs API from Auth0 — 2 operation(s) for rules-configs.
  name: Auth0 Rules Configs API
  phrasing_intents:
  - id: get_rules-configs
    intent: List rule config variable keys
    question: Which config variable keys are available to my rules?
  - id: delete_rules-configs_by_key
    intent: Delete a rule config variable
    question: How do I delete a rule config variable?
  - id: put_rules-configs_by_key
    intent: Set a rule config variable
    question: How do I store a secret value for my rules to use?
  phrasing_ops: 3
  slug: auth0-rules-configs-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The SAML API from Auth0 — 2 operation(s) for saml.
  name: Auth0 SAML API
  phrasing_intents:
  - id: samlp_login
    intent: Start a SAML login for an application
    question: Where should my SAML service provider send its login request in Auth0?
  - id: samlp_metadata
    intent: Get SAML 2.0 metadata for an application
    question: Where do I get the SAML identity provider metadata XML for my app?
  phrasing_ops: 2
  slug: auth0-saml-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The self-service-profiles API from Auth0 — 5 operation(s) for self-service-profiles.
  name: Auth0 Self Service Profiles API
  phrasing_intents:
  - id: get_self-service-profiles
    intent: List self-service SSO profiles
    question: Which self-service SSO profiles have I set up?
  - id: post_self-service-profiles
    intent: Create a self-service SSO profile
    question: How do I let my business customers configure their own enterprise SSO?
  - id: get_self-service-profiles_by_id
    intent: Get a self-service profile
    question: What branding and user attributes does a given self-service profile have?
  - id: delete_self-service-profiles_by_id
    intent: Delete a self-service profile
    question: How do I remove a self-service SSO profile I no longer use?
  - id: patch_self-service-profiles_by_id
    intent: Update a self-service profile
    question: Can I change the branding shown in the self-service SSO setup flow?
  - id: get_self_service_profile_custom_text
    intent: Get custom text for a self-service setup page
    question: What custom wording appears on a page of the self-service SSO setup flow?
  - id: put_self_service_profile_custom_text
    intent: Set custom text for a self-service setup page
    question: How do I change the instructions customers see in the self-service SSO flow?
  - id: post_sso-ticket
    intent: Create a self-service SSO setup ticket
    question: How do I send a customer's IT admin a link to configure their own SSO connection?
  phrasing_ops: 9
  slug: auth0-self-service-profiles-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The sessions API from Auth0 — 2 operation(s) for sessions.
  name: Auth0 Sessions API
  phrasing_intents:
  - id: get_session
    intent: Get a login session
    question: What device and timing details does an Auth0 session record?
  - id: delete_session
    intent: Delete a session
    question: Can I delete a single session by ID?
  - id: patch_sessions_by_id
    intent: Update a session's metadata
    question: How do I attach custom metadata to a session?
  - id: revoke_session
    intent: Revoke a session and its refresh tokens
    question: How do I sign a user out of one session and kill its refresh tokens too?
  phrasing_ops: 4
  slug: auth0-sessions-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The SSO API from Auth0 — 1 operation(s) for sso.
  name: Auth0 SSO API
  phrasing_intents:
  - id: login_callback
    intent: Accept an IdP-initiated SAML sign-on
    question: How do I handle IdP-initiated SAML logins from my identity provider?
  phrasing_ops: 1
  slug: auth0-sso-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The stats API from Auth0 — 2 operation(s) for stats.
  name: Auth0 Stats API
  phrasing_intents:
  - id: get_active-users
    intent: Count active users in the last 30 days
    question: How many users logged in over the last 30 days?
  - id: get_daily
    intent: Get daily login and signup stats
    question: How many logins and signups happened each day last week?
  phrasing_ops: 2
  slug: auth0-stats-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The Stores API from Auth0 — 2 operation(s) for stores.
  name: Auth0 Stores API
  phrasing_intents:
  - id: ListStores
    intent: List authorization stores
    question: Which FGA stores exist in my account?
  - id: CreateStore
    intent: Create an authorization store
    question: How do I create a new FGA store for authorization models and tuples?
  - id: GetStore
    intent: Get an authorization store
    question: Can I look up one FGA store by its ID?
  - id: DeleteStore
    intent: Delete an authorization store
    question: Does deleting an FGA store also delete its tuples and models?
  phrasing_ops: 4
  slug: auth0-stores-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The supplemental-signals API from Auth0 — 1 operation(s) for supplemental-signals.
  name: Auth0 Supplemental Signals API
  phrasing_intents:
  - id: get_supplemental-signals
    intent: Get the supplemental signals configuration
    question: Is my tenant set up to use Akamai supplemental signals?
  - id: patch_supplemental-signals
    intent: Turn Akamai supplemental signals on or off
    question: How do I start using Akamai bot signals in my tenant's attack protection?
  phrasing_ops: 2
  slug: auth0-supplemental-signals-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The tenants API from Auth0 — 1 operation(s) for tenants.
  name: Auth0 Tenants API
  phrasing_intents:
  - id: tenant_settings_route
    intent: Get tenant settings
    question: What are my Auth0 tenant's current session lifetimes and support contact settings?
  - id: patch_settings
    intent: Update tenant settings
    question: How do I change how long a login session lasts across the tenant?
  phrasing_ops: 2
  slug: auth0-tenants-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The tickets API from Auth0 — 2 operation(s) for tickets.
  name: Auth0 Tickets API
  phrasing_intents:
  - id: post_email-verification
    intent: Create an email verification link
    question: How do I generate a link a user can click to verify their email?
  - id: post_password-change
    intent: Create a password reset link
    question: Can I generate a password change link for a user without sending an email?
  phrasing_ops: 2
  slug: auth0-tickets-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The token-exchange-profiles API from Auth0 — 2 operation(s) for token-exchange-profiles.
  name: Auth0 Token Exchange Profiles API
  phrasing_intents:
  - id: get_token-exchange-profiles
    intent: List Token Exchange Profiles
    question: Which custom token exchange profiles are configured in my tenant?
  - id: post_token-exchange-profiles
    intent: Create a Token Exchange Profile
    question: How do I let apps exchange an external token for one issued by my tenant?
  - id: get_token-exchange-profiles_by_id
    intent: Get a Token Exchange Profile
    question: Which Action validates tokens for a given exchange profile?
  - id: delete_token-exchange-profiles_by_id
    intent: Delete a Token Exchange Profile
    question: How do I turn off a custom token exchange I set up?
  - id: patch_token-exchange-profiles_by_id
    intent: Rename or retarget a Token Exchange Profile
    question: Can I change the subject token type on an existing exchange profile?
  phrasing_ops: 5
  slug: auth0-token-exchange-profiles-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The user-attribute-profiles API from Auth0 — 4 operation(s) for user-attribute-profiles.
  name: Auth0 User Attribute Profiles API
  phrasing_intents:
  - id: get_user-attribute-profiles
    intent: List user attribute profiles
    question: Which user attribute profiles exist in my Auth0 tenant?
  - id: post_user-attribute-profiles
    intent: Create a user attribute profile
    question: How do I define a new set of user attributes as a profile?
  - id: get_user_attribute_profile_templates
    intent: List user attribute profile templates
    question: What starter templates are available for user attribute profiles?
  - id: get_user_attribute_profile_template
    intent: Get a user attribute profile template
    question: Which attributes does a particular profile template include?
  - id: get_user-attribute-profiles_by_id
    intent: Get a user attribute profile
    question: What attributes are in one of my user attribute profiles?
  - id: delete_user-attribute-profiles_by_id
    intent: Delete a user attribute profile
    question: Can I delete a user attribute profile I created?
  - id: patch_user-attribute-profiles_by_id
    intent: Update a user attribute profile
    question: How do I add or change attributes in an existing profile?
  phrasing_ops: 7
  slug: auth0-user-attribute-profiles-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The user-blocks API from Auth0 — 2 operation(s) for user-blocks.
  name: Auth0 User Blocks API
  phrasing_intents:
  - id: get_user-blocks
    intent: Check brute-force blocks by email, username or phone
    question: Is the person using a given email address locked out by brute-force protection?
  - id: delete_user-blocks
    intent: Unblock by email, username or phone
    question: How do I unlock someone who got locked out after too many failed logins, using their email?
  - id: get_user-blocks_by_id
    intent: List brute-force blocks for a user ID
    question: Which IPs are blocking a specific user ID from logging in?
  - id: delete_user-blocks_by_id
    intent: Unblock a user by user ID
    question: How do I lift brute-force blocks for a user when I have their user ID?
  phrasing_ops: 4
  slug: auth0-user-blocks-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The User Profile API from Auth0 — 1 operation(s) for user profile.
  name: Auth0 User Profile API
  phrasing_intents:
  - id: userinfo
    intent: Get the logged-in user's profile from a token
    question: How do I get the signed-in user's profile from their access token?
  phrasing_ops: 1
  slug: auth0-user-profile-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The users API from Auth0 — 23 operation(s) for users.
  name: Auth0 Users API
  phrasing_intents:
  - id: get_users
    intent: List or search users in a tenant
    question: How do I search my Auth0 users by email or a metadata field?
  - id: post_users
    intent: Create a user in a connection
    question: How do I add a new user to a database connection?
  - id: get_users_by_id
    intent: Get a user's profile by ID
    question: What does the full profile of a single user look like by user ID?
  - id: delete_users_by_id
    intent: Delete a user permanently
    question: How do I permanently delete a user account?
  - id: patch_users_by_id
    intent: Update a user's profile
    question: Can I change a user's email address or block their account?
  - id: get_authentication-methods
    intent: List a user's authentication methods
    question: Which MFA authentication methods has a user enrolled?
  - id: delete_authentication-methods
    intent: Remove all of a user's authentication methods
    question: How do I wipe every MFA factor a user has enrolled?
  - id: post_authentication-methods
    intent: Add an authentication method to a user
    question: How do I enroll a phone or TOTP factor for a user on their behalf?
  phrasing_ops: 37
  slug: auth0-users-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The users-by-email API from Auth0 — 1 operation(s) for users-by-email.
  name: Auth0 Users By Email API
  phrasing_intents:
  - id: get_users-by-email
    intent: Find users by email address
    question: Which user accounts in my Auth0 tenant share a given email address?
  phrasing_ops: 1
  slug: auth0-users-by-email-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The verifiable-credentials API from Auth0 — 2 operation(s) for verifiable-credentials.
  name: Auth0 Verifiable Credentials API
  phrasing_intents:
  - id: get_vc_templates
    intent: List verifiable credential templates
    question: Which verifiable credential verification templates exist in my Auth0 tenant?
  - id: post_vc_templates
    intent: Create a verifiable credential template
    question: How do I set up verification for a mobile driver's license style credential?
  - id: get_vc_templates_by_id
    intent: Get a verifiable credential template
    question: What does one credential template ask the holder to present?
  - id: delete_vc_templates_by_id
    intent: Delete a verifiable credential template
    question: Can I delete a credential template I no longer use?
  - id: patch_vc_templates_by_id
    intent: Update a verifiable credential template
    question: How do I change the trusted issuers on an existing credential template?
  phrasing_ops: 5
  slug: auth0-verifiable-credentials-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The WS-Fed API from Auth0 — 1 operation(s) for ws-fed.
  name: Auth0 WS-Fed API
  phrasing_intents:
  - id: wsfed_metadata
    intent: Get WS-Federation metadata
    question: Where can I download the WS-Federation metadata XML for my tenant?
  phrasing_ops: 1
  slug: auth0-ws-fed-api
- baseURL: https://your-tenant.auth0.com/api/v2
  baseurl_source: declared
  description: The WS-Federation API from Auth0 — 1 operation(s) for ws-federation.
  name: Auth0 WS-Federation API
  phrasing_intents:
  - id: wsfed_login
    intent: Start a WS-Federation login
    question: How do I start a login from a WS-Federation relying party?
  phrasing_ops: 1
  slug: auth0-ws-federation-api
- baseURL: https://your-tenant.auth0.com
  baseurl_source: declared
  description: The agents API from Auth0 — 2 operation(s) for agents.
  name: Auth0 Agents API
  phrasing_intents:
  - id: get_agents
    intent: List agents
    question: Which agents are registered in my tenant?
  - id: post_agent
    intent: Create an agent
    question: How do I register a new agent?
  - id: get_agent
    intent: Get an agent
    question: What client ID and metadata does a given agent have?
  - id: delete_agent
    intent: Delete an agent
    question: How do I remove an agent?
  - id: patch_agent
    intent: Update an agent
    question: Can I rename an existing agent?
  phrasing_ops: 5
  slug: auth0-agents-api
- baseURL: https://your-tenant.auth0.com
  baseurl_source: declared
  description: The client-profiles API from Auth0 — 2 operation(s) for client-profiles.
  name: Auth0 Client Profiles API
  phrasing_intents:
  - id: get_client_profiles
    intent: List client profiles
    question: Which client profiles exist in my tenant?
  - id: post_client_profile
    intent: Create a client profile
    question: How do I govern a fleet of Dynamic CIMD clients with a profile?
  - id: get_client_profile
    intent: Get a client profile
    question: What apply policy does a particular client profile use?
  - id: delete_client_profile
    intent: Delete a client profile
    question: How do I stop a client profile from governing any Dynamic CIMD clients?
  - id: patch_client_profile
    intent: Update a client profile
    question: Can I change the apply policy of an existing client profile?
  phrasing_ops: 5
  slug: auth0-client-profiles-api
- baseURL: https://your-tenant.auth0.com
  baseurl_source: declared
  description: The experimentation API from Auth0 — 10 operation(s) for experimentation.
  name: Auth0 Experimentation API
  phrasing_intents:
  - id: get_experiments
    intent: List A/B testing experiments
    question: Which A/B experiments are running on my tenant?
  - id: create_experiment
    intent: Create an A/B experiment
    question: How do I set up an A/B test for a new login flow?
  - id: get_experiment
    intent: Get an A/B experiment
    question: What allocations does a particular experiment have?
  - id: delete_experiment
    intent: Delete an A/B experiment
    question: How do I permanently delete an A/B experiment?
  - id: update_experiment
    intent: Update an A/B experiment
    question: Can I change the description or status of an existing experiment?
  - id: advance_experiment_ramp
    intent: Advance a ramp experiment
    question: How do I move a ramp experiment to the next exposure level?
  - id: validate_experiment
    intent: Check an experiment is ready to activate
    question: Is an experiment valid and ready to activate?
  - id: get_feature_flags
    intent: List feature flags for experiments
    question: Which feature flags exist for A/B testing?
  phrasing_ops: 22
  slug: auth0-experimentation-api
- baseURL: https://your-tenant.auth0.com
  baseurl_source: declared
  description: The rate-limit-policies API from Auth0 — 2 operation(s) for rate-limit-policies.
  name: Auth0 Rate Limit Policies API
  phrasing_intents:
  - id: get_rate-limit-policies
    intent: List rate limit policies
    question: Which rate limit policies are configured for my API?
  - id: post_rate-limit-policies
    intent: Create a rate limit policy
    question: How do I cap how many requests a client can make to my API?
  - id: get_rate-limit-policies_by_id
    intent: Get a rate limit policy
    question: What are the settings of one rate limit policy?
  - id: delete_rate-limit-policies_by_id
    intent: Delete a rate limit policy
    question: How do I remove a rate limit policy?
  - id: patch_rate-limit-policies_by_id
    intent: Update a rate limit policy
    question: Can I change the rate limit on an existing policy?
  phrasing_ops: 5
  slug: auth0-rate-limit-policies-api
- baseURL: https://your-tenant.auth0.com
  baseurl_source: declared
  description: The portals API from Auth0, for portals.
  name: Auth0 Portals API
  slug: auth0-portals-api
- baseURL: https://your-tenant.auth0.com
  baseurl_source: declared
  description: The workload-identity-issuers API from Auth0, for workload-identity-issuers.
  name: Auth0 Workload Identity Issuers API
  slug: auth0-workload-identity-issuers-api
arazzos:
- description: Create a client application, create a connection, and enable the connection for the new client.
  name: Auth0 Create Client, Create Connection and Enable
  slug: auth0-create-client-create-connection-enable-workflow
- description: Create a client application, grant it access to an existing API audience, then read the grant back.
  name: Auth0 Create Client and Grant Access to an Existing API
  slug: auth0-create-client-grant-to-api-workflow
- description: Create an identity connection, enable it for a client application, then list the connection's enabled clients.
  name: Auth0 Create Connection and Enable for a Client
  slug: auth0-create-connection-enable-client-workflow
- description: Create an organization, associate an existing connection with it, then read the association back.
  name: Auth0 Create Organization and Add Connection
  slug: auth0-create-org-add-connection-workflow
- description: Create an organization, add existing users as members, then list the members.
  name: Auth0 Create Organization and Add Members
  slug: auth0-create-org-add-members-workflow
- description: Create an organization, add a single user as a member, and assign that member organization-scoped roles.
  name: Auth0 Create Organization, Add Member and Assign Member Roles
  slug: auth0-create-org-assign-member-roles-workflow
- description: Create an organization, attach an existing connection, and invite a user to authenticate through it.
  name: Auth0 Create Organization, Attach Connection and Invite a User
  slug: auth0-create-org-connection-and-invite-workflow
- description: Register an API with scopes, create a role, and associate the API's scopes with that role as permissions.
  name: Auth0 Create API, Role and Bind Permissions
  slug: auth0-create-resource-server-role-permissions-workflow
- description: Create a role, associate API permissions with it, then list the role's permissions to confirm.
  name: Auth0 Create Role and Add Permissions
  slug: auth0-create-role-add-permissions-workflow
- description: Create a role, assign an existing user to it, then list the role's users.
  name: Auth0 Create Role and Assign to a User
  slug: auth0-create-role-assign-to-user-workflow
- description: Create a database user, add them as a member of an existing organization, and assign organization-scoped roles.
  name: Auth0 Create User, Add to Organization with Roles
  slug: auth0-create-user-add-to-org-with-roles-workflow
- description: Create a database user, assign direct API permissions, then list those permissions.
  name: Auth0 Create User and Assign Direct Permissions
  slug: auth0-create-user-assign-permissions-workflow
- description: Create a database user, assign one or more tenant roles, then read the enriched profile back.
  name: Auth0 Create User and Assign Roles
  slug: auth0-create-user-assign-roles-workflow
- description: Resolve a role by name filter and, when found, assign users to it.
  name: Auth0 Find Role by Name and Assign Users
  slug: auth0-find-role-assign-users-workflow
- description: Resolve a user by email and, when found, add them as a member of an existing organization.
  name: Auth0 Find User by Email and Add to an Organization
  slug: auth0-find-user-add-to-org-workflow
- description: Look up a user by email and, when found, assign tenant roles to that user.
  name: Auth0 Find User by Email and Assign Role
  slug: auth0-find-user-assign-role-workflow
- description: Create an organization, create an invitation for a new member, then read the invitation back.
  name: Auth0 Create Organization and Invite a User
  slug: auth0-invite-user-to-org-workflow
- description: Find a user by email, list their authorization grants, and revoke the first grant when present.
  name: Auth0 Offboard User and Revoke Grants
  slug: auth0-offboard-user-revoke-grants-workflow
- description: Create an API (resource server), create a non-interactive client, and grant the client access to the API.
  name: Auth0 Provision Machine-to-Machine Application
  slug: auth0-provision-m2m-app-workflow
artifact_total: 3048
asyncapis:
- description: 'AsyncAPI 2.6 description of Auth0''s two primary outbound event-delivery surfaces: 1. Log Streams — Custom Webhook (HTTP) destination Auth0 streams tenant log events to a customer-hosted HTTPS endpoint'
  name: Auth0 Log Streams and Actions Event Delivery
  slug: auth0-log-streams-and-actions-asyncapi
collections:
- collection_type: postman
  name: Auth0 Authentication API
  slug: postman-auth0-authentication-api
- collection_type: postman
  name: OpenFGA
  slug: postman-auth0-fga
- collection_type: postman
  name: Auth0 Management API
  slug: postman-auth0-management-api
- collection_type: open
  name: Auth0 Authentication actions API
  slug: open-auth0-actions-api
- collection_type: open
  name: Auth0 Authentication actions anomaly API
  slug: open-auth0-anomaly-api
- collection_type: open
  name: Auth0 Authentication actions Assertions API
  slug: open-auth0-assertions-api
- collection_type: open
  name: Auth0 Authentication actions attack-protection API
  slug: open-auth0-attack-protection-api
- collection_type: open
  name: Auth0 Authentication API
  slug: open-auth0-authentication-api
- collection_type: open
  name: Auth0 Authentication actions Authorization Models API
  slug: open-auth0-authorization-models-api
- collection_type: open
  name: Auth0 Authentication actions Authorize User API
  slug: open-auth0-authorize-user-api
- collection_type: open
  name: Auth0 Authentication actions AuthZenService API
  slug: open-auth0-authzenservice-api
- collection_type: open
  name: Auth0 Authentication actions branding API
  slug: open-auth0-branding-api
- collection_type: open
  name: Auth0 Authentication actions client-grants API
  slug: open-auth0-client-grants-api
- collection_type: open
  name: Auth0 Authentication actions clients API
  slug: open-auth0-clients-api
- collection_type: open
  name: Auth0 Authentication actions connection-profiles API
  slug: open-auth0-connection-profiles-api
- collection_type: open
  name: Auth0 Authentication actions connections API
  slug: open-auth0-connections-api
- collection_type: open
  name: Auth0 Authentication actions connections-directory-provisionings API
  slug: open-auth0-connections-directory-provisionings-api
- collection_type: open
  name: Auth0 Authentication actions connections-scim-configurations API
  slug: open-auth0-connections-scim-configurations-api
- collection_type: open
  name: Auth0 Authentication actions custom-domains API
  slug: open-auth0-custom-domains-api
- collection_type: open
  name: Auth0 Authentication actions DB Connections API
  slug: open-auth0-db-connections-api
- collection_type: open
  name: Auth0 Authentication actions DbConnections API
  slug: open-auth0-dbconnections-api
- collection_type: open
  name: Auth0 Authentication actions Deprecated > Authenticate API
  slug: open-auth0-deprecated-authenticate-api
- collection_type: open
  name: Auth0 Authentication actions Deprecated > Delegated Authentication API
  slug: open-auth0-deprecated-delegated-authentication-api
- collection_type: open
  name: Auth0 Authentication actions Deprecated > Impersonation API
  slug: open-auth0-deprecated-impersonation-api
- collection_type: open
  name: Auth0 Authentication actions Deprecated > Link Accounts API
  slug: open-auth0-deprecated-link-accounts-api
- collection_type: open
  name: Auth0 Authentication actions Deprecated > Passwordless API
  slug: open-auth0-deprecated-passwordless-api
- collection_type: open
  name: Auth0 Authentication actions device-credentials API
  slug: open-auth0-device-credentials-api
- collection_type: open
  name: Auth0 Authentication actions Device Flow API
  slug: open-auth0-device-flow-api
- collection_type: open
  name: Auth0 Authentication actions email-templates API
  slug: open-auth0-email-templates-api
- collection_type: open
  name: Auth0 Authentication actions emails API
  slug: open-auth0-emails-api
- collection_type: open
  name: Auth0 Authentication actions event-streams API
  slug: open-auth0-event-streams-api
- collection_type: open
  name: Auth0 Authentication actions events API
  slug: open-auth0-events-api
- collection_type: open
  name: OpenFGA
  slug: open-auth0-fga
- collection_type: open
  name: Auth0 Authentication actions flows API
  slug: open-auth0-flows-api
- collection_type: open
  name: Auth0 Authentication actions forms API
  slug: open-auth0-forms-api
- collection_type: open
  name: Auth0 Authentication actions grants API
  slug: open-auth0-grants-api
- collection_type: open
  name: Auth0 Authentication actions groups API
  slug: open-auth0-groups-api
- collection_type: open
  name: Auth0 Authentication actions guardian API
  slug: open-auth0-guardian-api
- collection_type: open
  name: Auth0 Authentication actions hooks API
  slug: open-auth0-hooks-api
- collection_type: open
  name: Auth0 Authentication actions jobs API
  slug: open-auth0-jobs-api
- collection_type: open
  name: Auth0 Authentication actions keys API
  slug: open-auth0-keys-api
- collection_type: open
  name: Auth0 Authentication actions log-streams API
  slug: open-auth0-log-streams-api
- collection_type: open
  name: Auth0 Authentication actions Logout API
  slug: open-auth0-logout-api
- collection_type: open
  name: Auth0 Authentication actions logs API
  slug: open-auth0-logs-api
- collection_type: open
  name: Auth0 Management API
  slug: open-auth0-management-api
- collection_type: open
  name: Auth0 Authentication actions MFA API
  slug: open-auth0-mfa-api
- collection_type: open
  name: Auth0 Authentication actions network-acls API
  slug: open-auth0-network-acls-api
- collection_type: open
  name: Auth0 Authentication actions OAuth Token API
  slug: open-auth0-oauth-token-api
- collection_type: open
  name: Auth0 Authentication actions OIDC API
  slug: open-auth0-oidc-api
- collection_type: open
  name: Auth0 Authentication actions organizations API
  slug: open-auth0-organizations-api
- collection_type: open
  name: Auth0 Authentication actions Passwordless API
  slug: open-auth0-passwordless-api
- collection_type: open
  name: Auth0 Authentication actions prompts API
  slug: open-auth0-prompts-api
- collection_type: open
  name: Auth0 Authentication actions refresh-tokens API
  slug: open-auth0-refresh-tokens-api
- collection_type: open
  name: Auth0 Authentication actions Relationship Queries API
  slug: open-auth0-relationship-queries-api
- collection_type: open
  name: Auth0 Authentication actions Relationship Tuples API
  slug: open-auth0-relationship-tuples-api
- collection_type: open
  name: Auth0 Authentication actions resource-servers API
  slug: open-auth0-resource-servers-api
- collection_type: open
  name: Auth0 Authentication actions Revoke Refresh Token API
  slug: open-auth0-revoke-refresh-token-api
- collection_type: open
  name: Auth0 Authentication actions risk-assessments API
  slug: open-auth0-risk-assessments-api
- collection_type: open
  name: Auth0 Authentication actions roles API
  slug: open-auth0-roles-api
- collection_type: open
  name: Auth0 Authentication actions rules API
  slug: open-auth0-rules-api
- collection_type: open
  name: Auth0 Authentication actions rules-configs API
  slug: open-auth0-rules-configs-api
- collection_type: open
  name: Auth0 Authentication actions SAML API
  slug: open-auth0-saml-api
- collection_type: open
  name: Auth0 Authentication actions self-service-profiles API
  slug: open-auth0-self-service-profiles-api
- collection_type: open
  name: Auth0 Authentication actions sessions API
  slug: open-auth0-sessions-api
- collection_type: open
  name: Auth0 Authentication actions SSO API
  slug: open-auth0-sso-api
- collection_type: open
  name: Auth0 Authentication actions stats API
  slug: open-auth0-stats-api
- collection_type: open
  name: Auth0 Authentication actions Stores API
  slug: open-auth0-stores-api
- collection_type: open
  name: Auth0 Authentication actions supplemental-signals API
  slug: open-auth0-supplemental-signals-api
- collection_type: open
  name: Auth0 Authentication actions tenants API
  slug: open-auth0-tenants-api
- collection_type: open
  name: Auth0 Authentication actions tickets API
  slug: open-auth0-tickets-api
- collection_type: open
  name: Auth0 Authentication actions token-exchange-profiles API
  slug: open-auth0-token-exchange-profiles-api
- collection_type: open
  name: Auth0 Authentication actions user-attribute-profiles API
  slug: open-auth0-user-attribute-profiles-api
- collection_type: open
  name: Auth0 Authentication actions user-blocks API
  slug: open-auth0-user-blocks-api
- collection_type: open
  name: Auth0 Authentication actions User Profile API
  slug: open-auth0-user-profile-api
- collection_type: open
  name: Auth0 Authentication actions users API
  slug: open-auth0-users-api
- collection_type: open
  name: Auth0 Authentication actions users-by-email API
  slug: open-auth0-users-by-email-api
- collection_type: open
  name: Auth0 Authentication actions verifiable-credentials API
  slug: open-auth0-verifiable-credentials-api
- collection_type: open
  name: Auth0 Authentication actions WS-Fed API
  slug: open-auth0-ws-fed-api
- collection_type: open
  name: Auth0 Authentication actions WS-Federation API
  slug: open-auth0-ws-federation-api
common:
- group: agent
  href: https://artifacts.apis.io/auth0/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/auth0/cli/auth0-cli.yml
  title: ''
  type: CLI
  url: cli/auth0-cli.yml
- group: build
  href: https://artifacts.apis.io/auth0/packages/auth0-packages.yml
  title: ''
  type: Packages
  url: packages/auth0-packages.yml
- group: design
  href: https://artifacts.apis.io/auth0/rules/auth0-rules.yml
  title: ''
  type: Spectral
  url: rules/auth0-rules.yml
- group: design
  href: https://artifacts.apis.io/auth0/rules/auth0-management-rules.yml
  title: ''
  type: Spectral
  url: rules/auth0-management-rules.yml
- group: design
  href: https://artifacts.apis.io/auth0/rules/auth0-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/auth0-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/auth0/rules/auth0-fga-rules.yml
  title: ''
  type: Spectral
  url: rules/auth0-fga-rules.yml
- group: design
  href: https://artifacts.apis.io/auth0/rules/auth0-authentication-rules.yml
  title: ''
  type: Spectral
  url: rules/auth0-authentication-rules.yml
- group: design
  href: https://artifacts.apis.io/auth0/rules/auth0-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/auth0-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/auth0/data-model/auth0-data-model.yml
  title: ''
  type: DataModel
  url: data-model/auth0-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.okta.com/
- group: design
  href: https://artifacts.apis.io/auth0/errors/auth0-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/auth0-problem-types.yml
- group: design
  href: https://artifacts.apis.io/auth0/conformance/auth0-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auth0-conformance.yml
- group: other
  href: https://artifacts.apis.io/auth0/overlays/auth0-actions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/auth0-actions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/auth0/llms/auth0-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auth0-llms.txt
- group: auth
  href: https://artifacts.apis.io/auth0/well-known/auth0-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/auth0-security.txt
- group: agent
  href: https://artifacts.apis.io/auth0/well-known/auth0-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auth0-well-known.yml
- group: other
  href: https://artifacts.apis.io/auth0/hosts/auth0-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auth0-hosts.yml
- group: build
  href: https://artifacts.apis.io/auth0/integrations/auth0-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/auth0-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/auth0/vendors/auth0-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auth0-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://auth0.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://auth0.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.auth0.com
- group: docs
  title: ''
  type: APIReference
  url: https://auth0.com/docs
- group: other
  href: https://artifacts.apis.io/auth0/vendor-facets/auth0-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/auth0-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/auth0/capabilities/auth0-capability-edges.yml
  title: Auth0 Business Capability Map
  type: CapabilityMap
  url: capabilities/auth0-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/openfga/openfga/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/openfga/openfga/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/openfga/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/openfga/openfga/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/openfga/openfga/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/auth0/agentic-access/auth0-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/auth0-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/auth0/security/auth0-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/auth0-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/auth0/security/auth0-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/auth0-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/auth0/security/auth0-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auth0-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/auth0/authentication/auth0-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auth0-authentication.yml
- group: auth
  href: https://artifacts.apis.io/auth0/scopes/auth0-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/auth0-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/auth0/overview
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-client-create-connection-enable-workflow.yml
  title: Auth0 Create Client, Create Connection and Enable
  type: Arazzo
  url: arazzo/auth0-create-client-create-connection-enable-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-client-grant-to-api-workflow.yml
  title: Auth0 Create Client and Grant Access to an Existing API
  type: Arazzo
  url: arazzo/auth0-create-client-grant-to-api-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-connection-enable-client-workflow.yml
  title: Auth0 Create Connection and Enable for a Client
  type: Arazzo
  url: arazzo/auth0-create-connection-enable-client-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-org-add-connection-workflow.yml
  title: Auth0 Create Organization and Add Connection
  type: Arazzo
  url: arazzo/auth0-create-org-add-connection-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-org-add-members-workflow.yml
  title: Auth0 Create Organization and Add Members
  type: Arazzo
  url: arazzo/auth0-create-org-add-members-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-org-assign-member-roles-workflow.yml
  title: Auth0 Create Organization, Add Member and Assign Member Roles
  type: Arazzo
  url: arazzo/auth0-create-org-assign-member-roles-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-org-connection-and-invite-workflow.yml
  title: Auth0 Create Organization, Attach Connection and Invite a User
  type: Arazzo
  url: arazzo/auth0-create-org-connection-and-invite-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-resource-server-role-permissions-workflow.yml
  title: Auth0 Create API, Role and Bind Permissions
  type: Arazzo
  url: arazzo/auth0-create-resource-server-role-permissions-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-role-add-permissions-workflow.yml
  title: Auth0 Create Role and Add Permissions
  type: Arazzo
  url: arazzo/auth0-create-role-add-permissions-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-role-assign-to-user-workflow.yml
  title: Auth0 Create Role and Assign to a User
  type: Arazzo
  url: arazzo/auth0-create-role-assign-to-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-user-add-to-org-with-roles-workflow.yml
  title: Auth0 Create User, Add to Organization with Roles
  type: Arazzo
  url: arazzo/auth0-create-user-add-to-org-with-roles-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-user-assign-permissions-workflow.yml
  title: Auth0 Create User and Assign Direct Permissions
  type: Arazzo
  url: arazzo/auth0-create-user-assign-permissions-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-create-user-assign-roles-workflow.yml
  title: Auth0 Create User and Assign Roles
  type: Arazzo
  url: arazzo/auth0-create-user-assign-roles-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-find-role-assign-users-workflow.yml
  title: Auth0 Find Role by Name and Assign Users
  type: Arazzo
  url: arazzo/auth0-find-role-assign-users-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-find-user-add-to-org-workflow.yml
  title: Auth0 Find User by Email and Add to an Organization
  type: Arazzo
  url: arazzo/auth0-find-user-add-to-org-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-find-user-assign-role-workflow.yml
  title: Auth0 Find User by Email and Assign Role
  type: Arazzo
  url: arazzo/auth0-find-user-assign-role-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-invite-user-to-org-workflow.yml
  title: Auth0 Create Organization and Invite a User
  type: Arazzo
  url: arazzo/auth0-invite-user-to-org-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-offboard-user-revoke-grants-workflow.yml
  title: Auth0 Offboard User and Revoke Grants
  type: Arazzo
  url: arazzo/auth0-offboard-user-revoke-grants-workflow.yml
- group: design
  href: https://artifacts.apis.io/auth0/arazzo/auth0-provision-m2m-app-workflow.yml
  title: Auth0 Provision Machine-to-Machine Application
  type: Arazzo
  url: arazzo/auth0-provision-m2m-app-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/auth0
- group: company
  title: ''
  type: Website
  url: https://auth0.com/
- group: docs
  title: ''
  type: Documentation
  url: https://auth0.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://auth0.com/docs/get-started
- group: company
  title: ''
  type: Blog
  url: https://auth0.com/blog/
- group: start
  title: ''
  type: Signup
  url: https://auth0.com/signup
- group: start
  title: ''
  type: Login
  url: https://manage.auth0.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://auth0.com/pricing
- group: commercial
  href: https://artifacts.apis.io/auth0/plans/auth0-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auth0-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/auth0/rate-limits/auth0-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/auth0-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/auth0/finops/auth0-finops.yml
  title: ''
  type: FinOps
  url: finops/auth0-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auth0
- group: operate
  title: ''
  type: StatusPage
  url: https://status.auth0.com/
- group: operate
  title: ''
  type: Community
  url: https://community.auth0.com/
- group: operate
  title: ''
  type: Support
  url: https://support.auth0.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auth0.com/privacy
- group: build
  title: ''
  type: SDKs
  url: https://auth0.com/docs/libraries
- group: operate
  title: ''
  type: ChangeLog
  url: https://auth0.com/changelog
- group: other
  title: ''
  type: AI
  url: https://auth0.com/ai
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/auth0/auth0-mcp-server
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/auth0/agent-skills
- group: design
  href: https://artifacts.apis.io/auth0/vocabulary/auth0-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/auth0-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/auth0/json-ld/auth0-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/auth0-context.jsonld
- group: build
  title: ''
  type: SDKLanguages
  url: ''
- group: other
  href: https://artifacts.apis.io/auth0/privacy/auth0-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auth0-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/auth0/auth0-evals
created: '2024-04-14'
description: Auth0 (now part of Okta) is a leading identity-as-a-service platform providing authentication and authorization for applications, APIs, and AI agents. It implements OpenID Connect, OAuth 2.0, SAML 2.0, WS-Federation, and SCIM, and exposes a Management API (OpenAPI 3.1, 221 paths, 2,567 schemas), an Authentication API, a My Account API, a My Organization API, FGA (Fine-Grained Authorization, OpenFGA / Zanzibar-based), and Auth0 for AI Agents — covering Token Vault, asynchronous authorization, Auth for MCP, and FGA for RAG.
examples:
- key_count: 2
  name: Auth0 Authorize Pkce Example
  slug: auth0-authorize-pkce-example
- key_count: 2
  name: Auth0 Fga Check Example
  slug: auth0-fga-check-example
- key_count: 3
  name: Auth0 Mcp Server Init Example
  slug: auth0-mcp-server-init-example
- key_count: 2
  name: Auth0 Oauth Token Client Credentials Example
  slug: auth0-oauth-token-client-credentials-example
- key_count: 2
  name: Auth0 Organization Create Example
  slug: auth0-organization-create-example
- key_count: 2
  name: Auth0 User Create Example
  slug: auth0-user-create-example
features:
- 'Free: 25,000 MAUs, passwordless, social connections, SCIM, Self-Service SSO'
- 'Essentials: $35/mo (B2C) or $150/mo (B2B) starting at 500 MAUs'
- 'Professional: $240/mo (B2C) or $800/mo (B2B)'
- 'Enterprise custom: 99.99% SLA, private deployment'
- Authentication API (OAuth 2.0 / OIDC / SAML / WS-Federation)
- Management API (OpenAPI 3.1 Beta, 221 paths, 2,567 schemas)
- My Account API (user self-service)
- My Organization API (B2B org self-service, SCIM)
- FGA — Fine-Grained Authorization (OpenFGA / Zanzibar)
- Auth0 for AI Agents — Token Vault, async auth, Auth for MCP, FGA for RAG (GA, 50% of base)
- M2M Tokens add-on ($30–$1,200/mo)
- 'Authentication API: 100 RPS Free, 200 RPS Paid'
- 'Management API: 2 RPS Free, 15 RPS Paid'
- Public Performance Burst — Enterprise add-on (2x/3x/4x for up to 48h/month)
- Universal Login + Lock customizable UI + ACUL Screen Generator
- Actions for custom auth pipeline logic (Node.js)
- Event Streams (GA) to EventBridge, Actions, webhooks
- Multi-Resource Refresh Tokens (MRRT) GA
- Online Refresh Tokens (Beta, session-bound for SPAs)
- FGA Permissions Index (Developer Preview)
- Organization Discovery by Domain (GA)
- Tenant log streaming to SIEM
- Bot Detection and Anomaly Detection
- Self-Service SSO with SCIM provisioning
- Verifiable Credentials
- 3B+ attacks blocked monthly; 10B+ authentications monthly; 99.99% uptime SLA
finops:
- has_sources: true
  method: derived
  name: Auth0 Finops
  primary_unit: monthly active users
  service_category: ''
  slug: auth0-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/auth0.png
integrations:
- description: Auth0 is part of Okta, enabling combined workforce and customer identity capabilities.
  name: Okta
- description: Connect on-premises Active Directory and LDAP directories for enterprise user authentication.
  name: Active Directory / LDAP
- description: Federate with Azure Active Directory for Microsoft ecosystem authentication and SSO.
  name: Azure AD / Entra ID
- description: Use Auth0 as identity provider for Salesforce apps and customer communities.
  name: Salesforce
- description: Secure AWS API Gateway and Lambda functions with Auth0-issued JWT access tokens; deliver Event Streams to EventBridge.
  name: AWS
- description: Send OTP and MFA verification codes via Twilio SMS and voice using Auth0 MFA integration.
  name: Twilio
- description: Auth0 is available in the Stripe Projects developer preview.
  name: Stripe
- description: Auth0 for AI Agents ships SDKs and adapters for the major agent frameworks.
  name: LangChain / LlamaIndex / Vercel AI SDK / Cloudflare Agents / Firebase Genkit
- description: 27 Auth0 Agent Skills usable with Claude Code, Cursor, GitHub Copilot, and 40+ Agent-Skills-compatible coding assistants.
  name: Claude Code / Cursor / GitHub Copilot
json_schemas:
- name: Auth0 Action
  property_count: 17
  slug: auth0-action
- name: ActionBase
  property_count: 6
  slug: auth0-actionbase
- name: ActionBinding
  property_count: 6
  slug: auth0-actionbinding
- name: ActionBindingRef
  property_count: 2
  slug: auth0-actionbindingref
- name: ActionBindingRefTypeEnum
  property_count: 0
  slug: auth0-actionbindingreftypeenum
- name: ActionBindingTypeEnum
  property_count: 0
  slug: auth0-actionbindingtypeenum
- name: ActionBindingWithRef
  property_count: 3
  slug: auth0-actionbindingwithref
- name: ActionBuildStatusEnum
  property_count: 0
  slug: auth0-actionbuildstatusenum
- name: ActionDeployedVersion
  property_count: 16
  slug: auth0-actiondeployedversion
- name: ActionError
  property_count: 3
  slug: auth0-actionerror
- name: ActionExecutionResult
  property_count: 4
  slug: auth0-actionexecutionresult
- name: ActionExecutionStatusEnum
  property_count: 0
  slug: auth0-actionexecutionstatusenum
- name: ActionModuleAction
  property_count: 5
  slug: auth0-actionmoduleaction
- name: ActionModuleDependency
  property_count: 2
  slug: auth0-actionmoduledependency
- name: ActionModuleDependencyRequest
  property_count: 2
  slug: auth0-actionmoduledependencyrequest
- name: ActionModuleListItem
  property_count: 10
  slug: auth0-actionmodulelistitem
- name: ActionModuleReference
  property_count: 4
  slug: auth0-actionmodulereference
- name: ActionModuleSecret
  property_count: 2
  slug: auth0-actionmodulesecret
- name: ActionModuleSecretRequest
  property_count: 2
  slug: auth0-actionmodulesecretrequest
- name: ActionModuleVersion
  property_count: 7
  slug: auth0-actionmoduleversion
- name: ActionModuleVersionReference
  property_count: 6
  slug: auth0-actionmoduleversionreference
- name: ActionSecretRequest
  property_count: 2
  slug: auth0-actionsecretrequest
- name: ActionSecretResponse
  property_count: 2
  slug: auth0-actionsecretresponse
- name: ActionTrigger
  property_count: 7
  slug: auth0-actiontrigger
- name: ActionTriggerCompatibleTrigger
  property_count: 2
  slug: auth0-actiontriggercompatibletrigger
- name: ActionTriggerTypeEnum
  property_count: 0
  slug: auth0-actiontriggertypeenum
- name: ActionVersion
  property_count: 16
  slug: auth0-actionversion
- name: ActionVersionBuildStatusEnum
  property_count: 0
  slug: auth0-actionversionbuildstatusenum
- name: ActionVersionDependency
  property_count: 3
  slug: auth0-actionversiondependency
- name: AculClientFilter
  property_count: 0
  slug: auth0-aculclientfilter
- name: AculClientFilterById
  property_count: 1
  slug: auth0-aculclientfilterbyid
- name: AculClientFilterByMetadata
  property_count: 1
  slug: auth0-aculclientfilterbymetadata
- name: AculClientMetadata
  property_count: 0
  slug: auth0-aculclientmetadata
- name: AculConfigs
  property_count: 0
  slug: auth0-aculconfigs
- name: AculContextConfiguration
  property_count: 0
  slug: auth0-aculcontextconfiguration
- name: AculContextConfigurationItem
  property_count: 0
  slug: auth0-aculcontextconfigurationitem
- name: AculContextEnum
  property_count: 0
  slug: auth0-aculcontextenum
- name: AculDomainFilter
  property_count: 0
  slug: auth0-aculdomainfilter
- name: AculDomainFilterById
  property_count: 1
  slug: auth0-aculdomainfilterbyid
- name: AculDomainFilterByMetadata
  property_count: 1
  slug: auth0-aculdomainfilterbymetadata
- name: AculDomainMetadata
  property_count: 0
  slug: auth0-aculdomainmetadata
- name: AculFilters
  property_count: 4
  slug: auth0-aculfilters
- name: AculHeadTag
  property_count: 3
  slug: auth0-aculheadtag
- name: AculHeadTagAttributes
  property_count: 0
  slug: auth0-aculheadtagattributes
- name: AculHeadTagContent
  property_count: 0
  slug: auth0-aculheadtagcontent
- name: AculMatchTypeEnum
  property_count: 0
  slug: auth0-aculmatchtypeenum
- name: AculOrganizationFilter
  property_count: 0
  slug: auth0-aculorganizationfilter
- name: AculOrganizationFilterById
  property_count: 1
  slug: auth0-aculorganizationfilterbyid
- name: AculOrganizationFilterByMetadata
  property_count: 1
  slug: auth0-aculorganizationfilterbymetadata
- name: AculOrganizationMetadata
  property_count: 0
  slug: auth0-aculorganizationmetadata
- name: AculRenderingModeEnum
  property_count: 0
  slug: auth0-aculrenderingmodeenum
- name: AddRolePermissionsRequestContent
  property_count: 1
  slug: auth0-add-role-permissions-request-content
- name: AddOrganizationConnectionRequestContent
  property_count: 4
  slug: auth0-addorganizationconnectionrequestcontent
- name: AddOrganizationConnectionResponseContent
  property_count: 5
  slug: auth0-addorganizationconnectionresponsecontent
- name: AddRolePermissionsRequestContent
  property_count: 1
  slug: auth0-addrolepermissionsrequestcontent
- name: AnomalyIPFormat
  property_count: 0
  slug: auth0-anomalyipformat
- name: AppMetadata
  property_count: 0
  slug: auth0-appmetadata
- name: Assertion
  property_count: 4
  slug: auth0-assertion
- name: AssessorsTypeEnum
  property_count: 0
  slug: auth0-assessorstypeenum
- name: AssignGroupRolesRequestContent
  property_count: 1
  slug: auth0-assign-group-roles-request-content
- name: AssignRoleGroupsRequestContent
  property_count: 1
  slug: auth0-assign-role-groups-request-content
- name: AssignOrganizationMemberRolesRequestContent
  property_count: 1
  slug: auth0-assignorganizationmemberrolesrequestcontent
- name: AssignRoleUsersRequestContent
  property_count: 1
  slug: auth0-assignroleusersrequestcontent
- name: AssignUserRolesRequestContent
  property_count: 1
  slug: auth0-assignuserrolesrequestcontent
- name: AssociateOrganizationClientGrantRequestContent
  property_count: 1
  slug: auth0-associateorganizationclientgrantrequestcontent
- name: AssociateOrganizationClientGrantResponseContent
  property_count: 6
  slug: auth0-associateorganizationclientgrantresponsecontent
- name: AsyncApprovalNotificationsChannelsEnum
  property_count: 0
  slug: auth0-asyncapprovalnotificationschannelsenum
- name: AttackProtectionCaptchaArkoseResponseContent
  property_count: 4
  slug: auth0-attackprotectioncaptchaarkoseresponsecontent
- name: AttackProtectionCaptchaAuthChallengeRequest
  property_count: 1
  slug: auth0-attackprotectioncaptchaauthchallengerequest
- name: AttackProtectionCaptchaAuthChallengeResponseContent
  property_count: 1
  slug: auth0-attackprotectioncaptchaauthchallengeresponsecontent
- name: AttackProtectionCaptchaFriendlyCaptchaResponseContent
  property_count: 1
  slug: auth0-attackprotectioncaptchafriendlycaptcharesponsecontent
- name: AttackProtectionCaptchaHcaptchaResponseContent
  property_count: 1
  slug: auth0-attackprotectioncaptchahcaptcharesponsecontent
- name: AttackProtectionCaptchaProviderId
  property_count: 0
  slug: auth0-attackprotectioncaptchaproviderid
- name: AttackProtectionCaptchaRecaptchaEnterpriseResponseContent
  property_count: 2
  slug: auth0-attackprotectioncaptcharecaptchaenterpriseresponsecontent
- name: AttackProtectionCaptchaRecaptchaV2ResponseContent
  property_count: 1
  slug: auth0-attackprotectioncaptcharecaptchav2responsecontent
- name: AttackProtectionCaptchaSimpleCaptchaResponseContent
  property_count: 0
  slug: auth0-attackprotectioncaptchasimplecaptcharesponsecontent
- name: AttackProtectionUpdateCaptchaArkose
  property_count: 5
  slug: auth0-attackprotectionupdatecaptchaarkose
- name: AttackProtectionUpdateCaptchaFriendlyCaptcha
  property_count: 2
  slug: auth0-attackprotectionupdatecaptchafriendlycaptcha
- name: AttackProtectionUpdateCaptchaHcaptcha
  property_count: 2
  slug: auth0-attackprotectionupdatecaptchahcaptcha
- name: AttackProtectionUpdateCaptchaRecaptchaEnterprise
  property_count: 3
  slug: auth0-attackprotectionupdatecaptcharecaptchaenterprise
- name: AttackProtectionUpdateCaptchaRecaptchaV2
  property_count: 2
  slug: auth0-attackprotectionupdatecaptcharecaptchav2
- name: AuthenticateUserWithVerificationCode
  property_count: 11
  slug: auth0-authenticate-user-with-verification-code
- name: AuthenticateUserWithVerificationCode
  property_count: 11
  slug: auth0-authenticateuserwithverificationcode
- name: AuthenticationMethodTypeEnum
  property_count: 0
  slug: auth0-authenticationmethodtypeenum
- name: AuthenticationTypeEnum
  property_count: 0
  slug: auth0-authenticationtypeenum
- name: AuthorizationCode
  property_count: 5
  slug: auth0-authorizationcode
- name: AuthorizationCodePKCE
  property_count: 5
  slug: auth0-authorizationcodepkce
- name: BatchCheckItem
  property_count: 4
  slug: auth0-batch-check-item
- name: BatchCheckResponse
  property_count: 1
  slug: auth0-batch-check-response
- name: BotDetectionAllowlist
  property_count: 0
  slug: auth0-botdetectionallowlist
- name: BotDetectionChallengePolicyPasswordFlowEnum
  property_count: 0
  slug: auth0-botdetectionchallengepolicypasswordflowenum
- name: BotDetectionChallengePolicyPasswordlessFlowEnum
  property_count: 0
  slug: auth0-botdetectionchallengepolicypasswordlessflowenum
- name: BotDetectionChallengePolicyPasswordResetFlowEnum
  property_count: 0
  slug: auth0-botdetectionchallengepolicypasswordresetflowenum
- name: BotDetectionCidrBlock
  property_count: 0
  slug: auth0-botdetectioncidrblock
- name: BotDetectionIPAddressOrCidrBlock
  property_count: 0
  slug: auth0-botdetectionipaddressorcidrblock
- name: BotDetectionIPv4
  property_count: 0
  slug: auth0-botdetectionipv4
- name: BotDetectionIPv6
  property_count: 0
  slug: auth0-botdetectionipv6
- name: BotDetectionIPv6CidrBlock
  property_count: 0
  slug: auth0-botdetectionipv6cidrblock
- name: BotDetectionLevelEnum
  property_count: 0
  slug: auth0-botdetectionlevelenum
- name: BotDetectionMonitoringModeEnabled
  property_count: 0
  slug: auth0-botdetectionmonitoringmodeenabled
- name: Auth0 Branding
  property_count: 2
  slug: auth0-branding
- name: BrandingColors
  property_count: 2
  slug: auth0-brandingcolors
- name: BrandingFont
  property_count: 1
  slug: auth0-brandingfont
- name: BrandingIdentifiers
  property_count: 3
  slug: auth0-brandingidentifiers
- name: BrandingLoginDisplayEnum
  property_count: 0
  slug: auth0-brandinglogindisplayenum
- name: BrandingPageBackground
  property_count: 0
  slug: auth0-brandingpagebackground
- name: BrandingPhoneDisplay
  property_count: 2
  slug: auth0-brandingphonedisplay
- name: BrandingPhoneFormattingEnum
  property_count: 0
  slug: auth0-brandingphoneformattingenum
- name: BrandingPhoneMaskingEnum
  property_count: 0
  slug: auth0-brandingphonemaskingenum
- name: BrandingThemeBorders
  property_count: 9
  slug: auth0-brandingthemeborders
- name: BrandingThemeBordersButtonsStyleEnum
  property_count: 0
  slug: auth0-brandingthemebordersbuttonsstyleenum
- name: BrandingThemeBordersInputsStyleEnum
  property_count: 0
  slug: auth0-brandingthemebordersinputsstyleenum
- name: BrandingThemeColors
  property_count: 20
  slug: auth0-brandingthemecolors
- name: BrandingThemeColorsCaptchaWidgetThemeEnum
  property_count: 0
  slug: auth0-brandingthemecolorscaptchawidgetthemeenum
- name: BrandingThemeFontBodyText
  property_count: 2
  slug: auth0-brandingthemefontbodytext
- name: BrandingThemeFontButtonsText
  property_count: 2
  slug: auth0-brandingthemefontbuttonstext
- name: BrandingThemeFontInputLabels
  property_count: 2
  slug: auth0-brandingthemefontinputlabels
- name: BrandingThemeFontLinks
  property_count: 2
  slug: auth0-brandingthemefontlinks
- name: BrandingThemeFontLinksStyleEnum
  property_count: 0
  slug: auth0-brandingthemefontlinksstyleenum
- name: BrandingThemeFonts
  property_count: 9
  slug: auth0-brandingthemefonts
- name: BrandingThemeFontSubtitle
  property_count: 2
  slug: auth0-brandingthemefontsubtitle
- name: BrandingThemeFontTitle
  property_count: 2
  slug: auth0-brandingthemefonttitle
- name: BrandingThemePageBackground
  property_count: 3
  slug: auth0-brandingthemepagebackground
- name: BrandingThemePageBackgroundPageLayoutEnum
  property_count: 0
  slug: auth0-brandingthemepagebackgroundpagelayoutenum
- name: BrandingThemeWidget
  property_count: 5
  slug: auth0-brandingthemewidget
- name: BrandingThemeWidgetHeaderTextAlignmentEnum
  property_count: 0
  slug: auth0-brandingthemewidgetheadertextalignmentenum
- name: BrandingThemeWidgetLogoPositionEnum
  property_count: 0
  slug: auth0-brandingthemewidgetlogopositionenum
- name: BrandingThemeWidgetSocialButtonsLayoutEnum
  property_count: 0
  slug: auth0-brandingthemewidgetsocialbuttonslayoutenum
- name: BreachedPasswordDetectionAdminNotificationFrequencyEnum
  property_count: 0
  slug: auth0-breachedpassworddetectionadminnotificationfrequencyenum
- name: BreachedPasswordDetectionMethodEnum
  property_count: 0
  slug: auth0-breachedpassworddetectionmethodenum
- name: BreachedPasswordDetectionPreChangePasswordShieldsEnum
  property_count: 0
  slug: auth0-breachedpassworddetectionprechangepasswordshieldsenum
- name: BreachedPasswordDetectionPreChangePasswordStage
  property_count: 1
  slug: auth0-breachedpassworddetectionprechangepasswordstage
- name: BreachedPasswordDetectionPreUserRegistrationShieldsEnum
  property_count: 0
  slug: auth0-breachedpassworddetectionpreuserregistrationshieldsenum
- name: BreachedPasswordDetectionPreUserRegistrationStage
  property_count: 1
  slug: auth0-breachedpassworddetectionpreuserregistrationstage
- name: BreachedPasswordDetectionShieldsEnum
  property_count: 0
  slug: auth0-breachedpassworddetectionshieldsenum
- name: BreachedPasswordDetectionStage
  property_count: 2
  slug: auth0-breachedpassworddetectionstage
- name: BruteForceProtectionModeEnum
  property_count: 0
  slug: auth0-bruteforceprotectionmodeenum
- name: BruteForceProtectionShieldsEnum
  property_count: 0
  slug: auth0-bruteforceprotectionshieldsenum
- name: BulkUpdateAculRequestContent
  property_count: 1
  slug: auth0-bulkupdateaculrequestcontent
- name: BulkUpdateAculResponseContent
  property_count: 1
  slug: auth0-bulkupdateaculresponsecontent
- name: CertificateSubjectDNCredential
  property_count: 4
  slug: auth0-certificatesubjectdncredential
- name: CertificateSubjectDNCredentialTypeEnum
  property_count: 0
  slug: auth0-certificatesubjectdncredentialtypeenum
- name: ChangePasswordTicketRequestContent
  property_count: 10
  slug: auth0-change-password-ticket-request-content
- name: ChangePasswordTicketResponseContent
  property_count: 1
  slug: auth0-change-password-ticket-response-content
- name: ChangePasswordTicketIdentity
  property_count: 3
  slug: auth0-changepasswordticketidentity
- name: ChangePasswordTicketRequestContent
  property_count: 10
  slug: auth0-changepasswordticketrequestcontent
- name: ChangePasswordTicketResponseContent
  property_count: 1
  slug: auth0-changepasswordticketresponsecontent
- name: CheckRequestTupleKey
  property_count: 3
  slug: auth0-check-request-tuple-key
- name: CimdMappedClientAuthenticationMethods
  property_count: 1
  slug: auth0-cimdmappedclientauthenticationmethods
- name: CimdMappedClientAuthenticationMethodsPrivateKeyJwt
  property_count: 1
  slug: auth0-cimdmappedclientauthenticationmethodsprivatekeyjwt
- name: CimdMappedClientFields
  property_count: 10
  slug: auth0-cimdmappedclientfields
- name: CimdMappedPrivateKeyJwtCredential
  property_count: 3
  slug: auth0-cimdmappedprivatekeyjwtcredential
- name: CimdValidationResult
  property_count: 3
  slug: auth0-cimdvalidationresult
- name: ClearAssessorsRequestContent
  property_count: 2
  slug: auth0-clearassessorsrequestcontent
- name: Auth0 Client
  property_count: 61
  slug: auth0-client
- name: ClientAddonAWS
  property_count: 3
  slug: auth0-clientaddonaws
- name: ClientAddonAzureBlob
  property_count: 13
  slug: auth0-clientaddonazureblob
- name: ClientAddonAzureSB
  property_count: 5
  slug: auth0-clientaddonazuresb
- name: ClientAddonBox
  property_count: 0
  slug: auth0-clientaddonbox
- name: ClientAddonCloudBees
  property_count: 0
  slug: auth0-clientaddoncloudbees
- name: ClientAddonConcur
  property_count: 0
  slug: auth0-clientaddonconcur
- name: ClientAddonDropbox
  property_count: 0
  slug: auth0-clientaddondropbox
- name: ClientAddonEchoSign
  property_count: 1
  slug: auth0-clientaddonechosign
- name: ClientAddonEgnyte
  property_count: 1
  slug: auth0-clientaddonegnyte
- name: ClientAddonFirebase
  property_count: 5
  slug: auth0-clientaddonfirebase
- name: ClientAddonLayer
  property_count: 5
  slug: auth0-clientaddonlayer
- name: ClientAddonMSCRM
  property_count: 1
  slug: auth0-clientaddonmscrm
- name: ClientAddonNewRelic
  property_count: 1
  slug: auth0-clientaddonnewrelic
- name: ClientAddonOAG
  property_count: 0
  slug: auth0-clientaddonoag
- name: ClientAddonOffice365
  property_count: 2
  slug: auth0-clientaddonoffice365
- name: ClientAddonRMS
  property_count: 1
  slug: auth0-clientaddonrms
- name: ClientAddons
  property_count: 30
  slug: auth0-clientaddons
- name: ClientAddonSalesforce
  property_count: 1
  slug: auth0-clientaddonsalesforce
- name: ClientAddonSalesforceAPI
  property_count: 4
  slug: auth0-clientaddonsalesforceapi
- name: ClientAddonSalesforceSandboxAPI
  property_count: 4
  slug: auth0-clientaddonsalesforcesandboxapi
- name: ClientAddonSAML
  property_count: 16
  slug: auth0-clientaddonsaml
- name: ClientAddonSAMLMapping
  property_count: 0
  slug: auth0-clientaddonsamlmapping
- name: ClientAddonSAPAPI
  property_count: 6
  slug: auth0-clientaddonsapapi
- name: ClientAddonSentry
  property_count: 2
  slug: auth0-clientaddonsentry
- name: ClientAddonSharePoint
  property_count: 2
  slug: auth0-clientaddonsharepoint
- name: ClientAddonSharePointExternalURL
  property_count: 0
  slug: auth0-clientaddonsharepointexternalurl
- name: ClientAddonSlack
  property_count: 1
  slug: auth0-clientaddonslack
- name: ClientAddonSpringCM
  property_count: 1
  slug: auth0-clientaddonspringcm
- name: ClientAddonSSOIntegration
  property_count: 2
  slug: auth0-clientaddonssointegration
- name: ClientAddonWAMS
  property_count: 1
  slug: auth0-clientaddonwams
- name: ClientAddonWSFed
  property_count: 0
  slug: auth0-clientaddonwsfed
- name: ClientAddonZendesk
  property_count: 1
  slug: auth0-clientaddonzendesk
- name: ClientAddonZoom
  property_count: 1
  slug: auth0-clientaddonzoom
- name: ClientAppTypeEnum
  property_count: 0
  slug: auth0-clientapptypeenum
- name: ClientAsyncApprovalNotificationsChannelsAPIPatchConfiguration
  property_count: 0
  slug: auth0-clientasyncapprovalnotificationschannelsapipatchconfiguratio
- name: ClientAsyncApprovalNotificationsChannelsAPIPostConfiguration
  property_count: 0
  slug: auth0-clientasyncapprovalnotificationschannelsapipostconfiguration
- name: ClientAuthenticationMethod
  property_count: 3
  slug: auth0-clientauthenticationmethod
- name: ClientAuthenticationMethodPrivateKeyJWT
  property_count: 1
  slug: auth0-clientauthenticationmethodprivatekeyjwt
- name: ClientAuthenticationMethodPrivateKeyJWTCredentials
  property_count: 0
  slug: auth0-clientauthenticationmethodprivatekeyjwtcredentials
- name: ClientAuthenticationMethodSelfSignedTLSClientAuth
  property_count: 1
  slug: auth0-clientauthenticationmethodselfsignedtlsclientauth
- name: ClientAuthenticationMethodSelfSignedTLSClientAuthCredentials
  property_count: 0
  slug: auth0-clientauthenticationmethodselfsignedtlsclientauthcredentials
- name: ClientAuthenticationMethodTLSClientAuth
  property_count: 1
  slug: auth0-clientauthenticationmethodtlsclientauth
- name: ClientAuthenticationMethodTLSClientAuthCredentials
  property_count: 0
  slug: auth0-clientauthenticationmethodtlsclientauthcredentials
- name: ClientComplianceLevelEnum
  property_count: 0
  slug: auth0-clientcompliancelevelenum
- name: ClientCreateAuthenticationMethod
  property_count: 3
  slug: auth0-clientcreateauthenticationmethod
- name: ClientCreateAuthenticationMethodPrivateKeyJWT
  property_count: 1
  slug: auth0-clientcreateauthenticationmethodprivatekeyjwt
- name: ClientCreateAuthenticationMethodPrivateKeyJWTCredentials
  property_count: 0
  slug: auth0-clientcreateauthenticationmethodprivatekeyjwtcredentials
- name: ClientCreateAuthenticationMethodTLSClientAuth
  property_count: 1
  slug: auth0-clientcreateauthenticationmethodtlsclientauth
- name: ClientCreateAuthenticationMethodTLSClientAuthCredentials
  property_count: 0
  slug: auth0-clientcreateauthenticationmethodtlsclientauthcredentials
- name: ClientCredential
  property_count: 10
  slug: auth0-clientcredential
- name: ClientCredentialAlgorithmEnum
  property_count: 0
  slug: auth0-clientcredentialalgorithmenum
- name: ClientCredentials
  property_count: 4
  slug: auth0-clientcredentials
- name: ClientCredentialTypeEnum
  property_count: 0
  slug: auth0-clientcredentialtypeenum
- name: ClientDefaultOrganization
  property_count: 2
  slug: auth0-clientdefaultorganization
- name: ClientDefaultOrganizationFlowsEnum
  property_count: 0
  slug: auth0-clientdefaultorganizationflowsenum
- name: ClientEncryptionKey
  property_count: 3
  slug: auth0-clientencryptionkey
- name: ClientExternalMetadataCreatedByEnum
  property_count: 0
  slug: auth0-clientexternalmetadatacreatedbyenum
- name: ClientExternalMetadataTypeEnum
  property_count: 0
  slug: auth0-clientexternalmetadatatypeenum
- name: ClientGrantAllowAnyOrganizationEnum
  property_count: 0
  slug: auth0-clientgrantallowanyorganizationenum
- name: ClientGrantDefaultForEnum
  property_count: 0
  slug: auth0-clientgrantdefaultforenum
- name: ClientGrantOrganizationNullableUsageEnum
  property_count: 0
  slug: auth0-clientgrantorganizationnullableusageenum
- name: ClientGrantOrganizationUsageEnum
  property_count: 0
  slug: auth0-clientgrantorganizationusageenum
- name: ClientGrantResponseContent
  property_count: 11
  slug: auth0-clientgrantresponsecontent
- name: ClientGrantSubjectTypeEnum
  property_count: 0
  slug: auth0-clientgrantsubjecttypeenum
- name: ClientJwtConfiguration
  property_count: 4
  slug: auth0-clientjwtconfiguration
- name: ClientJwtConfigurationScopes
  property_count: 0
  slug: auth0-clientjwtconfigurationscopes
- name: ClientMetadata
  property_count: 0
  slug: auth0-clientmetadata
- name: ClientMobile
  property_count: 2
  slug: auth0-clientmobile
- name: ClientMobileAndroid
  property_count: 2
  slug: auth0-clientmobileandroid
- name: ClientMobileiOS
  property_count: 2
  slug: auth0-clientmobileios
- name: ClientMyOrganizationConfigurationAllowedStrategiesEnum
  property_count: 0
  slug: auth0-clientmyorganizationconfigurationallowedstrategiesenum
- name: ClientMyOrganizationDeletionBehaviorEnum
  property_count: 0
  slug: auth0-clientmyorganizationdeletionbehaviorenum
- name: ClientMyOrganizationPatchConfiguration
  property_count: 4
  slug: auth0-clientmyorganizationpatchconfiguration
- name: ClientMyOrganizationPostConfiguration
  property_count: 4
  slug: auth0-clientmyorganizationpostconfiguration
- name: ClientMyOrganizationResponseConfiguration
  property_count: 4
  slug: auth0-clientmyorganizationresponseconfiguration
- name: ClientOIDCBackchannelLogoutInitiators
  property_count: 2
  slug: auth0-clientoidcbackchannellogoutinitiators
- name: ClientOIDCBackchannelLogoutInitiatorsEnum
  property_count: 0
  slug: auth0-clientoidcbackchannellogoutinitiatorsenum
- name: ClientOIDCBackchannelLogoutInitiatorsModeEnum
  property_count: 0
  slug: auth0-clientoidcbackchannellogoutinitiatorsmodeenum
- name: ClientOIDCBackchannelLogoutSessionMetadata
  property_count: 1
  slug: auth0-clientoidcbackchannellogoutsessionmetadata
- name: ClientOIDCBackchannelLogoutSettings
  property_count: 3
  slug: auth0-clientoidcbackchannellogoutsettings
- name: ClientOrganizationDiscoveryEnum
  property_count: 0
  slug: auth0-clientorganizationdiscoveryenum
- name: ClientOrganizationRequireBehaviorEnum
  property_count: 0
  slug: auth0-clientorganizationrequirebehaviorenum
- name: ClientOrganizationRequireBehaviorPatchEnum
  property_count: 0
  slug: auth0-clientorganizationrequirebehaviorpatchenum
- name: ClientOrganizationUsageEnum
  property_count: 0
  slug: auth0-clientorganizationusageenum
- name: ClientOrganizationUsagePatchEnum
  property_count: 0
  slug: auth0-clientorganizationusagepatchenum
- name: ClientRedirectionPolicyEnum
  property_count: 0
  slug: auth0-clientredirectionpolicyenum
- name: ClientRefreshTokenConfiguration
  property_count: 8
  slug: auth0-clientrefreshtokenconfiguration
- name: ClientRefreshTokenPolicy
  property_count: 2
  slug: auth0-clientrefreshtokenpolicy
- name: ClientSessionTransferAllowedAuthenticationMethodsEnum
  property_count: 0
  slug: auth0-clientsessiontransferallowedauthenticationmethodsenum
- name: ClientSessionTransferConfiguration
  property_count: 7
  slug: auth0-clientsessiontransferconfiguration
- name: ClientSessionTransferDelegationConfiguration
  property_count: 2
  slug: auth0-clientsessiontransferdelegationconfiguration
- name: ClientSessionTransferDelegationDeviceBindingEnum
  property_count: 0
  slug: auth0-clientsessiontransferdelegationdevicebindingenum
- name: ClientSessionTransferDeviceBindingEnum
  property_count: 0
  slug: auth0-clientsessiontransferdevicebindingenum
- name: ClientSignedRequestObjectWithCredentialId
  property_count: 2
  slug: auth0-clientsignedrequestobjectwithcredentialid
- name: ClientSignedRequestObjectWithPublicKey
  property_count: 2
  slug: auth0-clientsignedrequestobjectwithpublickey
- name: ClientSigningKey
  property_count: 3
  slug: auth0-clientsigningkey
- name: ClientSigningKeys
  property_count: 0
  slug: auth0-clientsigningkeys
- name: ClientThirdPartySecurityModeEnum
  property_count: 0
  slug: auth0-clientthirdpartysecuritymodeenum
- name: ClientTokenEndpointAuthMethodEnum
  property_count: 0
  slug: auth0-clienttokenendpointauthmethodenum
- name: ClientTokenEndpointAuthMethodOrNullEnum
  property_count: 0
  slug: auth0-clienttokenendpointauthmethodornullenum
- name: ClientTokenExchangeConfiguration
  property_count: 1
  slug: auth0-clienttokenexchangeconfiguration
- name: ClientTokenExchangeConfigurationOrNull
  property_count: 1
  slug: auth0-clienttokenexchangeconfigurationornull
- name: ClientTokenExchangeTypeEnum
  property_count: 0
  slug: auth0-clienttokenexchangetypeenum
- name: Condition
  property_count: 4
  slug: auth0-condition
- name: ConnectedAccount
  property_count: 9
  slug: auth0-connectedaccount
- name: ConnectedAccountAccessTypeEnum
  property_count: 0
  slug: auth0-connectedaccountaccesstypeenum
- name: Auth0 Connection
  property_count: 0
  slug: auth0-connection
- name: ConnectionAccessTokenURLOAuth1
  property_count: 0
  slug: auth0-connectionaccesstokenurloauth1
- name: ConnectionAcrValuesSupported
  property_count: 0
  slug: auth0-connectionacrvaluessupported
- name: ConnectionAdminAccessTokenExpiresInGoogleApps
  property_count: 0
  slug: auth0-connectionadminaccesstokenexpiresingoogleapps
- name: ConnectionAdminAccessTokenGoogleApps
  property_count: 0
  slug: auth0-connectionadminaccesstokengoogleapps
- name: ConnectionAdminRefreshTokenGoogleApps
  property_count: 0
  slug: auth0-connectionadminrefreshtokengoogleapps
- name: ConnectionAgentIPAD
  property_count: 0
  slug: auth0-connectionagentipad
- name: ConnectionAgentModeAD
  property_count: 0
  slug: auth0-connectionagentmodead
- name: ConnectionAgentVersionAD
  property_count: 0
  slug: auth0-connectionagentversionad
- name: ConnectionAllowedAudiencesGoogleOAuth2
  property_count: 0
  slug: auth0-connectionallowedaudiencesgoogleoauth2
- name: ConnectionApiBehaviorEnum
  property_count: 0
  slug: auth0-connectionapibehaviorenum
- name: ConnectionApiEnableGroups
  property_count: 0
  slug: auth0-connectionapienablegroups
- name: ConnectionApiEnableGroupsGoogleApps
  property_count: 0
  slug: auth0-connectionapienablegroupsgoogleapps
- name: ConnectionApiEnableUsers
  property_count: 0
  slug: auth0-connectionapienableusers
- name: ConnectionApiEnableUsersGoogleApps
  property_count: 0
  slug: auth0-connectionapienableusersgoogleapps
- name: ConnectionAppDomainAzureAD
  property_count: 0
  slug: auth0-connectionappdomainazuread
- name: ConnectionAssertionDecryptionAlgorithmProfileEnum
  property_count: 0
  slug: auth0-connectionassertiondecryptionalgorithmprofileenum
- name: ConnectionAssertionDecryptionSettings
  property_count: 2
  slug: auth0-connectionassertiondecryptionsettings
- name: ConnectionAttributeIdentifier
  property_count: 2
  slug: auth0-connectionattributeidentifier
- name: ConnectionAttributeMapAttributes
  property_count: 0
  slug: auth0-connectionattributemapattributes
- name: ConnectionAttributeMapOIDC
  property_count: 3
  slug: auth0-connectionattributemapoidc
- name: ConnectionAttributeMapOkta
  property_count: 3
  slug: auth0-connectionattributemapokta
- name: ConnectionAttributeMapUserinfoScope
  property_count: 0
  slug: auth0-connectionattributemapuserinfoscope
- name: ConnectionAttributes
  property_count: 3
  slug: auth0-connectionattributes
- name: ConnectionAuthenticationMethods
  property_count: 4
  slug: auth0-connectionauthenticationmethods
- name: ConnectionAuthenticationPurpose
  property_count: 1
  slug: auth0-connectionauthenticationpurpose
- name: ConnectionAuthorizationEndpoint
  property_count: 0
  slug: auth0-connectionauthorizationendpoint
- name: ConnectionAuthorizationEndpointOAuth2
  property_count: 0
  slug: auth0-connectionauthorizationendpointoauth2
- name: ConnectionAuthParamsAdditionalPropertiesOAuth2
  property_count: 0
  slug: auth0-connectionauthparamsadditionalpropertiesoauth2
- name: ConnectionAuthParamsEmail
  property_count: 0
  slug: auth0-connectionauthparamsemail
- name: ConnectionAuthParamsMap
  property_count: 0
  slug: auth0-connectionauthparamsmap
- name: ConnectionAuthParamsOAuth2
  property_count: 0
  slug: auth0-connectionauthparamsoauth2
- name: ConnectionBaseUrlExact
  property_count: 0
  slug: auth0-connectionbaseurlexact
- name: ConnectionBruteForceProtection
  property_count: 0
  slug: auth0-connectionbruteforceprotection
- name: ConnectionCalculatedThumbprintSAML
  property_count: 0
  slug: auth0-connectioncalculatedthumbprintsaml
- name: ConnectionCertsAD
  property_count: 0
  slug: auth0-connectioncertsad
- name: ConnectionClaimsLocalesSupported
  property_count: 0
  slug: auth0-connectionclaimslocalessupported
- name: ConnectionClaimsParameterSupported
  property_count: 0
  slug: auth0-connectionclaimsparametersupported
- name: ConnectionClaimsSupported
  property_count: 0
  slug: auth0-connectionclaimssupported
- name: ConnectionClaimTypesSupported
  property_count: 0
  slug: auth0-connectionclaimtypessupported
- name: ConnectionClientId
  property_count: 0
  slug: auth0-connectionclientid
- name: ConnectionClientIdAmazon
  property_count: 0
  slug: auth0-connectionclientidamazon
- name: ConnectionClientIdAzureAD
  property_count: 0
  slug: auth0-connectionclientidazuread
- name: ConnectionClientIDBitbucket
  property_count: 0
  slug: auth0-connectionclientidbitbucket
- name: ConnectionClientIdExact
  property_count: 0
  slug: auth0-connectionclientidexact
- name: ConnectionClientIdFacebook
  property_count: 0
  slug: auth0-connectionclientidfacebook
- name: ConnectionClientIdGoogleApps
  property_count: 0
  slug: auth0-connectionclientidgoogleapps
- name: ConnectionClientIdGoogleOAuth2
  property_count: 0
  slug: auth0-connectionclientidgoogleoauth2
- name: ConnectionClientIdLine
  property_count: 0
  slug: auth0-connectionclientidline
- name: ConnectionClientIdLinkedin
  property_count: 0
  slug: auth0-connectionclientidlinkedin
- name: ConnectionClientIdOAuth1
  property_count: 0
  slug: auth0-connectionclientidoauth1
- name: ConnectionClientIdOAuth2
  property_count: 0
  slug: auth0-connectionclientidoauth2
- name: ConnectionClientIdOIDC
  property_count: 0
  slug: auth0-connectionclientidoidc
- name: ConnectionClientIdPaypal
  property_count: 0
  slug: auth0-connectionclientidpaypal
- name: ConnectionClientIdSalesforce
  property_count: 0
  slug: auth0-connectionclientidsalesforce
- name: ConnectionClientIdWindowsLive
  property_count: 0
  slug: auth0-connectionclientidwindowslive
- name: ConnectionClientProtocolSAML
  property_count: 0
  slug: auth0-connectionclientprotocolsaml
- name: ConnectionClientSecret
  property_count: 0
  slug: auth0-connectionclientsecret
- name: ConnectionClientSecretAmazon
  property_count: 0
  slug: auth0-connectionclientsecretamazon
- name: ConnectionClientSecretAzureAD
  property_count: 0
  slug: auth0-connectionclientsecretazuread
- name: ConnectionClientSecretBitbucket
  property_count: 0
  slug: auth0-connectionclientsecretbitbucket
- name: ConnectionClientSecretExact
  property_count: 0
  slug: auth0-connectionclientsecretexact
- name: ConnectionClientSecretFacebook
  property_count: 0
  slug: auth0-connectionclientsecretfacebook
- name: ConnectionClientSecretGoogleApps
  property_count: 0
  slug: auth0-connectionclientsecretgoogleapps
- name: ConnectionClientSecretGoogleOAuth2
  property_count: 0
  slug: auth0-connectionclientsecretgoogleoauth2
- name: ConnectionClientSecretLine
  property_count: 0
  slug: auth0-connectionclientsecretline
- name: ConnectionClientSecretLinkedin
  property_count: 0
  slug: auth0-connectionclientsecretlinkedin
- name: ConnectionClientSecretOAuth1
  property_count: 0
  slug: auth0-connectionclientsecretoauth1
- name: ConnectionClientSecretOAuth2
  property_count: 0
  slug: auth0-connectionclientsecretoauth2
- name: ConnectionClientSecretOIDC
  property_count: 0
  slug: auth0-connectionclientsecretoidc
- name: ConnectionClientSecretPaypal
  property_count: 0
  slug: auth0-connectionclientsecretpaypal
- name: ConnectionClientSecretSalesforce
  property_count: 0
  slug: auth0-connectionclientsecretsalesforce
- name: ConnectionClientSecretWindowsLive
  property_count: 0
  slug: auth0-connectionclientsecretwindowslive
- name: ConnectionCommon
  property_count: 4
  slug: auth0-connectioncommon
- name: ConnectionCommunityBaseUrlSalesforce
  property_count: 0
  slug: auth0-connectioncommunitybaseurlsalesforce
- name: ConnectionConfiguration
  property_count: 0
  slug: auth0-connectionconfiguration
- name: ConnectionConnectedAccountsPurpose
  property_count: 2
  slug: auth0-connectionconnectedaccountspurpose
- name: ConnectionConnectedAccountsPurposeXAA
  property_count: 1
  slug: auth0-connectionconnectedaccountspurposexaa
- name: ConnectionConnectionSettings
  property_count: 1
  slug: auth0-connectionconnectionsettings
- name: ConnectionConnectionSettingsPkceEnum
  property_count: 0
  slug: auth0-connectionconnectionsettingspkceenum
- name: ConnectionCustomHeadersOAuth2
  property_count: 0
  slug: auth0-connectioncustomheadersoauth2
- name: ConnectionCustomScripts
  property_count: 9
  slug: auth0-connectioncustomscripts
- name: ConnectionDebugSAML
  property_count: 0
  slug: auth0-connectiondebugsaml
- name: ConnectionDecryptionKeySAML
  property_count: 0
  slug: auth0-connectiondecryptionkeysaml
- name: ConnectionDestinationUrlSAML
  property_count: 0
  slug: auth0-connectiondestinationurlsaml
- name: ConnectionDigestAlgorithmEnumSAML
  property_count: 0
  slug: auth0-connectiondigestalgorithmenumsaml
- name: ConnectionDigestAlgorithmSAML
  property_count: 0
  slug: auth0-connectiondigestalgorithmsaml
- name: ConnectionDisableSelfServiceChangePassword
  property_count: 0
  slug: auth0-connectiondisableselfservicechangepassword
- name: ConnectionDisableSignup
  property_count: 0
  slug: auth0-connectiondisablesignup
- name: ConnectionDisableSignupSMS
  property_count: 0
  slug: auth0-connectiondisablesignupsms
- name: ConnectionDiscoveryUrl
  property_count: 0
  slug: auth0-connectiondiscoveryurl
- name: ConnectionDisplayName
  property_count: 0
  slug: auth0-connectiondisplayname
- name: ConnectionDisplayValuesSupported
  property_count: 0
  slug: auth0-connectiondisplayvaluessupported
- name: ConnectionDomainAliases
  property_count: 0
  slug: auth0-connectiondomainaliases
- name: ConnectionDomainAliasesAD
  property_count: 0
  slug: auth0-connectiondomainaliasesad
- name: ConnectionDomainAliasesAzureAD
  property_count: 0
  slug: auth0-connectiondomainaliasesazuread
- name: ConnectionDomainAliasesItems
  property_count: 0
  slug: auth0-connectiondomainaliasesitems
- name: ConnectionDomainAliasesSAML
  property_count: 0
  slug: auth0-connectiondomainaliasessaml
- name: ConnectionDomainGoogleApps
  property_count: 0
  slug: auth0-connectiondomaingoogleapps
- name: ConnectionDomainOkta
  property_count: 0
  slug: auth0-connectiondomainokta
- name: ConnectionDpopSigningAlgEnum
  property_count: 0
  slug: auth0-connectiondpopsigningalgenum
- name: ConnectionDpopSigningAlgValuesSupported
  property_count: 0
  slug: auth0-connectiondpopsigningalgvaluessupported
- name: ConnectionEmailBodyEmail
  property_count: 0
  slug: auth0-connectionemailbodyemail
- name: ConnectionEmailEmail
  property_count: 4
  slug: auth0-connectionemailemail
- name: ConnectionEmailFromEmail
  property_count: 0
  slug: auth0-connectionemailfromemail
- name: ConnectionEmailOtpAuthenticationMethod
  property_count: 1
  slug: auth0-connectionemailotpauthenticationmethod
- name: ConnectionEmailSubjectEmail
  property_count: 0
  slug: auth0-connectionemailsubjectemail
- name: ConnectionEnabledClient
  property_count: 1
  slug: auth0-connectionenabledclient
- name: ConnectionEnabledClients
  property_count: 0
  slug: auth0-connectionenabledclients
- name: ConnectionEnabledDatabaseCustomization
  property_count: 0
  slug: auth0-connectionenableddatabasecustomization
- name: ConnectionEnableScriptContext
  property_count: 0
  slug: auth0-connectionenablescriptcontext
- name: ConnectionEndSessionEndpoint
  property_count: 0
  slug: auth0-connectionendsessionendpoint
- name: ConnectionEndSessionEndpointOAuth2
  property_count: 0
  slug: auth0-connectionendsessionendpointoauth2
- name: ConnectionEntityIdSAML
  property_count: 0
  slug: auth0-connectionentityidsaml
- name: ConnectionExtAdmin
  property_count: 0
  slug: auth0-connectionextadmin
- name: ConnectionExtAgreedTerms
  property_count: 0
  slug: auth0-connectionextagreedterms
- name: ConnectionExtAgreedTermsGoogleApps
  property_count: 0
  slug: auth0-connectionextagreedtermsgoogleapps
- name: ConnectionExtAssignedPlans
  property_count: 0
  slug: auth0-connectionextassignedplans
- name: ConnectionExtGroups
  property_count: 0
  slug: auth0-connectionextgroups
- name: ConnectionExtGroupsAzureAD
  property_count: 0
  slug: auth0-connectionextgroupsazuread
- name: ConnectionExtGroupsGoogleApps
  property_count: 0
  slug: auth0-connectionextgroupsgoogleapps
- name: ConnectionExtIsAdminGoogleApps
  property_count: 0
  slug: auth0-connectionextisadmingoogleapps
- name: ConnectionExtIsSuspended
  property_count: 0
  slug: auth0-connectionextissuspended
- name: ConnectionExtIsSuspendedGoogleApps
  property_count: 0
  slug: auth0-connectionextissuspendedgoogleapps
- name: ConnectionExtProfile
  property_count: 0
  slug: auth0-connectionextprofile
- name: ConnectionFederatedConnectionsAccessTokens
  property_count: 1
  slug: auth0-connectionfederatedconnectionsaccesstokens
- name: ConnectionFieldsMap
  property_count: 0
  slug: auth0-connectionfieldsmap
- name: ConnectionFieldsMapSAML
  property_count: 0
  slug: auth0-connectionfieldsmapsaml
- name: ConnectionForList
  property_count: 11
  slug: auth0-connectionforlist
- name: ConnectionForOrganization
  property_count: 4
  slug: auth0-connectionfororganization
- name: ConnectionForwardReqInfoSMS
  property_count: 0
  slug: auth0-connectionforwardreqinfosms
- name: ConnectionFreeformScopesAmazon
  property_count: 0
  slug: auth0-connectionfreeformscopesamazon
- name: ConnectionFreeformScopesGoogleOAuth2
  property_count: 0
  slug: auth0-connectionfreeformscopesgoogleoauth2
- name: ConnectionFreeformScopesLinkedin
  property_count: 0
  slug: auth0-connectionfreeformscopeslinkedin
- name: ConnectionFreeformScopesPaypal
  property_count: 0
  slug: auth0-connectionfreeformscopespaypal
- name: ConnectionFreeformScopesSalesforce
  property_count: 0
  slug: auth0-connectionfreeformscopessalesforce
- name: ConnectionFreeformScopesWindowsLive
  property_count: 0
  slug: auth0-connectionfreeformscopeswindowslive
- name: ConnectionFromSMS
  property_count: 0
  slug: auth0-connectionfromsms
- name: ConnectionGatewayAuthentication
  property_count: 5
  slug: auth0-connectiongatewayauthentication
- name: ConnectionGatewayAuthenticationAudienceSMS
  property_count: 0
  slug: auth0-connectiongatewayauthenticationaudiencesms
- name: ConnectionGatewayAuthenticationMethodSMS
  property_count: 0
  slug: auth0-connectiongatewayauthenticationmethodsms
- name: ConnectionGatewayAuthenticationSMS
  property_count: 5
  slug: auth0-connectiongatewayauthenticationsms
- name: ConnectionGatewayAuthenticationSubjectSMS
  property_count: 0
  slug: auth0-connectiongatewayauthenticationsubjectsms
- name: ConnectionGatewayUrlSMS
  property_count: 0
  slug: auth0-connectiongatewayurlsms
- name: ConnectionGlobalTokenRevocationJwtIssSAML
  property_count: 0
  slug: auth0-connectionglobaltokenrevocationjwtisssaml
- name: ConnectionGlobalTokenRevocationJwtSubSAML
  property_count: 0
  slug: auth0-connectionglobaltokenrevocationjwtsubsaml
- name: ConnectionGrantTypesSupported
  property_count: 0
  slug: auth0-connectiongranttypessupported
- name: ConnectionHandleLoginFromSocialGoogleApps
  property_count: 0
  slug: auth0-connectionhandleloginfromsocialgoogleapps
- name: ConnectionHttpsUrlWithHttpFallback
  property_count: 0
  slug: auth0-connectionhttpsurlwithhttpfallback
- name: ConnectionHttpsUrlWithHttpFallback2048
  property_count: 0
  slug: auth0-connectionhttpsurlwithhttpfallback2048
- name: ConnectionHttpsUrlWithHttpFallback255
  property_count: 0
  slug: auth0-connectionhttpsurlwithhttpfallback255
- name: ConnectionIconUrl
  property_count: 0
  slug: auth0-connectioniconurl
- name: ConnectionIconUrlADFS
  property_count: 0
  slug: auth0-connectioniconurladfs
- name: ConnectionIconUrlAzureAD
  property_count: 0
  slug: auth0-connectioniconurlazuread
- name: ConnectionIconUrlGoogleApps
  property_count: 0
  slug: auth0-connectioniconurlgoogleapps
- name: ConnectionIconUrlGoogleOAuth2
  property_count: 0
  slug: auth0-connectioniconurlgoogleoauth2
- name: ConnectionIconUrlSAML
  property_count: 0
  slug: auth0-connectioniconurlsaml
- name: ConnectionId
  property_count: 0
  slug: auth0-connectionid
- name: ConnectionIdentifierPrecedence
  property_count: 0
  slug: auth0-connectionidentifierprecedence
- name: ConnectionIdentifierPrecedenceEnum
  property_count: 0
  slug: auth0-connectionidentifierprecedenceenum
- name: ConnectionIdentityApiAzureAD
  property_count: 0
  slug: auth0-connectionidentityapiazuread
- name: ConnectionIdentityApiEnumAzureAD
  property_count: 0
  slug: auth0-connectionidentityapienumazuread
- name: ConnectionIdentityProviderEnum
  property_count: 0
  slug: auth0-connectionidentityproviderenum
- name: ConnectionIdTokenEncryptionAlgValuesSupported
  property_count: 0
  slug: auth0-connectionidtokenencryptionalgvaluessupported
- name: ConnectionIdTokenEncryptionEncValuesSupported
  property_count: 0
  slug: auth0-connectionidtokenencryptionencvaluessupported
- name: ConnectionIdTokenSignedResponseAlgEnum
  property_count: 0
  slug: auth0-connectionidtokensignedresponsealgenum
- name: ConnectionIdTokenSignedResponseAlgs
  property_count: 0
  slug: auth0-connectionidtokensignedresponsealgs
- name: ConnectionIdTokenSigningAlgValuesSupported
  property_count: 0
  slug: auth0-connectionidtokensigningalgvaluessupported
- name: ConnectionImportMode
  property_count: 0
  slug: auth0-connectionimportmode
- name: ConnectionIpsAD
  property_count: 0
  slug: auth0-connectionipsad
- name: ConnectionIsDomainConnection
  property_count: 0
  slug: auth0-connectionisdomainconnection
- name: ConnectionIssuer
  property_count: 0
  slug: auth0-connectionissuer
- name: ConnectionJwksUri
  property_count: 0
  slug: auth0-connectionjwksuri
- name: ConnectionKey
  property_count: 12
  slug: auth0-connectionkey
- name: ConnectionKeyUseEnum
  property_count: 0
  slug: auth0-connectionkeyuseenum
- name: ConnectionMappingModeEnumOIDC
  property_count: 0
  slug: auth0-connectionmappingmodeenumoidc
- name: ConnectionMappingModeEnumOkta
  property_count: 0
  slug: auth0-connectionmappingmodeenumokta
- name: ConnectionMaxGroupsToRetrieve
  property_count: 0
  slug: auth0-connectionmaxgroupstoretrieve
- name: ConnectionMessagingServiceSidSMS
  property_count: 0
  slug: auth0-connectionmessagingservicesidsms
- name: ConnectionMetadataUrlSAML
  property_count: 0
  slug: auth0-connectionmetadataurlsaml
- name: ConnectionMetadataXml
  property_count: 0
  slug: auth0-connectionmetadataxml
- name: ConnectionMetadataXmlADFS
  property_count: 0
  slug: auth0-connectionmetadataxmladfs
- name: ConnectionMetadataXmlSAML
  property_count: 0
  slug: auth0-connectionmetadataxmlsaml
- name: ConnectionMfa
  property_count: 2
  slug: auth0-connectionmfa
- name: ConnectionName
  property_count: 0
  slug: auth0-connectionname
- name: ConnectionNamePrefixTemplate
  property_count: 0
  slug: auth0-connectionnameprefixtemplate
- name: ConnectionNonPersistentAttrs
  property_count: 0
  slug: auth0-connectionnonpersistentattrs
- name: ConnectionOpPolicyUri
  property_count: 0
  slug: auth0-connectionoppolicyuri
- name: ConnectionOptions
  property_count: 0
  slug: auth0-connectionoptions
- name: ConnectionOptionsAD
  property_count: 17
  slug: auth0-connectionoptionsad
- name: ConnectionOptionsADFS
  property_count: 13
  slug: auth0-connectionoptionsadfs
- name: ConnectionOptionsAmazon
  property_count: 8
  slug: auth0-connectionoptionsamazon
- name: ConnectionOptionsApple
  property_count: 10
  slug: auth0-connectionoptionsapple
- name: ConnectionOptionsAuth0
  property_count: 22
  slug: auth0-connectionoptionsauth0
- name: ConnectionOptionsAuth0OIDC
  property_count: 2
  slug: auth0-connectionoptionsauth0oidc
- name: ConnectionOptionsAzureAD
  property_count: 67
  slug: auth0-connectionoptionsazuread
- name: ConnectionOptionsBaidu
  property_count: 0
  slug: auth0-connectionoptionsbaidu
- name: ConnectionOptionsBitbucket
  property_count: 6
  slug: auth0-connectionoptionsbitbucket
- name: ConnectionOptionsBitly
  property_count: 0
  slug: auth0-connectionoptionsbitly
- name: ConnectionOptionsBox
  property_count: 0
  slug: auth0-connectionoptionsbox
- name: ConnectionOptionsClientIdGithub
  property_count: 0
  slug: auth0-connectionoptionsclientidgithub
- name: ConnectionOptionsClientIdTwitter
  property_count: 0
  slug: auth0-connectionoptionsclientidtwitter
- name: ConnectionOptionsClientSecretGithub
  property_count: 0
  slug: auth0-connectionoptionsclientsecretgithub
- name: ConnectionOptionsClientSecretTwitter
  property_count: 0
  slug: auth0-connectionoptionsclientsecrettwitter
- name: ConnectionOptionsCommon
  property_count: 1
  slug: auth0-connectionoptionscommon
- name: ConnectionOptionsCommonOIDC
  property_count: 22
  slug: auth0-connectionoptionscommonoidc
- name: ConnectionOptionsCommonSAML
  property_count: 16
  slug: auth0-connectionoptionscommonsaml
- name: ConnectionOptionsCustom
  property_count: 0
  slug: auth0-connectionoptionscustom
- name: ConnectionOptionsDaccount
  property_count: 0
  slug: auth0-connectionoptionsdaccount
- name: ConnectionOptionsDeflateSAML
  property_count: 0
  slug: auth0-connectionoptionsdeflatesaml
- name: ConnectionOptionsDropbox
  property_count: 0
  slug: auth0-connectionoptionsdropbox
- name: ConnectionOptionsDwolla
  property_count: 0
  slug: auth0-connectionoptionsdwolla
- name: ConnectionOptionsEmail
  property_count: 6
  slug: auth0-connectionoptionsemail
- name: ConnectionOptionsEvernote
  property_count: 0
  slug: auth0-connectionoptionsevernote
- name: ConnectionOptionsExact
  property_count: 6
  slug: auth0-connectionoptionsexact
- name: ConnectionOptionsFacebook
  property_count: 47
  slug: auth0-connectionoptionsfacebook
- name: ConnectionOptionsFitbit
  property_count: 0
  slug: auth0-connectionoptionsfitbit
- name: ConnectionOptionsFreeformScopesGithub
  property_count: 0
  slug: auth0-connectionoptionsfreeformscopesgithub
- name: ConnectionOptionsGitHub
  property_count: 26
  slug: auth0-connectionoptionsgithub
- name: ConnectionOptionsGoogleApps
  property_count: 25
  slug: auth0-connectionoptionsgoogleapps
- name: ConnectionOptionsGoogleOAuth2
  property_count: 73
  slug: auth0-connectionoptionsgoogleoauth2
- name: ConnectionOptionsIdpInitiatedClientProtocolEnumSAML
  property_count: 0
  slug: auth0-connectionoptionsidpinitiatedclientprotocolenumsaml
- name: ConnectionOptionsIdpinitiatedSAML
  property_count: 4
  slug: auth0-connectionoptionsidpinitiatedsaml
- name: ConnectionOptionsInstagram
  property_count: 0
  slug: auth0-connectionoptionsinstagram
- name: ConnectionOptionsIP
  property_count: 0
  slug: auth0-connectionoptionsip
- name: ConnectionOptionsLine
  property_count: 8
  slug: auth0-connectionoptionsline
- name: ConnectionOptionsLinkedin
  property_count: 13
  slug: auth0-connectionoptionslinkedin
- name: ConnectionOptionsOAuth1
  property_count: 8
  slug: auth0-connectionoptionsoauth1
- name: ConnectionOptionsOAuth1Common
  property_count: 4
  slug: auth0-connectionoptionsoauth1common
- name: ConnectionOptionsOAuth2
  property_count: 16
  slug: auth0-connectionoptionsoauth2
- name: ConnectionOptionsOAuth2Common
  property_count: 5
  slug: auth0-connectionoptionsoauth2common
- name: ConnectionOptionsOffice365
  property_count: 2
  slug: auth0-connectionoptionsoffice365
- name: ConnectionOptionsOIDC
  property_count: 3
  slug: auth0-connectionoptionsoidc
- name: ConnectionOptionsOIDCMetadata
  property_count: 37
  slug: auth0-connectionoptionsoidcmetadata
- name: ConnectionOptionsOkta
  property_count: 3
  slug: auth0-connectionoptionsokta
- name: ConnectionOptionsPaypal
  property_count: 9
  slug: auth0-connectionoptionspaypal
- name: ConnectionOptionsPingFederate
  property_count: 2
  slug: auth0-connectionoptionspingfederate
- name: ConnectionOptionsPlanningCenter
  property_count: 0
  slug: auth0-connectionoptionsplanningcenter
- name: ConnectionOptionsProtocolEnumTwitter
  property_count: 0
  slug: auth0-connectionoptionsprotocolenumtwitter
- name: ConnectionOptionsSalesforce
  property_count: 7
  slug: auth0-connectionoptionssalesforce
- name: ConnectionOptionsSalesforceCommunity
  property_count: 1
  slug: auth0-connectionoptionssalesforcecommunity
- name: ConnectionOptionsSAML
  property_count: 15
  slug: auth0-connectionoptionssaml
- name: ConnectionOptionsScopeGithub
  property_count: 0
  slug: auth0-connectionoptionsscopegithub
- name: ConnectionOptionsScopeTwitter
  property_count: 0
  slug: auth0-connectionoptionsscopetwitter
- name: ConnectionOptionsSharepoint
  property_count: 0
  slug: auth0-connectionoptionssharepoint
- name: ConnectionOptionsShop
  property_count: 0
  slug: auth0-connectionoptionsshop
- name: ConnectionOptionsShopify
  property_count: 0
  slug: auth0-connectionoptionsshopify
- name: ConnectionOptionsSMS
  property_count: 14
  slug: auth0-connectionoptionssms
- name: ConnectionOptionsSoundcloud
  property_count: 0
  slug: auth0-connectionoptionssoundcloud
- name: ConnectionOptionsThirtySevenSignals
  property_count: 0
  slug: auth0-connectionoptionsthirtysevensignals
- name: ConnectionOptionsTwitter
  property_count: 11
  slug: auth0-connectionoptionstwitter
- name: ConnectionOptionsUntappd
  property_count: 0
  slug: auth0-connectionoptionsuntappd
- name: ConnectionOptionsVkontakte
  property_count: 0
  slug: auth0-connectionoptionsvkontakte
- name: ConnectionOptionsWeibo
  property_count: 0
  slug: auth0-connectionoptionsweibo
- name: ConnectionOptionsWindowsLive
  property_count: 65
  slug: auth0-connectionoptionswindowslive
- name: ConnectionOptionsWordpress
  property_count: 0
  slug: auth0-connectionoptionswordpress
- name: ConnectionOptionsYahoo
  property_count: 0
  slug: auth0-connectionoptionsyahoo
- name: ConnectionOptionsYandex
  property_count: 0
  slug: auth0-connectionoptionsyandex
- name: ConnectionOpTosUri
  property_count: 0
  slug: auth0-connectionoptosuri
- name: ConnectionPasskeyAuthenticationMethod
  property_count: 1
  slug: auth0-connectionpasskeyauthenticationmethod
- name: ConnectionPasskeyChallengeUIEnum
  property_count: 0
  slug: auth0-connectionpasskeychallengeuienum
- name: ConnectionPasskeyOptions
  property_count: 3
  slug: auth0-connectionpasskeyoptions
- name: ConnectionPasswordAuthenticationMethod
  property_count: 3
  slug: auth0-connectionpasswordauthenticationmethod
- name: ConnectionPasswordComplexityOptions
  property_count: 1
  slug: auth0-connectionpasswordcomplexityoptions
- name: ConnectionPasswordDictionaryOptions
  property_count: 2
  slug: auth0-connectionpassworddictionaryoptions
- name: ConnectionPasswordHistoryOptions
  property_count: 2
  slug: auth0-connectionpasswordhistoryoptions
- name: ConnectionPasswordNoPersonalInfoOptions
  property_count: 1
  slug: auth0-connectionpasswordnopersonalinfooptions
- name: ConnectionPasswordOptions
  property_count: 4
  slug: auth0-connectionpasswordoptions
- name: ConnectionPasswordOptionsComplexity
  property_count: 6
  slug: auth0-connectionpasswordoptionscomplexity
- name: ConnectionPasswordOptionsDictionary
  property_count: 3
  slug: auth0-connectionpasswordoptionsdictionary
- name: ConnectionPasswordOptionsHistory
  property_count: 2
  slug: auth0-connectionpasswordoptionshistory
- name: ConnectionPasswordOptionsProfileData
  property_count: 2
  slug: auth0-connectionpasswordoptionsprofiledata
- name: ConnectionPasswordPolicyEnum
  property_count: 0
  slug: auth0-connectionpasswordpolicyenum
- name: ConnectionPhoneOtpAuthenticationMethod
  property_count: 1
  slug: auth0-connectionphoneotpauthenticationmethod
- name: ConnectionPingFederateBaseUrl
  property_count: 0
  slug: auth0-connectionpingfederatebaseurl
- name: ConnectionPingFederateBaseUrlPingFederate
  property_count: 0
  slug: auth0-connectionpingfederatebaseurlpingfederate
- name: ConnectionProfile
  property_count: 7
  slug: auth0-connectionprofile
- name: ConnectionProfileBitbucket
  property_count: 0
  slug: auth0-connectionprofilebitbucket
- name: ConnectionProfileConfig
  property_count: 0
  slug: auth0-connectionprofileconfig
- name: ConnectionProfileEnabledFeatures
  property_count: 0
  slug: auth0-connectionprofileenabledfeatures
- name: ConnectionProfileId
  property_count: 0
  slug: auth0-connectionprofileid
- name: ConnectionProfileName
  property_count: 0
  slug: auth0-connectionprofilename
- name: ConnectionProfileOrganization
  property_count: 2
  slug: auth0-connectionprofileorganization
- name: ConnectionProfileOrganizationAssignMembershipOnLoginEnum
  property_count: 0
  slug: auth0-connectionprofileorganizationassignmembershiponloginenum
- name: ConnectionProfileOrganizationShowAsButtonEnum
  property_count: 0
  slug: auth0-connectionprofileorganizationshowasbuttonenum
- name: ConnectionProfileStrategyOverride
  property_count: 2
  slug: auth0-connectionprofilestrategyoverride
- name: ConnectionProfileStrategyOverrides
  property_count: 8
  slug: auth0-connectionprofilestrategyoverrides
- name: ConnectionProfileStrategyOverridesConnectionConfig
  property_count: 0
  slug: auth0-connectionprofilestrategyoverridesconnectionconfig
- name: ConnectionProfileStrategyOverridesEnabledFeatures
  property_count: 0
  slug: auth0-connectionprofilestrategyoverridesenabledfeatures
- name: ConnectionProfileTemplate
  property_count: 6
  slug: auth0-connectionprofiletemplate
- name: ConnectionProfileTemplateItem
  property_count: 3
  slug: auth0-connectionprofiletemplateitem
- name: ConnectionPropertiesOptions
  property_count: 36
  slug: auth0-connectionpropertiesoptions
- name: ConnectionProtocolBindingEnumSAML
  property_count: 0
  slug: auth0-connectionprotocolbindingenumsaml
- name: ConnectionProtocolBindingSAML
  property_count: 0
  slug: auth0-connectionprotocolbindingsaml
- name: ConnectionProviderEnumSMS
  property_count: 0
  slug: auth0-connectionproviderenumsms
- name: ConnectionProviderSMS
  property_count: 0
  slug: auth0-connectionprovidersms
- name: ConnectionProvisioningTicketUrl
  property_count: 0
  slug: auth0-connectionprovisioningticketurl
- name: ConnectionPurposes
  property_count: 2
  slug: auth0-connectionpurposes
- name: ConnectionRealmFallback
  property_count: 0
  slug: auth0-connectionrealmfallback
- name: ConnectionRealms
  property_count: 0
  slug: auth0-connectionrealms
- name: ConnectionRecipientUrlSAML
  property_count: 0
  slug: auth0-connectionrecipienturlsaml
- name: ConnectionRegistrationEndpoint
  property_count: 0
  slug: auth0-connectionregistrationendpoint
- name: ConnectionRequestObjectEncryptionAlgValuesSupported
  property_count: 0
  slug: auth0-connectionrequestobjectencryptionalgvaluessupported
- name: ConnectionRequestObjectEncryptionEncValuesSupported
  property_count: 0
  slug: auth0-connectionrequestobjectencryptionencvaluessupported
- name: ConnectionRequestObjectSigningAlgValuesSupported
  property_count: 0
  slug: auth0-connectionrequestobjectsigningalgvaluessupported
- name: ConnectionRequestParameterSupported
  property_count: 0
  slug: auth0-connectionrequestparametersupported
- name: ConnectionRequestTemplateSAML
  property_count: 0
  slug: auth0-connectionrequesttemplatesaml
- name: ConnectionRequestTokenURLOAuth1
  property_count: 0
  slug: auth0-connectionrequesttokenurloauth1
- name: ConnectionRequestUriParameterSupported
  property_count: 0
  slug: auth0-connectionrequesturiparametersupported
- name: ConnectionRequireRequestUriRegistration
  property_count: 0
  slug: auth0-connectionrequirerequesturiregistration
- name: ConnectionRequiresUsername
  property_count: 0
  slug: auth0-connectionrequiresusername
- name: ConnectionResponseCommon
  property_count: 2
  slug: auth0-connectionresponsecommon
- name: ConnectionResponseContentAD
  property_count: 3
  slug: auth0-connectionresponsecontentad
- name: ConnectionResponseContentADFS
  property_count: 4
  slug: auth0-connectionresponsecontentadfs
- name: ConnectionResponseContentAmazon
  property_count: 2
  slug: auth0-connectionresponsecontentamazon
- name: ConnectionResponseContentApple
  property_count: 2
  slug: auth0-connectionresponsecontentapple
- name: ConnectionResponseContentAuth0
  property_count: 2
  slug: auth0-connectionresponsecontentauth0
- name: ConnectionResponseContentAuth0OIDC
  property_count: 2
  slug: auth0-connectionresponsecontentauth0oidc
- name: ConnectionResponseContentAzureAD
  property_count: 4
  slug: auth0-connectionresponsecontentazuread
- name: ConnectionResponseContentBaidu
  property_count: 2
  slug: auth0-connectionresponsecontentbaidu
- name: ConnectionResponseContentBitbucket
  property_count: 2
  slug: auth0-connectionresponsecontentbitbucket
- name: ConnectionResponseContentBitly
  property_count: 2
  slug: auth0-connectionresponsecontentbitly
- name: ConnectionResponseContentBox
  property_count: 2
  slug: auth0-connectionresponsecontentbox
- name: ConnectionResponseContentCustom
  property_count: 3
  slug: auth0-connectionresponsecontentcustom
- name: ConnectionResponseContentDaccount
  property_count: 2
  slug: auth0-connectionresponsecontentdaccount
- name: ConnectionResponseContentDropbox
  property_count: 2
  slug: auth0-connectionresponsecontentdropbox
- name: ConnectionResponseContentDwolla
  property_count: 2
  slug: auth0-connectionresponsecontentdwolla
- name: ConnectionResponseContentEmail
  property_count: 2
  slug: auth0-connectionresponsecontentemail
- name: ConnectionResponseContentEvernote
  property_count: 2
  slug: auth0-connectionresponsecontentevernote
- name: ConnectionResponseContentEvernoteSandbox
  property_count: 2
  slug: auth0-connectionresponsecontentevernotesandbox
- name: ConnectionResponseContentExact
  property_count: 2
  slug: auth0-connectionresponsecontentexact
- name: ConnectionResponseContentFacebook
  property_count: 2
  slug: auth0-connectionresponsecontentfacebook
- name: ConnectionResponseContentFitbit
  property_count: 2
  slug: auth0-connectionresponsecontentfitbit
- name: ConnectionResponseContentGitHub
  property_count: 2
  slug: auth0-connectionresponsecontentgithub
- name: ConnectionResponseContentGoogleApps
  property_count: 4
  slug: auth0-connectionresponsecontentgoogleapps
- name: ConnectionResponseContentGoogleOAuth2
  property_count: 2
  slug: auth0-connectionresponsecontentgoogleoauth2
- name: ConnectionResponseContentInstagram
  property_count: 2
  slug: auth0-connectionresponsecontentinstagram
- name: ConnectionResponseContentIP
  property_count: 3
  slug: auth0-connectionresponsecontentip
- name: ConnectionResponseContentLine
  property_count: 2
  slug: auth0-connectionresponsecontentline
- name: ConnectionResponseContentLinkedin
  property_count: 2
  slug: auth0-connectionresponsecontentlinkedin
- name: ConnectionResponseContentOAuth1
  property_count: 2
  slug: auth0-connectionresponsecontentoauth1
- name: ConnectionResponseContentOAuth2
  property_count: 2
  slug: auth0-connectionresponsecontentoauth2
- name: ConnectionResponseContentOffice365
  property_count: 4
  slug: auth0-connectionresponsecontentoffice365
- name: ConnectionResponseContentOIDC
  property_count: 5
  slug: auth0-connectionresponsecontentoidc
- name: ConnectionResponseContentOkta
  property_count: 3
  slug: auth0-connectionresponsecontentokta
- name: ConnectionResponseContentPaypal
  property_count: 2
  slug: auth0-connectionresponsecontentpaypal
- name: ConnectionResponseContentPaypalSandbox
  property_count: 2
  slug: auth0-connectionresponsecontentpaypalsandbox
- name: ConnectionResponseContentPingFederate
  property_count: 4
  slug: auth0-connectionresponsecontentpingfederate
- name: ConnectionResponseContentPlanningCenter
  property_count: 2
  slug: auth0-connectionresponsecontentplanningcenter
- name: ConnectionResponseContentSalesforce
  property_count: 2
  slug: auth0-connectionresponsecontentsalesforce
- name: ConnectionResponseContentSalesforceCommunity
  property_count: 2
  slug: auth0-connectionresponsecontentsalesforcecommunity
- name: ConnectionResponseContentSalesforceSandbox
  property_count: 2
  slug: auth0-connectionresponsecontentsalesforcesandbox
- name: ConnectionResponseContentSAML
  property_count: 4
  slug: auth0-connectionresponsecontentsaml
- name: ConnectionResponseContentSharepoint
  property_count: 3
  slug: auth0-connectionresponsecontentsharepoint
- name: ConnectionResponseContentShop
  property_count: 2
  slug: auth0-connectionresponsecontentshop
- name: ConnectionResponseContentShopify
  property_count: 2
  slug: auth0-connectionresponsecontentshopify
- name: ConnectionResponseContentSMS
  property_count: 2
  slug: auth0-connectionresponsecontentsms
- name: ConnectionResponseContentSoundcloud
  property_count: 2
  slug: auth0-connectionresponsecontentsoundcloud
- name: ConnectionResponseContentThirtySevenSignals
  property_count: 2
  slug: auth0-connectionresponsecontentthirtysevensignals
- name: ConnectionResponseContentTwitter
  property_count: 2
  slug: auth0-connectionresponsecontenttwitter
- name: ConnectionResponseContentUntappd
  property_count: 2
  slug: auth0-connectionresponsecontentuntappd
- name: ConnectionResponseContentVkontakte
  property_count: 2
  slug: auth0-connectionresponsecontentvkontakte
- name: ConnectionResponseContentWeibo
  property_count: 2
  slug: auth0-connectionresponsecontentweibo
- name: ConnectionResponseContentWindowsLive
  property_count: 2
  slug: auth0-connectionresponsecontentwindowslive
- name: ConnectionResponseContentWordpress
  property_count: 2
  slug: auth0-connectionresponsecontentwordpress
- name: ConnectionResponseContentYahoo
  property_count: 2
  slug: auth0-connectionresponsecontentyahoo
- name: ConnectionResponseContentYandex
  property_count: 2
  slug: auth0-connectionresponsecontentyandex
- name: ConnectionResponseModesSupported
  property_count: 0
  slug: auth0-connectionresponsemodessupported
- name: ConnectionResponseTypesSupported
  property_count: 0
  slug: auth0-connectionresponsetypessupported
- name: ConnectionScopeAmazon
  property_count: 0
  slug: auth0-connectionscopeamazon
- name: ConnectionScopeArray
  property_count: 0
  slug: auth0-connectionscopearray
- name: ConnectionScopeArrayFacebook
  property_count: 0
  slug: auth0-connectionscopearrayfacebook
- name: ConnectionScopeArrayWindowsLive
  property_count: 0
  slug: auth0-connectionscopearraywindowslive
- name: ConnectionScopeAzureAD
  property_count: 0
  slug: auth0-connectionscopeazuread
- name: ConnectionScopeFacebook
  property_count: 0
  slug: auth0-connectionscopefacebook
- name: ConnectionScopeGoogleApps
  property_count: 0
  slug: auth0-connectionscopegoogleapps
- name: ConnectionScopeGoogleOAuth2
  property_count: 0
  slug: auth0-connectionscopegoogleoauth2
- name: ConnectionScopeItem
  property_count: 0
  slug: auth0-connectionscopeitem
- name: ConnectionScopeItemGoogleApps
  property_count: 0
  slug: auth0-connectionscopeitemgoogleapps
- name: ConnectionScopeLinkedin
  property_count: 0
  slug: auth0-connectionscopelinkedin
- name: ConnectionScopeOAuth2
  property_count: 0
  slug: auth0-connectionscopeoauth2
- name: ConnectionScopeOIDC
  property_count: 0
  slug: auth0-connectionscopeoidc
- name: ConnectionScopePaypal
  property_count: 0
  slug: auth0-connectionscopepaypal
- name: ConnectionScopeSalesforce
  property_count: 0
  slug: auth0-connectionscopesalesforce
- name: ConnectionScopesSupported
  property_count: 0
  slug: auth0-connectionscopessupported
- name: ConnectionScriptsOAuth1
  property_count: 1
  slug: auth0-connectionscriptsoauth1
- name: ConnectionScriptsOAuth2
  property_count: 2
  slug: auth0-connectionscriptsoauth2
- name: ConnectionSendBackChannelNonce
  property_count: 0
  slug: auth0-connectionsendbackchannelnonce
- name: ConnectionServiceDocumentation
  property_count: 0
  slug: auth0-connectionservicedocumentation
- name: ConnectionSetUserRootAttributesEnum
  property_count: 0
  slug: auth0-connectionsetuserrootattributesenum
- name: ConnectionSha1Thumbprint
  property_count: 0
  slug: auth0-connectionsha1thumbprint
- name: ConnectionShouldTrustEmailVerifiedConnectionEnum
  property_count: 0
  slug: auth0-connectionshouldtrustemailverifiedconnectionenum
- name: ConnectionShowAsButton
  property_count: 0
  slug: auth0-connectionshowasbutton
- name: ConnectionSignatureAlgorithmEnumSAML
  property_count: 0
  slug: auth0-connectionsignaturealgorithmenumsaml
- name: ConnectionSignatureAlgorithmSAML
  property_count: 0
  slug: auth0-connectionsignaturealgorithmsaml
- name: ConnectionSignatureMethodOAuth1
  property_count: 0
  slug: auth0-connectionsignaturemethodoauth1
- name: ConnectionSignInEndpointAD
  property_count: 0
  slug: auth0-connectionsigninendpointad
- name: ConnectionSignInEndpointADFS
  property_count: 0
  slug: auth0-connectionsigninendpointadfs
- name: ConnectionSignInEndpointSAML
  property_count: 0
  slug: auth0-connectionsigninendpointsaml
- name: ConnectionSigningCertificateDerSAML
  property_count: 0
  slug: auth0-connectionsigningcertificatedersaml
- name: ConnectionSigningCertificatePemPingFederate
  property_count: 0
  slug: auth0-connectionsigningcertificatepempingfederate
- name: ConnectionSigningCertificatePemSAML
  property_count: 0
  slug: auth0-connectionsigningcertificatepemsaml
- name: ConnectionSigningCertSAML
  property_count: 0
  slug: auth0-connectionsigningcertsaml
- name: ConnectionSigningKeySAML
  property_count: 2
  slug: auth0-connectionsigningkeysaml
- name: ConnectionSignOutEndpointSAML
  property_count: 0
  slug: auth0-connectionsignoutendpointsaml
- name: ConnectionSignSAMLRequestSAML
  property_count: 0
  slug: auth0-connectionsignsamlrequestsaml
- name: ConnectionSignupBehaviorEnum
  property_count: 0
  slug: auth0-connectionsignupbehaviorenum
- name: ConnectionsMetadata
  property_count: 0
  slug: auth0-connectionsmetadata
- name: ConnectionStrategyEnum
  property_count: 0
  slug: auth0-connectionstrategyenum
- name: ConnectionStrategyVersionEnumLinkedin
  property_count: 0
  slug: auth0-connectionstrategyversionenumlinkedin
- name: ConnectionStrategyVersionEnumWindowsLive
  property_count: 0
  slug: auth0-connectionstrategyversionenumwindowslive
- name: ConnectionSubjectTypesSupported
  property_count: 0
  slug: auth0-connectionsubjecttypessupported
- name: ConnectionTemplateSMS
  property_count: 0
  slug: auth0-connectiontemplatesms
- name: ConnectionTemplateSyntaxEnumSMS
  property_count: 0
  slug: auth0-connectiontemplatesyntaxenumsms
- name: ConnectionTenantDomain
  property_count: 0
  slug: auth0-connectiontenantdomain
- name: ConnectionTenantDomainAD
  property_count: 0
  slug: auth0-connectiontenantdomainad
- name: ConnectionTenantDomainAzureAD
  property_count: 0
  slug: auth0-connectiontenantdomainazuread
- name: ConnectionTenantDomainGoogleApps
  property_count: 0
  slug: auth0-connectiontenantdomaingoogleapps
- name: ConnectionTenantDomainSAML
  property_count: 0
  slug: auth0-connectiontenantdomainsaml
- name: ConnectionTenantIdAzureAD
  property_count: 0
  slug: auth0-connectiontenantidazuread
- name: ConnectionThumbprints
  property_count: 0
  slug: auth0-connectionthumbprints
- name: ConnectionThumbprintsAD
  property_count: 0
  slug: auth0-connectionthumbprintsad
- name: ConnectionThumbprintsSAML
  property_count: 0
  slug: auth0-connectionthumbprintssaml
- name: ConnectionTokenEndpoint
  property_count: 0
  slug: auth0-connectiontokenendpoint
- name: ConnectionTokenEndpointAuthMethodEnum
  property_count: 0
  slug: auth0-connectiontokenendpointauthmethodenum
- name: ConnectionTokenEndpointAuthMethodsSupported
  property_count: 0
  slug: auth0-connectiontokenendpointauthmethodssupported
- name: ConnectionTokenEndpointAuthSigningAlgEnum
  property_count: 0
  slug: auth0-connectiontokenendpointauthsigningalgenum
- name: ConnectionTokenEndpointAuthSigningAlgValuesSupported
  property_count: 0
  slug: auth0-connectiontokenendpointauthsigningalgvaluessupported
- name: ConnectionTokenEndpointJwtcaAudFormatEnumOIDC
  property_count: 0
  slug: auth0-connectiontokenendpointjwtcaaudformatenumoidc
- name: ConnectionTokenEndpointOAuth2
  property_count: 0
  slug: auth0-connectiontokenendpointoauth2
- name: ConnectionTokenEndpointOIDC
  property_count: 0
  slug: auth0-connectiontokenendpointoidc
- name: ConnectionTotpEmail
  property_count: 2
  slug: auth0-connectiontotpemail
- name: ConnectionTotpLengthEmail
  property_count: 0
  slug: auth0-connectiontotplengthemail
- name: ConnectionTotpLengthPasswordless
  property_count: 0
  slug: auth0-connectiontotplengthpasswordless
- name: ConnectionTotpLengthSMS
  property_count: 0
  slug: auth0-connectiontotplengthsms
- name: ConnectionTotpSMS
  property_count: 2
  slug: auth0-connectiontotpsms
- name: ConnectionTotpTimeStepEmail
  property_count: 0
  slug: auth0-connectiontotptimestepemail
- name: ConnectionTotpTimeStepPasswordless
  property_count: 0
  slug: auth0-connectiontotptimesteppasswordless
- name: ConnectionTotpTimeStepSMS
  property_count: 0
  slug: auth0-connectiontotptimestepsms
- name: ConnectionTwilioSidSMS
  property_count: 0
  slug: auth0-connectiontwiliosidsms
- name: ConnectionTwilioTokenSMS
  property_count: 0
  slug: auth0-connectiontwiliotokensms
- name: ConnectionTypeEnumOIDC
  property_count: 0
  slug: auth0-connectiontypeenumoidc
- name: ConnectionTypeEnumOkta
  property_count: 0
  slug: auth0-connectiontypeenumokta
- name: ConnectionUiLocalesSupported
  property_count: 0
  slug: auth0-connectionuilocalessupported
- name: ConnectionUpstreamAdditionalProperties
  property_count: 0
  slug: auth0-connectionupstreamadditionalproperties
- name: ConnectionUpstreamAlias
  property_count: 1
  slug: auth0-connectionupstreamalias
- name: ConnectionUpstreamAliasEnum
  property_count: 0
  slug: auth0-connectionupstreamaliasenum
- name: ConnectionUpstreamParams
  property_count: 0
  slug: auth0-connectionupstreamparams
- name: ConnectionUpstreamParamsADFS
  property_count: 0
  slug: auth0-connectionupstreamparamsadfs
- name: ConnectionUpstreamParamsFacebook
  property_count: 0
  slug: auth0-connectionupstreamparamsfacebook
- name: ConnectionUpstreamValue
  property_count: 1
  slug: auth0-connectionupstreamvalue
- name: ConnectionUseCommonEndpointAzureAD
  property_count: 0
  slug: auth0-connectionusecommonendpointazuread
- name: ConnectionUserAuthorizationURLOAuth1
  property_count: 0
  slug: auth0-connectionuserauthorizationurloauth1
- name: ConnectionUseridAttributeAzureAD
  property_count: 0
  slug: auth0-connectionuseridattributeazuread
- name: ConnectionUseridAttributeEnumAzureAD
  property_count: 0
  slug: auth0-connectionuseridattributeenumazuread
- name: ConnectionUserIdAttributeSAML
  property_count: 0
  slug: auth0-connectionuseridattributesaml
- name: ConnectionUserinfoEncryptionAlgValuesSupported
  property_count: 0
  slug: auth0-connectionuserinfoencryptionalgvaluessupported
- name: ConnectionUserinfoEncryptionEncValuesSupported
  property_count: 0
  slug: auth0-connectionuserinfoencryptionencvaluessupported
- name: ConnectionUserinfoEndpoint
  property_count: 0
  slug: auth0-connectionuserinfoendpoint
- name: ConnectionUserinfoEndpointOIDC
  property_count: 0
  slug: auth0-connectionuserinfoendpointoidc
- name: ConnectionUserinfoSigningAlgValuesSupported
  property_count: 0
  slug: auth0-connectionuserinfosigningalgvaluessupported
- name: ConnectionUsernameValidationOptions
  property_count: 2
  slug: auth0-connectionusernamevalidationoptions
- name: ConnectionValidationOptions
  property_count: 1
  slug: auth0-connectionvalidationoptions
- name: ConnectionWaadProtocol
  property_count: 0
  slug: auth0-connectionwaadprotocol
- name: ConnectionWaadProtocolEnumAzureAD
  property_count: 0
  slug: auth0-connectionwaadprotocolenumazuread
- name: ConsistencyPreference
  property_count: 0
  slug: auth0-consistency-preference
- name: CreateActionResponseContent
  property_count: 17
  slug: auth0-create-action-response-content
- name: CreateBrandingPhoneProviderResponseContent
  property_count: 8
  slug: auth0-create-branding-phone-provider-response-content
- name: CreateBrandingThemeResponseContent
  property_count: 8
  slug: auth0-create-branding-theme-response-content
- name: CreateClientGrantRequestContent
  property_count: 9
  slug: auth0-create-client-grant-request-content
- name: CreateClientGrantResponseContent
  property_count: 11
  slug: auth0-create-client-grant-response-content
- name: CreateClientRequestContent
  property_count: 60
  slug: auth0-create-client-request-content
- name: CreateClientResponseContent
  property_count: 70
  slug: auth0-create-client-response-content
- name: CreateConnectionProfileRequestContent
  property_count: 8
  slug: auth0-create-connection-profile-request-content
- name: CreateConnectionProfileResponseContent
  property_count: 9
  slug: auth0-create-connection-profile-response-content
- name: CreateConnectionRequestContent
  property_count: 13
  slug: auth0-create-connection-request-content
- name: CreateConnectionResponseContent
  property_count: 14
  slug: auth0-create-connection-response-content
- name: CreateCustomDomainResponseContent
  property_count: 12
  slug: auth0-create-custom-domain-response-content
- name: CreateDirectoryProvisioningResponseContent
  property_count: 11
  slug: auth0-create-directory-provisioning-response-content
- name: CreateEmailProviderRequestContent
  property_count: 5
  slug: auth0-create-email-provider-request-content
- name: CreateEmailProviderResponseContent
  property_count: 5
  slug: auth0-create-email-provider-response-content
- name: CreateEmailTemplateRequestContent
  property_count: 9
  slug: auth0-create-email-template-request-content
- name: CreateEmailTemplateResponseContent
  property_count: 9
  slug: auth0-create-email-template-response-content
- name: CreateEventStreamEventBridgeRequestContent
  property_count: 4
  slug: auth0-create-event-stream-event-bridge-request-content
- name: CreateEventStreamRedeliveryRequestContent
  property_count: 4
  slug: auth0-create-event-stream-redelivery-request-content
- name: CreateEventStreamRedeliveryResponseContent
  property_count: 4
  slug: auth0-create-event-stream-redelivery-response-content
- name: CreateEventStreamTestEventResponseContent
  property_count: 6
  slug: auth0-create-event-stream-test-event-response-content
- name: CreateEventStreamWebHookRequestContent
  property_count: 4
  slug: auth0-create-event-stream-web-hook-request-content
- name: CreateExportUsersResponseContent
  property_count: 8
  slug: auth0-create-export-users-response-content
- name: CreateFlowResponseContent
  property_count: 6
  slug: auth0-create-flow-response-content
- name: CreateFlowsVaultConnectionRequestContent
  property_count: 0
  slug: auth0-create-flows-vault-connection-request-content
- name: CreateFlowsVaultConnectionResponseContent
  property_count: 10
  slug: auth0-create-flows-vault-connection-response-content
- name: CreateFormRequestContent
  property_count: 8
  slug: auth0-create-form-request-content
- name: CreateFormResponseContent
  property_count: 13
  slug: auth0-create-form-response-content
- name: CreateGuardianEnrollmentTicketRequestContent
  property_count: 6
  slug: auth0-create-guardian-enrollment-ticket-request-content
- name: CreateHookRequestContent
  property_count: 5
  slug: auth0-create-hook-request-content
- name: CreateHookResponseContent
  property_count: 6
  slug: auth0-create-hook-response-content
- name: CreateHookSecretRequestContent
  property_count: 0
  slug: auth0-create-hook-secret-request-content
- name: CreateImportUsersRequestContent
  property_count: 5
  slug: auth0-create-import-users-request-content
- name: CreateImportUsersResponseContent
  property_count: 6
  slug: auth0-create-import-users-response-content
- name: CreateLogStreamRequestContent
  property_count: 0
  slug: auth0-create-log-stream-request-content
- name: CreateLogStreamResponseContent
  property_count: 0
  slug: auth0-create-log-stream-response-content
- name: CreateNetworkAclRequestContent
  property_count: 4
  slug: auth0-create-network-acl-request-content
- name: CreateOrganizationAllConnectionResponseContent
  property_count: 8
  slug: auth0-create-organization-all-connection-response-content
- name: CreateOrganizationInvitationRequestContent
  property_count: 9
  slug: auth0-create-organization-invitation-request-content
- name: CreateOrganizationInvitationResponseContent
  property_count: 13
  slug: auth0-create-organization-invitation-response-content
- name: CreatePublicKeyDeviceCredentialRequestContent
  property_count: 5
  slug: auth0-create-public-key-device-credential-request-content
- name: CreatePublicKeyDeviceCredentialResponseContent
  property_count: 1
  slug: auth0-create-public-key-device-credential-response-content
- name: CreateResourceServerRequestContent
  property_count: 17
  slug: auth0-create-resource-server-request-content
- name: CreateResourceServerResponseContent
  property_count: 21
  slug: auth0-create-resource-server-response-content
- name: CreateRoleResponseContent
  property_count: 3
  slug: auth0-create-role-response-content
- name: CreateRuleRequestContent
  property_count: 4
  slug: auth0-create-rule-request-content
- name: CreateRuleResponseContent
  property_count: 6
  slug: auth0-create-rule-response-content
- name: CreateSelfServiceProfileRequestContent
  property_count: 6
  slug: auth0-create-self-service-profile-request-content
- name: CreateSelfServiceProfileResponseContent
  property_count: 9
  slug: auth0-create-self-service-profile-response-content
- name: CreateSelfServiceProfileSsoTicketRequestContent
  property_count: 9
  slug: auth0-create-self-service-profile-sso-ticket-request-content
- name: CreateStoreRequest
  property_count: 1
  slug: auth0-create-store-request
- name: CreateStoreResponse
  property_count: 4
  slug: auth0-create-store-response
- name: CreateTokenExchangeProfileRequestContent
  property_count: 4
  slug: auth0-create-token-exchange-profile-request-content
- name: CreateTokenExchangeProfileResponseContent
  property_count: 7
  slug: auth0-create-token-exchange-profile-response-content
- name: CreateUserAttributeProfileRequestContent
  property_count: 3
  slug: auth0-create-user-attribute-profile-request-content
- name: CreateUserAttributeProfileResponseContent
  property_count: 4
  slug: auth0-create-user-attribute-profile-response-content
- name: CreateUserRequestContent
  property_count: 17
  slug: auth0-create-user-request-content
- name: CreateUserResponseContent
  property_count: 21
  slug: auth0-create-user-response-content
- name: CreateVerificationEmailRequestContent
  property_count: 4
  slug: auth0-create-verification-email-request-content
- name: CreateActionModuleRequestContent
  property_count: 6
  slug: auth0-createactionmodulerequestcontent
- name: CreateActionModuleResponseContent
  property_count: 11
  slug: auth0-createactionmoduleresponsecontent
- name: CreateActionModuleVersionResponseContent
  property_count: 7
  slug: auth0-createactionmoduleversionresponsecontent
- name: CreateActionRequestContent
  property_count: 8
  slug: auth0-createactionrequestcontent
- name: CreateActionResponseContent
  property_count: 17
  slug: auth0-createactionresponsecontent
- name: CreateBrandingPhoneProviderRequestContent
  property_count: 4
  slug: auth0-createbrandingphoneproviderrequestcontent
- name: CreateBrandingPhoneProviderResponseContent
  property_count: 8
  slug: auth0-createbrandingphoneproviderresponsecontent
- name: CreateBrandingThemeRequestContent
  property_count: 6
  slug: auth0-createbrandingthemerequestcontent
- name: CreateBrandingThemeResponseContent
  property_count: 7
  slug: auth0-createbrandingthemeresponsecontent
- name: CreateClientAuthenticationMethodSelfSignedTLSClientAuth
  property_count: 1
  slug: auth0-createclientauthenticationmethodselfsignedtlsclientauth
- name: CreateClientAuthenticationMethodSelfSignedTLSClientAuthCredentials
  property_count: 0
  slug: auth0-createclientauthenticationmethodselfsignedtlsclientauthcrede
- name: CreateClientGrantRequestContent
  property_count: 9
  slug: auth0-createclientgrantrequestcontent
- name: CreateClientGrantResponseContent
  property_count: 11
  slug: auth0-createclientgrantresponsecontent
- name: CreateClientRequestContent
  property_count: 53
  slug: auth0-createclientrequestcontent
- name: CreateClientResponseContent
  property_count: 61
  slug: auth0-createclientresponsecontent
- name: CreateConnectionCommon
  property_count: 2
  slug: auth0-createconnectioncommon
- name: CreateConnectionProfileRequestContent
  property_count: 6
  slug: auth0-createconnectionprofilerequestcontent
- name: CreateConnectionProfileResponseContent
  property_count: 7
  slug: auth0-createconnectionprofileresponsecontent
- name: CreateConnectionRequestContent
  property_count: 11
  slug: auth0-createconnectionrequestcontent
- name: CreateConnectionRequestContentAD
  property_count: 2
  slug: auth0-createconnectionrequestcontentad
- name: CreateConnectionRequestContentADFS
  property_count: 3
  slug: auth0-createconnectionrequestcontentadfs
- name: CreateConnectionRequestContentAmazon
  property_count: 2
  slug: auth0-createconnectionrequestcontentamazon
- name: CreateConnectionRequestContentApple
  property_count: 2
  slug: auth0-createconnectionrequestcontentapple
- name: CreateConnectionRequestContentAuth0
  property_count: 3
  slug: auth0-createconnectionrequestcontentauth0
- name: CreateConnectionRequestContentAuth0OIDC
  property_count: 2
  slug: auth0-createconnectionrequestcontentauth0oidc
- name: CreateConnectionRequestContentAzureAD
  property_count: 3
  slug: auth0-createconnectionrequestcontentazuread
- name: CreateConnectionRequestContentBaidu
  property_count: 2
  slug: auth0-createconnectionrequestcontentbaidu
- name: CreateConnectionRequestContentBitbucket
  property_count: 2
  slug: auth0-createconnectionrequestcontentbitbucket
- name: CreateConnectionRequestContentBitly
  property_count: 2
  slug: auth0-createconnectionrequestcontentbitly
- name: CreateConnectionRequestContentBox
  property_count: 2
  slug: auth0-createconnectionrequestcontentbox
- name: CreateConnectionRequestContentCustom
  property_count: 2
  slug: auth0-createconnectionrequestcontentcustom
- name: CreateConnectionRequestContentDaccount
  property_count: 2
  slug: auth0-createconnectionrequestcontentdaccount
- name: CreateConnectionRequestContentDropbox
  property_count: 2
  slug: auth0-createconnectionrequestcontentdropbox
- name: CreateConnectionRequestContentDwolla
  property_count: 2
  slug: auth0-createconnectionrequestcontentdwolla
- name: CreateConnectionRequestContentEmail
  property_count: 2
  slug: auth0-createconnectionrequestcontentemail
- name: CreateConnectionRequestContentEvernote
  property_count: 2
  slug: auth0-createconnectionrequestcontentevernote
- name: CreateConnectionRequestContentEvernoteSandbox
  property_count: 2
  slug: auth0-createconnectionrequestcontentevernotesandbox
- name: CreateConnectionRequestContentExact
  property_count: 2
  slug: auth0-createconnectionrequestcontentexact
- name: CreateConnectionRequestContentFacebook
  property_count: 2
  slug: auth0-createconnectionrequestcontentfacebook
- name: CreateConnectionRequestContentFitbit
  property_count: 2
  slug: auth0-createconnectionrequestcontentfitbit
- name: CreateConnectionRequestContentGitHub
  property_count: 2
  slug: auth0-createconnectionrequestcontentgithub
- name: CreateConnectionRequestContentGoogleApps
  property_count: 3
  slug: auth0-createconnectionrequestcontentgoogleapps
- name: CreateConnectionRequestContentGoogleOAuth2
  property_count: 2
  slug: auth0-createconnectionrequestcontentgoogleoauth2
- name: CreateConnectionRequestContentInstagram
  property_count: 2
  slug: auth0-createconnectionrequestcontentinstagram
- name: CreateConnectionRequestContentIP
  property_count: 3
  slug: auth0-createconnectionrequestcontentip
- name: CreateConnectionRequestContentLine
  property_count: 2
  slug: auth0-createconnectionrequestcontentline
- name: CreateConnectionRequestContentLinkedin
  property_count: 2
  slug: auth0-createconnectionrequestcontentlinkedin
- name: CreateConnectionRequestContentOAuth1
  property_count: 2
  slug: auth0-createconnectionrequestcontentoauth1
- name: CreateConnectionRequestContentOAuth2
  property_count: 2
  slug: auth0-createconnectionrequestcontentoauth2
- name: CreateConnectionRequestContentOffice365
  property_count: 3
  slug: auth0-createconnectionrequestcontentoffice365
- name: CreateConnectionRequestContentOIDC
  property_count: 5
  slug: auth0-createconnectionrequestcontentoidc
- name: CreateConnectionRequestContentOkta
  property_count: 3
  slug: auth0-createconnectionrequestcontentokta
- name: CreateConnectionRequestContentPaypal
  property_count: 2
  slug: auth0-createconnectionrequestcontentpaypal
- name: CreateConnectionRequestContentPaypalSandbox
  property_count: 2
  slug: auth0-createconnectionrequestcontentpaypalsandbox
- name: CreateConnectionRequestContentPingFederate
  property_count: 3
  slug: auth0-createconnectionrequestcontentpingfederate
- name: CreateConnectionRequestContentPlanningCenter
  property_count: 2
  slug: auth0-createconnectionrequestcontentplanningcenter
- name: CreateConnectionRequestContentSalesforce
  property_count: 2
  slug: auth0-createconnectionrequestcontentsalesforce
- name: CreateConnectionRequestContentSalesforceCommunity
  property_count: 2
  slug: auth0-createconnectionrequestcontentsalesforcecommunity
- name: CreateConnectionRequestContentSalesforceSandbox
  property_count: 2
  slug: auth0-createconnectionrequestcontentsalesforcesandbox
- name: CreateConnectionRequestContentSAML
  property_count: 3
  slug: auth0-createconnectionrequestcontentsaml
- name: CreateConnectionRequestContentSharepoint
  property_count: 3
  slug: auth0-createconnectionrequestcontentsharepoint
- name: CreateConnectionRequestContentShop
  property_count: 2
  slug: auth0-createconnectionrequestcontentshop
- name: CreateConnectionRequestContentShopify
  property_count: 2
  slug: auth0-createconnectionrequestcontentshopify
- name: CreateConnectionRequestContentSMS
  property_count: 2
  slug: auth0-createconnectionrequestcontentsms
- name: CreateConnectionRequestContentSoundcloud
  property_count: 2
  slug: auth0-createconnectionrequestcontentsoundcloud
- name: CreateConnectionRequestContentThirtySevenSignals
  property_count: 2
  slug: auth0-createconnectionrequestcontentthirtysevensignals
- name: CreateConnectionRequestContentTwitter
  property_count: 2
  slug: auth0-createconnectionrequestcontenttwitter
- name: CreateConnectionRequestContentUntappd
  property_count: 2
  slug: auth0-createconnectionrequestcontentuntappd
- name: CreateConnectionRequestContentVkontakte
  property_count: 2
  slug: auth0-createconnectionrequestcontentvkontakte
- name: CreateConnectionRequestContentWeibo
  property_count: 2
  slug: auth0-createconnectionrequestcontentweibo
- name: CreateConnectionRequestContentWindowsLive
  property_count: 2
  slug: auth0-createconnectionrequestcontentwindowslive
- name: CreateConnectionRequestContentWordpress
  property_count: 2
  slug: auth0-createconnectionrequestcontentwordpress
- name: CreateConnectionRequestContentYahoo
  property_count: 2
  slug: auth0-createconnectionrequestcontentyahoo
- name: CreateConnectionRequestContentYandex
  property_count: 2
  slug: auth0-createconnectionrequestcontentyandex
- name: CreateConnectionResponseContent
  property_count: 12
  slug: auth0-createconnectionresponsecontent
- name: CreateCustomDomainRequestContent
  property_count: 7
  slug: auth0-createcustomdomainrequestcontent
- name: CreateCustomDomainResponseContent
  property_count: 12
  slug: auth0-createcustomdomainresponsecontent
- name: CreatedAuthenticationMethodTypeEnum
  property_count: 0
  slug: auth0-createdauthenticationmethodtypeenum
- name: CreateDirectoryProvisioningRequestContent
  property_count: 3
  slug: auth0-createdirectoryprovisioningrequestcontent
- name: CreateDirectoryProvisioningResponseContent
  property_count: 11
  slug: auth0-createdirectoryprovisioningresponsecontent
- name: CreateDirectorySynchronizationResponseContent
  property_count: 3
  slug: auth0-createdirectorysynchronizationresponsecontent
- name: CreatedUserAuthenticationMethodTypeEnum
  property_count: 0
  slug: auth0-createduserauthenticationmethodtypeenum
- name: CreateEmailProviderRequestContent
  property_count: 5
  slug: auth0-createemailproviderrequestcontent
- name: CreateEmailProviderResponseContent
  property_count: 5
  slug: auth0-createemailproviderresponsecontent
- name: CreateEmailTemplateRequestContent
  property_count: 9
  slug: auth0-createemailtemplaterequestcontent
- name: CreateEmailTemplateResponseContent
  property_count: 9
  slug: auth0-createemailtemplateresponsecontent
- name: CreateEncryptionKeyPublicWrappingResponseContent
  property_count: 2
  slug: auth0-createencryptionkeypublicwrappingresponsecontent
- name: CreateEncryptionKeyRequestContent
  property_count: 1
  slug: auth0-createencryptionkeyrequestcontent
- name: CreateEncryptionKeyResponseContent
  property_count: 7
  slug: auth0-createencryptionkeyresponsecontent
- name: CreateEncryptionKeyType
  property_count: 0
  slug: auth0-createencryptionkeytype
- name: CreateEventStreamActionRequestContent
  property_count: 4
  slug: auth0-createeventstreamactionrequestcontent
- name: CreateEventStreamEventBridgeRequestContent
  property_count: 4
  slug: auth0-createeventstreameventbridgerequestcontent
- name: CreateEventStreamRedeliveryRequestContent
  property_count: 4
  slug: auth0-createeventstreamredeliveryrequestcontent
- name: CreateEventStreamRedeliveryResponseContent
  property_count: 4
  slug: auth0-createeventstreamredeliveryresponsecontent
- name: CreateEventStreamResponseContent
  property_count: 0
  slug: auth0-createeventstreamresponsecontent
- name: CreateEventStreamTestEventRequestContent
  property_count: 2
  slug: auth0-createeventstreamtesteventrequestcontent
- name: CreateEventStreamTestEventResponseContent
  property_count: 6
  slug: auth0-createeventstreamtesteventresponsecontent
- name: CreateEventStreamWebHookRequestContent
  property_count: 4
  slug: auth0-createeventstreamwebhookrequestcontent
- name: CreateExportUsersFields
  property_count: 2
  slug: auth0-createexportusersfields
- name: CreateExportUsersRequestContent
  property_count: 4
  slug: auth0-createexportusersrequestcontent
- name: CreateExportUsersResponseContent
  property_count: 8
  slug: auth0-createexportusersresponsecontent
- name: CreateFlowRequestContent
  property_count: 2
  slug: auth0-createflowrequestcontent
- name: CreateFlowResponseContent
  property_count: 6
  slug: auth0-createflowresponsecontent
- name: CreateFlowsVaultConnectionActivecampaign
  property_count: 0
  slug: auth0-createflowsvaultconnectionactivecampaign
- name: CreateFlowsVaultConnectionActivecampaignApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectionactivecampaignapikey
- name: CreateFlowsVaultConnectionActivecampaignUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionactivecampaignuninitialized
- name: CreateFlowsVaultConnectionAirtable
  property_count: 0
  slug: auth0-createflowsvaultconnectionairtable
- name: CreateFlowsVaultConnectionAirtableApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectionairtableapikey
- name: CreateFlowsVaultConnectionAirtableUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionairtableuninitialized
- name: CreateFlowsVaultConnectionAuth0
  property_count: 0
  slug: auth0-createflowsvaultconnectionauth0
- name: CreateFlowsVaultConnectionAuth0OauthApp
  property_count: 3
  slug: auth0-createflowsvaultconnectionauth0oauthapp
- name: CreateFlowsVaultConnectionAuth0Uninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionauth0uninitialized
- name: CreateFlowsVaultConnectionBigquery
  property_count: 0
  slug: auth0-createflowsvaultconnectionbigquery
- name: CreateFlowsVaultConnectionBigqueryJwt
  property_count: 3
  slug: auth0-createflowsvaultconnectionbigqueryjwt
- name: CreateFlowsVaultConnectionBigqueryUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionbigqueryuninitialized
- name: CreateFlowsVaultConnectionClearbit
  property_count: 0
  slug: auth0-createflowsvaultconnectionclearbit
- name: CreateFlowsVaultConnectionClearbitApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectionclearbitapikey
- name: CreateFlowsVaultConnectionClearbitUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionclearbituninitialized
- name: CreateFlowsVaultConnectionDocusign
  property_count: 0
  slug: auth0-createflowsvaultconnectiondocusign
- name: CreateFlowsVaultConnectionDocusignOauthCode
  property_count: 3
  slug: auth0-createflowsvaultconnectiondocusignoauthcode
- name: CreateFlowsVaultConnectionDocusignUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectiondocusignuninitialized
- name: CreateFlowsVaultConnectionGoogleSheets
  property_count: 0
  slug: auth0-createflowsvaultconnectiongooglesheets
- name: CreateFlowsVaultConnectionGoogleSheetsOauthCode
  property_count: 3
  slug: auth0-createflowsvaultconnectiongooglesheetsoauthcode
- name: CreateFlowsVaultConnectionGoogleSheetsUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectiongooglesheetsuninitialized
- name: CreateFlowsVaultConnectionHttp
  property_count: 0
  slug: auth0-createflowsvaultconnectionhttp
- name: CreateFlowsVaultConnectionHttpApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectionhttpapikey
- name: CreateFlowsVaultConnectionHttpBasicAuth
  property_count: 3
  slug: auth0-createflowsvaultconnectionhttpbasicauth
- name: CreateFlowsVaultConnectionHttpBearer
  property_count: 3
  slug: auth0-createflowsvaultconnectionhttpbearer
- name: CreateFlowsVaultConnectionHttpOauthClientCredentials
  property_count: 3
  slug: auth0-createflowsvaultconnectionhttpoauthclientcredentials
- name: CreateFlowsVaultConnectionHttpUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionhttpuninitialized
- name: CreateFlowsVaultConnectionHubspot
  property_count: 0
  slug: auth0-createflowsvaultconnectionhubspot
- name: CreateFlowsVaultConnectionHubspotApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectionhubspotapikey
- name: CreateFlowsVaultConnectionHubspotOauthCode
  property_count: 3
  slug: auth0-createflowsvaultconnectionhubspotoauthcode
- name: CreateFlowsVaultConnectionHubspotUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionhubspotuninitialized
- name: CreateFlowsVaultConnectionJwt
  property_count: 0
  slug: auth0-createflowsvaultconnectionjwt
- name: CreateFlowsVaultConnectionJwtJwt
  property_count: 3
  slug: auth0-createflowsvaultconnectionjwtjwt
- name: CreateFlowsVaultConnectionJwtUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionjwtuninitialized
- name: CreateFlowsVaultConnectionMailchimp
  property_count: 0
  slug: auth0-createflowsvaultconnectionmailchimp
- name: CreateFlowsVaultConnectionMailchimpApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectionmailchimpapikey
- name: CreateFlowsVaultConnectionMailchimpOauthCode
  property_count: 3
  slug: auth0-createflowsvaultconnectionmailchimpoauthcode
- name: CreateFlowsVaultConnectionMailchimpUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionmailchimpuninitialized
- name: CreateFlowsVaultConnectionMailjet
  property_count: 0
  slug: auth0-createflowsvaultconnectionmailjet
- name: CreateFlowsVaultConnectionMailjetApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectionmailjetapikey
- name: CreateFlowsVaultConnectionMailjetUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionmailjetuninitialized
- name: CreateFlowsVaultConnectionPipedrive
  property_count: 0
  slug: auth0-createflowsvaultconnectionpipedrive
- name: CreateFlowsVaultConnectionPipedriveOauthCode
  property_count: 3
  slug: auth0-createflowsvaultconnectionpipedriveoauthcode
- name: CreateFlowsVaultConnectionPipedriveToken
  property_count: 3
  slug: auth0-createflowsvaultconnectionpipedrivetoken
- name: CreateFlowsVaultConnectionPipedriveUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionpipedriveuninitialized
- name: CreateFlowsVaultConnectionRequestContent
  property_count: 0
  slug: auth0-createflowsvaultconnectionrequestcontent
- name: CreateFlowsVaultConnectionResponseContent
  property_count: 10
  slug: auth0-createflowsvaultconnectionresponsecontent
- name: CreateFlowsVaultConnectionSalesforce
  property_count: 0
  slug: auth0-createflowsvaultconnectionsalesforce
- name: CreateFlowsVaultConnectionSalesforceOauthCode
  property_count: 3
  slug: auth0-createflowsvaultconnectionsalesforceoauthcode
- name: CreateFlowsVaultConnectionSalesforceUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionsalesforceuninitialized
- name: CreateFlowsVaultConnectionSendgrid
  property_count: 0
  slug: auth0-createflowsvaultconnectionsendgrid
- name: CreateFlowsVaultConnectionSendgridApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectionsendgridapikey
- name: CreateFlowsVaultConnectionSendgridUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionsendgriduninitialized
- name: CreateFlowsVaultConnectionSlack
  property_count: 0
  slug: auth0-createflowsvaultconnectionslack
- name: CreateFlowsVaultConnectionSlackOauthCode
  property_count: 3
  slug: auth0-createflowsvaultconnectionslackoauthcode
- name: CreateFlowsVaultConnectionSlackUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionslackuninitialized
- name: CreateFlowsVaultConnectionSlackWebhook
  property_count: 3
  slug: auth0-createflowsvaultconnectionslackwebhook
- name: CreateFlowsVaultConnectionStripe
  property_count: 0
  slug: auth0-createflowsvaultconnectionstripe
- name: CreateFlowsVaultConnectionStripeKeyPair
  property_count: 3
  slug: auth0-createflowsvaultconnectionstripekeypair
- name: CreateFlowsVaultConnectionStripeOauthCode
  property_count: 3
  slug: auth0-createflowsvaultconnectionstripeoauthcode
- name: CreateFlowsVaultConnectionStripeUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionstripeuninitialized
- name: CreateFlowsVaultConnectionTelegram
  property_count: 0
  slug: auth0-createflowsvaultconnectiontelegram
- name: CreateFlowsVaultConnectionTelegramToken
  property_count: 3
  slug: auth0-createflowsvaultconnectiontelegramtoken
- name: CreateFlowsVaultConnectionTelegramUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectiontelegramuninitialized
- name: CreateFlowsVaultConnectionTwilio
  property_count: 0
  slug: auth0-createflowsvaultconnectiontwilio
- name: CreateFlowsVaultConnectionTwilioApiKey
  property_count: 3
  slug: auth0-createflowsvaultconnectiontwilioapikey
- name: CreateFlowsVaultConnectionTwilioUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectiontwiliouninitialized
- name: CreateFlowsVaultConnectionWhatsapp
  property_count: 0
  slug: auth0-createflowsvaultconnectionwhatsapp
- name: CreateFlowsVaultConnectionWhatsappToken
  property_count: 3
  slug: auth0-createflowsvaultconnectionwhatsapptoken
- name: CreateFlowsVaultConnectionWhatsappUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionwhatsappuninitialized
- name: CreateFlowsVaultConnectionZapier
  property_count: 0
  slug: auth0-createflowsvaultconnectionzapier
- name: CreateFlowsVaultConnectionZapierUninitialized
  property_count: 2
  slug: auth0-createflowsvaultconnectionzapieruninitialized
- name: CreateFlowsVaultConnectionZapierWebhook
  property_count: 3
  slug: auth0-createflowsvaultconnectionzapierwebhook
- name: CreateFormRequestContent
  property_count: 8
  slug: auth0-createformrequestcontent
- name: CreateFormResponseContent
  property_count: 13
  slug: auth0-createformresponsecontent
- name: CreateGuardianEnrollmentTicketRequestContent
  property_count: 6
  slug: auth0-createguardianenrollmentticketrequestcontent
- name: CreateGuardianEnrollmentTicketResponseContent
  property_count: 2
  slug: auth0-createguardianenrollmentticketresponsecontent
- name: CreateHookRequestContent
  property_count: 5
  slug: auth0-createhookrequestcontent
- name: CreateHookResponseContent
  property_count: 6
  slug: auth0-createhookresponsecontent
- name: CreateHookSecretRequestContent
  property_count: 0
  slug: auth0-createhooksecretrequestcontent
- name: CreateImportUsersRequestContent
  property_count: 5
  slug: auth0-createimportusersrequestcontent
- name: CreateImportUsersResponseContent
  property_count: 6
  slug: auth0-createimportusersresponsecontent
- name: CreateLogStreamDatadogRequestBody
  property_count: 7
  slug: auth0-createlogstreamdatadogrequestbody
- name: CreateLogStreamEventBridgeRequestBody
  property_count: 7
  slug: auth0-createlogstreameventbridgerequestbody
- name: CreateLogStreamEventGridRequestBody
  property_count: 7
  slug: auth0-createlogstreameventgridrequestbody
- name: CreateLogStreamHttpRequestBody
  property_count: 7
  slug: auth0-createlogstreamhttprequestbody
- name: CreateLogStreamMixpanelRequestBody
  property_count: 7
  slug: auth0-createlogstreammixpanelrequestbody
- name: CreateLogStreamRequestContent
  property_count: 0
  slug: auth0-createlogstreamrequestcontent
- name: CreateLogStreamResponseContent
  property_count: 0
  slug: auth0-createlogstreamresponsecontent
- name: CreateLogStreamSegmentRequestBody
  property_count: 7
  slug: auth0-createlogstreamsegmentrequestbody
- name: CreateLogStreamSplunkRequestBody
  property_count: 7
  slug: auth0-createlogstreamsplunkrequestbody
- name: CreateLogStreamSumoRequestBody
  property_count: 7
  slug: auth0-createlogstreamsumorequestbody
- name: CreateNetworkAclRequestContent
  property_count: 4
  slug: auth0-createnetworkaclrequestcontent
- name: CreateOrganizationAllConnectionRequestContent
  property_count: 7
  slug: auth0-createorganizationallconnectionrequestcontent
- name: CreateOrganizationAllConnectionResponseContent
  property_count: 8
  slug: auth0-createorganizationallconnectionresponsecontent
- name: CreateOrganizationDiscoveryDomainRequestContent
  property_count: 3
  slug: auth0-createorganizationdiscoverydomainrequestcontent
- name: CreateOrganizationDiscoveryDomainResponseContent
  property_count: 6
  slug: auth0-createorganizationdiscoverydomainresponsecontent
- name: CreateOrganizationInvitationRequestContent
  property_count: 9
  slug: auth0-createorganizationinvitationrequestcontent
- name: CreateOrganizationInvitationResponseContent
  property_count: 13
  slug: auth0-createorganizationinvitationresponsecontent
- name: CreateOrganizationMemberRequestContent
  property_count: 1
  slug: auth0-createorganizationmemberrequestcontent
- name: CreateOrganizationRequestContent
  property_count: 6
  slug: auth0-createorganizationrequestcontent
- name: CreateOrganizationResponseContent
  property_count: 7
  slug: auth0-createorganizationresponsecontent
- name: CreatePhoneProviderSendTestRequestContent
  property_count: 2
  slug: auth0-createphoneprovidersendtestrequestcontent
- name: CreatePhoneProviderSendTestResponseContent
  property_count: 2
  slug: auth0-createphoneprovidersendtestresponsecontent
- name: CreatePhoneTemplateRequestContent
  property_count: 3
  slug: auth0-createphonetemplaterequestcontent
- name: CreatePhoneTemplateResponseContent
  property_count: 7
  slug: auth0-createphonetemplateresponsecontent
- name: CreatePhoneTemplateTestNotificationRequestContent
  property_count: 2
  slug: auth0-createphonetemplatetestnotificationrequestcontent
- name: CreatePhoneTemplateTestNotificationResponseContent
  property_count: 1
  slug: auth0-createphonetemplatetestnotificationresponsecontent
- name: CreatePublicKeyDeviceCredentialRequestContent
  property_count: 5
  slug: auth0-createpublickeydevicecredentialrequestcontent
- name: CreatePublicKeyDeviceCredentialResponseContent
  property_count: 1
  slug: auth0-createpublickeydevicecredentialresponsecontent
- name: CreateResourceServerRequestContent
  property_count: 17
  slug: auth0-createresourceserverrequestcontent
- name: CreateResourceServerResponseContent
  property_count: 21
  slug: auth0-createresourceserverresponsecontent
- name: CreateRoleRequestContent
  property_count: 2
  slug: auth0-createrolerequestcontent
- name: CreateRoleResponseContent
  property_count: 3
  slug: auth0-createroleresponsecontent
- name: CreateRuleRequestContent
  property_count: 4
  slug: auth0-createrulerequestcontent
- name: CreateRuleResponseContent
  property_count: 6
  slug: auth0-createruleresponsecontent
- name: CreateScimConfigurationRequestContent
  property_count: 2
  slug: auth0-createscimconfigurationrequestcontent
- name: CreateScimConfigurationResponseContent
  property_count: 8
  slug: auth0-createscimconfigurationresponsecontent
- name: CreateScimTokenRequestContent
  property_count: 2
  slug: auth0-createscimtokenrequestcontent
- name: CreateScimTokenResponseContent
  property_count: 5
  slug: auth0-createscimtokenresponsecontent
- name: CreateSelfServiceProfileRequestContent
  property_count: 6
  slug: auth0-createselfserviceprofilerequestcontent
- name: CreateSelfServiceProfileResponseContent
  property_count: 9
  slug: auth0-createselfserviceprofileresponsecontent
- name: CreateSelfServiceProfileSsoTicketRequestContent
  property_count: 9
  slug: auth0-createselfserviceprofilessoticketrequestcontent
- name: CreateSelfServiceProfileSsoTicketResponseContent
  property_count: 1
  slug: auth0-createselfserviceprofilessoticketresponsecontent
- name: CreateTokenExchangeProfileRequestContent
  property_count: 4
  slug: auth0-createtokenexchangeprofilerequestcontent
- name: CreateTokenExchangeProfileResponseContent
  property_count: 7
  slug: auth0-createtokenexchangeprofileresponsecontent
- name: CreateTokenQuota
  property_count: 1
  slug: auth0-createtokenquota
- name: CreateUserAttributeProfileRequestContent
  property_count: 3
  slug: auth0-createuserattributeprofilerequestcontent
- name: CreateUserAttributeProfileResponseContent
  property_count: 4
  slug: auth0-createuserattributeprofileresponsecontent
- name: CreateUserAuthenticationMethodRequestContent
  property_count: 9
  slug: auth0-createuserauthenticationmethodrequestcontent
- name: CreateUserAuthenticationMethodResponseContent
  property_count: 13
  slug: auth0-createuserauthenticationmethodresponsecontent
- name: CreateUserPermissionsRequestContent
  property_count: 1
  slug: auth0-createuserpermissionsrequestcontent
- name: CreateUserRequestContent
  property_count: 17
  slug: auth0-createuserrequestcontent
- name: CreateUserResponseContent
  property_count: 21
  slug: auth0-createuserresponsecontent
- name: CreateVerifiableCredentialTemplateRequestContent
  property_count: 6
  slug: auth0-createverifiablecredentialtemplaterequestcontent
- name: CreateVerifiableCredentialTemplateResponseContent
  property_count: 9
  slug: auth0-createverifiablecredentialtemplateresponsecontent
- name: CreateVerificationEmailRequestContent
  property_count: 4
  slug: auth0-createverificationemailrequestcontent
- name: CreateVerificationEmailResponseContent
  property_count: 4
  slug: auth0-createverificationemailresponsecontent
- name: CredentialId
  property_count: 1
  slug: auth0-credentialid
- name: Auth0 CustomDomain
  property_count: 13
  slug: auth0-customdomain
- name: CustomDomainCustomClientIpHeader
  property_count: 0
  slug: auth0-customdomaincustomclientipheader
- name: CustomDomainCustomClientIpHeaderEnum
  property_count: 0
  slug: auth0-customdomaincustomclientipheaderenum
- name: CustomDomainProvisioningTypeEnum
  property_count: 0
  slug: auth0-customdomainprovisioningtypeenum
- name: CustomDomainStatusFilterEnum
  property_count: 0
  slug: auth0-customdomainstatusfilterenum
- name: CustomDomainTlsPolicyEnum
  property_count: 0
  slug: auth0-customdomaintlspolicyenum
- name: CustomDomainTypeEnum
  property_count: 0
  slug: auth0-customdomaintypeenum
- name: CustomDomainVerificationMethodEnum
  property_count: 0
  slug: auth0-customdomainverificationmethodenum
- name: CustomProviderConfiguration
  property_count: 1
  slug: auth0-customproviderconfiguration
- name: CustomProviderCredentials
  property_count: 0
  slug: auth0-customprovidercredentials
- name: CustomProviderDeliveryMethodEnum
  property_count: 0
  slug: auth0-customproviderdeliverymethodenum
- name: CustomSigningKeyAlgorithmEnum
  property_count: 0
  slug: auth0-customsigningkeyalgorithmenum
- name: CustomSigningKeyCurveEnum
  property_count: 0
  slug: auth0-customsigningkeycurveenum
- name: CustomSigningKeyJWK
  property_count: 14
  slug: auth0-customsigningkeyjwk
- name: CustomSigningKeyOperationEnum
  property_count: 0
  slug: auth0-customsigningkeyoperationenum
- name: CustomSigningKeyTypeEnum
  property_count: 0
  slug: auth0-customsigningkeytypeenum
- name: CustomSigningKeyUseEnum
  property_count: 0
  slug: auth0-customsigningkeyuseenum
- name: DailyStats
  property_count: 6
  slug: auth0-daily-stats
- name: DailyStats
  property_count: 6
  slug: auth0-dailystats
- name: DefaultMethodEmailIdentifierEnum
  property_count: 0
  slug: auth0-defaultmethodemailidentifierenum
- name: DefaultTokenQuota
  property_count: 2
  slug: auth0-defaulttokenquota
- name: DeleteGroupRolesRequestContent
  property_count: 1
  slug: auth0-delete-group-roles-request-content
- name: DeleteRoleGroupsRequestContent
  property_count: 1
  slug: auth0-delete-role-groups-request-content
- name: DeleteRolePermissionsRequestContent
  property_count: 1
  slug: auth0-delete-role-permissions-request-content
- name: DeleteHookSecretRequestContent
  property_count: 0
  slug: auth0-deletehooksecretrequestcontent
- name: DeleteOrganizationMemberRolesRequestContent
  property_count: 1
  slug: auth0-deleteorganizationmemberrolesrequestcontent
- name: DeleteOrganizationMembersRequestContent
  property_count: 1
  slug: auth0-deleteorganizationmembersrequestcontent
- name: DeleteRolePermissionsRequestContent
  property_count: 1
  slug: auth0-deleterolepermissionsrequestcontent
- name: DeleteUserIdentityResponseContent
  property_count: 0
  slug: auth0-deleteuseridentityresponsecontent
- name: DeleteUserPermissionsRequestContent
  property_count: 1
  slug: auth0-deleteuserpermissionsrequestcontent
- name: DeleteUserRolesRequestContent
  property_count: 1
  slug: auth0-deleteuserrolesrequestcontent
- name: DeployActionResponseContent
  property_count: 16
  slug: auth0-deploy-action-response-content
- name: DeployActionVersionResponseContent
  property_count: 16
  slug: auth0-deploy-action-version-response-content
- name: DeployActionResponseContent
  property_count: 16
  slug: auth0-deployactionresponsecontent
- name: DeployActionVersionRequestContent
  property_count: 1
  slug: auth0-deployactionversionrequestcontent
- name: DeployActionVersionResponseContent
  property_count: 16
  slug: auth0-deployactionversionresponsecontent
- name: DeviceAuthorization
  property_count: 3
  slug: auth0-deviceauthorization
- name: DeviceCredential
  property_count: 6
  slug: auth0-devicecredential
- name: DeviceCredentialPublicKeyTypeEnum
  property_count: 0
  slug: auth0-devicecredentialpublickeytypeenum
- name: DeviceCredentialTypeEnum
  property_count: 0
  slug: auth0-devicecredentialtypeenum
- name: DirectoryProvisioning
  property_count: 11
  slug: auth0-directoryprovisioning
- name: DirectoryProvisioningMappingItem
  property_count: 2
  slug: auth0-directoryprovisioningmappingitem
- name: DomainCertificate
  property_count: 4
  slug: auth0-domaincertificate
- name: DomainCertificateAuthorityEnum
  property_count: 0
  slug: auth0-domaincertificateauthorityenum
- name: DomainCertificateStatusEnum
  property_count: 0
  slug: auth0-domaincertificatestatusenum
- name: DomainMetadata
  property_count: 0
  slug: auth0-domainmetadata
- name: DomainVerification
  property_count: 4
  slug: auth0-domainverification
- name: DomainVerificationMethod
  property_count: 3
  slug: auth0-domainverificationmethod
- name: DomainVerificationMethodNameEnum
  property_count: 0
  slug: auth0-domainverificationmethodnameenum
- name: DomainVerificationStatusEnum
  property_count: 0
  slug: auth0-domainverificationstatusenum
- name: EmailAttribute
  property_count: 5
  slug: auth0-emailattribute
- name: EmailMailgunRegionEnum
  property_count: 0
  slug: auth0-emailmailgunregionenum
- name: EmailProviderCredentials
  property_count: 5
  slug: auth0-emailprovidercredentials
- name: EmailProviderCredentialsSchema
  property_count: 0
  slug: auth0-emailprovidercredentialsschema
- name: EmailProviderNameEnum
  property_count: 0
  slug: auth0-emailprovidernameenum
- name: EmailProviderSettings
  property_count: 0
  slug: auth0-emailprovidersettings
- name: EmailSMTPHost
  property_count: 0
  slug: auth0-emailsmtphost
- name: EmailSparkPostRegionEnum
  property_count: 0
  slug: auth0-emailsparkpostregionenum
- name: EmailSpecificProviderSettingsWithAdditionalProperties
  property_count: 0
  slug: auth0-emailspecificprovidersettingswithadditionalproperties
- name: EmailTemplateNameEnum
  property_count: 0
  slug: auth0-emailtemplatenameenum
- name: EnabledFeaturesEnum
  property_count: 0
  slug: auth0-enabledfeaturesenum
- name: EncryptionKey
  property_count: 7
  slug: auth0-encryptionkey
- name: EncryptionKeyPublicWrappingAlgorithm
  property_count: 0
  slug: auth0-encryptionkeypublicwrappingalgorithm
- name: EncryptionKeyState
  property_count: 0
  slug: auth0-encryptionkeystate
- name: EncryptionKeyType
  property_count: 0
  slug: auth0-encryptionkeytype
- name: EventStreamSubscribeEventsResponseContent
  property_count: 0
  slug: auth0-event-stream-subscribe-events-response-content
- name: Auth0 EventStream
  property_count: 1
  slug: auth0-eventstream
- name: EventStreamActionConfiguration
  property_count: 1
  slug: auth0-eventstreamactionconfiguration
- name: EventStreamActionDestination
  property_count: 2
  slug: auth0-eventstreamactiondestination
- name: EventStreamActionDestinationTypeEnum
  property_count: 0
  slug: auth0-eventstreamactiondestinationtypeenum
- name: EventStreamActionResponseContent
  property_count: 7
  slug: auth0-eventstreamactionresponsecontent
- name: EventStreamCloudEvent
  property_count: 6
  slug: auth0-eventstreamcloudevent
- name: EventStreamCloudEventA0PurposeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventa0purposeenum
- name: EventStreamCloudEventContext
  property_count: 4
  slug: auth0-eventstreamcloudeventcontext
- name: EventStreamCloudEventContextClient
  property_count: 3
  slug: auth0-eventstreamcloudeventcontextclient
- name: EventStreamCloudEventContextClientMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventcontextclientmetadata
- name: EventStreamCloudEventContextConnection
  property_count: 3
  slug: auth0-eventstreamcloudeventcontextconnection
- name: EventStreamCloudEventContextRequest
  property_count: 6
  slug: auth0-eventstreamcloudeventcontextrequest
- name: EventStreamCloudEventContextRequestGeo
  property_count: 9
  slug: auth0-eventstreamcloudeventcontextrequestgeo
- name: EventStreamCloudEventContextTenant
  property_count: 1
  slug: auth0-eventstreamcloudeventcontexttenant
- name: EventStreamCloudEventErrorCodeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventerrorcodeenum
- name: EventStreamCloudEventErrorDetail
  property_count: 3
  slug: auth0-eventstreamcloudeventerrordetail
- name: EventStreamCloudEventErrorMessage
  property_count: 2
  slug: auth0-eventstreamcloudeventerrormessage
- name: EventStreamCloudEventErrorMessageTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventerrormessagetypeenum
- name: EventStreamCloudEventGroupCreated
  property_count: 3
  slug: auth0-eventstreamcloudeventgroupcreated
- name: EventStreamCloudEventGroupCreatedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventgroupcreatedcloudevent
- name: EventStreamCloudEventGroupCreatedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupcreatedcloudeventtypeenum
- name: EventStreamCloudEventGroupCreatedData
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupcreateddata
- name: EventStreamCloudEventGroupCreatedObject
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupcreatedobject
- name: EventStreamCloudEventGroupCreatedObject0
  property_count: 6
  slug: auth0-eventstreamcloudeventgroupcreatedobject0
- name: EventStreamCloudEventGroupCreatedObject0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupcreatedobject0typeenum
- name: EventStreamCloudEventGroupCreatedObject1
  property_count: 6
  slug: auth0-eventstreamcloudeventgroupcreatedobject1
- name: EventStreamCloudEventGroupCreatedObject1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupcreatedobject1typeenum
- name: EventStreamCloudEventGroupCreatedObject2
  property_count: 5
  slug: auth0-eventstreamcloudeventgroupcreatedobject2
- name: EventStreamCloudEventGroupCreatedObject2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupcreatedobject2typeenum
- name: EventStreamCloudEventGroupCreatedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupcreatedtypeenum
- name: EventStreamCloudEventGroupDeleted
  property_count: 3
  slug: auth0-eventstreamcloudeventgroupdeleted
- name: EventStreamCloudEventGroupDeletedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventgroupdeletedcloudevent
- name: EventStreamCloudEventGroupDeletedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupdeletedcloudeventtypeenum
- name: EventStreamCloudEventGroupDeletedData
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupdeleteddata
- name: EventStreamCloudEventGroupDeletedObject
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupdeletedobject
- name: EventStreamCloudEventGroupDeletedObject0
  property_count: 7
  slug: auth0-eventstreamcloudeventgroupdeletedobject0
- name: EventStreamCloudEventGroupDeletedObject0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupdeletedobject0typeenum
- name: EventStreamCloudEventGroupDeletedObject1
  property_count: 7
  slug: auth0-eventstreamcloudeventgroupdeletedobject1
- name: EventStreamCloudEventGroupDeletedObject1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupdeletedobject1typeenum
- name: EventStreamCloudEventGroupDeletedObject2
  property_count: 6
  slug: auth0-eventstreamcloudeventgroupdeletedobject2
- name: EventStreamCloudEventGroupDeletedObject2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupdeletedobject2typeenum
- name: EventStreamCloudEventGroupDeletedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupdeletedtypeenum
- name: EventStreamCloudEventGroupMemberAdded
  property_count: 3
  slug: auth0-eventstreamcloudeventgroupmemberadded
- name: EventStreamCloudEventGroupMemberAddedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventgroupmemberaddedcloudevent
- name: EventStreamCloudEventGroupMemberAddedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedcloudeventtypeenum
- name: EventStreamCloudEventGroupMemberAddedData
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupmemberaddeddata
- name: EventStreamCloudEventGroupMemberAddedObject
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupmemberaddedobject
- name: EventStreamCloudEventGroupMemberAddedObjectGroup
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectgroup
- name: EventStreamCloudEventGroupMemberAddedObjectGroup0
  property_count: 4
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectgroup0
- name: EventStreamCloudEventGroupMemberAddedObjectGroup0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectgroup0typeenum
- name: EventStreamCloudEventGroupMemberAddedObjectGroup1
  property_count: 4
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectgroup1
- name: EventStreamCloudEventGroupMemberAddedObjectGroup1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectgroup1typeenum
- name: EventStreamCloudEventGroupMemberAddedObjectGroup2
  property_count: 3
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectgroup2
- name: EventStreamCloudEventGroupMemberAddedObjectGroup2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectgroup2typeenum
- name: EventStreamCloudEventGroupMemberAddedObjectMember
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectmember
- name: EventStreamCloudEventGroupMemberAddedObjectMember0
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectmember0
- name: EventStreamCloudEventGroupMemberAddedObjectMember0MemberTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectmember0membertype
- name: EventStreamCloudEventGroupMemberAddedObjectMember1
  property_count: 4
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectmember1
- name: EventStreamCloudEventGroupMemberAddedObjectMember1MemberTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedobjectmember1membertype
- name: EventStreamCloudEventGroupMemberAddedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberaddedtypeenum
- name: EventStreamCloudEventGroupMemberDeleted
  property_count: 3
  slug: auth0-eventstreamcloudeventgroupmemberdeleted
- name: EventStreamCloudEventGroupMemberDeletedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventgroupmemberdeletedcloudevent
- name: EventStreamCloudEventGroupMemberDeletedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedcloudeventtypeenum
- name: EventStreamCloudEventGroupMemberDeletedData
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupmemberdeleteddata
- name: EventStreamCloudEventGroupMemberDeletedObject
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobject
- name: EventStreamCloudEventGroupMemberDeletedObjectGroup
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectgroup
- name: EventStreamCloudEventGroupMemberDeletedObjectGroup0
  property_count: 4
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectgroup0
- name: EventStreamCloudEventGroupMemberDeletedObjectGroup0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectgroup0typeenum
- name: EventStreamCloudEventGroupMemberDeletedObjectGroup1
  property_count: 4
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectgroup1
- name: EventStreamCloudEventGroupMemberDeletedObjectGroup1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectgroup1typeenum
- name: EventStreamCloudEventGroupMemberDeletedObjectGroup2
  property_count: 3
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectgroup2
- name: EventStreamCloudEventGroupMemberDeletedObjectGroup2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectgroup2typeenum
- name: EventStreamCloudEventGroupMemberDeletedObjectMember
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectmember
- name: EventStreamCloudEventGroupMemberDeletedObjectMember0
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectmember0
- name: EventStreamCloudEventGroupMemberDeletedObjectMember0MemberTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectmember0memberty
- name: EventStreamCloudEventGroupMemberDeletedObjectMember1
  property_count: 4
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectmember1
- name: EventStreamCloudEventGroupMemberDeletedObjectMember1MemberTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedobjectmember1memberty
- name: EventStreamCloudEventGroupMemberDeletedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupmemberdeletedtypeenum
- name: EventStreamCloudEventGroupRoleAssigned
  property_count: 3
  slug: auth0-eventstreamcloudeventgrouproleassigned
- name: EventStreamCloudEventGroupRoleAssignedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventgrouproleassignedcloudevent
- name: EventStreamCloudEventGroupRoleAssignedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproleassignedcloudeventtypeenum
- name: EventStreamCloudEventGroupRoleAssignedData
  property_count: 2
  slug: auth0-eventstreamcloudeventgrouproleassigneddata
- name: EventStreamCloudEventGroupRoleAssignedObject
  property_count: 3
  slug: auth0-eventstreamcloudeventgrouproleassignedobject
- name: EventStreamCloudEventGroupRoleAssignedObjectGroup
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproleassignedobjectgroup
- name: EventStreamCloudEventGroupRoleAssignedObjectGroup0
  property_count: 4
  slug: auth0-eventstreamcloudeventgrouproleassignedobjectgroup0
- name: EventStreamCloudEventGroupRoleAssignedObjectGroup0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproleassignedobjectgroup0typeenum
- name: EventStreamCloudEventGroupRoleAssignedObjectGroup1
  property_count: 4
  slug: auth0-eventstreamcloudeventgrouproleassignedobjectgroup1
- name: EventStreamCloudEventGroupRoleAssignedObjectGroup1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproleassignedobjectgroup1typeenum
- name: EventStreamCloudEventGroupRoleAssignedObjectGroup2
  property_count: 3
  slug: auth0-eventstreamcloudeventgrouproleassignedobjectgroup2
- name: EventStreamCloudEventGroupRoleAssignedObjectGroup2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproleassignedobjectgroup2typeenum
- name: EventStreamCloudEventGroupRoleAssignedObjectRole
  property_count: 2
  slug: auth0-eventstreamcloudeventgrouproleassignedobjectrole
- name: EventStreamCloudEventGroupRoleAssignedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproleassignedtypeenum
- name: EventStreamCloudEventGroupRoleDeleted
  property_count: 3
  slug: auth0-eventstreamcloudeventgrouproledeleted
- name: EventStreamCloudEventGroupRoleDeletedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventgrouproledeletedcloudevent
- name: EventStreamCloudEventGroupRoleDeletedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproledeletedcloudeventtypeenum
- name: EventStreamCloudEventGroupRoleDeletedData
  property_count: 2
  slug: auth0-eventstreamcloudeventgrouproledeleteddata
- name: EventStreamCloudEventGroupRoleDeletedObject
  property_count: 3
  slug: auth0-eventstreamcloudeventgrouproledeletedobject
- name: EventStreamCloudEventGroupRoleDeletedObjectGroup
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproledeletedobjectgroup
- name: EventStreamCloudEventGroupRoleDeletedObjectGroup0
  property_count: 4
  slug: auth0-eventstreamcloudeventgrouproledeletedobjectgroup0
- name: EventStreamCloudEventGroupRoleDeletedObjectGroup0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproledeletedobjectgroup0typeenum
- name: EventStreamCloudEventGroupRoleDeletedObjectGroup1
  property_count: 4
  slug: auth0-eventstreamcloudeventgrouproledeletedobjectgroup1
- name: EventStreamCloudEventGroupRoleDeletedObjectGroup1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproledeletedobjectgroup1typeenum
- name: EventStreamCloudEventGroupRoleDeletedObjectGroup2
  property_count: 3
  slug: auth0-eventstreamcloudeventgrouproledeletedobjectgroup2
- name: EventStreamCloudEventGroupRoleDeletedObjectGroup2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproledeletedobjectgroup2typeenum
- name: EventStreamCloudEventGroupRoleDeletedObjectRole
  property_count: 1
  slug: auth0-eventstreamcloudeventgrouproledeletedobjectrole
- name: EventStreamCloudEventGroupRoleDeletedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgrouproledeletedtypeenum
- name: EventStreamCloudEventGroupUpdated
  property_count: 3
  slug: auth0-eventstreamcloudeventgroupupdated
- name: EventStreamCloudEventGroupUpdatedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventgroupupdatedcloudevent
- name: EventStreamCloudEventGroupUpdatedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupupdatedcloudeventtypeenum
- name: EventStreamCloudEventGroupUpdatedData
  property_count: 2
  slug: auth0-eventstreamcloudeventgroupupdateddata
- name: EventStreamCloudEventGroupUpdatedObject
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupupdatedobject
- name: EventStreamCloudEventGroupUpdatedObject0
  property_count: 7
  slug: auth0-eventstreamcloudeventgroupupdatedobject0
- name: EventStreamCloudEventGroupUpdatedObject0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupupdatedobject0typeenum
- name: EventStreamCloudEventGroupUpdatedObject1
  property_count: 7
  slug: auth0-eventstreamcloudeventgroupupdatedobject1
- name: EventStreamCloudEventGroupUpdatedObject1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupupdatedobject1typeenum
- name: EventStreamCloudEventGroupUpdatedObject2
  property_count: 6
  slug: auth0-eventstreamcloudeventgroupupdatedobject2
- name: EventStreamCloudEventGroupUpdatedObject2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupupdatedobject2typeenum
- name: EventStreamCloudEventGroupUpdatedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventgroupupdatedtypeenum
- name: EventStreamCloudEventOffsetOnlyMessage
  property_count: 2
  slug: auth0-eventstreamcloudeventoffsetonlymessage
- name: EventStreamCloudEventOffsetOnlyMessageTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventoffsetonlymessagetypeenum
- name: EventStreamCloudEventOrgConnectionAdded
  property_count: 3
  slug: auth0-eventstreamcloudeventorgconnectionadded
- name: EventStreamCloudEventOrgConnectionAddedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgconnectionaddedcloudevent
- name: EventStreamCloudEventOrgConnectionAddedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgconnectionaddedcloudeventtypeenum
- name: EventStreamCloudEventOrgConnectionAddedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgconnectionaddeddata
- name: EventStreamCloudEventOrgConnectionAddedObject
  property_count: 5
  slug: auth0-eventstreamcloudeventorgconnectionaddedobject
- name: EventStreamCloudEventOrgConnectionAddedObjectConnection
  property_count: 1
  slug: auth0-eventstreamcloudeventorgconnectionaddedobjectconnection
- name: EventStreamCloudEventOrgConnectionAddedObjectOrganization
  property_count: 2
  slug: auth0-eventstreamcloudeventorgconnectionaddedobjectorganization
- name: EventStreamCloudEventOrgConnectionAddedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgconnectionaddedtypeenum
- name: EventStreamCloudEventOrgConnectionRemoved
  property_count: 3
  slug: auth0-eventstreamcloudeventorgconnectionremoved
- name: EventStreamCloudEventOrgConnectionRemovedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgconnectionremovedcloudevent
- name: EventStreamCloudEventOrgConnectionRemovedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgconnectionremovedcloudeventtypeenum
- name: EventStreamCloudEventOrgConnectionRemovedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgconnectionremoveddata
- name: EventStreamCloudEventOrgConnectionRemovedObject
  property_count: 2
  slug: auth0-eventstreamcloudeventorgconnectionremovedobject
- name: EventStreamCloudEventOrgConnectionRemovedObjectConnection
  property_count: 1
  slug: auth0-eventstreamcloudeventorgconnectionremovedobjectconnection
- name: EventStreamCloudEventOrgConnectionRemovedObjectOrganization
  property_count: 2
  slug: auth0-eventstreamcloudeventorgconnectionremovedobjectorganization
- name: EventStreamCloudEventOrgConnectionRemovedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgconnectionremovedtypeenum
- name: EventStreamCloudEventOrgConnectionUpdated
  property_count: 3
  slug: auth0-eventstreamcloudeventorgconnectionupdated
- name: EventStreamCloudEventOrgConnectionUpdatedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgconnectionupdatedcloudevent
- name: EventStreamCloudEventOrgConnectionUpdatedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgconnectionupdatedcloudeventtypeenum
- name: EventStreamCloudEventOrgConnectionUpdatedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgconnectionupdateddata
- name: EventStreamCloudEventOrgConnectionUpdatedObject
  property_count: 5
  slug: auth0-eventstreamcloudeventorgconnectionupdatedobject
- name: EventStreamCloudEventOrgConnectionUpdatedObjectConnection
  property_count: 1
  slug: auth0-eventstreamcloudeventorgconnectionupdatedobjectconnection
- name: EventStreamCloudEventOrgConnectionUpdatedObjectOrganization
  property_count: 2
  slug: auth0-eventstreamcloudeventorgconnectionupdatedobjectorganization
- name: EventStreamCloudEventOrgConnectionUpdatedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgconnectionupdatedtypeenum
- name: EventStreamCloudEventOrgCreated
  property_count: 3
  slug: auth0-eventstreamcloudeventorgcreated
- name: EventStreamCloudEventOrgCreatedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgcreatedcloudevent
- name: EventStreamCloudEventOrgCreatedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgcreatedcloudeventtypeenum
- name: EventStreamCloudEventOrgCreatedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgcreateddata
- name: EventStreamCloudEventOrgCreatedObject
  property_count: 5
  slug: auth0-eventstreamcloudeventorgcreatedobject
- name: EventStreamCloudEventOrgCreatedObjectBranding
  property_count: 2
  slug: auth0-eventstreamcloudeventorgcreatedobjectbranding
- name: EventStreamCloudEventOrgCreatedObjectBrandingColors
  property_count: 2
  slug: auth0-eventstreamcloudeventorgcreatedobjectbrandingcolors
- name: EventStreamCloudEventOrgCreatedObjectMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventorgcreatedobjectmetadata
- name: EventStreamCloudEventOrgCreatedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgcreatedtypeenum
- name: EventStreamCloudEventOrgDeleted
  property_count: 3
  slug: auth0-eventstreamcloudeventorgdeleted
- name: EventStreamCloudEventOrgDeletedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgdeletedcloudevent
- name: EventStreamCloudEventOrgDeletedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgdeletedcloudeventtypeenum
- name: EventStreamCloudEventOrgDeletedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgdeleteddata
- name: EventStreamCloudEventOrgDeletedObject
  property_count: 4
  slug: auth0-eventstreamcloudeventorgdeletedobject
- name: EventStreamCloudEventOrgDeletedObjectMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventorgdeletedobjectmetadata
- name: EventStreamCloudEventOrgDeletedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgdeletedtypeenum
- name: EventStreamCloudEventOrgGroupRoleAssigned
  property_count: 3
  slug: auth0-eventstreamcloudeventorggrouproleassigned
- name: EventStreamCloudEventOrgGroupRoleAssignedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorggrouproleassignedcloudevent
- name: EventStreamCloudEventOrgGroupRoleAssignedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproleassignedcloudeventtypeenum
- name: EventStreamCloudEventOrgGroupRoleAssignedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorggrouproleassigneddata
- name: EventStreamCloudEventOrgGroupRoleAssignedObject
  property_count: 4
  slug: auth0-eventstreamcloudeventorggrouproleassignedobject
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectGroup
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectgroup
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectGroup0
  property_count: 4
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectgroup0
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectGroup0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectgroup0typeenu
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectGroup1
  property_count: 4
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectgroup1
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectGroup1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectgroup1typeenu
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectGroup2
  property_count: 3
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectgroup2
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectGroup2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectgroup2typeenu
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectOrganization
  property_count: 1
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectorganization
- name: EventStreamCloudEventOrgGroupRoleAssignedObjectRole
  property_count: 2
  slug: auth0-eventstreamcloudeventorggrouproleassignedobjectrole
- name: EventStreamCloudEventOrgGroupRoleAssignedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproleassignedtypeenum
- name: EventStreamCloudEventOrgGroupRoleDeleted
  property_count: 3
  slug: auth0-eventstreamcloudeventorggrouproledeleted
- name: EventStreamCloudEventOrgGroupRoleDeletedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorggrouproledeletedcloudevent
- name: EventStreamCloudEventOrgGroupRoleDeletedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproledeletedcloudeventtypeenum
- name: EventStreamCloudEventOrgGroupRoleDeletedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorggrouproledeleteddata
- name: EventStreamCloudEventOrgGroupRoleDeletedObject
  property_count: 4
  slug: auth0-eventstreamcloudeventorggrouproledeletedobject
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectGroup
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectgroup
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectGroup0
  property_count: 4
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectgroup0
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectGroup0TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectgroup0typeenum
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectGroup1
  property_count: 4
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectgroup1
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectGroup1TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectgroup1typeenum
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectGroup2
  property_count: 3
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectgroup2
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectGroup2TypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectgroup2typeenum
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectOrganization
  property_count: 1
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectorganization
- name: EventStreamCloudEventOrgGroupRoleDeletedObjectRole
  property_count: 1
  slug: auth0-eventstreamcloudeventorggrouproledeletedobjectrole
- name: EventStreamCloudEventOrgGroupRoleDeletedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorggrouproledeletedtypeenum
- name: EventStreamCloudEventOrgMemberAdded
  property_count: 3
  slug: auth0-eventstreamcloudeventorgmemberadded
- name: EventStreamCloudEventOrgMemberAddedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgmemberaddedcloudevent
- name: EventStreamCloudEventOrgMemberAddedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgmemberaddedcloudeventtypeenum
- name: EventStreamCloudEventOrgMemberAddedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberaddeddata
- name: EventStreamCloudEventOrgMemberAddedObject
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberaddedobject
- name: EventStreamCloudEventOrgMemberAddedObjectOrganization
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberaddedobjectorganization
- name: EventStreamCloudEventOrgMemberAddedObjectUser
  property_count: 1
  slug: auth0-eventstreamcloudeventorgmemberaddedobjectuser
- name: EventStreamCloudEventOrgMemberAddedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgmemberaddedtypeenum
- name: EventStreamCloudEventOrgMemberDeleted
  property_count: 3
  slug: auth0-eventstreamcloudeventorgmemberdeleted
- name: EventStreamCloudEventOrgMemberDeletedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgmemberdeletedcloudevent
- name: EventStreamCloudEventOrgMemberDeletedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgmemberdeletedcloudeventtypeenum
- name: EventStreamCloudEventOrgMemberDeletedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberdeleteddata
- name: EventStreamCloudEventOrgMemberDeletedObject
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberdeletedobject
- name: EventStreamCloudEventOrgMemberDeletedObjectOrganization
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberdeletedobjectorganization
- name: EventStreamCloudEventOrgMemberDeletedObjectUser
  property_count: 1
  slug: auth0-eventstreamcloudeventorgmemberdeletedobjectuser
- name: EventStreamCloudEventOrgMemberDeletedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgmemberdeletedtypeenum
- name: EventStreamCloudEventOrgMemberRoleAssigned
  property_count: 3
  slug: auth0-eventstreamcloudeventorgmemberroleassigned
- name: EventStreamCloudEventOrgMemberRoleAssignedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgmemberroleassignedcloudevent
- name: EventStreamCloudEventOrgMemberRoleAssignedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgmemberroleassignedcloudeventtypeenum
- name: EventStreamCloudEventOrgMemberRoleAssignedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberroleassigneddata
- name: EventStreamCloudEventOrgMemberRoleAssignedObject
  property_count: 3
  slug: auth0-eventstreamcloudeventorgmemberroleassignedobject
- name: EventStreamCloudEventOrgMemberRoleAssignedObjectOrganization
  property_count: 1
  slug: auth0-eventstreamcloudeventorgmemberroleassignedobjectorganization
- name: EventStreamCloudEventOrgMemberRoleAssignedObjectRole
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberroleassignedobjectrole
- name: EventStreamCloudEventOrgMemberRoleAssignedObjectUser
  property_count: 1
  slug: auth0-eventstreamcloudeventorgmemberroleassignedobjectuser
- name: EventStreamCloudEventOrgMemberRoleAssignedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgmemberroleassignedtypeenum
- name: EventStreamCloudEventOrgMemberRoleDeleted
  property_count: 3
  slug: auth0-eventstreamcloudeventorgmemberroledeleted
- name: EventStreamCloudEventOrgMemberRoleDeletedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgmemberroledeletedcloudevent
- name: EventStreamCloudEventOrgMemberRoleDeletedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgmemberroledeletedcloudeventtypeenum
- name: EventStreamCloudEventOrgMemberRoleDeletedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberroledeleteddata
- name: EventStreamCloudEventOrgMemberRoleDeletedObject
  property_count: 3
  slug: auth0-eventstreamcloudeventorgmemberroledeletedobject
- name: EventStreamCloudEventOrgMemberRoleDeletedObjectOrganization
  property_count: 1
  slug: auth0-eventstreamcloudeventorgmemberroledeletedobjectorganization
- name: EventStreamCloudEventOrgMemberRoleDeletedObjectRole
  property_count: 2
  slug: auth0-eventstreamcloudeventorgmemberroledeletedobjectrole
- name: EventStreamCloudEventOrgMemberRoleDeletedObjectUser
  property_count: 1
  slug: auth0-eventstreamcloudeventorgmemberroledeletedobjectuser
- name: EventStreamCloudEventOrgMemberRoleDeletedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgmemberroledeletedtypeenum
- name: EventStreamCloudEventOrgUpdated
  property_count: 3
  slug: auth0-eventstreamcloudeventorgupdated
- name: EventStreamCloudEventOrgUpdatedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventorgupdatedcloudevent
- name: EventStreamCloudEventOrgUpdatedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgupdatedcloudeventtypeenum
- name: EventStreamCloudEventOrgUpdatedData
  property_count: 2
  slug: auth0-eventstreamcloudeventorgupdateddata
- name: EventStreamCloudEventOrgUpdatedObject
  property_count: 5
  slug: auth0-eventstreamcloudeventorgupdatedobject
- name: EventStreamCloudEventOrgUpdatedObjectBranding
  property_count: 2
  slug: auth0-eventstreamcloudeventorgupdatedobjectbranding
- name: EventStreamCloudEventOrgUpdatedObjectBrandingColors
  property_count: 2
  slug: auth0-eventstreamcloudeventorgupdatedobjectbrandingcolors
- name: EventStreamCloudEventOrgUpdatedObjectMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventorgupdatedobjectmetadata
- name: EventStreamCloudEventOrgUpdatedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventorgupdatedtypeenum
- name: EventStreamCloudEventUserCreated
  property_count: 3
  slug: auth0-eventstreamcloudeventusercreated
- name: EventStreamCloudEventUserCreatedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventusercreatedcloudevent
- name: EventStreamCloudEventUserCreatedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedcloudeventtypeenum
- name: EventStreamCloudEventUserCreatedData
  property_count: 2
  slug: auth0-eventstreamcloudeventusercreateddata
- name: EventStreamCloudEventUserCreatedObject
  property_count: 21
  slug: auth0-eventstreamcloudeventusercreatedobject
- name: EventStreamCloudEventUserCreatedObjectAppMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedobjectappmetadata
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItem
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitem
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemCustom
  property_count: 5
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemcustom
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemCustomIsSocialEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemcustomis
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemCustomProfileData
  property_count: 8
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemcustompr
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemCustomUserId
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemcustomus
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemDatabase
  property_count: 5
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemdatabase
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemEnterprise
  property_count: 5
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitementerpri
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemPasswordless
  property_count: 5
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitempassword
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemSocial
  property_count: 5
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemsocial
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemSocialIsSocialEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemsocialis
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemSocialProfileData
  property_count: 8
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemsocialpr
- name: EventStreamCloudEventUserCreatedObjectIdentitiesItemSocialUserId
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedobjectidentitiesitemsocialus
- name: EventStreamCloudEventUserCreatedObjectUserMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedobjectusermetadata
- name: EventStreamCloudEventUserCreatedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventusercreatedtypeenum
- name: EventStreamCloudEventUserDeleted
  property_count: 3
  slug: auth0-eventstreamcloudeventuserdeleted
- name: EventStreamCloudEventUserDeletedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventuserdeletedcloudevent
- name: EventStreamCloudEventUserDeletedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedcloudeventtypeenum
- name: EventStreamCloudEventUserDeletedData
  property_count: 2
  slug: auth0-eventstreamcloudeventuserdeleteddata
- name: EventStreamCloudEventUserDeletedObject
  property_count: 22
  slug: auth0-eventstreamcloudeventuserdeletedobject
- name: EventStreamCloudEventUserDeletedObjectAppMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedobjectappmetadata
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItem
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitem
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemCustom
  property_count: 5
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemcustom
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemCustomIsSocialEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemcustomis
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemCustomProfileData
  property_count: 8
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemcustompr
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemCustomUserId
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemcustomus
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemDatabase
  property_count: 5
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemdatabase
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemEnterprise
  property_count: 5
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitementerpri
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemPasswordless
  property_count: 5
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitempassword
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemSocial
  property_count: 5
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemsocial
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemSocialIsSocialEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemsocialis
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemSocialProfileData
  property_count: 8
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemsocialpr
- name: EventStreamCloudEventUserDeletedObjectIdentitiesItemSocialUserId
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedobjectidentitiesitemsocialus
- name: EventStreamCloudEventUserDeletedObjectUserMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedobjectusermetadata
- name: EventStreamCloudEventUserDeletedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventuserdeletedtypeenum
- name: EventStreamCloudEventUserUpdated
  property_count: 3
  slug: auth0-eventstreamcloudeventuserupdated
- name: EventStreamCloudEventUserUpdatedCloudEvent
  property_count: 9
  slug: auth0-eventstreamcloudeventuserupdatedcloudevent
- name: EventStreamCloudEventUserUpdatedCloudEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedcloudeventtypeenum
- name: EventStreamCloudEventUserUpdatedData
  property_count: 2
  slug: auth0-eventstreamcloudeventuserupdateddata
- name: EventStreamCloudEventUserUpdatedObject
  property_count: 21
  slug: auth0-eventstreamcloudeventuserupdatedobject
- name: EventStreamCloudEventUserUpdatedObjectAppMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedobjectappmetadata
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItem
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitem
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemCustom
  property_count: 5
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemcustom
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemCustomIsSocialEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemcustomis
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemCustomProfileData
  property_count: 8
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemcustompr
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemCustomUserId
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemcustomus
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemDatabase
  property_count: 5
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemdatabase
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemEnterprise
  property_count: 5
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitementerpri
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemPasswordless
  property_count: 5
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitempassword
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemSocial
  property_count: 5
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemsocial
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemSocialIsSocialEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemsocialis
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemSocialProfileData
  property_count: 8
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemsocialpr
- name: EventStreamCloudEventUserUpdatedObjectIdentitiesItemSocialUserId
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedobjectidentitiesitemsocialus
- name: EventStreamCloudEventUserUpdatedObjectUserMetadata
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedobjectusermetadata
- name: EventStreamCloudEventUserUpdatedTypeEnum
  property_count: 0
  slug: auth0-eventstreamcloudeventuserupdatedtypeenum
- name: EventStreamDelivery
  property_count: 6
  slug: auth0-eventstreamdelivery
- name: EventStreamDeliveryAttempt
  property_count: 3
  slug: auth0-eventstreamdeliveryattempt
- name: EventStreamDeliveryEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamdeliveryeventtypeenum
- name: EventStreamDeliveryStatusEnum
  property_count: 0
  slug: auth0-eventstreamdeliverystatusenum
- name: EventStreamDestinationPatch
  property_count: 0
  slug: auth0-eventstreamdestinationpatch
- name: EventStreamEventBridgeAWSRegionEnum
  property_count: 0
  slug: auth0-eventstreameventbridgeawsregionenum
- name: EventStreamEventBridgeConfiguration
  property_count: 3
  slug: auth0-eventstreameventbridgeconfiguration
- name: EventStreamEventBridgeDestination
  property_count: 2
  slug: auth0-eventstreameventbridgedestination
- name: EventStreamEventBridgeDestinationTypeEnum
  property_count: 0
  slug: auth0-eventstreameventbridgedestinationtypeenum
- name: EventStreamEventBridgeResponseContent
  property_count: 7
  slug: auth0-eventstreameventbridgeresponsecontent
- name: EventStreamEventTypeEnum
  property_count: 0
  slug: auth0-eventstreameventtypeenum
- name: EventStreamResponseContent
  property_count: 0
  slug: auth0-eventstreamresponsecontent
- name: EventStreamStatusEnum
  property_count: 0
  slug: auth0-eventstreamstatusenum
- name: EventStreamSubscribeEventsEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamsubscribeeventseventtypeenum
- name: EventStreamSubscribeEventsEventTypeParam
  property_count: 0
  slug: auth0-eventstreamsubscribeeventseventtypeparam
- name: EventStreamSubscribeEventsResponseContent
  property_count: 0
  slug: auth0-eventstreamsubscribeeventsresponsecontent
- name: EventStreamSubscription
  property_count: 1
  slug: auth0-eventstreamsubscription
- name: EventStreamTestEventTypeEnum
  property_count: 0
  slug: auth0-eventstreamtesteventtypeenum
- name: EventStreamWebhookAuthorizationResponse
  property_count: 0
  slug: auth0-eventstreamwebhookauthorizationresponse
- name: EventStreamWebhookBasicAuth
  property_count: 2
  slug: auth0-eventstreamwebhookbasicauth
- name: EventStreamWebhookBasicAuthMethodEnum
  property_count: 0
  slug: auth0-eventstreamwebhookbasicauthmethodenum
- name: EventStreamWebhookBearerAuth
  property_count: 1
  slug: auth0-eventstreamwebhookbearerauth
- name: EventStreamWebhookBearerAuthMethodEnum
  property_count: 0
  slug: auth0-eventstreamwebhookbearerauthmethodenum
- name: EventStreamWebhookConfiguration
  property_count: 2
  slug: auth0-eventstreamwebhookconfiguration
- name: EventStreamWebhookCustomHeaderAuth
  property_count: 2
  slug: auth0-eventstreamwebhookcustomheaderauth
- name: EventStreamWebhookCustomHeaderAuthMethodEnum
  property_count: 0
  slug: auth0-eventstreamwebhookcustomheaderauthmethodenum
- name: EventStreamWebhookDestination
  property_count: 2
  slug: auth0-eventstreamwebhookdestination
- name: EventStreamWebhookDestinationTypeEnum
  property_count: 0
  slug: auth0-eventstreamwebhookdestinationtypeenum
- name: EventStreamWebhookResponseContent
  property_count: 7
  slug: auth0-eventstreamwebhookresponsecontent
- name: ExpressConfiguration
  property_count: 9
  slug: auth0-expressconfiguration
- name: ExpressConfigurationOrNull
  property_count: 9
  slug: auth0-expressconfigurationornull
- name: ExtensibilityEmailProviderCredentials
  property_count: 0
  slug: auth0-extensibilityemailprovidercredentials
- name: FederatedConnectionTokenSet
  property_count: 6
  slug: auth0-federatedconnectiontokenset
- name: Auth0 Flow
  property_count: 0
  slug: auth0-flow
- name: FlowAction
  property_count: 0
  slug: auth0-flowaction
- name: FlowActionActivecampaign
  property_count: 0
  slug: auth0-flowactionactivecampaign
- name: FlowActionActivecampaignListContacts
  property_count: 7
  slug: auth0-flowactionactivecampaignlistcontacts
- name: FlowActionActivecampaignListContactsParams
  property_count: 2
  slug: auth0-flowactionactivecampaignlistcontactsparams
- name: FlowActionActivecampaignUpsertContact
  property_count: 7
  slug: auth0-flowactionactivecampaignupsertcontact
- name: FlowActionActivecampaignUpsertContactParams
  property_count: 6
  slug: auth0-flowactionactivecampaignupsertcontactparams
- name: FlowActionActivecampaignUpsertContactParamsCustomFields
  property_count: 0
  slug: auth0-flowactionactivecampaignupsertcontactparamscustomfields
- name: FlowActionAirtable
  property_count: 0
  slug: auth0-flowactionairtable
- name: FlowActionAirtableCreateRecord
  property_count: 7
  slug: auth0-flowactionairtablecreaterecord
- name: FlowActionAirtableCreateRecordParams
  property_count: 4
  slug: auth0-flowactionairtablecreaterecordparams
- name: FlowActionAirtableCreateRecordParamsFields
  property_count: 0
  slug: auth0-flowactionairtablecreaterecordparamsfields
- name: FlowActionAirtableListRecords
  property_count: 7
  slug: auth0-flowactionairtablelistrecords
- name: FlowActionAirtableListRecordsParams
  property_count: 5
  slug: auth0-flowactionairtablelistrecordsparams
- name: FlowActionAirtableUpdateRecord
  property_count: 7
  slug: auth0-flowactionairtableupdaterecord
- name: FlowActionAirtableUpdateRecordParams
  property_count: 5
  slug: auth0-flowactionairtableupdaterecordparams
- name: FlowActionAirtableUpdateRecordParamsFields
  property_count: 0
  slug: auth0-flowactionairtableupdaterecordparamsfields
- name: FlowActionAuth0
  property_count: 0
  slug: auth0-flowactionauth0
- name: FlowActionAuth0CreateUser
  property_count: 7
  slug: auth0-flowactionauth0createuser
- name: FlowActionAuth0CreateUserParams
  property_count: 2
  slug: auth0-flowactionauth0createuserparams
- name: FlowActionAuth0CreateUserParamsPayload
  property_count: 0
  slug: auth0-flowactionauth0createuserparamspayload
- name: FlowActionAuth0GetUser
  property_count: 7
  slug: auth0-flowactionauth0getuser
- name: FlowActionAuth0GetUserParams
  property_count: 2
  slug: auth0-flowactionauth0getuserparams
- name: FlowActionAuth0MakeCall
  property_count: 7
  slug: auth0-flowactionauth0makecall
- name: FlowActionAuth0MakeCallParams
  property_count: 4
  slug: auth0-flowactionauth0makecallparams
- name: FlowActionAuth0MakeCallParamsCustomVars
  property_count: 0
  slug: auth0-flowactionauth0makecallparamscustomvars
- name: FlowActionAuth0SendEmail
  property_count: 7
  slug: auth0-flowactionauth0sendemail
- name: FlowActionAuth0SendEmailParams
  property_count: 5
  slug: auth0-flowactionauth0sendemailparams
- name: FlowActionAuth0SendEmailParamsFrom
  property_count: 2
  slug: auth0-flowactionauth0sendemailparamsfrom
- name: FlowActionAuth0SendEmailParamsFromEmail
  property_count: 0
  slug: auth0-flowactionauth0sendemailparamsfromemail
- name: FlowActionAuth0SendEmailParamsTo
  property_count: 0
  slug: auth0-flowactionauth0sendemailparamsto
- name: FlowActionAuth0SendRequest
  property_count: 7
  slug: auth0-flowactionauth0sendrequest
- name: FlowActionAuth0SendRequestParams
  property_count: 6
  slug: auth0-flowactionauth0sendrequestparams
- name: FlowActionAuth0SendRequestParamsCustomVars
  property_count: 0
  slug: auth0-flowactionauth0sendrequestparamscustomvars
- name: FlowActionAuth0SendRequestParamsHeaders
  property_count: 0
  slug: auth0-flowactionauth0sendrequestparamsheaders
- name: FlowActionAuth0SendRequestParamsPayload
  property_count: 0
  slug: auth0-flowactionauth0sendrequestparamspayload
- name: FlowActionAuth0SendRequestParamsPayloadObject
  property_count: 0
  slug: auth0-flowactionauth0sendrequestparamspayloadobject
- name: FlowActionAuth0SendRequestParamsQueryParams
  property_count: 0
  slug: auth0-flowactionauth0sendrequestparamsqueryparams
- name: FlowActionAuth0SendSms
  property_count: 7
  slug: auth0-flowactionauth0sendsms
- name: FlowActionAuth0SendSmsParams
  property_count: 4
  slug: auth0-flowactionauth0sendsmsparams
- name: FlowActionAuth0SendSmsParamsCustomVars
  property_count: 0
  slug: auth0-flowactionauth0sendsmsparamscustomvars
- name: FlowActionAuth0UpdateUser
  property_count: 7
  slug: auth0-flowactionauth0updateuser
- name: FlowActionAuth0UpdateUserParams
  property_count: 3
  slug: auth0-flowactionauth0updateuserparams
- name: FlowActionAuth0UpdateUserParamsChanges
  property_count: 0
  slug: auth0-flowactionauth0updateuserparamschanges
- name: FlowActionBigquery
  property_count: 0
  slug: auth0-flowactionbigquery
- name: FlowActionBigqueryInsertRows
  property_count: 7
  slug: auth0-flowactionbigqueryinsertrows
- name: FlowActionBigqueryInsertRowsParams
  property_count: 4
  slug: auth0-flowactionbigqueryinsertrowsparams
- name: FlowActionBigqueryInsertRowsParamsData
  property_count: 0
  slug: auth0-flowactionbigqueryinsertrowsparamsdata
- name: FlowActionClearbit
  property_count: 0
  slug: auth0-flowactionclearbit
- name: FlowActionClearbitFindCompany
  property_count: 7
  slug: auth0-flowactionclearbitfindcompany
- name: FlowActionClearbitFindCompanyParams
  property_count: 2
  slug: auth0-flowactionclearbitfindcompanyparams
- name: FlowActionClearbitFindPerson
  property_count: 7
  slug: auth0-flowactionclearbitfindperson
- name: FlowActionClearbitFindPersonParams
  property_count: 2
  slug: auth0-flowactionclearbitfindpersonparams
- name: FlowActionEmail
  property_count: 0
  slug: auth0-flowactionemail
- name: FlowActionEmailVerifyEmail
  property_count: 7
  slug: auth0-flowactionemailverifyemail
- name: FlowActionEmailVerifyEmailParams
  property_count: 2
  slug: auth0-flowactionemailverifyemailparams
- name: FlowActionEmailVerifyEmailParamsRules
  property_count: 6
  slug: auth0-flowactionemailverifyemailparamsrules
- name: FlowActionFlow
  property_count: 0
  slug: auth0-flowactionflow
- name: FlowActionFlowBooleanCondition
  property_count: 7
  slug: auth0-flowactionflowbooleancondition
- name: FlowActionFlowBooleanConditionParams
  property_count: 3
  slug: auth0-flowactionflowbooleanconditionparams
- name: FlowActionFlowDelayFlow
  property_count: 7
  slug: auth0-flowactionflowdelayflow
- name: FlowActionFlowDelayFlowParams
  property_count: 2
  slug: auth0-flowactionflowdelayflowparams
- name: FlowActionFlowDelayFlowParamsNumber
  property_count: 0
  slug: auth0-flowactionflowdelayflowparamsnumber
- name: FlowActionFlowDoNothing
  property_count: 7
  slug: auth0-flowactionflowdonothing
- name: FlowActionFlowDoNothingParams
  property_count: 0
  slug: auth0-flowactionflowdonothingparams
- name: FlowActionFlowErrorMessage
  property_count: 7
  slug: auth0-flowactionflowerrormessage
- name: FlowActionFlowErrorMessageParams
  property_count: 1
  slug: auth0-flowactionflowerrormessageparams
- name: FlowActionFlowMapValue
  property_count: 7
  slug: auth0-flowactionflowmapvalue
- name: FlowActionFlowMapValueParams
  property_count: 3
  slug: auth0-flowactionflowmapvalueparams
- name: FlowActionFlowMapValueParamsCases
  property_count: 0
  slug: auth0-flowactionflowmapvalueparamscases
- name: FlowActionFlowMapValueParamsFallback
  property_count: 0
  slug: auth0-flowactionflowmapvalueparamsfallback
- name: FlowActionFlowMapValueParamsFallbackObject
  property_count: 0
  slug: auth0-flowactionflowmapvalueparamsfallbackobject
- name: FlowActionFlowMapValueParamsInput
  property_count: 0
  slug: auth0-flowactionflowmapvalueparamsinput
- name: FlowActionFlowReturnJson
  property_count: 7
  slug: auth0-flowactionflowreturnjson
- name: FlowActionFlowReturnJsonParams
  property_count: 1
  slug: auth0-flowactionflowreturnjsonparams
- name: FlowActionFlowReturnJsonParamsPayload
  property_count: 0
  slug: auth0-flowactionflowreturnjsonparamspayload
- name: FlowActionFlowReturnJsonParamsPayloadObject
  property_count: 0
  slug: auth0-flowactionflowreturnjsonparamspayloadobject
- name: FlowActionFlowStoreVars
  property_count: 7
  slug: auth0-flowactionflowstorevars
- name: FlowActionFlowStoreVarsParams
  property_count: 1
  slug: auth0-flowactionflowstorevarsparams
- name: FlowActionFlowStoreVarsParamsVars
  property_count: 0
  slug: auth0-flowactionflowstorevarsparamsvars
- name: FlowActionGoogleSheets
  property_count: 0
  slug: auth0-flowactiongooglesheets
- name: FlowActionGoogleSheetsAddRow
  property_count: 7
  slug: auth0-flowactiongooglesheetsaddrow
- name: FlowActionGoogleSheetsAddRowParams
  property_count: 4
  slug: auth0-flowactiongooglesheetsaddrowparams
- name: FlowActionGoogleSheetsAddRowParamsSheetId
  property_count: 0
  slug: auth0-flowactiongooglesheetsaddrowparamssheetid
- name: FlowActionGoogleSheetsAddRowParamsValues
  property_count: 0
  slug: auth0-flowactiongooglesheetsaddrowparamsvalues
- name: FlowActionHttp
  property_count: 0
  slug: auth0-flowactionhttp
- name: FlowActionHttpSendRequest
  property_count: 7
  slug: auth0-flowactionhttpsendrequest
- name: FlowActionHttpSendRequestParams
  property_count: 8
  slug: auth0-flowactionhttpsendrequestparams
- name: FlowActionHttpSendRequestParamsBasicAuth
  property_count: 2
  slug: auth0-flowactionhttpsendrequestparamsbasicauth
- name: FlowActionHttpSendRequestParamsHeaders
  property_count: 0
  slug: auth0-flowactionhttpsendrequestparamsheaders
- name: FlowActionHttpSendRequestParamsPayload
  property_count: 0
  slug: auth0-flowactionhttpsendrequestparamspayload
- name: FlowActionHttpSendRequestParamsPayloadObject
  property_count: 0
  slug: auth0-flowactionhttpsendrequestparamspayloadobject
- name: FlowActionHttpSendRequestParamsQueryParams
  property_count: 0
  slug: auth0-flowactionhttpsendrequestparamsqueryparams
- name: FlowActionHubspot
  property_count: 0
  slug: auth0-flowactionhubspot
- name: FlowActionHubspotEnrollContact
  property_count: 7
  slug: auth0-flowactionhubspotenrollcontact
- name: FlowActionHubspotEnrollContactParams
  property_count: 3
  slug: auth0-flowactionhubspotenrollcontactparams
- name: FlowActionHubspotEnrollContactParamsWorkflowId
  property_count: 0
  slug: auth0-flowactionhubspotenrollcontactparamsworkflowid
- name: FlowActionHubspotGetContact
  property_count: 7
  slug: auth0-flowactionhubspotgetcontact
- name: FlowActionHubspotGetContactParams
  property_count: 2
  slug: auth0-flowactionhubspotgetcontactparams
- name: FlowActionHubspotUpsertContact
  property_count: 7
  slug: auth0-flowactionhubspotupsertcontact
- name: FlowActionHubspotUpsertContactParams
  property_count: 3
  slug: auth0-flowactionhubspotupsertcontactparams
- name: FlowActionHubspotUpsertContactParamsProperty
  property_count: 2
  slug: auth0-flowactionhubspotupsertcontactparamsproperty
- name: FlowActionJson
  property_count: 0
  slug: auth0-flowactionjson
- name: FlowActionJsonCreateJson
  property_count: 7
  slug: auth0-flowactionjsoncreatejson
- name: FlowActionJsonCreateJsonParams
  property_count: 1
  slug: auth0-flowactionjsoncreatejsonparams
- name: FlowActionJsonCreateJsonParamsObject
  property_count: 0
  slug: auth0-flowactionjsoncreatejsonparamsobject
- name: FlowActionJsonParseJson
  property_count: 7
  slug: auth0-flowactionjsonparsejson
- name: FlowActionJsonParseJsonParams
  property_count: 1
  slug: auth0-flowactionjsonparsejsonparams
- name: FlowActionJsonSerializeJson
  property_count: 7
  slug: auth0-flowactionjsonserializejson
- name: FlowActionJsonSerializeJsonParams
  property_count: 1
  slug: auth0-flowactionjsonserializejsonparams
- name: FlowActionJsonSerializeJsonParamsObject
  property_count: 0
  slug: auth0-flowactionjsonserializejsonparamsobject
- name: FlowActionJsonSerializeJsonParamsObjectObject
  property_count: 0
  slug: auth0-flowactionjsonserializejsonparamsobjectobject
- name: FlowActionJwt
  property_count: 0
  slug: auth0-flowactionjwt
- name: FlowActionJwtDecodeJwt
  property_count: 7
  slug: auth0-flowactionjwtdecodejwt
- name: FlowActionJwtDecodeJwtParams
  property_count: 1
  slug: auth0-flowactionjwtdecodejwtparams
- name: FlowActionJwtSignJwt
  property_count: 7
  slug: auth0-flowactionjwtsignjwt
- name: FlowActionJwtSignJwtParams
  property_count: 6
  slug: auth0-flowactionjwtsignjwtparams
- name: FlowActionJwtSignJwtParamsPayload
  property_count: 0
  slug: auth0-flowactionjwtsignjwtparamspayload
- name: FlowActionJwtVerifyJwt
  property_count: 7
  slug: auth0-flowactionjwtverifyjwt
- name: FlowActionJwtVerifyJwtParams
  property_count: 4
  slug: auth0-flowactionjwtverifyjwtparams
- name: FlowActionMailchimp
  property_count: 0
  slug: auth0-flowactionmailchimp
- name: FlowActionMailchimpUpsertMember
  property_count: 7
  slug: auth0-flowactionmailchimpupsertmember
- name: FlowActionMailchimpUpsertMemberParams
  property_count: 3
  slug: auth0-flowactionmailchimpupsertmemberparams
- name: FlowActionMailchimpUpsertMemberParamsMember
  property_count: 3
  slug: auth0-flowactionmailchimpupsertmemberparamsmember
- name: FlowActionMailchimpUpsertMemberParamsMemberMergeFields
  property_count: 0
  slug: auth0-flowactionmailchimpupsertmemberparamsmembermergefields
- name: FlowActionMailjet
  property_count: 0
  slug: auth0-flowactionmailjet
- name: FlowActionMailjetSendEmail
  property_count: 7
  slug: auth0-flowactionmailjetsendemail
- name: FlowActionMailjetSendEmailParams
  property_count: 0
  slug: auth0-flowactionmailjetsendemailparams
- name: FlowActionOtp
  property_count: 0
  slug: auth0-flowactionotp
- name: FlowActionOtpGenerateCode
  property_count: 7
  slug: auth0-flowactionotpgeneratecode
- name: FlowActionOtpGenerateCodeParams
  property_count: 2
  slug: auth0-flowactionotpgeneratecodeparams
- name: FlowActionOtpVerifyCode
  property_count: 7
  slug: auth0-flowactionotpverifycode
- name: FlowActionOtpVerifyCodeParams
  property_count: 2
  slug: auth0-flowactionotpverifycodeparams
- name: FlowActionOtpVerifyCodeParamsCode
  property_count: 0
  slug: auth0-flowactionotpverifycodeparamscode
- name: FlowActionPipedrive
  property_count: 0
  slug: auth0-flowactionpipedrive
- name: FlowActionPipedriveAddDeal
  property_count: 7
  slug: auth0-flowactionpipedriveadddeal
- name: FlowActionPipedriveAddDealParams
  property_count: 8
  slug: auth0-flowactionpipedriveadddealparams
- name: FlowActionPipedriveAddDealParamsFields
  property_count: 0
  slug: auth0-flowactionpipedriveadddealparamsfields
- name: FlowActionPipedriveAddDealParamsOrganizationId
  property_count: 0
  slug: auth0-flowactionpipedriveadddealparamsorganizationid
- name: FlowActionPipedriveAddDealParamsPersonId
  property_count: 0
  slug: auth0-flowactionpipedriveadddealparamspersonid
- name: FlowActionPipedriveAddDealParamsStageId
  property_count: 0
  slug: auth0-flowactionpipedriveadddealparamsstageid
- name: FlowActionPipedriveAddDealParamsUserId
  property_count: 0
  slug: auth0-flowactionpipedriveadddealparamsuserid
- name: FlowActionPipedriveAddOrganization
  property_count: 7
  slug: auth0-flowactionpipedriveaddorganization
- name: FlowActionPipedriveAddOrganizationParams
  property_count: 4
  slug: auth0-flowactionpipedriveaddorganizationparams
- name: FlowActionPipedriveAddOrganizationParamsFields
  property_count: 0
  slug: auth0-flowactionpipedriveaddorganizationparamsfields
- name: FlowActionPipedriveAddOrganizationParamsOwnerId
  property_count: 0
  slug: auth0-flowactionpipedriveaddorganizationparamsownerid
- name: FlowActionPipedriveAddPerson
  property_count: 7
  slug: auth0-flowactionpipedriveaddperson
- name: FlowActionPipedriveAddPersonParams
  property_count: 7
  slug: auth0-flowactionpipedriveaddpersonparams
- name: FlowActionPipedriveAddPersonParamsFields
  property_count: 0
  slug: auth0-flowactionpipedriveaddpersonparamsfields
- name: FlowActionPipedriveAddPersonParamsOrganizationId
  property_count: 0
  slug: auth0-flowactionpipedriveaddpersonparamsorganizationid
- name: FlowActionPipedriveAddPersonParamsOwnerId
  property_count: 0
  slug: auth0-flowactionpipedriveaddpersonparamsownerid
- name: FlowActionSalesforce
  property_count: 0
  slug: auth0-flowactionsalesforce
- name: FlowActionSalesforceCreateLead
  property_count: 7
  slug: auth0-flowactionsalesforcecreatelead
- name: FlowActionSalesforceCreateLeadParams
  property_count: 7
  slug: auth0-flowactionsalesforcecreateleadparams
- name: FlowActionSalesforceCreateLeadParamsPayload
  property_count: 0
  slug: auth0-flowactionsalesforcecreateleadparamspayload
- name: FlowActionSalesforceGetLead
  property_count: 7
  slug: auth0-flowactionsalesforcegetlead
- name: FlowActionSalesforceGetLeadParams
  property_count: 2
  slug: auth0-flowactionsalesforcegetleadparams
- name: FlowActionSalesforceSearchLeads
  property_count: 7
  slug: auth0-flowactionsalesforcesearchleads
- name: FlowActionSalesforceSearchLeadsParams
  property_count: 4
  slug: auth0-flowactionsalesforcesearchleadsparams
- name: FlowActionSalesforceUpdateLead
  property_count: 7
  slug: auth0-flowactionsalesforceupdatelead
- name: FlowActionSalesforceUpdateLeadParams
  property_count: 3
  slug: auth0-flowactionsalesforceupdateleadparams
- name: FlowActionSalesforceUpdateLeadParamsPayload
  property_count: 0
  slug: auth0-flowactionsalesforceupdateleadparamspayload
- name: FlowActionSendgrid
  property_count: 0
  slug: auth0-flowactionsendgrid
- name: FlowActionSendgridSendEmail
  property_count: 7
  slug: auth0-flowactionsendgridsendemail
- name: FlowActionSendgridSendEmailParams
  property_count: 3
  slug: auth0-flowactionsendgridsendemailparams
- name: FlowActionSendgridSendEmailParamsPerson
  property_count: 2
  slug: auth0-flowactionsendgridsendemailparamsperson
- name: FlowActionSlack
  property_count: 0
  slug: auth0-flowactionslack
- name: FlowActionSlackPostMessage
  property_count: 7
  slug: auth0-flowactionslackpostmessage
- name: FlowActionSlackPostMessageParams
  property_count: 3
  slug: auth0-flowactionslackpostmessageparams
- name: FlowActionSlackPostMessageParamsAttachment
  property_count: 4
  slug: auth0-flowactionslackpostmessageparamsattachment
- name: FlowActionSlackPostMessageParamsAttachmentField
  property_count: 3
  slug: auth0-flowactionslackpostmessageparamsattachmentfield
- name: FlowActionStripe
  property_count: 0
  slug: auth0-flowactionstripe
- name: FlowActionStripeAddress
  property_count: 6
  slug: auth0-flowactionstripeaddress
- name: FlowActionStripeAddTaxId
  property_count: 7
  slug: auth0-flowactionstripeaddtaxid
- name: FlowActionStripeAddTaxIdParams
  property_count: 4
  slug: auth0-flowactionstripeaddtaxidparams
- name: FlowActionStripeCreateCustomer
  property_count: 7
  slug: auth0-flowactionstripecreatecustomer
- name: FlowActionStripeCreateCustomerParams
  property_count: 9
  slug: auth0-flowactionstripecreatecustomerparams
- name: FlowActionStripeCreatePortalSession
  property_count: 7
  slug: auth0-flowactionstripecreateportalsession
- name: FlowActionStripeCreatePortalSessionParams
  property_count: 3
  slug: auth0-flowactionstripecreateportalsessionparams
- name: FlowActionStripeDeleteTaxId
  property_count: 7
  slug: auth0-flowactionstripedeletetaxid
- name: FlowActionStripeDeleteTaxIdParams
  property_count: 3
  slug: auth0-flowactionstripedeletetaxidparams
- name: FlowActionStripeFindCustomers
  property_count: 7
  slug: auth0-flowactionstripefindcustomers
- name: FlowActionStripeFindCustomersParams
  property_count: 2
  slug: auth0-flowactionstripefindcustomersparams
- name: FlowActionStripeGetCustomer
  property_count: 7
  slug: auth0-flowactionstripegetcustomer
- name: FlowActionStripeGetCustomerParams
  property_count: 2
  slug: auth0-flowactionstripegetcustomerparams
- name: FlowActionStripeMetadata
  property_count: 0
  slug: auth0-flowactionstripemetadata
- name: FlowActionStripeTaxId
  property_count: 2
  slug: auth0-flowactionstripetaxid
- name: FlowActionStripeUpdateCustomer
  property_count: 7
  slug: auth0-flowactionstripeupdatecustomer
- name: FlowActionStripeUpdateCustomerParams
  property_count: 9
  slug: auth0-flowactionstripeupdatecustomerparams
- name: FlowActionTelegram
  property_count: 0
  slug: auth0-flowactiontelegram
- name: FlowActionTelegramSendMessage
  property_count: 7
  slug: auth0-flowactiontelegramsendmessage
- name: FlowActionTelegramSendMessageParams
  property_count: 3
  slug: auth0-flowactiontelegramsendmessageparams
- name: FlowActionTwilio
  property_count: 0
  slug: auth0-flowactiontwilio
- name: FlowActionTwilioMakeCall
  property_count: 7
  slug: auth0-flowactiontwiliomakecall
- name: FlowActionTwilioMakeCallParams
  property_count: 4
  slug: auth0-flowactiontwiliomakecallparams
- name: FlowActionTwilioSendSms
  property_count: 7
  slug: auth0-flowactiontwiliosendsms
- name: FlowActionTwilioSendSmsParams
  property_count: 4
  slug: auth0-flowactiontwiliosendsmsparams
- name: FlowActionWhatsapp
  property_count: 0
  slug: auth0-flowactionwhatsapp
- name: FlowActionWhatsappSendMessage
  property_count: 7
  slug: auth0-flowactionwhatsappsendmessage
- name: FlowActionWhatsappSendMessageParams
  property_count: 5
  slug: auth0-flowactionwhatsappsendmessageparams
- name: FlowActionWhatsappSendMessageParamsPayload
  property_count: 0
  slug: auth0-flowactionwhatsappsendmessageparamspayload
- name: FlowActionWhatsappSendMessageParamsPayloadObject
  property_count: 0
  slug: auth0-flowactionwhatsappsendmessageparamspayloadobject
- name: FlowActionXml
  property_count: 0
  slug: auth0-flowactionxml
- name: FlowActionXmlParseXml
  property_count: 7
  slug: auth0-flowactionxmlparsexml
- name: FlowActionXmlParseXmlParams
  property_count: 1
  slug: auth0-flowactionxmlparsexmlparams
- name: FlowActionXmlSerializeXml
  property_count: 7
  slug: auth0-flowactionxmlserializexml
- name: FlowActionXmlSerializeXmlParams
  property_count: 1
  slug: auth0-flowactionxmlserializexmlparams
- name: FlowActionXmlSerializeXmlParamsObject
  property_count: 0
  slug: auth0-flowactionxmlserializexmlparamsobject
- name: FlowActionXmlSerializeXmlParamsObjectObject
  property_count: 0
  slug: auth0-flowactionxmlserializexmlparamsobjectobject
- name: FlowActionZapier
  property_count: 0
  slug: auth0-flowactionzapier
- name: FlowActionZapierTriggerWebhook
  property_count: 7
  slug: auth0-flowactionzapiertriggerwebhook
- name: FlowActionZapierTriggerWebhookParams
  property_count: 2
  slug: auth0-flowactionzapiertriggerwebhookparams
- name: FlowExecutionDebug
  property_count: 0
  slug: auth0-flowexecutiondebug
- name: FlowExecutionSummary
  property_count: 8
  slug: auth0-flowexecutionsummary
- name: FlowSummary
  property_count: 5
  slug: auth0-flowsummary
- name: FlowsVaultConnectionAppIdActivecampaignEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidactivecampaignenum
- name: FlowsVaultConnectionAppIdAirtableEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidairtableenum
- name: FlowsVaultConnectionAppIdAuth0Enum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidauth0enum
- name: FlowsVaultConnectionAppIdBigqueryEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidbigqueryenum
- name: FlowsVaultConnectionAppIdClearbitEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidclearbitenum
- name: FlowsVaultConnectionAppIdDocusignEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappiddocusignenum
- name: FlowsVaultConnectionAppIdGoogleSheetsEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidgooglesheetsenum
- name: FlowsVaultConnectionAppIdHttpEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidhttpenum
- name: FlowsVaultConnectionAppIdHubspotEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidhubspotenum
- name: FlowsVaultConnectionAppIdJwtEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidjwtenum
- name: FlowsVaultConnectionAppIdMailchimpEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidmailchimpenum
- name: FlowsVaultConnectionAppIdMailjetEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidmailjetenum
- name: FlowsVaultConnectionAppIdPipedriveEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidpipedriveenum
- name: FlowsVaultConnectionAppIdSalesforceEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidsalesforceenum
- name: FlowsVaultConnectionAppIdSendgridEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidsendgridenum
- name: FlowsVaultConnectionAppIdSlackEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidslackenum
- name: FlowsVaultConnectionAppIdStripeEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidstripeenum
- name: FlowsVaultConnectionAppIdTelegramEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidtelegramenum
- name: FlowsVaultConnectionAppIdTwilioEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidtwilioenum
- name: FlowsVaultConnectionAppIdWhatsappEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidwhatsappenum
- name: FlowsVaultConnectionAppIdZapierEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionappidzapierenum
- name: FlowsVaultConnectionHttpApiKeySetup
  property_count: 4
  slug: auth0-flowsvaultconnectionhttpapikeysetup
- name: FlowsVaultConnectionHttpApiKeySetupInEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionhttpapikeysetupinenum
- name: FlowsVaultConnectionHttpBasicAuthSetup
  property_count: 3
  slug: auth0-flowsvaultconnectionhttpbasicauthsetup
- name: FlowsVaultConnectionHttpOauthClientCredentialsSetup
  property_count: 7
  slug: auth0-flowsvaultconnectionhttpoauthclientcredentialssetup
- name: FlowsVaultConnectionSetupTypeApiKeyEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionsetuptypeapikeyenum
- name: FlowsVaultConnectionSetupTypeBasicAuthEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionsetuptypebasicauthenum
- name: FlowsVaultConnectionSetupTypeOauthClientCredentialsEnum
  property_count: 0
  slug: auth0-flowsvaultconnectionsetuptypeoauthclientcredentialsenum
- name: FlowsVaultConnectionSummary
  property_count: 9
  slug: auth0-flowsvaultconnectionsummary
- name: FlowsVaultConnectioSetupApiKey
  property_count: 2
  slug: auth0-flowsvaultconnectiosetupapikey
- name: FlowsVaultConnectioSetupApiKeyWithBaseUrl
  property_count: 3
  slug: auth0-flowsvaultconnectiosetupapikeywithbaseurl
- name: FlowsVaultConnectioSetupBigqueryOauthJwt
  property_count: 4
  slug: auth0-flowsvaultconnectiosetupbigqueryoauthjwt
- name: FlowsVaultConnectioSetupHttpBearer
  property_count: 2
  slug: auth0-flowsvaultconnectiosetuphttpbearer
- name: FlowsVaultConnectioSetupJwt
  property_count: 2
  slug: auth0-flowsvaultconnectiosetupjwt
- name: FlowsVaultConnectioSetupJwtAlgorithmEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetupjwtalgorithmenum
- name: FlowsVaultConnectioSetupMailjetApiKey
  property_count: 3
  slug: auth0-flowsvaultconnectiosetupmailjetapikey
- name: FlowsVaultConnectioSetupOauthApp
  property_count: 5
  slug: auth0-flowsvaultconnectiosetupoauthapp
- name: FlowsVaultConnectioSetupOauthCode
  property_count: 2
  slug: auth0-flowsvaultconnectiosetupoauthcode
- name: FlowsVaultConnectioSetupSecretApiKey
  property_count: 2
  slug: auth0-flowsvaultconnectiosetupsecretapikey
- name: FlowsVaultConnectioSetupStripeKeyPair
  property_count: 3
  slug: auth0-flowsvaultconnectiosetupstripekeypair
- name: FlowsVaultConnectioSetupToken
  property_count: 2
  slug: auth0-flowsvaultconnectiosetuptoken
- name: FlowsVaultConnectioSetupTwilioApiKey
  property_count: 3
  slug: auth0-flowsvaultconnectiosetuptwilioapikey
- name: FlowsVaultConnectioSetupTypeApiKeyEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypeapikeyenum
- name: FlowsVaultConnectioSetupTypeBearerEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypebearerenum
- name: FlowsVaultConnectioSetupTypeJwtEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypejwtenum
- name: FlowsVaultConnectioSetupTypeKeyPairEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypekeypairenum
- name: FlowsVaultConnectioSetupTypeOauthAppEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypeoauthappenum
- name: FlowsVaultConnectioSetupTypeOauthCodeEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypeoauthcodeenum
- name: FlowsVaultConnectioSetupTypeOauthJwtEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypeoauthjwtenum
- name: FlowsVaultConnectioSetupTypeTokenEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypetokenenum
- name: FlowsVaultConnectioSetupTypeWebhookEnum
  property_count: 0
  slug: auth0-flowsvaultconnectiosetuptypewebhookenum
- name: FlowsVaultConnectioSetupWebhook
  property_count: 2
  slug: auth0-flowsvaultconnectiosetupwebhook
- name: Auth0 Form
  property_count: 0
  slug: auth0-form
- name: FormBlock
  property_count: 0
  slug: auth0-formblock
- name: FormBlockDivider
  property_count: 4
  slug: auth0-formblockdivider
- name: FormBlockDividerConfig
  property_count: 1
  slug: auth0-formblockdividerconfig
- name: FormBlockHtml
  property_count: 4
  slug: auth0-formblockhtml
- name: FormBlockHtmlConfig
  property_count: 1
  slug: auth0-formblockhtmlconfig
- name: FormBlockImage
  property_count: 4
  slug: auth0-formblockimage
- name: FormBlockImageConfig
  property_count: 3
  slug: auth0-formblockimageconfig
- name: FormBlockImageConfigPositionEnum
  property_count: 0
  slug: auth0-formblockimageconfigpositionenum
- name: FormBlockJumpButton
  property_count: 4
  slug: auth0-formblockjumpbutton
- name: FormBlockJumpButtonConfig
  property_count: 3
  slug: auth0-formblockjumpbuttonconfig
- name: FormBlockJumpButtonConfigStyle
  property_count: 1
  slug: auth0-formblockjumpbuttonconfigstyle
- name: FormBlockNextButton
  property_count: 4
  slug: auth0-formblocknextbutton
- name: FormBlockNextButtonConfig
  property_count: 1
  slug: auth0-formblocknextbuttonconfig
- name: FormBlockPreviousButton
  property_count: 4
  slug: auth0-formblockpreviousbutton
- name: FormBlockPreviousButtonConfig
  property_count: 1
  slug: auth0-formblockpreviousbuttonconfig
- name: FormBlockResendButton
  property_count: 4
  slug: auth0-formblockresendbutton
- name: FormBlockResendButtonConfig
  property_count: 7
  slug: auth0-formblockresendbuttonconfig
- name: FormBlockResendButtonConfigTextAlignmentEnum
  property_count: 0
  slug: auth0-formblockresendbuttonconfigtextalignmentenum
- name: FormBlockRichText
  property_count: 4
  slug: auth0-formblockrichtext
- name: FormBlockRichTextConfig
  property_count: 1
  slug: auth0-formblockrichtextconfig
- name: FormBlockTypeDividerConst
  property_count: 0
  slug: auth0-formblocktypedividerconst
- name: FormBlockTypeHtmlConst
  property_count: 0
  slug: auth0-formblocktypehtmlconst
- name: FormBlockTypeImageConst
  property_count: 0
  slug: auth0-formblocktypeimageconst
- name: FormBlockTypeJumpButtonConst
  property_count: 0
  slug: auth0-formblocktypejumpbuttonconst
- name: FormBlockTypeNextButtonConst
  property_count: 0
  slug: auth0-formblocktypenextbuttonconst
- name: FormBlockTypePreviousButtonConst
  property_count: 0
  slug: auth0-formblocktypepreviousbuttonconst
- name: FormBlockTypeResendButtonConst
  property_count: 0
  slug: auth0-formblocktyperesendbuttonconst
- name: FormBlockTypeRichTextConst
  property_count: 0
  slug: auth0-formblocktyperichtextconst
- name: FormComponent
  property_count: 0
  slug: auth0-formcomponent
- name: FormComponentCategoryBlockConst
  property_count: 0
  slug: auth0-formcomponentcategoryblockconst
- name: FormComponentCategoryFieldConst
  property_count: 0
  slug: auth0-formcomponentcategoryfieldconst
- name: FormComponentCategoryWidgetConst
  property_count: 0
  slug: auth0-formcomponentcategorywidgetconst
- name: FormEndingNode
  property_count: 4
  slug: auth0-formendingnode
- name: FormEndingNodeAfterSubmit
  property_count: 1
  slug: auth0-formendingnodeaftersubmit
- name: FormEndingNodeId
  property_count: 0
  slug: auth0-formendingnodeid
- name: FormEndingNodeNullable
  property_count: 0
  slug: auth0-formendingnodenullable
- name: FormEndingNodeRedirection
  property_count: 2
  slug: auth0-formendingnoderedirection
- name: FormEndingNodeResumeFlowTrueConst
  property_count: 0
  slug: auth0-formendingnoderesumeflowtrueconst
- name: FormField
  property_count: 0
  slug: auth0-formfield
- name: FormFieldBoolean
  property_count: 8
  slug: auth0-formfieldboolean
- name: FormFieldBooleanConfig
  property_count: 2
  slug: auth0-formfieldbooleanconfig
- name: FormFieldBooleanConfigOptions
  property_count: 2
  slug: auth0-formfieldbooleanconfigoptions
- name: FormFieldCards
  property_count: 8
  slug: auth0-formfieldcards
- name: FormFieldCardsConfig
  property_count: 4
  slug: auth0-formfieldcardsconfig
- name: FormFieldCardsConfigOption
  property_count: 3
  slug: auth0-formfieldcardsconfigoption
- name: FormFieldChoice
  property_count: 8
  slug: auth0-formfieldchoice
- name: FormFieldChoiceConfig
  property_count: 4
  slug: auth0-formfieldchoiceconfig
- name: FormFieldChoiceConfigAllowOther
  property_count: 3
  slug: auth0-formfieldchoiceconfigallowother
- name: FormFieldChoiceConfigAllowOtherEnabledTrueEnum
  property_count: 0
  slug: auth0-formfieldchoiceconfigallowotherenabledtrueenum
- name: FormFieldChoiceConfigOption
  property_count: 2
  slug: auth0-formfieldchoiceconfigoption
- name: FormFieldCustom
  property_count: 8
  slug: auth0-formfieldcustom
- name: FormFieldCustomConfig
  property_count: 4
  slug: auth0-formfieldcustomconfig
- name: FormFieldCustomConfigParams
  property_count: 0
  slug: auth0-formfieldcustomconfigparams
- name: FormFieldCustomConfigSchema
  property_count: 0
  slug: auth0-formfieldcustomconfigschema
- name: FormFieldDate
  property_count: 8
  slug: auth0-formfielddate
- name: FormFieldDateConfig
  property_count: 2
  slug: auth0-formfielddateconfig
- name: FormFieldDateConfigFormatEnum
  property_count: 0
  slug: auth0-formfielddateconfigformatenum
- name: FormFieldDropdown
  property_count: 8
  slug: auth0-formfielddropdown
- name: FormFieldDropdownConfig
  property_count: 4
  slug: auth0-formfielddropdownconfig
- name: FormFieldDropdownConfigOption
  property_count: 2
  slug: auth0-formfielddropdownconfigoption
- name: FormFieldEmail
  property_count: 8
  slug: auth0-formfieldemail
- name: FormFieldEmailConfig
  property_count: 2
  slug: auth0-formfieldemailconfig
- name: FormFieldFile
  property_count: 8
  slug: auth0-formfieldfile
- name: FormFieldFileConfig
  property_count: 6
  slug: auth0-formfieldfileconfig
- name: FormFieldFileConfigCategoryEnum
  property_count: 0
  slug: auth0-formfieldfileconfigcategoryenum
- name: FormFieldFileConfigStorage
  property_count: 1
  slug: auth0-formfieldfileconfigstorage
- name: FormFieldFileConfigStorageTypeEnum
  property_count: 0
  slug: auth0-formfieldfileconfigstoragetypeenum
- name: FormFieldLegal
  property_count: 8
  slug: auth0-formfieldlegal
- name: FormFieldLegalConfig
  property_count: 1
  slug: auth0-formfieldlegalconfig
- name: FormFieldNumber
  property_count: 8
  slug: auth0-formfieldnumber
- name: FormFieldNumberConfig
  property_count: 4
  slug: auth0-formfieldnumberconfig
- name: FormFieldPassword
  property_count: 8
  slug: auth0-formfieldpassword
- name: FormFieldPasswordConfig
  property_count: 7
  slug: auth0-formfieldpasswordconfig
- name: FormFieldPasswordConfigHashEnum
  property_count: 0
  slug: auth0-formfieldpasswordconfighashenum
- name: FormFieldPayment
  property_count: 8
  slug: auth0-formfieldpayment
- name: FormFieldPaymentConfig
  property_count: 5
  slug: auth0-formfieldpaymentconfig
- name: FormFieldPaymentConfigCharge
  property_count: 0
  slug: auth0-formfieldpaymentconfigcharge
- name: FormFieldPaymentConfigChargeOneOff
  property_count: 2
  slug: auth0-formfieldpaymentconfigchargeoneoff
- name: FormFieldPaymentConfigChargeOneOffCurrencyEnum
  property_count: 0
  slug: auth0-formfieldpaymentconfigchargeoneoffcurrencyenum
- name: FormFieldPaymentConfigChargeOneOffOneOff
  property_count: 2
  slug: auth0-formfieldpaymentconfigchargeoneoffoneoff
- name: FormFieldPaymentConfigChargeOneOffOneOffAmount
  property_count: 0
  slug: auth0-formfieldpaymentconfigchargeoneoffoneoffamount
- name: FormFieldPaymentConfigChargeTypeOneOffConst
  property_count: 0
  slug: auth0-formfieldpaymentconfigchargetypeoneoffconst
- name: FormFieldPaymentConfigChargeTypeSubscriptionConst
  property_count: 0
  slug: auth0-formfieldpaymentconfigchargetypesubscriptionconst
- name: FormFieldPaymentConfigCredentials
  property_count: 2
  slug: auth0-formfieldpaymentconfigcredentials
- name: FormFieldPaymentConfigCustomer
  property_count: 0
  slug: auth0-formfieldpaymentconfigcustomer
- name: FormFieldPaymentConfigFieldProperties
  property_count: 2
  slug: auth0-formfieldpaymentconfigfieldproperties
- name: FormFieldPaymentConfigFields
  property_count: 4
  slug: auth0-formfieldpaymentconfigfields
- name: FormFieldPaymentConfigProviderEnum
  property_count: 0
  slug: auth0-formfieldpaymentconfigproviderenum
- name: FormFieldPaymentConfigSubscription
  property_count: 0
  slug: auth0-formfieldpaymentconfigsubscription
- name: FormFieldSocial
  property_count: 8
  slug: auth0-formfieldsocial
- name: FormFieldSocialConfig
  property_count: 0
  slug: auth0-formfieldsocialconfig
- name: FormFieldTel
  property_count: 8
  slug: auth0-formfieldtel
- name: FormFieldTelConfig
  property_count: 6
  slug: auth0-formfieldtelconfig
- name: FormFieldTelConfigStrings
  property_count: 1
  slug: auth0-formfieldtelconfigstrings
- name: FormFieldText
  property_count: 8
  slug: auth0-formfieldtext
- name: FormFieldTextConfig
  property_count: 5
  slug: auth0-formfieldtextconfig
- name: FormFieldTypeBooleanConst
  property_count: 0
  slug: auth0-formfieldtypebooleanconst
- name: FormFieldTypeCardsConst
  property_count: 0
  slug: auth0-formfieldtypecardsconst
- name: FormFieldTypeChoiceConst
  property_count: 0
  slug: auth0-formfieldtypechoiceconst
- name: FormFieldTypeCustomConst
  property_count: 0
  slug: auth0-formfieldtypecustomconst
- name: FormFieldTypeDateConst
  property_count: 0
  slug: auth0-formfieldtypedateconst
- name: FormFieldTypeDropdownConst
  property_count: 0
  slug: auth0-formfieldtypedropdownconst
- name: FormFieldTypeEmailConst
  property_count: 0
  slug: auth0-formfieldtypeemailconst
- name: FormFieldTypeFileConst
  property_count: 0
  slug: auth0-formfieldtypefileconst
- name: FormFieldTypeLegalConst
  property_count: 0
  slug: auth0-formfieldtypelegalconst
- name: FormFieldTypeNumberConst
  property_count: 0
  slug: auth0-formfieldtypenumberconst
- name: FormFieldTypePasswordConst
  property_count: 0
  slug: auth0-formfieldtypepasswordconst
- name: FormFieldTypePaymentConst
  property_count: 0
  slug: auth0-formfieldtypepaymentconst
- name: FormFieldTypeSocialConst
  property_count: 0
  slug: auth0-formfieldtypesocialconst
- name: FormFieldTypeTelConst
  property_count: 0
  slug: auth0-formfieldtypetelconst
- name: FormFieldTypeTextConst
  property_count: 0
  slug: auth0-formfieldtypetextconst
- name: FormFieldTypeUrlConst
  property_count: 0
  slug: auth0-formfieldtypeurlconst
- name: FormFieldUrl
  property_count: 8
  slug: auth0-formfieldurl
- name: FormFieldUrlConfig
  property_count: 2
  slug: auth0-formfieldurlconfig
- name: FormFlow
  property_count: 5
  slug: auth0-formflow
- name: FormFlowConfig
  property_count: 2
  slug: auth0-formflowconfig
- name: FormHiddenField
  property_count: 2
  slug: auth0-formhiddenfield
- name: FormLanguages
  property_count: 2
  slug: auth0-formlanguages
- name: FormLanguagesNullable
  property_count: 0
  slug: auth0-formlanguagesnullable
- name: FormMessages
  property_count: 2
  slug: auth0-formmessages
- name: FormMessagesCustom
  property_count: 0
  slug: auth0-formmessagescustom
- name: FormMessagesError
  property_count: 0
  slug: auth0-formmessageserror
- name: FormMessagesNullable
  property_count: 0
  slug: auth0-formmessagesnullable
- name: FormNode
  property_count: 0
  slug: auth0-formnode
- name: FormNodeCoordinates
  property_count: 2
  slug: auth0-formnodecoordinates
- name: FormNodeList
  property_count: 0
  slug: auth0-formnodelist
- name: FormNodeListNullable
  property_count: 0
  slug: auth0-formnodelistnullable
- name: FormNodePointer
  property_count: 0
  slug: auth0-formnodepointer
- name: FormNodeTypeFlowConst
  property_count: 0
  slug: auth0-formnodetypeflowconst
- name: FormNodeTypeRouterConst
  property_count: 0
  slug: auth0-formnodetyperouterconst
- name: FormNodeTypeStepConst
  property_count: 0
  slug: auth0-formnodetypestepconst
- name: FormRouter
  property_count: 5
  slug: auth0-formrouter
- name: FormRouterConfig
  property_count: 2
  slug: auth0-formrouterconfig
- name: FormRouterRule
  property_count: 4
  slug: auth0-formrouterrule
- name: FormsRequestParametersHydrateEnum
  property_count: 0
  slug: auth0-formsrequestparametershydrateenum
- name: FormStartNode
  property_count: 3
  slug: auth0-formstartnode
- name: FormStartNodeNullable
  property_count: 0
  slug: auth0-formstartnodenullable
- name: FormStep
  property_count: 5
  slug: auth0-formstep
- name: FormStepComponentList
  property_count: 0
  slug: auth0-formstepcomponentlist
- name: FormStepConfig
  property_count: 2
  slug: auth0-formstepconfig
- name: FormStyle
  property_count: 1
  slug: auth0-formstyle
- name: FormStyleNullable
  property_count: 0
  slug: auth0-formstylenullable
- name: FormSummary
  property_count: 6
  slug: auth0-formsummary
- name: FormTranslations
  property_count: 0
  slug: auth0-formtranslations
- name: FormTranslationsNullable
  property_count: 0
  slug: auth0-formtranslationsnullable
- name: FormWidget
  property_count: 0
  slug: auth0-formwidget
- name: FormWidgetAuth0VerifiableCredentials
  property_count: 8
  slug: auth0-formwidgetauth0verifiablecredentials
- name: FormWidgetAuth0VerifiableCredentialsConfig
  property_count: 6
  slug: auth0-formwidgetauth0verifiablecredentialsconfig
- name: FormWidgetGMapsAddress
  property_count: 8
  slug: auth0-formwidgetgmapsaddress
- name: FormWidgetGMapsAddressConfig
  property_count: 1
  slug: auth0-formwidgetgmapsaddressconfig
- name: FormWidgetRecaptcha
  property_count: 8
  slug: auth0-formwidgetrecaptcha
- name: FormWidgetRecaptchaConfig
  property_count: 2
  slug: auth0-formwidgetrecaptchaconfig
- name: FormWidgetTypeAuth0VerifiableCredentialsConst
  property_count: 0
  slug: auth0-formwidgettypeauth0verifiablecredentialsconst
- name: FormWidgetTypeGMapsAddressConst
  property_count: 0
  slug: auth0-formwidgettypegmapsaddressconst
- name: FormWidgetTypeRecaptchaConst
  property_count: 0
  slug: auth0-formwidgettyperecaptchaconst
- name: GetActionResponseContent
  property_count: 17
  slug: auth0-get-action-response-content
- name: GetActionVersionResponseContent
  property_count: 16
  slug: auth0-get-action-version-response-content
- name: GetActiveUsersCountStatsResponseContent
  property_count: 0
  slug: auth0-get-active-users-count-stats-response-content
- name: GetAculResponseContent
  property_count: 9
  slug: auth0-get-acul-response-content
- name: GetBrandingDefaultThemeResponseContent
  property_count: 8
  slug: auth0-get-branding-default-theme-response-content
- name: GetBrandingPhoneProviderResponseContent
  property_count: 8
  slug: auth0-get-branding-phone-provider-response-content
- name: GetBrandingThemeResponseContent
  property_count: 8
  slug: auth0-get-branding-theme-response-content
- name: GetBreachedPasswordDetectionSettingsResponseContent
  property_count: 5
  slug: auth0-get-breached-password-detection-settings-response-content
- name: GetBruteForceSettingsResponseContent
  property_count: 6
  slug: auth0-get-brute-force-settings-response-content
- name: GetClientGrantResponseContent
  property_count: 11
  slug: auth0-get-client-grant-response-content
- name: GetClientResponseContent
  property_count: 70
  slug: auth0-get-client-response-content
- name: GetConfiguration response - PDP metadata per AuthZEN spec
  property_count: 8
  slug: auth0-get-configuration-response
- name: GetConnectionProfileResponseContent
  property_count: 9
  slug: auth0-get-connection-profile-response-content
- name: GetConnectionProfileTemplateResponseContent
  property_count: 3
  slug: auth0-get-connection-profile-template-response-content
- name: GetConnectionResponseContent
  property_count: 14
  slug: auth0-get-connection-response-content
- name: GetCustomDomainResponseContent
  property_count: 13
  slug: auth0-get-custom-domain-response-content
- name: GetEmailProviderResponseContent
  property_count: 5
  slug: auth0-get-email-provider-response-content
- name: GetEmailTemplateResponseContent
  property_count: 9
  slug: auth0-get-email-template-response-content
- name: GetEventStreamDeliveryHistoryResponseContent
  property_count: 6
  slug: auth0-get-event-stream-delivery-history-response-content
- name: GetFlowExecutionResponseContent
  property_count: 9
  slug: auth0-get-flow-execution-response-content
- name: GetFlowsVaultConnectionResponseContent
  property_count: 10
  slug: auth0-get-flows-vault-connection-response-content
- name: GetFormResponseContent
  property_count: 13
  slug: auth0-get-form-response-content
- name: GetGroupMembersResponseContent
  property_count: 2
  slug: auth0-get-group-members-response-content
- name: GetGroupResponseContent
  property_count: 7
  slug: auth0-get-group-response-content
- name: GetGuardianFactorsProviderSnsResponseContent
  property_count: 5
  slug: auth0-get-guardian-factors-provider-sns-response-content
- name: GetGuardianSettingsResponseContent
  property_count: 4
  slug: auth0-get-guardian-settings-response-content
- name: GetHookResponseContent
  property_count: 6
  slug: auth0-get-hook-response-content
- name: GetJobGenericErrorResponseContent
  property_count: 6
  slug: auth0-get-job-generic-error-response-content
- name: GetJobResponseContent
  property_count: 11
  slug: auth0-get-job-response-content
- name: GetLogResponseContent
  property_count: 21
  slug: auth0-get-log-response-content
- name: GetLogStreamResponseContent
  property_count: 0
  slug: auth0-get-log-stream-response-content
- name: GetNetworkAclsResponseContent
  property_count: 7
  slug: auth0-get-network-acls-response-content
- name: GetOrganizationAllConnectionResponseContent
  property_count: 8
  slug: auth0-get-organization-all-connection-response-content
- name: GetOrganizationInvitationResponseContent
  property_count: 13
  slug: auth0-get-organization-invitation-response-content
- name: GetRefreshTokenResponseContent
  property_count: 12
  slug: auth0-get-refresh-token-response-content
- name: GetRefreshTokensPaginatedResponseContent
  property_count: 2
  slug: auth0-get-refresh-tokens-paginated-response-content
- name: GetResourceServerResponseContent
  property_count: 21
  slug: auth0-get-resource-server-response-content
- name: GetRiskAssessmentsSettingsNewDeviceResponseContent
  property_count: 1
  slug: auth0-get-risk-assessments-settings-new-device-response-content
- name: GetRiskAssessmentsSettingsResponseContent
  property_count: 1
  slug: auth0-get-risk-assessments-settings-response-content
- name: GetRuleResponseContent
  property_count: 6
  slug: auth0-get-rule-response-content
- name: GetSelfServiceProfileResponseContent
  property_count: 9
  slug: auth0-get-self-service-profile-response-content
- name: GetSessionResponseContent
  property_count: 13
  slug: auth0-get-session-response-content
- name: GetSettingsResponseContent
  property_count: 3
  slug: auth0-get-settings-response-content
- name: GetSigningKeysResponseContent
  property_count: 12
  slug: auth0-get-signing-keys-response-content
- name: GetStoreResponse
  property_count: 5
  slug: auth0-get-store-response
- name: GetSupplementalSignalsResponseContent
  property_count: 1
  slug: auth0-get-supplemental-signals-response-content
- name: GetTenantSettingsResponseContent
  property_count: 37
  slug: auth0-get-tenant-settings-response-content
- name: GetTokenExchangeProfileResponseContent
  property_count: 7
  slug: auth0-get-token-exchange-profile-response-content
- name: GetUserAttributeProfileResponseContent
  property_count: 4
  slug: auth0-get-user-attribute-profile-response-content
- name: GetUserAttributeProfileTemplateResponseContent
  property_count: 3
  slug: auth0-get-user-attribute-profile-template-response-content
- name: GetUserAuthenticationMethodResponseContent
  property_count: 20
  slug: auth0-get-user-authentication-method-response-content
- name: GetUserResponseContent
  property_count: 21
  slug: auth0-get-user-response-content
- name: GetActionExecutionResponseContent
  property_count: 6
  slug: auth0-getactionexecutionresponsecontent
- name: GetActionModuleActionsResponseContent
  property_count: 4
  slug: auth0-getactionmoduleactionsresponsecontent
- name: GetActionModuleResponseContent
  property_count: 11
  slug: auth0-getactionmoduleresponsecontent
- name: GetActionModulesResponseContent
  property_count: 4
  slug: auth0-getactionmodulesresponsecontent
- name: GetActionModuleVersionResponseContent
  property_count: 7
  slug: auth0-getactionmoduleversionresponsecontent
- name: GetActionModuleVersionsResponseContent
  property_count: 4
  slug: auth0-getactionmoduleversionsresponsecontent
- name: GetActionResponseContent
  property_count: 17
  slug: auth0-getactionresponsecontent
- name: GetActionVersionResponseContent
  property_count: 16
  slug: auth0-getactionversionresponsecontent
- name: GetActiveUsersCountStatsResponseContent
  property_count: 0
  slug: auth0-getactiveuserscountstatsresponsecontent
- name: GetAculResponseContent
  property_count: 9
  slug: auth0-getaculresponsecontent
- name: GetAttackProtectionCaptchaResponseContent
  property_count: 8
  slug: auth0-getattackprotectioncaptcharesponsecontent
- name: GetBotDetectionSettingsResponseContent
  property_count: 6
  slug: auth0-getbotdetectionsettingsresponsecontent
- name: GetBrandingDefaultThemeResponseContent
  property_count: 7
  slug: auth0-getbrandingdefaultthemeresponsecontent
- name: GetBrandingPhoneProviderResponseContent
  property_count: 8
  slug: auth0-getbrandingphoneproviderresponsecontent
- name: GetBrandingResponseContent
  property_count: 5
  slug: auth0-getbrandingresponsecontent
- name: GetBrandingThemeResponseContent
  property_count: 7
  slug: auth0-getbrandingthemeresponsecontent
- name: GetBreachedPasswordDetectionSettingsResponseContent
  property_count: 5
  slug: auth0-getbreachedpassworddetectionsettingsresponsecontent
- name: GetBruteForceSettingsResponseContent
  property_count: 5
  slug: auth0-getbruteforcesettingsresponsecontent
- name: GetClientCredentialResponseContent
  property_count: 10
  slug: auth0-getclientcredentialresponsecontent
- name: GetClientGrantResponseContent
  property_count: 11
  slug: auth0-getclientgrantresponsecontent
- name: GetClientResponseContent
  property_count: 61
  slug: auth0-getclientresponsecontent
- name: GetConnectionEnabledClientsResponseContent
  property_count: 2
  slug: auth0-getconnectionenabledclientsresponsecontent
- name: GetConnectionProfileResponseContent
  property_count: 7
  slug: auth0-getconnectionprofileresponsecontent
- name: GetConnectionProfileTemplateResponseContent
  property_count: 3
  slug: auth0-getconnectionprofiletemplateresponsecontent
- name: GetConnectionResponseContent
  property_count: 12
  slug: auth0-getconnectionresponsecontent
- name: GetCustomDomainResponseContent
  property_count: 13
  slug: auth0-getcustomdomainresponsecontent
- name: GetCustomSigningKeysResponseContent
  property_count: 1
  slug: auth0-getcustomsigningkeysresponsecontent
- name: GetCustomTextsByLanguageResponseContent
  property_count: 0
  slug: auth0-getcustomtextsbylanguageresponsecontent
- name: GetDefaultCanonicalDomainResponseContent
  property_count: 1
  slug: auth0-getdefaultcanonicaldomainresponsecontent
- name: GetDefaultCustomDomainResponseContent
  property_count: 13
  slug: auth0-getdefaultcustomdomainresponsecontent
- name: GetDefaultDomainResponseContent
  property_count: 0
  slug: auth0-getdefaultdomainresponsecontent
- name: GetDirectoryProvisioningDefaultMappingResponseContent
  property_count: 1
  slug: auth0-getdirectoryprovisioningdefaultmappingresponsecontent
- name: GetDirectoryProvisioningResponseContent
  property_count: 11
  slug: auth0-getdirectoryprovisioningresponsecontent
- name: GetEmailProviderResponseContent
  property_count: 5
  slug: auth0-getemailproviderresponsecontent
- name: GetEmailTemplateResponseContent
  property_count: 9
  slug: auth0-getemailtemplateresponsecontent
- name: GetEncryptionKeyResponseContent
  property_count: 7
  slug: auth0-getencryptionkeyresponsecontent
- name: GetEventStreamDeliveryHistoryResponseContent
  property_count: 6
  slug: auth0-geteventstreamdeliveryhistoryresponsecontent
- name: GetEventStreamResponseContent
  property_count: 0
  slug: auth0-geteventstreamresponsecontent
- name: GetFlowExecutionRequestParametersHydrateEnum
  property_count: 0
  slug: auth0-getflowexecutionrequestparametershydrateenum
- name: GetFlowExecutionResponseContent
  property_count: 9
  slug: auth0-getflowexecutionresponsecontent
- name: GetFlowRequestParametersHydrateEnum
  property_count: 0
  slug: auth0-getflowrequestparametershydrateenum
- name: GetFlowResponseContent
  property_count: 6
  slug: auth0-getflowresponsecontent
- name: GetFlowsExecutionsResponseContent
  property_count: 0
  slug: auth0-getflowsexecutionsresponsecontent
- name: GetFlowsVaultConnectionResponseContent
  property_count: 10
  slug: auth0-getflowsvaultconnectionresponsecontent
- name: GetFormResponseContent
  property_count: 13
  slug: auth0-getformresponsecontent
- name: GetGroupMembersResponseContent
  property_count: 2
  slug: auth0-getgroupmembersresponsecontent
- name: GetGroupResponseContent
  property_count: 7
  slug: auth0-getgroupresponsecontent
- name: GetGuardianEnrollmentResponseContent
  property_count: 7
  slug: auth0-getguardianenrollmentresponsecontent
- name: GetGuardianFactorDuoSettingsResponseContent
  property_count: 3
  slug: auth0-getguardianfactorduosettingsresponsecontent
- name: GetGuardianFactorPhoneMessageTypesResponseContent
  property_count: 1
  slug: auth0-getguardianfactorphonemessagetypesresponsecontent
- name: GetGuardianFactorPhoneTemplatesResponseContent
  property_count: 2
  slug: auth0-getguardianfactorphonetemplatesresponsecontent
- name: GetGuardianFactorSmsTemplatesResponseContent
  property_count: 2
  slug: auth0-getguardianfactorsmstemplatesresponsecontent
- name: GetGuardianFactorsProviderApnsResponseContent
  property_count: 3
  slug: auth0-getguardianfactorsproviderapnsresponsecontent
- name: GetGuardianFactorsProviderPhoneResponseContent
  property_count: 1
  slug: auth0-getguardianfactorsproviderphoneresponsecontent
- name: GetGuardianFactorsProviderPhoneTwilioResponseContent
  property_count: 4
  slug: auth0-getguardianfactorsproviderphonetwilioresponsecontent
- name: GetGuardianFactorsProviderPushNotificationResponseContent
  property_count: 1
  slug: auth0-getguardianfactorsproviderpushnotificationresponsecontent
- name: GetGuardianFactorsProviderSmsResponseContent
  property_count: 1
  slug: auth0-getguardianfactorsprovidersmsresponsecontent
- name: GetGuardianFactorsProviderSmsTwilioResponseContent
  property_count: 4
  slug: auth0-getguardianfactorsprovidersmstwilioresponsecontent
- name: GetGuardianFactorsProviderSnsResponseContent
  property_count: 5
  slug: auth0-getguardianfactorsprovidersnsresponsecontent
- name: GetHookResponseContent
  property_count: 6
  slug: auth0-gethookresponsecontent
- name: GetHookSecretResponseContent
  property_count: 0
  slug: auth0-gethooksecretresponsecontent
- name: GetJobErrorResponseContent
  property_count: 2
  slug: auth0-getjoberrorresponsecontent
- name: GetJobGenericErrorResponseContent
  property_count: 6
  slug: auth0-getjobgenericerrorresponsecontent
- name: GetJobImportUserError
  property_count: 3
  slug: auth0-getjobimportusererror
- name: GetJobResponseContent
  property_count: 11
  slug: auth0-getjobresponsecontent
- name: GetJobSummary
  property_count: 4
  slug: auth0-getjobsummary
- name: GetJobUserError
  property_count: 0
  slug: auth0-getjobusererror
- name: GetLogResponseContent
  property_count: 21
  slug: auth0-getlogresponsecontent
- name: GetLogStreamResponseContent
  property_count: 0
  slug: auth0-getlogstreamresponsecontent
- name: GetNetworkAclsResponseContent
  property_count: 7
  slug: auth0-getnetworkaclsresponsecontent
- name: GetOrganizationAllConnectionResponseContent
  property_count: 8
  slug: auth0-getorganizationallconnectionresponsecontent
- name: GetOrganizationByNameResponseContent
  property_count: 6
  slug: auth0-getorganizationbynameresponsecontent
- name: GetOrganizationConnectionResponseContent
  property_count: 5
  slug: auth0-getorganizationconnectionresponsecontent
- name: GetOrganizationDiscoveryDomainByNameResponseContent
  property_count: 6
  slug: auth0-getorganizationdiscoverydomainbynameresponsecontent
- name: GetOrganizationDiscoveryDomainResponseContent
  property_count: 6
  slug: auth0-getorganizationdiscoverydomainresponsecontent
- name: GetOrganizationInvitationResponseContent
  property_count: 13
  slug: auth0-getorganizationinvitationresponsecontent
- name: GetOrganizationResponseContent
  property_count: 6
  slug: auth0-getorganizationresponsecontent
- name: GetPartialsResponseContent
  property_count: 0
  slug: auth0-getpartialsresponsecontent
- name: GetPhoneTemplateResponseContent
  property_count: 7
  slug: auth0-getphonetemplateresponsecontent
- name: GetRefreshTokenResponseContent
  property_count: 12
  slug: auth0-getrefreshtokenresponsecontent
- name: GetRefreshTokensPaginatedResponseContent
  property_count: 2
  slug: auth0-getrefreshtokenspaginatedresponsecontent
- name: GetResourceServerResponseContent
  property_count: 21
  slug: auth0-getresourceserverresponsecontent
- name: GetRiskAssessmentsSettingsNewDeviceResponseContent
  property_count: 1
  slug: auth0-getriskassessmentssettingsnewdeviceresponsecontent
- name: GetRiskAssessmentsSettingsResponseContent
  property_count: 1
  slug: auth0-getriskassessmentssettingsresponsecontent
- name: GetRoleResponseContent
  property_count: 3
  slug: auth0-getroleresponsecontent
- name: GetRuleResponseContent
  property_count: 6
  slug: auth0-getruleresponsecontent
- name: GetScimConfigurationDefaultMappingResponseContent
  property_count: 1
  slug: auth0-getscimconfigurationdefaultmappingresponsecontent
- name: GetScimConfigurationResponseContent
  property_count: 8
  slug: auth0-getscimconfigurationresponsecontent
- name: GetScimTokensResponseContent
  property_count: 0
  slug: auth0-getscimtokensresponsecontent
- name: GetSelfServiceProfileResponseContent
  property_count: 9
  slug: auth0-getselfserviceprofileresponsecontent
- name: GetSessionResponseContent
  property_count: 13
  slug: auth0-getsessionresponsecontent
- name: GetSettingsResponseContent
  property_count: 3
  slug: auth0-getsettingsresponsecontent
- name: GetSigningKeysResponseContent
  property_count: 12
  slug: auth0-getsigningkeysresponsecontent
- name: GetSupplementalSignalsResponseContent
  property_count: 1
  slug: auth0-getsupplementalsignalsresponsecontent
- name: GetSuspiciousIPThrottlingSettingsResponseContent
  property_count: 4
  slug: auth0-getsuspiciousipthrottlingsettingsresponsecontent
- name: GetTenantSettingsResponseContent
  property_count: 37
  slug: auth0-gettenantsettingsresponsecontent
- name: GetTokenExchangeProfileResponseContent
  property_count: 7
  slug: auth0-gettokenexchangeprofileresponsecontent
- name: GetUniversalLoginTemplate
  property_count: 1
  slug: auth0-getuniversallogintemplate
- name: GetUniversalLoginTemplateResponseContent
  property_count: 0
  slug: auth0-getuniversallogintemplateresponsecontent
- name: GetUserAttributeProfileResponseContent
  property_count: 4
  slug: auth0-getuserattributeprofileresponsecontent
- name: GetUserAttributeProfileTemplateResponseContent
  property_count: 3
  slug: auth0-getuserattributeprofiletemplateresponsecontent
- name: GetUserAuthenticationMethodResponseContent
  property_count: 20
  slug: auth0-getuserauthenticationmethodresponsecontent
- name: GetUserGroupsPaginatedResponseContent
  property_count: 5
  slug: auth0-getusergroupspaginatedresponsecontent
- name: GetUserGroupsResponseContent
  property_count: 0
  slug: auth0-getusergroupsresponsecontent
- name: GetUserResponseContent
  property_count: 21
  slug: auth0-getuserresponsecontent
- name: GetVerifiableCredentialTemplateResponseContent
  property_count: 9
  slug: auth0-getverifiablecredentialtemplateresponsecontent
- name: Group
  property_count: 7
  slug: auth0-group
- name: GroupMember
  property_count: 5
  slug: auth0-groupmember
- name: GroupMemberTypeEnum
  property_count: 0
  slug: auth0-groupmembertypeenum
- name: GroupTypeEnum
  property_count: 0
  slug: auth0-grouptypeenum
- name: GuardianEnrollmentDate
  property_count: 0
  slug: auth0-guardianenrollmentdate
- name: GuardianEnrollmentFactorEnum
  property_count: 0
  slug: auth0-guardianenrollmentfactorenum
- name: GuardianEnrollmentStatus
  property_count: 0
  slug: auth0-guardianenrollmentstatus
- name: GuardianFactor
  property_count: 3
  slug: auth0-guardianfactor
- name: GuardianFactorNameEnum
  property_count: 0
  slug: auth0-guardianfactornameenum
- name: GuardianFactorPhoneFactorMessageTypeEnum
  property_count: 0
  slug: auth0-guardianfactorphonefactormessagetypeenum
- name: GuardianFactorsProviderPushNotificationProviderDataEnum
  property_count: 0
  slug: auth0-guardianfactorsproviderpushnotificationproviderdataenum
- name: GuardianFactorsProviderSmsProviderEnum
  property_count: 0
  slug: auth0-guardianfactorsprovidersmsproviderenum
- name: Auth0 Hook
  property_count: 6
  slug: auth0-hook
- name: HookDependencies
  property_count: 0
  slug: auth0-hookdependencies
- name: HookTriggerIdEnum
  property_count: 0
  slug: auth0-hooktriggeridenum
- name: HttpCustomHeader
  property_count: 2
  slug: auth0-httpcustomheader
- name: Identity
  property_count: 3
  slug: auth0-identity
- name: IdentityProviderEnum
  property_count: 0
  slug: auth0-identityproviderenum
- name: IdentityProviderOnlyAuth0Enum
  property_count: 0
  slug: auth0-identityprovideronlyauth0enum
- name: ImportEncryptionKeyRequestContent
  property_count: 1
  slug: auth0-importencryptionkeyrequestcontent
- name: ImportEncryptionKeyResponseContent
  property_count: 7
  slug: auth0-importencryptionkeyresponsecontent
- name: Integration
  property_count: 15
  slug: auth0-integration
- name: IntegrationFeatureTypeEnum
  property_count: 0
  slug: auth0-integrationfeaturetypeenum
- name: IntegrationRelease
  property_count: 5
  slug: auth0-integrationrelease
- name: IntegrationRequiredParam
  property_count: 9
  slug: auth0-integrationrequiredparam
- name: IntegrationRequiredParamOption
  property_count: 2
  slug: auth0-integrationrequiredparamoption
- name: IntegrationRequiredParamTypeEnum
  property_count: 0
  slug: auth0-integrationrequiredparamtypeenum
- name: IntegrationSemVer
  property_count: 2
  slug: auth0-integrationsemver
- name: JobFileFormatEnum
  property_count: 0
  slug: auth0-jobfileformatenum
- name: LinkedClientConfiguration
  property_count: 1
  slug: auth0-linkedclientconfiguration
- name: LinkUserIdentityRequestContent
  property_count: 4
  slug: auth0-linkuseridentityrequestcontent
- name: ListDeviceCredentialsResponseContent
  property_count: 0
  slug: auth0-list-device-credentials-response-content
- name: ListDirectoryProvisioningsResponseContent
  property_count: 2
  slug: auth0-list-directory-provisionings-response-content
- name: ListFormsResponseContent
  property_count: 0
  slug: auth0-list-forms-response-content
- name: ListGroupRolesResponseContent
  property_count: 2
  slug: auth0-list-group-roles-response-content
- name: ListGroupsResponseContent
  property_count: 0
  slug: auth0-list-groups-response-content
- name: ListLogResponseContent
  property_count: 0
  slug: auth0-list-log-response-content
- name: ListRoleGroupsResponseContent
  property_count: 2
  slug: auth0-list-role-groups-response-content
- name: ListRulesResponseContent
  property_count: 0
  slug: auth0-list-rules-response-content
- name: ListSCIMConfigurationsResponseContent
  property_count: 2
  slug: auth0-list-scimconfigurations-response-content
- name: ListStoresResponse
  property_count: 2
  slug: auth0-list-stores-response
- name: ListTokenExchangeProfileResponseContent
  property_count: 2
  slug: auth0-list-token-exchange-profile-response-content
- name: ListUserAttributeProfilesPaginatedResponseContent
  property_count: 2
  slug: auth0-list-user-attribute-profiles-paginated-response-content
- name: ListUserBlocksByIdentifierResponseContent
  property_count: 1
  slug: auth0-list-user-blocks-by-identifier-response-content
- name: ListUserBlocksResponseContent
  property_count: 1
  slug: auth0-list-user-blocks-response-content
- name: ListUserGrantsResponseContent
  property_count: 0
  slug: auth0-list-user-grants-response-content
- name: ListActionBindingsPaginatedResponseContent
  property_count: 4
  slug: auth0-listactionbindingspaginatedresponsecontent
- name: ListActionsPaginatedResponseContent
  property_count: 4
  slug: auth0-listactionspaginatedresponsecontent
- name: ListActionTriggersResponseContent
  property_count: 1
  slug: auth0-listactiontriggersresponsecontent
- name: ListActionVersionsPaginatedResponseContent
  property_count: 4
  slug: auth0-listactionversionspaginatedresponsecontent
- name: ListAculsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listaculsoffsetpaginatedresponsecontent
- name: ListAculsResponseContent
  property_count: 0
  slug: auth0-listaculsresponsecontent
- name: ListAculsResponseContentItem
  property_count: 9
  slug: auth0-listaculsresponsecontentitem
- name: ListBrandingPhoneProvidersResponseContent
  property_count: 1
  slug: auth0-listbrandingphoneprovidersresponsecontent
- name: ListClientConnectionsResponseContent
  property_count: 2
  slug: auth0-listclientconnectionsresponsecontent
- name: ListClientGrantOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listclientgrantoffsetpaginatedresponsecontent
- name: ListClientGrantOrganizationsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listclientgrantorganizationsoffsetpaginatedresponsecontent
- name: ListClientGrantOrganizationsPaginatedResponseContent
  property_count: 2
  slug: auth0-listclientgrantorganizationspaginatedresponsecontent
- name: ListClientGrantOrganizationsResponseContent
  property_count: 0
  slug: auth0-listclientgrantorganizationsresponsecontent
- name: ListClientGrantPaginatedResponseContent
  property_count: 2
  slug: auth0-listclientgrantpaginatedresponsecontent
- name: ListClientGrantResponseContent
  property_count: 0
  slug: auth0-listclientgrantresponsecontent
- name: ListClientsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listclientsoffsetpaginatedresponsecontent
- name: ListClientsPaginatedResponseContent
  property_count: 2
  slug: auth0-listclientspaginatedresponsecontent
- name: ListConnectionProfilesPaginatedResponseContent
  property_count: 2
  slug: auth0-listconnectionprofilespaginatedresponsecontent
- name: ListConnectionProfileTemplateResponseContent
  property_count: 1
  slug: auth0-listconnectionprofiletemplateresponsecontent
- name: ListConnectionsCheckpointPaginatedResponseContent
  property_count: 2
  slug: auth0-listconnectionscheckpointpaginatedresponsecontent
- name: ListConnectionsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listconnectionsoffsetpaginatedresponsecontent
- name: ListConnectionsResponseContent
  property_count: 0
  slug: auth0-listconnectionsresponsecontent
- name: ListCustomDomainsPaginatedResponseContent
  property_count: 2
  slug: auth0-listcustomdomainspaginatedresponsecontent
- name: ListCustomDomainsResponseContent
  property_count: 0
  slug: auth0-listcustomdomainsresponsecontent
- name: ListDeviceCredentialsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listdevicecredentialsoffsetpaginatedresponsecontent
- name: ListDeviceCredentialsResponseContent
  property_count: 0
  slug: auth0-listdevicecredentialsresponsecontent
- name: ListDirectoryProvisioningsResponseContent
  property_count: 2
  slug: auth0-listdirectoryprovisioningsresponsecontent
- name: ListEncryptionKeyOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listencryptionkeyoffsetpaginatedresponsecontent
- name: ListEncryptionKeysResponseContent
  property_count: 0
  slug: auth0-listencryptionkeysresponsecontent
- name: ListEventStreamsResponseContent
  property_count: 2
  slug: auth0-listeventstreamsresponsecontent
- name: ListFlowExecutionsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listflowexecutionsoffsetpaginatedresponsecontent
- name: ListFlowExecutionsPaginatedResponseContent
  property_count: 2
  slug: auth0-listflowexecutionspaginatedresponsecontent
- name: ListFlowExecutionsResponseContent
  property_count: 0
  slug: auth0-listflowexecutionsresponsecontent
- name: ListFlowsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listflowsoffsetpaginatedresponsecontent
- name: ListFlowsRequestParametersHydrateEnum
  property_count: 0
  slug: auth0-listflowsrequestparametershydrateenum
- name: ListFlowsResponseContent
  property_count: 0
  slug: auth0-listflowsresponsecontent
- name: ListFlowsVaultConnectionsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listflowsvaultconnectionsoffsetpaginatedresponsecontent
- name: ListFlowsVaultConnectionsResponseContent
  property_count: 0
  slug: auth0-listflowsvaultconnectionsresponsecontent
- name: ListFormsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listformsoffsetpaginatedresponsecontent
- name: ListFormsResponseContent
  property_count: 0
  slug: auth0-listformsresponsecontent
- name: ListGroupsPaginatedResponseContent
  property_count: 5
  slug: auth0-listgroupspaginatedresponsecontent
- name: ListGroupsResponseContent
  property_count: 0
  slug: auth0-listgroupsresponsecontent
- name: ListGuardianPoliciesResponseContent
  property_count: 0
  slug: auth0-listguardianpoliciesresponsecontent
- name: ListHooksOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listhooksoffsetpaginatedresponsecontent
- name: ListHooksResponseContent
  property_count: 0
  slug: auth0-listhooksresponsecontent
- name: ListLogOffsetPaginatedResponseContent
  property_count: 5
  slug: auth0-listlogoffsetpaginatedresponsecontent
- name: ListLogResponseContent
  property_count: 0
  slug: auth0-listlogresponsecontent
- name: ListNetworkAclsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listnetworkaclsoffsetpaginatedresponsecontent
- name: ListNetworkAclsResponseContent
  property_count: 0
  slug: auth0-listnetworkaclsresponsecontent
- name: ListOrganizationAllConnectionsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listorganizationallconnectionsoffsetpaginatedresponsecontent
- name: ListOrganizationAllConnectionsResponseContent
  property_count: 0
  slug: auth0-listorganizationallconnectionsresponsecontent
- name: ListOrganizationClientGrantsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listorganizationclientgrantsoffsetpaginatedresponsecontent
- name: ListOrganizationClientGrantsResponseContent
  property_count: 0
  slug: auth0-listorganizationclientgrantsresponsecontent
- name: ListOrganizationConnectionsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listorganizationconnectionsoffsetpaginatedresponsecontent
- name: ListOrganizationConnectionsResponseContent
  property_count: 0
  slug: auth0-listorganizationconnectionsresponsecontent
- name: ListOrganizationDiscoveryDomainsResponseContent
  property_count: 2
  slug: auth0-listorganizationdiscoverydomainsresponsecontent
- name: ListOrganizationInvitationsOffsetPaginatedResponseContent
  property_count: 3
  slug: auth0-listorganizationinvitationsoffsetpaginatedresponsecontent
- name: ListOrganizationInvitationsResponseContent
  property_count: 0
  slug: auth0-listorganizationinvitationsresponsecontent
- name: ListOrganizationMemberRolesOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listorganizationmemberrolesoffsetpaginatedresponsecontent
- name: ListOrganizationMemberRolesResponseContent
  property_count: 0
  slug: auth0-listorganizationmemberrolesresponsecontent
- name: ListOrganizationMembersOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listorganizationmembersoffsetpaginatedresponsecontent
- name: ListOrganizationMembersPaginatedResponseContent
  property_count: 2
  slug: auth0-listorganizationmemberspaginatedresponsecontent
- name: ListOrganizationMembersResponseContent
  property_count: 0
  slug: auth0-listorganizationmembersresponsecontent
- name: ListOrganizationsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listorganizationsoffsetpaginatedresponsecontent
- name: ListOrganizationsPaginatedResponseContent
  property_count: 2
  slug: auth0-listorganizationspaginatedresponsecontent
- name: ListOrganizationsResponseContent
  property_count: 0
  slug: auth0-listorganizationsresponsecontent
- name: ListPhoneTemplatesResponseContent
  property_count: 1
  slug: auth0-listphonetemplatesresponsecontent
- name: ListRefreshTokensPaginatedResponseContent
  property_count: 2
  slug: auth0-listrefreshtokenspaginatedresponsecontent
- name: ListResourceServerOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listresourceserveroffsetpaginatedresponsecontent
- name: ListResourceServerResponseContent
  property_count: 0
  slug: auth0-listresourceserverresponsecontent
- name: ListRolePermissionsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listrolepermissionsoffsetpaginatedresponsecontent
- name: ListRolePermissionsResponseContent
  property_count: 0
  slug: auth0-listrolepermissionsresponsecontent
- name: ListRolesOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listrolesoffsetpaginatedresponsecontent
- name: ListRolesResponseContent
  property_count: 0
  slug: auth0-listrolesresponsecontent
- name: ListRoleUsersOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listroleusersoffsetpaginatedresponsecontent
- name: ListRoleUsersPaginatedResponseContent
  property_count: 2
  slug: auth0-listroleuserspaginatedresponsecontent
- name: ListRoleUsersResponseContent
  property_count: 0
  slug: auth0-listroleusersresponsecontent
- name: ListRulesOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listrulesoffsetpaginatedresponsecontent
- name: ListRulesResponseContent
  property_count: 0
  slug: auth0-listrulesresponsecontent
- name: ListSCIMConfigurationsResponseContent
  property_count: 2
  slug: auth0-listscimconfigurationsresponsecontent
- name: ListSelfServiceProfileCustomTextResponseContent
  property_count: 0
  slug: auth0-listselfserviceprofilecustomtextresponsecontent
- name: ListSelfServiceProfilesPaginatedResponseContent
  property_count: 4
  slug: auth0-listselfserviceprofilespaginatedresponsecontent
- name: ListSelfServiceProfilesResponseContent
  property_count: 0
  slug: auth0-listselfserviceprofilesresponsecontent
- name: ListSynchronizedGroupsResponseContent
  property_count: 2
  slug: auth0-listsynchronizedgroupsresponsecontent
- name: ListTokenExchangeProfileResponseContent
  property_count: 2
  slug: auth0-listtokenexchangeprofileresponsecontent
- name: ListUserAttributeProfilesPaginatedResponseContent
  property_count: 2
  slug: auth0-listuserattributeprofilespaginatedresponsecontent
- name: ListUserAttributeProfileTemplateResponseContent
  property_count: 1
  slug: auth0-listuserattributeprofiletemplateresponsecontent
- name: ListUserAuthenticationMethodsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listuserauthenticationmethodsoffsetpaginatedresponsecontent
- name: ListUserAuthenticationMethodsResponseContent
  property_count: 0
  slug: auth0-listuserauthenticationmethodsresponsecontent
- name: ListUserBlocksByIdentifierResponseContent
  property_count: 1
  slug: auth0-listuserblocksbyidentifierresponsecontent
- name: ListUserBlocksResponseContent
  property_count: 1
  slug: auth0-listuserblocksresponsecontent
- name: ListUserConnectedAccountsResponseContent
  property_count: 2
  slug: auth0-listuserconnectedaccountsresponsecontent
- name: ListUserGrantsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listusergrantsoffsetpaginatedresponsecontent
- name: ListUserGrantsResponseContent
  property_count: 0
  slug: auth0-listusergrantsresponsecontent
- name: ListUserOrganizationsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listuserorganizationsoffsetpaginatedresponsecontent
- name: ListUserOrganizationsResponseContent
  property_count: 0
  slug: auth0-listuserorganizationsresponsecontent
- name: ListUserPermissionsOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listuserpermissionsoffsetpaginatedresponsecontent
- name: ListUserPermissionsResponseContent
  property_count: 0
  slug: auth0-listuserpermissionsresponsecontent
- name: ListUserRolesOffsetPaginatedResponseContent
  property_count: 4
  slug: auth0-listuserrolesoffsetpaginatedresponsecontent
- name: ListUserRolesResponseContent
  property_count: 0
  slug: auth0-listuserrolesresponsecontent
- name: ListUserSessionsPaginatedResponseContent
  property_count: 2
  slug: auth0-listusersessionspaginatedresponsecontent
- name: ListUsersOffsetPaginatedResponseContent
  property_count: 5
  slug: auth0-listusersoffsetpaginatedresponsecontent
- name: ListUsersResponseContent
  property_count: 0
  slug: auth0-listusersresponsecontent
- name: ListVerifiableCredentialTemplatesPaginatedResponseContent
  property_count: 2
  slug: auth0-listverifiablecredentialtemplatespaginatedresponsecontent
- name: Log
  property_count: 21
  slug: auth0-log
- name: LogStreamResponseSchema
  property_count: 0
  slug: auth0-log-stream-response-schema
- name: LogDate
  property_count: 0
  slug: auth0-logdate
- name: LogDateObject
  property_count: 0
  slug: auth0-logdateobject
- name: LogDetails
  property_count: 0
  slug: auth0-logdetails
- name: LogLocationInfo
  property_count: 8
  slug: auth0-loglocationinfo
- name: LogSecurityContext
  property_count: 2
  slug: auth0-logsecuritycontext
- name: LogStreamDatadogEnum
  property_count: 0
  slug: auth0-logstreamdatadogenum
- name: LogStreamDatadogRegionEnum
  property_count: 0
  slug: auth0-logstreamdatadogregionenum
- name: LogStreamDatadogResponseSchema
  property_count: 8
  slug: auth0-logstreamdatadogresponseschema
- name: LogStreamDatadogSink
  property_count: 2
  slug: auth0-logstreamdatadogsink
- name: LogStreamEventBridgeEnum
  property_count: 0
  slug: auth0-logstreameventbridgeenum
- name: LogStreamEventBridgeResponseSchema
  property_count: 8
  slug: auth0-logstreameventbridgeresponseschema
- name: LogStreamEventBridgeSink
  property_count: 3
  slug: auth0-logstreameventbridgesink
- name: LogStreamEventBridgeSinkRegionEnum
  property_count: 0
  slug: auth0-logstreameventbridgesinkregionenum
- name: LogStreamEventGridEnum
  property_count: 0
  slug: auth0-logstreameventgridenum
- name: LogStreamEventGridRegionEnum
  property_count: 0
  slug: auth0-logstreameventgridregionenum
- name: LogStreamEventGridResponseSchema
  property_count: 8
  slug: auth0-logstreameventgridresponseschema
- name: LogStreamEventGridSink
  property_count: 4
  slug: auth0-logstreameventgridsink
- name: LogStreamFilter
  property_count: 2
  slug: auth0-logstreamfilter
- name: LogStreamFilterGroupNameEnum
  property_count: 0
  slug: auth0-logstreamfiltergroupnameenum
- name: LogStreamFilterTypeEnum
  property_count: 0
  slug: auth0-logstreamfiltertypeenum
- name: LogStreamHttpContentFormatEnum
  property_count: 0
  slug: auth0-logstreamhttpcontentformatenum
- name: LogStreamHttpEnum
  property_count: 0
  slug: auth0-logstreamhttpenum
- name: LogStreamHttpResponseSchema
  property_count: 8
  slug: auth0-logstreamhttpresponseschema
- name: LogStreamHttpSink
  property_count: 5
  slug: auth0-logstreamhttpsink
- name: LogStreamMixpanelEnum
  property_count: 0
  slug: auth0-logstreammixpanelenum
- name: LogStreamMixpanelRegionEnum
  property_count: 0
  slug: auth0-logstreammixpanelregionenum
- name: LogStreamMixpanelResponseSchema
  property_count: 8
  slug: auth0-logstreammixpanelresponseschema
- name: LogStreamMixpanelSink
  property_count: 4
  slug: auth0-logstreammixpanelsink
- name: LogStreamMixpanelSinkPatch
  property_count: 4
  slug: auth0-logstreammixpanelsinkpatch
- name: LogStreamPiiAlgorithmEnum
  property_count: 0
  slug: auth0-logstreampiialgorithmenum
- name: LogStreamPiiConfig
  property_count: 3
  slug: auth0-logstreampiiconfig
- name: LogStreamPiiLogFieldsEnum
  property_count: 0
  slug: auth0-logstreampiilogfieldsenum
- name: LogStreamPiiMethodEnum
  property_count: 0
  slug: auth0-logstreampiimethodenum
- name: LogStreamResponseSchema
  property_count: 0
  slug: auth0-logstreamresponseschema
- name: LogStreamSegmentEnum
  property_count: 0
  slug: auth0-logstreamsegmentenum
- name: LogStreamSegmentResponseSchema
  property_count: 8
  slug: auth0-logstreamsegmentresponseschema
- name: LogStreamSegmentSink
  property_count: 1
  slug: auth0-logstreamsegmentsink
- name: LogStreamSegmentSinkWriteKey
  property_count: 1
  slug: auth0-logstreamsegmentsinkwritekey
- name: LogStreamSinkPatch
  property_count: 0
  slug: auth0-logstreamsinkpatch
- name: LogStreamSplunkEnum
  property_count: 0
  slug: auth0-logstreamsplunkenum
- name: LogStreamSplunkResponseSchema
  property_count: 8
  slug: auth0-logstreamsplunkresponseschema
- name: LogStreamSplunkSink
  property_count: 4
  slug: auth0-logstreamsplunksink
- name: LogStreamStatusEnum
  property_count: 0
  slug: auth0-logstreamstatusenum
- name: LogStreamSumoEnum
  property_count: 0
  slug: auth0-logstreamsumoenum
- name: LogStreamSumoResponseSchema
  property_count: 8
  slug: auth0-logstreamsumoresponseschema
- name: LogStreamSumoSink
  property_count: 1
  slug: auth0-logstreamsumosink
- name: MdlPresentationProperties
  property_count: 21
  slug: auth0-mdlpresentationproperties
- name: MdlPresentationRequest
  property_count: 1
  slug: auth0-mdlpresentationrequest
- name: MdlPresentationRequestProperties
  property_count: 1
  slug: auth0-mdlpresentationrequestproperties
- name: MFAPolicyEnum
  property_count: 0
  slug: auth0-mfapolicyenum
- name: NativeSocialTokenExchange
  property_count: 7
  slug: auth0-native-social-token-exchange
- name: NativeSocialLogin
  property_count: 3
  slug: auth0-nativesociallogin
- name: NativeSocialLoginApple
  property_count: 1
  slug: auth0-nativesocialloginapple
- name: NativeSocialLoginFacebook
  property_count: 1
  slug: auth0-nativesocialloginfacebook
- name: NativeSocialLoginGoogle
  property_count: 1
  slug: auth0-nativesociallogingoogle
- name: NativeSocialTokenExchange
  property_count: 7
  slug: auth0-nativesocialtokenexchange
- name: NetworkAclAction
  property_count: 5
  slug: auth0-networkaclaction
- name: NetworkAclActionAllowEnum
  property_count: 0
  slug: auth0-networkaclactionallowenum
- name: NetworkAclActionBlockEnum
  property_count: 0
  slug: auth0-networkaclactionblockenum
- name: NetworkAclActionLogEnum
  property_count: 0
  slug: auth0-networkaclactionlogenum
- name: NetworkAclActionRedirectEnum
  property_count: 0
  slug: auth0-networkaclactionredirectenum
- name: NetworkAclMatch
  property_count: 11
  slug: auth0-networkaclmatch
- name: NetworkACLMatchConnectingIpv4Cidr
  property_count: 0
  slug: auth0-networkaclmatchconnectingipv4cidr
- name: NetworkACLMatchConnectingIpv6Cidr
  property_count: 0
  slug: auth0-networkaclmatchconnectingipv6cidr
- name: NetworkACLMatchIpv4Cidr
  property_count: 0
  slug: auth0-networkaclmatchipv4cidr
- name: NetworkACLMatchIpv6Cidr
  property_count: 0
  slug: auth0-networkaclmatchipv6cidr
- name: NetworkAclRule
  property_count: 4
  slug: auth0-networkaclrule
- name: NetworkAclRuleScopeEnum
  property_count: 0
  slug: auth0-networkaclrulescopeenum
- name: NetworkAclsResponseContent
  property_count: 7
  slug: auth0-networkaclsresponsecontent
- name: Object
  property_count: 2
  slug: auth0-object
- name: OOB
  property_count: 8
  slug: auth0-oob
- name: Auth0 Organization
  property_count: 6
  slug: auth0-organization
- name: OrganizationAccessLevelEnum
  property_count: 0
  slug: auth0-organizationaccesslevelenum
- name: OrganizationAccessLevelEnumWithNull
  property_count: 0
  slug: auth0-organizationaccesslevelenumwithnull
- name: OrganizationAllConnectionPost
  property_count: 8
  slug: auth0-organizationallconnectionpost
- name: OrganizationBranding
  property_count: 2
  slug: auth0-organizationbranding
- name: OrganizationBrandingColors
  property_count: 2
  slug: auth0-organizationbrandingcolors
- name: OrganizationClientGrant
  property_count: 6
  slug: auth0-organizationclientgrant
- name: OrganizationConnection
  property_count: 5
  slug: auth0-organizationconnection
- name: OrganizationConnectionInformation
  property_count: 2
  slug: auth0-organizationconnectioninformation
- name: OrganizationDiscoveryDomain
  property_count: 6
  slug: auth0-organizationdiscoverydomain
- name: OrganizationDiscoveryDomainStatus
  property_count: 0
  slug: auth0-organizationdiscoverydomainstatus
- name: OrganizationEnabledConnection
  property_count: 5
  slug: auth0-organizationenabledconnection
- name: OrganizationInvitation
  property_count: 13
  slug: auth0-organizationinvitation
- name: OrganizationInvitationInvitee
  property_count: 1
  slug: auth0-organizationinvitationinvitee
- name: OrganizationInvitationInviter
  property_count: 1
  slug: auth0-organizationinvitationinviter
- name: OrganizationMember
  property_count: 5
  slug: auth0-organizationmember
- name: OrganizationMemberRole
  property_count: 2
  slug: auth0-organizationmemberrole
- name: OrganizationMetadata
  property_count: 0
  slug: auth0-organizationmetadata
- name: OrganizationUsageEnum
  property_count: 0
  slug: auth0-organizationusageenum
- name: OTP
  property_count: 7
  slug: auth0-otp
- name: Pagination request parameters for search operations
  property_count: 2
  slug: auth0-page-request
- name: PartialGroupsEnum
  property_count: 0
  slug: auth0-partialgroupsenum
- name: PartialPhoneTemplateContent
  property_count: 2
  slug: auth0-partialphonetemplatecontent
- name: PasswordCharacterTypeEnum
  property_count: 0
  slug: auth0-passwordcharactertypeenum
- name: PasswordCharacterTypeRulePolicyEnum
  property_count: 0
  slug: auth0-passwordcharactertyperulepolicyenum
- name: PasswordDefaultDictionariesEnum
  property_count: 0
  slug: auth0-passworddefaultdictionariesenum
- name: PasswordIdenticalCharactersPolicyEnum
  property_count: 0
  slug: auth0-passwordidenticalcharacterspolicyenum
- name: PasswordMaxLengthExceededPolicyEnum
  property_count: 0
  slug: auth0-passwordmaxlengthexceededpolicyenum
- name: PasswordSequentialCharactersPolicyEnum
  property_count: 0
  slug: auth0-passwordsequentialcharacterspolicyenum
- name: PatchSupplementalSignalsResponseContent
  property_count: 1
  slug: auth0-patch-supplemental-signals-response-content
- name: PatchClientCredentialRequestContent
  property_count: 1
  slug: auth0-patchclientcredentialrequestcontent
- name: PatchClientCredentialResponseContent
  property_count: 10
  slug: auth0-patchclientcredentialresponsecontent
- name: PatchSupplementalSignalsResponseContent
  property_count: 1
  slug: auth0-patchsupplementalsignalsresponsecontent
- name: PermissionRequestPayload
  property_count: 2
  slug: auth0-permissionrequestpayload
- name: PermissionsResponsePayload
  property_count: 4
  slug: auth0-permissionsresponsepayload
- name: PhoneAttribute
  property_count: 3
  slug: auth0-phoneattribute
- name: PhoneProviderChannelEnum
  property_count: 0
  slug: auth0-phoneproviderchannelenum
- name: PhoneProviderConfiguration
  property_count: 0
  slug: auth0-phoneproviderconfiguration
- name: PhoneProviderCredentials
  property_count: 0
  slug: auth0-phoneprovidercredentials
- name: PhoneProviderDeliveryMethodEnum
  property_count: 0
  slug: auth0-phoneproviderdeliverymethodenum
- name: PhoneProviderNameEnum
  property_count: 0
  slug: auth0-phoneprovidernameenum
- name: PhoneProviderSchemaMasked
  property_count: 8
  slug: auth0-phoneproviderschemamasked
- name: PhoneTemplate
  property_count: 7
  slug: auth0-phonetemplate
- name: PhoneTemplateBody
  property_count: 2
  slug: auth0-phonetemplatebody
- name: PhoneTemplateContent
  property_count: 3
  slug: auth0-phonetemplatecontent
- name: PhoneTemplateNotificationTypeEnum
  property_count: 0
  slug: auth0-phonetemplatenotificationtypeenum
- name: PostClientCredentialRequestContent
  property_count: 8
  slug: auth0-postclientcredentialrequestcontent
- name: PostClientCredentialResponseContent
  property_count: 10
  slug: auth0-postclientcredentialresponsecontent
- name: PostConnectionKeysAlgEnum
  property_count: 0
  slug: auth0-postconnectionkeysalgenum
- name: PostConnectionKeysRequestContent
  property_count: 1
  slug: auth0-postconnectionkeysrequestcontent
- name: PostConnectionsKeysResponseContent
  property_count: 0
  slug: auth0-postconnectionskeysresponsecontent
- name: PreferredAuthenticationMethodEnum
  property_count: 0
  slug: auth0-preferredauthenticationmethodenum
- name: PreviewCimdMetadataRequestContent
  property_count: 1
  slug: auth0-previewcimdmetadatarequestcontent
- name: PreviewCimdMetadataResponseContent
  property_count: 4
  slug: auth0-previewcimdmetadataresponsecontent
- name: PromptGroupNameEnum
  property_count: 0
  slug: auth0-promptgroupnameenum
- name: PromptLanguageEnum
  property_count: 0
  slug: auth0-promptlanguageenum
- name: PublicKeyCredential
  property_count: 7
  slug: auth0-publickeycredential
- name: PublicKeyCredentialAlgorithmEnum
  property_count: 0
  slug: auth0-publickeycredentialalgorithmenum
- name: PublicKeyCredentialTypeEnum
  property_count: 0
  slug: auth0-publickeycredentialtypeenum
- name: ReadAssertionsResponse
  property_count: 2
  slug: auth0-read-assertions-response
- name: ReadAuthorizationModelResponse
  property_count: 1
  slug: auth0-read-authorization-model-response
- name: ReadAuthorizationModelsResponse
  property_count: 2
  slug: auth0-read-authorization-models-response
- name: ReadChangesResponse
  property_count: 2
  slug: auth0-read-changes-response
- name: ReadRequestTupleKey
  property_count: 3
  slug: auth0-read-request-tuple-key
- name: ReadResponse
  property_count: 2
  slug: auth0-read-response
- name: RecoveryCode
  property_count: 7
  slug: auth0-recovery-code
- name: RecoveryCode
  property_count: 7
  slug: auth0-recoverycode
- name: Auth0 RefreshToken
  property_count: 0
  slug: auth0-refreshtoken
- name: RefreshTokenDate
  property_count: 0
  slug: auth0-refreshtokendate
- name: RefreshTokenDateObject
  property_count: 0
  slug: auth0-refreshtokendateobject
- name: RefreshTokenDevice
  property_count: 6
  slug: auth0-refreshtokendevice
- name: RefreshTokenExpirationTypeEnum
  property_count: 0
  slug: auth0-refreshtokenexpirationtypeenum
- name: RefreshTokenMetadata
  property_count: 0
  slug: auth0-refreshtokenmetadata
- name: RefreshTokenResourceServer
  property_count: 2
  slug: auth0-refreshtokenresourceserver
- name: RefreshTokenResponseContent
  property_count: 12
  slug: auth0-refreshtokenresponsecontent
- name: RefreshTokenRotationTypeEnum
  property_count: 0
  slug: auth0-refreshtokenrotationtypeenum
- name: RefreshTokenSessionId
  property_count: 0
  slug: auth0-refreshtokensessionid
- name: RegenerateUsersRecoveryCodeResponseContent
  property_count: 1
  slug: auth0-regenerateusersrecoverycoderesponsecontent
- name: RegisterCimdClientRequestContent
  property_count: 1
  slug: auth0-registercimdclientrequestcontent
- name: RegisterCimdClientResponseContent
  property_count: 3
  slug: auth0-registercimdclientresponsecontent
- name: ReplaceSynchronizedGroupsRequestContent
  property_count: 1
  slug: auth0-replacesynchronizedgroupsrequestcontent
- name: ResetPhoneTemplateRequestContent
  property_count: 0
  slug: auth0-resetphonetemplaterequestcontent
- name: ResetPhoneTemplateResponseContent
  property_count: 7
  slug: auth0-resetphonetemplateresponsecontent
- name: ResourceFilter is used for search operations where only type is required
  property_count: 3
  slug: auth0-resource-filter
- name: ResourceOwnerPassword
  property_count: 8
  slug: auth0-resource-owner-password
- name: ResourceSearchResponse
  property_count: 2
  slug: auth0-resource-search-response
- name: ResourceOwnerPassword
  property_count: 8
  slug: auth0-resourceownerpassword
- name: Auth0 ResourceServer
  property_count: 21
  slug: auth0-resourceserver
- name: ResourceServerAuthorizationPolicy
  property_count: 1
  slug: auth0-resourceserverauthorizationpolicy
- name: ResourceServerConsentPolicyEnum
  property_count: 0
  slug: auth0-resourceserverconsentpolicyenum
- name: ResourceServerProofOfPossession
  property_count: 3
  slug: auth0-resourceserverproofofpossession
- name: ResourceServerProofOfPossessionMechanismEnum
  property_count: 0
  slug: auth0-resourceserverproofofpossessionmechanismenum
- name: ResourceServerProofOfPossessionRequiredForEnum
  property_count: 0
  slug: auth0-resourceserverproofofpossessionrequiredforenum
- name: ResourceServerScope
  property_count: 2
  slug: auth0-resourceserverscope
- name: ResourceServerSubjectTypeAuthorization
  property_count: 2
  slug: auth0-resourceserversubjecttypeauthorization
- name: ResourceServerSubjectTypeAuthorizationClient
  property_count: 1
  slug: auth0-resourceserversubjecttypeauthorizationclient
- name: ResourceServerSubjectTypeAuthorizationClientPolicyEnum
  property_count: 0
  slug: auth0-resourceserversubjecttypeauthorizationclientpolicyenum
- name: ResourceServerSubjectTypeAuthorizationUser
  property_count: 1
  slug: auth0-resourceserversubjecttypeauthorizationuser
- name: ResourceServerSubjectTypeAuthorizationUserPolicyEnum
  property_count: 0
  slug: auth0-resourceserversubjecttypeauthorizationuserpolicyenum
- name: ResourceServerTokenDialectResponseEnum
  property_count: 0
  slug: auth0-resourceservertokendialectresponseenum
- name: ResourceServerTokenDialectSchemaEnum
  property_count: 0
  slug: auth0-resourceservertokendialectschemaenum
- name: ResourceServerTokenEncryption
  property_count: 2
  slug: auth0-resourceservertokenencryption
- name: ResourceServerTokenEncryptionAlgorithmEnum
  property_count: 0
  slug: auth0-resourceservertokenencryptionalgorithmenum
- name: ResourceServerTokenEncryptionFormatEnum
  property_count: 0
  slug: auth0-resourceservertokenencryptionformatenum
- name: ResourceServerTokenEncryptionKey
  property_count: 4
  slug: auth0-resourceservertokenencryptionkey
- name: ResourceServerVerificationKeyPemCertificate
  property_count: 0
  slug: auth0-resourceserververificationkeypemcertificate
- name: RevokeRefreshTokensRequestContent
  property_count: 3
  slug: auth0-revoke-refresh-tokens-request-content
- name: RevokedSigningKeysResponseContent
  property_count: 2
  slug: auth0-revokedsigningkeysresponsecontent
- name: RevokeRefreshTokensRequestContent
  property_count: 3
  slug: auth0-revokerefreshtokensrequestcontent
- name: RevokeUserAccessRequestContent
  property_count: 2
  slug: auth0-revokeuseraccessrequestcontent
- name: Auth0 Role
  property_count: 3
  slug: auth0-role
- name: RoleUser
  property_count: 4
  slug: auth0-roleuser
- name: RollbackActionModuleRequestContent
  property_count: 1
  slug: auth0-rollbackactionmodulerequestcontent
- name: RollbackActionModuleResponseContent
  property_count: 11
  slug: auth0-rollbackactionmoduleresponsecontent
- name: RotateClientSecretResponseContent
  property_count: 70
  slug: auth0-rotate-client-secret-response-content
- name: RotateClientSecretResponseContent
  property_count: 61
  slug: auth0-rotateclientsecretresponsecontent
- name: RotateConnectionKeysRequestContent
  property_count: 1
  slug: auth0-rotateconnectionkeysrequestcontent
- name: RotateConnectionKeysSigningAlgEnum
  property_count: 0
  slug: auth0-rotateconnectionkeyssigningalgenum
- name: RotateConnectionsKeysResponseContent
  property_count: 9
  slug: auth0-rotateconnectionskeysresponsecontent
- name: RotateSigningKeysResponseContent
  property_count: 2
  slug: auth0-rotatesigningkeysresponsecontent
- name: Auth0 Rule
  property_count: 6
  slug: auth0-rule
- name: RulesConfig
  property_count: 1
  slug: auth0-rules-config
- name: RulesConfig
  property_count: 1
  slug: auth0-rulesconfig
- name: ScimConfiguration
  property_count: 8
  slug: auth0-scimconfiguration
- name: ScimMappingItem
  property_count: 2
  slug: auth0-scimmappingitem
- name: ScimTokenItem
  property_count: 5
  slug: auth0-scimtokenitem
- name: ScreenGroupNameEnum
  property_count: 0
  slug: auth0-screengroupnameenum
- name: SearchClientGrantsResponseContent
  property_count: 2
  slug: auth0-search-client-grants-response-content
- name: SearchResourceServersResponseContent
  property_count: 2
  slug: auth0-search-resource-servers-response-content
- name: SearchEngineVersionsEnum
  property_count: 0
  slug: auth0-searchengineversionsenum
- name: SelfServiceProfile
  property_count: 9
  slug: auth0-selfserviceprofile
- name: SelfServiceProfileAllowedStrategyEnum
  property_count: 0
  slug: auth0-selfserviceprofileallowedstrategyenum
- name: SelfServiceProfileBranding
  property_count: 0
  slug: auth0-selfserviceprofilebranding
- name: SelfServiceProfileBrandingColors
  property_count: 1
  slug: auth0-selfserviceprofilebrandingcolors
- name: SelfServiceProfileBrandingProperties
  property_count: 2
  slug: auth0-selfserviceprofilebrandingproperties
- name: SelfServiceProfileCustomTextLanguageEnum
  property_count: 0
  slug: auth0-selfserviceprofilecustomtextlanguageenum
- name: SelfServiceProfileCustomTextPageEnum
  property_count: 0
  slug: auth0-selfserviceprofilecustomtextpageenum
- name: SelfServiceProfileDescription
  property_count: 0
  slug: auth0-selfserviceprofiledescription
- name: SelfServiceProfileSsoTicketConnectionConfig
  property_count: 6
  slug: auth0-selfserviceprofilessoticketconnectionconfig
- name: SelfServiceProfileSsoTicketConnectionOptions
  property_count: 3
  slug: auth0-selfserviceprofilessoticketconnectionoptions
- name: SelfServiceProfileSsoTicketDomainAliasesConfig
  property_count: 2
  slug: auth0-selfserviceprofilessoticketdomainaliasesconfig
- name: SelfServiceProfileSsoTicketDomainVerificationEnum
  property_count: 0
  slug: auth0-selfserviceprofilessoticketdomainverificationenum
- name: SelfServiceProfileSsoTicketEnabledFeatures
  property_count: 3
  slug: auth0-selfserviceprofilessoticketenabledfeatures
- name: SelfServiceProfileSsoTicketEnabledOrganization
  property_count: 3
  slug: auth0-selfserviceprofilessoticketenabledorganization
- name: SelfServiceProfileSsoTicketGoogleWorkspaceConfig
  property_count: 1
  slug: auth0-selfserviceprofilessoticketgoogleworkspaceconfig
- name: SelfServiceProfileSsoTicketIdpInitiatedClientProtocolEnum
  property_count: 0
  slug: auth0-selfserviceprofilessoticketidpinitiatedclientprotocolenum
- name: SelfServiceProfileSsoTicketIdpInitiatedOptions
  property_count: 4
  slug: auth0-selfserviceprofilessoticketidpinitiatedoptions
- name: SelfServiceProfileSsoTicketProvisioningConfig
  property_count: 3
  slug: auth0-selfserviceprofilessoticketprovisioningconfig
- name: SelfServiceProfileSsoTicketProvisioningScopeEnum
  property_count: 0
  slug: auth0-selfserviceprofilessoticketprovisioningscopeenum
- name: SelfServiceProfileUserAttribute
  property_count: 3
  slug: auth0-selfserviceprofileuserattribute
- name: SelfServiceProfileUserAttributes
  property_count: 0
  slug: auth0-selfserviceprofileuserattributes
- name: Auth0 Session
  property_count: 3
  slug: auth0-session
- name: SessionAuthenticationSignal
  property_count: 3
  slug: auth0-sessionauthenticationsignal
- name: SessionAuthenticationSignals
  property_count: 1
  slug: auth0-sessionauthenticationsignals
- name: SessionClientMetadata
  property_count: 1
  slug: auth0-sessionclientmetadata
- name: SessionCookieMetadata
  property_count: 1
  slug: auth0-sessioncookiemetadata
- name: SessionCookieMetadataModeEnum
  property_count: 0
  slug: auth0-sessioncookiemetadatamodeenum
- name: SessionCookieModeEnum
  property_count: 0
  slug: auth0-sessioncookiemodeenum
- name: SessionCookieSchema
  property_count: 1
  slug: auth0-sessioncookieschema
- name: SessionDate
  property_count: 0
  slug: auth0-sessiondate
- name: SessionDeviceMetadata
  property_count: 6
  slug: auth0-sessiondevicemetadata
- name: SessionIp
  property_count: 0
  slug: auth0-sessionip
- name: SessionMetadata
  property_count: 0
  slug: auth0-sessionmetadata
- name: SessionResponseContent
  property_count: 13
  slug: auth0-sessionresponsecontent
- name: SetEmailTemplateRequestContent
  property_count: 9
  slug: auth0-set-email-template-request-content
- name: SetEmailTemplateResponseContent
  property_count: 9
  slug: auth0-set-email-template-response-content
- name: SetGuardianFactorsProviderPushNotificationSnsRequestContent
  property_count: 5
  slug: auth0-set-guardian-factors-provider-push-notification-sns-request-content
- name: SetGuardianSettingsRequestContent
  property_count: 4
  slug: auth0-set-guardian-settings-request-content
- name: SetGuardianSettingsResponseContent
  property_count: 4
  slug: auth0-set-guardian-settings-response-content
- name: SetNetworkAclRequestContent
  property_count: 4
  slug: auth0-set-network-acl-request-content
- name: SetNetworkAclsResponseContent
  property_count: 7
  slug: auth0-set-network-acls-response-content
- name: SetRulesConfigRequestContent
  property_count: 1
  slug: auth0-set-rules-config-request-content
- name: SetRulesConfigResponseContent
  property_count: 2
  slug: auth0-set-rules-config-response-content
- name: SetCustomSigningKeysRequestContent
  property_count: 1
  slug: auth0-setcustomsigningkeysrequestcontent
- name: SetCustomSigningKeysResponseContent
  property_count: 1
  slug: auth0-setcustomsigningkeysresponsecontent
- name: SetDefaultCustomDomainRequestContent
  property_count: 1
  slug: auth0-setdefaultcustomdomainrequestcontent
- name: SetEmailTemplateRequestContent
  property_count: 9
  slug: auth0-setemailtemplaterequestcontent
- name: SetEmailTemplateResponseContent
  property_count: 9
  slug: auth0-setemailtemplateresponsecontent
- name: SetGuardianFactorDuoSettingsRequestContent
  property_count: 3
  slug: auth0-setguardianfactorduosettingsrequestcontent
- name: SetGuardianFactorDuoSettingsResponseContent
  property_count: 3
  slug: auth0-setguardianfactorduosettingsresponsecontent
- name: SetGuardianFactorPhoneMessageTypesRequestContent
  property_count: 1
  slug: auth0-setguardianfactorphonemessagetypesrequestcontent
- name: SetGuardianFactorPhoneMessageTypesResponseContent
  property_count: 1
  slug: auth0-setguardianfactorphonemessagetypesresponsecontent
- name: SetGuardianFactorPhoneTemplatesRequestContent
  property_count: 2
  slug: auth0-setguardianfactorphonetemplatesrequestcontent
- name: SetGuardianFactorPhoneTemplatesResponseContent
  property_count: 2
  slug: auth0-setguardianfactorphonetemplatesresponsecontent
- name: SetGuardianFactorRequestContent
  property_count: 1
  slug: auth0-setguardianfactorrequestcontent
- name: SetGuardianFactorResponseContent
  property_count: 1
  slug: auth0-setguardianfactorresponsecontent
- name: SetGuardianFactorSmsTemplatesRequestContent
  property_count: 2
  slug: auth0-setguardianfactorsmstemplatesrequestcontent
- name: SetGuardianFactorSmsTemplatesResponseContent
  property_count: 2
  slug: auth0-setguardianfactorsmstemplatesresponsecontent
- name: SetGuardianFactorsProviderPhoneRequestContent
  property_count: 1
  slug: auth0-setguardianfactorsproviderphonerequestcontent
- name: SetGuardianFactorsProviderPhoneResponseContent
  property_count: 1
  slug: auth0-setguardianfactorsproviderphoneresponsecontent
- name: SetGuardianFactorsProviderPhoneTwilioRequestContent
  property_count: 4
  slug: auth0-setguardianfactorsproviderphonetwiliorequestcontent
- name: SetGuardianFactorsProviderPhoneTwilioResponseContent
  property_count: 4
  slug: auth0-setguardianfactorsproviderphonetwilioresponsecontent
- name: SetGuardianFactorsProviderPushNotificationApnsRequestContent
  property_count: 3
  slug: auth0-setguardianfactorsproviderpushnotificationapnsrequestcontent
- name: SetGuardianFactorsProviderPushNotificationApnsResponseContent
  property_count: 2
  slug: auth0-setguardianfactorsproviderpushnotificationapnsresponseconten
- name: SetGuardianFactorsProviderPushNotificationFcmRequestContent
  property_count: 1
  slug: auth0-setguardianfactorsproviderpushnotificationfcmrequestcontent
- name: SetGuardianFactorsProviderPushNotificationFcmResponseContent
  property_count: 0
  slug: auth0-setguardianfactorsproviderpushnotificationfcmresponsecontent
- name: SetGuardianFactorsProviderPushNotificationFcmv1RequestContent
  property_count: 1
  slug: auth0-setguardianfactorsproviderpushnotificationfcmv1requestconten
- name: SetGuardianFactorsProviderPushNotificationFcmv1ResponseContent
  property_count: 0
  slug: auth0-setguardianfactorsproviderpushnotificationfcmv1responseconte
- name: SetGuardianFactorsProviderPushNotificationRequestContent
  property_count: 1
  slug: auth0-setguardianfactorsproviderpushnotificationrequestcontent
- name: SetGuardianFactorsProviderPushNotificationResponseContent
  property_count: 1
  slug: auth0-setguardianfactorsproviderpushnotificationresponsecontent
- name: SetGuardianFactorsProviderPushNotificationSnsRequestContent
  property_count: 5
  slug: auth0-setguardianfactorsproviderpushnotificationsnsrequestcontent
- name: SetGuardianFactorsProviderPushNotificationSnsResponseContent
  property_count: 5
  slug: auth0-setguardianfactorsproviderpushnotificationsnsresponsecontent
- name: SetGuardianFactorsProviderSmsRequestContent
  property_count: 1
  slug: auth0-setguardianfactorsprovidersmsrequestcontent
- name: SetGuardianFactorsProviderSmsResponseContent
  property_count: 1
  slug: auth0-setguardianfactorsprovidersmsresponsecontent
- name: SetGuardianFactorsProviderSmsTwilioRequestContent
  property_count: 4
  slug: auth0-setguardianfactorsprovidersmstwiliorequestcontent
- name: SetGuardianFactorsProviderSmsTwilioResponseContent
  property_count: 4
  slug: auth0-setguardianfactorsprovidersmstwilioresponsecontent
- name: SetGuardianPoliciesRequestContent
  property_count: 0
  slug: auth0-setguardianpoliciesrequestcontent
- name: SetGuardianPoliciesResponseContent
  property_count: 0
  slug: auth0-setguardianpoliciesresponsecontent
- name: SetNetworkAclRequestContent
  property_count: 4
  slug: auth0-setnetworkaclrequestcontent
- name: SetNetworkAclsResponseContent
  property_count: 7
  slug: auth0-setnetworkaclsresponsecontent
- name: SetPartialsRequestContent
  property_count: 0
  slug: auth0-setpartialsrequestcontent
- name: SetRulesConfigRequestContent
  property_count: 1
  slug: auth0-setrulesconfigrequestcontent
- name: SetRulesConfigResponseContent
  property_count: 2
  slug: auth0-setrulesconfigresponsecontent
- name: SetsCustomTextsByLanguageRequestContent
  property_count: 0
  slug: auth0-setscustomtextsbylanguagerequestcontent
- name: SetSelfServiceProfileCustomTextRequestContent
  property_count: 0
  slug: auth0-setselfserviceprofilecustomtextrequestcontent
- name: SetSelfServiceProfileCustomTextResponseContent
  property_count: 0
  slug: auth0-setselfserviceprofilecustomtextresponsecontent
- name: SetUserAuthenticationMethodResponseContent
  property_count: 13
  slug: auth0-setuserauthenticationmethodresponsecontent
- name: SetUserAuthenticationMethods
  property_count: 6
  slug: auth0-setuserauthenticationmethods
- name: SetUserAuthenticationMethodsRequestContent
  property_count: 0
  slug: auth0-setuserauthenticationmethodsrequestcontent
- name: SigningKeys
  property_count: 12
  slug: auth0-signing-keys
- name: SigningAlgorithmEnum
  property_count: 0
  slug: auth0-signingalgorithmenum
- name: SigningKeys
  property_count: 12
  slug: auth0-signingkeys
- name: SigningKeysDate
  property_count: 0
  slug: auth0-signingkeysdate
- name: SignupSchema
  property_count: 1
  slug: auth0-signupschema
- name: SignupStatusEnum
  property_count: 0
  slug: auth0-signupstatusenum
- name: SignupVerification
  property_count: 1
  slug: auth0-signupverification
- name: SignupVerified
  property_count: 2
  slug: auth0-signupverified
- name: SubjectFilter is used for search operations where only type is required
  property_count: 3
  slug: auth0-subject-filter
- name: SubjectSearchResponse
  property_count: 2
  slug: auth0-subject-search-response
- name: SupportedLocales
  property_count: 0
  slug: auth0-supportedlocales
- name: SuspiciousIPThrottlingAllowlist
  property_count: 0
  slug: auth0-suspiciousipthrottlingallowlist
- name: SuspiciousIPThrottlingAllowlistItem
  property_count: 0
  slug: auth0-suspiciousipthrottlingallowlistitem
- name: SuspiciousIPThrottlingPreLoginStage
  property_count: 2
  slug: auth0-suspiciousipthrottlingpreloginstage
- name: SuspiciousIPThrottlingPreUserRegistrationStage
  property_count: 2
  slug: auth0-suspiciousipthrottlingpreuserregistrationstage
- name: SuspiciousIPThrottlingShieldsEnum
  property_count: 0
  slug: auth0-suspiciousipthrottlingshieldsenum
- name: SuspiciousIPThrottlingStage
  property_count: 2
  slug: auth0-suspiciousipthrottlingstage
- name: SynchronizedGroupPayload
  property_count: 1
  slug: auth0-synchronizedgrouppayload
- name: SynchronizeGroupsEnum
  property_count: 0
  slug: auth0-synchronizegroupsenum
- name: Auth0 Tenant
  property_count: 1
  slug: auth0-tenant
- name: TenantOIDCLogoutSettings
  property_count: 1
  slug: auth0-tenantoidclogoutsettings
- name: TenantSettingsDeviceFlow
  property_count: 2
  slug: auth0-tenantsettingsdeviceflow
- name: TenantSettingsDeviceFlowCharset
  property_count: 0
  slug: auth0-tenantsettingsdeviceflowcharset
- name: TenantSettingsDynamicClientRegistrationSecurityMode
  property_count: 0
  slug: auth0-tenantsettingsdynamicclientregistrationsecuritymode
- name: TenantSettingsErrorPage
  property_count: 3
  slug: auth0-tenantsettingserrorpage
- name: TenantSettingsFlags
  property_count: 29
  slug: auth0-tenantsettingsflags
- name: TenantSettingsGuardianPage
  property_count: 2
  slug: auth0-tenantsettingsguardianpage
- name: TenantSettingsMTLS
  property_count: 1
  slug: auth0-tenantsettingsmtls
- name: TenantSettingsPasswordPage
  property_count: 2
  slug: auth0-tenantsettingspasswordpage
- name: TenantSettingsResourceParameterProfile
  property_count: 0
  slug: auth0-tenantsettingsresourceparameterprofile
- name: TenantSettingsSessions
  property_count: 1
  slug: auth0-tenantsettingssessions
- name: TenantSettingsSupportedLocalesEnum
  property_count: 0
  slug: auth0-tenantsettingssupportedlocalesenum
- name: TestActionPayload
  property_count: 0
  slug: auth0-testactionpayload
- name: TestActionRequestContent
  property_count: 1
  slug: auth0-testactionrequestcontent
- name: TestActionResponseContent
  property_count: 1
  slug: auth0-testactionresponsecontent
- name: TestActionResultPayload
  property_count: 0
  slug: auth0-testactionresultpayload
- name: TestCustomDomainResponseContent
  property_count: 2
  slug: auth0-testcustomdomainresponsecontent
- name: TestEventDataContent
  property_count: 0
  slug: auth0-testeventdatacontent
- name: TokenExchangeProfileResponseContent
  property_count: 7
  slug: auth0-tokenexchangeprofileresponsecontent
- name: TokenExchangeProfileTypeEnum
  property_count: 0
  slug: auth0-tokenexchangeprofiletypeenum
- name: TokenQuota
  property_count: 1
  slug: auth0-tokenquota
- name: TokenQuotaClientCredentials
  property_count: 3
  slug: auth0-tokenquotaclientcredentials
- name: TokenQuotaConfiguration
  property_count: 1
  slug: auth0-tokenquotaconfiguration
- name: TupleKey
  property_count: 4
  slug: auth0-tuple-key
- name: TwilioProviderConfiguration
  property_count: 4
  slug: auth0-twilioproviderconfiguration
- name: TwilioProviderCredentials
  property_count: 1
  slug: auth0-twilioprovidercredentials
- name: TwilioProviderDeliveryMethodEnum
  property_count: 0
  slug: auth0-twilioproviderdeliverymethodenum
- name: TypeDefinition
  property_count: 3
  slug: auth0-type-definition
- name: UniversalLoginExperienceEnum
  property_count: 0
  slug: auth0-universalloginexperienceenum
- name: UpdateActionResponseContent
  property_count: 17
  slug: auth0-update-action-response-content
- name: UpdateAculRequestContent
  property_count: 6
  slug: auth0-update-acul-request-content
- name: UpdateAculResponseContent
  property_count: 6
  slug: auth0-update-acul-response-content
- name: UpdateBrandingPhoneProviderResponseContent
  property_count: 8
  slug: auth0-update-branding-phone-provider-response-content
- name: UpdateBreachedPasswordDetectionSettingsRequestContent
  property_count: 5
  slug: auth0-update-breached-password-detection-settings-request-content
- name: UpdateBreachedPasswordDetectionSettingsResponseContent
  property_count: 5
  slug: auth0-update-breached-password-detection-settings-response-content
- name: UpdateBruteForceSettingsRequestContent
  property_count: 6
  slug: auth0-update-brute-force-settings-request-content
- name: UpdateBruteForceSettingsResponseContent
  property_count: 6
  slug: auth0-update-brute-force-settings-response-content
- name: UpdateClientGrantRequestContent
  property_count: 5
  slug: auth0-update-client-grant-request-content
- name: UpdateClientGrantResponseContent
  property_count: 11
  slug: auth0-update-client-grant-response-content
- name: UpdateClientResponseContent
  property_count: 70
  slug: auth0-update-client-response-content
- name: UpdateConnectionProfileRequestContent
  property_count: 8
  slug: auth0-update-connection-profile-request-content
- name: UpdateConnectionProfileResponseContent
  property_count: 9
  slug: auth0-update-connection-profile-response-content
- name: UpdateConnectionRequestContent
  property_count: 11
  slug: auth0-update-connection-request-content
- name: UpdateConnectionResponseContent
  property_count: 14
  slug: auth0-update-connection-response-content
- name: UpdateCustomDomainResponseContent
  property_count: 12
  slug: auth0-update-custom-domain-response-content
- name: UpdateEmailProviderRequestContent
  property_count: 5
  slug: auth0-update-email-provider-request-content
- name: UpdateEmailProviderResponseContent
  property_count: 5
  slug: auth0-update-email-provider-response-content
- name: UpdateEmailTemplateRequestContent
  property_count: 9
  slug: auth0-update-email-template-request-content
- name: UpdateFlowsVaultConnectionResponseContent
  property_count: 10
  slug: auth0-update-flows-vault-connection-response-content
- name: UpdateFormRequestContent
  property_count: 8
  slug: auth0-update-form-request-content
- name: UpdateFormResponseContent
  property_count: 13
  slug: auth0-update-form-response-content
- name: UpdateHookRequestContent
  property_count: 4
  slug: auth0-update-hook-request-content
- name: UpdateHookResponseContent
  property_count: 6
  slug: auth0-update-hook-response-content
- name: UpdateLogStreamRequestContent
  property_count: 6
  slug: auth0-update-log-stream-request-content
- name: UpdateLogStreamResponseContent
  property_count: 0
  slug: auth0-update-log-stream-response-content
- name: UpdateNetworkAclRequestContent
  property_count: 4
  slug: auth0-update-network-acl-request-content
- name: UpdateNetworkAclResponseContent
  property_count: 7
  slug: auth0-update-network-acl-response-content
- name: UpdateOrganizationAllConnectionResponseContent
  property_count: 8
  slug: auth0-update-organization-all-connection-response-content
- name: UpdateRefreshTokenRequestContent
  property_count: 1
  slug: auth0-update-refresh-token-request-content
- name: UpdateRefreshTokenResponseContent
  property_count: 12
  slug: auth0-update-refresh-token-response-content
- name: UpdateResourceServerRequestContent
  property_count: 16
  slug: auth0-update-resource-server-request-content
- name: UpdateResourceServerResponseContent
  property_count: 21
  slug: auth0-update-resource-server-response-content
- name: UpdateRiskAssessmentsSettingsNewDeviceRequestContent
  property_count: 1
  slug: auth0-update-risk-assessments-settings-new-device-request-content
- name: UpdateRiskAssessmentsSettingsNewDeviceResponseContent
  property_count: 1
  slug: auth0-update-risk-assessments-settings-new-device-response-content
- name: UpdateRiskAssessmentsSettingsRequestContent
  property_count: 1
  slug: auth0-update-risk-assessments-settings-request-content
- name: UpdateRiskAssessmentsSettingsResponseContent
  property_count: 1
  slug: auth0-update-risk-assessments-settings-response-content
- name: UpdateRuleRequestContent
  property_count: 4
  slug: auth0-update-rule-request-content
- name: UpdateRuleResponseContent
  property_count: 6
  slug: auth0-update-rule-response-content
- name: UpdateSelfServiceProfileRequestContent
  property_count: 6
  slug: auth0-update-self-service-profile-request-content
- name: UpdateSelfServiceProfileResponseContent
  property_count: 9
  slug: auth0-update-self-service-profile-response-content
- name: UpdateSessionRequestContent
  property_count: 1
  slug: auth0-update-session-request-content
- name: UpdateSessionResponseContent
  property_count: 13
  slug: auth0-update-session-response-content
- name: UpdateSettingsRequestContent
  property_count: 3
  slug: auth0-update-settings-request-content
- name: UpdateSettingsResponseContent
  property_count: 3
  slug: auth0-update-settings-response-content
- name: UpdateSupplementalSignalsRequestContent
  property_count: 1
  slug: auth0-update-supplemental-signals-request-content
- name: UpdateTenantSettingsRequestContent
  property_count: 36
  slug: auth0-update-tenant-settings-request-content
- name: UpdateTenantSettingsResponseContent
  property_count: 37
  slug: auth0-update-tenant-settings-response-content
- name: UpdateTokenExchangeProfileRequestContent
  property_count: 2
  slug: auth0-update-token-exchange-profile-request-content
- name: UpdateUserAttributeProfileResponseContent
  property_count: 4
  slug: auth0-update-user-attribute-profile-response-content
- name: UpdateUserRequestContent
  property_count: 18
  slug: auth0-update-user-request-content
- name: UpdateUserResponseContent
  property_count: 21
  slug: auth0-update-user-response-content
- name: UpdateActionBindingItem
  property_count: 0
  slug: auth0-updateactionbindingitem
- name: UpdateActionBindingsRequestContent
  property_count: 1
  slug: auth0-updateactionbindingsrequestcontent
- name: UpdateActionBindingsResponseContent
  property_count: 1
  slug: auth0-updateactionbindingsresponsecontent
- name: UpdateActionModuleRequestContent
  property_count: 3
  slug: auth0-updateactionmodulerequestcontent
- name: UpdateActionModuleResponseContent
  property_count: 11
  slug: auth0-updateactionmoduleresponsecontent
- name: UpdateActionRequestContent
  property_count: 7
  slug: auth0-updateactionrequestcontent
- name: UpdateActionResponseContent
  property_count: 17
  slug: auth0-updateactionresponsecontent
- name: UpdateAculRequestContent
  property_count: 6
  slug: auth0-updateaculrequestcontent
- name: UpdateAculResponseContent
  property_count: 6
  slug: auth0-updateaculresponsecontent
- name: UpdateAttackProtectionCaptchaRequestContent
  property_count: 8
  slug: auth0-updateattackprotectioncaptcharequestcontent
- name: UpdateAttackProtectionCaptchaResponseContent
  property_count: 8
  slug: auth0-updateattackprotectioncaptcharesponsecontent
- name: UpdateBotDetectionSettingsRequestContent
  property_count: 6
  slug: auth0-updatebotdetectionsettingsrequestcontent
- name: UpdateBotDetectionSettingsResponseContent
  property_count: 6
  slug: auth0-updatebotdetectionsettingsresponsecontent
- name: UpdateBrandingColors
  property_count: 2
  slug: auth0-updatebrandingcolors
- name: UpdateBrandingFont
  property_count: 1
  slug: auth0-updatebrandingfont
- name: UpdateBrandingIdentifiers
  property_count: 3
  slug: auth0-updatebrandingidentifiers
- name: UpdateBrandingLoginDisplayEnum
  property_count: 0
  slug: auth0-updatebrandinglogindisplayenum
- name: UpdateBrandingPageBackground
  property_count: 0
  slug: auth0-updatebrandingpagebackground
- name: UpdateBrandingPhoneDisplay
  property_count: 2
  slug: auth0-updatebrandingphonedisplay
- name: UpdateBrandingPhoneFormattingEnum
  property_count: 0
  slug: auth0-updatebrandingphoneformattingenum
- name: UpdateBrandingPhoneMaskingEnum
  property_count: 0
  slug: auth0-updatebrandingphonemaskingenum
- name: UpdateBrandingPhoneProviderRequestContent
  property_count: 4
  slug: auth0-updatebrandingphoneproviderrequestcontent
- name: UpdateBrandingPhoneProviderResponseContent
  property_count: 8
  slug: auth0-updatebrandingphoneproviderresponsecontent
- name: UpdateBrandingRequestContent
  property_count: 5
  slug: auth0-updatebrandingrequestcontent
- name: UpdateBrandingResponseContent
  property_count: 5
  slug: auth0-updatebrandingresponsecontent
- name: UpdateBrandingThemeRequestContent
  property_count: 6
  slug: auth0-updatebrandingthemerequestcontent
- name: UpdateBrandingThemeResponseContent
  property_count: 7
  slug: auth0-updatebrandingthemeresponsecontent
- name: UpdateBreachedPasswordDetectionSettingsRequestContent
  property_count: 5
  slug: auth0-updatebreachedpassworddetectionsettingsrequestcontent
- name: UpdateBreachedPasswordDetectionSettingsResponseContent
  property_count: 5
  slug: auth0-updatebreachedpassworddetectionsettingsresponsecontent
- name: UpdateBruteForceSettingsRequestContent
  property_count: 5
  slug: auth0-updatebruteforcesettingsrequestcontent
- name: UpdateBruteForceSettingsResponseContent
  property_count: 5
  slug: auth0-updatebruteforcesettingsresponsecontent
- name: UpdateClientGrantRequestContent
  property_count: 5
  slug: auth0-updateclientgrantrequestcontent
- name: UpdateClientGrantResponseContent
  property_count: 11
  slug: auth0-updateclientgrantresponsecontent
- name: UpdateClientRequestContent
  property_count: 53
  slug: auth0-updateclientrequestcontent
- name: UpdateClientResponseContent
  property_count: 61
  slug: auth0-updateclientresponsecontent
- name: UpdateConnectionOptions
  property_count: 36
  slug: auth0-updateconnectionoptions
- name: UpdateConnectionProfileRequestContent
  property_count: 6
  slug: auth0-updateconnectionprofilerequestcontent
- name: UpdateConnectionProfileResponseContent
  property_count: 7
  slug: auth0-updateconnectionprofileresponsecontent
- name: UpdateConnectionRequestContent
  property_count: 9
  slug: auth0-updateconnectionrequestcontent
- name: UpdateConnectionRequestContentAD
  property_count: 1
  slug: auth0-updateconnectionrequestcontentad
- name: UpdateConnectionRequestContentADFS
  property_count: 2
  slug: auth0-updateconnectionrequestcontentadfs
- name: UpdateConnectionRequestContentAmazon
  property_count: 1
  slug: auth0-updateconnectionrequestcontentamazon
- name: UpdateConnectionRequestContentApple
  property_count: 1
  slug: auth0-updateconnectionrequestcontentapple
- name: UpdateConnectionRequestContentAuth0
  property_count: 2
  slug: auth0-updateconnectionrequestcontentauth0
- name: UpdateConnectionRequestContentAuth0OIDC
  property_count: 1
  slug: auth0-updateconnectionrequestcontentauth0oidc
- name: UpdateConnectionRequestContentAzureAD
  property_count: 2
  slug: auth0-updateconnectionrequestcontentazuread
- name: UpdateConnectionRequestContentBaidu
  property_count: 1
  slug: auth0-updateconnectionrequestcontentbaidu
- name: UpdateConnectionRequestContentBitbucket
  property_count: 1
  slug: auth0-updateconnectionrequestcontentbitbucket
- name: UpdateConnectionRequestContentBitly
  property_count: 1
  slug: auth0-updateconnectionrequestcontentbitly
- name: UpdateConnectionRequestContentBox
  property_count: 1
  slug: auth0-updateconnectionrequestcontentbox
- name: UpdateConnectionRequestContentCustom
  property_count: 1
  slug: auth0-updateconnectionrequestcontentcustom
- name: UpdateConnectionRequestContentDaccount
  property_count: 1
  slug: auth0-updateconnectionrequestcontentdaccount
- name: UpdateConnectionRequestContentDropbox
  property_count: 1
  slug: auth0-updateconnectionrequestcontentdropbox
- name: UpdateConnectionRequestContentDwolla
  property_count: 1
  slug: auth0-updateconnectionrequestcontentdwolla
- name: UpdateConnectionRequestContentEmail
  property_count: 1
  slug: auth0-updateconnectionrequestcontentemail
- name: UpdateConnectionRequestContentEvernote
  property_count: 1
  slug: auth0-updateconnectionrequestcontentevernote
- name: UpdateConnectionRequestContentEvernoteSandbox
  property_count: 1
  slug: auth0-updateconnectionrequestcontentevernotesandbox
- name: UpdateConnectionRequestContentExact
  property_count: 1
  slug: auth0-updateconnectionrequestcontentexact
- name: UpdateConnectionRequestContentFacebook
  property_count: 1
  slug: auth0-updateconnectionrequestcontentfacebook
- name: UpdateConnectionRequestContentFitbit
  property_count: 1
  slug: auth0-updateconnectionrequestcontentfitbit
- name: UpdateConnectionRequestContentGitHub
  property_count: 1
  slug: auth0-updateconnectionrequestcontentgithub
- name: UpdateConnectionRequestContentGoogleApps
  property_count: 2
  slug: auth0-updateconnectionrequestcontentgoogleapps
- name: UpdateConnectionRequestContentGoogleOAuth2
  property_count: 1
  slug: auth0-updateconnectionrequestcontentgoogleoauth2
- name: UpdateConnectionRequestContentInstagram
  property_count: 1
  slug: auth0-updateconnectionrequestcontentinstagram
- name: UpdateConnectionRequestContentIP
  property_count: 2
  slug: auth0-updateconnectionrequestcontentip
- name: UpdateConnectionRequestContentLine
  property_count: 1
  slug: auth0-updateconnectionrequestcontentline
- name: UpdateConnectionRequestContentLinkedin
  property_count: 1
  slug: auth0-updateconnectionrequestcontentlinkedin
- name: UpdateConnectionRequestContentOAuth1
  property_count: 1
  slug: auth0-updateconnectionrequestcontentoauth1
- name: UpdateConnectionRequestContentOAuth2
  property_count: 1
  slug: auth0-updateconnectionrequestcontentoauth2
- name: UpdateConnectionRequestContentOffice365
  property_count: 2
  slug: auth0-updateconnectionrequestcontentoffice365
- name: UpdateConnectionRequestContentOIDC
  property_count: 4
  slug: auth0-updateconnectionrequestcontentoidc
- name: UpdateConnectionRequestContentOkta
  property_count: 2
  slug: auth0-updateconnectionrequestcontentokta
- name: UpdateConnectionRequestContentPaypal
  property_count: 1
  slug: auth0-updateconnectionrequestcontentpaypal
- name: UpdateConnectionRequestContentPaypalSandbox
  property_count: 1
  slug: auth0-updateconnectionrequestcontentpaypalsandbox
- name: UpdateConnectionRequestContentPingFederate
  property_count: 2
  slug: auth0-updateconnectionrequestcontentpingfederate
- name: UpdateConnectionRequestContentPlanningCenter
  property_count: 1
  slug: auth0-updateconnectionrequestcontentplanningcenter
- name: UpdateConnectionRequestContentSalesforce
  property_count: 1
  slug: auth0-updateconnectionrequestcontentsalesforce
- name: UpdateConnectionRequestContentSalesforceCommunity
  property_count: 1
  slug: auth0-updateconnectionrequestcontentsalesforcecommunity
- name: UpdateConnectionRequestContentSalesforceSandbox
  property_count: 1
  slug: auth0-updateconnectionrequestcontentsalesforcesandbox
- name: UpdateConnectionRequestContentSAML
  property_count: 2
  slug: auth0-updateconnectionrequestcontentsaml
- name: UpdateConnectionRequestContentSharepoint
  property_count: 2
  slug: auth0-updateconnectionrequestcontentsharepoint
- name: UpdateConnectionRequestContentShop
  property_count: 1
  slug: auth0-updateconnectionrequestcontentshop
- name: UpdateConnectionRequestContentShopify
  property_count: 1
  slug: auth0-updateconnectionrequestcontentshopify
- name: UpdateConnectionRequestContentSMS
  property_count: 1
  slug: auth0-updateconnectionrequestcontentsms
- name: UpdateConnectionRequestContentSoundcloud
  property_count: 1
  slug: auth0-updateconnectionrequestcontentsoundcloud
- name: UpdateConnectionRequestContentThirtySevenSignals
  property_count: 1
  slug: auth0-updateconnectionrequestcontentthirtysevensignals
- name: UpdateConnectionRequestContentTwitter
  property_count: 1
  slug: auth0-updateconnectionrequestcontenttwitter
- name: UpdateConnectionRequestContentUntappd
  property_count: 1
  slug: auth0-updateconnectionrequestcontentuntappd
- name: UpdateConnectionRequestContentVkontakte
  property_count: 1
  slug: auth0-updateconnectionrequestcontentvkontakte
- name: UpdateConnectionRequestContentWeibo
  property_count: 1
  slug: auth0-updateconnectionrequestcontentweibo
- name: UpdateConnectionRequestContentWindowsLive
  property_count: 1
  slug: auth0-updateconnectionrequestcontentwindowslive
- name: UpdateConnectionRequestContentWordpress
  property_count: 1
  slug: auth0-updateconnectionrequestcontentwordpress
- name: UpdateConnectionRequestContentYahoo
  property_count: 1
  slug: auth0-updateconnectionrequestcontentyahoo
- name: UpdateConnectionRequestContentYandex
  property_count: 1
  slug: auth0-updateconnectionrequestcontentyandex
- name: UpdateConnectionResponseContent
  property_count: 12
  slug: auth0-updateconnectionresponsecontent
- name: UpdateCustomDomainRequestContent
  property_count: 4
  slug: auth0-updatecustomdomainrequestcontent
- name: UpdateCustomDomainResponseContent
  property_count: 12
  slug: auth0-updatecustomdomainresponsecontent
- name: UpdateDefaultCanonicalDomainResponseContent
  property_count: 1
  slug: auth0-updatedefaultcanonicaldomainresponsecontent
- name: UpdateDefaultCustomDomainResponseContent
  property_count: 13
  slug: auth0-updatedefaultcustomdomainresponsecontent
- name: UpdateDefaultDomainResponseContent
  property_count: 0
  slug: auth0-updatedefaultdomainresponsecontent
- name: UpdateDirectoryProvisioningRequestContent
  property_count: 3
  slug: auth0-updatedirectoryprovisioningrequestcontent
- name: UpdateDirectoryProvisioningResponseContent
  property_count: 11
  slug: auth0-updatedirectoryprovisioningresponsecontent
- name: UpdateEmailProviderRequestContent
  property_count: 5
  slug: auth0-updateemailproviderrequestcontent
- name: UpdateEmailProviderResponseContent
  property_count: 5
  slug: auth0-updateemailproviderresponsecontent
- name: UpdateEmailTemplateRequestContent
  property_count: 9
  slug: auth0-updateemailtemplaterequestcontent
- name: UpdateEmailTemplateResponseContent
  property_count: 9
  slug: auth0-updateemailtemplateresponsecontent
- name: UpdateEnabledClientConnectionsRequestContent
  property_count: 0
  slug: auth0-updateenabledclientconnectionsrequestcontent
- name: UpdateEventStreamRequestContent
  property_count: 4
  slug: auth0-updateeventstreamrequestcontent
- name: UpdateEventStreamResponseContent
  property_count: 0
  slug: auth0-updateeventstreamresponsecontent
- name: UpdateFlowRequestContent
  property_count: 2
  slug: auth0-updateflowrequestcontent
- name: UpdateFlowResponseContent
  property_count: 6
  slug: auth0-updateflowresponsecontent
- name: UpdateFlowsVaultConnectionRequestContent
  property_count: 2
  slug: auth0-updateflowsvaultconnectionrequestcontent
- name: UpdateFlowsVaultConnectionResponseContent
  property_count: 10
  slug: auth0-updateflowsvaultconnectionresponsecontent
- name: UpdateFlowsVaultConnectionSetup
  property_count: 0
  slug: auth0-updateflowsvaultconnectionsetup
- name: UpdateFormRequestContent
  property_count: 8
  slug: auth0-updateformrequestcontent
- name: UpdateFormResponseContent
  property_count: 13
  slug: auth0-updateformresponsecontent
- name: UpdateGuardianFactorDuoSettingsRequestContent
  property_count: 3
  slug: auth0-updateguardianfactorduosettingsrequestcontent
- name: UpdateGuardianFactorDuoSettingsResponseContent
  property_count: 3
  slug: auth0-updateguardianfactorduosettingsresponsecontent
- name: UpdateGuardianFactorsProviderPushNotificationApnsRequestContent
  property_count: 3
  slug: auth0-updateguardianfactorsproviderpushnotificationapnsrequestcont
- name: UpdateGuardianFactorsProviderPushNotificationApnsResponseContent
  property_count: 2
  slug: auth0-updateguardianfactorsproviderpushnotificationapnsresponsecon
- name: UpdateGuardianFactorsProviderPushNotificationFcmRequestContent
  property_count: 1
  slug: auth0-updateguardianfactorsproviderpushnotificationfcmrequestconte
- name: UpdateGuardianFactorsProviderPushNotificationFcmResponseContent
  property_count: 0
  slug: auth0-updateguardianfactorsproviderpushnotificationfcmresponsecont
- name: UpdateGuardianFactorsProviderPushNotificationFcmv1RequestContent
  property_count: 1
  slug: auth0-updateguardianfactorsproviderpushnotificationfcmv1requestcon
- name: UpdateGuardianFactorsProviderPushNotificationFcmv1ResponseContent
  property_count: 0
  slug: auth0-updateguardianfactorsproviderpushnotificationfcmv1responseco
- name: UpdateGuardianFactorsProviderPushNotificationSnsRequestContent
  property_count: 5
  slug: auth0-updateguardianfactorsproviderpushnotificationsnsrequestconte
- name: UpdateGuardianFactorsProviderPushNotificationSnsResponseContent
  property_count: 5
  slug: auth0-updateguardianfactorsproviderpushnotificationsnsresponsecont
- name: UpdateHookRequestContent
  property_count: 4
  slug: auth0-updatehookrequestcontent
- name: UpdateHookResponseContent
  property_count: 6
  slug: auth0-updatehookresponsecontent
- name: UpdateHookSecretRequestContent
  property_count: 0
  slug: auth0-updatehooksecretrequestcontent
- name: UpdateLogStreamRequestContent
  property_count: 6
  slug: auth0-updatelogstreamrequestcontent
- name: UpdateLogStreamResponseContent
  property_count: 0
  slug: auth0-updatelogstreamresponsecontent
- name: UpdateNetworkAclRequestContent
  property_count: 4
  slug: auth0-updatenetworkaclrequestcontent
- name: UpdateNetworkAclResponseContent
  property_count: 7
  slug: auth0-updatenetworkaclresponsecontent
- name: UpdateOrganizationAllConnectionRequestContent
  property_count: 6
  slug: auth0-updateorganizationallconnectionrequestcontent
- name: UpdateOrganizationAllConnectionResponseContent
  property_count: 8
  slug: auth0-updateorganizationallconnectionresponsecontent
- name: UpdateOrganizationConnectionRequestContent
  property_count: 3
  slug: auth0-updateorganizationconnectionrequestcontent
- name: UpdateOrganizationConnectionResponseContent
  property_count: 5
  slug: auth0-updateorganizationconnectionresponsecontent
- name: UpdateOrganizationDiscoveryDomainRequestContent
  property_count: 2
  slug: auth0-updateorganizationdiscoverydomainrequestcontent
- name: UpdateOrganizationDiscoveryDomainResponseContent
  property_count: 6
  slug: auth0-updateorganizationdiscoverydomainresponsecontent
- name: UpdateOrganizationRequestContent
  property_count: 5
  slug: auth0-updateorganizationrequestcontent
- name: UpdateOrganizationResponseContent
  property_count: 6
  slug: auth0-updateorganizationresponsecontent
- name: UpdatePhoneTemplateRequestContent
  property_count: 2
  slug: auth0-updatephonetemplaterequestcontent
- name: UpdatePhoneTemplateResponseContent
  property_count: 7
  slug: auth0-updatephonetemplateresponsecontent
- name: UpdateRefreshTokenRequestContent
  property_count: 1
  slug: auth0-updaterefreshtokenrequestcontent
- name: UpdateRefreshTokenResponseContent
  property_count: 12
  slug: auth0-updaterefreshtokenresponsecontent
- name: UpdateResourceServerRequestContent
  property_count: 16
  slug: auth0-updateresourceserverrequestcontent
- name: UpdateResourceServerResponseContent
  property_count: 21
  slug: auth0-updateresourceserverresponsecontent
- name: UpdateRiskAssessmentsSettingsNewDeviceRequestContent
  property_count: 1
  slug: auth0-updateriskassessmentssettingsnewdevicerequestcontent
- name: UpdateRiskAssessmentsSettingsNewDeviceResponseContent
  property_count: 1
  slug: auth0-updateriskassessmentssettingsnewdeviceresponsecontent
- name: UpdateRiskAssessmentsSettingsRequestContent
  property_count: 1
  slug: auth0-updateriskassessmentssettingsrequestcontent
- name: UpdateRiskAssessmentsSettingsResponseContent
  property_count: 1
  slug: auth0-updateriskassessmentssettingsresponsecontent
- name: UpdateRoleRequestContent
  property_count: 2
  slug: auth0-updaterolerequestcontent
- name: UpdateRoleResponseContent
  property_count: 3
  slug: auth0-updateroleresponsecontent
- name: UpdateRuleRequestContent
  property_count: 4
  slug: auth0-updaterulerequestcontent
- name: UpdateRuleResponseContent
  property_count: 6
  slug: auth0-updateruleresponsecontent
- name: UpdateScimConfigurationRequestContent
  property_count: 2
  slug: auth0-updatescimconfigurationrequestcontent
- name: UpdateScimConfigurationResponseContent
  property_count: 8
  slug: auth0-updatescimconfigurationresponsecontent
- name: UpdateSelfServiceProfileRequestContent
  property_count: 6
  slug: auth0-updateselfserviceprofilerequestcontent
- name: UpdateSelfServiceProfileResponseContent
  property_count: 9
  slug: auth0-updateselfserviceprofileresponsecontent
- name: UpdateSessionRequestContent
  property_count: 1
  slug: auth0-updatesessionrequestcontent
- name: UpdateSessionResponseContent
  property_count: 13
  slug: auth0-updatesessionresponsecontent
- name: UpdateSettingsRequestContent
  property_count: 3
  slug: auth0-updatesettingsrequestcontent
- name: UpdateSettingsResponseContent
  property_count: 3
  slug: auth0-updatesettingsresponsecontent
- name: UpdateSupplementalSignalsRequestContent
  property_count: 1
  slug: auth0-updatesupplementalsignalsrequestcontent
- name: UpdateSuspiciousIPThrottlingSettingsRequestContent
  property_count: 4
  slug: auth0-updatesuspiciousipthrottlingsettingsrequestcontent
- name: UpdateSuspiciousIPThrottlingSettingsResponseContent
  property_count: 4
  slug: auth0-updatesuspiciousipthrottlingsettingsresponsecontent
- name: UpdateTenantSettingsRequestContent
  property_count: 36
  slug: auth0-updatetenantsettingsrequestcontent
- name: UpdateTenantSettingsResponseContent
  property_count: 37
  slug: auth0-updatetenantsettingsresponsecontent
- name: UpdateTokenExchangeProfileRequestContent
  property_count: 2
  slug: auth0-updatetokenexchangeprofilerequestcontent
- name: UpdateTokenQuota
  property_count: 1
  slug: auth0-updatetokenquota
- name: UpdateUniversalLoginTemplateRequestContent
  property_count: 0
  slug: auth0-updateuniversallogintemplaterequestcontent
- name: UpdateUserAttributeProfileRequestContent
  property_count: 3
  slug: auth0-updateuserattributeprofilerequestcontent
- name: UpdateUserAttributeProfileResponseContent
  property_count: 4
  slug: auth0-updateuserattributeprofileresponsecontent
- name: UpdateUserAuthenticationMethodRequestContent
  property_count: 2
  slug: auth0-updateuserauthenticationmethodrequestcontent
- name: UpdateUserAuthenticationMethodResponseContent
  property_count: 14
  slug: auth0-updateuserauthenticationmethodresponsecontent
- name: UpdateUserRequestContent
  property_count: 18
  slug: auth0-updateuserrequestcontent
- name: UpdateUserResponseContent
  property_count: 21
  slug: auth0-updateuserresponsecontent
- name: UpdateVerifiableCredentialTemplateRequestContent
  property_count: 6
  slug: auth0-updateverifiablecredentialtemplaterequestcontent
- name: UpdateVerifiableCredentialTemplateResponseContent
  property_count: 9
  slug: auth0-updateverifiablecredentialtemplateresponsecontent
- name: UserResponseSchema
  property_count: 21
  slug: auth0-user-response-schema
- name: Auth0 User
  property_count: 0
  slug: auth0-user
- name: UserAppMetadataSchema
  property_count: 0
  slug: auth0-userappmetadataschema
- name: UserAttributeProfile
  property_count: 4
  slug: auth0-userattributeprofile
- name: UserAttributeProfileId
  property_count: 0
  slug: auth0-userattributeprofileid
- name: UserAttributeProfileName
  property_count: 0
  slug: auth0-userattributeprofilename
- name: UserAttributeProfileOidcMapping
  property_count: 2
  slug: auth0-userattributeprofileoidcmapping
- name: UserAttributeProfilePatchUserId
  property_count: 0
  slug: auth0-userattributeprofilepatchuserid
- name: UserAttributeProfileSamlMapping
  property_count: 0
  slug: auth0-userattributeprofilesamlmapping
- name: UserAttributeProfileStrategyOverrides
  property_count: 8
  slug: auth0-userattributeprofilestrategyoverrides
- name: UserAttributeProfileStrategyOverridesMapping
  property_count: 3
  slug: auth0-userattributeprofilestrategyoverridesmapping
- name: UserAttributeProfileStrategyOverridesUserId
  property_count: 8
  slug: auth0-userattributeprofilestrategyoverridesuserid
- name: UserAttributeProfileStrategyOverridesUserIdMapping
  property_count: 3
  slug: auth0-userattributeprofilestrategyoverridesuseridmapping
- name: UserAttributeProfileTemplate
  property_count: 3
  slug: auth0-userattributeprofiletemplate
- name: UserAttributeProfileTemplateItem
  property_count: 3
  slug: auth0-userattributeprofiletemplateitem
- name: UserAttributeProfileUserAttributeAdditionalProperties
  property_count: 8
  slug: auth0-userattributeprofileuserattributeadditionalproperties
- name: UserAttributeProfileUserAttributes
  property_count: 0
  slug: auth0-userattributeprofileuserattributes
- name: UserAttributeProfileUserId
  property_count: 4
  slug: auth0-userattributeprofileuserid
- name: UserAttributeProfileUserIdOidcMappingEnum
  property_count: 0
  slug: auth0-userattributeprofileuseridoidcmappingenum
- name: UserAttributeProfileUserIdOidcStrategyOverrideMapping
  property_count: 0
  slug: auth0-userattributeprofileuseridoidcstrategyoverridemapping
- name: UserAttributeProfileUserIdSamlMapping
  property_count: 0
  slug: auth0-userattributeprofileuseridsamlmapping
- name: UserAuthenticationMethod
  property_count: 20
  slug: auth0-userauthenticationmethod
- name: UserAuthenticationMethodProperties
  property_count: 2
  slug: auth0-userauthenticationmethodproperties
- name: UserAuthenticationMethodPropertiesEnum
  property_count: 0
  slug: auth0-userauthenticationmethodpropertiesenum
- name: UserBlockIdentifier
  property_count: 3
  slug: auth0-userblockidentifier
- name: UserDateSchema
  property_count: 0
  slug: auth0-userdateschema
- name: UserEnrollmentAuthMethodEnum
  property_count: 0
  slug: auth0-userenrollmentauthmethodenum
- name: UserEnrollmentStatusEnum
  property_count: 0
  slug: auth0-userenrollmentstatusenum
- name: UserGrant
  property_count: 5
  slug: auth0-usergrant
- name: UserGroupsResponseSchema
  property_count: 1
  slug: auth0-usergroupsresponseschema
- name: UserId
  property_count: 0
  slug: auth0-userid
- name: UserIdentity
  property_count: 8
  slug: auth0-useridentity
- name: UserIdentityProviderEnum
  property_count: 0
  slug: auth0-useridentityproviderenum
- name: UserIdentitySchema
  property_count: 8
  slug: auth0-useridentityschema
- name: UserListLogOffsetPaginatedResponseContent
  property_count: 5
  slug: auth0-userlistlogoffsetpaginatedresponsecontent
- name: UserListLogResponseContent
  property_count: 0
  slug: auth0-userlistlogresponsecontent
- name: UserMetadata
  property_count: 0
  slug: auth0-usermetadata
- name: UserMetadataSchema
  property_count: 0
  slug: auth0-usermetadataschema
- name: UserMultifactorProviderEnum
  property_count: 0
  slug: auth0-usermultifactorproviderenum
- name: UsernameAllowedTypes
  property_count: 2
  slug: auth0-usernameallowedtypes
- name: UsernameAttribute
  property_count: 4
  slug: auth0-usernameattribute
- name: UsernameValidation
  property_count: 3
  slug: auth0-usernamevalidation
- name: UserPermissionSchema
  property_count: 5
  slug: auth0-userpermissionschema
- name: UserProfileData
  property_count: 8
  slug: auth0-userprofiledata
- name: UserResponseSchema
  property_count: 21
  slug: auth0-userresponseschema
- name: UsersEnrollment
  property_count: 9
  slug: auth0-usersenrollment
- name: VerifiableCredentialTemplateResponse
  property_count: 9
  slug: auth0-verifiablecredentialtemplateresponse
- name: VerificationMethodEnum
  property_count: 0
  slug: auth0-verificationmethodenum
- name: VerifyEmailTicketRequestContent
  property_count: 7
  slug: auth0-verify-email-ticket-request-content
- name: VerifyEmailTicketResponseContent
  property_count: 1
  slug: auth0-verify-email-ticket-response-content
- name: VerifyCustomDomainResponseContent
  property_count: 12
  slug: auth0-verifycustomdomainresponsecontent
- name: VerifyEmailTicketRequestContent
  property_count: 7
  slug: auth0-verifyemailticketrequestcontent
- name: VerifyEmailTicketResponseContent
  property_count: 1
  slug: auth0-verifyemailticketresponsecontent
- name: WriteAuthorizationModelResponse
  property_count: 1
  slug: auth0-write-authorization-model-response
- name: WriteRequestDeletes
  property_count: 2
  slug: auth0-write-request-deletes
- name: WriteRequestWrites
  property_count: 2
  slug: auth0-write-request-writes
- name: X509CertificateCredential
  property_count: 3
  slug: auth0-x509certificatecredential
- name: X509CertificateCredentialTypeEnum
  property_count: 0
  slug: auth0-x509certificatecredentialtypeenum
json_structures:
- name: Auth0 Action Structure
  property_count: 0
  slug: auth0-action-structure
- name: Auth0 Client Structure
  property_count: 0
  slug: auth0-client-structure
- name: Auth0 Connection Structure
  property_count: 0
  slug: auth0-connection-structure
- name: Auth0 Eventstream Structure
  property_count: 0
  slug: auth0-eventstream-structure
- name: Auth0 Fga Model Structure
  property_count: 0
  slug: auth0-fga-model-structure
- name: Auth0 Fga Tuple Structure
  property_count: 0
  slug: auth0-fga-tuple-structure
- name: Auth0 Organization Member Structure
  property_count: 0
  slug: auth0-organization-member-structure
- name: Auth0 Organization Structure
  property_count: 0
  slug: auth0-organization-structure
- name: Auth0 Resourceserver Structure
  property_count: 0
  slug: auth0-resourceserver-structure
- name: Auth0 Role Structure
  property_count: 0
  slug: auth0-role-structure
- name: Auth0 Structure
  property_count: 0
  slug: auth0-structure
- name: Auth0 Tenant Structure
  property_count: 0
  slug: auth0-tenant-structure
- name: Auth0 User Structure
  property_count: 0
  slug: auth0-user-structure
jsonld:
- class_count: 38
  name: Auth0 Context
  property_count: 0
  slug: auth0-context
layout: provider
mcp_servers:
- description: ''
  name: Auth0 MCP Server
  slug: auth0-mcp-server
modified: '2026-09-16'
name: Auth0
nav: Providers
network: true
overview: 'Auth0 publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 81 APIs, including Actions API, Anomaly API, Assertions API, and 78 more. Tagged areas include Auth0, AI Agents, Authentication, Authorization, and FGA.


  The Auth0 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 6 Spectral governance rulesets.


  Auth0''s developer surface includes CLI, API reference, authentication, documentation, getting-started guide, engineering blog, signup flow, and 75 more developer resources.'
plans:
- name: Auth0 Plans Pricing
  plan_count: 4
  slug: auth0-plans-pricing
- name: Auth0 Price Estimates
  plan_count: 0
  slug: auth0-price-estimates
random_paper: 2
rate_limits:
- limit_count: 14
  name: Auth0 Rate Limits
  slug: auth0-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Auth0 — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 7
  slug: auth0-asyncapi-spectral-rules
- authorship: unmarked
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: Auth0 — authentication rules
  rule_count: 3
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 3
  slug: auth0-authentication-rules
- authorship: unmarked
  effective_rule_count: 43
  extends:
  - spectral:oas
  name: Auth0 — fga rules
  rule_count: 2
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 1
  slug: auth0-fga-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Auth0 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: auth0-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Auth0 — management rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 3
  slug: auth0-management-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Auth0 API Rules
  rule_count: 64
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 20
  slug: auth0-rules
scopes:
- name: Auth0 Scopes
  scope_count: 221
  slug: auth0-scopes
  summary_line: 221 scopes · clientCredentials
score:
  band: exemplar
  composite: 85.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: base
      contribution: 2.72
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 72.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 85.02
  coverage:
    artifact_dirs: 49
    catalog_earned: 88.0
    catalog_earned_first_party: 24.0
    catalog_gap: 27.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 45.5
    contract_quality: 77.6
    developer_ergonomics: 72.7
    discoverability: 82.1
    operational_transparency: 76.2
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
  open_source:
    applies: true
    score: 100.0
  previous_composite: 85.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 92.3
      derived: 0
      marker_coverage: 66.7
      total: 78
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/auth0/auth0-2026-06-20T172604.png
security:
- kind: authentication
  name: Auth0 Authentication
  slug: auth0-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Auth0 Domain Security
  slug: auth0-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Auth0 Vulnerability Disclosure
  slug: auth0-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Auth0 Trust Center
  slug: auth0-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR, FIPS 140
skill_count: 4
skills:
- name: auth0-create-and-retrieve-user
  slug: auth0-create-and-retrieve-user
  url: https://artifacts.apis.io/auth0/skills/auth0-create-and-retrieve-user.md
- name: auth0-create-client-and-rotate-secret
  slug: auth0-create-client-and-rotate-secret
  url: https://artifacts.apis.io/auth0/skills/auth0-create-client-and-rotate-secret.md
- name: auth0-create-org-and-add-connection
  slug: auth0-create-org-and-add-connection
  url: https://artifacts.apis.io/auth0/skills/auth0-create-org-and-add-connection.md
- name: auth0-manage-role-permissions
  slug: auth0-manage-role-permissions
  url: https://artifacts.apis.io/auth0/skills/auth0-manage-role-permissions.md
slug: auth0
solutions:
- description: Comprehensive CIAM solution for customer-facing applications with self-service registration, social login, and adaptive MFA.
  name: Customer Identity Access Management
- description: Enterprise identity management for employees with federation, MFA, and SSO across all applications.
  name: Workforce Identity
- description: Multi-tenant identity infrastructure for SaaS platforms requiring per-customer branding, SSO, and user management.
  name: B2B SaaS Identity
- description: Secure agent identity, token vaulting, async authorization, and FGA-powered RAG; named "Most Innovative AI Infrastructure Security Solution 2026."
  name: AI Agent Security
tags:
- Auth0
- AI Agents
- Authentication
- Authorization
- FGA
- Identity and Access Management
- MCP
- OAuth
- Okta
- OpenID Connect
- SAML
- Security
- SCIM
- Identity Federation
use_cases:
- description: Add secure, scalable authentication to customer-facing web and mobile applications with social login and passwordless options.
  name: Customer Identity
- description: Federate with enterprise IdPs for employee authentication with SSO, MFA, and SCIM provisioning.
  name: Workforce Identity
- description: Provide multi-tenant identity for SaaS applications with per-customer organization management and custom login flows.
  name: B2B Identity
- description: Secure REST and GraphQL APIs using OAuth 2.0 access tokens with audience and scope validation.
  name: API Authorization
- description: Issue OAuth 2.0 client credentials tokens for service-to-service API authentication without user involvement.
  name: Machine-to-Machine Auth
- description: Issue dedicated agent identities; broker user-delegated tokens to third-party APIs via Token Vault; enforce FGA on RAG retrieval.
  name: AI Agent Identity
- description: Auth for MCP (GA) secures Model Context Protocol servers using Client ID Metadata Registration and On-Behalf-Of Token Exchange.
  name: MCP Server Authentication
website: https://auth0.com/
---
