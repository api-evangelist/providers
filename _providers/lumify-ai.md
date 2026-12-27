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
  dimensions:
    agent_card: false
    agent_skills: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 6
  name: lumify-ai Agentic Access
  operation_count: 181
  slug: lumify-ai-agentic-access
  summary_line: 181 operations · 59 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The admin API from lumify-ai — 57 operation(s) for admin.
  name: lumify-ai Admin API
  phrasing_intents:
  - id: admin_users_admin_users_get
    intent: List admin users
    question: Who are the users in my admin account?
  - id: admin_user_detail_admin_users__user_id__detail_get
    intent: Get an admin user's details
    question: What role and status does a particular admin user have?
  - id: admin_user_revoke_sessions_admin_users__user_id__revoke_sessions_post
    intent: Revoke an admin user's sessions
    question: How do I force an admin user to log out everywhere?
  - id: admin_user_password_reset_admin_users__user_id__password_reset_post
    intent: Send an admin user a password reset email
    question: Can I send a password reset email to an admin user regardless of their status?
  - id: admin_user_resend_verification_admin_users__user_id__resend_verification_post
    intent: Resend an admin user's signup verification email
    question: Can I resend the verification email to an admin user who never got it?
  - id: admin_user_delete_admin_users__user_id__delete_post
    intent: Permanently delete an admin user
    question: How do I permanently delete an admin user and their API keys?
  - id: admin_user_staff_role_admin_users__user_id__staff_role_post
    intent: Set an admin user's staff access tier
    question: Can I give an admin user full staff access or revoke it?
  - id: admin_user_rate_limit_admin_users__user_id__rate_limit_post
    intent: Override an admin user's rate limit
    question: Can I raise or clear the rate limit for an admin user?
  phrasing_ops: 57
  slug: lumify-ai-admin-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: 'Programmatic onboarding: key provisioning and credit balance.'
  name: lumify-ai Agent API
  phrasing_intents:
  - id: get_keys_api_agent_keys_get
    intent: List my agent API keys
    question: Which API keys have I issued for my agent?
  - id: create_key_api_agent_keys_post
    intent: Create an agent API key
    question: How do I generate a new API key for my agent?
  - id: delete_key_api_agent_keys__key_id__delete
    intent: Revoke an agent API key
    question: How do I revoke an agent API key I no longer trust?
  - id: get_credits_api_agent_credits_get
    intent: Check my agent credit balance
    question: How many credits does my agent have left?
  - id: get_credit_packs_api_agent_credit_packs_get
    intent: List purchasable credit packs
    question: Which credit packs can I buy for my agent?
  - id: topup_credits_api_agent_credits_topup_post
    intent: Buy a credit pack for my agent
    question: How do I buy more credits for my agent?
  phrasing_ops: 6
  slug: lumify-ai-agent-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The app API from lumify-ai — 22 operation(s) for app.
  name: lumify-ai App API
  phrasing_intents:
  - id: dashboard_dashboard_get
    intent: Open the Lumify dashboard
    question: Where is my Lumify dashboard?
  - id: account_page_account_get
    intent: Open my account page
    question: How do I see my account details?
  - id: account_profile_update_account_profile_post
    intent: Update my account name
    question: How do I change my first and last name?
  - id: account_organization_update_account_organization_post
    intent: Update my organization name
    question: How do I change the name of my organization?
  - id: account_password_change_account_password_post
    intent: Change my account password
    question: How do I change my Lumify password?
  - id: api_keys_page_api_keys_get
    intent: List my API keys
    question: Which API keys have I created?
  - id: api_key_create_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: api_key_reveal_api_keys__key_id__reveal_get
    intent: Reveal an API key
    question: How do I see the actual value of an API key?
  phrasing_ops: 23
  slug: lumify-ai-app-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The auth API from lumify-ai — 7 operation(s) for auth.
  name: lumify-ai Auth API
  phrasing_intents:
  - id: login_page_login_get
    intent: Open the login page
    question: Where do I sign in to my Lumify account?
  - id: login_submit_login_post
    intent: Sign in to my account
    question: How do I log in to Lumify with my email and password?
  - id: logout_logout_get
    intent: Sign out of my account
    question: How do I log myself out of Lumify?
  - id: register_page_register_get
    intent: Open the registration page
    question: How do I sign up for a Lumify account?
  - id: register_submit_register_post
    intent: Register a new account
    question: How do I create a Lumify account with my name and email?
  - id: forgot_password_page_forgot_password_get
    intent: Open the forgot password page
    question: What do I do if I forget my Lumify password?
  - id: forgot_password_submit_forgot_password_post
    intent: Request a password reset email
    question: How do I get a reset link sent to my email?
  - id: reset_password_page_reset_password_get
    intent: Open the reset password page
    question: How do I change my password after receiving a reset link?
  phrasing_ops: 11
  slug: lumify-ai-auth-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: Schedules, live scores, odds, splits, and bet intelligence.
  name: lumify-ai Events API
  phrasing_intents:
  - id: list_events_v1_events_get
    intent: List sports events
    question: Which NFL games are scheduled for today?
  - id: get_event_v1_events__event_id__get
    intent: Get a single event
    question: What are the participants and status of one event?
  - id: batch_get_events_v1_events_batch_post
    intent: Fetch several events in one call
    question: Can I fetch full details for a list of events in a single request?
  - id: query_events_v1_query_post
    intent: Search events with natural language
    question: How do I find live games today with a natural-language query?
  - id: get_event_score_v1_events__event_id__score_get
    intent: Get an event's live score
    question: What is the current score of a game?
  - id: list_intelligence_ev_v1_intelligence_ev_get
    intent: List main-line EV opportunities
    question: Which main-line bets have the highest expected value for a sport?
  - id: list_intelligence_forecasts_v1_intelligence_forecasts_get
    intent: List forecasted wagers
    question: What player props or main-line wagers are forecasted for a date?
  - id: get_event_intelligence_v1_events__event_id__intelligence_get
    intent: Get bet intelligence for an event
    question: What signals and narratives support the betting lines for an event?
  phrasing_ops: 23
  slug: lumify-ai-events-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The grade API from lumify-ai — 1 operation(s) for grade.
  name: lumify-ai Grade API
  phrasing_intents:
  - id: grade_slip_route_v1_grade_slip_post
    intent: Grade a player-prop or game-market bet slip
    question: How do I grade a player prop or game market bet slip?
  phrasing_ops: 1
  slug: lumify-ai-grade-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Service health checks.
  name: lumify-ai Health API
  phrasing_intents:
  - id: health_v1_health_get
    intent: Check the service health
    question: Is the Lumify AI service up and responding?
  phrasing_ops: 1
  slug: lumify-ai-health-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: Model Context Protocol server endpoint for AI agents.
  name: lumify-ai MCP API
  phrasing_intents:
  - id: mcp_rpc_mcp_post
    intent: Send an MCP JSON-RPC request over HTTP
    question: How do I call the MCP JSON-RPC endpoint over HTTP?
  phrasing_ops: 1
  slug: lumify-ai-mcp-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The oauth API from lumify-ai — 2 operation(s) for oauth.
  name: lumify-ai OAuth API
  phrasing_intents:
  - id: github_oauth_start_oauth_github_start_get
    intent: Start GitHub star verification
    question: How do I begin the GitHub star verification flow?
  - id: github_oauth_callback_oauth_github_callback_get
    intent: Finish GitHub star verification and grant reward
    question: How do I finish GitHub star verification and get the reward?
  phrasing_ops: 2
  slug: lumify-ai-oauth-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: Player profiles and participation history.
  name: lumify-ai Players API
  phrasing_intents:
  - id: list_players_v1_players_get
    intent: List players
    question: Which tennis players are ranked in ATP or WTA?
  - id: get_player_v1_players__player_id__get
    intent: Get a player
    question: What are the details of one player?
  - id: get_player_events_v1_players__player_id__events_get
    intent: List a player's events
    question: What events has a player competed in?
  phrasing_ops: 3
  slug: lumify-ai-players-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The public API from lumify-ai — 42 operation(s) for public.
  name: lumify-ai Public API
  phrasing_intents:
  - id: home__get
    intent: Open the Lumify AI home page
    question: Where is the Lumify AI landing page?
  - id: pricing_pricing_get
    intent: View Lumify AI pricing
    question: How much does Lumify AI cost?
  - id: docs_quickstart_quickstart_get
    intent: Get the Lumify AI quick start guide
    question: How do I get started with Lumify AI?
  - id: docs_docs_get
    intent: Open the Lumify AI documentation index
    question: Where is the main Lumify AI documentation page?
  - id: docs_guides_docs_guides_get
    intent: Open the Lumify AI guides
    question: Where are the Lumify AI guides?
  - id: docs_ai_docs_ai_get
    intent: Open the Lumify AI concepts page
    question: What does the Lumify AI concepts page explain?
  - id: docs_cheat_sheet_docs_cheat_sheet_get
    intent: Open the Lumify AI cheat sheet
    question: Where is the Lumify AI cheat sheet?
  - id: docs_glossary_docs_glossary_get
    intent: Open the Lumify AI glossary
    question: What do the terms on the Lumify glossary mean?
  phrasing_ops: 43
  slug: lumify-ai-public-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The resolve API from lumify-ai — 3 operation(s) for resolve.
  name: lumify-ai Resolve API
  phrasing_intents:
  - id: resolve_player_route_v1_resolve_player_post
    intent: Resolve a messy player name to a player id
    question: How do I turn a messy player name like J. Chase into a player id?
  - id: resolve_team_route_v1_resolve_team_post
    intent: Resolve a messy team name to a team id
    question: How do I turn a team nickname like Niners into a team id?
  - id: resolve_event_route_v1_resolve_event_post
    intent: Resolve an event from a player or team clue
    question: How do I find an event id from a player or team and a date window?
  phrasing_ops: 3
  slug: lumify-ai-resolve-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: Supported sports, leagues, and season calendars.
  name: lumify-ai Sports API
  phrasing_intents:
  - id: list_sports_v1_sports_get
    intent: List sports
    question: Which sports are available?
  - id: list_seasons_v1_seasons_get
    intent: List seasons for a sport
    question: What seasons exist for a given sport?
  phrasing_ops: 2
  slug: lumify-ai-sports-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: First-class team resources.
  name: lumify-ai Teams API
  phrasing_intents:
  - id: list_teams_v1_teams_get
    intent: List sports teams
    question: Which NBA teams are in the Eastern Conference?
  - id: get_team_v1_teams__team_id__get
    intent: Get a team
    question: How do I look up one team by ID?
  phrasing_ops: 2
  slug: lumify-ai-teams-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The trial API from lumify-ai — 1 operation(s) for trial.
  name: lumify-ai Trial API
  phrasing_intents:
  - id: create_trial_key_v1_trial_key_post
    intent: Get an instant trial API key
    question: How do I get a free trial API key without signing up?
  phrasing_ops: 1
  slug: lumify-ai-trial-api
- baseURL: https://lumify.ai
  baseurl_source: declared
  description: The webhooks API from lumify-ai — 2 operation(s) for webhooks.
  name: lumify-ai Webhooks API
  phrasing_intents:
  - id: stripe_webhook_api_webhooks_stripe_post
    intent: Receive Stripe webhook events
    question: How does Lumify receive Stripe payment events over webhook?
  - id: gcp_job_alert_api_webhooks_gcp_job_alert_post
    intent: Send GCP job alert webhooks
    question: How do I push GCP job completion alerts to Lumify?
  phrasing_ops: 2
  slug: lumify-ai-webhooks-api
artifact_total: 65
common:
- group: other
  href: https://artifacts.apis.io/lumify-ai/capabilities/lumify-ai-capability-edges.yml
  title: lumify-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/lumify-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lumify-ai/agentic-access/lumify-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumify-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lumify-ai/rate-limits/lumify-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lumify-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lumify-ai/plans/lumify-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumify-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumify-ai/rules/lumify-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lumify-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lumify-ai/json-ld/lumify-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumify-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumify-ai/vocabulary/lumify-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumify-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumify-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumify-ai/data-model/lumify-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumify-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/lumify-ai/conventions/lumify-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lumify-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://lumify.ai/terms-of-service
- group: design
  href: https://artifacts.apis.io/lumify-ai/errors/lumify-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumify-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumify-ai/conformance/lumify-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumify-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumify-ai/llms/lumify-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumify-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/lumify-ai/mcp/lumify-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lumify-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lumify-ai/mcp/lumify-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lumify-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lumify-ai/well-known/lumify-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumify-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/lumify-ai/well-known/lumify-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumify-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumify-ai/hosts/lumify-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumify-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumify-ai/vendors/lumify-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumify-ai-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@lumifyai/sdk
- group: start
  title: ''
  type: Login
  url: https://lumify.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lumifyai
- group: operate
  title: ''
  type: ChangeLog
  url: https://lumify.ai/changelog
- group: auth
  href: https://artifacts.apis.io/lumify-ai/authentication/lumify-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumify-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumify-ai/security/lumify-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lumify-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lumify-ai/security/lumify-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumify-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumify.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://lumify.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://lumify.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://lumify.ai/docs/getting-started/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://lumify.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumify.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumify.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/lumify-ai/terms/lumify-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lumify-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lumify-ai/privacy/lumify-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumify-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lumify-ai/eligibility/lumify-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lumify-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lumify-ai/ai-preferences/lumify-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lumify-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lumify-ai/data-license/lumify-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lumify-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lumifyai/sports-intelligence-skills
created: '2026-10-30'
description: Lumify AI provides a real-time sports intelligence API designed for autonomous AI agents. It delivers live scores, schedules, multi‑book odds, and explainable betting intelligence across major leagues such as NFL, NBA, MLB, NHL, and more. The platform offers REST and MCP endpoints, free credits for developers, and tools for seamless integration into autonomous decision‑making systems.
finops:
- has_sources: true
  method: derived
  name: lumify-ai Finops
  primary_unit: ''
  service_category: ''
  slug: lumify-ai-finops
  template: true
image: https://lumify.ai/assets/images/og/lumify-og.jpg
json_schemas:
- name: AgentApiKeyListResponse
  property_count: 2
  slug: lumify-ai-agent-api-key-list-response
- name: AgentApiKeyRevokeResponse
  property_count: 2
  slug: lumify-ai-agent-api-key-revoke-response
- name: AgentApiKey
  property_count: 9
  slug: lumify-ai-agent-api-key
- name: AgentCreditsResponse
  property_count: 9
  slug: lumify-ai-agent-credits-response
- name: Body_account_organization_update_account_organization_post
  property_count: 1
  slug: lumify-ai-body-account-organization-update-account-organization-post
- name: Body_account_password_change_account_password_post
  property_count: 3
  slug: lumify-ai-body-account-password-change-account-password-post
- name: Body_account_profile_update_account_profile_post
  property_count: 2
  slug: lumify-ai-body-account-profile-update-account-profile-post
- name: Body_admin_bet_intelligence_set_mode_admin_bet_intelligence_mode_post
  property_count: 5
  slug: lumify-ai-body-admin-bet-intelligence-set-mode-admin-bet-intelligence-mode-post
- name: Body_admin_coupon_create_admin_coupons_create_post
  property_count: 5
  slug: lumify-ai-body-admin-coupon-create-admin-coupons-create-post
- name: Body_admin_plans_update_admin_plans__plan_id__update_post
  property_count: 13
  slug: lumify-ai-body-admin-plans-update-admin-plans-plan-id-update-post
- name: Body_admin_pricing_actuals_save_admin_pricing_actuals_save_post
  property_count: 6
  slug: lumify-ai-body-admin-pricing-actuals-save-admin-pricing-actuals-save-post
- name: Body_admin_pricing_create_admin_pricing_create_post
  property_count: 16
  slug: lumify-ai-body-admin-pricing-create-admin-pricing-create-post
- name: Body_admin_pricing_update_admin_pricing__config_id__update_post
  property_count: 17
  slug: lumify-ai-body-admin-pricing-update-admin-pricing-config-id-update-post
- name: Body_api_key_create_api_keys_post
  property_count: 2
  slug: lumify-ai-body-api-key-create-api-keys-post
- name: Body_billing_auto_recharge_billing_auto_recharge_post
  property_count: 2
  slug: lumify-ai-body-billing-auto-recharge-billing-auto-recharge-post
- name: Body_billing_subscribe_billing_subscribe_post
  property_count: 2
  slug: lumify-ai-body-billing-subscribe-billing-subscribe-post
- name: Body_contact_submit_contact_us_post
  property_count: 5
  slug: lumify-ai-body-contact-submit-contact-us-post
- name: Body_forgot_password_submit_forgot_password_post
  property_count: 1
  slug: lumify-ai-body-forgot-password-submit-forgot-password-post
- name: Body_login_submit_login_post
  property_count: 4
  slug: lumify-ai-body-login-submit-login-post
- name: Body_newsletter_signup_newsletter_signup_post
  property_count: 1
  slug: lumify-ai-body-newsletter-signup-newsletter-signup-post
- name: Body_register_submit_register_post
  property_count: 17
  slug: lumify-ai-body-register-submit-register-post
- name: Body_reset_password_submit_reset_password_post
  property_count: 3
  slug: lumify-ai-body-reset-password-submit-reset-password-post
- name: CreditPackListResponse
  property_count: 2
  slug: lumify-ai-credit-pack-list-response
- name: CreditTopupResponse
  property_count: 4
  slug: lumify-ai-credit-topup-response
- name: GradeSlipRequest
  property_count: 4
  slug: lumify-ai-grade-slip-request
- name: IntelligenceResponse
  property_count: 13
  slug: lumify-ai-intelligence-response
- name: OddsResponse
  property_count: 6
  slug: lumify-ai-odds-response
- name: Player
  property_count: 18
  slug: lumify-ai-player
- name: ResolveEventResponse
  property_count: 15
  slug: lumify-ai-resolve-event-response
- name: ResolveTeamResponse
  property_count: 13
  slug: lumify-ai-resolve-team-response
- name: SeasonsListResponse
  property_count: 2
  slug: lumify-ai-seasons-list-response
- name: SportsListResponse
  property_count: 2
  slug: lumify-ai-sports-list-response
- name: Team
  property_count: 15
  slug: lumify-ai-team
- name: TeamsListResponse
  property_count: 3
  slug: lumify-ai-teams-list-response
- name: TrialKeyRequest
  property_count: 1
  slug: lumify-ai-trial-key-request
jsonld:
- class_count: 120
  name: Lumify Ai Context
  property_count: 365
  slug: lumify-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at lumify.ai requiring an API key.
  name: lumify-ai MCP Server
  slug: lumify-ai-mcp-yml
modified: '2026-10-30'
name: lumify-ai
nav: Providers
network: true
overview: 'lumify-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Admin API, Agent API, App API, and 13 more. Tagged areas include Company, Sports, Artificial Intelligence, Real-Time, and Betting.


  The lumify-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  lumify-ai''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: lumify-ai Plans Pricing
  plan_count: 4
  slug: lumify-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: lumify-ai Rate Limits
  slug: lumify-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: lumify-ai API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: lumify-ai-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.13
  coverage:
    artifact_dirs: 40
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 57.1
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/lumify-ai/lumify-ai-2026-11-03T135135.png
security:
- kind: authentication
  name: lumify-ai Authentication
  slug: lumify-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: lumify-ai Domain Security
  slug: lumify-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: lumify-ai Vulnerability Disclosure
  slug: lumify-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: lumify-ai-auth-login-flow
  slug: lumify-ai-auth-login-flow
  url: https://artifacts.apis.io/lumify-ai/skills/lumify-ai-auth-login-flow.md
- name: lumify-ai-browse-docs
  slug: lumify-ai-browse-docs
  url: https://artifacts.apis.io/lumify-ai/skills/lumify-ai-browse-docs.md
- name: lumify-ai-fetch-event-details
  slug: lumify-ai-fetch-event-details
  url: https://artifacts.apis.io/lumify-ai/skills/lumify-ai-fetch-event-details.md
- name: lumify-ai-update-account-settings
  slug: lumify-ai-update-account-settings
  url: https://artifacts.apis.io/lumify-ai/skills/lumify-ai-update-account-settings.md
slug: lumify-ai
tags:
- Company
- Sports
- Artificial Intelligence
- Real-Time
- Betting
website: https://lumify.ai/
---
