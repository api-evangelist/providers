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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Giphy Agentic Access
  operation_count: 23
  slug: giphy-agentic-access
  summary_line: 23 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: Pingback and action register endpoints for measuring user engagement.
  name: Giphy Analytics API
  phrasing_intents:
  - id: registerSearchAction
    intent: Record a user action on a search result
    question: How do I track a user clicking on a GIF in search results?
  phrasing_ops: 1
  slug: giphy-analytics-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: Programmatic creation of animated text/word GIFs.
  name: Giphy Animate API
  phrasing_intents:
  - id: animateText
    intent: Generate an animated text GIF
    question: Can I turn a phrase into an animated GIF?
  phrasing_ops: 1
  slug: giphy-animate-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: Top-level categories and subcategories used to organize GIFs.
  name: Giphy Categories API
  phrasing_intents:
  - id: listGifCategories
    intent: List GIF categories
    question: What categories of GIFs are available to search?
  phrasing_ops: 1
  slug: giphy-categories-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: Channel discovery and metadata.
  name: Giphy Channels API
  phrasing_intents:
  - id: searchChannels
    intent: Search GIPHY Channels
    question: How do I find GIPHY Channels about a topic?
  phrasing_ops: 1
  slug: giphy-channels-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: GIFs with sound. Access is gated; contact clips@giphy.com.
  name: Giphy Clips API
  phrasing_intents:
  - id: searchClips
    intent: Search Clips with sound
    question: How do I find sound clips of a given search term?
  - id: getTrendingClips
    intent: Get trending sound clips
    question: What sound clips are trending today?
  phrasing_ops: 2
  slug: giphy-clips-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: GIPHY's animated emoji library and per-emoji variations.
  name: Giphy Emoji API
  phrasing_intents:
  - id: listEmoji
    intent: Browse animated emoji
    question: What animated emoji are available to use in my app?
  - id: getEmojiVariations
    intent: Get variations of an animated emoji
    question: How do I get every variation of one animated emoji?
  phrasing_ops: 2
  slug: giphy-emoji-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: Search, trending, translate, random, and lookup endpoints for animated GIFs.
  name: Giphy GIFs API
  phrasing_intents:
  - id: searchGifs
    intent: Search the GIF library
    question: How do I find a GIF for a given keyword?
  - id: getTrendingGifs
    intent: Get the trending GIFs
    question: What's trending on GIPHY right now?
  - id: translateGif
    intent: Turn a phrase into a GIF
    question: Can I convert a phrase into a single relevant GIF?
  - id: getRandomGif
    intent: Get a random GIF
    question: Can I get a random GIF to surprise someone?
  - id: getGifById
    intent: Get one GIF's metadata
    question: How do I look up the metadata for a single GIF?
  - id: getGifsById
    intent: Get metadata for several GIFs
    question: Can I fetch metadata for up to 100 GIFs in one call?
  phrasing_ops: 6
  slug: giphy-gifs-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: Tag autocompletion, related search terms, and trending search queries.
  name: Giphy Search Discovery API
  phrasing_intents:
  - id: autocompleteSearchTags
    intent: Suggest tags for a partial search
    question: What tags come up when I type part of a search term?
  - id: getRelatedSearchTerms
    intent: Find related search terms for a word
    question: What other searches are related to a given term?
  - id: getTrendingSearches
    intent: List trending search terms
    question: What are the most popular search terms right now?
  phrasing_ops: 3
  slug: giphy-search-discovery-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: The same surface as GIFs but scoped to transparent-background stickers.
  name: Giphy Stickers API
  phrasing_intents:
  - id: searchStickers
    intent: Search sticker animations
    question: How do I find sticker animations of a word or phrase?
  - id: getTrendingStickers
    intent: Get trending stickers
    question: What stickers are trending right now?
  - id: translateSticker
    intent: Turn a phrase into a sticker
    question: How do I turn a phrase into a single sticker?
  - id: getRandomSticker
    intent: Get a random sticker
    question: Can I get a random sticker?
  phrasing_ops: 4
  slug: giphy-stickers-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: Programmatic upload of GIFs and video assets.
  name: Giphy Upload API
  phrasing_intents:
  - id: uploadGif
    intent: Upload a GIF or video to GIPHY
    question: How do I upload a GIF so it shows up in GIPHY?
  phrasing_ops: 1
  slug: giphy-upload-api
- baseURL: https://api.giphy.com
  baseurl_source: declared
  description: Identifier generation and other helpers.
  name: Giphy Utilities API
  phrasing_intents:
  - id: createRandomId
    intent: Generate a privacy-preserving session ID
    question: How do I get a unique ID to track a user's session without storing their data?
  phrasing_ops: 1
  slug: giphy-utilities-api
artifact_total: 95
collections:
- collection_type: postman
  name: GIPHY Analytics API
  slug: postman-giphy-analytics-api
- collection_type: postman
  name: GIPHY Analytics Animate API
  slug: postman-giphy-animate-api
- collection_type: postman
  name: GIPHY Analytics Categories API
  slug: postman-giphy-categories-api
- collection_type: postman
  name: GIPHY Analytics Channels API
  slug: postman-giphy-channels-api
- collection_type: postman
  name: GIPHY Analytics Clips API
  slug: postman-giphy-clips-api
- collection_type: postman
  name: GIPHY Analytics Emoji API
  slug: postman-giphy-emoji-api
- collection_type: postman
  name: GIPHY Analytics GIFs API
  slug: postman-giphy-gifs-api
- collection_type: postman
  name: GIPHY Analytics Search Discovery API
  slug: postman-giphy-search-discovery-api
- collection_type: postman
  name: GIPHY Analytics Stickers API
  slug: postman-giphy-stickers-api
- collection_type: postman
  name: GIPHY Analytics Upload API
  slug: postman-giphy-upload-api
- collection_type: postman
  name: GIPHY Analytics Utilities API
  slug: postman-giphy-utilities-api
- collection_type: open
  name: GIPHY Analytics API
  slug: open-giphy-analytics-api
- collection_type: open
  name: GIPHY Analytics Animate API
  slug: open-giphy-animate-api
- collection_type: open
  name: GIPHY Analytics Categories API
  slug: open-giphy-categories-api
- collection_type: open
  name: GIPHY Analytics Channels API
  slug: open-giphy-channels-api
- collection_type: open
  name: GIPHY Analytics Clips API
  slug: open-giphy-clips-api
- collection_type: open
  name: GIPHY Analytics Emoji API
  slug: open-giphy-emoji-api
- collection_type: open
  name: GIPHY Analytics GIFs API
  slug: open-giphy-gifs-api
- collection_type: open
  name: GIPHY Analytics Search Discovery API
  slug: open-giphy-search-discovery-api
- collection_type: open
  name: GIPHY Analytics Stickers API
  slug: open-giphy-stickers-api
- collection_type: open
  name: GIPHY Analytics Upload API
  slug: open-giphy-upload-api
- collection_type: open
  name: GIPHY Analytics Utilities API
  slug: open-giphy-utilities-api
- collection_type: open
  name: GIPHY API
  slug: open-giphy
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.giphy.com/terms
- group: design
  href: https://artifacts.apis.io/giphy/rules/giphy-rules.yml
  title: ''
  type: Spectral
  url: rules/giphy-rules.yml
- group: design
  href: https://artifacts.apis.io/giphy/rules/giphy-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/giphy-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/giphy/data-model/giphy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/giphy-data-model.yml
- group: design
  href: https://artifacts.apis.io/giphy/conventions/giphy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/giphy-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://giphy.com/explore/compliance
- group: auth
  href: https://artifacts.apis.io/giphy/security/giphy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/giphy-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/giphy/errors/giphy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/giphy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/giphy/conformance/giphy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/giphy-conformance.yml
- group: other
  href: https://artifacts.apis.io/giphy/overlays/giphy-analytics-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/giphy-analytics-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/giphy/llms/giphy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giphy-llms.txt
- group: agent
  href: https://artifacts.apis.io/giphy/well-known/giphy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/giphy-well-known.yml
- group: other
  href: https://artifacts.apis.io/giphy/hosts/giphy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giphy-hosts.yml
- group: build
  href: https://artifacts.apis.io/giphy/integrations/giphy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/giphy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/giphy/vendors/giphy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giphy-vendors.yml
- group: build
  href: https://artifacts.apis.io/giphy/packages/giphy-packages.yml
  title: ''
  type: Packages
  url: packages/giphy-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.giphy.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.giphy.com/docs/api/#quick-start-guide
- group: other
  href: https://artifacts.apis.io/giphy/capabilities/giphy-capability-edges.yml
  title: Giphy Business Capability Map
  type: CapabilityMap
  url: capabilities/giphy-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/giphy/finops/giphy-finops.yml
  title: ''
  type: FinOps
  url: finops/giphy-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Giphy/GiphyAPI/issues
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/giphy/overview
- group: agent
  href: https://artifacts.apis.io/giphy/agentic-access/giphy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/giphy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/giphy/security/giphy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/giphy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/giphy/security/giphy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/giphy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/giphy/security/giphy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giphy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/giphy/authentication/giphy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/giphy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://giphy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.giphy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.giphy.com/docs/
- group: start
  title: ''
  type: Console
  url: https://developers.giphy.com/dashboard/
- group: start
  title: ''
  type: Signup
  url: https://giphy.com/join
- group: start
  title: ''
  type: Login
  url: https://giphy.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.giphy.com/hc/en-us/articles/360032872931-GIPHY-Privacy-Policy
- group: operate
  title: ''
  type: Support
  url: https://support.giphy.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Giphy
- group: build
  title: Historical API Reference (archived)
  type: GitHubRepository
  url: https://github.com/Giphy/GiphyAPI
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@giphy
- group: other
  title: ''
  type: X
  url: https://x.com/giphy
- group: build
  title: GIPHY Bandwidth Saver (reference implementation)
  type: Tools
  url: https://github.com/Giphy/giphy-bandwidth-saver
- group: build
  title: Cloudflare CDN Config Reference
  type: Tools
  url: https://github.com/Giphy/cloudflare-cdn-config-ref-implementation
- group: build
  title: Fastly Compute Reference
  type: Tools
  url: https://github.com/Giphy/fastly-compute-ref-implementation
- group: design
  href: https://artifacts.apis.io/giphy/rules/giphy-rules.yml
  title: ''
  type: SpectralRules
  url: rules/giphy-rules.yml
- group: design
  href: https://artifacts.apis.io/giphy/vocabulary/giphy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/giphy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/giphy/json-ld/giphy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/giphy-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/giphy/plans/giphy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giphy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/giphy/rate-limits/giphy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/giphy-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/giphy/finops/giphy-finops.yml
  title: FinOps Cost Tracking Profile
  type: Resources
  url: finops/giphy-finops.yml
- group: other
  href: https://artifacts.apis.io/giphy/privacy/giphy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/giphy-privacy-policy.yml
coverage:
  checked: '2026-12-09'
  detail: API documentation is served as HTML pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://api.giphy.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: GIPHY is the world's largest library of GIFs, stickers, animated emoji, and Clips (GIFs with sound), with a developer API used by messaging apps, social platforms, productivity tools, ads, and creator products. GIPHY is owned by Meta. Authentication is via API key (Beta or Production tier) and all surfaces share the same envelope (data + meta + pagination) with rich, multi-rendition media payloads.
examples:
- key_count: 2
  name: Giphy Autocomplete Search Tags Example
  slug: giphy-autocomplete-search-tags-example
- key_count: 2
  name: Giphy Get Gif By Id Example
  slug: giphy-get-gif-by-id-example
- key_count: 2
  name: Giphy Get Random Gif Example
  slug: giphy-get-random-gif-example
- key_count: 2
  name: Giphy Get Related Search Terms Example
  slug: giphy-get-related-search-terms-example
- key_count: 2
  name: Giphy Get Trending Gifs Example
  slug: giphy-get-trending-gifs-example
- key_count: 2
  name: Giphy Get Trending Searches Example
  slug: giphy-get-trending-searches-example
- key_count: 2
  name: Giphy List Emoji Example
  slug: giphy-list-emoji-example
- key_count: 2
  name: Giphy List Gif Categories Example
  slug: giphy-list-gif-categories-example
- key_count: 2
  name: Giphy Register Search Action Example
  slug: giphy-register-search-action-example
- key_count: 2
  name: Giphy Search Clips Example
  slug: giphy-search-clips-example
- key_count: 2
  name: Giphy Search Gifs Example
  slug: giphy-search-gifs-example
- key_count: 2
  name: Giphy Search Stickers Example
  slug: giphy-search-stickers-example
- key_count: 2
  name: Giphy Translate Gif Example
  slug: giphy-translate-gif-example
- key_count: 2
  name: Giphy Upload Gif Example
  slug: giphy-upload-gif-example
features:
- description: Query millions of GIFs/stickers/emoji or fetch curated trending content.
  name: Search & Trending
- description: Convert any phrase to a single contextually relevant GIF or sticker.
  name: Translate
- description: Surface a random GIF or sticker, optionally tag-filtered.
  name: Random
- description: Programmatically generate animated text GIFs.
  name: Animate
- description: Short-form videos with sound, gated behind approval.
  name: Clips
- description: Every result includes 20+ pre-encoded renditions (GIF, MP4, WebP) for any surface.
  name: Multi-Rendition Assets
- description: Per-result onload/onclick/onsent URLs power view/click/share telemetry.
  name: Analytics Pingbacks
- description: Upload GIFs or videos to GIPHY (up to 100 MB) via upload.giphy.com.
  name: Programmatic Upload
- description: Native iOS, Android, React Native, Flutter, and Web SDKs ship UI-ready pickers.
  name: First-Party SDKs
finops:
- has_sources: false
  method: generated
  name: Giphy Finops
  primary_unit: ''
  service_category: ''
  slug: giphy-finops
  template: true
image: https://giphy.com/static/img/giphy-be-animated-logo.gif
integrations:
- description: GIPHY is the GIF search backbone across Meta surfaces.
  name: Meta (Facebook, Instagram, Messenger, WhatsApp)
- description: GIPHY powers in-chat GIF reactions across major chat platforms.
  name: Slack, Discord, Microsoft Teams
- description: Native and third-party stickers via the SDKs.
  name: iMessage / Telegram / Signal
- description: GIF picker integration.
  name: Twitter / X
- description: Stickers and clips in creative-tool integrations.
  name: Adobe Express / Canva / Mobile Editors
json_schemas:
- name: GIPHY Analytics Pingbacks
  property_count: 3
  slug: giphy-analytics
- name: GIPHY Category
  property_count: 4
  slug: giphy-category
- name: GIPHY Channel
  property_count: 14
  slug: giphy-channel
- name: GIPHY Clip
  property_count: 1
  slug: giphy-clip
- name: GIPHY GIF
  property_count: 24
  slug: giphy-gif
- name: GIPHY Images
  property_count: 0
  slug: giphy-images
- name: GIPHY Meta
  property_count: 3
  slug: giphy-meta
- name: GIPHY Pagination
  property_count: 3
  slug: giphy-pagination
- name: GIPHY User
  property_count: 10
  slug: giphy-user
json_structures:
- name: Giphy Channel Structure
  property_count: 13
  slug: giphy-channel-structure
- name: Giphy Clip Structure
  property_count: 1
  slug: giphy-clip-structure
- name: Giphy Gif Structure
  property_count: 22
  slug: giphy-gif-structure
- name: Giphy Images Structure
  property_count: 0
  slug: giphy-images-structure
jsonld:
- class_count: 17
  name: Giphy Context
  property_count: 20
  slug: giphy-context
layout: provider
modified: '2026-05-30'
name: Giphy
nav: Providers
network: true
overview: 'Giphy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Analytics API, Animate API, Categories API, and 8 more. Tagged areas include Photography, Media, GIFs, Stickers, and Emoji.


  The Giphy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Giphy''s developer surface includes getting-started guide, authentication, documentation, developer console, signup flow, support, engineering blog, and 42 more developer resources.'
plans:
- name: Giphy Plans Pricing
  plan_count: 3
  slug: giphy-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Giphy Rate Limits
  slug: giphy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Giphy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: giphy-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Giphy API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: giphy-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.77
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.0
    catalog_earned_first_party: 8.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 73.5
    developer_ergonomics: 80.2
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/giphy/giphy-2026-06-20T181827.png
security:
- kind: authentication
  name: Giphy Authentication
  slug: giphy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Giphy Domain Security
  slug: giphy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Giphy Vulnerability Disclosure
  slug: giphy-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Giphy Trust Center
  slug: giphy-trust-center
  summary_line: GDPR
slug: giphy
solutions:
- description: Free, rate-limited API access for development.
  name: Beta Key
- description: Reviewed access with higher throughput, custom pricing.
  name: Production Key
- description: Gated access to GIFs-with-sound endpoints.
  name: Clips Access
tags:
- Photography
- Media
- GIFs
- Stickers
- Emoji
- Video
- Messaging
- Social
- Meta
use_cases:
- description: Drop-in GIF/sticker picker for chat apps using the GIPHY SDKs.
  name: Messaging GIF Picker
- description: Animated stickers and emoji for stories and posts.
  name: Story / Post Stickers
- description: Trending and search-driven discovery for GIF-led products.
  name: Content Discovery
- description: Branded stickers and channels for marketing campaigns.
  name: Brand & Ad Creative
- description: Clips and stickers embedded in mobile video editors.
  name: Video Editor Integrations
- description: Reactions, lightweight expressions in productivity software.
  name: Productivity / Reactions
website: https://giphy.com/
---
