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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 123
  human_in_the_loop: 7
  name: GEN Agentic Access
  operation_count: 187
  slug: gen-pro-agentic-access
  summary_line: 187 operations · 123 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Conversational AI agent interface. All endpoints use base URL `https://agent.gen.pro/v1`.
  name: GEN Agent Chat API
  slug: gen-pro-agent-chat-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: '**Preferred** single-endpoint read/write for the agent setup canvas. One flat PATCH updates every brand field, personality, and default voice in a single call. Field names mirror what the FE Setup can'
  name: GEN Agent Core API
  slug: gen-pro-agent-core-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: (Legacy) Manage the agent's identity, voice, and brand profile. Prefer Agent Core for new work.
  name: GEN Agent Profile API
  slug: gen-pro-agent-profile-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Voice library, ElevenLabs integration, prompt-based design (4-step flow), audio-sample cloning, async TTS preview.
  name: GEN Agent Voice API
  slug: gen-pro-agent-voice-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Create, read, update, and delete agents and their avatars.
  name: GEN Agents API
  slug: gen-pro-agents-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Create and manage Personal Access Tokens (PATs) for API authentication.
  name: GEN API Keys API
  slug: gen-pro-api-keys-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Browse asset libraries and manage asset folders.
  name: GEN Asset Libraries API
  slug: gen-pro-asset-libraries-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Credit balance, plans, transactions, and credit purchase flows.
  name: GEN Billing API
  slug: gen-pro-billing-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Read and update individual cells.
  name: GEN Cells API
  slug: gen-pro-cells-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: A person the agent can appear as, with looks (images) and talking characters (talking videos). Characters were called avatars; the /v1/avatars routes still work as deprecated aliases.
  name: GEN Characters API
  slug: gen-pro-characters-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Manage columns within a sheet.
  name: GEN Columns API
  slug: gen-pro-columns-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Monitor and discover social media content across multiple platforms.
  name: GEN Content Monitoring API
  slug: gen-pro-content-monitoring-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Upload and manage content resources (images, videos, audio).
  name: GEN Content Resources API
  slug: gen-pro-content-resources-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Get pre-signed S3 URLs for large file uploads.
  name: GEN Direct Upload API
  slug: gen-pro-direct-upload-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Identify the authenticated user, their workspaces, and agents.
  name: GEN Discovery API
  slug: gen-pro-discovery-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Trigger AI content generation on cells and layers.
  name: GEN Generations API
  slug: gen-pro-generations-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Manage video layers within cells.
  name: GEN Layers API
  slug: gen-pro-layers-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Manage organizations (workspaces).
  name: GEN Organizations API
  slug: gen-pro-organizations-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Back up GEN assets to Walrus with verifiable hashes. Base URL `https://agent-core.gen.pro/v1`. Public assets may be uploaded raw; private assets must be encrypted before upload because Walrus blobs ar
  name: GEN Proof of Genesis API
  slug: gen-pro-proof-of-genesis-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Post and schedule content to social media platforms.
  name: GEN Publishing API
  slug: gen-pro-publishing-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: 'Scheduled agent runs ("daily tasks"). Base URL `https://agent.gen.pro/v1`. Each scheduled run is gated by available credits: a job remains configured if credits run out and resumes when they return.'
  name: GEN Recurring Jobs API
  slug: gen-pro-recurring-jobs-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Manage rows within a sheet.
  name: GEN Rows API
  slug: gen-pro-rows-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Create and retrieve Auto Content Engine sheets (vidsheets).
  name: GEN Sheets API
  slug: gen-pro-sheets-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Backend/API-first DJ-style song mixing. Base URL `https://agent.gen.pro/v1`.
  name: GEN Song Mixes API
  slug: gen-pro-song-mixes-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Browse and clone pre-configured engine templates.
  name: GEN Templates API
  slug: gen-pro-templates-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Global variables for template substitution.
  name: GEN Variables API
  slug: gen-pro-variables-api
- baseURL: https://api.gen.pro/v1
  baseurl_source: declared
  description: Named collections of monitoring sources (accounts, hashtags, keywords) per agent. Base URL `https://agent-core.gen.pro/v1`. Scraped data feeds back into agent chat and content idea generation. CRUD op
  name: GEN Watchlists API
  slug: gen-pro-watchlists-api
artifact_total: 71
asyncapis:
- description: ''
  name: Gen Pro Webhooks
  slug: gen-pro-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gen-pro/capabilities/gen-pro-capability-edges.yml
  title: GEN Business Capability Map
  type: CapabilityMap
  url: capabilities/gen-pro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gen-pro/agentic-access/gen-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gen-pro-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gen-pro/rules/gen-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/gen-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/gen-pro/json-ld/gen-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gen-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/gen-pro/vocabulary/gen-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gen-pro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gen-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gen-pro/asyncapi/gen-pro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gen-pro-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gen-pro/data-model/gen-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gen-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/gen-pro/conventions/gen-pro-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gen-pro-conventions.yml
- group: design
  href: https://artifacts.apis.io/gen-pro/conventions/gen-pro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gen-pro-conventions.yml
- group: design
  href: https://artifacts.apis.io/gen-pro/errors/gen-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gen-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gen-pro/conformance/gen-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gen-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gen-pro/llms/gen-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gen-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/gen-pro/hosts/gen-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gen-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/gen-pro/vendors/gen-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gen-pro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gen.pro/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gen.pro/
- group: start
  title: ''
  type: SignUp
  url: https://gen.pro/signupnow
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gen.pro/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://gen.pro/pricing
- group: company
  title: ''
  type: Blog
  url: https://gen.pro/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.gen.pro/
- group: docs
  title: ''
  type: APIReference
  url: https://gen.pro/docs
- group: auth
  href: https://artifacts.apis.io/gen-pro/authentication/gen-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gen-pro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gen-pro/security/gen-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gen-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gen.pro/
created: '2026-11-09'
description: GEN is an AI‑powered content engine that automates video creation for TikTok, Instagram and YouTube. It scans millions of short‑form videos to identify trending topics, generates scripts, visuals and captions, and auto‑posts to the platforms. Subscription plans are offered via Stripe.
image: https://gen.pro/opengraph.png
json_schemas:
- name: AgentCorePatchResult
  property_count: 0
  slug: gen-pro-agent-core-patch-result
- name: AgentCorePatch
  property_count: 16
  slug: gen-pro-agent-core-patch
- name: AgentCore
  property_count: 17
  slug: gen-pro-agent-core
- name: AgentDetail
  property_count: 10
  slug: gen-pro-agent-detail
- name: Agent
  property_count: 2
  slug: gen-pro-agent
- name: ApiKey
  property_count: 8
  slug: gen-pro-api-key
- name: AutomationActionTarget
  property_count: 0
  slug: gen-pro-automation-action-target
- name: Avatar
  property_count: 5
  slug: gen-pro-avatar
- name: Cell
  property_count: 10
  slug: gen-pro-cell
- name: Column
  property_count: 10
  slug: gen-pro-column
- name: ContentResource
  property_count: 5
  slug: gen-pro-content-resource
- name: Conversation
  property_count: 7
  slug: gen-pro-conversation
- name: DirectUpload
  property_count: 8
  slug: gen-pro-direct-upload
- name: Generation
  property_count: 7
  slug: gen-pro-generation
- name: Idea
  property_count: 7
  slug: gen-pro-idea
- name: Layer
  property_count: 10
  slug: gen-pro-layer
- name: Organization
  property_count: 10
  slug: gen-pro-organization
- name: ProofOfGenesisBackupCreate
  property_count: 12
  slug: gen-pro-proof-of-genesis-backup-create
- name: ProofOfGenesisBackup
  property_count: 39
  slug: gen-pro-proof-of-genesis-backup
- name: PublishedPostUpdate
  property_count: 4
  slug: gen-pro-published-post-update
- name: RecurringJobCreate
  property_count: 6
  slug: gen-pro-recurring-job-create
- name: RecurringJobDeliveryPreferences
  property_count: 0
  slug: gen-pro-recurring-job-delivery-preferences
- name: RecurringJob
  property_count: 13
  slug: gen-pro-recurring-job
- name: RecurringJobUpdate
  property_count: 5
  slug: gen-pro-recurring-job-update
- name: Row
  property_count: 7
  slug: gen-pro-row
- name: Sheet
  property_count: 13
  slug: gen-pro-sheet
- name: SongMixJob
  property_count: 12
  slug: gen-pro-song-mix-job
- name: SongMixRequest
  property_count: 7
  slug: gen-pro-song-mix-request
- name: Template
  property_count: 9
  slug: gen-pro-template
- name: TranscriptionData
  property_count: 0
  slug: gen-pro-transcription-data
- name: User
  property_count: 5
  slug: gen-pro-user
- name: WatchSourceInput
  property_count: 4
  slug: gen-pro-watch-source-input
- name: WatchSource
  property_count: 10
  slug: gen-pro-watch-source
- name: WatchlistCreateRequest
  property_count: 5
  slug: gen-pro-watchlist-create-request
- name: Watchlist
  property_count: 12
  slug: gen-pro-watchlist
- name: WatchlistUpdateRequest
  property_count: 3
  slug: gen-pro-watchlist-update-request
- name: Workspace
  property_count: 2
  slug: gen-pro-workspace
jsonld:
- class_count: 70
  name: Gen Pro Context
  property_count: 269
  slug: gen-pro-context
layout: provider
modified: '2026-11-09'
name: GEN
nav: Providers
network: true
overview: 'GEN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Agent Chat API, Agent Core API, Agent Profile API, and 24 more. Tagged areas include Artificial Intelligence, Video Generation, Social Media, Automation, and Content Creation.


  The GEN catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GEN''s developer surface includes signup flow, pricing, engineering blog, documentation, API reference, authentication, and 20 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: GEN API Rules
  rule_count: 63
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 14
  slug: gen-pro-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 45.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/gen-pro/gen-pro-2026-12-08T211636.png
security:
- kind: authentication
  name: GEN Authentication
  slug: gen-pro-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: GEN Domain Security
  slug: gen-pro-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: example
  slug: gen-pro-example-skill
  url: https://artifacts.apis.io/gen-pro/skills/gen-pro-example-skill.md
slug: gen-pro
tags:
- Artificial Intelligence
- Video Generation
- Social Media
- Automation
- Content Creation
- Company
website: https://gen.pro/
---
