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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 44
  human_in_the_loop: 9
  name: FlashData Agentic Access
  operation_count: 90
  slug: flashdata-dev-agentic-access
  summary_line: 90 operations · 44 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Account API from FlashData — 5 operation(s) for account.
  name: FlashData Account API
  slug: flashdata-dev-account-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Agent Connections API from FlashData — 12 operation(s) for agent connections.
  name: FlashData Agent Connections API
  slug: flashdata-dev-agent-connections-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The API Keys API from FlashData — 5 operation(s) for api keys.
  name: FlashData API Keys API
  slug: flashdata-dev-api-keys-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Auth API from FlashData — 15 operation(s) for auth.
  name: FlashData Auth API
  slug: flashdata-dev-auth-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Billing API from FlashData — 7 operation(s) for billing.
  name: FlashData Billing API
  slug: flashdata-dev-billing-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Bulk Jobs API from FlashData — 7 operation(s) for bulk jobs.
  name: FlashData Bulk Jobs API
  slug: flashdata-dev-bulk-jobs-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Catalog API from FlashData — 3 operation(s) for catalog.
  name: FlashData Catalog API
  slug: flashdata-dev-catalog-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Credits API from FlashData — 7 operation(s) for credits.
  name: FlashData Credits API
  slug: flashdata-dev-credits-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Data Queries API from FlashData — 3 operation(s) for data queries.
  name: FlashData Data Queries API
  slug: flashdata-dev-data-queries-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Delivery API from FlashData — 3 operation(s) for delivery.
  name: FlashData Delivery API
  slug: flashdata-dev-delivery-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Jobs API from FlashData — 3 operation(s) for jobs.
  name: FlashData Jobs API
  slug: flashdata-dev-jobs-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Onboarding API from FlashData — 1 operation(s) for onboarding.
  name: FlashData Onboarding API
  slug: flashdata-dev-onboarding-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Overview API from FlashData — 1 operation(s) for overview.
  name: FlashData Overview API
  slug: flashdata-dev-overview-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Playground API from FlashData — 2 operation(s) for playground.
  name: FlashData Playground API
  slug: flashdata-dev-playground-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The System API from FlashData — 2 operation(s) for system.
  name: FlashData System API
  slug: flashdata-dev-system-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: The Trial Credits API from FlashData — 1 operation(s) for trial credits.
  name: FlashData Trial Credits API
  slug: flashdata-dev-trial-credits-api
artifact_total: 76
common:
- group: agent
  href: https://artifacts.apis.io/flashdata-dev/agentic-access/flashdata-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flashdata-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flashdata-dev/plans/flashdata-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flashdata-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flashdata-dev/rules/flashdata-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/flashdata-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/flashdata-dev/json-ld/flashdata-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flashdata-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/flashdata-dev/vocabulary/flashdata-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flashdata-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flashdata-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flashdata-dev/data-model/flashdata-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flashdata-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/flashdata-dev/cli/flashdata-dev-cli.yml
  title: ''
  type: CLI
  url: cli/flashdata-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/flashdata-dev/changelog/flashdata-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flashdata-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/flashdata-dev/conventions/flashdata-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flashdata-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/flashdata-dev/conventions/flashdata-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flashdata-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flashdata-dev/authentication/flashdata-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flashdata-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/flashdata-dev/errors/flashdata-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flashdata-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flashdata-dev/conformance/flashdata-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flashdata-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flashdata-dev/llms/flashdata-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flashdata-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/flashdata-dev/well-known/flashdata-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flashdata-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/flashdata-dev/hosts/flashdata-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flashdata-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/flashdata-dev/vendors/flashdata-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flashdata-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/flashdata-dev/packages/flashdata-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/flashdata-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/flashdata-dev/packages/flashdata-dev-packages.yml
  title: ''
  type: Packages
  url: packages/flashdata-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flashdata.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flashdata.dev/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://flashdata.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://flashdata.dev/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://flashdata.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://flashdata.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://flashdata.dev/signup
- group: docs
  title: ''
  type: APIReference
  url: https://flashdata.dev/docs/reference
- group: auth
  href: https://artifacts.apis.io/flashdata-dev/security/flashdata-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flashdata-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flashdata.dev/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://flashdata.dev/mcp
  - status: 401
    url: https://data.flashdata.dev/mcp
  - status: 200
    url: https://flashdata.dev/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FlashData provides a suite of data services APIs, including Google Search, YouTube Data, and YouTube Download capabilities. Their platform enables developers to integrate web search, video metadata retrieval, and bulk media downloading into applications, with flexible pricing and cloud storage integration. The company offers extensive documentation, quickstart guides, and support resources to help users get started quickly.
image: https://flashdata.dev/opengraph-image
json_schemas:
- name: AccountDeletionRequest
  property_count: 12
  slug: flashdata-dev-account-deletion-request
- name: Account
  property_count: 10
  slug: flashdata-dev-account
- name: AgentCapabilities
  property_count: 11
  slug: flashdata-dev-agent-capabilities
- name: AgentClaim
  property_count: 5
  slug: flashdata-dev-agent-claim
- name: AgentConnection
  property_count: 16
  slug: flashdata-dev-agent-connection
- name: AgentOnboardingStatus
  property_count: 5
  slug: flashdata-dev-agent-onboarding-status
- name: AgentRegistrationRequest
  property_count: 5
  slug: flashdata-dev-agent-registration-request
- name: AgentRegistration
  property_count: 6
  slug: flashdata-dev-agent-registration
- name: ApiAccessLimits
  property_count: 5
  slug: flashdata-dev-api-access-limits
- name: ApiAccessPricing
  property_count: 5
  slug: flashdata-dev-api-access-pricing
- name: ApiAccess
  property_count: 2
  slug: flashdata-dev-api-access
- name: ApiKeyCreated
  property_count: 2
  slug: flashdata-dev-api-key-created
- name: ApiKey
  property_count: 10
  slug: flashdata-dev-api-key
- name: ApiKeyUsage
  property_count: 9
  slug: flashdata-dev-api-key-usage
- name: APIKeyIdentity
  property_count: 11
  slug: flashdata-dev-apikey-identity
- name: AsyncQuery_youtube_captions
  property_count: 4
  slug: flashdata-dev-async-query-youtube-captions
- name: AsyncQuery_youtube_download
  property_count: 4
  slug: flashdata-dev-async-query-youtube-download
- name: AsyncQuery_youtube_search_extended
  property_count: 4
  slug: flashdata-dev-async-query-youtube-search-extended
- name: AsyncQuery_youtube_search
  property_count: 4
  slug: flashdata-dev-async-query-youtube-search
- name: AsyncQuery_youtube_transcript
  property_count: 4
  slug: flashdata-dev-async-query-youtube-transcript
- name: BillingPaymentPage
  property_count: 2
  slug: flashdata-dev-billing-payment-page
- name: ConsoleJob
  property_count: 13
  slug: flashdata-dev-console-job
- name: ConsoleOverview
  property_count: 7
  slug: flashdata-dev-console-overview
- name: CreateApiKeyRequest
  property_count: 3
  slug: flashdata-dev-create-api-key-request
- name: CreateBulkJobRequest
  property_count: 3
  slug: flashdata-dev-create-bulk-job-request
- name: CreateDeliveryWebhookRequest
  property_count: 2
  slug: flashdata-dev-create-delivery-webhook-request
- name: CreditBalance
  property_count: 8
  slug: flashdata-dev-credit-balance
- name: CreditPolicy
  property_count: 4
  slug: flashdata-dev-credit-policy
- name: CreditTransaction
  property_count: 8
  slug: flashdata-dev-credit-transaction
- name: DataSource
  property_count: 8
  slug: flashdata-dev-data-source
- name: DeliveryWebhook
  property_count: 8
  slug: flashdata-dev-delivery-webhook
- name: Health
  property_count: 4
  slug: flashdata-dev-health
- name: HostedSession
  property_count: 3
  slug: flashdata-dev-hosted-session
- name: Invoice
  property_count: 13
  slug: flashdata-dev-invoice
- name: LegalAcceptanceRequest
  property_count: 3
  slug: flashdata-dev-legal-acceptance-request
- name: LoginRequest
  property_count: 3
  slug: flashdata-dev-login-request
- name: LoginResponse
  property_count: 3
  slug: flashdata-dev-login-response
- name: MarkdownQueryResult
  property_count: 4
  slug: flashdata-dev-markdown-query-result
- name: OAuthConnection
  property_count: 6
  slug: flashdata-dev-oauth-connection
- name: OAuthConsent
  property_count: 5
  slug: flashdata-dev-oauth-consent
- name: OnboardingProgress
  property_count: 9
  slug: flashdata-dev-onboarding-progress
- name: Pagination
  property_count: 4
  slug: flashdata-dev-pagination
- name: PlanCatalog
  property_count: 6
  slug: flashdata-dev-plan-catalog
- name: PublicLegalVersions
  property_count: 3
  slug: flashdata-dev-public-legal-versions
- name: PublicStatus
  property_count: 3
  slug: flashdata-dev-public-status
- name: RegisterRequest
  property_count: 6
  slug: flashdata-dev-register-request
- name: Session
  property_count: 9
  slug: flashdata-dev-session
- name: SubscriptionCancellationChange
  property_count: 3
  slug: flashdata-dev-subscription-cancellation-change
- name: SubscriptionChange
  property_count: 5
  slug: flashdata-dev-subscription-change
- name: Subscription
  property_count: 8
  slug: flashdata-dev-subscription
- name: TrialCreditState
  property_count: 5
  slug: flashdata-dev-trial-credit-state
- name: UpdateAccountRequest
  property_count: 2
  slug: flashdata-dev-update-account-request
- name: UpdateOnboardingRequest
  property_count: 3
  slug: flashdata-dev-update-onboarding-request
jsonld:
- class_count: 115
  name: Flashdata Dev Context
  property_count: 249
  slug: flashdata-dev-context
layout: provider
modified: '2026-11-08'
name: FlashData
nav: Providers
network: true
overview: 'FlashData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Agent Connections API, API Keys API, and 13 more. Tagged areas include SERP, Video Metadata, Media Download, Cloud Storage, and Developer Tools.


  The FlashData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlashData''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, pricing, signup flow, and 23 more developer resources.'
plans:
- name: FlashData Plans Pricing
  plan_count: 5
  slug: flashdata-dev-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: FlashData API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 11
  slug: flashdata-dev-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FlashData Authentication
  slug: flashdata-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FlashData Domain Security
  slug: flashdata-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-health
  slug: flashdata-dev-get-health
slug: flashdata-dev
tags:
- SERP
- Video Metadata
- Media Download
- Cloud Storage
- Developer Tools
- AI Agents
website: https://flashdata.dev/
---
