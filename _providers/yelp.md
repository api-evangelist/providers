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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 3
  name: Yelp Agentic Access
  operation_count: 112
  slug: yelp-agentic-access
  summary_line: 112 operations · 54 acting · 3 human-in-the-loop
api_count: 25
apis:
- baseURL: https://api.yelp.com
  baseurl_source: declared
  description: Conversational Yelp Fusion AI search and chat
  name: Yelp AI API
  phrasing_intents:
  - id: aiChat
    intent: Ask Yelp AI a conversational question
    question: Can I ask Yelp AI to find restaurants near a location?
  phrasing_ops: 1
  slug: yelp-ai-api
- baseURL: https://api.yelp.com
  baseurl_source: declared
  description: Search, match, and retrieve local business data
  name: Yelp Businesses API
  phrasing_intents:
  - id: searchBusinesses
    intent: Search businesses by location or term
    question: How do I find restaurants near a location?
  - id: searchBusinessesByPhone
    intent: Find businesses by phone number
    question: How do I look up a business from its phone number?
  - id: matchBusinesses
    intent: Match a business to a Yelp record
    question: How do I resolve my own business record to a Yelp business id?
  - id: getBusiness
    intent: Get a business's details
    question: How do I get full details for one business?
  - id: autocomplete
    intent: Get search autocomplete suggestions
    question: What suggestions come up when I start typing a business name?
  - id: v3_get_businesses_engagement
    intent: Get engagement metrics for businesses
    question: How engaged are my businesses on Yelp?
  - id: v3_businesses_insights
    intent: Get business insights for a date range
    question: What insights are available for my businesses over a date range?
  - id: v3_get_business_food_and_drinks_insights
    intent: Get food and drinks insights for a business
    question: What food and drinks does a restaurant offer?
  phrasing_ops: 15
  slug: yelp-businesses-api
- baseURL: https://api.yelp.com
  baseurl_source: declared
  description: Yelp business category taxonomy
  name: Yelp Categories API
  phrasing_intents:
  - id: getAllCategories
    intent: List all business categories
    question: What categories can I use to search businesses?
  - id: getCategory
    intent: Get details for one business category
    question: What does a specific category like restaurants include?
  phrasing_ops: 2
  slug: yelp-categories-api
- baseURL: https://api.yelp.com
  baseurl_source: declared
  description: Local event search and details
  name: Yelp Events API
  phrasing_intents:
  - id: searchEvents
    intent: Search events in a location
    question: What concerts and festivals are happening in a city this weekend?
  - id: getEvent
    intent: Get details for one event
    question: How do I get the details of a single event by its id?
  - id: v3_featured_event
    intent: Get the featured event for a location
    question: Which event is featured by Yelp community managers in a city?
  phrasing_ops: 3
  slug: yelp-events-api
- baseURL: https://api.yelp.com
  baseurl_source: declared
  description: Business review excerpts and ratings
  name: Yelp Reviews API
  phrasing_intents:
  - id: getBusinessReviews
    intent: Get review excerpts for a business
    question: Can I see the top three review excerpts for a business?
  - id: v3_business_review_highlights
    intent: Get a business's review highlights
    question: What are the most common review highlights for a business?
  phrasing_ops: 2
  slug: yelp-reviews-api
- baseURL: https://partner-api.yelp.com
  baseurl_source: declared
  description: 'Advertising operations documented in the Yelp developer reference: Pause Program; Resume Program; Create Program; Modify Program; Terminate Program; Program Status.'
  name: Yelp Advertising API
  phrasing_intents:
  - id: pause_reseller_program_v1
    intent: Pause a reseller CPC program
    question: How do I pause a reseller program that is running?
  - id: resume_reseller_program_v1
    intent: Resume a paused reseller program
    question: How do I restart a reseller program I paused?
  - id: create_reseller_program_v1
    intent: Create a reseller program
    question: How do I create a new CPC program for a reseller?
  - id: modify_reseller_program_v1
    intent: Modify a reseller program
    question: How do I change the budget or end date of a reseller program?
  - id: end_reseller_program_v1
    intent: Terminate a reseller program
    question: How do I delete a reseller program?
  - id: get_reseller_status_v1
    intent: Check a reseller program job
    question: Has my reseller program job finished?
  phrasing_ops: 6
  slug: yelp-advertising-api
- baseURL: https://api.yelp.com/v3/businesses
  baseurl_source: declared
  description: 'Business Subscriptions operations documented in the Yelp developer reference: Get Business Subscriptions; Subscribe to businesses; Unsubscribe from businesses; Get Quota.'
  name: Yelp Business Subscriptions API
  phrasing_intents:
  - id: get_business_subscriptions
    intent: List business subscriptions of a type
    question: Which businesses are subscribed to a given subscription type?
  - id: create_business_subscriptions
    intent: Subscribe businesses to a type
    question: How do I subscribe my businesses to listing management or knowledge updates?
  - id: remove_business_subscriptions
    intent: Unsubscribe businesses from a type
    question: How do I stop receiving updates for businesses I no longer manage?
  - id: get_business_subscriptions_quota
    intent: Check the quota for a subscription type
    question: How many more businesses can I subscribe this month?
  phrasing_ops: 4
  slug: yelp-business-subscriptions-api
- baseURL: https://partner-api.yelp.com
  baseurl_source: declared
  description: 'Claim Business operations documented in the Yelp developer reference: Claim Business; Claim Status.'
  name: Yelp Claim Business API
  phrasing_intents:
  - id: claim_business_v1
    intent: Claim a business on Yelp
    question: How do I claim a business on Yelp?
  - id: get_partner_biz_claim_status_v1
    intent: Check a business claim status
    question: Has my business claim been processed?
  phrasing_ops: 2
  slug: yelp-claim-business-api
- baseURL: https://partner-api.yelp.com/v1
  baseurl_source: declared
  description: 'Data Ingestion operations documented in the Yelp developer reference: Business Update; Job Status.'
  name: Yelp Data Ingestion API
  phrasing_intents:
  - id: create_business_update_v1
    intent: Ingest business data updates
    question: How do I update many businesses' hours or attributes in bulk?
  - id: get_business_update_status_v1
    intent: Check a bulk ingestion job
    question: Did my batch of business updates go through?
  phrasing_ops: 2
  slug: yelp-data-ingestion-api
- baseURL: https://api.yelp.com
  baseurl_source: declared
  description: 'Home Services operations documented in the Yelp developer reference: Get Jobs; Get Survey; Request a Quote.'
  name: Yelp Home Services API
  phrasing_intents:
  - id: v3_get_jobs
    intent: Match a home service need to job types
    question: What job types match my home repair needs?
  - id: v3_job_survey
    intent: Get the survey questions for a home services job
    question: What questions does the customer need to answer before a home service match?
  - id: v3_raq_submit_project
    intent: Request a quote from home service pros
    question: How do I request quotes from home service professionals?
  phrasing_ops: 3
  slug: yelp-home-services-api
- baseURL: https://api.yelp.com/v3
  baseurl_source: declared
  description: 'Leads operations documented in the Yelp developer reference: Get Lead IDs for a Business; Get Lead; Get Lead Events; Write Event; Mark Lead Event as read; Mark Lead as replied.'
  name: Yelp Leads API
  phrasing_intents:
  - id: get-lead-ids-for-business
    intent: List lead IDs for a business
    question: Which lead IDs have come in for my business?
  - id: get-lead
    intent: Get a lead
    question: What details are stored for a lead?
  - id: get-lead-events
    intent: List events on a lead
    question: What messages have been exchanged on a lead?
  - id: write-lead-event
    intent: Send a message to a lead
    question: How do I reply to a lead with a text message?
  - id: mark-lead-event-as-read
    intent: Mark a lead event as read
    question: How do I mark an event on a lead as read?
  - id: mark-lead-as-replied
    intent: Mark a lead as replied
    question: How do I mark a lead as replied?
  phrasing_ops: 6
  slug: yelp-leads-api
- baseURL: https://partner-api.yelp.com/listing_management
  baseurl_source: declared
  description: 'Listing Management operations documented in the Yelp developer reference: Add subscriptions; Delete subscriptions; Retrieve subscriptions.'
  name: Yelp Listing Management API
  phrasing_intents:
  - id: add_listing_management_subscriptions_v1
    intent: Subscribe businesses to Listing Management
    question: How do I get my businesses subscribed to Listing Management?
  - id: remove_listing_management_subscriptions_v1
    intent: Unsubscribe businesses from Listing Management
    question: How do I stop Listing Management for a business?
  - id: get_listing_management_subscriptions_v1
    intent: List Listing Management subscriptions
    question: Which businesses are subscribed to Listing Management?
  phrasing_ops: 3
  slug: yelp-listing-management-api
- baseURL: https://api.yelp.com/oauth2
  baseurl_source: declared
  description: 'OAuth Authorization v2 operations documented in the Yelp developer reference: Revoke Access Token; Get Access Token v2; Get Access Token v3.'
  name: Yelp OAuth Authorization v2 API
  phrasing_intents:
  - id: oauth2_revoke
    intent: Revoke an access token
    question: How do I revoke an access token my app received from a user?
  - id: oauth2_token
    intent: Exchange an authorization code for an access token
    question: How do I get an access token after a user approves my app?
  phrasing_ops: 2
  slug: yelp-oauth-authorization-v2-api
- baseURL: https://partner-api.yelp.com
  baseurl_source: declared
  description: 'Partner Support operations documented in the Yelp developer reference: Program List All; Business Info; Business Migration Info; Program Info; Program List.'
  name: Yelp Partner Support API
  phrasing_intents:
  - id: get_program_list_all
    intent: List all advertising programs
    question: Which advertising programs have I run in the past, are running now or are scheduled?
  - id: get_business_info
    intent: Get partner business information
    question: What partner business id and call-to-action values does a business have?
  - id: get_business_migration_info
    intent: Get business migration paths
    question: Which migration path did a business follow?
  - id: get_program_info
    intent: Get details of advertising programs
    question: What are the details of specific advertising programs?
  - id: get_program_list
    intent: List a business's advertising programs
    question: Which advertising programs does a business have?
  phrasing_ops: 5
  slug: yelp-partner-support-api
- baseURL: https://partner-api.yelp.com/program
  baseurl_source: declared
  description: 'Program Feature operations documented in the Yelp developer reference: Create a portfolio project draft; Retrieve Program Feature; Add Program Feature; Delete Program Feature; Get Portfolio Photos; Up'
  name: Yelp Program Feature API
  phrasing_intents:
  - id: retrieve_program_feature
    intent: List a payment program's features
    question: Which features are available and active on a payment program?
  - id: add_program_feature
    intent: Set program features
    question: How do I turn on features for a payment program?
  - id: delete_program_feature
    intent: Remove features from a program
    question: How do I turn off features on a payment program?
  phrasing_ops: 3
  slug: yelp-program-feature-api
- baseURL: https://partner-api.yelp.com
  baseurl_source: declared
  description: 'Respond to Reviews API operations documented in the Yelp developer reference: Respond to Review; Get Access Token; Get Businesses Associated with Access Token; Retrieve Business Owner Information.'
  name: Yelp Respond to Reviews API
  phrasing_intents:
  - id: create_review_response
    intent: Respond to a review
    question: How do I reply to a customer review on Yelp?
  - id: retrieve_business_owner_information
    intent: Get my business owner profile
    question: Which business does my access token belong to?
  phrasing_ops: 2
  slug: yelp-respond-to-reviews-api
- baseURL: https://api.yelp.com/v3/webhooks
  baseurl_source: declared
  conformant_ops: 1
  description: 'Webhooks operations documented in the Yelp developer reference: Subscribe to Webhooks; Linkout Attribution; Get Webhook Signing Keys; Add Business IDs to Allow List; Remove Business IDs from Allow Lis'
  name: Yelp Webhooks API
  phrasing_intents:
  - id: subscribe_to_webhooks
    intent: Subscribe a URL to receive leads and project update events
    question: How do I get notified when a lead comes in through a business listing?
  - id: v3_conversion_webhook
    intent: Report a booking event from a linkout
    question: How does a booking partner sync a booked event to Yelp using a linkout token?
  - id: get_webhook_signing_keys
    intent: Get the public keys to verify webhook signatures
    question: Which public keys do I use to verify incoming webhook signatures?
  - id: add_businesses_to_allow_list
    intent: Add businesses to the webhook allow list
    question: How do I allow webhooks only for specific businesses?
  - id: remove_businesses_to_allow_list
    intent: Remove businesses from the webhook allow list
    question: How do I stop receiving webhooks for businesses I no longer care about?
  - id: unsubscribe_to_webhook
    intent: Unsubscribe from a webhook subscription
    question: How do I stop receiving webhooks for a business listing?
  phrasing_ops: 6
  slug: yelp-webhooks-api
- baseURL: https://partner-api.yelp.com/
  baseurl_source: declared
  description: The Access Token API from Yelp — 1 operation(s) for access token.
  name: Yelp Access Token API
  phrasing_intents:
  - id: redeem_authorization_code_for_access_token
    intent: Exchange an auth code for an access token
    question: How does a business user get an access token from an authorization code?
  phrasing_ops: 1
  slug: yelp-access-token-api
- baseURL: https://partner-api.yelp.com/syndication/feed
  baseurl_source: declared
  description: The Add API from Yelp — 1 operation(s) for add.
  name: Yelp Add API
  phrasing_intents:
  - id: testinput
    intent: Add encrypted business IDs to the feed
    question: How do I add a batch of encrypted business IDs to the daily subscription feed?
  phrasing_ops: 1
  slug: yelp-add-api
- baseURL: https://api.yelp.com
  baseurl_source: declared
  description: The Bookings API from Yelp — 6 operation(s) for bookings.
  name: Yelp Bookings API
  phrasing_intents:
  - id: v3_reservation_cancel
    intent: Cancel a booking reservation
    question: How do I cancel a reservation a guest made at my restaurant?
  - id: v3_reservation_status
    intent: Check a reservation's status
    question: Is a particular reservation still active?
  - id: v3_holds
    intent: Place a temporary hold on a booking slot
    question: How do I reserve a table for a guest before I have their details?
  - id: v3_openings
    intent: Get available booking times for a restaurant
    question: What table times are still open at a restaurant for a given date and time?
  - id: v3_reservations
    intent: Place a booking reservation
    question: How do I book a table for a guest at a restaurant?
  - id: reservation_availability_update_v3
    intent: Push a venue's reservation availability
    question: How do I tell Yelp which table times are open at my restaurant?
  phrasing_ops: 6
  slug: yelp-bookings-api
- baseURL: https://partner-api.yelp.com/checkout
  baseurl_source: declared
  description: The Checkout API API from Yelp — 8 operation(s) for checkout api.
  name: Yelp Checkout API
  phrasing_intents:
  - id: get_opportunity
    intent: Get the user's address for a service check
    question: What address did the user give when checking if my business can service them?
  - id: create_order
    intent: Create a checkout order
    question: How do I create a Yelp Checkout order after the user submits their order?
  - id: cancel_order
    intent: Cancel a checkout order
    question: How do I cancel an order and refund the card?
  - id: update_order_status
    intent: Confirm or update an order's status
    question: How do I confirm an order or update its ETA?
  - id: get_status_change_notifications
    intent: List an order's status change notifications
    question: What status changes has an order gone through?
  - id: get_order_status
    intent: Get an order's current status
    question: Is my order confirmed yet?
  - id: update_order
    intent: Update an existing order
    question: How do I change the items or details on an order after it's created?
  - id: get_user_fulfillment_info
    intent: Get the user's delivery or fulfillment info
    question: What address and phone did the user give for delivery?
  phrasing_ops: 8
  slug: yelp-checkout-api-api
- baseURL: https://partner-api.yelp.com/analytics
  baseurl_source: declared
  description: The Daily Reports API from Yelp — 4 operation(s) for daily reports.
  name: Yelp Daily Reports API
  phrasing_intents:
  - id: create_daily_reports_v2
    intent: Request daily business and ad metrics
    question: How do I get daily metrics for my businesses over a date range?
  - id: get_daily_reports_v2
    intent: Get a daily report
    question: How do I download a daily report once it's ready?
  - id: create_daily_reports_v3
    intent: Request daily business and ad reports
    question: Can I pull daily ad impressions and engagement for my business over a date range?
  - id: get_daily_reports_v3
    intent: Fetch a v3 daily report by its ID
    question: Is my v3 daily report ready to view yet?
  phrasing_ops: 4
  slug: yelp-daily-reports-api
- baseURL: https://partner_base_url
  baseurl_source: declared
  description: The Fulfillment API API from Yelp — 1 operation(s) for fulfillment api.
  name: Yelp Fulfillment API
  phrasing_intents:
  - id: check_fulfillment_availability
    intent: Check if a business can fulfill an order
    question: Can I check whether a restaurant can deliver to a user's address before they build an order?
  phrasing_ops: 1
  slug: yelp-fulfillment-api-api
- baseURL: https://partner-api.yelp.com/syndication/feed
  baseurl_source: declared
  description: The List API from Yelp — 1 operation(s) for list.
  name: Yelp List API
  phrasing_intents:
  - id: get-subscribed-business-list
    intent: List businesses subscribed to syndication
    question: Which businesses are subscribed to my syndication feed?
  phrasing_ops: 1
  slug: yelp-list-api
- baseURL: https://partner-api.yelp.com/analytics
  baseurl_source: declared
  description: The Monthly Reports API from Yelp — 4 operation(s) for monthly reports.
  name: Yelp Monthly Reports API
  phrasing_intents:
  - id: create_monthly_reports_v2
    intent: Request a monthly report (v2)
    question: How do I get monthly metrics for my businesses over a date range?
  - id: get_monthly_reports_v2
    intent: Get a monthly report (v2)
    question: How do I download a v2 monthly report once it's ready?
  - id: create_monthly_reports_v3
    intent: Request a monthly report (v3)
    question: How far back can the v3 monthly report go?
  - id: get_monthly_reports_v3
    intent: Get a monthly report (v3)
    question: How do I fetch a v3 monthly report by its report ID?
  phrasing_ops: 4
  slug: yelp-monthly-reports-api
- baseURL: https://api.yelp.com/oauth2
  baseurl_source: declared
  description: The OAuth Authorization v3 API from Yelp — 1 operation(s) for oauth authorization v3.
  name: Yelp OAuth Authorization v3 API
  phrasing_intents:
  - id: oauth2_token_v3
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 1
  slug: yelp-oauth-authorization-v3-api
- baseURL: https://partner-api.yelp.com/program
  baseurl_source: declared
  description: The Portfolio Photo API from Yelp — 2 operation(s) for portfolio photo.
  name: Yelp Portfolio Photo API
  phrasing_intents:
  - id: get_portfolio_photos
    intent: List photos in a portfolio project
    question: What photos are in a contractor's portfolio project?
  - id: upload_portfolio_photos
    intent: Upload a photo to a portfolio project
    question: How do I add a before-and-after photo to a contractor's portfolio?
  - id: delete_portfolio_photo
    intent: Delete a photo from a portfolio project
    question: Can I remove a single photo from a contractor's portfolio?
  phrasing_ops: 3
  slug: yelp-portfolio-photo-api
- baseURL: https://partner-api.yelp.com/program
  baseurl_source: declared
  description: The Portfolio Project API from Yelp — 2 operation(s) for portfolio project.
  name: Yelp Portfolio Project API
  phrasing_intents:
  - id: create_portfolio_project_draft
    intent: Create a portfolio project draft
    question: How do I start a new portfolio project draft for a program?
  - id: retrieve_portfolio_project_info
    intent: Get a portfolio project's details
    question: What is the name, cost and duration of a portfolio project?
  - id: update_portfolio_project
    intent: Update a portfolio project
    question: How do I change the cost or duration of a portfolio project?
  - id: delete_portfolio_project
    intent: Delete a portfolio project
    question: How do I remove a project from a program's portfolio?
  phrasing_ops: 4
  slug: yelp-portfolio-project-api
- baseURL: https://partner-api.yelp.com/syndication/feed
  baseurl_source: declared
  description: The Quota API from Yelp — 2 operation(s) for quota.
  name: Yelp Quota API
  phrasing_intents:
  - id: get-quota
    intent: Get the current API quota
    question: How many API calls am I allowed before I hit my quota?
  - id: get_quota_v2
    intent: Get the current API quota (v2)
    question: Can I get my API quota in the v2 format?
  phrasing_ops: 2
  slug: yelp-quota-api
- baseURL: https://partner-api.yelp.com/syndication/feed
  baseurl_source: declared
  description: The Remove API from Yelp — 1 operation(s) for remove.
  name: Yelp Remove API
  phrasing_intents:
  - id: remove-business-ids
    intent: Remove business IDs from the daily feed
    question: How do I stop businesses from appearing in the daily subscription feed?
  phrasing_ops: 1
  slug: yelp-remove-api
- baseURL: https://partner-api.yelp.com/
  baseurl_source: declared
  description: The Token API from Yelp — 1 operation(s) for token.
  name: Yelp Token API
  phrasing_intents:
  - id: get-businesses-associated-with-an-access-token
    intent: List businesses tied to my access token
    question: Which businesses does my access token have access to?
  phrasing_ops: 1
  slug: yelp-token-api
- baseURL: https://api.yelp.com
  baseurl_source: declared
  description: The Waitlist API from Yelp — 7 operation(s) for waitlist.
  name: Yelp Waitlist API
  phrasing_intents:
  - id: v3_business_waitlist_info
    intent: Get a restaurant's waitlist settings
    question: What is the maximum party size a restaurant's waitlist accepts?
  - id: v3_business_waitlist_on-my-way
    intent: Mark myself as on my way to a restaurant
    question: How do I tell a restaurant I'm on my way to my table?
  - id: v3_business_waitlist_status
    intent: Check a restaurant's waitlist status
    question: Is the restaurant's waitlist open right now?
  - id: v3_business_waitlist_visits
    intent: Join a restaurant's waitlist
    question: How do I join the waitlist at a restaurant?
  - id: v3_partner_restaurants
    intent: List restaurants onboarded to my partner account
    question: Which restaurants have I onboarded to the waitlist partner program?
  - id: v3_visit_get
    intent: Get details of a waitlist visit
    question: What is my current wait time and expected seating time?
  - id: v3_visit_cancel
    intent: Cancel a waitlist visit
    question: How do I cancel a waitlist visit?
  phrasing_ops: 7
  slug: yelp-waitlist-api
artifact_total: 136
collections:
- collection_type: postman
  name: Yelp Fusion AI API
  slug: postman-yelp-ai-api
- collection_type: postman
  name: Yelp Fusion AI Businesses API
  slug: postman-yelp-businesses-api
- collection_type: postman
  name: Yelp Fusion AI Categories API
  slug: postman-yelp-categories-api
- collection_type: postman
  name: Yelp Fusion AI Events API
  slug: postman-yelp-events-api
- collection_type: postman
  name: Yelp Fusion AI Reviews API
  slug: postman-yelp-reviews-api
- collection_type: open
  name: Yelp Fusion AI API
  slug: open-yelp-ai-api
- collection_type: open
  name: Yelp Fusion AI Businesses API
  slug: open-yelp-businesses-api
- collection_type: open
  name: Yelp Fusion AI Categories API
  slug: open-yelp-categories-api
- collection_type: open
  name: Yelp Fusion AI Events API
  slug: open-yelp-events-api
- collection_type: open
  name: Yelp Fusion API
  slug: open-yelp
common:
- group: design
  href: https://artifacts.apis.io/yelp/rules/yelp-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/yelp-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/yelp/rules/yelp-rules.yml
  title: ''
  type: Spectral
  url: rules/yelp-rules.yml
- group: design
  href: https://artifacts.apis.io/yelp/rules/yelp-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/yelp-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/yelp/json-ld/yelp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yelp-context.jsonld
- group: design
  href: https://artifacts.apis.io/yelp/vocabulary/yelp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yelp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/yelp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yelp/data-model/yelp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yelp-data-model.yml
- group: operate
  href: https://artifacts.apis.io/yelp/changelog/yelp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yelp-changelog.yml
- group: design
  href: https://artifacts.apis.io/yelp/conventions/yelp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yelp-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/yelp?view_policy=true
- group: operate
  href: https://artifacts.apis.io/yelp/lifecycle/yelp-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yelp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yelp/lifecycle/yelp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yelp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yelp/errors/yelp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/yelp-error-codes.yml
- group: design
  href: https://artifacts.apis.io/yelp/errors/yelp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yelp-problem-types.yml
- group: other
  href: https://artifacts.apis.io/yelp/overlays/yelp-advertising-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yelp-advertising-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/yelp/llms/yelp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yelp-llms.txt
- group: build
  href: https://artifacts.apis.io/yelp/mcp/yelp-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/yelp-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/yelp/mcp/yelp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yelp-mcp.yml
- group: auth
  href: https://artifacts.apis.io/yelp/well-known/yelp-yelp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yelp-yelp-security.txt
- group: auth
  href: https://artifacts.apis.io/yelp/well-known/yelp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yelp-security.txt
- group: agent
  href: https://artifacts.apis.io/yelp/well-known/yelp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yelp-well-known.yml
- group: other
  href: https://artifacts.apis.io/yelp/hosts/yelp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yelp-hosts.yml
- group: build
  href: https://artifacts.apis.io/yelp/integrations/yelp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/yelp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/yelp/vendors/yelp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yelp-vendors.yml
- group: build
  href: https://artifacts.apis.io/yelp/packages/yelp-packages.yml
  title: ''
  type: Packages
  url: packages/yelp-packages.yml
- group: auth
  href: https://artifacts.apis.io/yelp/scopes/yelp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/yelp-scopes.yml
- group: other
  href: https://artifacts.apis.io/yelp/capabilities/yelp-capability-edges.yml
  title: Yelp Business Capability Map
  type: CapabilityMap
  url: capabilities/yelp-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://yelp.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Yelp/yelp-fusion/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Yelp/yelp-fusion/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/yelp/overview
- group: agent
  href: https://artifacts.apis.io/yelp/agentic-access/yelp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yelp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yelp/security/yelp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yelp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yelp/security/yelp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yelp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yelp/authentication/yelp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yelp-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.yelp.com/feed/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developer.yelp.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developer.yelp.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developer.yelp.com/reference/v3_business_search
- group: auth
  title: ''
  type: Authentication
  url: https://docs.developer.yelp.com/docs/oauth-authorization
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.yelp.com/developers
- group: start
  title: ''
  type: Signup
  url: https://www.yelp.com/developers/v3/manage_app
- group: start
  title: ''
  type: Console
  url: https://www.yelp.com/developers/fusion-ai/chat
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.developer.yelp.com/docs/plans
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.developer.yelp.com/docs/places-rate-limiting
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.developer.yelp.com/docs/api-errors
- group: operate
  title: ''
  type: FAQ
  url: https://docs.developer.yelp.com/docs/places-faq
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.developer.yelp.com/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.developer.yelp.com/docs/policies
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Yelp
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Yelp/yelp-fusion
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yelp-com
- group: operate
  title: ''
  type: Support
  url: https://www.yelp-support.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yelp.com/tos/privacy_policy
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.developer.yelp.com/llms.txt
- group: build
  title: Yelp Fusion Code Samples
  type: SDKs
  url: https://github.com/Yelp/yelp-fusion
- group: build
  title: Python (yelp-python)
  type: SDKs
  url: https://github.com/Yelp/yelp-python
- group: build
  title: Ruby (yelp-ruby)
  type: SDKs
  url: https://github.com/Yelp/yelp-ruby
- group: build
  title: Android (yelp-android)
  type: SDKs
  url: https://github.com/Yelp/yelp-android
- group: build
  title: iOS (yelp-ios)
  type: SDKs
  url: https://github.com/Yelp/yelp-ios
- group: build
  title: MCP Server (Fusion AI)
  type: Tools
  url: https://github.com/Yelp/yelp-mcp
- group: design
  href: https://artifacts.apis.io/yelp/rules/yelp-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/yelp-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/yelp/vocabulary/yelp-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/yelp-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/yelp/json-ld/yelp-fusion-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yelp-fusion-api-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/yelp/plans/yelp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yelp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yelp/rate-limits/yelp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yelp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yelp/finops/yelp-finops.yml
  title: ''
  type: FinOps
  url: finops/yelp-finops.yml
- group: commercial
  href: https://artifacts.apis.io/yelp/terms/yelp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yelp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yelp/privacy/yelp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yelp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yelp/eligibility/yelp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yelp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yelp/ai-preferences/yelp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yelp-ai-preferences.yml
created: '2025-02-08'
description: Yelp connects people with great local businesses. The Yelp Fusion API gives developers programmatic access to Yelp's database of millions of local businesses, ratings, reviews, photos, events, and category taxonomy, plus the Yelp Fusion AI conversational search endpoint. Core public capabilities include business search and discovery, business details, review excerpts, autocomplete, phone and address matching, and local event search. Partner-tier APIs add reviews response, leads, advertising, reservations, waitlist, checkout, and reporting. Authentication uses a Yelp API key passed as a bearer token.
examples:
- key_count: 4
  name: Yelp Ai Chat Request Example
  slug: yelp-ai-chat-request-example
- key_count: 5
  name: Yelp Ai Chat Response Example
  slug: yelp-ai-chat-response-example
- key_count: 3
  name: Yelp Autocomplete Response Example
  slug: yelp-autocomplete-response-example
- key_count: 23
  name: Yelp Business Detail Example
  slug: yelp-business-detail-example
- key_count: 17
  name: Yelp Business Example
  slug: yelp-business-example
- key_count: 3
  name: Yelp Business Hours Example
  slug: yelp-business-hours-example
- key_count: 3
  name: Yelp Business Search Response Example
  slug: yelp-business-search-response-example
- key_count: 5
  name: Yelp Category Example
  slug: yelp-category-example
- key_count: 2
  name: Yelp Coordinates Example
  slug: yelp-coordinates-example
- key_count: 20
  name: Yelp Event Example
  slug: yelp-event-example
- key_count: 2
  name: Yelp Event Search Response Example
  slug: yelp-event-search-response-example
- key_count: 9
  name: Yelp Location Example
  slug: yelp-location-example
- key_count: 6
  name: Yelp Review Example
  slug: yelp-review-example
- key_count: 3
  name: Yelp Reviews Response Example
  slug: yelp-reviews-response-example
features:
- description: Search up to 240 businesses by location, term, category, price, and attributes.
  name: Business Search
- description: Retrieve rich detail for a business by id or alias, including hours, photos, and attributes.
  name: Business Details
- description: Retrieve review excerpts, ratings, and reviewer details for a business.
  name: Reviews
- description: Return search-term, business, and category suggestions as the user types.
  name: Autocomplete
- description: Resolve a phone number or postal address to Yelp businesses.
  name: Phone and Address Match
- description: Search and retrieve local events with timing, location, cost, and ticketing.
  name: Events
- description: Access the full Yelp business category list and per-category details.
  name: Category Taxonomy
- description: Natural language, multi-turn conversational search and business questions.
  name: Fusion AI
finops:
- has_sources: true
  method: derived
  name: Yelp Finops
  primary_unit: ''
  service_category: ''
  slug: yelp-finops
  template: true
graphqls:
- description: Yelp exposes a GraphQL endpoint alongside its REST Fusion API, available at `https://api.yelp.com/v3/graphql`. The same bearer-token authentication used for the REST API applies here. The GraphQL surf
  name: Yelp GraphQL API
  slug: yelp-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yelp.png
integrations:
- description: Yelp Leads and Conversions APIs offer Zapier integrations for no-code workflows.
  name: Zapier
- description: Official Yelp MCP server exposes Fusion AI as an agent tool over MCP.
  name: Model Context Protocol
- description: Reviews and Leads webhooks push real-time events to partner endpoints.
  name: Webhooks
json_schemas:
- name: AddRemoveBusinessesToAllowListResponse
  property_count: 1
  slug: yelp-add-remove-businesses-to-allow-list-response
- name: AiChatRequest
  property_count: 4
  slug: yelp-ai-chat-request
- name: AiChatResponse
  property_count: 5
  slug: yelp-ai-chat-response
- name: AutocompleteResponse
  property_count: 3
  slug: yelp-autocomplete-response
- name: BusinessDetail
  property_count: 6
  slug: yelp-business-detail
- name: BusinessHours
  property_count: 3
  slug: yelp-business-hours
- name: Business
  property_count: 17
  slug: yelp-business
- name: BusinessSearchResponse
  property_count: 3
  slug: yelp-business-search-response
- name: Category
  property_count: 5
  slug: yelp-category
- name: client_id
  property_count: 0
  slug: yelp-client-id
- name: client_secret
  property_count: 0
  slug: yelp-client-secret
- name: Coordinates
  property_count: 2
  slug: yelp-coordinates
- name: Event
  property_count: 20
  slug: yelp-event
- name: EventSearchResponse
  property_count: 2
  slug: yelp-event-search-response
- name: GenericAttributionWebhookRequest
  property_count: 9
  slug: yelp-generic-attribution-webhook-request
- name: GetEventsResponse
  property_count: 1
  slug: yelp-get-events-response
- name: LeadObject
  property_count: 13
  slug: yelp-lead-object
- name: Location
  property_count: 9
  slug: yelp-location
- name: MarkLeadAsRepliedRequest
  property_count: 1
  slug: yelp-mark-lead-as-replied-request
- name: MarkLeadEventAsReadRequest
  property_count: 2
  slug: yelp-mark-lead-event-as-read-request
- name: MatchingCriteria
  property_count: 12
  slug: yelp-matching-criteria
- name: Review
  property_count: 6
  slug: yelp-review
- name: ReviewsResponse
  property_count: 3
  slug: yelp-reviews-response
- name: Access Token Request
  property_count: 7
  slug: yelp-token-authorization-code-request
- name: Response when calling this endpoint using an authorization code.
  property_count: 8
  slug: yelp-token-authorization-code-response
- name: Refresh Access Token Request
  property_count: 5
  slug: yelp-token-refresh-token-request
- name: Response when calling this endpoint using a refresh token.
  property_count: 4
  slug: yelp-token-refresh-token-response
- name: Update
  property_count: 2
  slug: yelp-update
- name: WebhookKeySet
  property_count: 1
  slug: yelp-webhook-key-set
- name: WriteLeadEventRequest
  property_count: 2
  slug: yelp-write-lead-event-request
json_structures:
- name: Yelp Ai Chat Request Structure
  property_count: 4
  slug: yelp-ai-chat-request-structure
- name: Yelp Ai Chat Response Structure
  property_count: 5
  slug: yelp-ai-chat-response-structure
- name: Yelp Autocomplete Response Structure
  property_count: 3
  slug: yelp-autocomplete-response-structure
- name: Yelp Business Detail Structure
  property_count: 0
  slug: yelp-business-detail-structure
- name: Yelp Business Hours Structure
  property_count: 3
  slug: yelp-business-hours-structure
- name: Yelp Business Search Response Structure
  property_count: 3
  slug: yelp-business-search-response-structure
- name: Yelp Business Structure
  property_count: 17
  slug: yelp-business-structure
- name: Yelp Category Structure
  property_count: 5
  slug: yelp-category-structure
- name: Yelp Coordinates Structure
  property_count: 2
  slug: yelp-coordinates-structure
- name: Yelp Event Search Response Structure
  property_count: 2
  slug: yelp-event-search-response-structure
- name: Yelp Event Structure
  property_count: 20
  slug: yelp-event-structure
- name: Yelp Location Structure
  property_count: 9
  slug: yelp-location-structure
- name: Yelp Review Structure
  property_count: 6
  slug: yelp-review-structure
- name: Yelp Reviews Response Structure
  property_count: 3
  slug: yelp-reviews-response-structure
jsonld:
- class_count: 25
  name: Yelp Context
  property_count: 86
  slug: yelp-context
- class_count: 13
  name: Yelp Fusion Api Context
  property_count: 80
  slug: yelp-fusion-api-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 1 tool listed.
  name: Yelp MCP Server
  slug: yelp-agent
modified: '2026-11-05'
name: Yelp
nav: Providers
network: true
overview: 'Yelp publishes 25 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including AI API, Businesses API, Categories API, and 29 more. Tagged areas include Restaurant, Local Search, Reviews, Business Data, and Location.


  The Yelp catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Yelp''s developer surface includes changelog, authentication, engineering blog, documentation, getting-started guide, API reference, signup flow, and 64 more developer resources.'
plans:
- name: Yelp Plans Pricing
  plan_count: 3
  slug: yelp-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Yelp Rate Limits
  slug: yelp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Yelp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: yelp-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Yelp API Rules
  rule_count: 61
  severity_counts:
    error: 40
    hint: 0
    info: 7
    warn: 14
  slug: yelp-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Yelp API Rules
  rule_count: 39
  severity_counts:
    error: 6
    hint: 0
    info: 9
    warn: 24
  slug: yelp-spectral-rules
scopes:
- name: Yelp Scopes
  scope_count: 3
  slug: yelp-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    - against: base
      contribution: -7.01
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 70.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.43
  coverage:
    artifact_dirs: 48
    catalog_earned: 89.0
    catalog_earned_first_party: 20.0
    catalog_gap: 26.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 27.3
    contract_quality: 80.8
    developer_ergonomics: 79.7
    discoverability: 86.7
    operational_transparency: 54.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 97.0
      derived: 0
      marker_coverage: 72.7
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/yelp/yelp-2026-06-20T201740.png
security:
- kind: authentication
  name: Yelp Authentication
  slug: yelp-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Yelp Domain Security
  slug: yelp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yelp Vulnerability Disclosure
  slug: yelp-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: yelp-ask-yelp-ai
  slug: yelp-ask-yelp-ai
  url: https://artifacts.apis.io/yelp/skills/yelp-ask-yelp-ai.md
- name: yelp-book-a-reservation
  slug: yelp-book-a-reservation
  url: https://artifacts.apis.io/yelp/skills/yelp-book-a-reservation.md
- name: yelp-find-and-vet-a-business
  slug: yelp-find-and-vet-a-business
  url: https://artifacts.apis.io/yelp/skills/yelp-find-and-vet-a-business.md
- name: yelp-respond-to-a-review
  slug: yelp-respond-to-a-review
  url: https://artifacts.apis.io/yelp/skills/yelp-respond-to-a-review.md
- name: yelp-work-a-lead
  slug: yelp-work-a-lead
  url: https://artifacts.apis.io/yelp/skills/yelp-work-a-lead.md
slug: yelp
tags:
- Restaurant
- Local Search
- Reviews
- Business Data
- Location
- Places
- Generative AI
use_cases:
- description: Power restaurant and food discovery experiences with search, ratings, and photos.
  name: Restaurant Discovery
- description: Surface nearby, open, and highly-rated businesses based on user coordinates.
  name: Location-Aware Recommendations
- description: Track ratings and review excerpts for a portfolio of businesses.
  name: Reputation Monitoring
- description: Build AI agents that answer natural language questions about local businesses.
  name: Conversational Concierge
- description: Embed curated local event listings into apps and sites.
  name: Local Events Listings
website: https://yelp.com
---
