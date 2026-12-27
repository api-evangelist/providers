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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: 1688 product search, image search and billboard sourcing APIs.
  name: Nexscope Ecommerce Data and Creative APIs 1688 Sourcing API
  phrasing_intents:
  - id: run1688ProductBillboard
    intent: Get 1688 bestseller billboard data
    question: Which 1688 products are the biggest sellers this week or month?
  - id: run1688ProductSearch
    intent: Search 1688 products for sourcing
    question: How do I find 1688 products that match a product link or image?
  - id: run1688SearchByImage
    intent: Find 1688 products by image
    question: How do I find 1688 products similar to a picture I have?
  - id: run1688ProductDetail
    intent: Get normalized 1688 product research data
    question: How do I get normalized public research data for a single 1688 product?
  phrasing_ops: 4
  slug: nexscope-1688-sourcing-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Amazon advertising access, reporting and campaign intelligence APIs.
  name: Nexscope Ecommerce Data and Creative APIs Amazon Advertising API
  phrasing_intents:
  - id: runAmazonAdsSpInsightsReportDownload
    intent: Download a Sponsored Products insights report
    question: How do I download a completed Sponsored Products insights report?
  - id: runAmazonAdsSpInsightsReportStatus
    intent: Check a Sponsored Products insights report
    question: Has my SP insights report finished processing?
  - id: runAmazonAdsSpSearchImpressionShareReport
    intent: Run a Sponsored Products impression share report
    question: How do I measure how often my Sponsored Products ads are seen?
  - id: runAmazonAdsSpAudienceReport
    intent: Run a Sponsored Products audience report
    question: Who is my target audience for Sponsored Products?
  - id: runAmazonAdsApiAccess
    intent: Start Amazon Ads authorization
    question: How do I connect my Amazon Ads account?
  - id: runAmazonAdsManager
    intent: Run an Amazon Ads manager operation
    question: How do I list campaigns through the ads_manager skill?
  - id: runAmazonAdsReporting
    intent: Run an Amazon Ads reporting report
    question: How do I run a report on my Amazon Ads account?
  - id: runAmazonAdvertising
    intent: Run an Amazon Advertising operation
    question: How do I list campaigns through the Amazon Advertising skill?
  phrasing_ops: 8
  slug: nexscope-amazon-advertising-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Amazon product, search, market, review, traffic and policy APIs.
  name: Nexscope Ecommerce Data and Creative APIs Amazon Marketplace Intelligence API
  phrasing_intents:
  - id: runAmazonAsinTrafficSummary
    intent: Compare ASIN traffic sources
    question: How is a product's traffic split between organic, sponsored and brand ads?
  - id: runAmazonBroadProductSearch
    intent: Search products across Amazon marketplaces
    question: Which products sell well in a given Amazon marketplace?
  - id: runAmazonCategoryLookup
    intent: Look up Amazon category nodes
    question: What parent node contains a given Amazon category?
  - id: runAmazonCompetitorLookup
    intent: Find competitors for a product
    question: Who are the main competitors for a product on Amazon?
  - id: runAmazonMarketProductDetail
    intent: Get a product's detail and sales trends
    question: What are a product's sales trends over time?
  - id: runAmazonMarketProductSearch
    intent: Search products across Amazon marketplaces
    question: How do I find the hottest-selling products in a specific Amazon marketplace?
  - id: runAmazonMarketResearch
    intent: Screen Amazon niche markets by category metrics
    question: Which Amazon niche markets have low seller concentration and high monthly revenue?
  - id: runAmazonMarketStatistics
    intent: Get a category's market statistics
    question: What is the average price, BSR and rating for a category's top listings?
  phrasing_ops: 28
  slug: nexscope-amazon-marketplace-intelligence-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: eBay marketplace product search APIs.
  name: Nexscope Ecommerce Data and Creative APIs eBay Marketplace API
  phrasing_intents:
  - id: runEbaySearch
    intent: Search eBay product listings across sites
    question: How do I find the best-priced iPhone listings on eBay?
  phrasing_ops: 1
  slug: nexscope-ebay-marketplace-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Product description and product video generation APIs.
  name: Nexscope Ecommerce Data and Creative APIs Ecommerce Content Generation API
  phrasing_intents:
  - id: runProductDescriptionGenerator
    intent: Generate a product description from images
    question: Can I generate a product description from a photo of the item?
  phrasing_ops: 1
  slug: nexscope-ecommerce-content-generation-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Etsy product and category discovery APIs.
  name: Nexscope Ecommerce Data and Creative APIs Etsy Marketplace API
  phrasing_intents:
  - id: runEtsyCategorySearch
    intent: Find Etsy category IDs by keyword
    question: How do I get Etsy category IDs from a category name?
  - id: runEtsyProductQuery
    intent: Search Etsy products with filters
    question: How do I find handmade Etsy products under a certain price?
  - id: runEtsyStoreQuery
    intent: Search Etsy stores by performance
    question: Which Etsy stores have the most weekly sales?
  - id: runEtsyProductDetail
    intent: Get public research data for an Etsy product
    question: How do I get normalized research data for an Etsy product?
  phrasing_ops: 4
  slug: nexscope-etsy-marketplace-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Dedicated image generation APIs with one fixed model per endpoint.
  name: Nexscope Ecommerce Data and Creative APIs Image Generation Models API
  phrasing_intents:
  - id: runBananaImageGeneration
    intent: Generate ecommerce images with Nano Banana
    question: Can I generate product images from reference photos with the Nano Banana model?
  - id: runBananaProImageGeneration
    intent: Generate high-res ecommerce images with Nano Banana Pro
    question: Can I get higher-resolution product images with Nano Banana Pro?
  - id: runBanana2ImageGeneration
    intent: Generate ecommerce images with Nano Banana 2
    question: Can I generate product images with the Nano Banana 2 model?
  - id: runBanana2LiteImageGeneration
    intent: Generate ecommerce images with Nano Banana 2 Lite
    question: Can I generate product images with the lighter Nano Banana 2 Lite model?
  - id: runWan27ImageGeneration
    intent: Generate ecommerce images with Wan 2.7
    question: Can I generate product images with the Wan 2.7 model?
  - id: runSeedream5ProImageGeneration
    intent: Generate ecommerce images with Seedream 5 Pro
    question: Can I generate product images with the Seedream 5 Pro model?
  - id: runGptImage2Generation
    intent: Generate ecommerce images with GPT Image 2
    question: Can I generate product images with the GPT Image 2 model?
  phrasing_ops: 7
  slug: nexscope-image-generation-models-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Keyword expansion, search volume, share of voice and ranking intelligence.
  name: Nexscope Ecommerce Data and Creative APIs Keyword & Search Demand API
  phrasing_intents:
  - id: runAmazonAsinKeywords
    intent: Reverse-lookup traffic keywords for an ASIN
    question: Which keywords drive traffic to a specific Amazon ASIN?
  - id: runAmazonKeywordExpansion
    intent: Expand a seed keyword into related keywords
    question: How do I find related keywords with search volume for a seed term?
  - id: runAmazonKeywordIntelligence
    intent: Query Amazon Brand Analytics search term data
    question: What are the top search terms for my brand on Amazon?
  - id: runAmazonKeywordOverview
    intent: Get keyword competition overview for a search term
    question: How competitive is a given keyword on Amazon?
  - id: runAmazonKeywordSearchHistory
    intent: Get historical search volume for a keyword
    question: How has a keyword's search volume changed over time?
  - id: runAmazonKeywordShareOfVoice
    intent: Get brand visibility share for a keyword
    question: What share of a keyword's search results are organic versus paid?
  - id: runAmazonKeywordSummary
    intent: Break down competitor traffic sources for a keyword
    question: Which traffic sources drive the most visits to a keyword's results?
  - id: runAmazonNicheInfoByKeyword
    intent: Analyze a niche market by keyword
    question: Is a given keyword's niche dominated by a few brands?
  phrasing_ops: 15
  slug: nexscope-keyword-search-demand-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Image recognition, image editing, image generation, and ecommerce creative APIs.
  name: Nexscope Ecommerce Data and Creative APIs Multimodal AI API
  phrasing_intents:
  - id: runAiModelSwap
    intent: Swap a model's head onto a product image
    question: How do I put a model's face onto a product photo?
  - id: runAiModelSwap20
    intent: Swap a model's face onto a product image (v2)
    question: Can I swap a full model reference image onto a product photo with v2?
  - id: runAiModelSceneBackgroundReplacement
    intent: Replace a model's background with a scene
    question: How do I put a model into a different background scene?
  - id: runAiClothesChangerForTopsBottoms
    intent: Dress a model in new tops and bottoms
    question: How do I dress a model in a new top and bottom garment?
  - id: runAiSuitVirtualTryOn
    intent: Try on a suit on a model
    question: How do I dress a model in a one-piece suit?
  - id: runVirtualTryOn
    intent: Try a wearable product on a person
    question: How do I put a pair of shoes on a person's feet?
  - id: runProductReplacement
    intent: Replace a product in a scene
    question: How do I swap one product for another while keeping the scene?
  - id: runProductSceneVariations
    intent: Generate scene variants of a product
    question: How do I show a product in different scenes?
  phrasing_ops: 34
  slug: nexscope-multimodal-ai-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Ozon product, category, shop, seller and keyword APIs.
  name: Nexscope Ecommerce Data and Creative APIs Ozon Marketplace API
  phrasing_intents:
  - id: runOzonBrandProducts
    intent: List a brand's products with metrics
    question: How do I see every product sold under a brand on Ozon Russia?
  - id: runOzonCategoryProducts
    intent: List products in a category with metrics
    question: What products are selling in a particular Ozon category?
  - id: runOzonCategorySearch
    intent: Get category-level aggregates and products
    question: What are the total sales and revenue for an Ozon category?
  - id: runOzonProductDetail
    intent: Get full details for one product
    question: How do I see the full product card and sales history for a single Ozon SKU?
  - id: runOzonProductDetailSearch
    intent: Search a product by SKU and get its stats
    question: How do I look up a single Ozon product by its SKU and see its sales trend?
  - id: runOzonProductReportSearch
    intent: Filter products by sales, revenue and other metrics
    question: How do I find products with high return rates or low gross margin?
  - id: runOzonProductSearch
    intent: Search Ozon products by keyword or SKU
    question: How do I find Ozon products by a Russian keyword like кроссовки?
  - id: runOzonProductTrend
    intent: Get daily sales and price trends for a product
    question: How do I see daily sales and price trends for a single Ozon product?
  phrasing_ops: 10
  slug: nexscope-ozon-marketplace-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Patent search and intellectual-property research APIs.
  name: Nexscope Ecommerce Data and Creative APIs Patent Intelligence API
  phrasing_intents:
  - id: runPatentSearch
    intent: Search the Zhihuiya patent database
    question: How do I find patents matching a keyword in Zhihuiya?
  phrasing_ops: 1
  slug: nexscope-patent-intelligence-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Patent, trademark, copyright and IP risk APIs.
  name: Nexscope Ecommerce Data and Creative APIs Patent & IP Risk API
  phrasing_intents:
  - id: runPatentAbstractImageData
    intent: Get patent drawings from Zhihuiya
    question: Can I pull the drawings from a patent in the Zhihuiya database?
  - id: runPatentClaims
    intent: Get patent claims from Zhihuiya
    question: Where can I read the claims of a patent in the Zhihuiya database?
  - id: runPatentCitedBy
    intent: Get patents citing a patent
    question: Which patents cite a given patent?
  - id: runPatentClaimsTranslation
    intent: Translate patent claims into another language
    question: Can I get patent claims translated into Chinese or Japanese?
  - id: runPatentDescriptionData
    intent: Get a patent's full description
    question: Can I read the full specification of a patent in the Zhihuiya database?
  - id: runPatentCoreBibliography
    intent: Get basic patent bibliographic data
    question: Can I get a patent's title, abstract and applicants in one call?
  - id: runPatentDescriptionDataTranslation
    intent: Translate a patent's full description
    question: Can I get a patent's full description translated into Chinese?
  - id: runPatentDetailedBibliography
    intent: Get detailed patent bibliographic data
    question: Can I look up a patent's inventor, applicant and classification codes?
  phrasing_ops: 23
  slug: nexscope-patent-ip-risk-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: General ecommerce product and market research APIs.
  name: Nexscope Ecommerce Data and Creative APIs Product & Market Research API
  phrasing_intents:
  - id: runMercadoProductSelection
    intent: Validate and run a product selection tool
    question: How do I validate a product selection tool before calling it?
  - id: runMercadoMarketIntelligence
    intent: Get normalized ecommerce market research
    question: Where do I get normalized public ecommerce research data?
  phrasing_ops: 2
  slug: nexscope-product-market-research-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Google Trends, AI mode search and web search APIs.
  name: Nexscope Ecommerce Data and Creative APIs Search & Trend Intelligence API
  phrasing_intents:
  - id: runGoogleAiModeSearch
    intent: Get an AI summary of a keyword
    question: How do I get an AI overview of a keyword from Google?
  - id: runGoogleTrendsByTime
    intent: Get trending searches for a region
    question: What's trending in a country right now?
  - id: runWebSearch
    intent: Search the web for a keyword
    question: Can I search the web for a keyword and get results?
  phrasing_ops: 3
  slug: nexscope-search-trend-intelligence-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Shopee product search APIs.
  name: Nexscope Ecommerce Data and Creative APIs Shopee Marketplace API
  phrasing_intents:
  - id: runShopeeProductSearch
    intent: Search Shopee products across marketplaces
    question: How do I find the best-selling products in Shopee Malaysia?
  - id: runShopeeProductDetail
    intent: Get normalized Shopee product research data
    question: Can I get normalized research data for a Shopee product from its URL?
  phrasing_ops: 2
  slug: nexscope-shopee-marketplace-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Shopify product and store query APIs.
  name: Nexscope Ecommerce Data and Creative APIs Shopify Commerce API
  phrasing_intents:
  - id: runShopifyProductQuery
    intent: Find Shopify products by price, sales and competition
    question: Which Shopify products sell the most weekly?
  - id: runShopifyStoreQuery
    intent: Find Shopify stores by visits, orders and ad count
    question: Which Shopify stores have the most monthly visits?
  phrasing_ops: 2
  slug: nexscope-shopify-commerce-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Temu product, category and store source APIs.
  name: Nexscope Ecommerce Data and Creative APIs Temu Marketplace Intelligence API
  phrasing_intents:
  - id: runGeekbiTemuGoodsImageSearch
    intent: Search Temu products by image
    question: How do I find products on Temu that look like a picture?
  - id: runGeekbiTemuMallSearch
    intent: Search Temu shops
    question: Which Temu shops sell a particular product?
  - id: runGeekbiTemuGoodsDetail
    intent: Get Temu product details
    question: What are the details of a specific Temu product?
  - id: runGeekbiTemuGoodsSearch
    intent: Search Temu products
    question: What Temu products sell a given keyword?
  - id: runGeekbiTemuKeywordSearch
    intent: Research Temu keyword popularity
    question: How popular is a keyword on Temu?
  - id: runGeekbiTemuCategorySearch
    intent: Research Temu categories
    question: What Temu categories exist for a keyword?
  - id: runGeekbiTemuCategoryList
    intent: List Temu categories
    question: What are the Temu category IDs?
  - id: runGeekbiTemuSiteList
    intent: List Temu marketplaces
    question: Which country sites does Temu have?
  phrasing_ops: 11
  slug: nexscope-temu-marketplace-intelligence-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: TikTok Shop products, sellers, videos, creators, livestreams and rankings.
  name: Nexscope Ecommerce Data and Creative APIs TikTok / Social Commerce API
  phrasing_intents:
  - id: runChuhaijiangTiktokCreativeDetail
    intent: Get a TikTok creative's detail
    question: How do I see the full detail of a TikTok creative?
  - id: runChuhaijiangTiktokCreativeSearch
    intent: Search TikTok creatives
    question: Which TikTok creatives promote a given product?
  - id: runChuhaijiangTiktokAdRelatedProducts
    intent: List products in a TikTok ad
    question: What products are shown in a particular TikTok ad?
  - id: runChuhaijiangTiktokAdDetail
    intent: Get a TikTok ad's detail
    question: How do I see the full detail of a TikTok ad?
  - id: runChuhaijiangTiktokAdSearch
    intent: Search TikTok ads
    question: Which TikTok ads promote a given product category?
  - id: runChuhaijiangTiktokVideoReviews
    intent: Get reviews for a TikTok video
    question: What do viewers say about a TikTok video?
  - id: runChuhaijiangTiktokVideoRelatedProducts
    intent: List products in a TikTok video
    question: Which products are featured in a TikTok video?
  - id: runChuhaijiangTiktokVideoDetail
    intent: Get a TikTok video's detail
    question: How do I see the full detail of a TikTok video?
  phrasing_ops: 54
  slug: nexscope-tiktok-social-commerce-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: Dedicated video generation APIs with one fixed model per endpoint.
  name: Nexscope Ecommerce Data and Creative APIs Video Generation Models API
  phrasing_intents:
  - id: runSeedance20VideoGeneration
    intent: Generate a Seedance 2.0 video from a single image
    question: Can I generate Seedance 2.0 videos no longer than 15 seconds?
  - id: runSeedance20FastVideoGeneration
    intent: Generate a fast Seedance 2.0 video
    question: How fast is the fast Seedance 2.0 video skill?
  - id: runSeedance20MiniVideoGeneration
    intent: Generate a compact Seedance 2.0 Mini video
    question: Can the Seedance 2.0 Mini skill take a reference video instead of images?
  - id: runSeedance25VideoGeneration
    intent: Generate a Seedance 2.5 video
    question: Can the Seedance 2.5 video skill take more than 10 reference images?
  - id: runKling26VideoGeneration
    intent: Generate a Kling 2.6 video from a first and last frame
    question: Can I make a Kling 2.6 video from a first and final frame?
  - id: runKling3OmniVideoGeneration
    intent: Generate a Kling 3 Omni video from a first and last frame
    question: Can I make a Kling 3 Omni video from a first and final frame?
  - id: runWan26VideoGeneration
    intent: Generate a Wan 2.6 video from one image
    question: How long can a Wan 2.6 video be?
  - id: runHailuo23VideoGeneration
    intent: Generate a Hailuo 2.3 video from a primary image
    question: Can I make a Hailuo 2.3 video from a single reference image?
  phrasing_ops: 12
  slug: nexscope-video-generation-models-api
- baseURL: https://api.nexscope.ai
  baseurl_source: declared
  description: The Walmart Marketplace Intelligence API from Nexscope Ecommerce Data and Creative APIs — 3 operation(s) for walmart marketplace intelligence.
  name: Nexscope Ecommerce Data and Creative APIs Walmart Marketplace Intelligence API
  phrasing_intents:
  - id: runWalmartCategoryMarket
    intent: Research a Walmart category
    question: What are the top-selling products in a Walmart category?
  - id: runWalmartKeywordResearch
    intent: Research Walmart keywords for a product
    question: What are the best keywords to rank for a Walmart product?
  - id: runWalmartProductAnalysis
    intent: Analyze a Walmart product
    question: How is a product performing in Walmart search?
  phrasing_ops: 3
  slug: nexscope-walmart-marketplace-intelligence-api
artifact_total: 30
common:
- group: commercial
  href: https://artifacts.apis.io/nexscope/plans/nexscope-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexscope-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nexscope/rate-limits/nexscope-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexscope-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/nexscope/capabilities/nexscope-capability-edges.yml
  title: Nexscope Ecommerce Data and Creative APIs Business Capability Map
  type: CapabilityMap
  url: capabilities/nexscope-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nexscope/overlays/nexscope-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexscope-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nexscope/mcp/nexscope-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexscope-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nexscope/security/nexscope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexscope-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nexscope/authentication/nexscope-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexscope-authentication.yml
- group: build
  href: https://artifacts.apis.io/nexscope/packages/nexscope-packages.yml
  title: ''
  type: Packages
  url: packages/nexscope-packages.yml
- group: build
  href: https://artifacts.apis.io/nexscope/packages/nexscope-packages.yml
  title: ''
  type: SDKs
  url: packages/nexscope-packages.yml
- group: agent
  href: https://artifacts.apis.io/nexscope/llms/nexscope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexscope-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexscope/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nexscope.ai/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.nexscope.ai/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nexscope.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.nexscope.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nexscope-ai
- group: start
  title: ''
  type: SignUp
  url: https://www.nexscope.ai/seller/api-access
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexscope.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexscope.ai/privacy
- group: company
  title: ''
  type: Website
  url: https://www.nexscope.ai
- group: commercial
  href: https://artifacts.apis.io/nexscope/terms/nexscope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexscope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexscope/privacy/nexscope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexscope-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexscope/eligibility/nexscope-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexscope-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexscope/ai-preferences/nexscope-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexscope-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexscope/data-license/nexscope-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexscope-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nexscope-ai/eCommerce-Skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nexscope-ai/Amazon-Skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nexscope-ai/nexscope-ecommerce-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nexscope-ai/ecommerce-seo-geo-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nexscope-ai/cursor-nexscope-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nexscope-ai/nexscope-cli
created: '2026-09-16'
description: Nexscope is an ecommerce data and creative-AI platform for marketplace sellers. Its public REST + MCP surface exposes 225 skill operations spanning Amazon marketplace intelligence, keyword and search-demand research, TikTok/social commerce, Temu, Shopify, Etsy, Ozon, eBay, Shopee and 1688 data, patent/IP risk, and creative generation (studio product images, background removal, virtual try-on, and short-form product video) across model families such as Seedream, Seedance, Kling, Wan and GPT-Image. Authentication is a bearer Nexscope API key and usage is credit-based; data skills return synchronously while creative skills run as pollable async tasks. The same catalog is exposed to AI agents over a remote MCP endpoint.
finops:
- has_sources: true
  method: derived
  name: Nexscope Ecommerce Data and Creative APIs Finops
  primary_unit: credits
  service_category: ''
  slug: nexscope-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Official remote MCP server exposing Nexscope's ecommerce data and creative skills to AI agents (Claude, ChatGPT, others). Implements JSON-RPC 2.0 (initialize, tools/list, tools/call) over HTTPS. The t
  name: Nexscope MCP Server
  slug: nexscope-mcp-server
modified: '2026-09-16'
name: Nexscope Ecommerce Data and Creative APIs
nav: Providers
network: true
overview: 'Nexscope Ecommerce Data and Creative APIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including 1688 Sourcing API, Amazon Advertising API, Amazon Marketplace Intelligence API, and 17 more. Tagged areas include E-Commerce, Data, Creative, Artificial Intelligence, and Marketplace Intelligence.


  The Nexscope Ecommerce Data and Creative APIs catalog on APIs.io includes 1 Spectral governance ruleset.


  Nexscope Ecommerce Data and Creative APIs'' developer surface includes authentication, documentation, pricing, engineering blog, signup flow, and 26 more developer resources.'
plans:
- name: Nexscope Ecommerce Data and Creative APIs Plans Pricing
  plan_count: 5
  slug: nexscope-plans-pricing
- name: Nexscope Ecommerce Data and Creative APIs Price Estimates
  plan_count: 0
  slug: nexscope-price-estimates
random_paper: 29
rate_limits:
- limit_count: 1
  name: Nexscope Ecommerce Data and Creative APIs Rate Limits
  slug: nexscope-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Nexscope Ecommerce Data and Creative APIs API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 3
  slug: nexscope-rules
score:
  band: strong
  composite: 56.9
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
    base: 53.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.92
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 13.6
    contract_quality: 60.7
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 56.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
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
screenshot: https://apis.io/screenshots/nexscope/nexscope-2026-10-11T111548.png
security:
- kind: authentication
  name: Nexscope Ecommerce Data and Creative APIs Authentication
  slug: nexscope-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nexscope Ecommerce Data and Creative APIs Domain Security
  slug: nexscope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: nexscope-amazon-keyword-opportunity
  slug: nexscope-amazon-keyword-opportunity
  url: https://artifacts.apis.io/nexscope/skills/nexscope-amazon-keyword-opportunity.md
- name: nexscope-product-creative-generation
  slug: nexscope-product-creative-generation
  url: https://artifacts.apis.io/nexscope/skills/nexscope-product-creative-generation.md
slug: nexscope
tags:
- E-Commerce
- Data
- Creative
- Artificial Intelligence
- Marketplace Intelligence
- Amazon
- TikTok
- Keyword Research
- Image Generation
- Video Generation
- MCP
website: https://www.nexscope.ai
---
