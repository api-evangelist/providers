---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 4
  name: giljo-ai Agentic Access
  operation_count: 76
  slug: giljo-ai-agentic-access
  summary_line: 76 operations · 42 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: The account-deletion API from giljo-ai — 4 operation(s) for account-deletion.
  name: giljo-ai Account Deletion API
  phrasing_intents:
  - id: cancel_deletion_api_saas_account_cancel_deletion_post
    intent: Cancel an account deletion request
    question: Can I undo a deletion request I already submitted?
  - id: request_deletion_api_saas_account_request_deletion_post
    intent: Request to delete my SaaS account
    question: How do I permanently request deletion of my agent account?
  - id: confirm_deletion_api_saas_account_confirm_deletion_post
    intent: Confirm account deletion
    question: How do I confirm that my account should be deleted?
  - id: get_deletion_status_api_saas_account_status_get
    intent: Check my account deletion status
    question: Is my account deletion request still pending?
  phrasing_ops: 4
  slug: giljo-ai-account-deletion-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: The account-lifecycle API from giljo-ai — 10 operation(s) for account-lifecycle.
  name: giljo-ai Account Lifecycle API
  phrasing_intents:
  - id: account_registration_status_api_saas_account_registration_status_get
    intent: Check SaaS account registration status
    question: Is my SaaS account registered yet?
  - id: register_account_api_saas_register_post
    intent: Register a SaaS account
    question: How do I sign up for a SaaS account?
  - id: request_login_identifier_api_saas_login_identifier_request_post
    intent: Request a login identifier
    question: How do I get a login identifier sent to my email?
  - id: get_first_login_state_api_saas_first_login_get
    intent: Check first login state
    question: Is this my first login?
  - id: complete_first_login_api_saas_first_login_complete_post
    intent: Complete first login with a password
    question: How do I finish setting up my account with a password?
  - id: request_password_reset_api_saas_password_reset_request_post
    intent: Request a password reset email
    question: How do I reset my forgotten password?
  - id: confirm_password_reset_api_saas_password_reset_confirm_post
    intent: Confirm a password reset with a token
    question: How do I confirm a password reset using the token I received?
  - id: request_email_change_api_saas_email_change_request_post
    intent: Request an email change
    question: How do I change the email on my account?
  phrasing_ops: 10
  slug: giljo-ai-account-lifecycle-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: Dashboard authentication and API keys
  name: giljo-ai Auth API
  phrasing_intents:
  - id: login_api_auth_login_post
    intent: Log in with username and password
    question: How do I log in to the agent message hub with a username and password?
  - id: logout_api_auth_logout_post
    intent: Log out and revoke the JWT
    question: How do I log out so my bearer token is rejected on every future request?
  - id: refresh_token_api_auth_refresh_post
    intent: Refresh the access token silently
    question: Can I get a new access token without logging in again?
  - id: get_me_api_auth_me_get
    intent: Get the current user profile
    question: Who am I logged in as, and do I need to change my password?
  - id: dismiss_connect_welcome_api_auth_me_connect_welcome_dismiss_post
    intent: Dismiss the connect-your-agent welcome
    question: How do I retire the connect-your-agent welcome for all my devices?
  - id: mark_getting_started_viewed_api_auth_me_getting_started_viewed_post
    intent: Mark the Getting Started page viewed
    question: How do I record that I opened the Getting Started page?
  - id: dismiss_hq_promo_api_auth_me_hq_promo_dismiss_post
    intent: Dismiss the HQ promo
    question: How do I dismiss the Giljo HQ promo on the home page?
  - id: get_active_api_keys_api_auth_api_keys_active_get
    intent: List active API keys
    question: Which API keys are still active for my user?
  phrasing_ops: 11
  slug: giljo-ai-auth-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: Thread operations, participants, and baton passing
  name: giljo-ai Comm Threads API
  phrasing_intents:
  - id: list_threads_api_v1_threads_get
    intent: List shared message threads
    question: Which shared threads are open or closed right now?
  - id: create_thread_api_v1_threads_post
    intent: Start a new shared thread
    question: How do I start a new shared thread with a subject and severity?
  - id: get_my_turn_api_v1_threads_my_turn_get
    intent: Check which thread is my turn
    question: Which thread am I next in line to handle?
  - id: get_current_user_attention_api_v1_threads_attention_get
    intent: See threads needing my attention
    question: Which threads are currently demanding my attention?
  - id: search_threads_api_v1_threads_search_get
    intent: Search shared threads
    question: Can I search shared threads by keyword?
  - id: list_deleted_threads_api_v1_threads_deleted_get
    intent: List deleted shared threads
    question: Which shared threads have been deleted?
  - id: get_thread_count_api_v1_threads_count_get
    intent: Count shared threads
    question: How many shared threads exist?
  - id: get_thread_history_api_v1_threads__thread_id__get
    intent: Get a thread's message history
    question: Can I read the full message history of a thread?
  phrasing_ops: 14
  slug: giljo-ai-comm-threads-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: The connected-accounts API from giljo-ai — 3 operation(s) for connected-accounts.
  name: giljo-ai Connected Accounts API
  phrasing_intents:
  - id: list_identities_api_saas_auth_identities_get
    intent: List connected identities
    question: Which SaaS accounts are connected to my agent?
  - id: disconnect_identity_api_saas_auth_identities__provider__disconnect_post
    intent: Disconnect a connected identity
    question: How do I unlink a SaaS account from my agent?
  - id: set_initial_password_api_saas_auth_set_initial_password_post
    intent: Set a new user password
    question: How do I set a new password for a user?
  phrasing_ops: 3
  slug: giljo-ai-connected-accounts-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: The Health API from giljo-ai — 1 operation(s) for health.
  name: giljo-ai Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service health
    question: Is the message hub service up right now?
  phrasing_ops: 1
  slug: giljo-ai-health-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: The legal API from giljo-ai — 1 operation(s) for legal.
  name: giljo-ai Legal API
  phrasing_intents:
  - id: accept_legal_documents_api_saas_legal_accept_post
    intent: Accept SaaS legal documents
    question: How do I accept the SaaS terms and privacy policy?
  phrasing_ops: 1
  slug: giljo-ai-legal-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: OAuth 2.1 authorization server metadata and token endpoints
  name: giljo-ai OAuth API
  phrasing_intents:
  - id: authorize_api_oauth_authorize_post
    intent: Authorize an OAuth client
    question: How do I get an authorization code for an OAuth client?
  - id: token_api_oauth_token_post
    intent: Exchange an authorization code or refresh token for a JWT
    question: How do I get a JWT access token from an authorization code or refresh token?
  - id: refresh_api_oauth_refresh_post
    intent: Rotate a refresh token
    question: How do I get a new access token when my refresh token expires?
  - id: oauth_metadata_api_oauth__well_known_oauth_authorization_server_get
    intent: Get OAuth 2.1 authorization server metadata
    question: Where are the OAuth authorization server endpoints?
  - id: revoke_api_oauth_revoke_post
    intent: Revoke an OAuth token
    question: How do I revoke a leaked OAuth token?
  - id: oauth_metadata_root_mirror__well_known_oauth_authorization_server_get
    intent: Get OAuth metadata at the root path
    question: Does the root-path .well-known OAuth metadata mirror exist?
  - id: oauth_protected_resource_metadata__well_known_oauth_protected_resource_get
    intent: Get protected resource metadata for /mcp
    question: Which authorization server issues tokens for the /mcp endpoint?
  - id: mcp_server_info__well_known_mcp_server_info_get
    intent: Get MCP server capability info
    question: What MCP server version and capabilities does the server advertise?
  phrasing_ops: 8
  slug: giljo-ai-oauth-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: The oauth-dcr API from giljo-ai — 2 operation(s) for oauth-dcr.
  name: giljo-ai OAUTH Dcr API
  phrasing_intents:
  - id: register_client_api_oauth_register_post
    intent: Register an OAuth client
    question: How do I register a public or confidential OAuth client?
  - id: consent_client_info_api_oauth_client_info_get
    intent: Get an OAuth client's name for consent
    question: What name does the consent screen show for an OAuth client?
  phrasing_ops: 2
  slug: giljo-ai-oauth-dcr-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: The social-login API from giljo-ai — 9 operation(s) for social-login.
  name: giljo-ai Social Login API
  phrasing_intents:
  - id: google_start_api_saas_auth_social_google_start_get
    intent: Start Google sign-in for a new user
    question: How does a new user sign in with Google?
  - id: github_start_api_saas_auth_social_github_start_get
    intent: Start GitHub sign-in for a new user
    question: How does a new user sign in with GitHub?
  - id: google_callback_api_saas_auth_social_google_callback_get
    intent: Complete Google sign-in with the authorization code
    question: What happens after a new user finishes Google sign-in?
  - id: github_callback_api_saas_auth_social_github_callback_get
    intent: Complete GitHub sign-in with the authorization code
    question: What happens after a new user finishes GitHub sign-in?
  - id: complete_signup_api_saas_auth_social_complete_signup_post
    intent: Complete a new social login signup
    question: How do I finish a social sign-up after the user accepts the TOS?
  - id: connect_start_api_saas_auth_social__provider__connect_get
    intent: Start linking a social account to an existing user
    question: How does an existing user link their Google account?
  - id: connect_callback_api_saas_auth_social__provider__callback_connect_get
    intent: Complete linking a social account (connect flow)
    question: What happens after an existing user finishes linking their Google account?
  - id: connect_callback_api_saas_auth_social__provider__connect_callback_get
    intent: Handle a social login callback
    question: What happens after a user picks Google Sign-In from the dashboard?
  phrasing_ops: 9
  slug: giljo-ai-social-login-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: The task-statuses API from giljo-ai — 1 operation(s) for task-statuses.
  name: giljo-ai Task Statuses API
  phrasing_intents:
  - id: list_task_statuses_api_v1_task_statuses__get
    intent: List task statuses
    question: What task statuses are available for tasks?
  phrasing_ops: 1
  slug: giljo-ai-task-statuses-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: Tenant-scoped task management
  name: giljo-ai Tasks API
  phrasing_intents:
  - id: list_tasks_api_v1_tasks__get
    intent: List tasks
    question: What tasks are assigned to me right now?
  - id: create_task_api_v1_tasks__post
    intent: Create a task
    question: How do I create a new to-do task?
  - id: get_task_count_api_v1_tasks_count_get
    intent: Count my tasks
    question: How many tasks do I have in total?
  - id: list_deleted_tasks_api_v1_tasks_deleted_get
    intent: List deleted tasks
    question: Which tasks have been deleted?
  - id: get_task_api_v1_tasks__task_id___get
    intent: Get a task
    question: What is the status and due date of one task?
  - id: update_task_api_v1_tasks__task_id___put
    intent: Update a task
    question: How do I change a task's status or priority?
  - id: delete_task_api_v1_tasks__task_id___delete
    intent: Delete a task
    question: How do I delete a task I no longer need?
  - id: restore_task_api_v1_tasks__task_id__restore_post
    intent: Restore a deleted task
    question: Can I bring back a task I deleted by mistake?
  phrasing_ops: 9
  slug: giljo-ai-tasks-api
- baseURL: https://amh.giljo.ai
  baseurl_source: declared
  description: User management operations
  name: giljo-ai Users API
  phrasing_intents:
  - id: get_user_api_v1_users__user_id__get
    intent: Get a user's profile
    question: How do I look up a user's profile by ID?
  - id: update_user_api_v1_users__user_id__put
    intent: Update a user's profile
    question: How do I change a user's name or username?
  - id: change_password_api_v1_users__user_id__password_put
    intent: Change a user's password
    question: How do I change my password?
  phrasing_ops: 3
  slug: giljo-ai-users-api
artifact_total: 60
common:
- group: other
  href: https://artifacts.apis.io/giljo-ai/capabilities/giljo-ai-capability-edges.yml
  title: giljo-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/giljo-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/giljo-ai/mcp/giljo-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/giljo-ai-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/giljo-ai/agentic-access/giljo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/giljo-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/giljo-ai/plans/giljo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giljo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/giljo-ai/rules/giljo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/giljo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/giljo-ai/json-ld/giljo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/giljo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/giljo-ai/vocabulary/giljo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/giljo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/giljo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/giljo-ai/data-model/giljo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/giljo-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/giljo-ai/changelog/giljo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/giljo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/giljo-ai/conventions/giljo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/giljo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/giljo-ai/conventions/giljo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/giljo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/giljo-ai/errors/giljo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/giljo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/giljo-ai/conformance/giljo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/giljo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/giljo-ai/well-known/giljo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/giljo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/giljo-ai/hosts/giljo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giljo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/giljo-ai/vendors/giljo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giljo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://giljo.ai/terms.html
- group: auth
  title: ''
  type: Security
  url: https://giljo.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://giljo.ai/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://giljo.ai/pricing.html
- group: docs
  title: ''
  type: Documentation
  url: https://giljo.ai/documentation/
- group: operate
  title: ''
  type: ChangeLog
  url: https://giljo.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://giljo.ai/blog/index.html
- group: auth
  href: https://artifacts.apis.io/giljo-ai/authentication/giljo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/giljo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/giljo-ai/security/giljo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/giljo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/giljo-ai/security/giljo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giljo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giljo.ai/
- group: commercial
  href: https://artifacts.apis.io/giljo-ai/terms/giljo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/giljo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/giljo-ai/privacy/giljo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/giljo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/giljo-ai/eligibility/giljo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/giljo-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/giljo-ai/data-license/giljo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/giljo-ai-data-license.yml
created: '2026-10-30'
description: GiljoAI provides an Agent Message Hub platform enabling multiple AI agents such as Claude, Codex, and OpenCode to collaborate via shared threads. The service offers a unified interface for task management, code generation, and workflow orchestration, targeting developers building multi‑agent applications. It includes documentation, pricing, and a blog, and integrates with GitHub repositories for code sharing.
finops:
- has_sources: true
  method: derived
  name: giljo-ai Finops
  primary_unit: seat
  service_category: ''
  slug: giljo-ai-finops
  template: false
image: https://giljo.ai/og-image.png
json_schemas:
- name: AccountDeletionStatus
  property_count: 7
  slug: giljo-ai-account-deletion-status
- name: APIKeyCreateRequest
  property_count: 1
  slug: giljo-ai-apikey-create-request
- name: APIKeyCreateResponse
  property_count: 6
  slug: giljo-ai-apikey-create-response
- name: APIKeyResponse
  property_count: 8
  slug: giljo-ai-apikey-response
- name: APIKeyRevokeResponse
  property_count: 3
  slug: giljo-ai-apikey-revoke-response
- name: AuthorizeRequest
  property_count: 9
  slug: giljo-ai-authorize-request
- name: CompleteSignupRequest
  property_count: 1
  slug: giljo-ai-complete-signup-request
- name: ConfirmLinkRequest
  property_count: 1
  slug: giljo-ai-confirm-link-request
- name: ConsentClientInfoResponse
  property_count: 4
  slug: giljo-ai-consent-client-info-response
- name: CreateThreadRequest
  property_count: 3
  slug: giljo-ai-create-thread-request
- name: DeletionCancelBody
  property_count: 3
  slug: giljo-ai-deletion-cancel-body
- name: DeletionConfirmBody
  property_count: 1
  slug: giljo-ai-deletion-confirm-body
- name: DeletionRequestBody
  property_count: 3
  slug: giljo-ai-deletion-request-body
- name: DeletionRequestResponse
  property_count: 3
  slug: giljo-ai-deletion-request-response
- name: DynamicClientRegistrationRequest
  property_count: 5
  slug: giljo-ai-dynamic-client-registration-request
- name: DynamicClientRegistrationResponse
  property_count: 8
  slug: giljo-ai-dynamic-client-registration-response
- name: EmailChangeRequest
  property_count: 2
  slug: giljo-ai-email-change-request
- name: FirstLoginCompleteRequest
  property_count: 2
  slug: giljo-ai-first-login-complete-request
- name: InitialPasswordRequest
  property_count: 1
  slug: giljo-ai-initial-password-request
- name: LegalAcceptanceStatus
  property_count: 10
  slug: giljo-ai-legal-acceptance-status
- name: LoginRequest
  property_count: 2
  slug: giljo-ai-login-request
- name: LoginResponse
  property_count: 5
  slug: giljo-ai-login-response
- name: OAuthMetadataResponse
  property_count: 13
  slug: giljo-ai-oauth-metadata-response
- name: PassBatonRequest
  property_count: 1
  slug: giljo-ai-pass-baton-request
- name: PasswordChangeResponse
  property_count: 1
  slug: giljo-ai-password-change-response
- name: PasswordChange
  property_count: 2
  slug: giljo-ai-password-change
- name: PasswordResetConfirmRequest
  property_count: 2
  slug: giljo-ai-password-reset-confirm-request
- name: PasswordResetRequest
  property_count: 2
  slug: giljo-ai-password-reset-request
- name: PostToThreadRequest
  property_count: 6
  slug: giljo-ai-post-to-thread-request
- name: RegistrationRequest
  property_count: 5
  slug: giljo-ai-registration-request
- name: TaskCreate
  property_count: 9
  slug: giljo-ai-task-create
- name: TaskResponse
  property_count: 18
  slug: giljo-ai-task-response
- name: TaskStatusResponse
  property_count: 4
  slug: giljo-ai-task-status-response
- name: TaskUpdate
  property_count: 12
  slug: giljo-ai-task-update
- name: UpdateThreadRequest
  property_count: 2
  slug: giljo-ai-update-thread-request
- name: UserResponse
  property_count: 11
  slug: giljo-ai-user-response
- name: UserUpdate
  property_count: 3
  slug: giljo-ai-user-update
jsonld:
- class_count: 61
  name: Giljo Ai Context
  property_count: 151
  slug: giljo-ai-context
layout: provider
modified: '2026-10-30'
name: giljo-ai
nav: Providers
network: true
overview: 'giljo-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account Deletion API, Account Lifecycle API, Auth API, and 10 more. Tagged areas include Company, Artificial Intelligence, Agents, Collaboration, and Platform.


  The giljo-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  giljo-ai''s developer surface includes changelog, pricing, documentation, engineering blog, authentication, and 27 more developer resources.'
plans:
- name: giljo-ai Plans Pricing
  plan_count: 3
  slug: giljo-ai-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: giljo-ai API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 2
  slug: giljo-ai-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.58
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 68.0
    developer_ergonomics: 25.0
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/giljo-ai/giljo-ai-2026-11-03T132823.png
security:
- kind: authentication
  name: giljo-ai Authentication
  slug: giljo-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: giljo-ai Domain Security
  slug: giljo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: giljo-ai Vulnerability Disclosure
  slug: giljo-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: giljo-ai-create-and-retrieve-task
  slug: giljo-ai-create-and-retrieve-task
  url: https://artifacts.apis.io/giljo-ai/skills/giljo-ai-create-and-retrieve-task.md
- name: giljo-ai-manage-connected-accounts
  slug: giljo-ai-manage-connected-accounts
  url: https://artifacts.apis.io/giljo-ai/skills/giljo-ai-manage-connected-accounts.md
slug: giljo-ai
tags:
- Company
- Artificial Intelligence
- Agents
- Collaboration
- Platform
website: https://giljo.ai/
---
