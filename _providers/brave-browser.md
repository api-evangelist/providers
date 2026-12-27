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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Brave Agentic Access
  operation_count: 9
  slug: brave-browser-agentic-access
  summary_line: 9 operations
api_count: 2
apis:
- description: Privacy-first Chromium-based browser for Windows, macOS, Linux, Android, and iOS, with built-in tracker and ad blocking (Brave Shields), HTTPS upgrades, Global Privacy Control, and a Tor-enabled priva
  name: Brave Browser
  slug: browser
- description: Independent privacy-respecting web search engine backed by Brave's own index. Surfaces the consumer product at search.brave.com and powers the Brave Search API.
  name: Brave Search
  slug: search
- description: REST endpoint for general web search results with country, language, safe-search, and freshness filtering. Authenticated via X-Subscription-Token header.
  name: Brave Search API - Web Search
  slug: search-api-web
- description: Image search endpoint returning images with metadata, thumbnails, and SafeSearch filtering.
  name: Brave Search API - Image Search
  slug: search-api-images
- description: Video search endpoint returning videos with thumbnails, duration, and source metadata.
  name: Brave Search API - Video Search
  slug: search-api-videos
- description: Real-time news search endpoint returning articles from trusted sources with freshness filtering.
  name: Brave Search API - News Search
  slug: search-api-news
- description: Autosuggest endpoint that returns query completions for a partial input.
  name: Brave Search API - Suggest
  slug: search-api-suggest
- description: Spelling correction endpoint for refining noisy or misspelled user queries.
  name: Brave Search API - Spellcheck
  slug: search-api-spellcheck
- description: AI summarizer endpoint that condenses search results into a generated summary for use in agentic and AI-grounded applications.
  name: Brave Search API - Summarizer
  slug: search-api-summarizer
- description: Local search endpoint returning point-of-interest details given IDs surfaced by web search results.
  name: Brave Search API - Local POIs
  slug: search-api-local-pois
- description: AI-generated descriptions for local points of interest, complementing the Local POIs endpoint.
  name: Brave Search API - Local Descriptions
  slug: search-api-local-descriptions
- description: Model Context Protocol server wrapping the Brave Search API so AI agents can ground answers in real-time web results.
  name: Brave Search MCP Server
  slug: search-mcp
- description: In-browser AI assistant offering chat, summarization, translation, and content generation grounded in the page or tab the user is viewing. Surfaced inside the browser; not a public REST API.
  name: Brave Leo AI
  provenance: unpublished
  slug: leo
- description: End-to-end encrypted video conferencing product, available free with premium tier for larger meetings.
  name: Brave Talk
  slug: talk
- description: Opt-in attention rewards program paying users in Basic Attention Token (BAT) for viewing privacy-preserving ads, and enabling tipping of verified creators.
  name: Brave Rewards
  slug: rewards
- description: Privacy-respecting advertising platform for advertisers that targets anonymized cohorts inside the Brave browser and on Brave Search.
  name: Brave Ads
  slug: ads
- description: Native multi-chain crypto wallet built into the Brave browser. Supports EVM and Solana networks; integrates with WalletConnect and dApps.
  name: Brave Wallet
  slug: wallet
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The Images API from Brave — 1 operation(s) for images.
  name: Brave Images API
  phrasing_intents:
  - id: imageSearch
    intent: Search images
    question: How do I search images with Brave Search?
  phrasing_ops: 1
  slug: brave-browser-images-api
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The Local API from Brave — 2 operation(s) for local.
  name: Brave Local API
  phrasing_intents:
  - id: localPois
    intent: Look up local points of interest
    question: How do I get the details of a local business by its ID?
  - id: localDescriptions
    intent: Get AI descriptions for local POIs
    question: Can I get an AI-written description for a local business?
  phrasing_ops: 2
  slug: brave-browser-local-api
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The News API from Brave — 1 operation(s) for news.
  name: Brave News API
  phrasing_intents:
  - id: newsSearch
    intent: Search news articles
    question: How do I find the latest news articles about a topic?
  phrasing_ops: 1
  slug: brave-browser-news-api
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The Suggest API from Brave — 1 operation(s) for suggest.
  name: Brave Suggest API
  phrasing_intents:
  - id: suggestSearch
    intent: Get search suggestions
    question: What are the top search suggestions for a keyword?
  phrasing_ops: 1
  slug: brave-browser-suggest-api
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The Summarizer API from Brave — 1 operation(s) for summarizer.
  name: Brave Summarizer API
  phrasing_intents:
  - id: summarizer
    intent: Get a summary for a search result
    question: Can I get an AI summary of a web search result?
  phrasing_ops: 1
  slug: brave-browser-summarizer-api
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The Videos API from Brave — 1 operation(s) for videos.
  name: Brave Videos API
  phrasing_intents:
  - id: videoSearch
    intent: Search the video index
    question: How do I search videos with Brave Search?
  phrasing_ops: 1
  slug: brave-browser-videos-api
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The Web API from Brave — 1 operation(s) for web.
  name: Brave Web API
  phrasing_intents:
  - id: webSearch
    intent: Search the web index
    question: How do I search the web with Brave Search?
  phrasing_ops: 1
  slug: brave-browser-web-api
- description: Privacy-preserving news feed integrated into the browser's new tab page, sourced from a curated set of publisher feeds.
  name: Brave News
  slug: news
- description: API for managing and reporting on Brave Ads campaigns. Enables advertisers to retrieve campaign details and performance data for privacy-preserving native browser ads and search ads. Supports customiz
  name: Brave Ads API
  slug: brave-ads-api
- baseURL: https://api.search.brave.com/res
  baseurl_source: declared
  description: The Admin Keys API from Brave, for admin keys.
  name: Brave Admin Keys API
  slug: brave-browser-admin-keys-api
- baseURL: https://api.search.brave.com/res
  baseurl_source: declared
  description: The Api Keys API from Brave, for api keys.
  name: Brave Api Keys API
  slug: brave-browser-api-keys-api
- baseURL: https://api.search.brave.com/res
  baseurl_source: declared
  description: The Llm API from Brave, for llm.
  name: Brave Llm API
  slug: brave-browser-llm-api
- baseURL: https://api.search.brave.com/res
  baseurl_source: declared
  description: The Me API from Brave, for me.
  name: Brave Me API
  slug: brave-browser-me-api
- baseURL: https://api.search.brave.com/res
  baseurl_source: declared
  description: The Usage API from Brave, for usage.
  name: Brave Usage API
  slug: brave-browser-usage-api
- baseURL: https://api.search.brave.com/res
  baseurl_source: declared
  description: The Chat Completions API from Brave — 1 operation(s) for chat completions.
  name: Brave Chat Completions API
  slug: brave-browser-chat-completions-api
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The Spell Check API from Brave — 2 operation(s) for spell check.
  name: Brave Spell Check API
  phrasing_intents:
  - id: spellcheck
    intent: Spell-check a search query
    question: How do I catch a misspelled search term before I send it?
  phrasing_ops: 1
  slug: brave-browser-spell-check-api
artifact_total: 71
collections:
- collection_type: open
  name: Brave Search Images API
  slug: open-brave-browser-images-api
- collection_type: open
  name: Brave Search Images Local API
  slug: open-brave-browser-local-api
- collection_type: open
  name: Brave Search Images News API
  slug: open-brave-browser-news-api
- collection_type: open
  name: Brave Search Images Spellcheck API
  slug: open-brave-browser-spellcheck-api
- collection_type: open
  name: Brave Search Images Suggest API
  slug: open-brave-browser-suggest-api
- collection_type: open
  name: Brave Search Images Summarizer API
  slug: open-brave-browser-summarizer-api
- collection_type: open
  name: Brave Search Images Videos API
  slug: open-brave-browser-videos-api
- collection_type: open
  name: Brave Search Images Web API
  slug: open-brave-browser-web-api
- collection_type: open
  name: Brave Search API
  slug: open-brave-browser
common:
- group: design
  href: https://artifacts.apis.io/brave-browser/rules/brave-browser-rules.yml
  title: ''
  type: Spectral
  url: rules/brave-browser-rules.yml
- group: design
  href: https://artifacts.apis.io/brave-browser/json-ld/brave-browser-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brave-browser-context.jsonld
- group: design
  href: https://artifacts.apis.io/brave-browser/vocabulary/brave-browser-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brave-browser-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/brave-browser/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/brave-browser/data-model/brave-browser-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brave-browser-data-model.yml
- group: build
  href: https://artifacts.apis.io/brave-browser/cli/brave-browser-cli.yml
  title: ''
  type: CLI
  url: cli/brave-browser-cli.yml
- group: design
  href: https://artifacts.apis.io/brave-browser/conventions/brave-browser-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brave-browser-conventions.yml
- group: design
  href: https://artifacts.apis.io/brave-browser/lifecycle/brave-browser-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brave-browser-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brave-browser/errors/brave-browser-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brave-browser-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brave-browser/conformance/brave-browser-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brave-browser-conformance.yml
- group: other
  href: https://artifacts.apis.io/brave-browser/overlays/brave-browser-images-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brave-browser-images-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/brave-browser/llms/brave-browser-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brave-browser-llms.txt
- group: auth
  href: https://artifacts.apis.io/brave-browser/well-known/brave-browser-store-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brave-browser-store-security.txt
- group: auth
  href: https://artifacts.apis.io/brave-browser/well-known/brave-browser-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brave-browser-security.txt
- group: auth
  href: https://artifacts.apis.io/brave-browser/well-known/brave-browser-search-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brave-browser-search-security.txt
- group: agent
  href: https://artifacts.apis.io/brave-browser/well-known/brave-browser-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brave-browser-well-known.yml
- group: other
  href: https://artifacts.apis.io/brave-browser/hosts/brave-browser-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brave-browser-hosts.yml
- group: build
  href: https://artifacts.apis.io/brave-browser/integrations/brave-browser-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/brave-browser-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brave-browser/vendors/brave-browser-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brave-browser-vendors.yml
- group: build
  href: https://artifacts.apis.io/brave-browser/packages/brave-browser-packages.yml
  title: ''
  type: SDKs
  url: packages/brave-browser-packages.yml
- group: build
  href: https://artifacts.apis.io/brave-browser/packages/brave-browser-packages.yml
  title: ''
  type: Packages
  url: packages/brave-browser-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api-dashboard.search.brave.com/documentation/resources/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://brave.com/glossary/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api-dashboard.search.brave.com/documentation/resources/privacy-notice
- group: start
  title: ''
  type: Login
  url: https://api-dashboard.search.brave.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://api-dashboard.search.brave.com/documentation/quickstart/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://api-dashboard.search.brave.com/documentation
- group: other
  href: https://artifacts.apis.io/brave-browser/capabilities/brave-browser-capability-edges.yml
  title: Brave Business Capability Map
  type: CapabilityMap
  url: capabilities/brave-browser-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://ads.brave.com/
- group: operate
  href: https://artifacts.apis.io/brave-browser/rate-limits/brave-browser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brave-browser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brave-browser/finops/brave-browser-finops.yml
  title: ''
  type: FinOps
  url: finops/brave-browser-finops.yml
- group: commercial
  href: https://artifacts.apis.io/brave-browser/plans/brave-browser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brave-browser-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/brave/brave-browser/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/brave/brave-browser/releases
- group: commercial
  title: MPL-2.0
  type: License
  url: https://github.com/brave/brave-browser/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/brave-browser/agentic-access/brave-browser-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brave-browser-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brave-browser/security/brave-browser-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brave-browser-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brave-browser/security/brave-browser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brave-browser-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brave-browser/authentication/brave-browser-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brave-browser-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://brave.com/
- group: other
  title: ''
  type: Search
  url: https://search.brave.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-dashboard.search.brave.com/app/documentation
- group: build
  title: ''
  type: GitHub
  url: https://github.com/brave
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/brave
- group: company
  title: ''
  type: Blog
  url: https://brave.com/blog/index.xml
- group: docs
  title: ''
  type: Documentation
  url: https://api-dashboard.search.brave.com/app/documentation/web-search/get-started
- group: company
  title: ''
  type: Blog
  url: https://brave.com/blog/
created: '2026-05-23'
description: Brave Software builds a privacy-first Chromium-based browser, an independent search engine (Brave Search), an in-browser AI assistant (Leo), a video conferencing product (Brave Talk), an opt-in attention economy (Brave Rewards / Basic Attention Token), a wallet (Brave Wallet), and a privacy advertising platform (Brave Ads). Developer-facing APIs are concentrated in the Brave Search API (api.search.brave.com), which exposes web, news, image, video, suggest, spellcheck, summarizer, and local POI endpoints authenticated via X-Subscription-Token. Browser code is open source under MPL-2.0 on GitHub.
finops:
- has_sources: false
  method: generated
  name: Brave Finops
  primary_unit: ''
  service_category: API
  slug: brave-browser-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brave-browser.png
json_schemas:
- name: AdminKeyMe
  property_count: 7
  slug: brave-browser-admin-key-me
- name: AdminKeyPage
  property_count: 4
  slug: brave-browser-admin-key-page
- name: ApiKeyPage
  property_count: 4
  slug: brave-browser-api-key-page
- name: ImageSearchApiResponse
  property_count: 4
  slug: brave-browser-image-search-api-response
- name: LLMContextAPIResponse
  property_count: 2
  slug: brave-browser-llmcontext-apiresponse
- name: LLMContextParameters
  property_count: 17
  slug: brave-browser-llmcontext-parameters
- name: LocalDescriptionsSearchApiResponse
  property_count: 2
  slug: brave-browser-local-descriptions-search-api-response
- name: LocalPlaceSearchApiResponse
  property_count: 10
  slug: brave-browser-local-place-search-api-response
- name: LocalPoiSearchApiResponse
  property_count: 2
  slug: brave-browser-local-poi-search-api-response
- name: NewsSearchApiResponse
  property_count: 3
  slug: brave-browser-news-search-api-response
- name: NewsSearchParameters
  property_count: 14
  slug: brave-browser-news-search-parameters
- name: OpenAIChatRequest
  property_count: 19
  slug: brave-browser-open-aichat-request
- name: OpenAIChatResponse
  property_count: 7
  slug: brave-browser-open-aichat-response
- name: SpellCheckSearchApiResponse
  property_count: 3
  slug: brave-browser-spell-check-search-api-response
- name: SuggestSearchApiResponse
  property_count: 3
  slug: brave-browser-suggest-search-api-response
- name: UsagePage
  property_count: 7
  slug: brave-browser-usage-page
- name: VideoSearchApiResponse
  property_count: 4
  slug: brave-browser-video-search-api-response
- name: VideoSearchParameters
  property_count: 12
  slug: brave-browser-video-search-parameters
- name: WebSearchResponse
  property_count: 7
  slug: brave-browser-web-search-response
jsonld:
- class_count: 120
  name: Brave Browser Context
  property_count: 308
  slug: brave-browser-context
layout: provider
modified: '2026-07-25'
name: Brave
nav: Providers
network: true
overview: 'Brave publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Images API, Local API, and News API. Tagged areas include Browser, Search, Privacy, Chromium, and Web3.


  The Brave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Brave''s developer surface includes CLI, getting-started guide, API reference, pricing, authentication, documentation, GitHub presence, and 40 more developer resources.'
plans:
- name: Brave Plans Pricing
  plan_count: 1
  slug: brave-browser-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Brave Rate Limits
  slug: brave-browser-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Brave API Rules
  rule_count: 62
  severity_counts:
    error: 45
    hint: 0
    info: 8
    warn: 9
  slug: brave-browser-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: base
      contribution: -3.2
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.5
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 8.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 76.5
    developer_ergonomics: 59.9
    discoverability: 83.9
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 25.0
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.9
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brave-browser/brave-browser-2026-06-20T173637.png
security:
- kind: authentication
  name: Brave Authentication
  slug: brave-browser-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Brave Domain Security
  slug: brave-browser-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Brave Vulnerability Disclosure
  slug: brave-browser-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 1
skills:
- name: brave-browser-search-web
  slug: brave-browser-search-web
  url: https://artifacts.apis.io/brave-browser/skills/brave-browser-search-web.md
slug: brave-browser
tags:
- Browser
- Search
- Privacy
- Chromium
- Web3
- Artificial Intelligence
- Advertising
website: https://brave.com/
---
