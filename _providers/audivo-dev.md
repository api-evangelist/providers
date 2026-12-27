---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: audivo-dev Agentic Access
  operation_count: 36
  slug: audivo-dev-agentic-access
  summary_line: 36 operations · 17 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Usage, limits, and supported languages for the calling account.
  name: audivo-dev Account API
  phrasing_intents:
  - id: getUsage
    intent: Check my credit balance and spend
    question: How many credits do I have left on my account?
  - id: getLimits
    intent: Get my account's rate and concurrency limits
    question: What are my account's rate, concurrency, duration and size limits?
  - id: listLanguages
    intent: List supported languages and their tiers
    question: Which languages does Audivo support, and at what tier?
  - id: listRequestLogs
    intent: List recent API requests and their costs
    question: How much did each of my recent API requests cost?
  phrasing_ops: 4
  slug: audivo-dev-account-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Dashboard-JWT key lifecycle management.
  name: audivo-dev API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List the account's API keys
    question: Which API keys does my account have?
  - id: createApiKey
    intent: Create a labeled API key
    question: How do I generate a new API key with a label?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: audivo-dev-api-keys-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Dashboard-JWT Stripe Checkout, Customer Portal, invoices, and refunds.
  name: audivo-dev Billing API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Buy a paid tier
    question: How do I send a customer to Stripe Checkout to buy a paid tier?
  - id: createPortalSession
    intent: Open the billing portal
    question: Can a suspended account open the billing portal?
  - id: listInvoices
    intent: List my invoices
    question: Where can I see my payment history?
  - id: getBillingAddress
    intent: Get my stored billing address
    question: What billing address is saved on my account?
  - id: updateBillingAddress
    intent: Save my billing address
    question: How do I change the billing address on my account?
  - id: getAutoRecharge
    intent: Check auto-recharge settings
    question: Is auto-recharge turned on for my account?
  - id: updateAutoRecharge
    intent: Turn auto-recharge on or off
    question: How do I switch auto-recharge on or off?
  - id: requestRefund
    intent: Refund unused paid-credit lots
    question: Can I refund a paid-credit lot that was never used?
  phrasing_ops: 8
  slug: audivo-dev-billing-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Public podcast show/episode search, charts, detail, and resolution. Every metadata/search/list call in this tag costs 1 credit; no catalog response echoes `credits_charged`, so the charge is stated he
  name: audivo-dev Catalog API
  phrasing_intents:
  - id: searchShows
    intent: Find a podcast show by name
    question: How do I find a podcast show by its title?
  - id: getChart
    intent: Get a chart of shows in a category
    question: How many shows can I get in a category chart?
  - id: listShowEpisodes
    intent: List a show's episode metadata
    question: What is the transcript presence and credit cost for each episode of a show?
  - id: resolvePointer
    intent: Resolve a podcast pointer to IDs
    question: How do I get an episode's canonical IDs from an Apple Podcasts URL?
  phrasing_ops: 4
  slug: audivo-dev-catalog-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Dashboard-JWT consent for an assistant connecting to the MCP server through OAuth, and the account's connected apps, each revocable.
  name: audivo-dev Connected Apps API
  phrasing_intents:
  - id: getOAuthRequest
    intent: Read a pending connection request
    question: What app is asking to connect and what will it be allowed to do?
  - id: decideOAuthRequest
    intent: Approve or decline a connection request
    question: How do I approve an app's request to connect to my account?
  - id: listConnectedApps
    intent: List connected apps
    question: Which apps are connected to my account?
  - id: revokeConnectedApp
    intent: Revoke a connected app
    question: How do I disconnect an app from my account?
  phrasing_ops: 4
  slug: audivo-dev-connected-apps-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Dashboard-JWT portable export and account deletion.
  name: audivo-dev Data API
  phrasing_intents:
  - id: exportAccountData
    intent: Export my account data
    question: How do I download a copy of my own account data?
  - id: deleteAccountData
    intent: Delete my account
    question: How do I delete my account and its linked data?
  phrasing_ops: 2
  slug: audivo-dev-data-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: 'The job group: what one confirm created. A group holds N ≥ 1 members, each a transcription job or a settled cache read; a single-episode `POST /v1/transcripts` is a group of one. A caller reads a grou'
  name: audivo-dev Groups API
  phrasing_intents:
  - id: listGroups
    intent: List my job groups
    question: Which job groups have I created?
  - id: getGroup
    intent: Read a job group's rollup
    question: How many jobs are in a group and what state are they in?
  - id: cancelGroup
    intent: Cancel pending jobs in a group
    question: Can I cancel jobs in a group that haven't started yet?
  phrasing_ops: 3
  slug: audivo-dev-groups-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Price a selection before spending. A quote resolves every episode in it, records what it resolved under a short TTL, and reserves nothing; the confirm that follows is the operation that spends, and it
  name: audivo-dev Quotes API
  phrasing_intents:
  - id: createQuote
    intent: Price a selection of episodes without spending
    question: How much would it cost to transcribe a chart of shows and uploads before I confirm?
  - id: confirmQuote
    intent: Spend a quoted price as a job group
    question: How do I turn a quote into actual transcription jobs?
  phrasing_ops: 2
  slug: audivo-dev-quotes-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Dashboard-JWT session establishment. One operation, called by the dashboard's backend-for-frontend whenever it turns a Cognito sign-in into a Audivo session, and the one place a caller who does not ye
  name: audivo-dev Session API
  phrasing_intents:
  - id: establishSession
    intent: Establish the signed-in user's Audivo session
    question: How do I start a session as a signed-in user?
  phrasing_ops: 1
  slug: audivo-dev-session-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Create, poll, retrieve, and cancel transcription jobs.
  name: audivo-dev Transcripts API
  phrasing_intents:
  - id: createTranscript
    intent: Transcribe a podcast episode into a timed transcript
    question: How do I turn a podcast episode into a clean, timed transcript?
  - id: getTranscriptJob
    intent: Poll a transcript job's status and progress
    question: Has my podcast transcript finished processing yet?
  - id: getEpisodeTranscript
    intent: Fetch a cached transcript for a podcast episode
    question: Can I read the transcript of a podcast episode that's already been transcribed?
  - id: getTranscriptRead
    intent: Re-read a transcript I've already paid for
    question: How do I read a transcript I've already paid for without being charged again?
  phrasing_ops: 4
  slug: audivo-dev-transcripts-api
- baseURL: https://api.audivo.dev
  baseurl_source: declared
  description: Audio the caller puts in Audivo's bucket and names as a source (ADR-0031).
  name: audivo-dev Uploads API
  phrasing_intents:
  - id: createUpload
    intent: Announce an audio file to upload
    question: How do I start uploading an audio file for transcription?
  phrasing_ops: 1
  slug: audivo-dev-uploads-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/audivo-dev/capabilities/audivo-dev-capability-edges.yml
  title: audivo-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/audivo-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/audivo-dev/agentic-access/audivo-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audivo-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/audivo-dev/rules/audivo-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/audivo-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/audivo-dev/json-ld/audivo-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audivo-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/audivo-dev/vocabulary/audivo-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audivo-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/audivo-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/audivo-dev/data-model/audivo-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audivo-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/audivo-dev/changelog/audivo-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/audivo-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/audivo-dev/conventions/audivo-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/audivo-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/audivo-dev/conventions/audivo-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/audivo-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/audivo-dev/authentication/audivo-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audivo-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/audivo-dev/errors/audivo-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audivo-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/audivo-dev/conformance/audivo-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audivo-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/audivo-dev/llms/audivo-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audivo-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/audivo-dev/a2a/audivo-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/audivo-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/audivo-dev/well-known/audivo-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audivo-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/audivo-dev/hosts/audivo-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audivo-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/audivo-dev/vendors/audivo-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audivo-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dash.audivo.dev/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.audivo.dev/changelog
- group: auth
  href: https://artifacts.apis.io/audivo-dev/security/audivo-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audivo-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audivo.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.audivo.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.audivo.dev/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.audivo.dev/quickstart
- group: operate
  title: ''
  type: Support
  url: https://audivo.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audivo.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audivo.dev/terms
- group: commercial
  href: https://artifacts.apis.io/audivo-dev/terms/audivo-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audivo-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audivo-dev/privacy/audivo-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audivo-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audivo-dev/eligibility/audivo-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audivo-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/audivo-dev/ai-preferences/audivo-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/audivo-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/audivo-dev/data-license/audivo-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audivo-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.audivo.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.audivo.dev/.well-known/skills/index.json
created: '2026-10-30'
description: Audivo provides a podcast transcript API that transforms public podcast episodes into structured, timed text in multiple formats such as JSON, SRT, VTT, and Markdown. The service offers a clear pricing model with free credits on signup, supports various input methods like RSS feeds and episode IDs, and includes features like caching, quoting, and rate limits. Audivo aims to simplify integration of podcast content for developers building searchable or analytical applications.
image: https://audivo.dev/opengraph-image?94d944e67a07dad7
json_schemas:
- name: ApiKeyCreateRequest
  property_count: 2
  slug: audivo-dev-api-key-create-request
- name: ApiKeyCreateResponse
  property_count: 7
  slug: audivo-dev-api-key-create-response
- name: ApiKeysListResponse
  property_count: 1
  slug: audivo-dev-api-keys-list-response
- name: AutoRechargeResponse
  property_count: 7
  slug: audivo-dev-auto-recharge-response
- name: ChartResponse
  property_count: 5
  slug: audivo-dev-chart-response
- name: ConnectedAppsListResponse
  property_count: 1
  slug: audivo-dev-connected-apps-list-response
- name: CreateUploadRequest
  property_count: 5
  slug: audivo-dev-create-upload-request
- name: DataDeletionReceipt
  property_count: 3
  slug: audivo-dev-data-deletion-receipt
- name: DataExportResponse
  property_count: 2
  slug: audivo-dev-data-export-response
- name: EpisodesListResponse
  property_count: 2
  slug: audivo-dev-episodes-list-response
- name: JobGroupResponse
  property_count: 13
  slug: audivo-dev-job-group-response
- name: JobStatus
  property_count: 17
  slug: audivo-dev-job-status
- name: OAuthDecisionRequest
  property_count: 1
  slug: audivo-dev-oauth-decision-request
- name: OAuthDecision
  property_count: 2
  slug: audivo-dev-oauth-decision
- name: OAuthRequestView
  property_count: 6
  slug: audivo-dev-oauth-request-view
- name: QuoteResponse
  property_count: 14
  slug: audivo-dev-quote-response
- name: ResolveResult
  property_count: 6
  slug: audivo-dev-resolve-result
- name: SessionResponse
  property_count: 3
  slug: audivo-dev-session-response
- name: ShowSearchResponse
  property_count: 3
  slug: audivo-dev-show-search-response
- name: TranscriptRead
  property_count: 9
  slug: audivo-dev-transcript-read
- name: UploadCreated
  property_count: 9
  slug: audivo-dev-upload-created
- name: UsageResponse
  property_count: 10
  slug: audivo-dev-usage-response
jsonld:
- class_count: 94
  name: Audivo Dev Context
  property_count: 199
  slug: audivo-dev-context
layout: provider
modified: '2026-10-30'
name: audivo-dev
nav: Providers
network: true
overview: 'audivo-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, API Keys API, Billing API, and 8 more. Tagged areas include Company, Podcasts, Transcripts, and Audio.


  The audivo-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  audivo-dev''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, and 29 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: audivo-dev API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 7
  slug: audivo-dev-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 42.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.9
  coverage:
    artifact_dirs: 32
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 41.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/audivo-dev/audivo-dev-2026-11-03T121316.png
security:
- kind: authentication
  name: audivo-dev Authentication
  slug: audivo-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: audivo-dev Domain Security
  slug: audivo-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: audivo-dev-billing-setup
  slug: audivo-dev-billing-setup
  url: https://artifacts.apis.io/audivo-dev/skills/audivo-dev-billing-setup.md
- name: audivo-dev-create-and-confirm-quote
  slug: audivo-dev-create-and-confirm-quote
  url: https://artifacts.apis.io/audivo-dev/skills/audivo-dev-create-and-confirm-quote.md
- name: audivo-dev-export-and-delete-data
  slug: audivo-dev-export-and-delete-data
  url: https://artifacts.apis.io/audivo-dev/skills/audivo-dev-export-and-delete-data.md
- name: audivo-dev-manage-connected-apps
  slug: audivo-dev-manage-connected-apps
  url: https://artifacts.apis.io/audivo-dev/skills/audivo-dev-manage-connected-apps.md
- name: audivo-dev-manage-groups
  slug: audivo-dev-manage-groups
  url: https://artifacts.apis.io/audivo-dev/skills/audivo-dev-manage-groups.md
slug: audivo-dev
tags:
- Company
- Podcasts
- Transcripts
- Audio
website: https://audivo.dev/
---
