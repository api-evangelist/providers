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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Brave Agentic Access
  operation_count: 9
  slug: brave-browser-agentic-access
  summary_line: 9 operations
api_count: 1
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
- baseURL: https://api.search.brave.com/res/v1
  baseurl_source: declared
  description: The Spell Check API from Brave — 1 operation(s) for spell check.
  name: Brave Spell Check API
  phrasing_intents:
  - id: spellcheck
    intent: Spell-check a search query
    question: How do I catch a misspelled search term before I send it?
  phrasing_ops: 1
  slug: brave-browser-spell-check-api
artifact_total: 44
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
- group: other
  href: https://artifacts.apis.io/brave-browser/capabilities/brave-browser-capability-edges.yml
  title: ''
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
  title: ''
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
  type: LinkedIn
  url: https://www.linkedin.com/company/brave-software-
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
layout: provider
modified: '2026-07-25'
name: Brave
nav: Providers
network: true
overview: 'Brave publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Images API, Local API, and News API. Tagged areas include Browser, Search, Privacy, Chromium, and Web3.


  The Brave catalog on APIs.io includes 1 Spectral governance ruleset.


  Brave''s developer surface includes pricing, authentication, documentation, GitHub presence, engineering blog, and 16 more developer resources.'
plans:
- name: Brave Plans Pricing
  plan_count: 1
  slug: brave-browser-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Brave Rate Limits
  slug: brave-browser-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Brave API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: brave-browser-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: base
      contribution: -1.06
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 35.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.5
    catalog_earned_first_party: 8.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 52.8
    developer_ergonomics: 23.8
    discoverability: 66.1
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 25.0
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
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
