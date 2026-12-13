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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Facebook Agentic Access
  operation_count: 47
  slug: facebook-agentic-access
  summary_line: 47 operations · 15 acting
api_count: 21
apis:
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Ad Accounts API from Facebook — 1 operation(s) for ad accounts.
  name: Facebook Ad Accounts API
  phrasing_intents:
  - id: getAdAccount
    intent: Get an ad account
    question: How do I look up an ad account by its ID?
  phrasing_ops: 1
  slug: facebook-ad-accounts-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Ad Sets API from Facebook — 1 operation(s) for ad sets.
  name: Facebook Ad Sets API
  phrasing_intents:
  - id: listAdSets
    intent: List ad sets in an ad account
    question: Which ad sets are running in my ad account?
  - id: createAdSet
    intent: Create an ad set in a campaign
    question: How do I create a new ad set inside an existing campaign?
  phrasing_ops: 2
  slug: facebook-ad-sets-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Ads API from Facebook — 1 operation(s) for ads.
  name: Facebook Ads API
  phrasing_intents:
  - id: listAds
    intent: List the ads in an ad account
    question: Which ads are running in my ad account?
  phrasing_ops: 1
  slug: facebook-ads-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Audiences API from Facebook — 1 operation(s) for audiences.
  name: Facebook Audiences API
  phrasing_intents:
  - id: listCustomAudiences
    intent: List custom audiences
    question: What audiences have I built for my ad account?
  - id: createCustomAudience
    intent: Create a custom audience
    question: How do I upload a customer list as a custom audience?
  phrasing_ops: 2
  slug: facebook-audiences-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Authentication API from Facebook — 1 operation(s) for authentication.
  name: Facebook Authentication API
  phrasing_intents:
  - id: debugToken
    intent: Get metadata about an access token
    question: What app and user does a given access token belong to?
  phrasing_ops: 1
  slug: facebook-authentication-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Campaigns API from Facebook — 2 operation(s) for campaigns.
  name: Facebook Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List ad campaigns
    question: What campaigns are running in my ad account?
  - id: createCampaign
    intent: Create an ad campaign
    question: How do I create a new advertising campaign?
  - id: getCampaign
    intent: Get an ad campaign
    question: How do I see the details of one campaign?
  phrasing_ops: 3
  slug: facebook-campaigns-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Conversations API from Facebook — 2 operation(s) for conversations.
  name: Facebook Conversations API
  phrasing_intents:
  - id: getConversation
    intent: Get a conversation
    question: How do I look up a single conversation by ID?
  - id: listConversations
    intent: List a page's conversations
    question: Which conversations has my page had?
  phrasing_ops: 2
  slug: facebook-conversations-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Pages API from Facebook — 2 operation(s) for pages.
  name: Facebook Pages API
  phrasing_intents:
  - id: getPage
    intent: Get a Facebook Page
    question: What information can I pull about a Facebook Page?
  - id: getPageFeed
    intent: Get a Page's posts
    question: How do I read the posts from a Page's feed?
  phrasing_ops: 2
  slug: facebook-pages-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Phone Numbers API from Facebook — 2 operation(s) for phone numbers.
  name: Facebook Phone Numbers API
  phrasing_intents:
  - id: getWhatsAppPhoneNumber
    intent: Get a WhatsApp phone number
    question: What is the status of a WhatsApp phone number?
  - id: listWhatsAppPhoneNumbers
    intent: List WhatsApp phone numbers
    question: Which WhatsApp phone numbers are connected to my business account?
  phrasing_ops: 2
  slug: facebook-phone-numbers-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Photos API from Facebook — 2 operation(s) for photos.
  name: Facebook Photos API
  phrasing_intents:
  - id: getUserPhotos
    intent: List a user's uploaded photos
    question: Which photos has a user uploaded to Facebook?
  - id: getPhoto
    intent: Get one photo by ID
    question: What does a specific photo posted by a user look like?
  phrasing_ops: 2
  slug: facebook-photos-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Posts API from Facebook — 2 operation(s) for posts.
  name: Facebook Posts API
  phrasing_intents:
  - id: getUserFeed
    intent: Read a user's feed
    question: How do I read the posts on a user's timeline?
  - id: createPost
    intent: Post to a user's feed
    question: How do I post a message to a user's timeline?
  - id: getPost
    intent: Get a post by ID
    question: How do I read one post from a user's feed?
  - id: deletePost
    intent: Delete a post
    question: How do I delete a post from a user's feed?
  phrasing_ops: 4
  slug: facebook-posts-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Profile API from Facebook — 1 operation(s) for profile.
  name: Facebook Profile API
  phrasing_intents:
  - id: getMessengerProfile
    intent: Get a page's Messenger profile settings
    question: What greeting and get-started button does my Messenger bot currently have?
  - id: updateMessengerProfile
    intent: Update a page's Messenger profile settings
    question: How do I set a welcome greeting for my Messenger bot?
  phrasing_ops: 2
  slug: facebook-profile-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Replies API from Facebook — 1 operation(s) for replies.
  name: Facebook Replies API
  phrasing_intents:
  - id: getThreadsReplies
    intent: Get replies to a Threads post
    question: How do I see replies to a post on Threads?
  phrasing_ops: 1
  slug: facebook-replies-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Tags API from Facebook — 1 operation(s) for tags.
  name: Facebook Tags API
  phrasing_intents:
  - id: getInstagramTags
    intent: List media where I am tagged
    question: Which photos and videos have I been tagged in on Instagram?
  phrasing_ops: 1
  slug: facebook-tags-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Templates API from Facebook — 1 operation(s) for templates.
  name: Facebook Templates API
  phrasing_intents:
  - id: listMessageTemplates
    intent: List WhatsApp message templates
    question: Which message templates are available for my WhatsApp Business Account?
  - id: createMessageTemplate
    intent: Create a WhatsApp message template
    question: How do I create a reusable WhatsApp template for my business?
  phrasing_ops: 2
  slug: facebook-templates-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: The Comments API from Facebook, for comments.
  name: Facebook Comments API
  phrasing_intents:
  - id: getPostComments
    intent: List comments on a Facebook post
    question: What comments have been posted on a Facebook post?
  - id: createComment
    intent: Comment on a Facebook post
    question: How do I post a comment on a Facebook post?
  - id: getInstagramComments
    intent: List comments on an Instagram post
    question: What comments have been posted on an Instagram post?
  phrasing_ops: 3
  slug: facebook-comments-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: The Insights API from Facebook, for insights.
  name: Facebook Insights API
  phrasing_intents:
  - id: getInstagramInsights
    intent: Get Instagram account insights
    question: How do I see Instagram engagement and reach for a profile?
  - id: getAccountInsights
    intent: Get ad account advertising insights
    question: How do I see ad performance for an ad account?
  - id: getThreadsInsights
    intent: Get insights for a Threads user
    question: How many views and engagement did a Threads profile get?
  phrasing_ops: 3
  slug: facebook-insights-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: The Media API from Facebook, for media.
  name: Facebook Media API
  phrasing_intents:
  - id: listInstagramMedia
    intent: List Instagram media
    question: What photos and videos has my Instagram account posted?
  - id: createInstagramMedia
    intent: Create an Instagram media container
    question: How do I create a container for an Instagram photo or video before posting?
  - id: publishInstagramMedia
    intent: Publish an Instagram media container
    question: How do I publish an Instagram photo or video I already uploaded?
  - id: getThreadsMedia
    intent: Get a Threads post
    question: Can I retrieve a single post from Threads?
  - id: uploadWhatsAppMedia
    intent: Upload media for WhatsApp messages
    question: How do I upload an image or video to use in WhatsApp messages?
  phrasing_ops: 5
  slug: facebook-media-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: The Messages API from Facebook, for messages.
  name: Facebook Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a Messenger message to a user
    question: How do I send a message to a person who messaged my Facebook page?
  - id: sendWhatsAppMessage
    intent: Send a WhatsApp message to a user
    question: How do I send a text message to a WhatsApp user through my WhatsApp Business account?
  phrasing_ops: 2
  slug: facebook-messages-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: The Users API from Facebook, for users.
  name: Facebook Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user's profile
    question: How do I get the profile of the person who is logged in?
  - id: getUser
    intent: Get a user's profile by ID
    question: How do I look up a Facebook user's profile from their ID?
  - id: getInstagramUser
    intent: Get an Instagram Business or Creator account
    question: How do I get the profile of an Instagram Business or Creator account?
  - id: getThreadsUser
    intent: Get a Threads user profile
    question: How do I get a Threads user's profile?
  phrasing_ops: 4
  slug: facebook-users-api
- baseURL: https://graph.threads.net/v1.0
  baseurl_source: declared
  description: The Publishing API from Facebook, for publishing.
  name: Facebook Publishing API
  phrasing_intents:
  - id: createThreadsMedia
    intent: Create a media container for a Threads post
    question: How do I upload an image or video to use in a Threads post?
  - id: publishThreadsMedia
    intent: Publish a Threads media container
    question: How do I publish a photo or video I already prepared on Threads?
  phrasing_ops: 2
  slug: facebook-publishing-api
artifact_total: 218
collections:
- collection_type: postman
  name: Facebook Graph Ad Accounts API
  slug: postman-facebook-ad-accounts-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Ad Sets API
  slug: postman-facebook-ad-sets-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Ads API
  slug: postman-facebook-ads-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Audiences API
  slug: postman-facebook-audiences-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Authentication API
  slug: postman-facebook-authentication-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Campaigns API
  slug: postman-facebook-campaigns-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Comments API
  slug: postman-facebook-comments-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Conversations API
  slug: postman-facebook-conversations-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Insights API
  slug: postman-facebook-insights-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Media API
  slug: postman-facebook-media-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Messages API
  slug: postman-facebook-messages-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Pages API
  slug: postman-facebook-pages-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Phone Numbers API
  slug: postman-facebook-phone-numbers-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Photos API
  slug: postman-facebook-photos-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Posts API
  slug: postman-facebook-posts-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Profile API
  slug: postman-facebook-profile-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Publishing API
  slug: postman-facebook-publishing-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Replies API
  slug: postman-facebook-replies-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Tags API
  slug: postman-facebook-tags-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Templates API
  slug: postman-facebook-templates-api
- collection_type: postman
  name: Facebook Graph Ad Accounts Users API
  slug: postman-facebook-users-api
- collection_type: open
  name: Facebook Graph Ad Accounts API
  slug: open-facebook-ad-accounts-api
- collection_type: open
  name: Facebook Graph Ad Accounts Ad Sets API
  slug: open-facebook-ad-sets-api
- collection_type: open
  name: Facebook Graph Ad Accounts Ads API
  slug: open-facebook-ads-api
- collection_type: open
  name: Facebook Graph Ad Accounts Audiences API
  slug: open-facebook-audiences-api
- collection_type: open
  name: Facebook Graph Ad Accounts Authentication API
  slug: open-facebook-authentication-api
- collection_type: open
  name: Facebook Graph Ad Accounts Campaigns API
  slug: open-facebook-campaigns-api
- collection_type: open
  name: Facebook Graph Ad Accounts Comments API
  slug: open-facebook-comments-api
- collection_type: open
  name: Facebook Graph Ad Accounts Conversations API
  slug: open-facebook-conversations-api
- collection_type: open
  name: Facebook Graph Ad Accounts Insights API
  slug: open-facebook-insights-api
- collection_type: open
  name: Facebook Graph Ad Accounts Media API
  slug: open-facebook-media-api
- collection_type: open
  name: Facebook Graph Ad Accounts Messages API
  slug: open-facebook-messages-api
- collection_type: open
  name: Facebook Graph Ad Accounts Pages API
  slug: open-facebook-pages-api
- collection_type: open
  name: Facebook Graph Ad Accounts Phone Numbers API
  slug: open-facebook-phone-numbers-api
- collection_type: open
  name: Facebook Graph Ad Accounts Photos API
  slug: open-facebook-photos-api
- collection_type: open
  name: Facebook Graph Ad Accounts Posts API
  slug: open-facebook-posts-api
- collection_type: open
  name: Facebook Graph Ad Accounts Profile API
  slug: open-facebook-profile-api
- collection_type: open
  name: Facebook Graph Ad Accounts Publishing API
  slug: open-facebook-publishing-api
- collection_type: open
  name: Facebook Graph Ad Accounts Replies API
  slug: open-facebook-replies-api
- collection_type: open
  name: Facebook Graph Ad Accounts Tags API
  slug: open-facebook-tags-api
- collection_type: open
  name: Facebook Graph Ad Accounts Templates API
  slug: open-facebook-templates-api
- collection_type: open
  name: Facebook Graph Ad Accounts Users API
  slug: open-facebook-users-api
common:
- group: agent
  href: https://artifacts.apis.io/facebook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.meta.com/
- group: operate
  href: https://artifacts.apis.io/facebook/rate-limits/facebook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/facebook-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/facebook/rules/facebook-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/facebook-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/facebook/rules/facebook-rules.yml
  title: ''
  type: Spectral
  url: rules/facebook-rules.yml
- group: design
  href: https://artifacts.apis.io/facebook/rules/facebook-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/facebook-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/facebook/json-ld/facebook-marketing-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/facebook-marketing-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/facebook/json-ld/facebook-instagram-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/facebook-instagram-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/facebook/json-ld/facebook-graph-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/facebook-graph-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/facebook/json-ld/facebook-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/facebook-context.jsonld
- group: design
  href: https://artifacts.apis.io/facebook/vocabulary/facebook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/facebook-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/facebook/data-model/facebook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/facebook-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://about.meta.com/security/vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/facebook/errors/facebook-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/facebook-problem-types.yml
- group: design
  href: https://artifacts.apis.io/facebook/conformance/facebook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facebook-conformance.yml
- group: other
  href: https://artifacts.apis.io/facebook/overlays/facebook-ad-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/facebook-ad-accounts-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/facebook/hosts/facebook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facebook-hosts.yml
- group: build
  href: https://artifacts.apis.io/facebook/integrations/facebook-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/facebook-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/facebook/packages/facebook-packages.yml
  title: ''
  type: SDKs
  url: packages/facebook-packages.yml
- group: build
  href: https://artifacts.apis.io/facebook/packages/facebook-packages.yml
  title: ''
  type: Packages
  url: packages/facebook-packages.yml
- group: other
  href: https://artifacts.apis.io/facebook/capabilities/facebook-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/facebook-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/facebook/plans/facebook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facebook-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/facebook/finops/facebook-finops.yml
  title: ''
  type: FinOps
  url: finops/facebook-finops.yml
- group: company
  title: ''
  type: Website
  url: https://facebook.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/facebook/overview
- group: agent
  href: https://artifacts.apis.io/facebook/agentic-access/facebook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/facebook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/facebook/security/facebook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/facebook-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/facebook/security/facebook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facebook-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/facebook/authentication/facebook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facebook-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/facebook
- group: start
  title: ''
  type: Portal
  url: https://developers.facebook.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.facebook.com/docs/development/create-an-app
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.facebook.com/docs/graph-api/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.facebook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.facebook.com/policy
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.facebook.com/docs/graph-api/overview/rate-limiting
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facebook
- group: company
  title: ''
  type: Blog
  url: https://developers.facebook.com/blog
- group: operate
  title: ''
  type: Support
  url: https://developers.facebook.com/support
- group: design
  title: ''
  type: ErrorCodes
  url: https://developers.facebook.com/docs/graph-api/guides/error-handling
- group: design
  href: https://artifacts.apis.io/facebook/rules/facebook-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/facebook-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/facebook/vocabulary/facebook-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/facebook-vocabulary.yaml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.facebook.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/facebook/terms/facebook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facebook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facebook/privacy/facebook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facebook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facebook/eligibility/facebook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facebook-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/facebook/data-license/facebook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/facebook-data-license.yml
created: '2024-01-15'
description: Facebook is Meta's social networking platform providing APIs for developers to integrate with Facebook's ecosystem. The Facebook Graph API is the primary way to read and write data to the Facebook social graph. Meta also provides APIs for marketing and advertising, Instagram content management, Messenger bots, Threads publishing, and WhatsApp business messaging.
examples:
- key_count: 6
  name: Facebook Createcampaign Example
  slug: facebook-createcampaign-example
- key_count: 6
  name: Facebook Createinstagrammedia Example
  slug: facebook-createinstagrammedia-example
- key_count: 6
  name: Facebook Createpost Example
  slug: facebook-createpost-example
- key_count: 6
  name: Facebook Createthreadsmedia Example
  slug: facebook-createthreadsmedia-example
- key_count: 6
  name: Facebook Getadaccount Example
  slug: facebook-getadaccount-example
- key_count: 6
  name: Facebook Getcurrentuser Example
  slug: facebook-getcurrentuser-example
- key_count: 6
  name: Facebook Getinstagramuser Example
  slug: facebook-getinstagramuser-example
- key_count: 6
  name: Facebook Getthreadsuser Example
  slug: facebook-getthreadsuser-example
- key_count: 6
  name: Facebook Getuserfeed Example
  slug: facebook-getuserfeed-example
- key_count: 6
  name: Facebook Sendmessage Example
  slug: facebook-sendmessage-example
- key_count: 6
  name: Facebook Sendwhatsappmessage Example
  slug: facebook-sendwhatsappmessage-example
- key_count: 6
  name: Graph Api Post Example
  slug: graph-api-post-example
- key_count: 5
  name: Graph Api User Example
  slug: graph-api-user-example
- key_count: 8
  name: Instagram Api Instagram Media Example
  slug: instagram-api-instagram-media-example
- key_count: 7
  name: Marketing Api Campaign Example
  slug: marketing-api-campaign-example
- key_count: 7
  name: Threads Api Threads Media Example
  slug: threads-api-threads-media-example
- key_count: 5
  name: Whatsapp Api Whatsapp Phone Number Example
  slug: whatsapp-api-whatsapp-phone-number-example
features:
- description: HTTP-based API for reading and writing to the Facebook social graph with nodes, edges, and fields.
  name: Graph API
- description: Real-time notifications when changes occur to data your app has access to.
  name: Webhooks
- description: Send multiple API calls in a single HTTP request for improved performance.
  name: Batch Requests
- description: OAuth 2.0 access tokens for user, page, app, and client authentication flows.
  name: Access Tokens
- description: Authentication system allowing users to log into apps with their Facebook credentials.
  name: Facebook Login
- description: Analytics tool for measuring ad effectiveness and tracking website visitor actions.
  name: Meta Pixel
- description: Server-side event tracking for ad measurement without browser dependencies.
  name: Conversions API
finops:
- has_sources: true
  method: generated
  name: Facebook Finops
  primary_unit: varies (impression, conversation, ad-spend USD)
  service_category: Advertising / Social Media
  slug: facebook-finops
  template: false
image: /assets/icons/facebook.png
integrations:
- description: Connect Shopify stores with Facebook and Instagram shops for social commerce.
  name: Shopify
- description: Facebook social plugins and login integration for WordPress sites.
  name: WordPress
- description: Sync Facebook lead ads and audiences with Salesforce CRM.
  name: Salesforce
- description: Connect Facebook advertising and messaging with HubSpot marketing automation.
  name: HubSpot
- description: Automate workflows between Facebook and thousands of other apps.
  name: Zapier
json_schemas:
- name: AdAccount
  property_count: 6
  slug: facebook-ad-account
- name: AdList
  property_count: 2
  slug: facebook-ad-list
- name: Ad
  property_count: 6
  slug: facebook-ad
- name: AdSetList
  property_count: 2
  slug: facebook-ad-set-list
- name: AdSetRequest
  property_count: 5
  slug: facebook-ad-set-request
- name: AdAccount
  property_count: 6
  slug: facebook-adaccount
- name: AdList
  property_count: 2
  slug: facebook-adlist
- name: AdSet
  property_count: 9
  slug: facebook-adset
- name: AdSetList
  property_count: 2
  slug: facebook-adsetlist
- name: AdSetRequest
  property_count: 5
  slug: facebook-adsetrequest
- name: CampaignList
  property_count: 2
  slug: facebook-campaign-list
- name: CampaignRequest
  property_count: 4
  slug: facebook-campaign-request
- name: Campaign
  property_count: 8
  slug: facebook-campaign
- name: CampaignList
  property_count: 2
  slug: facebook-campaignlist
- name: CampaignRequest
  property_count: 4
  slug: facebook-campaignrequest
- name: CommentList
  property_count: 2
  slug: facebook-comment-list
- name: Comment
  property_count: 5
  slug: facebook-comment
- name: CommentList
  property_count: 2
  slug: facebook-commentlist
- name: ConversationList
  property_count: 2
  slug: facebook-conversation-list
- name: Conversation
  property_count: 4
  slug: facebook-conversation
- name: ConversationList
  property_count: 2
  slug: facebook-conversationlist
- name: CustomAudienceList
  property_count: 2
  slug: facebook-custom-audience-list
- name: CustomAudienceRequest
  property_count: 4
  slug: facebook-custom-audience-request
- name: CustomAudience
  property_count: 6
  slug: facebook-customaudience
- name: CustomAudienceList
  property_count: 2
  slug: facebook-customaudiencelist
- name: CustomAudienceRequest
  property_count: 4
  slug: facebook-customaudiencerequest
- name: InsightList
  property_count: 2
  slug: facebook-insight-list
- name: Insight
  property_count: 9
  slug: facebook-insight
- name: InsightList
  property_count: 2
  slug: facebook-insightlist
- name: InstagramCommentList
  property_count: 2
  slug: facebook-instagram-comment-list
- name: InstagramInsightList
  property_count: 1
  slug: facebook-instagram-insight-list
- name: InstagramUser
  property_count: 9
  slug: facebook-instagram-user
- name: InstagramComment
  property_count: 5
  slug: facebook-instagramcomment
- name: InstagramCommentList
  property_count: 2
  slug: facebook-instagramcommentlist
- name: InstagramInsight
  property_count: 3
  slug: facebook-instagraminsight
- name: InstagramInsightList
  property_count: 1
  slug: facebook-instagraminsightlist
- name: InstagramMedia
  property_count: 8
  slug: facebook-instagrammedia
- name: InstagramUser
  property_count: 9
  slug: facebook-instagramuser
- name: MediaList
  property_count: 2
  slug: facebook-media-list
- name: MediaRequest
  property_count: 4
  slug: facebook-media-request
- name: MediaList
  property_count: 2
  slug: facebook-medialist
- name: MediaRequest
  property_count: 4
  slug: facebook-mediarequest
- name: Message
  property_count: 4
  slug: facebook-message
- name: MessageTemplateList
  property_count: 2
  slug: facebook-message-template-list
- name: MessageTemplateRequest
  property_count: 4
  slug: facebook-message-template-request
- name: MessageTemplate
  property_count: 6
  slug: facebook-messagetemplate
- name: MessageTemplateList
  property_count: 2
  slug: facebook-messagetemplatelist
- name: MessageTemplateRequest
  property_count: 4
  slug: facebook-messagetemplaterequest
- name: MessengerProfile
  property_count: 1
  slug: facebook-messenger-profile
- name: MessengerProfileUpdate
  property_count: 2
  slug: facebook-messenger-profile-update
- name: MessengerProfile
  property_count: 1
  slug: facebook-messengerprofile
- name: MessengerProfileUpdate
  property_count: 2
  slug: facebook-messengerprofileupdate
- name: Page
  property_count: 7
  slug: facebook-page
- name: Paging
  property_count: 3
  slug: facebook-paging
- name: PhoneNumberList
  property_count: 1
  slug: facebook-phone-number-list
- name: PhoneNumberList
  property_count: 1
  slug: facebook-phonenumberlist
- name: PhotoList
  property_count: 2
  slug: facebook-photo-list
- name: Photo
  property_count: 8
  slug: facebook-photo
- name: PhotoList
  property_count: 2
  slug: facebook-photolist
- name: PostList
  property_count: 2
  slug: facebook-post-list
- name: PostRequest
  property_count: 4
  slug: facebook-post-request
- name: Post
  property_count: 8
  slug: facebook-post
- name: PostList
  property_count: 2
  slug: facebook-postlist
- name: PostRequest
  property_count: 4
  slug: facebook-postrequest
- name: SendMessageRequest
  property_count: 3
  slug: facebook-send-message-request
- name: SendMessageResponse
  property_count: 2
  slug: facebook-send-message-response
- name: SendMessageRequest
  property_count: 3
  slug: facebook-sendmessagerequest
- name: SendMessageResponse
  property_count: 2
  slug: facebook-sendmessageresponse
- name: ThreadsInsightList
  property_count: 1
  slug: facebook-threads-insight-list
- name: ThreadsMediaList
  property_count: 1
  slug: facebook-threads-media-list
- name: ThreadsMedia
  property_count: 7
  slug: facebook-threads-media
- name: ThreadsPostRequest
  property_count: 4
  slug: facebook-threads-post-request
- name: ThreadsUser
  property_count: 4
  slug: facebook-threads-user
- name: ThreadsInsight
  property_count: 3
  slug: facebook-threadsinsight
- name: ThreadsInsightList
  property_count: 1
  slug: facebook-threadsinsightlist
- name: ThreadsMedia
  property_count: 7
  slug: facebook-threadsmedia
- name: ThreadsMediaList
  property_count: 1
  slug: facebook-threadsmedialist
- name: ThreadsPostRequest
  property_count: 4
  slug: facebook-threadspostrequest
- name: ThreadsUser
  property_count: 4
  slug: facebook-threadsuser
- name: TokenDebugInfo
  property_count: 1
  slug: facebook-token-debug-info
- name: TokenDebugInfo
  property_count: 1
  slug: facebook-tokendebuginfo
- name: User
  property_count: 6
  slug: facebook-user
- name: WhatsAppMessageRequest
  property_count: 5
  slug: facebook-whats-app-message-request
- name: WhatsAppMessageResponse
  property_count: 3
  slug: facebook-whats-app-message-response
- name: WhatsAppPhoneNumber
  property_count: 5
  slug: facebook-whats-app-phone-number
- name: WhatsAppMessageRequest
  property_count: 5
  slug: facebook-whatsappmessagerequest
- name: WhatsAppMessageResponse
  property_count: 3
  slug: facebook-whatsappmessageresponse
- name: WhatsAppPhoneNumber
  property_count: 5
  slug: facebook-whatsappphonenumber
- name: Page
  property_count: 7
  slug: graph-api-page
- name: Post
  property_count: 7
  slug: graph-api-post
- name: User
  property_count: 5
  slug: graph-api-user
- name: InstagramMedia
  property_count: 8
  slug: instagram-api-instagram-media
- name: InstagramUser
  property_count: 9
  slug: instagram-api-instagram-user
- name: Campaign
  property_count: 8
  slug: marketing-api-campaign
- name: Insight
  property_count: 9
  slug: marketing-api-insight
- name: ThreadsMedia
  property_count: 7
  slug: threads-api-threads-media
- name: WhatsAppPhoneNumber
  property_count: 5
  slug: whatsapp-api-whatsapp-phone-number
json_structures:
- name: Facebook Structure
  property_count: 0
  slug: facebook-structure
- name: Graph Api Post Structure
  property_count: 7
  slug: graph-api-post-structure
- name: Graph Api User Structure
  property_count: 5
  slug: graph-api-user-structure
- name: Instagram Api Instagram Media Structure
  property_count: 8
  slug: instagram-api-instagram-media-structure
- name: Marketing Api Campaign Structure
  property_count: 6
  slug: marketing-api-campaign-structure
- name: Threads Api Threads Media Structure
  property_count: 7
  slug: threads-api-threads-media-structure
jsonld:
- class_count: 54
  name: Facebook Context
  property_count: 95
  slug: facebook-context
- class_count: 5
  name: Facebook Graph Api Context
  property_count: 14
  slug: facebook-graph-api-context
- class_count: 3
  name: Facebook Instagram Api Context
  property_count: 11
  slug: facebook-instagram-api-context
- class_count: 6
  name: Facebook Marketing Api Context
  property_count: 14
  slug: facebook-marketing-api-context
layout: provider
modified: '2026-09-16'
name: Facebook
nav: Providers
network: true
overview: 'Facebook is listed with 21 APIs on the [APIs.io](https://apis.io/) network, including Ad Accounts API, Ad Sets API, Ads API, and 18 more. Tagged areas include Facebook, Fortune 500, Advertising, Content Publishing, and Messaging.


  The Facebook catalog on APIs.io includes 4 JSON-LD contexts and 3 Spectral governance rulesets.


  Facebook''s developer surface includes documentation, authentication, developer portal, getting-started guide, changelog, engineering blog, support, and 40 more developer resources.'
plans:
- name: Facebook Plans Pricing
  plan_count: 4
  slug: facebook-plans-pricing
press:
- date: ''
  title: How Meta uses information for generative AI models
  url: https://www.facebook.com/privacy/genai/
- date: ''
  title: How Facebook Uses Artificial Intelligence
  url: https://blog.kambria.io/how-facebook-uses-artificial-intelligence/
- date: ''
  title: Artificial Intelligence News (@theartificialintelligencee)
  url: https://www.facebook.com/theartificialintelligencee/
- date: ''
  title: 'Meta: Digital Marketing and Artificial Intelligence (AI) at ...'
  url: https://www.hbs.edu/faculty/Pages/item.aspx?num=68063
- date: ''
  title: 'Introducing the Meta AI App: A New Way to Access Your AI ...'
  url: https://about.fb.com/news/2025/04/introducing-meta-ai-app-new-way-access-ai-assistant/
random_paper: 14
rate_limits:
- limit_count: 12
  name: Facebook Rate Limits
  slug: facebook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Facebook — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: facebook-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Facebook API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 4
  slug: facebook-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Facebook API Rules
  rule_count: 33
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 15
  slug: facebook-spectral-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.47
  coverage:
    artifact_dirs: 44
    catalog_earned: 78.0
    catalog_earned_first_party: 0.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.6
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 32.0
    developer_ergonomics: 70.2
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 27
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/facebook/facebook-2026-07-25T214133.png
security:
- kind: authentication
  name: Facebook Authentication
  slug: facebook-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Facebook Domain Security
  slug: facebook-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Facebook Vulnerability Disclosure
  slug: facebook-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: facebook-audiences-manage
  slug: facebook-audiences-manage
- name: facebook-campaign-create-and-retrieve
  slug: facebook-campaign-create-and-retrieve
- name: facebook-publish-threads-media
  slug: facebook-publish-threads-media
slug: facebook
tags:
- Facebook
- Fortune 500
- Advertising
- Content Publishing
- Messaging
- Social Media
- Social Network
use_cases:
- description: Manage pages, publish content, and engage with audiences across Facebook and Instagram.
  name: Social Media Management
- description: Automate ad campaign creation, optimization, and reporting at scale.
  name: Advertising Automation
- description: Build conversational experiences on Messenger and WhatsApp for customer support and engagement.
  name: Customer Messaging
- description: Publish and schedule content across Facebook, Instagram, and Threads platforms.
  name: Content Publishing
- description: Access performance data and audience insights across Meta platforms.
  name: Analytics and Insights
- description: Integrate product catalogs and shopping experiences with Facebook and Instagram shops.
  name: E-Commerce Integration
website: https://facebook.com
---
