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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: Algebras AI Agentic Access
  operation_count: 44
  slug: algebras-ai-inc-agentic-access
  summary_line: 44 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  description: The Authentication API from Algebras AI Inc. — 1 operation(s) for authentication.
  name: Algebras AI Inc. Authentication API
  phrasing_intents:
  - id: getMe
    intent: Get my API key and account details
    question: Which organization account is my current API key signed in to?
  phrasing_ops: 1
  slug: algebras-ai-inc-authentication-api
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Common API from Algebras AI Inc. — 1 operation(s) for common.
  name: Algebras AI Inc. Common API
  phrasing_intents:
  - id: getHealth
    intent: Check the API's health status
    question: Is the Algebras API up and responding?
  phrasing_ops: 1
  slug: algebras-ai-inc-common-api
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  description: The Glossaries API from Algebras AI Inc. — 7 operation(s) for glossaries.
  name: Algebras AI Inc. Glossaries API
  phrasing_intents:
  - id: getTranslationGlossaries
    intent: List glossaries
    question: Which glossaries exist in my organization?
  - id: postTranslationGlossaries
    intent: Create a glossary
    question: How do I create a new glossary for my translation project?
  - id: getTranslationGlossariesById
    intent: Get a glossary and its terms
    question: What terms and definitions are in a specific glossary?
  - id: putTranslationGlossariesById
    intent: Rename or relabel a glossary
    question: Can I rename an existing glossary?
  - id: deleteTranslationGlossariesById
    intent: Delete a glossary
    question: How do I delete a glossary and all its terms?
  - id: getTranslationGlossariesByIdTerms
    intent: List a glossary's terms
    question: Which terms are in a glossary?
  - id: postTranslationGlossariesByIdTerms
    intent: Add a term with definitions
    question: How do I add a single term with definitions in several languages?
  - id: postTranslationGlossariesByIdTermsBulk
    intent: Bulk add glossary terms
    question: Can I import many terms into a glossary at once?
  phrasing_ops: 13
  slug: algebras-ai-inc-glossaries-api
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  description: The Languages API from Algebras AI Inc. — 2 operation(s) for languages.
  name: Algebras AI Inc. Languages API
  phrasing_intents:
  - id: getTranslationLanguages
    intent: List languages supported for translation
    question: Which languages can I translate text into?
  - id: postTranslationLanguagesDetect
    intent: Detect the language of text
    question: How do I find out which language a piece of text is in?
  phrasing_ops: 2
  slug: algebras-ai-inc-languages-api
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  description: The Localization API from Algebras AI Inc. — 3 operation(s) for localization.
  name: Algebras AI Inc. Localization API
  phrasing_intents:
  - id: postTranslationLocalizationTable
    intent: Localize a CSV into another language
    question: How do I translate a CSV into another language?
  - id: getTranslationLocalizationTable
    intent: List localization jobs
    question: What localization jobs has my organization run?
  - id: getTranslationLocalizationTableById
    intent: Get a localization job
    question: What is the status of a localization job?
  - id: getTranslationLocalizationTableByIdDownload
    intent: Get a download URL for a localization
    question: How do I download the localized CSV?
  phrasing_ops: 4
  slug: algebras-ai-inc-localization-api
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  description: The Realtime API from Algebras AI Inc. — 11 operation(s) for realtime.
  name: Algebras AI Inc. Realtime API
  phrasing_intents:
  - id: getTranslationLive
    intent: List realtime translation stream sessions
    question: Which realtime translation sessions exist in my organization?
  - id: postTranslationLive
    intent: Create a realtime translation stream session
    question: How do I start a live translation stream for a speaker room?
  - id: getTranslationLiveByStreamId
    intent: Get a realtime translation stream session
    question: What are the details of one live translation stream?
  - id: postTranslationLiveByStreamIdStop
    intent: Stop a realtime speaker room
    question: How do I close a live translation speaker room and its listeners?
  - id: getTranslationLiveByStreamIdStats
    intent: Stream speaker and listener status for a translation room
    question: Can I see how many listeners are in a live translation room?
  - id: postTranslationLiveByStreamIdStart
    intent: Start a realtime speaker room
    question: How do I publish audio into a live translation speaker room?
  - id: getTranslationLiveByStreamIdRtmpIngress
    intent: Get RTMP ingress credentials for a translation room
    question: What RTMP stream key do I need to send audio into a live translation room?
  - id: postTranslationLiveByStreamIdRtmpIngress
    intent: Create RTMP ingress for a translation room
    question: How do I get a new RTMP stream key for a live translation speaker room?
  phrasing_ops: 14
  slug: algebras-ai-inc-realtime-api
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  description: The Storage API from Algebras AI Inc. — 1 operation(s) for storage.
  name: Algebras AI Inc. Storage API
  phrasing_intents:
  - id: postStorageUploadUrl
    intent: Get a signed URL to upload a video
    question: How do I upload a video file to storage with a signed URL?
  phrasing_ops: 1
  slug: algebras-ai-inc-storage-api
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  description: The Translation API from Algebras AI Inc. — 6 operation(s) for translation.
  name: Algebras AI Inc. Translation API
  phrasing_intents:
  - id: postTranslationTranslateBatch
    intent: Translate many texts in one batch
    question: How do I translate a list of texts into another language in one request?
  - id: postTranslationTranslate
    intent: Translate text or a CSV file
    question: How do I translate a single text string into another language?
  - id: postTranslationFluencyBatch
    intent: Evaluate fluency of many translation pairs
    question: Can I check the fluency of up to 20 translated sentences in one call?
  - id: postTranslationFluency
    intent: Evaluate one translation's fluency
    question: Is this one translated sentence fluent in the target language?
  - id: postTranslationAgenticTranslate
    intent: Start an async agentic translation
    question: How do I start a translation that runs in the background and notifies me when done?
  - id: getTranslationAgenticTranslateById
    intent: Get an agentic translation task's status
    question: Has my background agentic translation finished yet?
  phrasing_ops: 6
  slug: algebras-ai-inc-translation-api
- baseURL: https://platform.algebras.ai/api/v1
  baseurl_source: declared
  description: The Video API from Algebras AI Inc. — 2 operation(s) for video.
  name: Algebras AI Inc. Video API
  phrasing_intents:
  - id: postVideoTranslate
    intent: Translate an uploaded video into another language
    question: How do I translate an uploaded video into Spanish?
  - id: postVideoStatusUpdate
    intent: Mark an uploaded video as uploaded or failed
    question: How do I mark a video as uploaded after it was uploaded to storage?
  phrasing_ops: 2
  slug: algebras-ai-inc-video-api
artifact_total: 26
collections:
- collection_type: open
  name: Algebras Authentication API
  slug: open-algebras-ai-inc-authentication-api
- collection_type: open
  name: Algebras Authentication Common API
  slug: open-algebras-ai-inc-common-api
- collection_type: open
  name: Algebras Authentication Glossaries API
  slug: open-algebras-ai-inc-glossaries-api
- collection_type: open
  name: Algebras Authentication Languages API
  slug: open-algebras-ai-inc-languages-api
- collection_type: open
  name: Algebras Authentication Localization API
  slug: open-algebras-ai-inc-localization-api
- collection_type: open
  name: Algebras Authentication Realtime API
  slug: open-algebras-ai-inc-realtime-api
- collection_type: open
  name: Algebras Authentication Storage API
  slug: open-algebras-ai-inc-storage-api
- collection_type: open
  name: Algebras Authentication Translation API
  slug: open-algebras-ai-inc-translation-api
- collection_type: open
  name: Algebras Authentication Video API
  slug: open-algebras-ai-inc-video-api
common:
- group: commercial
  href: https://artifacts.apis.io/algebras-ai-inc/plans/algebras-ai-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/algebras-ai-inc-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/algebras-ai-inc/overlays/algebras-ai-inc-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/algebras-ai-inc-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.algebras.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.algebras.ai
- group: docs
  title: ''
  type: APIReference
  url: https://platform.algebras.ai/api/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.algebras.ai/general/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://algebras.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/algebras-ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@algebras.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://algebras.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.algebras.ai/signup
- group: start
  title: ''
  type: Login
  url: https://platform.algebras.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algebras.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.algebras.ai
- group: auth
  href: https://artifacts.apis.io/algebras-ai-inc/authentication/algebras-ai-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algebras-ai-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/algebras-ai-inc/conventions/algebras-ai-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/algebras-ai-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/algebras-ai-inc/errors/algebras-ai-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algebras-ai-inc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algebras-ai-inc/lifecycle/algebras-ai-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/algebras-ai-inc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/algebras-ai-inc/data-model/algebras-ai-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algebras-ai-inc-data-model.yml
- group: design
  href: https://artifacts.apis.io/algebras-ai-inc/conformance/algebras-ai-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algebras-ai-inc-conformance.yml
- group: build
  href: https://artifacts.apis.io/algebras-ai-inc/packages/algebras-ai-inc-packages.yml
  title: ''
  type: Packages
  url: packages/algebras-ai-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/algebras-ai-inc/packages/algebras-ai-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/algebras-ai-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/algebras-ai-inc/cli/algebras-ai-inc-cli.yml
  title: ''
  type: CLI
  url: cli/algebras-ai-inc-cli.yml
- group: agent
  href: https://artifacts.apis.io/algebras-ai-inc/mcp/algebras-ai-inc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algebras-ai-inc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/algebras-ai-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/algebras-ai-inc/llms/algebras-ai-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algebras-ai-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/algebras-ai-inc/agentic-access/algebras-ai-inc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/algebras-ai-inc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/algebras-ai-inc/security/algebras-ai-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algebras-ai-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algebras.ai
- group: other
  href: https://artifacts.apis.io/algebras-ai-inc/privacy/algebras-ai-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algebras-ai-inc-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/algebras-ai/algebras-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/algebras-ai/algebras-agent
created: '2026-07-17'
description: Algebras AI is an AI-powered localization platform that translates UI, video, and audio content into 300+ languages with agentic translation, glossary-aware quality, and voice/video dubbing with lip-sync. The Algebras API (OpenAPI 3.0, API-key auth via the X-Api-Key header) exposes text, batch, and agentic translation, translation fluency evaluation, glossaries and terms, localization tables, language detection, video translation, storage upload URLs, and real-time streaming rooms with RTMP ingress/egress. First-party tooling includes a Python CLI, a Unity SDK, a Next.js integration, a locale-checker GitHub Action, a hosted MCP server, and a published agent skill. Algebras AI was surfaced as a 500 Global portfolio company.
finops:
- has_sources: true
  method: derived
  name: Algebras AI Finops
  primary_unit: words
  service_category: ''
  slug: algebras-ai-inc-finops
  template: false
image: https://algebras.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at platform.algebras.ai over HTTP; 8 tools listed.
  name: Algebras AI MCP Server
  slug: algebras
modified: '2026-07-17'
name: Algebras AI
nav: Providers
network: true
overview: 'Algebras AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Inc. Authentication API, Inc. Common API, Inc. Glossaries API, and 6 more. Tagged areas include Company, Translation, Localization, Internationalization, and Artificial Intelligence.


  The Algebras AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Algebras AI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Algebras AI Plans Pricing
  plan_count: 10
  slug: algebras-ai-inc-plans-pricing
- name: Algebras AI Price Estimates
  plan_count: 0
  slug: algebras-ai-inc-price-estimates
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Algebras AI API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 7
  slug: algebras-ai-inc-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.18
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/algebras-ai-inc/algebras-ai-inc-2026-07-25T195603.png
security:
- kind: authentication
  name: Algebras AI Authentication
  slug: algebras-ai-inc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Algebras AI Domain Security
  slug: algebras-ai-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: algebras-ai-inc
tags:
- Company
- Translation
- Localization
- Internationalization
- Artificial Intelligence
- Machine Translation
- Voice
- Video
- Developer Tools
website: https://algebras.ai
---
