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
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-11-28'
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
  slug: pricklymails-com-account-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: The AI agents allowed to act on your account, each with its own scopes.
  name: pricklymails-com Agents API
  slug: pricklymails-com-agents-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Create, list, update, and revoke API keys, and inspect the key in use.
  name: pricklymails-com API Keys API
  slug: pricklymails-com-api-keys-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Registration, login, token refresh, password reset, and 2FA.
  name: pricklymails-com Auth API
  slug: pricklymails-com-auth-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: 'Verify a list of addresses: submit, append, list, and read the results.'
  name: pricklymails-com Batches API
  slug: pricklymails-com-batches-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Checkout and billing portal sessions.
  name: pricklymails-com Billing API
  slug: pricklymails-com-billing-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Public, unauthenticated pricing and plan configuration.
  name: pricklymails-com Config API
  slug: pricklymails-com-config-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Your verification jobs and their details.
  name: pricklymails-com Jobs API
  slug: pricklymails-com-jobs-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: What happened on your account, as a read-only history.
  name: pricklymails-com Notifications API
  slug: pricklymails-com-notifications-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: 'OAuth 2.1 authorization server: dynamic client registration (RFC 7591), discovery metadata (RFC 8414), and the authorization-code-with-PKCE flow (authorize, consent, token).'
  name: pricklymails-com OAuth API
  slug: pricklymails-com-oauth-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: The authenticated user's active sessions.
  name: pricklymails-com Sessions API
  slug: pricklymails-com-sessions-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Your usage statistics, and the public service figures.
  name: pricklymails-com Stats API
  slug: pricklymails-com-stats-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: The caller's subscription plan and status.
  name: pricklymails-com Subscription API
  slug: pricklymails-com-subscription-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Verify one address and read its result.
  name: pricklymails-com Verification API
  slug: pricklymails-com-verification-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Your token balance and its ledger.
  name: pricklymails-com Wallet API
  slug: pricklymails-com-wallet-api
- baseURL: https://api.pricklymails.com
  baseurl_source: declared
  description: Webhook endpoints that receive your verification events.
  name: pricklymails-com Webhooks API
  slug: pricklymails-com-webhooks-api
artifact_total: 71
common:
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


  pricklymails-com''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, pricing, and 26 more developer resources.'
plans:
- name: pricklymails-com Plans Pricing
  plan_count: 0
  slug: pricklymails-com-plans-pricing
random_paper: 0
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
scopes:
- name: pricklymails-com Scopes
  scope_count: 0
  slug: pricklymails-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.34
  coverage:
    artifact_dirs: 38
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
    developer_ergonomics: 46.9
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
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
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
slug: pricklymails-com
tags:
- Email Verification
- Software-as-a-Service
- Data Validation
- EU-hosted
website: https://pricklymails.com/
---
