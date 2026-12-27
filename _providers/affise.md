---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    agent_skills: partial
    agentic_access: derived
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 4
  name: Affise Agentic Access
  operation_count: 216
  slug: affise-agentic-access
  summary_line: 216 operations · 76 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Mobile Measurement Partner API enabling mobile app attribution tracking, install measurement, event tracking, and audience analytics for iOS, Android, and cross-platform mobile applications.
  name: Affise MMP API
  slug: affise-mmp-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Ad cost reporting
  name: Affise Admin Adcosts API
  phrasing_intents:
  - id: get31Adcosts
    intent: Get ad cost data for an offer
    question: What did my campaigns spend on a particular offer?
  - id: post31Adcosts
    intent: Record or update ad costs
    question: How do I record the ad spend I paid an affiliate?
  - id: delete31Adcosts
    intent: Delete ad costs
    question: Can I remove an ad cost entry I recorded by mistake?
  phrasing_ops: 3
  slug: affise-admin-adcosts-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Admin operations on advertisers
  name: Affise Admin Advertisers API
  phrasing_intents:
  - id: get30AdminAdvertiserById
    intent: Get an advertiser
    question: How do I look up an advertiser's details by ID?
  - id: post30AdminAdvertiserById
    intent: Edit an advertiser
    question: How do I change an advertiser's contact email or password?
  - id: get30AdminAdvertisers
    intent: List advertisers
    question: Which advertisers are set up in Affise?
  - id: post30AdminAdvertiser
    intent: Add an advertiser
    question: How do I create a new advertiser account?
  - id: post30AdminAdvertiserByIdSendpass
    intent: Email an advertiser their password
    question: How do I send a new password to an advertiser by email?
  - id: post30AdminAdvertiserEnableAffiliate
    intent: Un-blacklist an affiliate for advertisers
    question: How do I let an affiliate work with several advertisers again?
  - id: post30AdminAdvertiserDisableAffiliate
    intent: Blacklist an affiliate for advertisers
    question: How do I stop an affiliate from working with certain advertisers?
  phrasing_ops: 7
  slug: affise-admin-advertisers-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Admin operations on affiliates (partners)
  name: Affise Admin Affiliates API
  phrasing_intents:
  - id: get30AdminPartners
    intent: List affiliates
    question: Which affiliates have a balance?
  - id: post30AdminPartner
    intent: Create an affiliate partner
    question: How do I add a new affiliate to the network?
  - id: get30AdminPartnerById
    intent: Get an affiliate
    question: What are the details of one affiliate?
  - id: post30AdminPartnerById
    intent: Edit an affiliate
    question: How do I change an existing affiliate's password or status?
  - id: post30AdminPartnersMassUpdate
    intent: Update many affiliates at once
    question: Can I change the status of several affiliates in one request?
  - id: post30AdminPartnerPasswordById
    intent: Reset an affiliate's password
    question: Can I reset the password of an existing affiliate?
  - id: post30AdminPartnerByIdLocale
    intent: Set an affiliate's locale
    question: How do I set an affiliate's language and timezone?
  - id: post31PartnerAuth
    intent: Check affiliate login credentials
    question: How do I verify an affiliate's email and password?
  phrasing_ops: 9
  slug: affise-admin-affiliates-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: KPI and block-logs automation
  name: Affise Admin Automation API
  phrasing_intents:
  - id: get31AutomationKpi
    intent: List KPI automation
    question: Which rules trigger automations based on KPI thresholds?
  - id: post31AutomationKpi
    intent: Create a KPI automation
    question: How do I auto-block offers that hit a KPI goal?
  - id: post31AutomationKpiById
    intent: Edit a KPI automation
    question: Can I change the KPI goal on an existing automation?
  - id: delete31AutomationKpiById
    intent: Remove a KPI automation
    question: How do I stop a KPI automation?
  - id: get31AutomationKpiChangeLogs
    intent: List KPI automation changes
    question: Who changed KPI automations and when?
  - id: get31AutomationKpiBlockLogs
    intent: List KPI automation block logs
    question: Which offers were blocked by KPI automations?
  - id: get31AutomationCrAndSubBlockLogs
    intent: List CR and sub block logs
    question: Which offers were blocked on conversion rate or sub?
  phrasing_ops: 7
  slug: affise-admin-automation-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Advertiser invoice management
  name: Affise Admin Billing API
  phrasing_intents:
  - id: get30AdminAdvertiserInvoices
    intent: List advertiser invoices
    question: Which invoices have been issued to an advertiser?
  - id: post30AdminAdvertiserInvoice
    intent: Add an advertiser invoice
    question: How do I add a new invoice for an advertiser?
  - id: get30AdminAdvertiserInvoiceByNumber
    intent: Get an advertiser invoice
    question: How do I view one invoice by its number?
  - id: post30AdminAdvertiserInvoiceByNumber
    intent: Edit an advertiser invoice
    question: Can I change the status or comment on an existing invoice?
  phrasing_ops: 4
  slug: affise-admin-billing-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Admin conversion editing and import
  name: Affise Admin Conversions API
  phrasing_intents:
  - id: post30AdminConversionEdit
    intent: Edit conversions by ID
    question: How do I change the status or revenue of specific conversions by their IDs?
  - id: post30AdminConversionEditByAdvertiser
    intent: Edit conversions owned by an advertiser
    question: Can I edit conversions that belong to a particular advertiser, and what happens if one doesn't?
  - id: post30AdminConversionImport
    intent: Import a single conversion
    question: How do I import one conversion from a partner click into Affise?
  - id: post30AdminConversionsImport
    intent: Import many conversions at once
    question: How do I bulk import a list of conversions from a partner?
  phrasing_ops: 4
  slug: affise-admin-conversions-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Admin offer management — create, edit, delete, mass-update, categories, sources, creatives
  name: Affise Admin Offers API
  phrasing_intents:
  - id: post30AdminOffer
    intent: Add an offer
    question: How do I create a new offer for an advertiser?
  - id: post30AdminOfferById
    intent: Edit an offer
    question: How do I change the tracking URL of an existing offer?
  - id: get30OffersCount
    intent: Count active offers
    question: How many offers are currently active?
  - id: getUiOffersAvailableForByAffiliateId
    intent: List offers available to an affiliate
    question: Which offers can a given affiliate see on the partner panel?
  - id: post30AdminOfferDelete
    intent: Delete an offer
    question: How do I delete an offer?
  - id: get31OffersByIdPrivacy
    intent: List affiliates enabled or disabled on an offer
    question: Which affiliates have access to a private offer?
  - id: get30AdminOfferSources
    intent: List offer sources
    question: What sources are available for offers?
  - id: post30AdminOfferSource
    intent: Create a source
    question: How do I create a new source for managing offers?
  phrasing_ops: 26
  slug: affise-admin-offers-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Other admin endpoints — domains, currencies, custom fields, payment systems
  name: Affise Admin Other API
  phrasing_intents:
  - id: get31Browsers
    intent: List browsers
    question: Which browser names and codes can I use for targeting?
  - id: get31Cities
    intent: List cities in a country
    question: Which cities are available in a given country?
  - id: get30AdminCurrency
    intent: List currencies
    question: Which currencies are available for payouts?
  - id: get30AdminCustomFields
    intent: List custom fields
    question: What custom fields are configured for signups?
  - id: get31Devices
    intent: List devices
    question: Which device types and models are supported?
  - id: get30AdminDomains
    intent: List domains
    question: Which domains are configured for my account?
  - id: get30AdminPaymentSystems
    intent: List payment systems
    question: Which payment systems can I use for payouts?
  phrasing_ops: 7
  slug: affise-admin-other-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate payments API. Available for Expand, Custom and Trial plans.
  name: Affise Admin Payments API
  phrasing_intents:
  - id: get31Payments
    intent: List payment invoices
    question: Which payment invoices were created between two dates?
  - id: get31PaymentsById
    intent: Get a payment invoice
    question: What is the status and sum of one payment invoice?
  - id: post31PaymentsById
    intent: Update a payment invoice
    question: Can I change the status of a payment invoice?
  - id: post31PaymentsCreateForAffiliate
    intent: Create a payment invoice for an affiliate
    question: How do I create a payment invoice for one affiliate?
  - id: post31PaymentsGenerate
    intent: Generate payment invoices for affiliates
    question: Can I generate payment invoices for several affiliates at once?
  - id: post31PaymentsByIdAddCorrection
    intent: Add a correction to a payment invoice
    question: How do I correct the revenue on a payment invoice?
  - id: delete31PaymentsDelCorrectionById
    intent: Remove a correction from a payment
    question: Can I remove a correction value from a payment invoice?
  - id: delete31PaymentsDeleteById
    intent: Delete a payment invoice
    question: Can I delete a single payment invoice?
  phrasing_ops: 10
  slug: affise-admin-payments-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Admin presets management
  name: Affise Admin Presets API
  phrasing_intents:
  - id: get31Presets
    intent: List admin presets
    question: Which admin presets are available to my API key?
  - id: post31Presets
    intent: Create an admin preset
    question: How do I create a preset for a new admin user?
  - id: post31PresetsByPresetId
    intent: Update an admin preset
    question: Can I change the permissions on an existing preset?
  - id: delete31PresetsByPresetId
    intent: Delete an admin preset
    question: How do I remove an admin preset?
  phrasing_ops: 4
  slug: affise-admin-presets-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Admin smartlinks — categories management
  name: Affise Admin Smartlinks API
  phrasing_intents:
  - id: get30AdminSmartlinkCategories
    intent: List SmartLink categories
    question: Which categories are available for SmartLink offers?
  - id: get30AdminSmartlinkCategoryByIdOffersCount
    intent: Count offers in a SmartLink category
    question: How many offers are in a given SmartLink category?
  - id: post30AdminSmartlinkCategory
    intent: Create a SmartLink category
    question: How do I create a new category for SmartLink offers?
  - id: post30AdminSmartlinkCategoryById
    intent: Edit a SmartLink category
    question: Can I rename an existing SmartLink category?
  - id: post30AdminSmartlinkCategoryByIdRemove
    intent: Remove a SmartLink category
    question: How do I delete a SmartLink category?
  phrasing_ops: 5
  slug: affise-admin-smartlinks-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Statistics endpoints available to admin (includes admin-only and multi-role)
  name: Affise Admin Stats API
  phrasing_intents:
  - id: get30StatsCustom
    intent: Get custom statistics
    question: How do I pull custom stats for a date range?
  - id: get30StatsConversionsbyid
    intent: Get a single conversion
    question: How do I look up one conversion by its ID?
  - id: get30StatsConversions
    intent: List conversions
    question: How do I list all conversions for an offer?
  - id: get30StatsGetbydate
    intent: Get stats for a date range
    question: How do I get stats for a whole date range?
  - id: get30StatsGetbyhour
    intent: Get hourly statistics
    question: How do I see hourly stats for an advertiser and offer over a date range?
  - id: get30StatsGetbyprogram
    intent: Get stats by offer
    question: How do I get stats for one offer?
  - id: get30StatsGetbyadvertiser
    intent: Get stats by advertiser
    question: How do I get stats for one advertiser?
  - id: get30StatsGetbyaccountmanager
    intent: Get stats by account manager
    question: How do I get stats for one account manager?
  phrasing_ops: 32
  slug: affise-admin-stats-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Ticket management — list, view, approve/reject affiliate connections to offers and SmartLinks
  name: Affise Admin Tickets API
  phrasing_intents:
  - id: get30AdminTicketById
    intent: Get an admin support ticket
    question: How do I read the details of one admin support ticket?
  - id: get30AdminTickets
    intent: List admin tickets
    question: Can I see all the helpdesk tickets for an offer?
  - id: post30AdminTicketByIdOffer
    intent: Approve or reject an offer connection ticket
    question: How do I approve an admin ticket that wants to connect an affiliate to an offer?
  - id: post30AdminTicketByIdSmartlink
    intent: Approve or reject a SmartLink connection ticket
    question: How do I approve an admin ticket that wants to connect an affiliate to a SmartLink?
  phrasing_ops: 4
  slug: affise-admin-tickets-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Admin user management
  name: Affise Admin Users API
  phrasing_intents:
  - id: get30AdminUsers
    intent: List admin users
    question: Who are the admin users in Affise?
  - id: post30AdminUser
    intent: Add an admin user
    question: How do I add a new admin user?
  - id: get30AdminUserById
    intent: Get an admin user
    question: How do I look up one admin user by ID?
  - id: post30AdminUserById
    intent: Edit an admin user
    question: How do I change an admin user's email or roles?
  - id: post30AdminUserApiKeyById
    intent: Rotate an admin user's API key
    question: How do I rotate an admin user's API key?
  - id: post30AdminUserByIdPassword
    intent: Change an admin user's password
    question: How do I reset an admin user's password?
  - id: post31UserByIdPermissions
    intent: Update an admin user's permissions
    question: How do I change what an admin user is allowed to do?
  - id: post31PubAuth
    intent: Get an admin user's API key by login
    question: How do I get an admin user's API key from their email and password?
  phrasing_ops: 8
  slug: affise-admin-users-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Advertiser registration and login
  name: Affise Advertiser Auth API
  phrasing_intents:
  - id: post31AdvertiserRegistration
    intent: Register a new advertiser account
    question: How do I sign up a new advertiser account?
  - id: post31AdvertiserLogin
    intent: Log in an advertiser and get tokens
    question: How do I authenticate an existing advertiser?
  phrasing_ops: 2
  slug: affise-advertiser-auth-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Advertiser offer listing
  name: Affise Advertiser Offers API
  phrasing_intents:
  - id: get31AdvertiserOffers
    intent: List offers available to my advertiser account
    question: Which offers are available to my advertiser account?
  - id: get31AdvertiserOffersById
    intent: Get one offer from my advertiser account
    question: How do I look up a single offer by ID in my advertiser account?
  - id: get30Offers
    intent: List offers (legacy v3.0)
    question: Can I search the v3.0 offers list by title or ID?
  - id: get30OfferById
    intent: Get one offer (legacy v3.0)
    question: How do I fetch a single offer by ID using the v3.0 API?
  - id: get30OfferCategories
    intent: List offer categories (legacy v3.0)
    question: What categories are available for offers in the v3.0 API?
  phrasing_ops: 5
  slug: affise-advertiser-offers-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Statistics endpoints available to advertiser (multi-role only)
  name: Affise Advertiser Stats API
  phrasing_intents:
  - id: get30StatsCustom
    intent: Get custom statistics for a date range
    question: Can I pull custom stats for a specific date range and currency?
  - id: get30StatsConversions
    intent: Get conversions for a date range
    question: Can I see conversions for a specific date range?
  - id: get30StatsGetbydate
    intent: Get daily stats for a date range
    question: Can I get daily statistics for a date range?
  - id: get30StatsGetbyhour
    intent: Get hourly stats for a date range
    question: Can I get hourly statistics for a date range?
  - id: get30StatsGetbyprogram
    intent: Get stats grouped by offer
    question: Can I see stats grouped by offer for a date range?
  - id: get30StatsGetbycountries
    intent: Get stats grouped by country
    question: Can I see stats grouped by country for a date range?
  - id: get30StatsGetbybrowsers
    intent: Get browser stats
    question: Which web browsers drive the most conversions for my offers?
  - id: get30StatsGetbybrowsersversion
    intent: Get browser version stats
    question: What share of my traffic comes from mobile browser versions?
  phrasing_ops: 21
  slug: affise-advertiser-stats-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate conversion import
  name: Affise Affiliate Conversions API
  phrasing_intents:
  - id: post40AffiliateConversionImport
    intent: Import one affiliate conversion
    question: How do I import a single affiliate conversion for an offer?
  - id: post40AffiliateConversionsImport
    intent: Import several affiliate conversions
    question: Can I import a batch of affiliate conversions at once?
  phrasing_ops: 2
  slug: affise-affiliate-conversions-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate news feed
  name: Affise Affiliate News API
  phrasing_intents:
  - id: get30News
    intent: List news posts
    question: What news posts are pinned to the top?
  - id: get30NewsById
    intent: Get a news post
    question: How do I read one news post by its ID?
  phrasing_ops: 2
  slug: affise-affiliate-news-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate offer listing, live offers, activation
  name: Affise Affiliate Offers API
  phrasing_intents:
  - id: get30PartnerOffers
    intent: List offers available to my partner account
    question: Which offers are available to my partner account?
  - id: get30PartnerLiveOffers
    intent: List offers my partner account can activate
    question: Which offers can my partner account activate?
  - id: post30PartnerActivationOffer
    intent: Activate an offer for my partner account
    question: How do I activate an offer for my partner account?
  - id: get31OffersPromocodes
    intent: List promo codes for offers
    question: What promo codes exist for an offer?
  - id: get30Offers
    intent: List offers across all advertisers
    question: Which offers are available across all advertisers?
  - id: get30OfferById
    intent: Get an offer's full details
    question: What are the full details of an offer?
  - id: get30OfferCategories
    intent: List offer categories
    question: What categories are offers grouped into?
  phrasing_ops: 7
  slug: affise-affiliate-offers-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate balance, product feeds
  name: Affise Affiliate Other API
  phrasing_intents:
  - id: get30Balance
    intent: Get my affiliate balance
    question: How much money do I have in my affiliate account?
  - id: get31ProductFeedByProductFeedIdItems
    intent: List items in a product feed
    question: What products are in a product feed I'm tracking?
  phrasing_ops: 2
  slug: affise-affiliate-other-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate tracking pixels
  name: Affise Affiliate Pixels API
  phrasing_intents:
  - id: get30PartnerPixels
    intent: List partner pixels
    question: Which tracking pixels does my partner account have?
  - id: addPartnerPixel
    intent: Add a partner tracking pixel
    question: How do I add a pixel to an offer for my partner account?
  - id: post30PartnerPixelById
    intent: Edit a partner pixel
    question: Can I change the code of a pixel I already added?
  - id: delete30PartnerPixelByIdRemove
    intent: Delete a partner pixel
    question: How do I remove a pixel from my partner account?
  phrasing_ops: 4
  slug: affise-affiliate-pixels-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate postback management
  name: Affise Affiliate Postbacks API
  phrasing_intents:
  - id: get30AdminPostbacks
    intent: List a partner's postbacks
    question: Which postbacks has a partner set up?
  - id: post30PartnerPostback
    intent: Add a partner postback
    question: How do I send a conversion to a partner's postback URL?
  - id: post30PartnerPostbackById
    intent: Edit a partner postback
    question: Can I change the URL of an existing postback?
  - id: delete30PartnerPostbackByIdRemove
    intent: Delete a partner postback
    question: How do I remove one postback from a partner?
  - id: delete30PartnerPostbacksByOffers
    intent: Delete partner postbacks by offer
    question: Can I remove all postbacks for several offers at once?
  - id: delete30PartnerPostbacksByAffiliates
    intent: Delete partner postbacks by affiliate
    question: Can I remove partner postbacks for a list of affiliates?
  phrasing_ops: 6
  slug: affise-affiliate-postbacks-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate profile, API key
  name: Affise Affiliate Profile API
  phrasing_intents:
  - id: get31PartnerMe
    intent: Get my own partner profile
    question: How do I see my own affiliate partner profile?
  - id: post31PartnerApiKey
    intent: Rotate my partner API key
    question: How do I rotate my own affiliate partner API key?
  phrasing_ops: 2
  slug: affise-affiliate-profile-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Affiliate smartlinks, referrals
  name: Affise Affiliate Smartlinks API
  phrasing_intents:
  - id: get30PartnerSmartlinkCategories
    intent: List SmartLink categories
    question: What SmartLink categories can I create links in?
  - id: get30PartnerSmartlinkCategoryByIdOffersCount
    intent: Count offers in a SmartLink category
    question: How many offers are in a SmartLink category?
  phrasing_ops: 2
  slug: affise-affiliate-smartlinks-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Statistics endpoints available to affiliate (multi-role + affiliate-only)
  name: Affise Affiliate Stats API
  phrasing_intents:
  - id: get30StatsCustom
    intent: Get custom statistics for a date range
    question: How do I pull custom stats for a date range?
  - id: get30StatsConversions
    intent: Get conversions
    question: How do I see the conversions for a date range?
  - id: get30StatsGetbydate
    intent: Get stats for each day in a date range
    question: How do I get daily stats for a date range?
  - id: get30StatsGetbyhour
    intent: Get hourly stats for a date range
    question: How do I get hourly stats for a date range?
  - id: get30StatsGetbysub
    intent: Get stats for each sub ID for an offer
    question: How do I see stats broken down by sub ID for an offer?
  - id: get30StatsGetbyprogram
    intent: Get stats for each offer
    question: How do I get stats for each offer?
  - id: get30StatsGetbycountries
    intent: Get stats for each country
    question: How do I get stats for each country?
  - id: get30StatsGetbybrowsers
    intent: Get stats for each browser
    question: How do I get stats for each browser?
  phrasing_ops: 23
  slug: affise-affiliate-stats-api
- baseURL: https://api.affise.com
  baseurl_source: declared
  description: Public lookup data — countries, regions, ISPs, OSes, goals, browsers, cities, etc.
  name: Affise Resources API
  phrasing_intents:
  - id: get31Isp
    intent: List ISPs in a country
    question: Which internet service providers are available in a given country?
  - id: get31Countries
    intent: List countries
    question: Which countries does the API support?
  - id: get31Regions
    intent: List regions in a country
    question: What regions exist within a country?
  - id: get31ConnectionTypes
    intent: List connection types
    question: What connection types can I target?
  - id: get31Vendors
    intent: List vendors
    question: Which vendors are available?
  - id: get31Oses
    intent: List operating systems
    question: Which operating systems does the API support?
  - id: get31OsesByOs
    intent: List OS versions for an OS
    question: What versions exist for a given operating system?
  - id: get30Goals
    intent: List conversion goals
    question: What conversion goals can I set up?
  phrasing_ops: 8
  slug: affise-resources-api
artifact_total: 53
asyncapis:
- description: ''
  name: Affise Postbacks Webhooks
  slug: affise-postbacks-webhooks
collections:
- collection_type: open
  name: API Documentation
  slug: open-affise
common:
- group: agent
  href: https://artifacts.apis.io/affise/agentic-access/affise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/affise-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/affise/rules/affise-rules.yml
  title: ''
  type: Spectral
  url: rules/affise-rules.yml
- group: design
  href: https://artifacts.apis.io/affise/json-ld/affise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/affise-context.jsonld
- group: design
  href: https://artifacts.apis.io/affise/vocabulary/affise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/affise-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/affise/hosts/affise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/affise-hosts.yml
- group: other
  href: https://artifacts.apis.io/affise/vendors/affise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/affise-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://affise.com/press/
- group: other
  href: https://artifacts.apis.io/affise/capabilities/affise-capability-edges.yml
  title: Affise Business Capability Map
  type: CapabilityMap
  url: capabilities/affise-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/affise/overlays/affise-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/affise-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/affise/mcp/affise-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/affise-mcp.yml
- group: auth
  href: https://artifacts.apis.io/affise/security/affise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/affise-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://srs.s4e.io/affise.com/report
- group: auth
  href: https://artifacts.apis.io/affise/well-known/affise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/affise-security.txt
- group: agent
  href: https://artifacts.apis.io/affise/well-known/affise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/affise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/affise/security/affise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/affise/authentication/affise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/affise-authentication.yml
- group: design
  href: https://artifacts.apis.io/affise/conventions/affise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/affise-conventions.yml
- group: design
  href: https://artifacts.apis.io/affise/errors/affise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/affise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/affise/lifecycle/affise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/affise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/affise/conformance/affise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/affise-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://affise.com/gdpr/
- group: start
  href: https://artifacts.apis.io/affise/sandbox/affise-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/affise-sandbox.yml
- group: design
  href: https://artifacts.apis.io/affise/asyncapi/affise-postbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/affise-postbacks-webhooks.yml
- group: build
  href: https://artifacts.apis.io/affise/packages/affise-packages.yml
  title: ''
  type: Packages
  url: packages/affise-packages.yml
- group: build
  href: https://artifacts.apis.io/affise/packages/affise-packages.yml
  title: ''
  type: SDKs
  url: packages/affise-packages.yml
- group: agent
  href: https://artifacts.apis.io/affise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/affise/llms/affise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affise-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://affise.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://api.affise.com/docs3.2/
- group: start
  title: ''
  type: GettingStarted
  url: https://help-center.affise.com/en/articles/6463675-start-with-api-admins
- group: operate
  title: ''
  type: Support
  url: https://help-center.affise.com/en/
- group: build
  title: ''
  type: Postman
  url: https://github.com/affise/affise-postman-api-collection
- group: commercial
  title: ''
  type: TermsOfService
  url: https://affise.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://affise.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://affise.com/signup/
- group: company
  title: ''
  type: Website
  url: https://affise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help-center.affise.com/en/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/affise
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/affise-com/
- group: company
  title: ''
  type: Blog
  url: https://affise.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://affise.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.affise.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/GetAffise
- group: commercial
  href: https://artifacts.apis.io/affise/plans/affise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/affise/rate-limits/affise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/affise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/affise/finops/affise-finops.yml
  title: ''
  type: FinOps
  url: finops/affise-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://affise.com/blog/feed/
- group: design
  href: https://artifacts.apis.io/affise/json-ld/affise-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/affise-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/affise/terms/affise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/affise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/affise/privacy/affise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/affise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/affise/eligibility/affise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/affise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/affise/ai-preferences/affise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/affise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/affise/data-license/affise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/affise-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/affise/mcp-affise
created: '2026-06-13'
description: Affise is a performance marketing platform with a REST API for managing affiliate offers, publishers, conversions, payouts, and accessing detailed campaign analytics. The API supports both admin and affiliate panel operations using API key authentication with GET and POST methods across statistics, conversions, offers, partners, and billing endpoints.
finops:
- has_sources: true
  method: derived
  name: Affise Finops
  primary_unit: subscription
  service_category: ''
  slug: affise-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/affise.png
json_schemas:
- name: offer_affiliate
  property_count: 42
  slug: affise-offer-affiliate
- name: offer_caps_structure
  property_count: 11
  slug: affise-offer-caps-structure
- name: offer_payment_structure
  property_count: 36
  slug: affise-offer-payment-structure
- name: offer
  property_count: 81
  slug: affise-offer
- name: offer_tier_structure
  property_count: 12
  slug: affise-offer-tier-structure
- name: payment
  property_count: 19
  slug: affise-payment
- name: pixel
  property_count: 10
  slug: affise-pixel
- name: targeting_group_structure
  property_count: 31
  slug: affise-targeting-group-structure
jsonld:
- class_count: 37
  name: Affise Context
  property_count: 4
  slug: affise-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 23 tools listed.
  name: Affise MCP Server
  slug: affise-mcp-server
modified: '2026-08-13'
name: Affise
nav: Providers
network: true
overview: 'Affise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Admin Adcosts API, Admin Advertisers API, Admin Affiliates API, and 25 more. Tagged areas include Affiliate Marketing, Performance Marketing, Conversion, Publishers, and Analytics.


  The Affise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Affise''s developer surface includes authentication, sandbox, API reference, getting-started guide, support, signup flow, documentation, and 47 more developer resources.'
plans:
- name: Affise Plans Pricing
  plan_count: 8
  slug: affise-plans-pricing
- name: Affise Price Estimates
  plan_count: 0
  slug: affise-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: Affise Rate Limits
  slug: affise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Affise API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: affise-rules
score:
  band: exemplar
  composite: 71.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 66.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.0
  coverage:
    artifact_dirs: 45
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 68.6
    developer_ergonomics: 80.7
    discoverability: 83.3
    operational_transparency: 19.0
  previous_composite: 71.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/affise/affise-2026-06-20T165649.png
security:
- kind: authentication
  name: Affise Authentication
  slug: affise-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Affise Domain Security
  slug: affise-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Affise Vulnerability Disclosure
  slug: affise-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Generate and settle Affise affiliate payouts
  slug: affise-affiliate-payouts
  url: https://artifacts.apis.io/affise/skills/affise-affiliate-payouts.md
- name: Launch an Affise offer and hand a tracking link to an affiliate
  slug: affise-offer-launch
  url: https://artifacts.apis.io/affise/skills/affise-offer-launch.md
- name: Pull Affise performance statistics
  slug: affise-performance-reporting
  url: https://artifacts.apis.io/affise/skills/affise-performance-reporting.md
- name: Wire up Affise conversion tracking with postbacks and pixels
  slug: affise-postback-integration
  url: https://artifacts.apis.io/affise/skills/affise-postback-integration.md
slug: affise
tags:
- Affiliate Marketing
- Performance Marketing
- Conversion
- Publishers
- Analytics
- Attribution
website: https://affise.com/
---
