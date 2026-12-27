---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: FlashData Agentic Access
  operation_count: 34
  slug: flashdata-dev-agentic-access
  summary_line: 34 operations · 10 acting
api_count: 1
apis:
- baseURL: https://data.flashdata.dev
  baseurl_source: declared
  description: 'Run Google Search (web, images, news, shopping, videos, places) and YouTube Data (search, extended search, metadata, transcripts, captions, channels, suggestions, license labels) queries in realtime, '
  name: FlashData Google Search and YouTube Data API
  slug: flashdata-dev-data-queries-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: Register and hand off temporary agent connections used by the FlashData CLI and agent onboarding flow.
  name: FlashData Agent Connections API
  slug: flashdata-dev-agent-connections-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: Inspect the API access and identity attached to the calling API key.
  name: FlashData API Keys API
  slug: flashdata-dev-api-keys-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: Create, start, pause, resume, cancel and download results of bulk query jobs.
  name: FlashData Bulk Jobs API
  slug: flashdata-dev-bulk-jobs-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: Public catalog of FlashData data sources, plans and current legal versions.
  name: FlashData Catalog API
  slug: flashdata-dev-catalog-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: Read the shared Credits balance, usage pricing, limits and usage for an API key.
  name: FlashData Credits API
  slug: flashdata-dev-credits-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: Read the status and results of asynchronous data-query and download jobs.
  name: FlashData Jobs API
  slug: flashdata-dev-jobs-api
- baseURL: https://api.flashdata.dev/v2
  baseurl_source: declared
  description: Public health and status endpoints.
  name: FlashData System API
  slug: flashdata-dev-system-api
artifact_total: 90
asyncapis:
- description: ''
  name: Flashdata Dev Webhooks
  slug: flashdata-dev-webhooks
common:
- group: design
  href: https://artifacts.apis.io/flashdata-dev/asyncapi/flashdata-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flashdata-dev-webhooks.yml
- group: other
  href: https://artifacts.apis.io/flashdata-dev/capabilities/flashdata-dev-capability-edges.yml
  title: FlashData Business Capability Map
  type: X-CapabilityMap
  url: capabilities/flashdata-dev-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/flashdata-dev/rate-limits/flashdata-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flashdata-dev-rate-limits.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flashdata.dev/security
- group: build
  href: https://artifacts.apis.io/flashdata-dev/mcp/flashdata-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/flashdata-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flashdata-dev/mcp/flashdata-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flashdata-dev-mcp.yml
- group: build
  href: https://artifacts.apis.io/flashdata-dev/integrations/flashdata-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flashdata-dev-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/flashdata-dev/security/flashdata-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flashdata-dev-trust-center.yml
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
  type: X-Hosts
  url: hosts/flashdata-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/flashdata-dev/vendors/flashdata-dev-vendors.yml
  title: ''
  type: X-Vendors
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
- group: start
  title: ''
  type: GettingStarted
  url: https://flashdata.dev/docs/guides/quickstart
- group: operate
  title: Contact and support (support@flashdata.dev)
  type: Support
  url: https://flashdata.dev/contact
- group: auth
  title: ''
  type: Security
  url: https://flashdata.dev/security
- group: operate
  title: ''
  type: FAQ
  url: https://flashdata.dev/faq
- group: start
  title: ''
  type: Login
  url: https://flashdata.dev/login
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://flashdata.dev/legal/privacy
- group: agent
  title: ''
  type: MCPServer
  url: https://flashdata.dev/mcp
created: '2026-11-08'
description: FlashData provides Google Search, YouTube Data and YouTube Download APIs. Retrieve structured Google web, image, news, shopping, video and places results; find videos and read video and channel metadata, existing transcripts and captions, suggestions and license labels; or deliver YouTube video and audio files to your own cloud storage. Call the APIs over HTTPS with an API key, connect through the hosted MCP server at data.flashdata.dev/mcp, or install FlashData skills for your coding agent. One shared Credits balance covers every product. Try the homepage playground without an account, then start with a free trial (no credit card required) after email verification. Continue on pay as you go with no monthly fee, or choose a subscription with included Credits and lower usage rates.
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
- class_count: 75
  name: Flashdata Dev Context
  property_count: 157
  slug: flashdata-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at data.flashdata.dev over streamable HTTP requiring an API key; 22 tools listed.
  name: FlashData MCP — Google Search and YouTube
  slug: flashdata-mcp-google-search-and-youtube
- description: ''
  name: FlashData MCP Server
  slug: mcp
modified: '2026-12-24'
name: FlashData
nav: Providers
network: true
overview: 'FlashData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Google Search and YouTube Data API, Agent Connections API, API Keys API, and 5 more. Tagged areas include SERP, Video Metadata, Media Download, Cloud Storage, and Developer Tools.


  The FlashData catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FlashData''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: FlashData Plans Pricing
  plan_count: 6
  slug: flashdata-dev-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: FlashData Rate Limits
  slug: flashdata-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: FlashData API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 10
  slug: flashdata-dev-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.53
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
- kind: trust-center
  name: FlashData Trust Center
  slug: flashdata-dev-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 18
skills:
- name: get-health
  slug: flashdata-dev-get-health
  url: https://artifacts.apis.io/flashdata-dev/skills/flashdata-dev-get-health.md
- name: flashdata-mcp
  slug: flashdata-mcp
  url: https://artifacts.apis.io/flashdata-dev/skills/flashdata-mcp.md
- name: flashdata
  slug: flashdata
  url: https://artifacts.apis.io/flashdata-dev/skills/flashdata.md
- name: google-image-search
  slug: google-image-search
  url: https://artifacts.apis.io/flashdata-dev/skills/google-image-search.md
- name: google-news
  slug: google-news
  url: https://artifacts.apis.io/flashdata-dev/skills/google-news.md
- name: google-places
  slug: google-places
  url: https://artifacts.apis.io/flashdata-dev/skills/google-places.md
- name: google-search
  slug: google-search
  url: https://artifacts.apis.io/flashdata-dev/skills/google-search.md
- name: google-shopping
  slug: google-shopping
  url: https://artifacts.apis.io/flashdata-dev/skills/google-shopping.md
- name: google-video-search
  slug: google-video-search
  url: https://artifacts.apis.io/flashdata-dev/skills/google-video-search.md
- name: youtube-autocomplete
  slug: youtube-autocomplete
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-autocomplete.md
- name: youtube-captions
  slug: youtube-captions
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-captions.md
- name: youtube-channel
  slug: youtube-channel
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-channel.md
- name: youtube-download
  slug: youtube-download
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-download.md
- name: youtube-extended-search
  slug: youtube-extended-search
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-extended-search.md
- name: youtube-license-check
  slug: youtube-license-check
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-license-check.md
- name: youtube-metadata
  slug: youtube-metadata
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-metadata.md
- name: youtube-search
  slug: youtube-search
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-search.md
- name: youtube-transcript
  slug: youtube-transcript
  url: https://artifacts.apis.io/flashdata-dev/skills/youtube-transcript.md
slug: flashdata-dev
tags:
- SERP
- Video Metadata
- Media Download
- Cloud Storage
- Developer Tools
- AI Agents
- Google Search
- YouTube
- Transcripts
- Captions
- MCP
- Agent Skills
website: https://flashdata.dev/
---
