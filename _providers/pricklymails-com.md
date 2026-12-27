---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 14
  name: pricklymails-com Agentic Access
  operation_count: 132
  slug: pricklymails-com-agentic-access
  summary_line: 132 operations · 74 acting · 14 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: The authenticated user's own profile, email, password, and 2FA.
  name: pricklymails-com Account API
  phrasing_intents:
  - id: get_me
    intent: Get my own profile
    question: What are my own user profile details?
  - id: get_2fa_status
    intent: Check whether 2FA is enabled
    question: Is two-factor authentication turned on for my account?
  - id: disable_2fa
    intent: Disable two-factor authentication
    question: How do I turn off two-factor authentication on my account?
  - id: enable_2fa
    intent: Start setting up two-factor authentication
    question: How do I turn on two-factor authentication for my account?
  - id: verify_2fa_setup
    intent: Activate two-factor authentication
    question: How do I finish setting up two-factor authentication?
  - id: change_locale
    intent: Change the language of my emails
    question: Can I switch the language of my transactional emails?
  - id: get_user
    intent: Get a user's profile by UUID
    question: Can I look up another user's profile from their public UUID?
  - id: delete_user
    intent: Delete my own account
    question: How do I permanently delete my account?
  phrasing_ops: 10
  slug: pricklymails-com-account-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: The AI agents allowed to act on your account, each with its own scopes.
  name: pricklymails-com Agents API
  phrasing_intents:
  - id: list_agents
    intent: List the account's agents
    question: Which agents has my account created?
  - id: create_agent
    intent: Create an agent with its own scopes
    question: How do I create an agent that can only read emails?
  - id: get_agent
    intent: Get one agent
    question: What scopes does a particular agent have?
  - id: revoke_agent
    intent: Revoke an agent's access
    question: How do I stop an agent from authenticating?
  phrasing_ops: 4
  slug: pricklymails-com-agents-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Create, list, update, and revoke API keys, and inspect the key in use.
  name: pricklymails-com API Keys API
  phrasing_intents:
  - id: list_api_keys
    intent: List my API keys
    question: Which API keys do I own?
  - id: create_api_key
    intent: Create an API key
    question: How do I generate a new API key?
  - id: get_current_key
    intent: Check the key I'm calling with
    question: What does the key I'm authenticated with look like?
  - id: get_api_key
    intent: Get an API key
    question: Can I look up one API key by its UUID?
  - id: revoke_api_key
    intent: Revoke an API key
    question: How do I stop an API key from authenticating?
  - id: update_api_key
    intent: Rename or re-enable checks on an API key
    question: Can I rename an existing API key?
  phrasing_ops: 6
  slug: pricklymails-com-api-keys-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Registration, login, token refresh, password reset, and 2FA.
  name: pricklymails-com Auth API
  phrasing_intents:
  - id: verify_2fa
    intent: Complete a sign-in with two-factor authentication
    question: How do I finish logging in after my phone app gives me a TOTP code?
  - id: confirm
    intent: Confirm a new account with its signup code
    question: How do I confirm my account after signing up?
  - id: forgot_password
    intent: Request a password reset email
    question: How do I get a password reset link if I forgot my password?
  - id: login
    intent: Sign in with email and password
    question: How do I sign in with my email and password?
  - id: logout
    intent: Sign out and revoke the refresh token
    question: How do I sign out of my account?
  - id: refresh
    intent: Exchange the refresh token for a new access token
    question: How do I get a new access token without logging in again?
  - id: register
    intent: Start creating an account with an email and password
    question: How do I sign up for a new account?
  - id: resend_confirmation
    intent: Resend the signup confirmation code
    question: How do I get a new confirmation code if the first one expired?
  phrasing_ops: 11
  slug: pricklymails-com-auth-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: 'Verify a list of addresses: submit, append, list, and read the results.'
  name: pricklymails-com Batches API
  phrasing_intents:
  - id: list_batches
    intent: List bulk verification batches
    question: Which bulk verification batches have I submitted?
  - id: submit_batch
    intent: Submit a batch of emails for verification
    question: How do I verify a list of email addresses in bulk?
  - id: get_batch
    intent: Get a batch's status and progress
    question: Is my bulk verification batch finished yet?
  - id: append_batch_emails
    intent: Add more emails to an open batch
    question: Can I keep adding emails to a batch after the first submission?
  - id: get_batch_results
    intent: Get per-email results of a batch
    question: What verdict did each email in my batch get?
  phrasing_ops: 5
  slug: pricklymails-com-batches-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Checkout and billing portal sessions.
  name: pricklymails-com Billing API
  phrasing_intents:
  - id: create_checkout_session
    intent: Start a checkout for a plan or top-up
    question: How do I send a customer to a hosted checkout to buy a plan or top up their tokens?
  - id: create_billing_portal_session
    intent: Open the billing portal for a customer
    question: How does a customer manage their subscription and payment details after signup?
  phrasing_ops: 2
  slug: pricklymails-com-billing-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Public, unauthenticated pricing and plan configuration.
  name: pricklymails-com Config API
  phrasing_intents:
  - id: get_config
    intent: Get the plan grid and pricing
    question: What plans and top-up pricing does Pricklymails offer?
  phrasing_ops: 1
  slug: pricklymails-com-config-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Your verification jobs and their details.
  name: pricklymails-com Jobs API
  phrasing_intents:
  - id: list_jobs
    intent: List verification jobs
    question: Which email verification jobs have I run?
  - id: get_job
    intent: Get a verification job and its results
    question: What did each check find for one verification job?
  phrasing_ops: 2
  slug: pricklymails-com-jobs-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: What happened on your account, as a read-only history.
  name: pricklymails-com Notifications API
  phrasing_intents:
  - id: list_notifications
    intent: List account notifications
    question: What notifications have arrived for my account?
  - id: mark_notifications_seen
    intent: Mark notifications as seen
    question: How do I tell the app notifications are no longer new?
  phrasing_ops: 2
  slug: pricklymails-com-notifications-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: 'OAuth 2.1 authorization server: dynamic client registration (RFC 7591), discovery metadata (RFC 8414), and the authorization-code-with-PKCE flow (authorize, consent, token).'
  name: pricklymails-com OAuth API
  phrasing_intents:
  - id: authorization_server_metadata
    intent: Get the OAuth authorization server metadata
    question: Where is the OAuth authorization server metadata document?
  - id: authorize
    intent: Start the authorization code flow with PKCE
    question: How do I start the authorization code flow with PKCE?
  - id: authorize_consent
    intent: Record the user's consent on an authorization request
    question: How does a user approve an authorization request?
  - id: register_client
    intent: Register a public OAuth client
    question: How do I register a public OAuth client without a client secret?
  - id: token
    intent: Exchange a code or refresh token for an access token
    question: How do I redeem an authorization code for an access token?
  phrasing_ops: 5
  slug: pricklymails-com-oauth-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: The authenticated user's active sessions.
  name: pricklymails-com Sessions API
  phrasing_intents:
  - id: list_sessions
    intent: List my active sessions
    question: Which sessions are currently active on my account?
  - id: revoke_session
    intent: Revoke one of my sessions
    question: How do I sign myself out of a session on another device?
  phrasing_ops: 2
  slug: pricklymails-com-sessions-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Your usage statistics, and the public service figures.
  name: pricklymails-com Stats API
  phrasing_intents:
  - id: get_stats_overview
    intent: Get my usage overview
    question: How has my verification activity trended over the last month?
  - id: get_public_stats
    intent: Get the public service figures
    question: What is the all-time verification count for the service?
  phrasing_ops: 2
  slug: pricklymails-com-stats-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: The caller's subscription plan and status.
  name: pricklymails-com Subscription API
  phrasing_intents:
  - id: get_subscription
    intent: Get my active subscription
    question: Which subscription plan am I on right now?
  phrasing_ops: 1
  slug: pricklymails-com-subscription-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Verify one address and read its result.
  name: pricklymails-com Verification API
  phrasing_intents:
  - id: submit_verification
    intent: Verify a single email address
    question: How do I check whether an email address is valid and deliverable?
  - id: get_verification
    intent: Get a single email verification result
    question: What was the outcome of a single email verification I submitted?
  phrasing_ops: 2
  slug: pricklymails-com-verification-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Your token balance and its ledger.
  name: pricklymails-com Wallet API
  phrasing_intents:
  - id: get_wallet_balance
    intent: Check my current credit balance
    question: How much credit do I have left in my wallet?
  - id: get_balance_history
    intent: Get my wallet balance history
    question: How has my wallet credit changed over time?
  - id: list_wallet_transactions
    intent: List my wallet transactions
    question: What has happened to my wallet balance recently?
  - id: list_wallet_transaction_groups
    intent: Group my wallet transactions by verification job
    question: Which wallet transactions belong to the same verification job?
  phrasing_ops: 4
  slug: pricklymails-com-wallet-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Webhook endpoints that receive your verification events.
  name: pricklymails-com Webhooks API
  phrasing_intents:
  - id: list_webhooks
    intent: List my webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: create_webhook
    intent: Create a webhook endpoint
    question: How do I get job completion events pushed to my server?
  - id: get_webhook
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook have?
  - id: delete_webhook
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving deliveries?
  - id: update_webhook
    intent: Update a webhook endpoint
    question: Can I pause a webhook without deleting it?
  - id: list_webhook_deliveries
    intent: List a webhook's delivery attempts
    question: Did my webhook receive the job completion event?
  - id: test_webhook
    intent: Send a test delivery to a webhook
    question: How do I check my webhook receiver and signature verification?
  phrasing_ops: 7
  slug: pricklymails-com-webhooks-api
artifact_total: 70
common:
- group: other
  href: https://artifacts.apis.io/pricklymails-com/capabilities/pricklymails-com-capability-edges.yml
  title: pricklymails-com Business Capability Map
  type: CapabilityMap
  url: capabilities/pricklymails-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pricklymails-com/agentic-access/pricklymails-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pricklymails-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pricklymails-com/rate-limits/pricklymails-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pricklymails-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pricklymails-com/rules/pricklymails-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pricklymails-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pricklymails-com/json-ld/pricklymails-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pricklymails-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pricklymails-com/vocabulary/pricklymails-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pricklymails-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pricklymails-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pricklymails-com/data-model/pricklymails-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pricklymails-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pricklymails-com/changelog/pricklymails-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pricklymails-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pricklymails-com/authentication/pricklymails-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pricklymails-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pricklymails-com/errors/pricklymails-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pricklymails-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pricklymails-com/conformance/pricklymails-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pricklymails-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pricklymails-com/llms/pricklymails-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pricklymails-com-llms.txt
- group: build
  href: https://artifacts.apis.io/pricklymails-com/mcp/pricklymails-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pricklymails-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pricklymails-com/mcp/pricklymails-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pricklymails-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pricklymails-com/well-known/pricklymails-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pricklymails-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pricklymails-com/hosts/pricklymails-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pricklymails-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://pricklymails.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://pricklymails.com/changelog
- group: auth
  href: https://artifacts.apis.io/pricklymails-com/security/pricklymails-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricklymails-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pricklymails.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pricklymails.com/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://pricklymails.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://pricklymails.com/docs/authentication
- group: docs
  title: ''
  type: APIReference
  url: https://pricklymails.com/docs/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://pricklymails.com/docs/billing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pricklymails.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pricklymails.com/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://pricklymails.com/roadmap
- group: commercial
  href: https://artifacts.apis.io/pricklymails-com/terms/pricklymails-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pricklymails-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pricklymails-com/privacy/pricklymails-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pricklymails-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pricklymails-com/eligibility/pricklymails-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pricklymails-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pricklymails-com/ai-preferences/pricklymails-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pricklymails-com-ai-preferences.yml
created: '2026-10-31'
description: PricklyMails provides an EU‑hosted real‑time email verification API that checks syntax, MX records, and probes mailboxes via SMTP where allowed. It flags disposable and role addresses, returns honest verdicts, and refunds checks that cannot be completed. The service is billed per verification using a prepaid token wallet, supports OAuth 2.1 PKCE for AI agents, and offers webhooks, batch processing, and rate‑limit controls.
image: https://pricklymails.com/favicon.ico
json_schemas:
- name: AgentCreatedResponse
  property_count: 1
  slug: pricklymails-com-agent-created-response
- name: AgentResponse
  property_count: 8
  slug: pricklymails-com-agent-response
- name: ApiKeyResponse
  property_count: 13
  slug: pricklymails-com-api-key-response
- name: AppendEmailsRequest
  property_count: 4
  slug: pricklymails-com-append-emails-request
- name: AppendEmailsResponse
  property_count: 6
  slug: pricklymails-com-append-emails-response
- name: AuthResponse
  property_count: 3
  slug: pricklymails-com-auth-response
- name: AuthorizationServerMetadataResponse
  property_count: 10
  slug: pricklymails-com-authorization-server-metadata-response
- name: BalanceHistoryRangeResponse
  property_count: 1
  slug: pricklymails-com-balance-history-range-response
- name: BatchResponse
  property_count: 9
  slug: pricklymails-com-batch-response
- name: ChangeEmailRequest
  property_count: 2
  slug: pricklymails-com-change-email-request
- name: ChangePasswordRequest
  property_count: 2
  slug: pricklymails-com-change-password-request
- name: CheckoutSessionResponse
  property_count: 1
  slug: pricklymails-com-checkout-session-response
- name: ConfigResponse
  property_count: 4
  slug: pricklymails-com-config-response
- name: ConfirmAccountRequest
  property_count: 3
  slug: pricklymails-com-confirm-account-request
- name: ConfirmAccountResponse
  property_count: 4
  slug: pricklymails-com-confirm-account-response
- name: CreateAgentRequest
  property_count: 3
  slug: pricklymails-com-create-agent-request
- name: CreateCheckoutRequest
  property_count: 4
  slug: pricklymails-com-create-checkout-request
- name: CreatePortalRequest
  property_count: 1
  slug: pricklymails-com-create-portal-request
- name: Disable2FARequest
  property_count: 2
  slug: pricklymails-com-disable2-farequest
- name: Enable2FAResponse
  property_count: 3
  slug: pricklymails-com-enable2-faresponse
- name: GetVerificationResponse
  property_count: 3
  slug: pricklymails-com-get-verification-response
- name: ListAgentsResponse
  property_count: 3
  slug: pricklymails-com-list-agents-response
- name: ListBatchResultsResponse
  property_count: 3
  slug: pricklymails-com-list-batch-results-response
- name: ListJobsResponse
  property_count: 3
  slug: pricklymails-com-list-jobs-response
- name: ListNotificationsResponse
  property_count: 5
  slug: pricklymails-com-list-notifications-response
- name: LoginResponse
  property_count: 0
  slug: pricklymails-com-login-response
- name: MarkNotificationsSeenRequest
  property_count: 1
  slug: pricklymails-com-mark-notifications-seen-request
- name: MarkNotificationsSeenResponse
  property_count: 1
  slug: pricklymails-com-mark-notifications-seen-response
- name: PortalSessionResponse
  property_count: 1
  slug: pricklymails-com-portal-session-response
- name: PublicStatsResponse
  property_count: 3
  slug: pricklymails-com-public-stats-response
- name: RegisterRequest
  property_count: 4
  slug: pricklymails-com-register-request
- name: SessionResponse
  property_count: 7
  slug: pricklymails-com-session-response
- name: SignupPreviewResponse
  property_count: 3
  slug: pricklymails-com-signup-preview-response
- name: StatsOverviewResponse
  property_count: 6
  slug: pricklymails-com-stats-overview-response
- name: SubmitBatchRequest
  property_count: 5
  slug: pricklymails-com-submit-batch-request
- name: SubmitBatchResponse
  property_count: 6
  slug: pricklymails-com-submit-batch-response
- name: SubmitVerificationResponse
  property_count: 8
  slug: pricklymails-com-submit-verification-response
- name: SubscriptionResponse
  property_count: 9
  slug: pricklymails-com-subscription-response
- name: TokenRequest
  property_count: 6
  slug: pricklymails-com-token-request
- name: UserResponse
  property_count: 6
  slug: pricklymails-com-user-response
- name: Verify2FASetupRequest
  property_count: 1
  slug: pricklymails-com-verify2-fasetup-request
- name: WalletBalanceResponse
  property_count: 5
  slug: pricklymails-com-wallet-balance-response
- name: WalletTransactionGroupsResponse
  property_count: 3
  slug: pricklymails-com-wallet-transaction-groups-response
- name: WalletTransactionsResponse
  property_count: 3
  slug: pricklymails-com-wallet-transactions-response
- name: WebhookResponse
  property_count: 10
  slug: pricklymails-com-webhook-response
jsonld:
- class_count: 98
  name: Pricklymails Com Context
  property_count: 211
  slug: pricklymails-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pricklymails.com requiring OAuth.
  name: pricklymails-com MCP Server
  slug: pricklymails-com-mcp-yml
modified: '2026-10-31'
name: pricklymails-com
nav: Providers
network: true
overview: 'pricklymails-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Agents API, API Keys API, and 13 more. Tagged areas include Email Verification, Software-as-a-Service, Data Validation, and EU-hosted.


  The pricklymails-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pricklymails-com''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, pricing, and 27 more developer resources.'
plans:
- name: pricklymails-com Plans Pricing
  plan_count: 0
  slug: pricklymails-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: pricklymails-com Rate Limits
  slug: pricklymails-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: pricklymails-com API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 4
  slug: pricklymails-com-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.83
  coverage:
    artifact_dirs: 40
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 45.8
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pricklymails-com/pricklymails-com-2026-11-03T141605.png
security:
- kind: authentication
  name: pricklymails-com Authentication
  slug: pricklymails-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: pricklymails-com Domain Security
  slug: pricklymails-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: verify-email
  slug: verify-email
  url: https://artifacts.apis.io/pricklymails-com/skills/verify-email.md
slug: pricklymails-com
tags:
- Email Verification
- Software-as-a-Service
- Data Validation
- EU-hosted
website: https://pricklymails.com/
---
