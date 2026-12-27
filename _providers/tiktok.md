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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: TikTok Agentic Access
  operation_count: 37
  slug: tiktok-agentic-access
  summary_line: 37 operations · 14 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://business-api.tiktok.com
  baseurl_source: declared
  description: Ad group (ad set) management
  name: TikTok Ad Groups API
  phrasing_intents:
  - id: getAdGroups
    intent: List ad groups in a campaign
    question: Which ad groups belong to a campaign?
  - id: createAdGroup
    intent: Create an ad group
    question: How do I create a new ad group inside a campaign?
  phrasing_ops: 2
  slug: tiktok-ad-groups-api
- baseURL: https://business-api.tiktok.com
  baseurl_source: declared
  description: Individual ad management
  name: TikTok Ads API
  phrasing_intents:
  - id: getAds
    intent: List an ad group's ads
    question: Which ads are running in one ad group?
  - id: createAd
    intent: Create an ad in an ad group
    question: How do I create a new ad inside an ad group?
  phrasing_ops: 2
  slug: tiktok-ads-api
- baseURL: https://business-api.tiktok.com
  baseurl_source: declared
  description: Custom audience management
  name: TikTok Audiences API
  phrasing_intents:
  - id: listCustomAudiences
    intent: List custom audiences
    question: Which custom audiences have I uploaded for my TikTok ads?
  phrasing_ops: 1
  slug: tiktok-audiences-api
- baseURL: https://business-api.tiktok.com
  baseurl_source: declared
  description: Advertising campaign management
  name: TikTok Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List advertising campaigns
    question: Which ad campaigns are running on my advertiser account?
  - id: createCampaign
    intent: Create an ad campaign
    question: How do I launch a new advertising campaign?
  - id: updateCampaign
    intent: Pause, rename or change a campaign
    question: Can I pause an ad campaign without deleting it?
  phrasing_ops: 3
  slug: tiktok-campaigns-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: User data export operations
  name: TikTok Data Portability API
  phrasing_intents:
  - id: createDataPortabilityTask
    intent: Request a data export
    question: How do I export my TikTok activity and videos to another service?
  - id: getDataPortabilityTaskStatus
    intent: Check a data export task
    question: Has my data export finished?
  phrasing_ops: 2
  slug: tiktok-data-portability-api
- baseURL: https://open-api.tiktokglobalshop.com
  baseurl_source: contract
  description: Settlement and financial reporting
  name: TikTok Finance API
  phrasing_intents:
  - id: listPayments
    intent: List payment settlement records
    question: How do I see the settlement payments for my TikTok Shop?
  phrasing_ops: 1
  slug: tiktok-finance-api
- baseURL: https://open-api.tiktokglobalshop.com
  baseurl_source: contract
  description: Shipping and logistics operations
  name: TikTok Logistics API
  phrasing_intents:
  - id: getShippingDocument
    intent: Get a shipping label or packing slip
    question: How do I print a shipping label for an order?
  phrasing_ops: 1
  slug: tiktok-logistics-api
- baseURL: https://open-api.tiktokglobalshop.com
  baseurl_source: contract
  description: Order management and fulfillment
  name: TikTok Orders API
  phrasing_intents:
  - id: listOrders
    intent: List orders in a TikTok Shop
    question: What orders have I received on my TikTok Shop?
  - id: getOrder
    intent: Get a TikTok Shop order
    question: How do I see the full details of one order?
  phrasing_ops: 2
  slug: tiktok-orders-api
- baseURL: https://open-api.tiktokglobalshop.com
  baseurl_source: contract
  description: Product catalog management
  name: TikTok Products API
  phrasing_intents:
  - id: listProducts
    intent: List products in the shop catalog
    question: Which products are in my TikTok Shop catalog?
  - id: getProduct
    intent: Get a product's details
    question: What are the details of one product in my shop?
  - id: updateProduct
    intent: Update a product's details
    question: How do I change the name or description of a product?
  - id: uploadProductFile
    intent: Upload images or video for products
    question: How do I upload product images or videos?
  phrasing_ops: 4
  slug: tiktok-products-api
- baseURL: https://business-api.tiktok.com
  baseurl_source: declared
  description: Campaign performance reporting
  name: TikTok Reporting API
  phrasing_intents:
  - id: getReport
    intent: Get an advertising performance report
    question: How do I pull daily ad spend and clicks for my campaigns?
  phrasing_ops: 1
  slug: tiktok-reporting-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: OAuth 2.0 authorization and token management
  name: TikTok OAuth API
  phrasing_intents:
  - id: exchangeToken
    intent: Exchange an OAuth code for tokens
    question: How do I turn the authorization code from the OAuth redirect into an access token?
  - id: refreshToken
    intent: Refresh an expired access token
    question: Can I get a new access token once the old one expires?
  - id: revokeToken
    intent: Revoke a user's access token
    question: How do I end a user's authorized session with my app?
  phrasing_ops: 3
  slug: tiktok-oauth-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: Video publishing operations
  name: TikTok Post API
  phrasing_intents:
  - id: initVideoPublish
    intent: Start a video upload or direct post
    question: How do I upload a video file to a TikTok account?
  - id: getPublishStatus
    intent: Check a video publish job's status
    question: Has my video upload finished processing?
  - id: initInboxVideoUpload
    intent: Start an inbox draft video upload
    question: Can I upload a video to a user's TikTok inbox as a draft?
  - id: queryCreatorInfo
    intent: Get a creator's posting settings
    question: What privacy levels and comment settings does my TikTok account allow?
  phrasing_ops: 4
  slug: tiktok-post-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: Comment data operations
  name: TikTok Research Comments API
  phrasing_intents:
  - id: listVideoComments
    intent: List comments on a video
    question: How do I get every comment on a TikTok video?
  phrasing_ops: 1
  slug: tiktok-research-comments-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: Social graph data
  name: TikTok Research Social API
  phrasing_intents:
  - id: listUserFollowers
    intent: List a user's followers
    question: Who is following a particular TikTok user?
  - id: listUserFollowing
    intent: List accounts a user follows
    question: Which accounts does a given TikTok user follow?
  phrasing_ops: 2
  slug: tiktok-research-social-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: User information for research
  name: TikTok Research Users API
  phrasing_intents:
  - id: queryResearchUserInfo
    intent: Get public information about a TikTok user
    question: How many followers does a TikTok creator have?
  phrasing_ops: 1
  slug: tiktok-research-users-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: Video search and query operations
  name: TikTok Research Videos API
  phrasing_intents:
  - id: queryResearchVideos
    intent: Search public videos with boolean queries
    question: How do I find public videos matching keywords and hashtags in a date range?
  - id: listUserLikedVideos
    intent: List videos a user liked
    question: Which videos has a given user liked?
  - id: listUserPinnedVideos
    intent: List videos a user pinned
    question: What videos has a user pinned to their profile?
  - id: listUserRepostedVideos
    intent: List videos a user reposted
    question: Which videos has a user reposted?
  phrasing_ops: 4
  slug: tiktok-research-videos-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: User profile information
  name: TikTok User API
  phrasing_intents:
  - id: getUserInfo
    intent: Get a TikTok user's profile info
    question: How do I get a TikTok user's display name and bio?
  phrasing_ops: 1
  slug: tiktok-user-api
- baseURL: https://open.tiktokapis.com
  baseurl_source: contract
  description: Video metadata and management
  name: TikTok Video API
  phrasing_intents:
  - id: listVideos
    intent: List a user's most recent public videos
    question: What are the most recently uploaded public videos of a TikTok user?
  - id: queryVideos
    intent: Get metadata for specific videos
    question: How do I refresh the cover image URL TTL for my videos?
  phrasing_ops: 2
  slug: tiktok-video-api
artifact_total: 102
collections:
- collection_type: postman
  name: TikTok API for Business Ad Groups API
  slug: postman-tiktok-ad-groups-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Ads API
  slug: postman-tiktok-ads-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Audiences API
  slug: postman-tiktok-audiences-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Campaigns API
  slug: postman-tiktok-campaigns-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Data Portability API
  slug: postman-tiktok-data-portability-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Finance API
  slug: postman-tiktok-finance-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Logistics API
  slug: postman-tiktok-logistics-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Orders API
  slug: postman-tiktok-orders-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Products API
  slug: postman-tiktok-products-api
- collection_type: postman
  name: TikTok API for Business Ad Groups Reporting API
  slug: postman-tiktok-reporting-api
- collection_type: open
  name: TikTok API for Business Ad Groups API
  slug: open-tiktok-ad-groups-api
- collection_type: open
  name: TikTok API for Business Ad Groups Ads API
  slug: open-tiktok-ads-api
- collection_type: open
  name: TikTok API for Business Ad Groups Audiences API
  slug: open-tiktok-audiences-api
- collection_type: open
  name: TikTok API for Business
  slug: open-tiktok-business
- collection_type: open
  name: TikTok API for Business Ad Groups Campaigns API
  slug: open-tiktok-campaigns-api
- collection_type: open
  name: TikTok API for Business Ad Groups Data Portability API
  slug: open-tiktok-data-portability-api
- collection_type: open
  name: TikTok Data Portability API
  slug: open-tiktok-data-portability
- collection_type: open
  name: TikTok API for Business Ad Groups Finance API
  slug: open-tiktok-finance-api
- collection_type: open
  name: TikTok API for Business Ad Groups Logistics API
  slug: open-tiktok-logistics-api
- collection_type: open
  name: TikTok API for Business Ad Groups Orders API
  slug: open-tiktok-orders-api
- collection_type: open
  name: TikTok API for Business Ad Groups Products API
  slug: open-tiktok-products-api
- collection_type: open
  name: TikTok API for Business Ad Groups Reporting API
  slug: open-tiktok-reporting-api
- collection_type: open
  name: TikTok Shop API
  slug: open-tiktok-shop
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiktok.com/legal/privacy-p
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiktok.com/legal/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://www.tiktok.com/business/en/blog
- group: design
  href: https://artifacts.apis.io/tiktok/rules/tiktok-rules.yml
  title: ''
  type: Spectral
  url: rules/tiktok-rules.yml
- group: design
  href: https://artifacts.apis.io/tiktok/rules/tiktok-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tiktok-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tiktok/json-ld/tiktok-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiktok-context.jsonld
- group: design
  href: https://artifacts.apis.io/tiktok/vocabulary/tiktok-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tiktok-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tiktok/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tiktok/data-model/tiktok-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiktok-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tiktok/changelog/tiktok-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tiktok-changelog.yml
- group: design
  href: https://artifacts.apis.io/tiktok/conventions/tiktok-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiktok-conventions.yml
- group: design
  href: https://artifacts.apis.io/tiktok/errors/tiktok-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiktok-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tiktok/conformance/tiktok-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiktok-conformance.yml
- group: other
  href: https://artifacts.apis.io/tiktok/overlays/tiktok-ad-groups-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tiktok-ad-groups-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tiktok/llms/tiktok-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiktok-llms.txt
- group: agent
  href: https://artifacts.apis.io/tiktok/well-known/tiktok-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiktok-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiktok/hosts/tiktok-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiktok-hosts.yml
- group: build
  href: https://artifacts.apis.io/tiktok/integrations/tiktok-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tiktok-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tiktok/vendors/tiktok-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tiktok-vendors.yml
- group: build
  href: https://artifacts.apis.io/tiktok/packages/tiktok-packages.yml
  title: ''
  type: Packages
  url: packages/tiktok-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tiktok/plans/tiktok-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiktok-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tiktok/rate-limits/tiktok-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiktok-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiktok/finops/tiktok-finops.yml
  title: ''
  type: FinOps
  url: finops/tiktok-finops.yml
- group: other
  href: https://artifacts.apis.io/tiktok/capabilities/tiktok-capability-edges.yml
  title: TikTok Business Capability Map
  type: CapabilityMap
  url: capabilities/tiktok-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tiktok/overview
- group: agent
  href: https://artifacts.apis.io/tiktok/agentic-access/tiktok-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tiktok-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tiktok/security/tiktok-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiktok-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tiktok/authentication/tiktok-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiktok-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiktok
- group: company
  title: ''
  type: Website
  url: https://www.tiktok.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.tiktok.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tiktok.com/doc/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tiktok.com/doc/overview
- group: start
  title: ''
  type: Business API Portal
  url: https://business-api.tiktok.com/portal
- group: start
  title: ''
  type: Shop Partner Portal
  url: https://partner.tiktokshop.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.tiktok.com/doc/login-kit-manage-user-access-tokens
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tiktok
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tiktok/tiktok-business-api-sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.tiktok.com/doc/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tiktok.com/
- group: start
  title: ''
  type: Signup
  url: https://developers.tiktok.com/
- group: start
  title: ''
  type: Login
  url: https://developers.tiktok.com/login
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tiktok/effect-house-agent-plugins
created: '2025-08-14'
description: TikTok is the world’s leading destination for short-form mobile videos, empowering creators and audiences to share moments that matter. The platform offers developers a suite of REST APIs covering advertising, e-commerce, content discovery, and data portability. Key products include the TikTok API for Business for ad campaign management, the TikTok Shop API for seller product and order handling, and the Data Portability API for user data export, enabling integration of TikTok’s services into third‑party applications and services.
examples:
- key_count: 2
  name: TikTok Business Getcampaigns Example
  slug: tiktok-business-getCampaigns-example
- key_count: 2
  name: TikTok Shop Listorders Example
  slug: tiktok-shop-listOrders-example
finops:
- has_sources: true
  method: generated
  name: TikTok Finops
  primary_unit: ''
  service_category: Social Platform APIs
  slug: tiktok-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tiktok.png
json_schemas:
- name: AdCreateRequest
  property_count: 5
  slug: tiktok-ad-create-request
- name: AdGroupCreateRequest
  property_count: 6
  slug: tiktok-ad-group-create-request
- name: AdGroupListResponse
  property_count: 3
  slug: tiktok-ad-group-list-response
- name: AdListResponse
  property_count: 3
  slug: tiktok-ad-list-response
- name: AudienceListResponse
  property_count: 3
  slug: tiktok-audience-list-response
- name: CampaignCreateRequest
  property_count: 5
  slug: tiktok-campaign-create-request
- name: CampaignCreateResponse
  property_count: 3
  slug: tiktok-campaign-create-response
- name: CampaignListResponse
  property_count: 3
  slug: tiktok-campaign-list-response
- name: TikTok Campaign
  property_count: 9
  slug: tiktok-campaign
- name: CampaignUpdateRequest
  property_count: 5
  slug: tiktok-campaign-update-request
- name: CommentListRequest
  property_count: 3
  slug: tiktok-comment-list-request
- name: CommentListResponse
  property_count: 2
  slug: tiktok-comment-list-response
- name: CreatorInfoResponse
  property_count: 2
  slug: tiktok-creator-info-response
- name: DataPortabilityTaskRequest
  property_count: 1
  slug: tiktok-data-portability-task-request
- name: DataPortabilityTaskResponse
  property_count: 2
  slug: tiktok-data-portability-task-response
- name: FileUploadResponse
  property_count: 3
  slug: tiktok-file-upload-response
- name: GenericResponse
  property_count: 3
  slug: tiktok-generic-response
- name: InboxVideoInitRequest
  property_count: 1
  slug: tiktok-inbox-video-init-request
- name: OrderDetailResponse
  property_count: 3
  slug: tiktok-order-detail-response
- name: OrderListResponse
  property_count: 3
  slug: tiktok-order-list-response
- name: TikTok Shop Order
  property_count: 7
  slug: tiktok-order
- name: PaymentListResponse
  property_count: 3
  slug: tiktok-payment-list-response
- name: ProductDetailResponse
  property_count: 3
  slug: tiktok-product-detail-response
- name: ProductListResponse
  property_count: 3
  slug: tiktok-product-list-response
- name: ProductUpdateRequest
  property_count: 3
  slug: tiktok-product-update-request
- name: PublishStatusRequest
  property_count: 1
  slug: tiktok-publish-status-request
- name: PublishStatusResponse
  property_count: 2
  slug: tiktok-publish-status-response
- name: RefreshTokenRequest
  property_count: 4
  slug: tiktok-refresh-token-request
- name: ReportResponse
  property_count: 3
  slug: tiktok-report-response
- name: ResearchUserInfoResponse
  property_count: 2
  slug: tiktok-research-user-info-response
- name: RevokeTokenRequest
  property_count: 3
  slug: tiktok-revoke-token-request
- name: RevokeTokenResponse
  property_count: 3
  slug: tiktok-revoke-token-response
- name: ShippingDocumentResponse
  property_count: 3
  slug: tiktok-shipping-document-response
- name: SocialListRequest
  property_count: 3
  slug: tiktok-social-list-request
- name: SocialListResponse
  property_count: 2
  slug: tiktok-social-list-response
- name: TaskStatusResponse
  property_count: 2
  slug: tiktok-task-status-response
- name: TokenRequest
  property_count: 5
  slug: tiktok-token-request
- name: TokenResponse
  property_count: 7
  slug: tiktok-token-response
- name: UserInfoRequest
  property_count: 1
  slug: tiktok-user-info-request
- name: UserInfoResponse
  property_count: 2
  slug: tiktok-user-info-response
- name: VideoInitRequest
  property_count: 2
  slug: tiktok-video-init-request
- name: VideoInitResponse
  property_count: 2
  slug: tiktok-video-init-response
- name: VideoListRequest
  property_count: 2
  slug: tiktok-video-list-request
- name: VideoListResponse
  property_count: 2
  slug: tiktok-video-list-response
- name: VideoQueryRequest
  property_count: 6
  slug: tiktok-video-query-request
- name: VideoQueryResponse
  property_count: 2
  slug: tiktok-video-query-response
json_structures:
- name: TikTok Campaign Structure
  property_count: 0
  slug: tiktok-campaign-structure
jsonld:
- class_count: 14
  name: Tiktok Context
  property_count: 0
  slug: tiktok-context
layout: provider
modified: '2026-05-19'
name: TikTok
nav: Providers
network: true
overview: 'TikTok publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Ad Groups API, Ads API, Audiences API, and 15 more. Tagged areas include TikTok, Advertising, Commerce, Content, and E-Commerce.


  The TikTok catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TikTok''s developer surface includes engineering blog, changelog, authentication, developer portal, documentation, getting-started guide, signup flow, and 36 more developer resources.'
plans:
- name: TikTok Plans Pricing
  plan_count: 4
  slug: tiktok-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: TikTok Rate Limits
  slug: tiktok-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TikTok — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tiktok-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: TikTok API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 2
  slug: tiktok-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.53
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 70.1
    developer_ergonomics: 51.7
    discoverability: 71.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tiktok/tiktok-2026-06-20T195349.png
security:
- kind: authentication
  name: TikTok Authentication
  slug: tiktok-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: TikTok Domain Security
  slug: tiktok-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: tiktok-ad-groups-create-and-retrieve
  slug: tiktok-ad-groups-create-and-retrieve
  url: https://artifacts.apis.io/tiktok/skills/tiktok-ad-groups-create-and-retrieve.md
- name: tiktok-post-video
  slug: tiktok-post-video
  url: https://artifacts.apis.io/tiktok/skills/tiktok-post-video.md
- name: tiktok-video-retrieve
  slug: tiktok-video-retrieve
  url: https://artifacts.apis.io/tiktok/skills/tiktok-video-retrieve.md
slug: tiktok
tags:
- TikTok
- Advertising
- Commerce
- Content
- E-Commerce
- Social Media
- Video
website: https://www.tiktok.com/
---
