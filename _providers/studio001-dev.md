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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 120
  human_in_the_loop: 0
  name: Studio 001 Agentic Access
  operation_count: 120
  slug: studio001-dev-agentic-access
  summary_line: 120 operations · 120 acting
api_count: 41
apis:
- description: Open streamable-HTTP MCP endpoint that answers initialize and tools/list without credentials and exposes one tool per Studio 001 Apify Actor plus Apify's general run, dataset, task and docs tools; too
  name: Studio 001 Apify Agent Tools MCP Server
  slug: studio001-agent-tools-mcp
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Brand AI Citation & AEO Audit — AIO & Perplexity ($15-$18/1K) -- Audit brand mentions, citation URLs, Share-of-Voice & weekly diffs across Google AI Overviews ($18/1K Gold), Perplexity, ChatGPT & Gemi
  name: Studio 001 AI Search Aeo Brand Monitor API
  slug: studio001-dev-ai-search-aeo-brand-monitor-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Apple App Store Apps & Reviews Intel API ($1.50/1K) -- Zero-browser, $0-proxy Apple App Store API ($1.50/1K Gold) extracting iOS/macOS app search rankings, bundle/ID metadata, pricing, ratings, versio
  name: Studio 001 Apple App Store Apps Reviews API
  slug: studio001-dev-apple-app-store-apps-reviews-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Greenhouse, Lever & Ashby Jobs Scraper · $1.20/1K · ATS -- No-login, $0-proxy Greenhouse, Lever & Ashby ATS Jobs Scraper ($1.20/1K Gold) querying official JSON job boards. Supports updatedSinceHours i
  name: Studio 001 Ats Jobs Direct API
  slug: studio001-dev-ats-jobs-direct-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Website Business Contacts · $1.50/1K · Roles & Socials -- Collect organizational role emails, official company phones and social links from domains or chained datasets. Personal emails, free webmail, '
  name: Studio 001 B2b Email Finder Smtp Mx Verifier API
  slug: studio001-dev-b2b-email-finder-smtp-mx-verifier-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Booking.com Hotel Reviews Scraper · $1.40/1K -- Zero-browser Booking.com hotel reviews scraper extracting guest scores, pros/cons text, room type, traveler type, stay dates, nights stayed, helpful vot
  name: Studio 001 Booking Reviews Scraper API
  slug: studio001-dev-booking-reviews-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Chrome Web Store Extensions Intel API ($1.50/1K) -- Zero-browser, $0-proxy Chrome Web Store API ($1.50/1K Gold) extracting search rankings, category catalogs, user counts, ratings, versions, manifest '
  name: Studio 001 Chrome Web Store Extensions Intel API
  slug: studio001-dev-chrome-web-store-extensions-intel-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Coupang Product Detail Scraper (쿠팡 상세) · $5.80/1K -- Coupang Korea product detail scraper (쿠팡 상세): exact SKU prices, Rocket Wow, seller, stock and options. Feed it a Coupang search dataset to check ev'
  name: Studio 001 Coupang Product Detail Scraper API
  slug: studio001-dev-coupang-product-detail-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Coupang Search, Detail & Price Monitor API · $1.40/1K -- Coupang Korea search and SKU detail API with a price, stock and rank monitor: organicRank, ads, Rocket badges, prices, ratings, brand, category'
  name: Studio 001 Coupang Search Detail Pro API
  slug: studio001-dev-coupang-search-detail-pro-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Coupang Search & Price Change API (쿠팡) · $0.99/1K -- Coupang Korea search, scheduled price/stock/rank alerts and incremental change feed ($0.99/1K Free, $0.79/1K Gold). Compare a previous dataset or n
  name: Studio 001 Coupang Search Scraper API
  slug: studio001-dev-coupang-search-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Enterprise ATS Jobs API (Workday, SmartRecruiters & Workable) -- No-login, $0-proxy enterprise ATS job board API ($1.20/1K Gold) querying official JSON endpoints for Workday CXS, SmartRecruiters & Wor
  name: Studio 001 Enterprise Ats Workday Smartrecruiters API
  slug: studio001-dev-enterprise-ats-workday-smartrecruiters-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Google Ads Transparency Scraper · $0.70/1K · Direct RPC -- Google Ads Transparency Center Scraper for competitor Search, Display & YouTube ad swipe files by domain or brand. Direct RPC, no browser ($0
  name: Studio 001 Google Ads Transparency Direct Rpc API
  slug: studio001-dev-google-ads-transparency-direct-rpc-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Google Flights Scraper · $0.99/1K -- Zero-browser, $0-proxy Google Flights scraper: real-time airfares, airlines, flight numbers, stops, layovers, durations, CO2 emissions & departure times via direct'
  name: Studio 001 Google Flights Scraper API
  slug: studio001-dev-google-flights-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Google Hotels Scraper · $2.00/1K · Multi-OTA Rate Parity -- Google Hotels rate-parity scraper across Booking.com, Expedia, Agoda & Official Sites. Computes OTA undercutting gaps, multi-date booking cu
  name: Studio 001 Google Hotels Multi Ota Monitor API
  slug: studio001-dev-google-hotels-multi-ota-monitor-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Google Patents & IP Claims Intel API ($1.50/1K) -- Zero-browser, $0-proxy Google Patents & IP Claims API ($1.50/1K Gold) querying official Google Patents XHR search JSON and patent SSR pages for abstr
  name: Studio 001 Google Patents Claims Intel API
  slug: studio001-dev-google-patents-claims-intel-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Google Play Apps & Reviews Intel API ($1.50/1K) -- Zero-browser, $0-proxy Google Play Store API ($1.50/1K Gold) extracting Android app search rankings, package metadata, exact installs, rating histogr
  name: Studio 001 Google Play Apps Reviews Intel API
  slug: studio001-dev-google-play-apps-reviews-intel-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Breakout Demand & Keyword Radar — Google Trends ($2.50/1K) -- Spot breakout search demand & rising keywords early via Google Trends: timeseries growth deltas, regional geo maps, breakout queries, dail'
  name: Studio 001 Google Trends Keyword Intel API
  slug: studio001-dev-google-trends-keyword-intel-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Instagram Reels Transcript Scraper · $3.80/1K · Audio-Only -- Transcribe public Reels from URLs, creator handles, or datasetId. Includes hookType, speaking rate, language/model controls, optional SRT,
  name: Studio 001 Instagram Reels AI Transcript Hook Extractor API
  slug: studio001-dev-instagram-reels-ai-transcript-hook-extractor-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Keyword Autocomplete API (Google, YouTube, Amazon & DDG) -- Zero-browser, $0-proxy multi-engine keyword autocomplete & long-tail SEO API querying Google Search, YouTube, Amazon & DuckDuckGo in paralle
  name: Studio 001 Keyword Autocomplete Multiengine API
  slug: studio001-dev-keyword-autocomplete-multiengine-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Musinsa Korea Fashion Ranking & Catalog API -- Get Musinsa (무신사) best-seller rankings by category, gender, and period: rank, brand, product, KRW price, discount, review count, and live viewers. Up to '
  name: Studio 001 Musinsa Kr Fashion Ranking API
  slug: studio001-dev-musinsa-kr-fashion-ranking-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Musinsa Reviews Scraper (무신사 리뷰) · $0.99/1K -- Extract Musinsa Korea product reviews (무신사 상품 후기·체형·사이즈): ratings, structured sizeFit/color/thickness surveys, height/weight, datasetId chaining from Mus'
  name: Studio 001 Musinsa Reviews Scraper API
  slug: studio001-dev-musinsa-reviews-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Naver Blog & Cafe Scraper (네이버 블로그·카페) · $1.40/1K -- Zero-browser Naver Blog & Cafe Scraper (네이버 블로그 카페 크롤러, $1.40/1K Gold). Extracts SmartEditor blog posts, tags, Cafe views/comments & Hangul-normali
  name: Studio 001 Naver Blog Cafe Pro Scraper API
  slug: studio001-dev-naver-blog-cafe-pro-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Naver Place Reviews Scraper (네이버 플레이스 리뷰) · $0.99/1K -- Zero-browser Naver Place & Naver Map visitor reviews scraper (네이버 플레이스 리뷰 · 네이버 지도 리뷰): extract ratings, review text, voted keywords, visit coun'
  name: Studio 001 Naver Place Reviews Scraper API
  slug: studio001-dev-naver-place-reviews-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Naver Place Search Scraper (네이버 지도·플레이스) · $0.79/1K -- Zero-browser Naver Place & Naver Map search scraper (네이버 지도 · 네이버 플레이스 검색): extract names, categories, addresses, phones, GPS coordinates, rating'
  name: Studio 001 Naver Place Search Scraper API
  slug: studio001-dev-naver-place-search-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Olive Young Scraper (올리브영) · $0.99/1K · Global & KR -- Olive Young (올리브영) product data from the Global store (USD and other currencies) and the Korean store (KRW): keyword search, Global Top 100 best '
  name: Studio 001 Oliveyoung Global Kr Beauty API
  slug: studio001-dev-oliveyoung-global-kr-beauty-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Olive Young Reviews Scraper (올리브영 리뷰) · $0.99/1K -- Olive Young reviews (올리브영 리뷰) of Global products: Korean shoppers'' reviews in Olive Young''s English or Japanese translation with the Korean original'
  name: Studio 001 Oliveyoung Reviews Scraper API
  slug: studio001-dev-oliveyoung-reviews-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Remote Jobs Multi-Board API (RemoteOK, WWR, Himalayas, Jobicy) -- Zero-browser, $0-proxy multi-board remote jobs API ($1.20/1K Gold) aggregating RemoteOK, We Work Remotely RSS, Himalayas & Jobicy with
  name: Studio 001 Remote Jobs Multi Board API
  slug: studio001-dev-remote-jobs-multi-board-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Saramin & Wanted Korea Jobs Intel API -- Zero-browser, $0-proxy Korean hiring intelligence querying Wanted Korea REST v4 JSON & Saramin Korea public search SSR with pre-billing deduplication. Works in
  name: Studio 001 Saramin Wanted Korea Jobs API
  slug: studio001-dev-saramin-wanted-korea-jobs-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Shopify App Store Scraper · $0.99/1K · Reviews & Pricing -- Scrape Shopify App Store rankings, structured pricing plans, Built for Shopify badges & merchant reviews for SaaS founders, PMs & AI agents.
  name: Studio 001 Shopify App Store Intel API
  slug: studio001-dev-shopify-app-store-intel-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Shopify Store Products Scraper · $0.50/1K -- Zero-browser, $0-proxy Shopify store catalog & products scraper: extract variants, SKUs, prices, compare-at discounts, stock availability, tags & collectio'
  name: Studio 001 Shopify Store Products Scraper API
  slug: studio001-dev-shopify-store-products-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Similarweb Traffic & Channel Intel API — No Login ($9/1K) -- No-login Similarweb traffic, visits, ranks, search split, keywords, countries, competitors & firmographics ($9.00/1K Gold). No account pool
  name: Studio 001 Similarweb Traffic Channel Intel API
  slug: studio001-dev-similarweb-traffic-channel-intel-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Substack Newsletter Scraper · $0.50/1K · Clean RAG Markdown -- Zero-browser, $0-proxy Substack Newsletter Scraper (No Cookies) pulling archives & full posts from *.substack.com and custom domains into
  name: Studio 001 Substack Newsletters Rag API
  slug: studio001-dev-substack-newsletters-rag-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: TikTok Shop Top Products Scraper · $1.80/1K · Best Sellers -- Track TikTok Shop US Top Products & Best Sellers across 28 categories with estimated GMV, FBT/shipping badges, brand_name, datasetId chain
  name: Studio 001 Tiktok Shop Best Sellers Scraper API
  slug: studio001-dev-tiktok-shop-best-sellers-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'TikTok Shop Products Scraper · $2.40/1K · US Prices & Sales -- Scrape TikTok Shop US products from categories, keywords, or seller stores: price, units sold, rating, shipping badges, and seller qualit'
  name: Studio 001 Tiktok Shop Products Sellers API
  slug: studio001-dev-tiktok-shop-products-sellers-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'TikTok Shop Seller Store Scraper · $1.80/1K · Storefronts -- Scrape TikTok Shop US seller stores: shop sales, followers, rating, official badge, feedback and reply rates, plus the top 50 best-selling '
  name: Studio 001 Tiktok Shop Seller Store Scraper API
  slug: studio001-dev-tiktok-shop-seller-store-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Trustpilot Reviews Scraper · $0.45/1K -- Get the newest Trustpilot reviews of any company: rating, full text, date, verified status, company reply and TrustScore. Up to 200 reviews per company. $0.45 '
  name: Studio 001 Trustpilot Reviews Scraper API
  slug: studio001-dev-trustpilot-reviews-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Website llms.txt, robots.txt & AI Bot Audit API -- Zero-browser, $0-proxy AI readiness & SEO crawler auditor checking /llms.txt, /llms-full.txt, /robots.txt AI bot rules (GPTBot, ClaudeBot, Perplexity
  name: Studio 001 Website Llms Txt Sitemap AI Audit API
  slug: studio001-dev-website-llms-txt-sitemap-ai-audit-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: B2B Tech Stack, WHOIS & AI-Readiness Enricher ($2.00/1K) -- Enrich B2B lead lists with 65+ live website tech stack fingerprints, MX/SPF/DMARC email auth, IANA RDAP WHOIS age, TLS & /llms.txt AI-readin
  name: Studio 001 Website Tech Stack Whois Profiler API
  slug: studio001-dev-website-tech-stack-whois-profiler-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Creator Outreach & Shortlist — YouTube Channels ($1.50/1K) -- Build YouTube creator outreach & sponsorship shortlists (@handle, exact subscriber/video counts, RSS feeds) without YouTube Data API v3''s '
  name: Studio 001 Youtube Channel Search Pro API
  slug: studio001-dev-youtube-channel-search-pro-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: YouTube-to-RAG Markdown & Chapters Transcript API ($1.20/1K) -- Turn YouTube videos into chapter-aligned RAG Markdown, SRT/VTT & LLM token stats for AI knowledge bases, vector pipelines & research age
  name: Studio 001 Youtube Transcript Chapters Pro API
  slug: studio001-dev-youtube-transcript-chapters-pro-api-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: 'Zillow Real Estate Search Scraper · $1.40/1K -- Zero-browser Zillow real estate search scraper for homes for sale, rentals & recently sold listings: prices, Zestimates, beds, baths, sqft, days on Zill'
  name: Studio 001 Zillow Search Scraper API
  slug: studio001-dev-zillow-search-scraper-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: The Run Actor API from Studio 001, for run actor.
  name: Studio 001 Run Actor API
  slug: studio001-dev-run-actor-api
artifact_total: 59
common:
- group: agent
  href: https://artifacts.apis.io/studio001-dev/agentic-access/studio001-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/studio001-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/studio001-dev/plans/studio001-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/studio001-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/studio001-dev/rules/studio001-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/studio001-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/studio001-dev/json-ld/studio001-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/studio001-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/studio001-dev/vocabulary/studio001-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/studio001-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/studio001-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/studio001-dev/data-model/studio001-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/studio001-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/studio001-dev/changelog/studio001-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/studio001-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/studio001-dev/conventions/studio001-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/studio001-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/studio001-dev/authentication/studio001-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/studio001-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/studio001-dev/lifecycle/studio001-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/studio001-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/studio001-dev/conformance/studio001-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/studio001-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/studio001-dev/llms/studio001-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/studio001-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/studio001-dev/mcp/studio001-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/studio001-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/studio001-dev/mcp/studio001-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/studio001-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/studio001-dev/well-known/studio001-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/studio001-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/studio001-dev/hosts/studio001-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/studio001-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/studio001-dev/integrations/studio001-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/studio001-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/studio001-dev/vendors/studio001-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/studio001-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/studio001-dev/packages/studio001-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/studio001-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/studio001-dev/packages/studio001-dev-packages.yml
  title: ''
  type: Packages
  url: packages/studio001-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/studio001-dev/security/studio001-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studio001-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://studio001.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/studio001inc
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/studio001inc/studio001-agent-tools#readme
- group: commercial
  title: ''
  type: Pricing
  url: https://apify.com/studio001
- group: operate
  title: ''
  type: Support
  url: https://github.com/studio001inc/studio001-agent-tools/issues
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://studio001.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://studio001.dev/privacy
created: '2026-12-24'
description: 'Studio 001 (STUDIO 001, Korea; studio001.co.kr) builds zero-browser, pay-per-event data APIs published as Apify Actors under the studio001 namespace, and ships them to AI agents as Studio 001 Apify Agent Tools: an open MCP endpoint at agent-tools.studio001.dev that lists its tools without a token and relays calls to Apify with the caller''s own Apify token, plus vertical MCP servers for TikTok Shop US, Coupang, Olive Young and the Shopify App Store. The actors cover e-commerce and Korean commerce (TikTok Shop, Coupang, Olive Young, Musinsa, Naver), B2B role contacts, ad transparency, traffic and AI-search visibility, ATS and job boards, travel, real estate, reviews and video transcripts.'
image: https://studio001.dev/assets/studio001-og-1280x640.png
json_schemas:
- name: inputSchema_coupang_search_detail_pro_api
  property_count: 21
  slug: studio001-dev-input-schema-coupang-search-detail-pro-api
- name: inputSchema_google_hotels_multi_ota_monitor
  property_count: 23
  slug: studio001-dev-input-schema-google-hotels-multi-ota-monitor
- name: inputSchema_instagram_reels_ai_transcript_hook_extractor
  property_count: 17
  slug: studio001-dev-input-schema-instagram-reels-ai-transcript-hook-extractor
- name: inputSchema_musinsa_reviews_scraper
  property_count: 19
  slug: studio001-dev-input-schema-musinsa-reviews-scraper
- name: inputSchema_oliveyoung_reviews_scraper
  property_count: 17
  slug: studio001-dev-input-schema-oliveyoung-reviews-scraper
- name: inputSchema_tiktok_shop_best_sellers_scraper
  property_count: 21
  slug: studio001-dev-input-schema-tiktok-shop-best-sellers-scraper
jsonld:
- class_count: 41
  name: Studio001 Dev Context
  property_count: 223
  slug: studio001-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at agent-tools.studio001.dev requiring an API key; 58 tools listed.
  name: Studio 001 Apify Agent Tools
  slug: studio001-agent-tools
modified: '2026-12-24'
name: Studio 001
nav: Providers
network: true
overview: 'Studio 001 publishes 41 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including AI Search Aeo Brand Monitor API, Apple App Store Apps Reviews API, Ats Jobs Direct API, and 39 more. Tagged areas include Company, Web Scraping, Data API, MCP, and Apify.


  The Studio 001 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Studio 001''s developer surface includes changelog, authentication, documentation, pricing, support, and 24 more developer resources.'
plans:
- name: Studio 001 Plans Pricing
  plan_count: 40
  slug: studio001-dev-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Studio 001 Rate Limits
  slug: studio001-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Studio 001 API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: studio001-dev-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.2
    catalog_earned_first_party: 12.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 53.7
    developer_ergonomics: 34.3
    discoverability: 80.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Studio 001 Authentication
  slug: studio001-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Studio 001 Domain Security
  slug: studio001-dev-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: studio001-dev-coupang-price-monitor
  slug: studio001-dev-coupang-price-monitor
  url: https://artifacts.apis.io/studio001-dev/skills/studio001-dev-coupang-price-monitor.md
- name: studio001-dev-hiring-signal-contacts
  slug: studio001-dev-hiring-signal-contacts
  url: https://artifacts.apis.io/studio001-dev/skills/studio001-dev-hiring-signal-contacts.md
- name: studio001-dev-tiktok-shop-winning-products
  slug: studio001-dev-tiktok-shop-winning-products
  url: https://artifacts.apis.io/studio001-dev/skills/studio001-dev-tiktok-shop-winning-products.md
slug: studio001-dev
tags:
- Company
- Web Scraping
- Data API
- MCP
- Apify
- E-Commerce
- Lead Generation
- AI Agents
- South Korea
website: https://studio001.dev/
---
