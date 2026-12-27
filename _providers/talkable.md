---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Talkable Agentic Access
  operation_count: 64
  slug: talkable-agentic-access
  summary_line: 64 operations · 36 acting
api_count: 2
apis:
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Advocate Offers API from Talkable — 4 operation(s) for advocate offers.
  name: Talkable Advocate Offers API
  phrasing_intents:
  - id: findAdvocateOffer
    intent: Get an advocate offer by short code
    question: How do I look up the offer behind a short URL?
  - id: checkOfferClaimLinkStatus
    intent: Check a claim link for an advocate offer
    question: Is a claim link for an advocate offer still valid?
  - id: shareViaEmail
    intent: Email an advocate offer to recipients
    question: How do I email an advocate offer to a list of people?
  - id: shareViaSocialChannel
    intent: Share an advocate offer on a social channel
    question: How do I post an advocate offer on Facebook or LinkedIn?
  phrasing_ops: 4
  slug: talkable-advocate-offers-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Advocate Signup API from Talkable — 1 operation(s) for advocate signup.
  name: Talkable Advocate Signup API
  phrasing_intents:
  - id: advocate_signup
    intent: Receive an advocate signup webhook
    question: How does Talkable notify me when a new advocate signs up?
  phrasing_ops: 1
  slug: talkable-advocate-signup-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Assets API from Talkable — 2 operation(s) for assets.
  name: Talkable Assets API
  phrasing_intents:
  - id: listAssets
    intent: List uploaded assets
    question: Which images and files have I uploaded to my site?
  - id: uploadAsset
    intent: Upload an image or file
    question: How do I upload a logo or image to my site?
  - id: findAsset
    intent: Get an uploaded asset
    question: How do I retrieve one uploaded asset by its ID?
  phrasing_ops: 3
  slug: talkable-assets-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Campaigns API from Talkable — 1 operation(s) for campaigns.
  name: Talkable Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List campaigns
    question: Which campaigns are running on my site?
  phrasing_ops: 1
  slug: talkable-campaigns-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Check Unsubscribe API from Talkable — 1 operation(s) for check unsubscribe.
  name: Talkable Check Unsubscribe API
  phrasing_intents:
  - id: check_unsubscribe
    intent: Check whether a webhook unsubscribe is valid
    question: Is this webhook unsubscribe request signed with my security key?
  phrasing_ops: 1
  slug: talkable-check-unsubscribe-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Claim Links API from Talkable — 1 operation(s) for claim links.
  name: Talkable Claim Links API
  phrasing_intents:
  - id: checkOfferClaimLinkStatus
    intent: Check whether a claim link is active
    question: Is a particular referral claim link still active?
  phrasing_ops: 1
  slug: talkable-claim-links-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Coupons API from Talkable — 2 operation(s) for coupons.
  name: Talkable Coupons API
  phrasing_intents:
  - id: findCoupon
    intent: Look up a coupon by code
    question: What does a specific coupon code offer?
  - id: checkIfGivenCouponCodeBelongsToGivenPerson
    intent: Check a coupon belongs to a person
    question: Does a given coupon code belong to a particular customer?
  phrasing_ops: 2
  slug: talkable-coupons-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Create Coupon API from Talkable — 1 operation(s) for create coupon.
  name: Talkable Create Coupon API
  phrasing_intents:
  - id: create_coupon
    intent: Create a coupon
    question: How do I create a coupon through the create-coupon webhook?
  phrasing_ops: 1
  slug: talkable-create-coupon-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Event API from Talkable — 1 operation(s) for event.
  name: Talkable Event API
  phrasing_intents:
  - id: event
    intent: Receive a Talkable event webhook
    question: How does Talkable send events to my webhook?
  phrasing_ops: 1
  slug: talkable-event-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Friend Email Gating API from Talkable — 1 operation(s) for friend email gating.
  name: Talkable Friend Email Gating API
  phrasing_intents:
  - id: friend_email_gating
    intent: Gating for friend email signups
    question: How do I gate signups so only friends of a referrer can register?
  phrasing_ops: 1
  slug: talkable-friend-email-gating-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Friend Offers API from Talkable — 1 operation(s) for friend offers.
  name: Talkable Friend Offers API
  phrasing_intents:
  - id: markVisitorOfferAsVisited
    intent: Record a visitor clicking a friend offer
    question: How do I track when a visitor clicks a friend offer link?
  phrasing_ops: 1
  slug: talkable-friend-offers-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Loyalty API from Talkable — 5 operation(s) for loyalty.
  name: Talkable Loyalty API
  phrasing_intents:
  - id: listCollectActions
    intent: List a member's loyalty collect actions
    question: What loyalty points has a member collected so far?
  - id: createCollectAction
    intent: Record a loyalty collect action
    question: How do I add a loyalty point collect action for a member?
  - id: listManualAdjustmentActions
    intent: List a member's manual adjustment actions
    question: What manual points adjustments have been made to a member?
  - id: adjustLoyaltyMembersPointsBalance
    intent: Adjust a member's loyalty points balance
    question: How do I give or take loyalty points from a member?
  - id: findLoyaltyMember
    intent: Find a loyalty member
    question: How do I look up a loyalty member by email?
  - id: updateLoyaltyMember
    intent: Update a loyalty member's data
    question: How do I change a loyalty member's custom properties or dates?
  - id: listRedeemActions
    intent: List a member's loyalty redemption actions
    question: What has a member redeemed so far?
  - id: createRedeemAction
    intent: Record a loyalty redemption action
    question: How do I record a member redeeming points for a reward?
  phrasing_ops: 9
  slug: talkable-loyalty-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Metrics API from Talkable — 2 operation(s) for metrics.
  name: Talkable Metrics API
  phrasing_intents:
  - id: calculateMetric
    intent: Calculate a metric over a date range
    question: How do I get a metric like referrals or conversions for a site over a period?
  - id: calculateMetricWithAllSegmentedInformation
    intent: Get a segmented metric value
    question: How do I break a metric down by campaign tags over a date range?
  phrasing_ops: 2
  slug: talkable-metrics-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Offer Claims API from Talkable — 1 operation(s) for offer claims.
  name: Talkable Offer Claims API
  phrasing_intents:
  - id: shareAndClaimOffer
    intent: Share and claim an offer
    question: How do I send a friend an offer link and claim it for the advocate?
  phrasing_ops: 1
  slug: talkable-offer-claims-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Origins API from Talkable — 8 operation(s) for origins.
  name: Talkable Origins API
  phrasing_intents:
  - id: createOrigin
    intent: Create an origin for a site
    question: How do I register a new origin for a site slug?
  - id: createAffiliateMember
    intent: Create an affiliate member origin
    question: How do I add an affiliate member as an origin?
  - id: createEvent
    intent: Create an event origin
    question: How do I record an event as an origin?
  - id: createPurchase
    intent: Create a purchase origin
    question: How do I record a purchase origin for an affiliate or partner?
  - id: createBatchOfAffiliateMembers
    intent: Create affiliate members in bulk
    question: Can I import many affiliate members at once?
  - id: createBatchOfEvents
    intent: Create events in bulk
    question: Can I import many events at once?
  - id: createBatchOfPurchases
    intent: Create purchases in bulk
    question: Can I import many purchases at once?
  - id: markOriginAsRefunded
    intent: Mark an origin as refunded
    question: How do I mark an origin as refunded?
  phrasing_ops: 8
  slug: talkable-origins-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The People API from Talkable — 9 operation(s) for people.
  name: Talkable People API
  phrasing_intents:
  - id: checkIfGivenCouponCodeBelongsToGivenPerson
    intent: Check whether a coupon code belongs to a person
    question: Does a particular coupon code belong to a given advocate?
  - id: findPerson
    intent: Look up a person
    question: How do I find a person by their email or customer ID?
  - id: updatePerson
    intent: Update or create a person
    question: How do I create a new person or update an existing one?
  - id: getFriendsReferredByAdvocate
    intent: List people an advocate referred
    question: Who has an advocate referred?
  - id: getAdvocatesWhoReferredFriend
    intent: List advocates who referred a person
    question: Who referred a particular friend?
  - id: getRewardsReceivedByPerson
    intent: List rewards a person earned
    question: What rewards has a person earned in the referral program?
  - id: getSharesMadeByPerson
    intent: List shares a person made
    question: Which shares has a person made?
  - id: anonymizePerson
    intent: Anonymize a person's personal data
    question: How do I remove a person's personal data?
  phrasing_ops: 10
  slug: talkable-people-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Post Share API from Talkable — 1 operation(s) for post share.
  name: Talkable Post Share API
  phrasing_intents:
  - id: post_share
    intent: Send a post share webhook
    question: How do I send a post share webhook to Talkable?
  phrasing_ops: 1
  slug: talkable-post-share-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Referral API from Talkable — 1 operation(s) for referral.
  name: Talkable Referral API
  phrasing_intents:
  - id: referral
    intent: Receive a referral webhook
    question: How does Talkable send a referral webhook?
  phrasing_ops: 1
  slug: talkable-referral-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Referrals API from Talkable — 3 operation(s) for referrals.
  name: Talkable Referrals API
  phrasing_intents:
  - id: getFriendsReferredByAdvocate
    intent: List people an advocate referred
    question: Who has my advocate referred?
  - id: getAdvocatesWhoReferredFriend
    intent: List advocates who referred a friend
    question: Which advocates referred a particular friend?
  - id: updateReferralStatus
    intent: Approve or void a referral
    question: Can I approve a referral that's still pending?
  phrasing_ops: 3
  slug: talkable-referrals-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Refunds API from Talkable — 1 operation(s) for refunds.
  name: Talkable Refunds API
  phrasing_intents:
  - id: markOriginAsRefunded
    intent: Mark an origin as refunded
    question: How do I mark a referral origin as refunded?
  phrasing_ops: 1
  slug: talkable-refunds-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Reward API from Talkable — 1 operation(s) for reward.
  name: Talkable Reward API
  phrasing_intents:
  - id: reward
    intent: Reward a referral
    question: How do I reward a customer for a successful referral?
  phrasing_ops: 1
  slug: talkable-reward-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Rewards API from Talkable — 3 operation(s) for rewards.
  name: Talkable Rewards API
  phrasing_intents:
  - id: shareAndClaimOffer
    intent: Share an offer with a friend
    question: How do I send a referral offer to a friend's email?
  - id: getRewardsReceivedByPerson
    intent: List rewards a person earned
    question: Which rewards has a referred person earned in the program?
  - id: listRewards
    intent: List rewards for a visitor
    question: What rewards are available to a visitor?
  phrasing_ops: 3
  slug: talkable-rewards-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Shares API from Talkable — 4 operation(s) for shares.
  name: Talkable Shares API
  phrasing_intents:
  - id: shareAndClaimOffer
    intent: Share an offer and claim it for a friend
    question: How do I send a referral offer to a friend's email?
  - id: getSharesMadeByPerson
    intent: List shares made by a person
    question: Which offers has a particular advocate shared?
  - id: shareViaEmail
    intent: Email an offer to recipients
    question: How do I email a referral offer to a list of friends?
  - id: shareViaSocialChannel
    intent: Share an offer on a social channel
    question: How do I post a referral offer on Facebook or Twitter?
  phrasing_ops: 4
  slug: talkable-shares-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Traffic Sources API from Talkable — 1 operation(s) for traffic sources.
  name: Talkable Traffic Sources API
  phrasing_intents:
  - id: listTrafficSources
    intent: List traffic sources
    question: Which traffic sources are sending visitors to my site?
  phrasing_ops: 1
  slug: talkable-traffic-sources-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Unsubscribe API from Talkable — 1 operation(s) for unsubscribe.
  name: Talkable Unsubscribe API
  phrasing_intents:
  - id: unsubscribe
    intent: Unsubscribe a webhook
    question: How do I stop a Talkable webhook from firing?
  phrasing_ops: 1
  slug: talkable-unsubscribe-api
- baseURL: https://www.talkable.com/api/v2
  baseurl_source: declared
  description: The Visitors API from Talkable — 1 operation(s) for visitors.
  name: Talkable Visitors API
  phrasing_intents:
  - id: createVisitor
    intent: Create a visitor for a site
    question: How do I add a new visitor to a Talkable site?
  phrasing_ops: 1
  slug: talkable-visitors-api
artifact_total: 66
asyncapis:
- description: ''
  name: Talkable Webhooks
  slug: talkable-webhooks
collections:
- collection_type: open
  name: Talkable Advocate Offers API
  slug: open-talkable-advocate-offers-api
- collection_type: open
  name: Talkable Advocate Offers Advocate Signup API
  slug: open-talkable-advocate-signup-api
- collection_type: open
  name: Talkable Advocate Offers Assets API
  slug: open-talkable-assets-api
- collection_type: open
  name: Talkable Advocate Offers Campaigns API
  slug: open-talkable-campaigns-api
- collection_type: open
  name: Talkable Advocate Offers Check Unsubscribe API
  slug: open-talkable-check-unsubscribe-api
- collection_type: open
  name: Talkable Advocate Offers Claim Links API
  slug: open-talkable-claim-links-api
- collection_type: open
  name: Talkable Advocate Offers Coupons API
  slug: open-talkable-coupons-api
- collection_type: open
  name: Talkable Advocate Offers Create Coupon API
  slug: open-talkable-create-coupon-api
- collection_type: open
  name: Talkable Advocate Offers Event API
  slug: open-talkable-event-api
- collection_type: open
  name: Talkable Advocate Offers Friend Email Gating API
  slug: open-talkable-friend-email-gating-api
- collection_type: open
  name: Talkable Advocate Offers Friend Offers API
  slug: open-talkable-friend-offers-api
- collection_type: open
  name: Talkable Advocate Offers Loyalty API
  slug: open-talkable-loyalty-api
- collection_type: open
  name: Talkable Advocate Offers Metrics API
  slug: open-talkable-metrics-api
- collection_type: open
  name: Talkable Advocate Offers Offer Claims API
  slug: open-talkable-offer-claims-api
- collection_type: open
  name: Talkable Advocate Offers Origins API
  slug: open-talkable-origins-api
- collection_type: open
  name: Talkable Advocate Offers People API
  slug: open-talkable-people-api
- collection_type: open
  name: Talkable Advocate Offers Post Share API
  slug: open-talkable-post-share-api
- collection_type: open
  name: Talkable Advocate Offers Referral API
  slug: open-talkable-referral-api
- collection_type: open
  name: Talkable Advocate Offers Referrals API
  slug: open-talkable-referrals-api
- collection_type: open
  name: Talkable Advocate Offers Refunds API
  slug: open-talkable-refunds-api
- collection_type: open
  name: Talkable Advocate Offers Reward API
  slug: open-talkable-reward-api
- collection_type: open
  name: Talkable Advocate Offers Rewards API
  slug: open-talkable-rewards-api
- collection_type: open
  name: Talkable Advocate Offers Shares API
  slug: open-talkable-shares-api
- collection_type: open
  name: Talkable Advocate Offers Traffic Sources API
  slug: open-talkable-traffic-sources-api
- collection_type: open
  name: Talkable Advocate Offers Unsubscribe API
  slug: open-talkable-unsubscribe-api
- collection_type: open
  name: Talkable Advocate Offers Visitors API
  slug: open-talkable-visitors-api
common:
- group: other
  href: https://artifacts.apis.io/talkable/capabilities/talkable-capability-edges.yml
  title: Talkable Business Capability Map
  type: CapabilityMap
  url: capabilities/talkable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/talkable/agentic-access/talkable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talkable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/talkable/security/talkable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talkable.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.talkable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.talkable.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.talkable.com/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.talkable.com/api_v2/intro/
- group: company
  title: ''
  type: Blog
  url: https://www.talkable.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/talkable
- group: commercial
  title: ''
  type: Pricing
  url: https://www.talkable.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talkable.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.talkable.com/
- group: agent
  href: https://artifacts.apis.io/talkable/mcp/talkable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/talkable-mcp.yml
- group: auth
  href: https://artifacts.apis.io/talkable/authentication/talkable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talkable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/talkable/scopes/talkable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/talkable-scopes.yml
- group: design
  href: https://artifacts.apis.io/talkable/conventions/talkable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/talkable-conventions.yml
- group: design
  href: https://artifacts.apis.io/talkable/errors/talkable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talkable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talkable/lifecycle/talkable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/talkable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/talkable/conformance/talkable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talkable-conformance.yml
- group: design
  href: https://artifacts.apis.io/talkable/asyncapi/talkable-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/talkable-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/talkable/well-known/talkable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talkable-well-known.yml
- group: build
  href: https://artifacts.apis.io/talkable/packages/talkable-packages.yml
  title: ''
  type: Packages
  url: packages/talkable-packages.yml
- group: build
  href: https://artifacts.apis.io/talkable/packages/talkable-packages.yml
  title: ''
  type: SDKs
  url: packages/talkable-packages.yml
- group: design
  href: https://artifacts.apis.io/talkable/data-model/talkable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talkable-data-model.yml
- group: other
  href: https://artifacts.apis.io/talkable/overlays/talkable-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkable-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/talkable/llms/talkable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talkable-llms.txt
- group: agent
  href: https://artifacts.apis.io/talkable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/talkable/mcp/talkable-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/talkable-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/talkable/rate-limits/talkable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/talkable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/talkable/plans/talkable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talkable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/talkable/changelog/talkable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/talkable-changelog.yml
- group: start
  href: https://artifacts.apis.io/talkable/sandbox/talkable-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/talkable-sandbox.yml
- group: design
  href: https://artifacts.apis.io/talkable/components/talkable-components.yml
  title: ''
  type: Components
  url: components/talkable-components.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.talkable.com/talkable-features
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talkable.com/terms-conditions
- group: start
  title: ''
  type: Login
  url: https://www.talkable.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.talkable.com/contact
- group: commercial
  href: https://artifacts.apis.io/talkable/terms/talkable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/talkable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/talkable/privacy/talkable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/talkable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/talkable/compliance/talkable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/talkable-compliance.yml
- group: other
  href: https://artifacts.apis.io/talkable/eligibility/talkable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/talkable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/talkable/ai-preferences/talkable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/talkable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/talkable/data-license/talkable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/talkable-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://talkable.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://talkable.com/.well-known/skills/index.json
created: '2026-07-17'
description: Talkable is a referral marketing and loyalty platform that helps e-commerce and subscription brands acquire and retain customers through referral programs, loyalty campaigns, and advocacy incentives. It provides a RESTful JSON API (v2) for origins (off-site purchase and event ingestion), offers and shares, referrals, people, coupons, loyalty members, metrics, assets, and traffic sources; native iOS and Android SDKs plus an official Ruby gem; a nine-event webhook surface; and a customer-facing hosted MCP server that lets AI agents operate a Talkable program over the Model Context Protocol using OAuth 2.1 or API keys. Talkable is backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Talkable Finops
  primary_unit: ''
  service_category: ''
  slug: talkable-finops
  template: true
image: https://www.talkable.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.talkable.com over HTTP; 24 tools listed.
  name: Talkable
  slug: talkable
modified: '2026-08-13'
name: Talkable
nav: Providers
network: true
overview: 'Talkable publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Advocate Offers API, Advocate Signup API, Assets API, and 23 more. Tagged areas include Company, Referral Marketing, Loyalty, Marketing, and E-Commerce.


  The Talkable catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Talkable''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, authentication, changelog, and 39 more developer resources.'
plans:
- name: Talkable Plans Pricing
  plan_count: 4
  slug: talkable-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Talkable Rate Limits
  slug: talkable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Talkable API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 8
  slug: talkable-rules
scopes:
- name: Talkable Scopes
  scope_count: 3
  slug: talkable-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.62
  coverage:
    artifact_dirs: 44
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 56.7
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/talkable/talkable-2026-08-17T082242.png
security:
- kind: authentication
  name: Talkable Authentication
  slug: talkable-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Talkable Domain Security
  slug: talkable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Look up and manage a customer (person) for support
  slug: talkable-customer-support-person
  url: https://artifacts.apis.io/talkable/skills/talkable-customer-support-person.md
- name: Manage a loyalty member's points balance
  slug: talkable-loyalty-points
  url: https://artifacts.apis.io/talkable/skills/talkable-loyalty-points.md
- name: Register an off-site purchase or event to close a referral
  slug: talkable-referral-origins-flow
  url: https://artifacts.apis.io/talkable/skills/talkable-referral-origins-flow.md
- name: Share an advocate offer via email or social channel
  slug: talkable-share-offer
  url: https://artifacts.apis.io/talkable/skills/talkable-share-offer.md
slug: talkable
tags:
- Company
- Referral Marketing
- Loyalty
- Marketing
- E-Commerce
- Advocacy
- Rewards
- Customer Acquisition
- Webhook
- MCP
- Loyalty & Incentives
website: https://talkable.com
---
