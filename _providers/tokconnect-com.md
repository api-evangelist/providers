---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: TokConnect Agentic Access
  operation_count: 137
  slug: tokconnect-com-agentic-access
  summary_line: 137 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'TikTok''s library of top-performing ads: search by keyword, one ad''s detail (countries it ran in, CTR, likes, objective, landing page, video), analysis (TikTok''s per-second retention curve and the ad''s'
  name: TokConnect Ad Library API
  slug: tokconnect-com-ad-library-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: '[Shop Analytics] The top TikTok Shop categories by estimated revenue over the last 7 days of data: revenue, units, growth, revenue per shop, top-3 and top-10 shop share, split by video, LIVE and affil'
  name: TokConnect Category Trends API
  slug: tokconnect-com-category-trends-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: TikTok's own leaderboards.
  name: TokConnect Charts API
  slug: tokconnect-com-charts-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'TikTok Creative Center: top videos by market (US, JP, VN, TH, ID), public SEO inspiration lists, and Creative Partner agency leaderboards.'
  name: TokConnect Creative Center API
  slug: tokconnect-com-creative-center-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'One creator''s public account: profile (followers, likes, bio, Shop seller status; counts are rounded the way the app shows them, so use creator_search with the handle for exact numbers), posts, repost'
  name: TokConnect Creator API
  slug: tokconnect-com-creator-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: What a creator sells.
  name: TokConnect Creator Commerce API
  slug: tokconnect-com-creator-commerce-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'One creator playlist or saved collection (id from creator method=playlists or method=collections): detail or its videos.'
  name: TokConnect Creator Playlist API
  slug: tokconnect-com-creator-playlist-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Searches TikTok accounts by keyword (name, handle or niche), as TikTok's account search returns them now, with follower bounds, verified-only and sorting applied to the page.
  name: TokConnect Creator Search API
  slug: tokconnect-com-creator-search-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: '[Shop Analytics] Creators (affiliates) ranked by the sales they drove over a date range: revenue, units, followers, engagement, views, trend.'
  name: TokConnect Creator Top Selling API
  slug: tokconnect-com-creator-top-selling-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Finds what people search on TikTok (Creator Search Insights).
  name: TokConnect Demand Find Topics API
  slug: tokconnect-com-demand-find-topics-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Autocomplete and keyword ideas from TikTok and TikTok Shop.
  name: TokConnect Demand Keywords API
  slug: tokconnect-com-demand-keywords-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'Everything about one search topic (id = queryId from demand_find_topics): detail, daily popularity chart, searcher demographics, related searches, TikTok''s content guidance and matching videos.'
  name: TokConnect Demand Topic API
  slug: tokconnect-com-demand-topic-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'One hashtag (id from hashtag_search or hashtags[].id on a post): detail, its videos (hot or newest), or related hashtags.'
  name: TokConnect Hashtag API
  slug: tokconnect-com-hashtag-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Finds hashtags by keyword, with total views and video counts for each.
  name: TokConnect Hashtag Search API
  slug: tokconnect-com-hashtag-search-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: One LIVE room (id = room id from live_search or live_top_selling).
  name: TokConnect Live API
  slug: tokconnect-com-live-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Finds TikTok LIVE broadcasts on now by keyword, with viewers and whether the room sells Shop products.
  name: TokConnect Live Search API
  slug: tokconnect-com-live-search-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: '[Shop Analytics] The top 10 LIVE broadcasts by estimated revenue over a date range, with host, start and end time, duration, units, GPM and average price.'
  name: TokConnect Live Top Selling API
  slug: tokconnect-com-live-top-selling-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Draws giveaway winners at random from a video's comments, with optional filters (must_include, unique users, exclude the creator).
  name: TokConnect Pick Comment Winners API
  slug: tokconnect-com-pick-comment-winners-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'One tagged place: business, venue or landmark (id from place_search, a post''s place.id, or a place link): detail, videos tagged there, or TikTok''s public reviews.'
  name: TokConnect Place API
  slug: tokconnect-com-place-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Finds TikTok places (businesses, venues, landmarks) by keyword, each with its poi id, name, category, address, city, country and tagged video count.
  name: TokConnect Place Search API
  slug: tokconnect-com-place-search-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Everything about one TikTok Shop product (id = product id or a Shop product link).
  name: TokConnect Product API
  slug: tokconnect-com-product-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: '[Shop Analytics] Products ranked by estimated sales over a date range: revenue, units, video/LIVE/showcase split, growth, price, commission, creators, launch date, daily trend.'
  name: TokConnect Product Top Selling API
  slug: tokconnect-com-product-top-selling-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'Static lists other tools need: Creator Search Insights channels and languages, Explore category ids, LIVE gift coin prices, Ad Library regions, Creative Partner markets, and the Shop Analytics filters'
  name: TokConnect Reference API
  slug: tokconnect-com-reference-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Everything about one TikTok Shop seller (id = sellerId, found on any of its products, or with shop_top_selling keyword=<shop name>).
  name: TokConnect Shop API
  slug: tokconnect-com-shop-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'What a shopper sees on TikTok Shop (US store) right now: search results, keyword and category pages, deals and flash sales.'
  name: TokConnect Shop Browse API
  slug: tokconnect-com-shop-browse-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Lists the TikTok Shop markets Shop Analytics covers, with each market's currency, language and tier.
  name: TokConnect Shop Regions API
  slug: tokconnect-com-shop-regions-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: '[Shop Analytics] TikTok Shop sellers ranked by estimated sales over a date range: revenue, units, growth, average price, and revenue split across own accounts, affiliates and the mall.'
  name: TokConnect Shop Top Selling API
  slug: tokconnect-com-shop-top-selling-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'One TikTok sound (id = sound id from any post or sound_search, or a sound link): detail or the videos using it.'
  name: TokConnect Sound API
  slug: tokconnect-com-sound-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: Finds TikTok sounds by keyword, or lists TikTok's hot sounds, beats and licensed music.
  name: TokConnect Sound Search API
  slug: tokconnect-com-sound-search-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'Everything about one video or photo post: detail, comments, replies, caption transcript, similar videos, and [Shop Analytics; region picks the market] the revenue it drove and the products it sold.'
  name: TokConnect Video API
  slug: tokconnect-com-video-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'Samples TikTok''s own feeds: For You (as a neutral US viewer), Explore categories, and Discover creators/hashtags/sounds.'
  name: TokConnect Video Feed API
  slug: tokconnect-com-video-feed-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: 'Searches TikTok posts by keyword, as TikTok''s own search returns them now: views, likes, comments, shares, saves, creator, hashtags, sound and linked Shop products.'
  name: TokConnect Video Search API
  slug: tokconnect-com-video-search-api
- baseURL: https://api.tokconnect.com
  baseurl_source: declared
  description: '[Shop Analytics] The top 10 shoppable videos by estimated revenue over a date range, with revenue, units, views, GPM, ad metrics (CPA, ROAS, ad revenue share), whether it is AI-generated, and the crea'
  name: TokConnect Video Top Selling API
  slug: tokconnect-com-video-top-selling-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/tokconnect-com/capabilities/tokconnect-com-capability-edges.yml
  title: TokConnect Business Capability Map
  type: CapabilityMap
  url: capabilities/tokconnect-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tokconnect-com/agentic-access/tokconnect-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tokconnect-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tokconnect-com/plans/tokconnect-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tokconnect-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tokconnect-com/rules/tokconnect-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tokconnect-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tokconnect-com/json-ld/tokconnect-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tokconnect-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tokconnect-com/vocabulary/tokconnect-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tokconnect-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tokconnect-com/data-model/tokconnect-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tokconnect-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tokconnect-com/changelog/tokconnect-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tokconnect-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/tokconnect-com/conventions/tokconnect-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tokconnect-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tokconnect-com/authentication/tokconnect-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tokconnect-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tokconnect-com/errors/tokconnect-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tokconnect-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tokconnect-com/conformance/tokconnect-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokconnect-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokconnect-com/llms/tokconnect-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokconnect-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tokconnect-com/well-known/tokconnect-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tokconnect-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tokconnect-com/hosts/tokconnect-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokconnect-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tokconnect-com/vendors/tokconnect-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tokconnect-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tokconnect-com/packages/tokconnect-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tokconnect-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tokconnect-com/packages/tokconnect-com-packages.yml
  title: ''
  type: Packages
  url: packages/tokconnect-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokconnect.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokconnect.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://tokconnect.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://tokconnect.com/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tokconnect.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tokconnect.com/docs/api/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://tokconnect.com/docs/api/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://tokconnect.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/tokconnect-com/security/tokconnect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokconnect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokconnect.com/
created: '2026-11-26'
description: TokConnect provides TikTok shop analytics and AI-driven data insights, offering tools for creators, brands, agencies, and developers to access search trends, product performance, and audience sentiment across TikTok. Founded in 2020, the company evolved from an agency‑built toolkit into a SaaS platform delivering REST API access and AI agent integrations.
image: https://tokconnect.com/assets/video/tokconnect-promo-v5-poster.jpg
json_schemas:
- name: Meta
  property_count: 3
  slug: tokconnect-com-meta
jsonld:
- class_count: 2
  name: Tokconnect Com Context
  property_count: 4
  slug: tokconnect-com-context
layout: provider
modified: '2026-11-26'
name: TokConnect
nav: Providers
network: true
overview: 'TokConnect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Ad Library API, Category Trends API, Charts API, and 30 more. Tagged areas include TikTok Data, Analytics, Chrome Extension, Creator Tools, and Shop Insights.


  The TokConnect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TokConnect''s developer surface includes changelog, authentication, pricing, documentation, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: TokConnect Plans Pricing
  plan_count: 6
  slug: tokconnect-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: TokConnect API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: tokconnect-com-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.19
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 55.8
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TokConnect Authentication
  slug: tokconnect-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TokConnect Domain Security
  slug: tokconnect-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tokconnect-com
tags:
- TikTok Data
- Analytics
- Chrome Extension
- Creator Tools
- Shop Insights
- Market Research
website: https://tokconnect.com/
---
