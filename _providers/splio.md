---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Referral coupon API published as a public Postman collection. Checks and burns coupons for a referrer or a newly referred prospect, authenticated by a SHA-256 hash of the coupon code concatenated with
  name: Splio Referral API
  slug: splio-referral-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Blacklist API from Splio — 4 operation(s) for blacklist.
  name: Splio Blacklist API
  phrasing_intents:
  - id: getDataBlacklistsCellphones
    intent: List blacklisted cellphones
    question: Which phone numbers are on the contact blacklist?
  - id: postDataBlacklistsByChannel
    intent: Add touchpoints to a custom blacklist
    question: How do I add a phone number to a custom blacklist?
  - id: deleteDataBlacklistsByChannelBySource
    intent: Remove touchpoints from a blacklist
    question: How do I unblacklist a phone number?
  - id: getDataBlacklistsEmails
    intent: List blacklisted emails
    question: Which email addresses are on the contact blacklist?
  phrasing_ops: 4
  slug: splio-blacklist-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Contact API from Splio — 13 operation(s) for contact.
  name: Splio Contact API
  phrasing_intents:
  - id: getDataContacts
    intent: List and search contacts
    question: How do I find a contact by email or phone number?
  - id: postDataContacts
    intent: Create a contact
    question: How do I add a new subscriber to my lists?
  - id: postDataContactsBulk
    intent: Create many contacts at once
    question: Can I import a batch of contacts in one request?
  - id: deleteDataContactsBulk
    intent: Delete many contacts at once
    question: Can I remove a batch of contacts asynchronously?
  - id: getDataContactsByIdActivities
    intent: Get a contact's activities
    question: What emails and SMS has a contact received?
  - id: postDataContactsOptout
    intent: Opt out contacts from all lists
    question: How do I unsubscribe a batch of contacts from every list?
  - id: getDataV1Lists
    intent: List membership lists
    question: Which lists are available for contacts?
  - id: postDataContactsByIdListsSubscribe
    intent: Subscribe a contact to lists
    question: How do I add a contact to one or more lists?
  phrasing_ops: 16
  slug: splio-contact-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Coupon API from Splio — 1 operation(s) for coupon.
  name: Splio Coupon API
  phrasing_intents:
  - id: getDataCouponsCategories
    intent: List coupon categories with stats
    question: Which coupon categories exist and how many coupons are in each?
  phrasing_ops: 1
  slug: splio-coupon-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Export API from Splio — 1 operation(s) for export.
  name: Splio Export API
  phrasing_intents:
  - id: getReportsSmtprelayByActionIdRecipients
    intent: List recipients of an email forward campaign
    question: Who received the forwarded emails from a campaign?
  phrasing_ops: 1
  slug: splio-export-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Fields API from Splio — 9 operation(s) for fields.
  name: Splio Fields API
  phrasing_intents:
  - id: postDataFields
    intent: Create a custom field
    question: How do I add a custom field to contacts?
  - id: deleteDataFieldsByScopeById
    intent: Delete a custom field
    question: How do I delete a custom field?
  - id: getDataFieldsContacts
    intent: Get a contact's custom fields
    question: What custom fields are set on a contact?
  - id: getDataFieldsOrders
    intent: List an order's custom fields
    question: Which custom fields exist on an order?
  - id: getDataFieldsOrderLines
    intent: Get ordered product fields
    question: What fields are tracked on each ordered product?
  - id: getDataFieldsProducts
    intent: List a product's custom fields
    question: Which custom fields exist on a product?
  - id: getDataFieldsRewards
    intent: List a reward's custom fields
    question: What custom fields are set on a loyalty reward?
  - id: getDataFieldsMembers
    intent: List a loyalty member's custom fields
    question: Which custom fields exist on a loyalty member?
  phrasing_ops: 9
  slug: splio-fields-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Filter API from Splio — 1 operation(s) for filter.
  name: Splio Filter API
  phrasing_intents:
  - id: getTargetFiltersByScope
    intent: Get saved filters for a scope
    question: What saved filters are available for contacts?
  phrasing_ops: 1
  slug: splio-filter-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The General API from Splio — 2 operation(s) for general.
  name: Splio General API
  phrasing_intents:
  - id: postAuthenticate
    intent: Get a JSON Web Token
    question: How do I get a bearer token to call the Splio API?
  - id: getPing
    intent: Ping the API to test it
    question: Is the Splio API up and responding?
  phrasing_ops: 2
  slug: splio-general-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Group API from Splio — 5 operation(s) for group.
  name: Splio Group API
  phrasing_intents:
  - id: postTargetGroups
    intent: Create a contact group
    question: How do I create a group of up to 10,000 contacts?
  - id: postTargetGroupsByIdAdd
    intent: Add contacts to a group
    question: How do I add more contacts to an existing group?
  - id: postTargetGroupsByIdClear
    intent: Remove all contacts from a group
    question: How do I empty a group of every contact?
  - id: getTargetGroupsList
    intent: List contact groups
    question: Which contact groups do I have?
  - id: postTargetGroupsByIdRemove
    intent: Remove contacts from a group
    question: How do I take specific contacts out of a group?
  phrasing_ops: 5
  slug: splio-group-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Loyalty API from Splio — 1 operation(s) for loyalty.
  name: Splio Loyalty API
  phrasing_intents:
  - id: getLoyaltyV2ContactsByIdPoints
    intent: List a contact's points history
    question: How do I see a customer's points history?
  phrasing_ops: 1
  slug: splio-loyalty-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Members API from Splio — 6 operation(s) for members.
  name: Splio Members API
  phrasing_intents:
  - id: postLoyaltyMembers
    intent: Add a member to a loyalty program
    question: How do I enroll a new customer into a loyalty program?
  - id: getLoyaltyMembersByCardCodeRules
    intent: Check a member's rule completion
    question: Has a loyalty member completed all the rules of a program?
  - id: getLoyaltyMembersByIdBalance
    intent: Get a member's point balance
    question: How many loyalty points does a member have?
  - id: postLoyaltyMembersByCardCodeOptout
    intent: Expire a loyalty member
    question: How do I remove a loyalty member from a program by card code?
  - id: getLoyaltyMembersById
    intent: Get a loyalty member's membership details
    question: What are the membership details for a loyalty cardholder?
  - id: patchLoyaltyMembersById
    intent: Update a loyalty member's details
    question: How do I change a loyalty member's birthday or program joined date?
  - id: postLoyaltyMembersByCardCodeTierChange
    intent: Change a loyalty member's tier
    question: How do I promote a loyalty member to a higher tier?
  phrasing_ops: 7
  slug: splio-members-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The One Shot API from Splio — 3 operation(s) for one shot.
  name: Splio One Shot API
  phrasing_intents:
  - id: get_new-endpoint
    intent: Read a one-shot campaign
    question: Can I read a one-shot campaign by its ID?
  - id: get_v1one-shot
    intent: Create a one-shot campaign
    question: How do I send a one-off campaign to a filter?
  - id: post_v1one-shotstop{id}
    intent: Stop a one-shot campaign
    question: Can I stop a one-shot campaign before it sends?
  phrasing_ops: 3
  slug: splio-one-shot-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Points API from Splio — 2 operation(s) for points.
  name: Splio Points API
  phrasing_intents:
  - id: postLoyaltyV1MembersByCardCodeCredit
    intent: Credit points to a loyalty member
    question: How do I add points to a member's loyalty card?
  - id: getLoyaltyPoints
    intent: List loyalty points
    question: How do I see a member's loyalty points?
  phrasing_ops: 2
  slug: splio-points-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Programs API from Splio — 4 operation(s) for programs.
  name: Splio Programs API
  phrasing_intents:
  - id: getLoyaltyPrograms
    intent: List loyalty programs
    question: Which loyalty programs exist in Splio?
  - id: getLoyaltyV1ProgramsByIdMembers
    intent: List members of a loyalty program
    question: Who is enrolled in a particular loyalty program?
  - id: getLoyaltyProgramsById
    intent: Get a loyalty program
    question: What are the details of one loyalty program?
  - id: getLoyaltyProgramsByIdTiers
    intent: List tiers of a loyalty program
    question: What tiers does a loyalty program have?
  phrasing_ops: 4
  slug: splio-programs-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Reward API from Splio — 11 operation(s) for reward.
  name: Splio Reward API
  phrasing_intents:
  - id: getLoyaltyV2ContactsByIdRewards
    intent: List a contact's granted and used rewards
    question: Which rewards has a loyalty member already used?
  - id: postLoyaltyV1Rewards
    intent: Create a new reward
    question: How do I add a new reward to my loyalty program?
  - id: getLoyaltyV1RewardsById
    intent: Get a reward's details
    question: What are the details of a reward I created?
  - id: patchLoyaltyV1RewardsById
    intent: Update a reward
    question: Can I change the description or image of an existing reward?
  - id: getLoyaltyV1RewardsByIdAttributions
    intent: List grants of one reward
    question: Who has been granted a particular reward?
  - id: getLoyaltyV2Rewards
    intent: List loyalty rewards
    question: Which rewards exist in my loyalty program?
  - id: postLoyaltyRewardsEligibilityByCardCode
    intent: Find rewards a member is eligible for
    question: Which rewards is a loyalty member eligible to earn?
  - id: postLoyaltyV1RewardsByIdGrant
    intent: Grant a reward to a member
    question: How do I give a reward to a loyalty member?
  phrasing_ops: 12
  slug: splio-reward-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Reward stock and codes API from Splio — 1 operation(s) for reward stock and codes.
  name: Splio Reward stock and codes API
  phrasing_intents:
  - id: postLoyaltyRewardsByIdInstancesSend
    intent: Upload personalized codes for a reward
    question: How do I add my own codes to a reward instead of generating them?
  phrasing_ops: 1
  slug: splio-reward-stock-and-codes-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Sales data API from Splio — 14 operation(s) for sales data.
  name: Splio Sales data API
  phrasing_intents:
  - id: getDataV1Orders
    intent: List orders
    question: How do I get all the orders in Splio?
  - id: postDataV1Orders
    intent: Create an order or abandoned cart
    question: How do I create a new order from a cart?
  - id: deleteDataOrdersById
    intent: Delete an order or abandoned cart
    question: How do I delete an order I no longer need?
  - id: getDataV1OrdersById
    intent: Get an order or abandoned cart
    question: How do I look up one order by its external id?
  - id: getDataV2OrdersById
    intent: Get an order with its status
    question: How do I see an order's status along with its data?
  - id: patchDataV3OrdersById
    intent: Edit an order or abandoned cart
    question: How do I change the salesperson on an order?
  - id: getDataV1OrdersAbandoned
    intent: List abandoned carts
    question: Which carts have been abandoned by customers?
  - id: getDataV2Orders
    intent: List orders with their status
    question: Which of my orders are still open?
  phrasing_ops: 18
  slug: splio-sales-data-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Universe API from Splio — 2 operation(s) for universe.
  name: Splio Universe API
  phrasing_intents:
  - id: getUniversesConsumption
    intent: Get email and SMS consumption for the last year
    question: How many emails and SMS messages has my universe sent over the last year?
  - id: getUniversesUniqueKey
    intent: Get the unique key used for contacts
    question: Which field does my universe use to identify contacts — email, phone or a custom field?
  phrasing_ops: 2
  slug: splio-universe-api
artifact_total: 28
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://splio.com/feed/
- group: other
  href: https://artifacts.apis.io/splio/capabilities/splio-capability-edges.yml
  title: Splio Business Capability Map
  type: CapabilityMap
  url: capabilities/splio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-customer-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-customer-platform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-messaging-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-messaging-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-campaign-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-campaign-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-campaign-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-campaign-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-content-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-interactions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-interactions-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/splio/security/splio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://splio.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev-scp.splio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev-scp.splio.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dev-scp.splio.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dev-scp.splio.com/docs/how-splio-customer-platform-works
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.splio.com/kb/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.splio.com/kb/en
- group: company
  title: ''
  type: Blog
  url: https://splio.com/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Splio
- group: operate
  title: ''
  type: Roadmap
  url: https://helpcenter.splio.com/kb/en/splio-roadmap-446541
- group: start
  title: ''
  type: SignUp
  url: https://splio.com/en/book-a-demo/
- group: start
  title: ''
  type: Login
  url: https://www.sp-ring.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://splio.com/en/legal-notices/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://splio.com/en/personal-data-protection-policy/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/10206569/TzRX9kyT
- group: operate
  title: ''
  type: StatusPage
  url: https://status.splio.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://helpcenter.splio.com/kb/en/splio-product-updates-405810
- group: agent
  href: https://artifacts.apis.io/splio/llms/splio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splio-llms.txt
- group: agent
  href: https://artifacts.apis.io/splio/well-known/splio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splio-well-known.yml
- group: other
  href: https://artifacts.apis.io/splio/well-known/splio-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/splio-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/splio/authentication/splio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splio-authentication.yml
- group: design
  href: https://artifacts.apis.io/splio/conventions/splio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splio-conventions.yml
- group: design
  href: https://artifacts.apis.io/splio/conventions/splio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/splio-conventions.yml
- group: design
  href: https://artifacts.apis.io/splio/lifecycle/splio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/splio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/splio/lifecycle/splio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/splio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/splio/conformance/splio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splio-conformance.yml
- group: design
  href: https://artifacts.apis.io/splio/errors/splio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/splio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/splio/data-model/splio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/splio-data-model.yml
- group: build
  href: https://artifacts.apis.io/splio/packages/splio-packages.yml
  title: ''
  type: Packages
  url: packages/splio-packages.yml
- group: build
  href: https://artifacts.apis.io/splio/packages/splio-packages.yml
  title: ''
  type: SDKs
  url: packages/splio-packages.yml
- group: auth
  href: https://artifacts.apis.io/splio/conformance/splio-conformance.yml
  title: ''
  type: Compliance
  url: conformance/splio-conformance.yml
- group: design
  href: https://artifacts.apis.io/splio/components/splio-components.yml
  title: ''
  type: Components
  url: components/splio-components.yml
- group: operate
  href: https://artifacts.apis.io/splio/rate-limits/splio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/splio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/splio/plans/splio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/splio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/splio/changelog/splio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/splio-changelog.yml
- group: agent
  href: https://artifacts.apis.io/splio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/splio/terms/splio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/splio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/splio/privacy/splio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/splio-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/splio/data-license/splio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/splio-data-license.yml
created: '2026-08-29'
description: Splio is a Paris-headquartered customer marketing platform for retail, e-commerce, restaurant and travel brands, combining a Customer Data Platform, omnichannel marketing automation (email, SMS, WhatsApp, push), loyalty and rewards programs, mobile wallet cards and Tinyclues-derived predictive AI targeting into one "Splio Customer Platform". Brands integrate it through a JWT-authenticated REST API on api.splio.com covering contacts, custom fields, blacklists, orders, abandoned carts, products, stores, targeting groups and filters, loyalty members, points, tiers, programs and reward grant/burn, plus separate Messaging, Campaign, Content and Interactions APIs, a Datahub SFTP/CSV import path, and packaged connectors for Shopify, Magento, PrestaShop, Meta/Google/TikTok/Snapchat Ads, Criteo, Zendesk, OneSignal and Make.
finops:
- has_sources: true
  method: derived
  name: Splio Finops
  primary_unit: ''
  service_category: ''
  slug: splio-finops
  template: true
image: https://splio.com/wp-content/uploads/2022/05/3250_Splio_Logo_RGB-2.png
layout: provider
modified: '2026-10-06'
name: Splio
nav: Providers
network: true
overview: 'Splio publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Referral API, Blacklist API, Contact API, and 15 more. Tagged areas include Marketing Automation, Customer Data Platform, Loyalty, CRM, and Email Marketing.


  The Splio catalog on APIs.io includes 1 Spectral governance ruleset.


  Splio''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 41 more developer resources.'
plans:
- name: Splio Plans Pricing
  plan_count: 0
  slug: splio-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: Splio Rate Limits
  slug: splio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Splio API Rules
  rule_count: 58
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 21
  slug: splio-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 20.4
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.87
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 60.6
    developer_ergonomics: 69.2
    discoverability: 89.3
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 58.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.1
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/splio/splio-2026-09-02T160514.png
security:
- kind: authentication
  name: Splio Authentication
  slug: splio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Splio Domain Security
  slug: splio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: splio-enroll-loyalty-member
  slug: splio-enroll-loyalty-member
  url: https://artifacts.apis.io/splio/skills/splio-enroll-loyalty-member.md
- name: splio-manage-consent-and-suppression
  slug: splio-manage-consent-and-suppression
  url: https://artifacts.apis.io/splio/skills/splio-manage-consent-and-suppression.md
- name: splio-send-transactional-email
  slug: splio-send-transactional-email
  url: https://artifacts.apis.io/splio/skills/splio-send-transactional-email.md
- name: splio-sync-ecommerce-data
  slug: splio-sync-ecommerce-data
  url: https://artifacts.apis.io/splio/skills/splio-sync-ecommerce-data.md
slug: splio
tags:
- Marketing Automation
- Customer Data Platform
- Loyalty
- CRM
- Email Marketing
- SMS
- Mobile Wallet
- Retail
- E-Commerce
- Predictive AI
- Customer Engagement
- France
website: https://splio.com/en/
---
