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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Facebook Business Manager Agentic Access
  operation_count: 33
  slug: facebook-business-manager-agentic-access
  summary_line: 33 operations · 17 acting
api_count: 2
apis:
- description: Send web and offline events directly to Facebook for improved tracking and attribution.
  name: Facebook Conversions API
  slug: facebook-conversions-api
- description: Manage business assets including pixels, catalogs, and custom audiences.
  name: Facebook Business Asset API
  slug: facebook-business-asset-api
- description: Manage Instagram Business and Creator accounts through Business Manager.
  name: Facebook Instagram API
  slug: facebook-instagram-api
- description: Access performance metrics and analytics data for Facebook Pages, ad campaigns, and content. The Insights API provides detailed reporting on engagement, reach, impressions, and audience demographics f
  name: Facebook Insights API
  slug: facebook-insights-api
- description: Build conversational experiences on the Messenger platform. The Messenger Platform API enables businesses to send and receive messages, create automated bots, manage customer interactions, and integra
  name: Facebook Messenger Platform API
  slug: facebook-messenger-platform-api
- description: Create and manage product catalogs for use in dynamic ads, shops, and commerce experiences across Meta platforms. The Catalog API allows businesses to upload product information, manage inventory feed
  name: Facebook Catalog API
  slug: facebook-catalog-api
- description: Stream live video content directly to Facebook Pages, user profiles, and groups. The Live Video API enables scheduling broadcasts, managing live streams, interacting with audiences through comments, a
  name: Facebook Live Video API
  slug: facebook-live-video-api
- description: Publish content, manage replies, and retrieve analytics on the Threads platform. The Threads API provides programmatic access for creating text posts, sharing media, managing conversations, and access
  name: Facebook Threads API
  slug: facebook-threads-api
- description: 'Send and receive messages, manage business profiles, and automate customer communications through the WhatsApp Business Platform. The Cloud API enables businesses to integrate WhatsApp messaging into '
  name: Facebook WhatsApp Business Platform API
  slug: facebook-whatsapp-business-platform-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Manage advertising accounts including settings, spend limits, and account-level configurations.
  name: Facebook Business Manager Ad Accounts API
  phrasing_intents:
  - id: getAdAccount
    intent: Look up an ad account's settings and status
    question: What is the spending limit and status on my Facebook ad account?
  phrasing_ops: 1
  slug: facebook-business-manager-ad-accounts-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Manage ad creative content including images, videos, copy, and call-to-action configurations.
  name: Facebook Business Manager Ad Creatives API
  phrasing_intents:
  - id: listAdCreatives
    intent: List the ad creatives in an ad account
    question: Which ad creatives already exist in my ad account?
  - id: createAdCreative
    intent: Create an ad creative with copy and a call to action
    question: How do I build a new ad creative with my image, headline and button?
  phrasing_ops: 2
  slug: facebook-business-manager-ad-creatives-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Upload and manage images used in ad creatives.
  name: Facebook Business Manager Ad Images API
  phrasing_intents:
  - id: uploadAdImage
    intent: Upload an image to the ad account image library
    question: Can I add an image to my ad account's library so creatives can use it?
  phrasing_ops: 1
  slug: facebook-business-manager-ad-images-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Manage ad sets within campaigns, including targeting, budgets, scheduling, and optimization goals.
  name: Facebook Business Manager Ad Sets API
  phrasing_intents:
  - id: listAdSets
    intent: List the ad sets in an ad account
    question: Which ad sets are in my ad account and what budgets do they have?
  - id: createAdSet
    intent: Create an ad set with targeting and budget
    question: How do I set up a new ad set under an existing campaign?
  - id: getAdSet
    intent: Get one ad set's targeting and budget
    question: What targeting and bid settings does this particular ad set use?
  - id: updateAdSet
    intent: Change an existing ad set's budget, targeting or status
    question: Can I raise the daily budget on an ad set that's already running?
  phrasing_ops: 4
  slug: facebook-business-manager-ad-sets-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Manage individual ads within ad sets, including creative associations and status.
  name: Facebook Business Manager Ads API
  phrasing_intents:
  - id: listAds
    intent: List the ads in an ad account
    question: Which ads are running in my ad account and which creative does each use?
  - id: createAd
    intent: Create an ad from a creative in an ad set
    question: How do I put an existing creative live as an ad inside an ad set?
  - id: getAd
    intent: Get one ad's creative and status
    question: What creative and status does a specific ad have?
  phrasing_ops: 3
  slug: facebook-business-manager-ads-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Manage advertising campaigns including creation, updating, and status management.
  name: Facebook Business Manager Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List the campaigns in an ad account
    question: Which campaigns are in my ad account right now?
  - id: createCampaign
    intent: Create an advertising campaign
    question: 'What do I need to launch a new campaign: name, objective and status?'
  - id: getCampaign
    intent: Get one campaign's objective and status
    question: What objective and status does a particular campaign have?
  - id: updateCampaign
    intent: Rename, pause or rebudget a campaign
    question: Can I pause a campaign that's already running?
  - id: deleteCampaign
    intent: Delete a campaign so it stops serving
    question: What happens to a campaign's ads when I delete it?
  phrasing_ops: 5
  slug: facebook-business-manager-campaigns-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Manage comments on Page posts including reading, replying, and moderating.
  name: Facebook Business Manager Comments API
  phrasing_intents:
  - id: getPostComments
    intent: Read the comments on a Page post
    question: What are people saying in the comments on my Page post?
  - id: createComment
    intent: Reply to a Page post as the Page
    question: Can my Page reply in the comments of its own post?
  - id: deleteComment
    intent: Delete a comment from a Page post
    question: Can I remove a spam comment left on my Page's post?
  phrasing_ops: 3
  slug: facebook-business-manager-comments-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Create and manage custom audiences for ad targeting based on customer data, website visitors, or app users.
  name: Facebook Business Manager Custom Audiences API
  phrasing_intents:
  - id: listCustomAudiences
    intent: List an ad account's custom audiences
    question: Which custom audiences have I built in my ad account and roughly how big are they?
  - id: createCustomAudience
    intent: Create a custom or lookalike audience
    question: How do I make a lookalike audience for ad targeting?
  phrasing_ops: 2
  slug: facebook-business-manager-custom-audiences-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Retrieve performance metrics and analytics data for campaigns, ad sets, and ads.
  name: Facebook Business Manager Insights API
  phrasing_intents:
  - id: getAdAccountInsights
    intent: Report ad performance across an ad account
    question: How is my whole ad account performing this month?
  - id: getCampaignInsights
    intent: Report one campaign's performance
    question: How many clicks and how much spend has a single campaign generated?
  phrasing_ops: 2
  slug: facebook-business-manager-insights-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Retrieve analytics and engagement metrics for a Facebook Page.
  name: Facebook Business Manager Page Insights API
  phrasing_intents:
  - id: getPageInsights
    intent: Get reach and engagement metrics for a Page
    question: What reach and engagement did my Facebook Page get last week?
  phrasing_ops: 1
  slug: facebook-business-manager-page-insights-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Retrieve and manage Facebook Page settings, information, and metadata.
  name: Facebook Business Manager Pages API
  phrasing_intents:
  - id: getPage
    intent: Look up a Page's profile and fan count
    question: What category and fan count does a given Facebook Page have?
  - id: subscribePageApp
    intent: Subscribe my app to a Page's webhooks
    question: Can my app receive real-time webhook updates when a Page gets new messages?
  phrasing_ops: 2
  slug: facebook-business-manager-pages-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Upload and manage photos on a Facebook Page.
  name: Facebook Business Manager Photos API
  phrasing_intents:
  - id: uploadPagePhoto
    intent: Upload a photo to a Page
    question: Can I add a photo to my Page from a URL?
  phrasing_ops: 1
  slug: facebook-business-manager-photos-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Create, read, update, and delete posts on a Facebook Page feed.
  name: Facebook Business Manager Posts API
  phrasing_intents:
  - id: getPageFeed
    intent: Read the posts on a Page's feed
    question: What has been posted on my Page recently?
  - id: createPagePost
    intent: Publish or schedule a post on a Page
    question: Can I schedule a Page post for next week instead of publishing now?
  - id: getPost
    intent: Get one post's content and engagement
    question: How many reactions did a specific post get?
  - id: updatePost
    intent: Edit the text of a published post
    question: Can I fix a typo in a post that's already published?
  - id: deletePost
    intent: Delete a post from a Page
    question: Can I take down a post from my Page for good?
  phrasing_ops: 5
  slug: facebook-business-manager-posts-api
- baseURL: https://graph.facebook.com/v25.0
  baseurl_source: declared
  description: Upload and manage videos on a Facebook Page.
  name: Facebook Business Manager Videos API
  phrasing_intents:
  - id: uploadPageVideo
    intent: Upload a video to a Page
    question: Can I post a video to my Page from a file URL?
  phrasing_ops: 1
  slug: facebook-business-manager-videos-api
artifact_total: 101
asyncapis:
- description: ''
  name: Facebook Business Manager Webhooks
  slug: facebook-business-manager-webhooks
collections:
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts API
  slug: postman-facebook-business-manager-ad-accounts-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Ad Creatives API
  slug: postman-facebook-business-manager-ad-creatives-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Ad Images API
  slug: postman-facebook-business-manager-ad-images-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Ad Sets API
  slug: postman-facebook-business-manager-ad-sets-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Ads API
  slug: postman-facebook-business-manager-ads-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Campaigns API
  slug: postman-facebook-business-manager-campaigns-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Comments API
  slug: postman-facebook-business-manager-comments-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Custom Audiences API
  slug: postman-facebook-business-manager-custom-audiences-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Insights API
  slug: postman-facebook-business-manager-insights-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Page Insights API
  slug: postman-facebook-business-manager-page-insights-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Pages API
  slug: postman-facebook-business-manager-pages-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Photos API
  slug: postman-facebook-business-manager-photos-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Posts API
  slug: postman-facebook-business-manager-posts-api
- collection_type: postman
  name: Facebook Business Manager Facebook Marketing Ad Accounts Videos API
  slug: postman-facebook-business-manager-videos-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts API
  slug: open-facebook-business-manager-ad-accounts-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Ad Creatives API
  slug: open-facebook-business-manager-ad-creatives-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Ad Images API
  slug: open-facebook-business-manager-ad-images-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Ad Sets API
  slug: open-facebook-business-manager-ad-sets-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Ads API
  slug: open-facebook-business-manager-ads-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Campaigns API
  slug: open-facebook-business-manager-campaigns-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Comments API
  slug: open-facebook-business-manager-comments-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Custom Audiences API
  slug: open-facebook-business-manager-custom-audiences-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Insights API
  slug: open-facebook-business-manager-insights-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Page Insights API
  slug: open-facebook-business-manager-page-insights-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Pages API
  slug: open-facebook-business-manager-pages-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Photos API
  slug: open-facebook-business-manager-photos-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Posts API
  slug: open-facebook-business-manager-posts-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing Ad Accounts Videos API
  slug: open-facebook-business-manager-videos-api
- collection_type: open
  name: Facebook Business Manager Facebook Marketing API
  slug: open-facebook-marketing
- collection_type: open
  name: Facebook Business Manager Facebook Pages API
  slug: open-facebook-pages
common:
- group: commercial
  href: https://artifacts.apis.io/facebook-business-manager/finops/facebook-business-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/facebook-business-manager-finops.yml
- group: other
  href: https://artifacts.apis.io/facebook-business-manager/capabilities/facebook-business-manager-capability-edges.yml
  title: Facebook Business Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/facebook-business-manager-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/facebook-business-manager/overview
- group: agent
  href: https://artifacts.apis.io/facebook-business-manager/agentic-access/facebook-business-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/facebook-business-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/facebook-business-manager/security/facebook-business-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/facebook-business-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/facebook-business-manager/security/facebook-business-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facebook-business-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/facebook-business-manager/authentication/facebook-business-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facebook-business-manager-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.facebook.com
- group: start
  title: ''
  type: Console
  url: https://developers.facebook.com/apps
- group: other
  title: ''
  type: Business Manager
  url: https://business.facebook.com
- group: operate
  title: ''
  type: Support
  url: https://developers.facebook.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://metastatus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.facebook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facebook.com/privacy/explanation
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.facebook.com/docs/development/create-an-app
- group: docs
  title: ''
  type: Documentation
  url: https://developers.facebook.com/docs
- group: auth
  title: ''
  type: Authentication
  url: https://developers.facebook.com/docs/facebook-login/guides/access-tokens
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.facebook.com/docs/graph-api/overview/rate-limiting
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.facebook.com/docs/graph-api/changelog
- group: company
  title: ''
  type: Blog
  url: https://developers.meta.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.meta.com
- group: start
  title: ''
  type: Signup
  url: https://developers.facebook.com/async/registration/
- group: build
  title: ''
  type: SDKs
  url: https://developers.facebook.com/docs/business-sdk/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facebook
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/facebook-graph-api
- group: operate
  title: ''
  type: Community
  url: https://developers.facebook.com/community
- group: build
  title: ''
  type: Developer Tools
  url: https://developers.facebook.com/tools/explorer
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.facebook.com/llms.txt
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview
- group: build
  href: https://artifacts.apis.io/facebook-business-manager/packages/facebook-business-manager-packages.yml
  title: ''
  type: Packages
  url: packages/facebook-business-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/facebook-business-manager/packages/facebook-business-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/facebook-business-manager-packages.yml
- group: agent
  href: https://artifacts.apis.io/facebook-business-manager/well-known/facebook-business-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facebook-business-manager-well-known.yml
- group: auth
  href: https://artifacts.apis.io/facebook-business-manager/well-known/facebook-business-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/facebook-business-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/facebook-business-manager/mcp/facebook-business-manager-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/facebook-business-manager-mcp.yml
- group: build
  href: https://artifacts.apis.io/facebook-business-manager/mcp/facebook-business-manager-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/facebook-business-manager-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/facebook-business-manager/llms/facebook-business-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facebook-business-manager-llms.txt
- group: design
  href: https://artifacts.apis.io/facebook-business-manager/conformance/facebook-business-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facebook-business-manager-conformance.yml
- group: auth
  href: https://artifacts.apis.io/facebook-business-manager/conformance/facebook-business-manager-conformance.yml
  title: ''
  type: Compliance
  url: conformance/facebook-business-manager-conformance.yml
- group: design
  href: https://artifacts.apis.io/facebook-business-manager/errors/facebook-business-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/facebook-business-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/facebook-business-manager/lifecycle/facebook-business-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/facebook-business-manager-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/facebook-business-manager/lifecycle/facebook-business-manager-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/facebook-business-manager-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/facebook-business-manager/scopes/facebook-business-manager-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/facebook-business-manager-scopes.yml
- group: auth
  href: https://artifacts.apis.io/facebook-business-manager/security/facebook-business-manager-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/facebook-business-manager-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/facebook-business-manager/sandbox/facebook-business-manager-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/facebook-business-manager-sandbox.yml
- group: design
  href: https://artifacts.apis.io/facebook-business-manager/conventions/facebook-business-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/facebook-business-manager-conventions.yml
- group: operate
  href: https://artifacts.apis.io/facebook-business-manager/changelog/facebook-business-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/facebook-business-manager-changelog.yml
- group: design
  href: https://artifacts.apis.io/facebook-business-manager/components/facebook-business-manager-components.yml
  title: ''
  type: Components
  url: components/facebook-business-manager-components.yml
- group: design
  href: https://artifacts.apis.io/facebook-business-manager/data-model/facebook-business-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/facebook-business-manager-data-model.yml
- group: design
  href: https://artifacts.apis.io/facebook-business-manager/asyncapi/facebook-business-manager-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/facebook-business-manager-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/facebook-business-manager/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/facebook-business-manager/plans/facebook-business-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facebook-business-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/facebook-business-manager/rate-limits/facebook-business-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/facebook-business-manager-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.facebook.com/docs/graph-api/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.facebook.com/business/ads/pricing
- group: start
  title: ''
  type: Login
  url: https://business.facebook.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.facebook.com/business/help
- group: other
  title: ''
  type: BugTracker
  url: https://developers.facebook.com/support/bugs/
- group: commercial
  href: https://artifacts.apis.io/facebook-business-manager/terms/facebook-business-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facebook-business-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facebook-business-manager/privacy/facebook-business-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facebook-business-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facebook-business-manager/eligibility/facebook-business-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facebook-business-manager-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/facebook-business-manager/data-license/facebook-business-manager-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/facebook-business-manager-data-license.yml
created: '2024-01-01'
description: APIs for managing Facebook Business accounts, advertising, pages, and assets across the Meta platform family. Facebook Business Manager exposes a deep catalog of Graph API surfaces for marketing, pages, conversions, business asset management, Instagram, insights, Messenger, catalogs, live video, Threads, and the WhatsApp Business Platform, all governed through a shared authentication and access model.
finops:
- has_sources: true
  method: derived
  name: Facebook Business Manager Finops
  primary_unit: ''
  service_category: ''
  slug: facebook-business-manager-finops
  template: true
image: https://www.facebook.com/images/fb_icon_325x325.png
json_schemas:
- name: Ad
  property_count: 9
  slug: facebook-business-manager-ad
- name: AdAccount
  property_count: 11
  slug: facebook-business-manager-adaccount
- name: AdCreate
  property_count: 4
  slug: facebook-business-manager-adcreate
- name: AdCreative
  property_count: 9
  slug: facebook-business-manager-adcreative
- name: AdCreativeCreate
  property_count: 6
  slug: facebook-business-manager-adcreativecreate
- name: AdCreativeList
  property_count: 2
  slug: facebook-business-manager-adcreativelist
- name: AdList
  property_count: 2
  slug: facebook-business-manager-adlist
- name: AdSet
  property_count: 16
  slug: facebook-business-manager-adset
- name: AdSetCreate
  property_count: 12
  slug: facebook-business-manager-adsetcreate
- name: AdSetList
  property_count: 2
  slug: facebook-business-manager-adsetlist
- name: AdSetUpdate
  property_count: 7
  slug: facebook-business-manager-adsetupdate
- name: Campaign
  property_count: 14
  slug: facebook-business-manager-campaign
- name: CampaignCreate
  property_count: 7
  slug: facebook-business-manager-campaigncreate
- name: CampaignList
  property_count: 2
  slug: facebook-business-manager-campaignlist
- name: CampaignUpdate
  property_count: 4
  slug: facebook-business-manager-campaignupdate
- name: Comment
  property_count: 8
  slug: facebook-business-manager-comment
- name: CommentList
  property_count: 2
  slug: facebook-business-manager-commentlist
- name: CreateResponse
  property_count: 1
  slug: facebook-business-manager-createresponse
- name: CustomAudience
  property_count: 10
  slug: facebook-business-manager-customaudience
- name: CustomAudienceCreate
  property_count: 6
  slug: facebook-business-manager-customaudiencecreate
- name: CustomAudienceList
  property_count: 2
  slug: facebook-business-manager-customaudiencelist
- name: Error
  property_count: 1
  slug: facebook-business-manager-error
- name: InsightsData
  property_count: 18
  slug: facebook-business-manager-insightsdata
- name: InsightsResponse
  property_count: 2
  slug: facebook-business-manager-insightsresponse
- name: Page
  property_count: 17
  slug: facebook-business-manager-page
- name: PageInsightsResponse
  property_count: 2
  slug: facebook-business-manager-pageinsightsresponse
- name: Paging
  property_count: 3
  slug: facebook-business-manager-paging
- name: PagingCursors
  property_count: 2
  slug: facebook-business-manager-pagingcursors
- name: Post
  property_count: 14
  slug: facebook-business-manager-post
- name: PostCreate
  property_count: 5
  slug: facebook-business-manager-postcreate
- name: PostList
  property_count: 2
  slug: facebook-business-manager-postlist
- name: SuccessResponse
  property_count: 1
  slug: facebook-business-manager-successresponse
json_structures:
- name: Facebook Business Manager Structure
  property_count: 0
  slug: facebook-business-manager-structure
layout: provider
mcp_servers:
- description: Meta ships two official, Meta-hosted remote MCP servers reachable at mcp.facebook.com. The Ads MCP server (https://mcp.facebook.com/ads) exposes Meta's ads, catalog, signals and reporting surface to a
  name: Facebook Business Manager MCP Server
  slug: facebook-business-manager-mcp-yml
modified: '2026-08-13'
name: Facebook Business Manager
nav: Providers
network: true
overview: 'Facebook Business Manager publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Ad Accounts API, Ad Creatives API, Ad Images API, and 20 more. Tagged areas include Advertising, Analytics, Business Management, Marketing, and Social Media.


  The Facebook Business Manager catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Facebook Business Manager''s developer surface includes authentication, developer portal, developer console, support, getting-started guide, documentation, changelog, and 54 more developer resources.'
plans:
- name: Facebook Business Manager Plans Pricing
  plan_count: 3
  slug: facebook-business-manager-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 11
  name: Facebook Business Manager Rate Limits
  slug: facebook-business-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Facebook Business Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: facebook-business-manager-jsonschema-spectral-rules
scopes:
- name: Facebook Business Manager Scopes
  scope_count: 85
  slug: facebook-business-manager-scopes
  summary_line: 85 scopes
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.04
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.3
    catalog_earned_first_party: 24.0
    catalog_gap: 50.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 28.0
    contract_quality: 61.6
    developer_ergonomics: 82.0
    discoverability: 85.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/facebook-business-manager/facebook-business-manager-2026-06-20T181003.png
security:
- kind: authentication
  name: Facebook Business Manager Authentication
  slug: facebook-business-manager-authentication
  summary_line: oauth2/http/openIdConnect · 3 schemes
- kind: domain-security
  name: Facebook Business Manager Domain Security
  slug: facebook-business-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Facebook Business Manager Vulnerability Disclosure
  slug: facebook-business-manager-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: facebook-business-manager-build-custom-audience
  slug: facebook-business-manager-build-custom-audience
  url: https://artifacts.apis.io/facebook-business-manager/skills/facebook-business-manager-build-custom-audience.md
- name: facebook-business-manager-launch-ad-campaign
  slug: facebook-business-manager-launch-ad-campaign
  url: https://artifacts.apis.io/facebook-business-manager/skills/facebook-business-manager-launch-ad-campaign.md
- name: facebook-business-manager-publish-and-moderate-page-content
  slug: facebook-business-manager-publish-and-moderate-page-content
  url: https://artifacts.apis.io/facebook-business-manager/skills/facebook-business-manager-publish-and-moderate-page-content.md
- name: facebook-business-manager-report-campaign-performance
  slug: facebook-business-manager-report-campaign-performance
  url: https://artifacts.apis.io/facebook-business-manager/skills/facebook-business-manager-report-campaign-performance.md
slug: facebook-business-manager
tags:
- Advertising
- Analytics
- Business Management
- Marketing
- Social Media
- Messaging
- Commerce
- Agents
- MCP
- Webhook
website: https://www.meta.com
---
