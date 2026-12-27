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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 3
  name: SearchPipe Agentic Access
  operation_count: 116
  slug: searchpipe-tech-agentic-access
  summary_line: 116 operations · 34 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The account API from SearchPipe, covering account operations.
  name: SearchPipe Account API
  phrasing_intents:
  - id: account_balance_v1_account_balance_get
    intent: Check my account credit balance
    question: How many SearchPipe credits do I have left on my account?
  phrasing_ops: 1
  slug: searchpipe-tech-account-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The admin API from SearchPipe, covering admin operations.
  name: SearchPipe Admin API
  phrasing_intents:
  - id: admin_entry_admin__get
    intent: Open the admin portal
    question: How do I get to the admin dashboard without typing /admin/monitor?
  - id: admin_entry_admin_get
    intent: Redirect to admin monitor
    question: Is there a shortcut to the admin monitor page?
  - id: admin_login_page_admin_login_get
    intent: Open the admin login page
    question: Where do I log in as an admin?
  - id: admin_login_submit_admin_login_post
    intent: Log in as an admin
    question: How do I log in to the admin panel with my email and password?
  - id: admin_logout_admin_logout_get
    intent: Log out of the admin panel
    question: How do I log out of the admin panel?
  - id: list_users_admin_users_get
    intent: List users
    question: Who are the users in the platform?
  - id: update_user_admin_users__user_id__patch
    intent: Change a user's role or status
    question: How do I change a user's role to admin?
  - id: credits_overview_admin_credits_get
    intent: See total credits and user count
    question: What is the total credit balance across all accounts?
  phrasing_ops: 18
  slug: searchpipe-tech-admin-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The Agent Setup API from SearchPipe, covering agent setup operations.
  name: SearchPipe Agent Setup API
  phrasing_intents:
  - id: agent_setup_skill_agent_setup_SKILL_md_get
    intent: Get the agent setup skill guide
    question: What does the agent setup skill guide contain?
  phrasing_ops: 1
  slug: searchpipe-tech-agent-setup-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The api-keys API from SearchPipe, covering api-keys operations.
  name: SearchPipe API Keys API
  phrasing_intents:
  - id: create_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: list_all_api_keys_get
    intent: List my API keys
    question: Which API keys have I created?
  - id: reveal_default_api_keys_reveal_get
    intent: Reveal my default API key
    question: What is the plaintext of my default API key?
  - id: reveal_one_api_keys__key_id__reveal_get
    intent: Reveal a specific API key
    question: How do I see the plaintext of one particular API key?
  - id: revoke_api_keys__key_id__delete
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 5
  slug: searchpipe-tech-api-keys-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The auth API from SearchPipe, covering auth operations.
  name: SearchPipe Auth API
  phrasing_intents:
  - id: register_auth_register_post
    intent: Register with email and password
    question: How do I sign up with an email and password and get a free quota?
  - id: login_auth_login_post
    intent: Log in with email and password
    question: How do I log in after registering with an email and password?
  - id: refresh_auth_refresh_post
    intent: Refresh access and refresh tokens
    question: How do I get a new access token when my refresh token expires?
  - id: forgot_password_auth_forgot_password_post
    intent: Request a password reset email
    question: How do I reset my password if I forgot it?
  - id: reset_password_auth_reset_password_post
    intent: Reset a password with a token
    question: How do I set a new password after clicking a reset link?
  - id: oauth_github_auth_oauth_github_get
    intent: Start GitHub OAuth login
    question: How do I sign in with my GitHub account?
  - id: oauth_github_callback_auth_oauth_github_callback_get
    intent: Complete GitHub OAuth login
    question: What happens after I authorize GitHub and come back to the app?
  - id: oauth_google_auth_oauth_google_get
    intent: Start Google OAuth login
    question: How do I sign in with my Google account?
  phrasing_ops: 12
  slug: searchpipe-tech-auth-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The billing API from SearchPipe, covering billing operations.
  name: SearchPipe Billing API
  phrasing_intents:
  - id: balance_billing_balance_get
    intent: Get my account balance
    question: How much money is left on my account?
  - id: transactions_billing_transactions_get
    intent: List billing transactions
    question: What payments and charges have gone through my account?
  - id: plans_billing_plans_get
    intent: List billing plans
    question: What subscription and recharge plans are available?
  phrasing_ops: 3
  slug: searchpipe-tech-billing-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The dashboard API from SearchPipe, covering dashboard operations.
  name: SearchPipe Dashboard API
  phrasing_intents:
  - id: auth_landing_dashboard_auth_get
    intent: Log in with a JWT token
    question: How do I log in to the dashboard with a JWT access token?
  - id: bonus_flash_dashboard_bonus_flash_get
    intent: Check the monthly bonus flash
    question: Did I get this month's free bonus credit?
  - id: login_page_dashboard_login_get
    intent: Get the login page
    question: What does the login page show when I visit it?
  - id: login_submit_dashboard_login_post
    intent: Log in with email and password
    question: How do I sign in to the dashboard with my email and password?
  - id: register_page_dashboard_register_get
    intent: Get the registration page
    question: What does the registration page look like?
  - id: register_submit_dashboard_register_post
    intent: Register with email and password
    question: How do I sign up for an account with an email and password?
  - id: forgot_password_page_dashboard_forgot_password_get
    intent: Get the forgot password page
    question: Where do I go to reset my password?
  - id: forgot_password_submit_dashboard_forgot_password_post
    intent: Send a password reset email
    question: How do I get a password reset link sent to my email?
  phrasing_ops: 20
  slug: searchpipe-tech-dashboard-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The extract API from SearchPipe, covering extract operations.
  name: SearchPipe Extract API
  phrasing_intents:
  - id: extract_extract_post
    intent: Extract text from URLs (legacy)
    question: How do I pull the full text out of a batch of URLs with the legacy extract endpoint?
  - id: extract_v1_extract_post
    intent: Extract text from URLs (v1)
    question: How do I fetch the full text of several URLs with the v1 extract endpoint?
  phrasing_ops: 2
  slug: searchpipe-tech-extract-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The feedback API from SearchPipe, covering feedback operations.
  name: SearchPipe Feedback API
  phrasing_intents:
  - id: create_feedback_feedback_post
    intent: Submit a support ticket
    question: How do I report a problem to support?
  - id: list_my_feedback_feedback_get
    intent: List my support tickets
    question: What support tickets have I opened?
  phrasing_ops: 2
  slug: searchpipe-tech-feedback-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The Healthz API from SearchPipe, covering healthz operations.
  name: SearchPipe Healthz API
  phrasing_intents:
  - id: healthz_healthz_get
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: searchpipe-tech-healthz-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The messages API from SearchPipe, covering messages operations.
  name: SearchPipe Messages API
  phrasing_intents:
  - id: list_my_messages_messages_get
    intent: List my messages
    question: What messages have been sent to me, newest first?
  - id: unread_count_messages_unread_count_get
    intent: Get my unread message count
    question: How many messages have I not read yet?
  - id: mark_message_read_messages__message_id__read_post
    intent: Mark a message read
    question: How do I mark a message as read?
  phrasing_ops: 3
  slug: searchpipe-tech-messages-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The payments API from SearchPipe, covering payments operations.
  name: SearchPipe Payments API
  phrasing_intents:
  - id: catalog_payments_catalog_get
    intent: List the purchase catalog
    question: What products and plans can I buy?
  - id: packages_payments_packages_get
    intent: List recharge packages
    question: What recharge packages are offered?
  - id: create_order_route_payments_orders_post
    intent: Place an order
    question: How do I buy a plan or recharge package?
  - id: list_orders_route_payments_orders_get
    intent: List my orders
    question: Which orders have I placed?
  - id: payment_webhook_payments_webhooks__provider__post
    intent: Handle a payment webhook
    question: How does the payment platform notify me of a payment?
  - id: cancel_subscription_route_payments_subscription_cancel_post
    intent: Cancel my subscription
    question: How do I cancel my subscription?
  - id: resume_subscription_route_payments_subscription_resume_post
    intent: Resume a cancelled subscription
    question: Can I undo a subscription cancellation?
  - id: resume_order_route_payments_orders__order_id__resume_post
    intent: Resume a pending payment
    question: How do I continue a payment I abandoned?
  phrasing_ops: 13
  slug: searchpipe-tech-payments-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: 'SearchPipe Search API provides web search for AI agents via POST /v1/search, aggregating results from multiple search engines with full-text extraction and LLM reranking. This single entry merges the '
  name: SearchPipe Search API
  phrasing_intents:
  - id: search_search_post
    intent: Search with the v1 endpoint
    question: How do I search the web with the v1 search endpoint?
  - id: search_v1_search_post
    intent: Search with the v1 search endpoint
    question: Can I search the web through the v1 search endpoint?
  phrasing_ops: 2
  slug: searchpipe-tech-search-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The seo API from SearchPipe, covering seo operations.
  name: SearchPipe Seo API
  phrasing_intents:
  - id: robots_txt_robots_txt_get
    intent: Get the site's robots.txt
    question: Where are the crawl rules for my site?
  - id: sitemap_xml_sitemap_xml_get
    intent: Get the site's sitemap
    question: Where is my site's XML sitemap?
  - id: llms_txt_llms_txt_get
    intent: Get the llms.txt site summary
    question: How do I get the llms.txt summary for my site?
  phrasing_ops: 3
  slug: searchpipe-tech-seo-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The site API from SearchPipe, covering site operations.
  name: SearchPipe Site API
  phrasing_intents:
  - id: landing__get
    intent: Open the marketing landing page
    question: What is SearchPipe and how do I try it?
  - id: terms_page_terms_get
    intent: Read the Terms of Service
    question: Where are the Terms of Service?
  - id: privacy_page_privacy_get
    intent: Read the Privacy Policy
    question: What does SearchPipe do with my data?
  - id: search_api_page_search_api_get
    intent: Read the Search API landing page
    question: What is the Search API and how do I use it?
  - id: public_docs_docs_get
    intent: Open the documentation center
    question: Where is the documentation center?
  - id: docs_search_reference_docs_search_get
    intent: Read the search endpoint reference
    question: What does the /v1/search endpoint take and return?
  - id: docs_extract_reference_docs_extract_get
    intent: Read the extract endpoint reference
    question: What does the /v1/extract endpoint take and return?
  - id: docs_verify_reference_docs_verify_get
    intent: Read the verify endpoint reference
    question: What does the /v1/verify endpoint take and return?
  phrasing_ops: 23
  slug: searchpipe-tech-site-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The usage API from SearchPipe, covering usage operations.
  name: SearchPipe Usage API
  phrasing_intents:
  - id: usage_usage_get
    intent: Get usage over time
    question: How much have I used SearchPipe over a date range?
  - id: usage_logs_usage_logs_get
    intent: List usage logs
    question: Where can I see the detailed usage log entries?
  - id: usage_export_usage_export_get
    intent: Export all usage as CSV
    question: Can I download a CSV of every usage record?
  phrasing_ops: 3
  slug: searchpipe-tech-usage-api
- baseURL: https://searchpipe.tech
  baseurl_source: declared
  description: The verify API from SearchPipe, covering verify operations.
  name: SearchPipe Verify API
  phrasing_intents:
  - id: verify_claim_verify_post
    intent: Verify a claim with the v2 API
    question: How do I verify a single claim through the v2 verify endpoint?
  - id: verify_batch_verify_batch_post
    intent: Verify a batch of claims with the v2 API
    question: How do I verify many claims at once with the v2 API?
  - id: verify_claim_v1_verify_post
    intent: Verify a claim with the v1 API
    question: How do I verify a claim through the v1 verify endpoint?
  - id: verify_batch_v1_verify_batch_post
    intent: Batch verify search claims
    question: Can I verify many claims in one batch, and do I pay if any claim gets flagged?
  phrasing_ops: 4
  slug: searchpipe-tech-verify-api
- description: The Notifications API from SearchPipe, for notifications.
  name: SearchPipe Notifications API
  slug: searchpipe-tech-notifications-api
artifact_total: 67
common:
- group: other
  href: https://artifacts.apis.io/searchpipe-tech/capabilities/searchpipe-tech-capability-edges.yml
  title: SearchPipe Business Capability Map
  type: CapabilityMap
  url: capabilities/searchpipe-tech-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/searchpipe-tech/integrations/searchpipe-tech-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/searchpipe-tech-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/searchpipe-tech/agentic-access/searchpipe-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/searchpipe-tech-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/searchpipe-tech/rate-limits/searchpipe-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/searchpipe-tech-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/searchpipe-tech/rules/searchpipe-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/searchpipe-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/searchpipe-tech/json-ld/searchpipe-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/searchpipe-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/searchpipe-tech/vocabulary/searchpipe-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/searchpipe-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/searchpipe-tech/data-model/searchpipe-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/searchpipe-tech-data-model.yml
- group: auth
  href: https://artifacts.apis.io/searchpipe-tech/authentication/searchpipe-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/searchpipe-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/searchpipe-tech/errors/searchpipe-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/searchpipe-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/searchpipe-tech/conformance/searchpipe-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/searchpipe-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/searchpipe-tech/llms/searchpipe-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/searchpipe-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/searchpipe-tech/mcp/searchpipe-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/searchpipe-tech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/searchpipe-tech/well-known/searchpipe-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/searchpipe-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/searchpipe-tech/hosts/searchpipe-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searchpipe-tech-hosts.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SearchPipe/searchpipe-mcp/tree/main/sdks
- group: auth
  href: https://artifacts.apis.io/searchpipe-tech/security/searchpipe-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searchpipe-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searchpipe.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://searchpipe.tech/dashboard
- group: docs
  title: ''
  type: Documentation
  url: https://searchpipe.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://searchpipe.tech/docs/search
- group: start
  title: ''
  type: GettingStarted
  url: https://searchpipe.tech/docs#quickstart
- group: operate
  title: ''
  type: Support
  url: https://searchpipe.tech/privacy
- group: company
  title: ''
  type: Blog
  url: https://searchpipe.tech/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SearchPipe
- group: commercial
  title: ''
  type: Pricing
  url: https://searchpipe.tech/pricing
- group: start
  title: ''
  type: SignUp
  url: https://searchpipe.tech/dashboard/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://searchpipe.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searchpipe.tech/privacy
- group: commercial
  href: https://artifacts.apis.io/searchpipe-tech/terms/searchpipe-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/searchpipe-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/searchpipe-tech/privacy/searchpipe-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/searchpipe-tech-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/searchpipe-tech/ai-preferences/searchpipe-tech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/searchpipe-tech-ai-preferences.yml
created: '2026-10-31'
description: SearchPipe provides a web search API and MCP server designed for AI agents. It aggregates results from multiple search engines, extracts full-text content, applies LLM reranking, and can return structured answers with verifiable evidence. The service offers tiered pricing, a free credit tier, and detailed documentation covering quickstart, authentication, rate limits, and error handling.
image: https://searchpipe.tech/static/icon-512.png
json_schemas:
- name: AdminFeedbackListResponse
  property_count: 4
  slug: searchpipe-tech-admin-feedback-list-response
- name: AdminOrderItem
  property_count: 11
  slug: searchpipe-tech-admin-order-item
- name: AdminStatsResponse
  property_count: 6
  slug: searchpipe-tech-admin-stats-response
- name: AdminUserListResponse
  property_count: 4
  slug: searchpipe-tech-admin-user-list-response
- name: BalanceResponse
  property_count: 7
  slug: searchpipe-tech-balance-response
- name: Body_admin_send_message_admin_messages_post
  property_count: 4
  slug: searchpipe-tech-body-admin-send-message-admin-messages-post
- name: Body_forgot_password_submit_dashboard_forgot_password_post
  property_count: 1
  slug: searchpipe-tech-body-forgot-password-submit-dashboard-forgot-password-post
- name: Body_login_submit_dashboard_login_post
  property_count: 4
  slug: searchpipe-tech-body-login-submit-dashboard-login-post
- name: Body_register_submit_dashboard_register_post
  property_count: 6
  slug: searchpipe-tech-body-register-submit-dashboard-register-post
- name: Body_reset_password_submit_dashboard_reset_password_post
  property_count: 3
  slug: searchpipe-tech-body-reset-password-submit-dashboard-reset-password-post
- name: CatalogResponse
  property_count: 8
  slug: searchpipe-tech-catalog-response
- name: ConfirmFailedResponse
  property_count: 3
  slug: searchpipe-tech-confirm-failed-response
- name: CreateFeedbackRequest
  property_count: 4
  slug: searchpipe-tech-create-feedback-request
- name: CreateKeyRequest
  property_count: 1
  slug: searchpipe-tech-create-key-request
- name: CreateKeyResponse
  property_count: 6
  slug: searchpipe-tech-create-key-response
- name: CreateOrderRequest
  property_count: 4
  slug: searchpipe-tech-create-order-request
- name: CreateOrderResponse
  property_count: 7
  slug: searchpipe-tech-create-order-response
- name: ExtractRequest
  property_count: 1
  slug: searchpipe-tech-extract-request
- name: ExtractResponse
  property_count: 2
  slug: searchpipe-tech-extract-response
- name: FeedbackListResponse
  property_count: 4
  slug: searchpipe-tech-feedback-list-response
- name: ForgotPasswordRequest
  property_count: 1
  slug: searchpipe-tech-forgot-password-request
- name: GrantCreditsRequest
  property_count: 3
  slug: searchpipe-tech-grant-credits-request
- name: KeyItem
  property_count: 8
  slug: searchpipe-tech-key-item
- name: KeySecretResponse
  property_count: 7
  slug: searchpipe-tech-key-secret-response
- name: LoginRequest
  property_count: 2
  slug: searchpipe-tech-login-request
- name: MessageListResponse
  property_count: 5
  slug: searchpipe-tech-message-list-response
- name: OrderStatusResponse
  property_count: 10
  slug: searchpipe-tech-order-status-response
- name: PlanItem
  property_count: 9
  slug: searchpipe-tech-plan-item
- name: RegisterRequest
  property_count: 3
  slug: searchpipe-tech-register-request
- name: ResetPasswordRequest
  property_count: 2
  slug: searchpipe-tech-reset-password-request
- name: ResumeOrderResponse
  property_count: 4
  slug: searchpipe-tech-resume-order-response
- name: SearchRequest
  property_count: 19
  slug: searchpipe-tech-search-request
- name: SearchResponse
  property_count: 12
  slug: searchpipe-tech-search-response
- name: TokenResponse
  property_count: 3
  slug: searchpipe-tech-token-response
- name: TxListResponse
  property_count: 4
  slug: searchpipe-tech-tx-list-response
- name: UsageLogListResponse
  property_count: 4
  slug: searchpipe-tech-usage-log-list-response
- name: UsageResponse
  property_count: 2
  slug: searchpipe-tech-usage-response
- name: UserInfo
  property_count: 5
  slug: searchpipe-tech-user-info
- name: VerifyBatchRequest
  property_count: 3
  slug: searchpipe-tech-verify-batch-request
- name: VerifyBatchResponse
  property_count: 2
  slug: searchpipe-tech-verify-batch-response
- name: VerifyRequest
  property_count: 4
  slug: searchpipe-tech-verify-request
- name: VerifyResponse
  property_count: 5
  slug: searchpipe-tech-verify-response
jsonld:
- class_count: 73
  name: Searchpipe Tech Context
  property_count: 176
  slug: searchpipe-tech-context
layout: provider
mcp_servers:
- description: Remote MCP server at searchpipe.tech requiring an API key.
  name: SearchPipe MCP Server
  slug: searchpipe-tech-mcp-yml
modified: '2026-12-03'
name: SearchPipe
nav: Providers
network: true
overview: 'SearchPipe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Admin API, Agent Setup API, and 15 more. Tagged areas include Web Search, MCP, AI Agents, and Search.


  The SearchPipe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SearchPipe''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 1
  name: SearchPipe Rate Limits
  slug: searchpipe-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: SearchPipe API Rules
  rule_count: 48
  severity_counts:
    error: 34
    hint: 0
    info: 7
    warn: 7
  slug: searchpipe-tech-rules
score:
  band: developing
  composite: 49.9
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
    base: 49.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.91
  coverage:
    artifact_dirs: 36
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 62.8
    discoverability: 58.3
    operational_transparency: 23.8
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
      callable: 33.3
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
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
screenshot: https://apis.io/screenshots/searchpipe-tech/searchpipe-tech-2026-11-03T142913.png
security:
- kind: authentication
  name: SearchPipe Authentication
  slug: searchpipe-tech-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SearchPipe Domain Security
  slug: searchpipe-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: searchpipe-tech
tags:
- Web Search
- MCP
- AI Agents
- Search
website: https://searchpipe.tech/
---
