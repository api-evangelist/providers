---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 18
apis:
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: SafeIQ brand safety timeline API
  name: CreatorIQ Brand Safety API
  phrasing_intents:
  - id: listBrandSafetyPosts
    intent: List posts with brand safety issues
    question: Which posts across my creators' accounts triggered brand safety issues?
  - id: getBrandSafetyPost
    intent: Get details of one brand safety post
    question: What brand safety issues were found on a specific post?
  - id: BrandSafety
    intent: Screen creators for brand safety issues
    question: How do I screen a creator against my brand safety keyword sets?
  phrasing_ops: 3
  slug: creatoriq-brand-safety-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Campaign information
  name: CreatorIQ Campaign API
  phrasing_intents:
  - id: getCampaignActivity
    intent: Get a campaign's activity and posts
    question: What has been posted for a campaign across social networks?
  - id: postCampaignActivity
    intent: Add a manual post to a campaign
    question: How do I record a post a publisher made for a campaign outside the platform?
  - id: changePublishersStatus
    intent: Change publishers' status in a campaign
    question: How do I pause or reactivate several publishers on a campaign at once?
  - id: getCampaignExpenses
    intent: List a campaign's expenses
    question: What expenses have been recorded against a campaign?
  - id: getCampaignExpensesById
    intent: Get one expense on a campaign
    question: How do I look up a single expense on a campaign?
  - id: getCampaigns
    intent: List campaigns
    question: Which campaigns are set up in CreatorIQ?
  - id: postCampaigns
    intent: Create a campaign
    question: How do I create a new influencer campaign?
  - id: getListBrands
    intent: List custom brands (advertisers)
    question: Which custom brands (advertisers) are set up for my partner?
  phrasing_ops: 29
  slug: creatoriq-campaign-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Campaign Conversion Metrics
  name: CreatorIQ Campaign Conversion Metrics API
  phrasing_intents:
  - id: getCampaignConversionsWithData
    intent: List conversion metric names for a campaign
    question: What conversion metric names are set up for my campaign?
  - id: upsertCampaignConversionMetrics
    intent: Set or update a campaign's conversion metrics
    question: How do I record conversion data for a campaign's tracking links?
  - id: getCampaignConversionMetricByName
    intent: Get one conversion metric for a tracking link
    question: How do I see the value of a specific conversion metric on a tracking link?
  - id: getAllCampaignConversionMetricsByTrackingLink
    intent: List all conversion metrics for a tracking link
    question: What conversion metrics are attached to a tracking link?
  - id: getCampaignPostConversionMetrics
    intent: Get conversion metrics for a campaign post
    question: How do I see conversion metrics for a single post in a campaign?
  - id: getCampaignPublisherConversionMetrics
    intent: Get conversion metrics for a publisher
    question: How do I see conversion metrics for a single publisher in a campaign?
  - id: getCampaignPublisherPostConversionMetrics
    intent: Get post-level conversion metrics by publisher
    question: How do I see conversion metrics for each post a publisher ran?
  phrasing_ops: 7
  slug: creatoriq-campaign-conversion-metrics-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: CJ reports
  name: CreatorIQ CJ API
  phrasing_intents:
  - id: getCJAccountsReport
    intent: Run the CJ Accounts report
    question: Can I pull the CJ Accounts report for my network?
  phrasing_ops: 1
  slug: creatoriq-cj-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Creator payment-info collection status
  name: CreatorIQ Creator Payment Info API
  phrasing_intents:
  - id: getPaymentInfoCollectionStatus
    intent: Check whether creators have submitted payment info
    question: Which of my creators are blocked from payouts because they haven't submitted payment info?
  phrasing_ops: 1
  slug: creatoriq-creator-payment-info-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Divisions public API
  name: CreatorIQ Divisions API
  phrasing_intents:
  - id: getPartnerDivisions
    intent: List divisions in the organization
    question: Which divisions exist in our organization?
  - id: getPartnerDivision
    intent: Get one division
    question: What are the details of a specific division?
  phrasing_ops: 2
  slug: creatoriq-divisions-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Ecommerce public API
  name: CreatorIQ Ecommerce API
  phrasing_intents:
  - id: patchEcommercePromo-codesId
    intent: Update a publisher's promo code
    question: How do I change the discount percentage on a promo code a publisher uses?
  - id: getEcommercePromo-codesIntegrations
    intent: List promo-code integrations
    question: Which ecommerce integrations can I add promo codes to?
  - id: getEcommerceIntegrationsAccounts
    intent: List connected accounts for promo codes
    question: Which AWIN and CJ accounts are connected for promo codes?
  - id: deleteEcommercePromo-codesPromoCodePublisherIdPublisherPublisherId
    intent: Delete a publisher promo code
    question: How do I remove a promo code a publisher is using?
  - id: postEcommercePromo-codes
    intent: Create promo codes
    question: How do I add new promo codes for publishers?
  - id: getEcommercePromo-codes
    intent: List promo codes across publishers
    question: What promo codes exist across all publishers in the network?
  - id: getEcommerceTransactions
    intent: Get network transactions
    question: Which network transactions have been recorded for all publishers?
  - id: getEcommerceTransactionsHistory
    intent: Get all network transaction history
    question: Can I see every network transaction ever recorded, even duplicates?
  phrasing_ops: 8
  slug: creatoriq-ecommerce-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: General section of reporting
  name: CreatorIQ General API
  phrasing_intents:
  - id: getYoutubeChannelReport
    intent: Get the YouTube channel report
    question: Which YouTube channels are in the CRM?
  - id: getCreatorContactInfoReport
    intent: Get creator contact information
    question: What contact details are available for creators?
  - id: getImportTemplateReport
    intent: Get the creator import template
    question: What social handles and IDs are in the creator import template?
  - id: getDailyCampaignPosts
    intent: Get daily campaign posts
    question: Which daily campaign posts were published?
  - id: getCreatorPromote
    intent: Get the creator promote report
    question: Which creators are on the promote list?
  - id: getCreatorsReport
    intent: Get the creators report
    question: What does the creators report include?
  - id: getCreatorConnect
    intent: Get creators added via Creator Connect
    question: Which creators were added through Creator Connect?
  - id: getPublishersList
    intent: Get the publishers report
    question: Which publishers are in the CRM?
  phrasing_ops: 8
  slug: creatoriq-general-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Global Conversion Metrics Configuration
  name: CreatorIQ Global Conversion Metrics Configuration API
  phrasing_intents:
  - id: getConversionMetrics
    intent: List conversion metrics
    question: What conversion metrics are defined for my partner?
  - id: getConversionMetricById
    intent: Get one conversion metric
    question: How do I look up a single conversion metric by ID?
  - id: updateConversionMetric
    intent: Update a conversion metric
    question: Can I rename a conversion metric or change its display order?
  phrasing_ops: 3
  slug: creatoriq-global-conversion-metrics-configuration-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: LinkTracking public API
  name: CreatorIQ Link Tracking API
  phrasing_intents:
  - id: postLink
    intent: Create a tracked link for a campaign
    question: How do I create a tracked link for a publisher's campaign?
  - id: getLinks
    intent: List tracked links
    question: Which tracked links exist for a publisher?
  - id: postLinks
    intent: Create links for an eCommerce campaign
    question: How do I generate tracking links for a publisher's purchases?
  - id: patchtLink
    intent: Update or archive a tracked link
    question: How do I archive a tracked link?
  phrasing_ops: 4
  slug: creatoriq-linktracking-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Lists public API
  name: CreatorIQ Lists API
  phrasing_intents:
  - id: getListsCollection
    intent: List publisher lists
    question: Which publisher lists exist in my CRM?
  - id: createList
    intent: Create a publisher list
    question: How do I create a new list of publishers?
  - id: postPublisherToList
    intent: Add a publisher to a list
    question: How do I add a publisher to an existing list?
  - id: deletePublisherFromList
    intent: Remove a publisher from a list
    question: How do I take a publisher off a list?
  - id: getSingleList
    intent: Get a publisher list
    question: What are the details of one publisher list?
  - id: deletePublisherList
    intent: Delete a publisher list
    question: How do I delete a publisher list?
  - id: updateList
    intent: Update a publisher list
    question: How do I rename or retag a publisher list?
  phrasing_ops: 7
  slug: creatoriq-lists-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Notes public API
  name: CreatorIQ Notes API
  phrasing_intents:
  - id: getSingleDimensionFromNotes
    intent: Get one publisher dimension from notes
    question: Which one-sheet publisher IDs have notes on a campaign?
  - id: getNotes
    intent: List notes on a one-sheet
    question: What notes have been added to a one-sheet?
  - id: addNotes
    intent: Add a note to a one-sheet
    question: How do I add a published comment to a one-sheet?
  phrasing_ops: 3
  slug: creatoriq-notes-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Onesheets public API
  name: CreatorIQ Onesheet API
  phrasing_intents:
  - id: getOnesheetsCollection
    intent: List OneSheets
    question: Which OneSheets have been created in our CRM?
  - id: createOnesheet
    intent: Create a OneSheet
    question: How do I create a OneSheet for a brand?
  - id: getOnesheet
    intent: Get a OneSheet
    question: What's in a particular OneSheet?
  - id: updateOnesheet
    intent: Update a OneSheet
    question: How do I rename a OneSheet?
  - id: deleteOnesheet
    intent: Delete a OneSheet
    question: How do I delete a OneSheet?
  - id: getCreatorsOfOnesheet
    intent: List creators on a OneSheet
    question: Which creators are included in a OneSheet?
  - id: addCreatorToOnesheet
    intent: Add creators to a OneSheet
    question: How do I add a creator to a OneSheet?
  - id: getOnesheetSingleCreator
    intent: Get one creator on a OneSheet
    question: What are the metrics for one creator on a OneSheet?
  phrasing_ops: 14
  slug: creatoriq-onesheet-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Creator payables
  name: CreatorIQ Payables API
  phrasing_intents:
  - id: listPayables
    intent: List payables
    question: Which payables are ready to pay out?
  phrasing_ops: 1
  slug: creatoriq-payables-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Creator payouts
  name: CreatorIQ Payouts API
  phrasing_intents:
  - id: listPayouts
    intent: List payouts to creators
    question: Which payouts have been sent to my creators?
  phrasing_ops: 1
  slug: creatoriq-payouts-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Publisher public API
  name: CreatorIQ Publisher API
  phrasing_intents:
  - id: getPublisherPublisherId
    intent: Get a publisher's profile
    question: What are the details of a publisher in the network?
  - id: patchPublisherPublisherIdAccounts
    intent: Update a publisher's profile
    question: Can I change a publisher's name, status or account manager?
  - id: deletePublisher
    intent: Remove a publisher from the network
    question: How do I take a publisher off the network?
  - id: getPublisherIdScheduledPosts
    intent: List a publisher's scheduled posts
    question: What posts are scheduled for a publisher?
  - id: getMultiplePublishersAccounts
    intent: Get social accounts for several publishers
    question: Can I fetch social accounts for up to ten publishers at once?
  - id: getPublisherAccounts
    intent: Get a publisher's social accounts
    question: Which social accounts are linked to a publisher?
  - id: addPublisherSocialAccount
    intent: Add a social account to a publisher
    question: How do I link a new Instagram or YouTube account to a publisher?
  - id: updatePublisherSocialAccounts
    intent: Update a publisher's social account metrics
    question: Can I update a publisher's follower count or engagement metrics?
  phrasing_ops: 29
  slug: creatoriq-publisher-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Reporting
  name: CreatorIQ Reporting API
  phrasing_intents:
  - id: getCampaignPosts
    intent: Get statistics for a campaign's posts
    question: How many likes and comments did each post in a campaign get?
  - id: getSummaryReport
    intent: Summarize campaign statistics
    question: How many creators and posts are in each campaign?
  - id: getCampaignsTopInfluencers
    intent: Find top influencers across campaigns
    question: Who are the top creators by number of posts across all campaigns?
  - id: getCampaignPublishersReport
    intent: Get publisher info for campaigns
    question: Which publishers are in each campaign?
  - id: getCampaignVideos
    intent: Get video views for campaign videos
    question: How many views did each campaign video get?
  - id: getInstagramPostsStatistics
    intent: Get Instagram post stats by campaign
    question: What are the Instagram post statistics for each of my campaigns?
  - id: getInstagramWeeklyVideos
    intent: Get Instagram posts from last week
    question: Which Instagram posts were updated in campaigns last week?
  - id: getYoutubeCampaignPosts
    intent: Get YouTube campaign post stats
    question: What are the statistics for YouTube posts in campaigns?
  phrasing_ops: 30
  slug: creatoriq-reporting-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Public social API
  name: CreatorIQ Social API
  phrasing_intents:
  - id: getInstagramStoriesHistory
    intent: Get Instagram stories history
    question: How far back does Instagram story monitoring go for a linked account?
  - id: getSocialAccountData
    intent: Look up a social account by URL or username
    question: How do I find a TikTok or Instagram account's profile data from its URL?
  - id: getSocialPostInfo
    intent: Get information about a social media post
    question: How do I get the details of a specific social media post from its URL?
  - id: getUserInSocialNetwork
    intent: Search a social handle in the CRM
    question: How do I find a creator by their Instagram handle in the CRM?
  - id: getSocialAccountHistory
    intent: Get a social account's subscription and view history
    question: How do I see how a social account's views and subscribers changed over time?
  phrasing_ops: 5
  slug: creatoriq-social-api
- baseURL: https://apis.creatoriq.com
  baseurl_source: declared
  description: Subscription API part
  name: CreatorIQ Subscription API
  phrasing_intents:
  - id: SubscriptionsController_subscribe
    intent: Subscribe to an event
    question: How do I get notifications when a contract or event changes?
  - id: SubscriptionsController_unsubscribe
    intent: Unsubscribe from an event
    question: How do I stop receiving webhook notifications for a campaign?
  - id: SubscriptionsController_getSubscriptions
    intent: List my webhook subscriptions
    question: Which events am I currently subscribed to?
  phrasing_ops: 3
  slug: creatoriq-subscription-api
artifact_total: 50
asyncapis:
- description: ''
  name: Creatoriq Webhooks
  slug: creatoriq-webhooks
collections:
- collection_type: open
  name: CreatorIQ Brand Safety (draft)
  slug: open-creatoriq-brand-safety-draft
- collection_type: open
  name: CreatorIQ SafeIQ Brand Safety API
  slug: open-creatoriq-brand-safety
- collection_type: open
  name: CreatorIQ Campaign APIs
  slug: open-creatoriq-campaigns
- collection_type: open
  name: Conversion Metrics API
  slug: open-creatoriq-conversion-metrics
- collection_type: open
  name: CreatorIQ Ecommerce APIs
  slug: open-creatoriq-ecommerce
- collection_type: open
  name: CreatorIQ CRM LinkTracking API
  slug: open-creatoriq-link-tracking
- collection_type: open
  name: CreatorIQ CRM Lists API
  slug: open-creatoriq-lists
- collection_type: open
  name: CreatorIQ CRM Publishers API
  slug: open-creatoriq-notes
- collection_type: open
  name: CreatorIQ CRM Onesheets API
  slug: open-creatoriq-onesheets
- collection_type: open
  name: CreatorIQ Payments API
  slug: open-creatoriq-payments
- collection_type: open
  name: CreatorIQ CRM Publishers API
  slug: open-creatoriq-publishers
- collection_type: open
  name: CreatorIQ Reporting APIs
  slug: open-creatoriq-reports
- collection_type: open
  name: CreatorIQ Social Account APIs
  slug: open-creatoriq-socials
- collection_type: open
  name: CreatorIQ Divisions APIs
  slug: open-creatoriq-v1-divisions
- collection_type: open
  name: CreatorIQ CRM Campaigns API V2
  slug: open-creatoriq-v2-campaigns
- collection_type: open
  name: CreatorIQ CRM Publishers API V2
  slug: open-creatoriq-v2-publishers
- collection_type: open
  name: CreatorIQ Public APIs
  slug: open-creatoriq-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.creatoriq.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/creatoriq/capabilities/creatoriq-capability-edges.yml
  title: CreatorIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/creatoriq-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.creatoriq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.creatoriq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.creatoriq.com/docs/ciq-api-documentation/o5yqwvpp1lbnb-overview
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.creatoriq.com/docs/ciq-api-documentation/6e239b2598043-creator-iq-crm-publishers-api
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.creatoriq.com/docs/ciq-api-documentation/05lf89tv60rvy-introduction-to-api-keys
- group: auth
  href: https://artifacts.apis.io/creatoriq/authentication/creatoriq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creatoriq-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://www.creatoriq.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.creatoriq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.creatoriq.com/pricing
- group: commercial
  href: https://artifacts.apis.io/creatoriq/plans/creatoriq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creatoriq-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.creatoriq.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creatoriq.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creatoriq.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.creatoriq.com/legal/security
- group: auth
  href: https://artifacts.apis.io/creatoriq/security/creatoriq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/creatoriq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/creatoriq/security/creatoriq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/creatoriq-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.creatoriq.com/trust
- group: auth
  href: https://artifacts.apis.io/creatoriq/security/creatoriq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creatoriq-domain-security.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.creatoriq.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.creatoriq.com/docs/ciq-api-documentation/o5yqwvpp1lbnb-overview
- group: design
  href: https://artifacts.apis.io/creatoriq/lifecycle/creatoriq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/creatoriq-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.creatoriq.com/docs/ciq-api-documentation/6b7999d265a29-changelog
- group: operate
  href: https://artifacts.apis.io/creatoriq/changelog/creatoriq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/creatoriq-changelog.yml
- group: operate
  href: https://artifacts.apis.io/creatoriq/rate-limits/creatoriq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creatoriq-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/creatoriq/conventions/creatoriq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creatoriq-conventions.yml
- group: design
  href: https://artifacts.apis.io/creatoriq/errors/creatoriq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creatoriq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creatoriq/conformance/creatoriq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creatoriq-conformance.yml
- group: design
  href: https://artifacts.apis.io/creatoriq/data-model/creatoriq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creatoriq-data-model.yml
- group: start
  href: https://artifacts.apis.io/creatoriq/sandbox/creatoriq-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/creatoriq-sandbox.yml
- group: design
  href: https://artifacts.apis.io/creatoriq/asyncapi/creatoriq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/creatoriq-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/creatoriq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/creatoriq/llms/creatoriq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creatoriq-llms.txt
- group: other
  href: https://artifacts.apis.io/creatoriq/overlays/_index.yml
  title: ''
  type: Overlay
  url: overlays/_index.yml
- group: commercial
  href: https://artifacts.apis.io/creatoriq/terms/creatoriq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creatoriq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creatoriq/privacy/creatoriq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creatoriq-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/creatoriq/deprecation/creatoriq-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/creatoriq-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/creatoriq/compliance/creatoriq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/creatoriq-compliance.yml
- group: other
  href: https://artifacts.apis.io/creatoriq/eligibility/creatoriq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/creatoriq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/creatoriq/ai-preferences/creatoriq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/creatoriq-ai-preferences.yml
created: '2026-08-11'
description: 'CreatorIQ is an enterprise creator- and influencer-marketing platform used by brands and agencies to discover creators, build and manage a private creator network, run and measure campaigns, handle creator payouts, and report on performance across Instagram, TikTok, YouTube and other social networks. Its public REST API — documented on a Stoplight portal at apidocs.creatoriq.com and served from https://apis.creatoriq.com — exposes the customer''s own CRM: publishers (creators), campaigns, lists, one-sheets, notes, divisions, social accounts and post/account metrics, an asynchronous reporting surface of forty report views, ecommerce promo codes and transactions, affiliate link tracking, conversion metrics, SafeIQ brand-safety scoring, and a Payments API for payouts and payables. A pub/sub webhook API lets integrators subscribe to campaign, creator, one-sheet and list events with MD5 and SHA-256 signed callbacks. Authentication is a single `x-api-key` header issued per partner
  or per division by a CreatorIQ account manager; there is no self-serve signup.'
finops:
- has_sources: true
  method: derived
  name: CreatorIQ Finops
  primary_unit: ''
  service_category: ''
  slug: creatoriq-finops
  template: true
image: https://www.creatoriq.com/hubfs/2025%20Rebrading%20Assets%20%3E%20DO%20NOT%20DELETE/Logos/creatorIQ-logo-new.svg
layout: provider
modified: '2026-10-06'
name: CreatorIQ
nav: Providers
network: true
overview: 'CreatorIQ publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Brand Safety API, Campaign API, Campaign Conversion Metrics API, and 16 more. Tagged areas include Influencer Marketing, Creator Economy, Social Media, Marketing, and Campaign Management.


  The CreatorIQ catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CreatorIQ''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: CreatorIQ Plans Pricing
  plan_count: 0
  slug: creatoriq-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: CreatorIQ Rate Limits
  slug: creatoriq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: CreatorIQ API Rules
  rule_count: 70
  severity_counts:
    error: 51
    hint: 0
    info: 7
    warn: 12
  slug: creatoriq-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 19.5
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.73
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 76.2
  previous_composite: 65.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/creatoriq/creatoriq-2026-08-17T080838.png
security:
- kind: authentication
  name: CreatorIQ Authentication
  slug: creatoriq-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: CreatorIQ Domain Security
  slug: creatoriq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CreatorIQ Vulnerability Disclosure
  slug: creatoriq-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: CreatorIQ Trust Center
  slug: creatoriq-trust-center
  summary_line: ISO/IEC 27001:2022
skill_count: 5
skills:
- name: Onboard a creator into a CreatorIQ campaign
  slug: creatoriq-onboard-creator-to-campaign
  url: https://artifacts.apis.io/creatoriq/skills/creatoriq-onboard-creator-to-campaign.md
- name: Build and publish a CreatorIQ One-Sheet
  slug: creatoriq-pitch-creators-with-a-onesheet
  url: https://artifacts.apis.io/creatoriq/skills/creatoriq-pitch-creators-with-a-onesheet.md
- name: Pull CreatorIQ campaign performance
  slug: creatoriq-pull-campaign-performance
  url: https://artifacts.apis.io/creatoriq/skills/creatoriq-pull-campaign-performance.md
- name: Reconcile CreatorIQ creator payouts
  slug: creatoriq-reconcile-creator-payouts
  url: https://artifacts.apis.io/creatoriq/skills/creatoriq-reconcile-creator-payouts.md
- name: Subscribe to CreatorIQ webhook events and verify them
  slug: creatoriq-subscribe-to-events
  url: https://artifacts.apis.io/creatoriq/skills/creatoriq-subscribe-to-events.md
slug: creatoriq
tags:
- Influencer Marketing
- Creator Economy
- Social Media
- Marketing
- Campaign Management
- Creator CRM
- Social Analytics
- Brand Safety
- Affiliate Marketing
- Creator Payments
- E-Commerce
- Reporting
- Webhook
website: https://www.creatoriq.com/
---
