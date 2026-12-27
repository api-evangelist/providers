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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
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
  score: 63.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 120
  human_in_the_loop: 0
  name: Klaviyo Agentic Access
  operation_count: 308
  slug: klaviyo-agentic-access
  summary_line: 308 operations · 120 acting
api_count: 1
apis:
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: accounts
  name: Klaviyo Accounts API
  phrasing_intents:
  - id: get_accounts
    intent: Get the account for this API key
    question: How can I check that my private API key works and which account it belongs to?
  - id: get_account
    intent: Get an account by its ID
    question: Can I fetch account details when I already know the account ID?
  phrasing_ops: 2
  slug: klaviyo-accounts-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: campaigns
  name: Klaviyo Campaigns API
  phrasing_intents:
  - id: get_campaigns
    intent: List email or SMS campaigns
    question: How do I list all my email campaigns in Klaviyo?
  - id: create_campaign
    intent: Create a new campaign
    question: What do I need to set up a new email campaign from scratch?
  - id: get_campaign
    intent: Get one campaign by ID
    question: How can I see the status and settings of a single campaign?
  - id: update_campaign
    intent: Update a campaign's settings
    question: Can I change the name or audience of a campaign that already exists?
  - id: delete_campaign
    intent: Delete a campaign
    question: How do I permanently remove a campaign I no longer need?
  - id: get_campaign_message
    intent: Get one campaign message
    question: How do I see the subject line and content settings of a campaign message?
  - id: update_campaign_message
    intent: Update a campaign message
    question: Can I change the subject line or preview text on a campaign message?
  - id: get_campaign_send_job
    intent: Check a campaign send job
    question: Has my campaign actually finished sending?
  phrasing_ops: 26
  slug: klaviyo-campaigns-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: catalogs
  name: Klaviyo Catalogs API
  phrasing_intents:
  - id: get_catalog_items
    intent: List catalog items in the account
    question: What products are in my Klaviyo catalog right now?
  - id: create_catalog_item
    intent: Add a new product to the catalog
    question: How do I add a single new product to my catalog?
  - id: get_catalog_item
    intent: Get one catalog item
    question: What are the details of a specific product in my catalog?
  - id: update_catalog_item
    intent: Update a catalog item
    question: How do I change the price or title of an existing catalog product?
  - id: delete_catalog_item
    intent: Delete a catalog item
    question: Can I remove a single product from my catalog?
  - id: get_catalog_variants
    intent: List all catalog variants
    question: What product variants exist across my whole catalog?
  - id: create_catalog_variant
    intent: Add a variant to a catalog item
    question: How do I add a size or color variant to a catalog product?
  - id: get_catalog_variant
    intent: Get one catalog variant
    question: What are the details of a specific product variant?
  phrasing_ops: 55
  slug: klaviyo-catalogs-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: client
  name: Klaviyo Client API
  phrasing_intents:
  - id: get_client_review_values_reports
    intent: Get review statistics for a storefront
    question: Can my storefront show average star rating and review counts per product?
  - id: get_client_reviews
    intent: List reviews from a client-side app
    question: How do I display product reviews on my storefront from the browser?
  - id: create_client_review
    intent: Submit a review from the storefront
    question: Can shoppers submit a product review straight from my website?
  - id: get_client_geofences
    intent: List geofences for a mobile app
    question: Which geofences should my mobile app monitor?
  - id: create_client_subscription
    intent: Subscribe a visitor to email or SMS from the browser
    question: How do I capture email or SMS consent from a signup form on my site?
  - id: create_client_push_token
    intent: Register or refresh a mobile push token
    question: How does my iOS or Android app register a device for push notifications?
  - id: unregister_client_push_token
    intent: Unregister a mobile push token
    question: How do I stop push notifications to a device when the user logs out?
  - id: create_client_event
    intent: Track a shopper event from the browser
    question: How do I track a Viewed Product event from my website's JavaScript?
  phrasing_ops: 11
  slug: klaviyo-client-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: conversations
  name: Klaviyo Conversations API
  phrasing_intents:
  - id: create_conversation_message
    intent: Send a reply in a conversation
    question: How do I send an outbound message into an SMS conversation?
  phrasing_ops: 1
  slug: klaviyo-conversations-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: coupons
  name: Klaviyo Coupons API
  phrasing_intents:
  - id: get_coupons
    intent: List coupons in the account
    question: What coupons have I set up in Klaviyo?
  - id: create_coupon
    intent: Create a coupon
    question: How do I set up a new coupon that I can generate unique codes for?
  - id: get_coupon
    intent: Get one coupon by ID
    question: How can I look up a single coupon's settings?
  - id: update_coupon
    intent: Update a coupon
    question: Can I change the description of an existing coupon?
  - id: delete_coupon
    intent: Delete a coupon
    question: How do I remove a coupon I no longer offer?
  - id: get_coupon_codes
    intent: List coupon codes by coupon or profile
    question: Which coupon codes have been issued to a particular customer?
  - id: create_coupon_code
    intent: Create a single coupon code
    question: How do I add one unique code to an existing coupon?
  - id: get_coupon_code
    intent: Get one coupon code by ID
    question: What's the status and expiry of a specific coupon code?
  phrasing_ops: 17
  slug: klaviyo-coupons-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: custom objects
  name: Klaviyo Custom Objects API
  phrasing_intents:
  - id: get_data_sources
    intent: List custom object data sources
    question: What custom object data sources are set up in my account?
  - id: create_data_source
    intent: Create a custom object data source
    question: How do I set up a new data source for custom objects?
  - id: get_data_source
    intent: Get one data source
    question: What are the details of a specific data source?
  - id: delete_data_source
    intent: Delete a data source
    question: Can I delete a custom object data source?
  - id: bulk_create_data_source_records
    intent: Import a batch of data source records
    question: How do I import up to 500 custom object records at once?
  - id: create_data_source_record
    intent: Import a single data source record
    question: Can I push one custom object record as it happens?
  phrasing_ops: 6
  slug: klaviyo-custom-objects-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: data privacy
  name: Klaviyo Data Privacy API
  phrasing_intents:
  - id: request_profile_deletion
    intent: Request deletion of a person's data
    question: How do I honor a GDPR or CCPA request to delete someone's data?
  phrasing_ops: 1
  slug: klaviyo-data-privacy-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: events
  name: Klaviyo Events API
  phrasing_intents:
  - id: get_events
    intent: List tracked events
    question: How do I pull the activity events recorded in my Klaviyo account?
  - id: create_event
    intent: Track an event for a profile
    question: How do I record that a customer did something, like starting checkout?
  - id: get_event
    intent: Get one event by ID
    question: What properties were recorded on a specific event?
  - id: bulk_create_events
    intent: Track a batch of events at once
    question: Can I send many events for multiple profiles in a single request?
  - id: get_metric_for_event
    intent: Get the metric an event belongs to
    question: Which metric is a given event recorded under?
  - id: get_metric_id_for_event
    intent: Get the metric ID for an event
    question: Can I fetch only the metric ID linked to an event?
  - id: get_profile_for_event
    intent: Get the profile behind an event
    question: Who performed a particular tracked event?
  - id: get_profile_id_for_event
    intent: Get the profile ID for an event
    question: Can I fetch only the profile ID tied to an event?
  phrasing_ops: 8
  slug: klaviyo-events-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: flows
  name: Klaviyo Flows API
  phrasing_intents:
  - id: get_flows
    intent: List automated flows
    question: What automated flows do I have in Klaviyo?
  - id: create_flow
    intent: Create a flow from a definition
    question: How do I build a new automated flow through the API?
  - id: get_flow
    intent: Get one flow
    question: What are the details and status of a specific flow?
  - id: update_flow
    intent: Change a flow's status
    question: How do I turn a flow live or put it back in draft?
  - id: delete_flow
    intent: Delete a flow
    question: Can I permanently delete an automated flow?
  - id: get_flow_action
    intent: Get one flow action
    question: What does a specific step in my flow do?
  - id: update_flow_action
    intent: Update a flow action
    question: Can I change the settings of one step in a flow?
  - id: get_flow_message
    intent: Get one flow message
    question: What's in a specific email or SMS message within a flow?
  phrasing_ops: 20
  slug: klaviyo-flows-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: forms
  name: Klaviyo Forms API
  phrasing_intents:
  - id: get_forms
    intent: List signup forms
    question: What signup forms and popups do I have in Klaviyo?
  - id: create_form
    intent: Create a signup form
    question: How do I create a new signup form through the API?
  - id: get_form
    intent: Get one signup form
    question: What are the details of a specific form?
  - id: delete_form
    intent: Delete a signup form
    question: Can I delete a form I no longer use?
  - id: get_form_version
    intent: Get one form version
    question: What does a specific version of a form look like?
  - id: get_versions_for_form
    intent: List the versions of a form
    question: What versions exist for a particular form, like A/B variations?
  - id: get_version_ids_for_form
    intent: List version IDs for a form
    question: Can I get only the version IDs for a form?
  - id: get_form_for_form_version
    intent: Get the form a version belongs to
    question: Which form does a given form version belong to?
  phrasing_ops: 9
  slug: klaviyo-forms-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: images
  name: Klaviyo Images API
  phrasing_intents:
  - id: get_images
    intent: List images in the asset library
    question: What images are in my Klaviyo asset library?
  - id: upload_image_from_url
    intent: Import an image from a URL
    question: Can I add an image to my library by pointing at a web address?
  - id: get_image
    intent: Get one image by ID
    question: How do I get the hosted URL of a specific image?
  - id: update_image
    intent: Rename or hide an image
    question: Can I rename an image already in my library?
  - id: upload_image_from_file
    intent: Upload an image file
    question: How do I upload a PNG or JPEG from my computer?
  phrasing_ops: 5
  slug: klaviyo-images-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: lists
  name: Klaviyo Lists API
  phrasing_intents:
  - id: get_lists
    intent: List subscriber lists
    question: What subscriber lists do I have in Klaviyo?
  - id: create_list
    intent: Create a subscriber list
    question: How do I create a new email list?
  - id: get_list
    intent: Get one list
    question: What are the details of a specific list?
  - id: update_list
    intent: Rename a list
    question: How do I rename one of my lists?
  - id: delete_list
    intent: Delete a list
    question: Can I delete a subscriber list?
  - id: get_tags_for_list
    intent: List the tags on a list
    question: What tags are on a particular subscriber list?
  - id: get_tag_ids_for_list
    intent: List tag IDs on a list
    question: Can I get only the tag IDs for a list?
  - id: get_profiles_for_list
    intent: List the profiles in a list
    question: Who is subscribed to a particular list?
  phrasing_ops: 13
  slug: klaviyo-lists-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: metrics
  name: Klaviyo Metrics API
  phrasing_intents:
  - id: get_metrics
    intent: List metrics in the account
    question: What metrics (event types) are being tracked in my Klaviyo account?
  - id: get_metric
    intent: Get one metric by ID
    question: How do I look up the details of a single metric like Placed Order?
  - id: get_metric_property
    intent: Get one metric property by ID
    question: How do I inspect a single property recorded on a metric's events?
  - id: get_custom_metrics
    intent: List custom metrics
    question: Which custom metrics have I defined in my account?
  - id: create_custom_metric
    intent: Create a custom metric
    question: How do I define a custom metric that combines several events into one?
  - id: get_custom_metric
    intent: Get one custom metric
    question: How is a specific custom metric defined?
  - id: update_custom_metric
    intent: Update a custom metric
    question: Can I change which events a custom metric is built from?
  - id: delete_custom_metric
    intent: Delete a custom metric
    question: How do I get rid of a custom metric I no longer use?
  phrasing_ops: 24
  slug: klaviyo-metrics-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: profiles
  name: Klaviyo Profiles API
  phrasing_intents:
  - id: get_profiles
    intent: List and filter profiles in the account
    question: How do I pull every contact profile out of my Klaviyo account?
  - id: create_profile
    intent: Create a new profile
    question: What's the way to add a brand-new contact profile that doesn't exist yet?
  - id: get_profile
    intent: Get one profile by ID
    question: How can I look up everything stored on a single profile by its ID?
  - id: update_profile
    intent: Update an existing profile's attributes
    question: How do I change the attributes on a profile I already have the ID for?
  - id: get_bulk_import_profiles_jobs
    intent: List bulk profile import jobs
    question: Where can I see all the bulk profile import jobs I've submitted?
  - id: bulk_import_profiles
    intent: Bulk import up to 10,000 profiles
    question: How many profiles can I import in a single bulk import request?
  - id: get_bulk_import_profiles_job
    intent: Check a bulk profile import job
    question: How do I check whether my bulk profile import job has finished?
  - id: get_bulk_suppress_profiles_jobs
    intent: List bulk profile suppression jobs
    question: Which bulk email suppression jobs have I run and what state are they in?
  phrasing_ops: 36
  slug: klaviyo-profiles-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: reporting
  name: Klaviyo Reporting API
  phrasing_intents:
  - id: query_campaign_values
    intent: Report campaign performance totals
    question: What were the open and click rates for my campaigns last month?
  - id: query_flow_values
    intent: Report flow performance totals
    question: How much revenue did my welcome flow drive overall?
  - id: query_flow_series
    intent: Report flow performance over time
    question: How has my abandoned cart flow performed day by day?
  - id: query_form_values
    intent: Report signup form performance totals
    question: What's the overall submit rate of my signup forms?
  - id: query_form_series
    intent: Report signup form performance over time
    question: How have my popup form submissions trended week over week?
  - id: query_segment_values
    intent: Report segment membership totals
    question: How many members did a segment gain or lose in a period?
  - id: query_segment_series
    intent: Report segment membership over time
    question: How has a segment's size changed day by day?
  phrasing_ops: 7
  slug: klaviyo-reporting-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: reviews
  name: Klaviyo Reviews API
  phrasing_intents:
  - id: get_reviews
    intent: List product reviews
    question: What reviews have customers left on my products?
  - id: get_review
    intent: Get one review
    question: What does a specific review say?
  - id: update_review
    intent: Update a review
    question: Can I change the status of a review, for example to publish or reject it?
  phrasing_ops: 3
  slug: klaviyo-reviews-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: segments
  name: Klaviyo Segments API
  phrasing_intents:
  - id: get_segments
    intent: List segments in the account
    question: What audience segments have I built in Klaviyo?
  - id: create_segment
    intent: Create a segment
    question: How do I build a new audience segment from a set of conditions?
  - id: get_segment
    intent: Get one segment by ID
    question: How many profiles are in a particular segment?
  - id: update_segment
    intent: Update a segment's name or rules
    question: Can I change the conditions of an existing segment?
  - id: delete_segment
    intent: Delete a segment
    question: How do I remove a segment I don't need anymore?
  - id: get_tags_for_segment
    intent: List a segment's tags
    question: What tags are on a particular segment?
  - id: get_tag_ids_for_segment
    intent: Get tag IDs for a segment
    question: Can I fetch only the tag IDs on a segment?
  - id: get_profiles_for_segment
    intent: List the profiles in a segment
    question: Who is currently in a given segment?
  phrasing_ops: 11
  slug: klaviyo-segments-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: tags
  name: Klaviyo Tags API
  phrasing_intents:
  - id: get_tags
    intent: List tags in the account
    question: What tags have we created in Klaviyo?
  - id: create_tag
    intent: Create a tag
    question: How do I create a new tag for organizing campaigns and flows?
  - id: get_tag
    intent: Get one tag
    question: What are the details of a specific tag?
  - id: update_tag
    intent: Rename a tag
    question: Can I rename an existing tag?
  - id: delete_tag
    intent: Delete a tag
    question: Can I delete a tag I no longer use?
  - id: get_tag_groups
    intent: List tag groups
    question: What tag groups exist in my account?
  - id: create_tag_group
    intent: Create a tag group
    question: How do I create an exclusive tag group?
  - id: get_tag_group
    intent: Get one tag group
    question: What are the settings of a particular tag group?
  phrasing_ops: 26
  slug: klaviyo-tags-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: templates
  name: Klaviyo Templates API
  phrasing_intents:
  - id: get_templates
    intent: List email templates
    question: What email templates do I have in my Klaviyo account?
  - id: create_template
    intent: Create an HTML or drag-and-drop template
    question: How do I upload a new HTML email template?
  - id: get_template
    intent: Get one template by ID
    question: How do I view the HTML of a specific template?
  - id: update_template
    intent: Update a template's content
    question: Can I replace the HTML of a template I already created?
  - id: delete_template
    intent: Delete a template
    question: How do I get rid of an email template I no longer use?
  - id: get_all_universal_content
    intent: List universal content blocks
    question: Which reusable universal content blocks exist in my account?
  - id: create_universal_content
    intent: Create a universal content block
    question: How do I create a reusable content block like a footer button or text?
  - id: get_universal_content
    intent: Get one universal content block
    question: What's inside a specific universal content block?
  phrasing_ops: 12
  slug: klaviyo-templates-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: tracking settings
  name: Klaviyo Tracking Settings API
  phrasing_intents:
  - id: get_tracking_settings
    intent: List UTM tracking settings
    question: What UTM tracking settings does my account use?
  - id: get_tracking_setting
    intent: Get the UTM tracking setting for an account
    question: Can I fetch the UTM tracking setting by account ID?
  - id: update_tracking_setting
    intent: Update UTM tracking settings
    question: How do I change the UTM parameters added to campaign links?
  phrasing_ops: 3
  slug: klaviyo-tracking-settings-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: web feeds
  name: Klaviyo Web Feeds API
  phrasing_intents:
  - id: get_web_feeds
    intent: List web feeds
    question: What web feeds have I connected for dynamic email content?
  - id: create_web_feed
    intent: Create a web feed
    question: How do I connect an external JSON or XML feed to use in emails?
  - id: get_web_feed
    intent: Get one web feed
    question: Which URL is a particular web feed pulling from?
  - id: update_web_feed
    intent: Update a web feed
    question: Can I change the URL or refresh settings of an existing web feed?
  - id: delete_web_feed
    intent: Delete a web feed
    question: How do I disconnect a web feed I no longer use?
  phrasing_ops: 5
  slug: klaviyo-web-feeds-api
- baseURL: https://a.klaviyo.com
  baseurl_source: declared
  description: webhooks
  name: Klaviyo Webhooks API
  phrasing_intents:
  - id: get_webhooks
    intent: List webhooks in the account
    question: What webhooks have I registered in Klaviyo?
  - id: create_webhook
    intent: Create a webhook
    question: How do I get notified at my own endpoint when certain events happen?
  - id: get_webhook
    intent: Get one webhook by ID
    question: Where is a specific webhook sending its payloads?
  - id: update_webhook
    intent: Update a webhook
    question: Can I change the endpoint URL or topics of an existing webhook?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending any more notifications?
  - id: get_webhook_topics
    intent: List available webhook topics
    question: Which event topics can a webhook subscribe to?
  - id: get_webhook_topic
    intent: Get one webhook topic
    question: What does a particular webhook topic cover?
  phrasing_ops: 7
  slug: klaviyo-webhooks-api
artifact_total: 1301
asyncapis:
- description: AsyncAPI 2.6 description of Klaviyo's system webhook surface. Klaviyo delivers webhook events to subscriber URLs configured via the Webhooks API (POST /api/webhooks). Each delivery is an HTTP POST wit
  name: Klaviyo Webhooks
  slug: klaviyo-webhooks-asyncapi
collections:
- collection_type: postman
  name: Klaviyo Accounts API
  slug: postman-klaviyo-accounts-api
- collection_type: postman
  name: Klaviyo Accounts Campaigns API
  slug: postman-klaviyo-campaigns-api
- collection_type: postman
  name: Klaviyo Accounts Catalogs API
  slug: postman-klaviyo-catalogs-api
- collection_type: postman
  name: Klaviyo Accounts Client API
  slug: postman-klaviyo-client-api
- collection_type: postman
  name: Klaviyo Accounts Conversations API
  slug: postman-klaviyo-conversations-api
- collection_type: postman
  name: Klaviyo Accounts Coupons API
  slug: postman-klaviyo-coupons-api
- collection_type: postman
  name: Klaviyo Accounts Custom Objects API
  slug: postman-klaviyo-custom-objects-api
- collection_type: postman
  name: Klaviyo Accounts Data Privacy API
  slug: postman-klaviyo-data-privacy-api
- collection_type: postman
  name: Klaviyo Accounts Events API
  slug: postman-klaviyo-events-api
- collection_type: postman
  name: Klaviyo Accounts Flows API
  slug: postman-klaviyo-flows-api
- collection_type: postman
  name: Klaviyo Accounts Forms API
  slug: postman-klaviyo-forms-api
- collection_type: postman
  name: Klaviyo Accounts Images API
  slug: postman-klaviyo-images-api
- collection_type: postman
  name: Klaviyo Accounts Lists API
  slug: postman-klaviyo-lists-api
- collection_type: postman
  name: Klaviyo Accounts Metrics API
  slug: postman-klaviyo-metrics-api
- collection_type: postman
  name: Klaviyo Accounts Profiles API
  slug: postman-klaviyo-profiles-api
- collection_type: postman
  name: Klaviyo Accounts Reporting API
  slug: postman-klaviyo-reporting-api
- collection_type: postman
  name: Klaviyo Accounts Reviews API
  slug: postman-klaviyo-reviews-api
- collection_type: postman
  name: Klaviyo Accounts Segments API
  slug: postman-klaviyo-segments-api
- collection_type: postman
  name: Klaviyo Accounts Tags API
  slug: postman-klaviyo-tags-api
- collection_type: postman
  name: Klaviyo Accounts Templates API
  slug: postman-klaviyo-templates-api
- collection_type: postman
  name: Klaviyo Accounts Tracking Settings API
  slug: postman-klaviyo-tracking-settings-api
- collection_type: postman
  name: Klaviyo Accounts Web Feeds API
  slug: postman-klaviyo-web-feeds-api
- collection_type: postman
  name: Klaviyo Accounts Webhooks API
  slug: postman-klaviyo-webhooks-api
- collection_type: open
  name: Klaviyo Accounts API
  slug: open-klaviyo-accounts-api
- collection_type: open
  name: Klaviyo Accounts Campaigns API
  slug: open-klaviyo-campaigns-api
- collection_type: open
  name: Klaviyo Accounts Catalogs API
  slug: open-klaviyo-catalogs-api
- collection_type: open
  name: Klaviyo Accounts Client API
  slug: open-klaviyo-client-api
- collection_type: open
  name: Klaviyo Accounts Conversations API
  slug: open-klaviyo-conversations-api
- collection_type: open
  name: Klaviyo Accounts Coupons API
  slug: open-klaviyo-coupons-api
- collection_type: open
  name: Klaviyo Accounts Custom Objects API
  slug: open-klaviyo-custom-objects-api
- collection_type: open
  name: Klaviyo Accounts Data Privacy API
  slug: open-klaviyo-data-privacy-api
- collection_type: open
  name: Klaviyo Accounts Events API
  slug: open-klaviyo-events-api
- collection_type: open
  name: Klaviyo Accounts Flows API
  slug: open-klaviyo-flows-api
- collection_type: open
  name: Klaviyo Accounts Forms API
  slug: open-klaviyo-forms-api
- collection_type: open
  name: Klaviyo Accounts Images API
  slug: open-klaviyo-images-api
- collection_type: open
  name: Klaviyo Accounts Lists API
  slug: open-klaviyo-lists-api
- collection_type: open
  name: Klaviyo Accounts Metrics API
  slug: open-klaviyo-metrics-api
- collection_type: open
  name: Klaviyo Accounts Profiles API
  slug: open-klaviyo-profiles-api
- collection_type: open
  name: Klaviyo Accounts Reporting API
  slug: open-klaviyo-reporting-api
- collection_type: open
  name: Klaviyo Accounts Segments API
  slug: open-klaviyo-segments-api
- collection_type: open
  name: Klaviyo Accounts Tags API
  slug: open-klaviyo-tags-api
- collection_type: open
  name: Klaviyo Accounts Templates API
  slug: open-klaviyo-templates-api
- collection_type: open
  name: Klaviyo Accounts Tracking Settings API
  slug: open-klaviyo-tracking-settings-api
- collection_type: open
  name: Klaviyo Accounts Web Feeds API
  slug: open-klaviyo-web-feeds-api
- collection_type: open
  name: Klaviyo Accounts Webhooks API
  slug: open-klaviyo-webhooks-api
- collection_type: open
  name: Klaviyo API
  slug: open-klaviyo
common:
- group: commercial
  href: https://artifacts.apis.io/klaviyo/plans/klaviyo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klaviyo-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/klaviyo/finops/klaviyo-finops.yml
  title: ''
  type: FinOps
  url: finops/klaviyo-finops.yml
- group: other
  href: https://artifacts.apis.io/klaviyo/capabilities/klaviyo-capability-edges.yml
  title: Klaviyo Business Capability Map
  type: CapabilityMap
  url: capabilities/klaviyo-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/klaviyo/overview
- group: agent
  href: https://artifacts.apis.io/klaviyo/agentic-access/klaviyo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/klaviyo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/klaviyo/security/klaviyo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/klaviyo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/klaviyo/security/klaviyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klaviyo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/klaviyo/authentication/klaviyo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klaviyo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/klaviyo
- group: company
  title: ''
  type: Website
  url: https://www.klaviyo.com
- group: start
  title: ''
  type: Portal
  url: https://developers.klaviyo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.klaviyo.com/en/docs
- group: docs
  title: ''
  type: Reference
  url: https://developers.klaviyo.com/en/reference/api_overview
- group: auth
  title: ''
  type: Authentication
  url: https://developers.klaviyo.com/en/docs/authenticate_
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.klaviyo.com/en/docs/rate_limits_and_error_handling
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.klaviyo.com/en/docs/changelog_
- group: build
  title: ''
  type: SDKs
  url: https://developers.klaviyo.com/en/docs/sdk_overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.klaviyo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.klaviyo.com/blog
- group: start
  title: ''
  type: Signup
  url: https://www.klaviyo.com/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.klaviyo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.klaviyo.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klaviyo.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.klaviyo.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/klaviyo
- group: build
  title: ''
  type: Integrations
  url: https://www.klaviyo.com/partners
- group: build
  href: https://artifacts.apis.io/klaviyo/packages/klaviyo-packages.yml
  title: ''
  type: Packages
  url: packages/klaviyo-packages.yml
- group: build
  href: https://artifacts.apis.io/klaviyo/packages/klaviyo-packages.yml
  title: ''
  type: SDKs
  url: packages/klaviyo-packages.yml
- group: agent
  href: https://artifacts.apis.io/klaviyo/well-known/klaviyo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klaviyo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/klaviyo/mcp/klaviyo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/klaviyo-mcp.yml
- group: build
  href: https://artifacts.apis.io/klaviyo/mcp/klaviyo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/klaviyo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/klaviyo/llms/klaviyo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klaviyo-llms.txt
- group: design
  href: https://artifacts.apis.io/klaviyo/conformance/klaviyo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klaviyo-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.klaviyo.com/
- group: design
  href: https://artifacts.apis.io/klaviyo/errors/klaviyo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/klaviyo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/klaviyo/lifecycle/klaviyo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klaviyo-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy
- group: auth
  href: https://artifacts.apis.io/klaviyo/scopes/klaviyo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/klaviyo-scopes.yml
- group: auth
  href: https://artifacts.apis.io/klaviyo/security/klaviyo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/klaviyo-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.klaviyo.com/security/bug-reporting
- group: start
  href: https://artifacts.apis.io/klaviyo/sandbox/klaviyo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/klaviyo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/klaviyo/conventions/klaviyo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klaviyo-conventions.yml
- group: design
  href: https://artifacts.apis.io/klaviyo/conventions/klaviyo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/klaviyo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/klaviyo/changelog/klaviyo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/klaviyo-changelog.yml
- group: design
  href: https://artifacts.apis.io/klaviyo/components/klaviyo-components.yml
  title: ''
  type: Components
  url: components/klaviyo-components.yml
- group: design
  href: https://artifacts.apis.io/klaviyo/data-model/klaviyo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klaviyo-data-model.yml
- group: agent
  href: https://artifacts.apis.io/klaviyo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  title: ''
  type: Webhooks
  url: https://developers.klaviyo.com/en/docs/working_with_system_webhooks
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.klaviyo.com/en/docs/get_started
- group: start
  title: ''
  type: SignUp
  url: https://www.klaviyo.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.klaviyo.com/login
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/kinlaneapi/klaviyo/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.klaviyo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.klaviyo.com/en/reference/api_overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/klaviyo
- group: commercial
  href: https://artifacts.apis.io/klaviyo/terms/klaviyo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klaviyo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klaviyo/privacy/klaviyo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klaviyo-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/klaviyo/deprecation/klaviyo-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/klaviyo-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/klaviyo/compliance/klaviyo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/klaviyo-compliance.yml
- group: other
  href: https://artifacts.apis.io/klaviyo/eligibility/klaviyo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klaviyo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/klaviyo/ai-preferences/klaviyo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/klaviyo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/klaviyo/data-license/klaviyo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klaviyo-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/klaviyo/agent-skills
created: '2024-11-07T00:00:00.000Z'
description: Klaviyo is a marketing automation and customer data platform built for ecommerce. Build custom integrations to bring data into Klaviyo to create personalized experiences across email, SMS, mobile push, and more. The Klaviyo API exposes profiles, events, lists, segments, campaigns, flows, catalogs, coupons, metrics, reviews, templates, webhooks, and reporting endpoints for building rich integrations and data pipelines.
features:
- 'Free: 250 profiles, 500 emails/mo, 150 SMS credits/mo'
- Email plan from $20/mo (500 profiles) up to $720+/mo (50K profiles)
- Email + SMS from $35/mo (500 profiles) with 1,250 SMS credits
- 'SMS credits: 1=domestic SMS, 3=MMS, 3-12=international'
- Public API at a.klaviyo.com (verified 2026-08-13; api.klaviyo.com does not serve the API)
- 'Rate limits tiered XS-XL per endpoint: 1/s-15/m (XS) through 350/s-3500/m (XL); L tier is 75/s, 700/m'
- OAuth 2.0 (private apps) and API keys
- Webhooks for profile, event, and metric updates
- Profile and event APIs (track, identify)
- Lists, segments, campaigns, flows
- Templates with drag-and-drop editor
- Predictive analytics (CLV, churn risk)
- AI segments and AI-generated content
- Marketing Agent for campaign and flow creation
- 350+ ecommerce/CRM integrations
- Mobile push notifications and on-site messaging
finops:
- has_sources: true
  method: derived
  name: Klaviyo Finops
  primary_unit: subscription
  service_category: ''
  slug: klaviyo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/klaviyo.png
json_schemas:
- name: AbTestAction
  property_count: 5
  slug: klaviyo-abtestaction
- name: ABTestSendStrategy
  property_count: 1
  slug: klaviyo-abtestsendstrategy
- name: AccountEnum
  property_count: 0
  slug: klaviyo-accountenum
- name: AccountResponseObjectResource
  property_count: 4
  slug: klaviyo-accountresponseobjectresource
- name: ActionOutputCondition
  property_count: 4
  slug: klaviyo-actionoutputcondition
- name: ActionOutputConditionConditionGroup
  property_count: 1
  slug: klaviyo-actionoutputconditionconditiongroup
- name: ActionOutputConditionFilter
  property_count: 1
  slug: klaviyo-actionoutputconditionfilter
- name: ActionOutputSplitAction
  property_count: 5
  slug: klaviyo-actionoutputsplitaction
- name: ActionOutputSplitActionData
  property_count: 1
  slug: klaviyo-actionoutputsplitactiondata
- name: AdditionalField
  property_count: 2
  slug: klaviyo-additionalfield
- name: AfterCloseTimeout
  property_count: 3
  slug: klaviyo-afterclosetimeout
- name: AfterCloseTimeoutProperties
  property_count: 1
  slug: klaviyo-afterclosetimeoutproperties
- name: AgeGate
  property_count: 5
  slug: klaviyo-agegate
- name: AgeGateProperties
  property_count: 10
  slug: klaviyo-agegateproperties
- name: AgeGateStyles
  property_count: 2
  slug: klaviyo-agegatestyles
- name: AlltimeDateFilter
  property_count: 2
  slug: klaviyo-alltimedatefilter
- name: AnniversaryDateFilter
  property_count: 2
  slug: klaviyo-anniversarydatefilter
- name: APIJobErrorPayload
  property_count: 5
  slug: klaviyo-apijoberrorpayload
- name: APIMethodFilter
  property_count: 3
  slug: klaviyo-apimethodfilter
- name: AttributionEnum
  property_count: 0
  slug: klaviyo-attributionenum
- name: AttributionResponseObjectResource
  property_count: 4
  slug: klaviyo-attributionresponseobjectresource
- name: Audiences
  property_count: 2
  slug: klaviyo-audiences
- name: AudiencesUpdate
  property_count: 2
  slug: klaviyo-audiencesupdate
- name: AutomaticWinnerSelectionSettings
  property_count: 3
  slug: klaviyo-automaticwinnerselectionsettings
- name: BackgroundImage
  property_count: 2
  slug: klaviyo-backgroundimage
- name: BackgroundImageStyles
  property_count: 5
  slug: klaviyo-backgroundimagestyles
- name: BackInStock
  property_count: 3
  slug: klaviyo-backinstock
- name: BackInStockDelayAction
  property_count: 4
  slug: klaviyo-backinstockdelayaction
- name: BackInStockDynamicButtonBorderStyles
  property_count: 4
  slug: klaviyo-backinstockdynamicbuttonborderstyles
- name: BackInStockDynamicButtonData
  property_count: 4
  slug: klaviyo-backinstockdynamicbuttondata
- name: BackInStockDynamicButtonDropShadowStyles
  property_count: 5
  slug: klaviyo-backinstockdynamicbuttondropshadowstyles
- name: BackInStockDynamicButtonStyles
  property_count: 7
  slug: klaviyo-backinstockdynamicbuttonstyles
- name: BackInStockDynamicButtonTextStyles
  property_count: 7
  slug: klaviyo-backinstockdynamicbuttontextstyles
- name: BackInStockEmailConsentCheckbox
  property_count: 4
  slug: klaviyo-backinstockemailconsentcheckbox
- name: BackInStockEmailConsentCheckboxProperties
  property_count: 9
  slug: klaviyo-backinstockemailconsentcheckboxproperties
- name: BackInStockEmailConsentCheckboxStyles
  property_count: 3
  slug: klaviyo-backinstockemailconsentcheckboxstyles
- name: BackInStockMethodFilter
  property_count: 2
  slug: klaviyo-backinstockmethodfilter
- name: BackInStockProperties
  property_count: 2
  slug: klaviyo-backinstockproperties
- name: BackInStockSubscriptionEnum
  property_count: 0
  slug: klaviyo-backinstocksubscriptionenum
- name: BannerStyles
  property_count: 3
  slug: klaviyo-bannerstyles
- name: BaseEventCreateQueryBulkEntryResourceObject
  property_count: 2
  slug: klaviyo-baseeventcreatequerybulkentryresourceobject
- name: BaseStyle
  property_count: 4
  slug: klaviyo-basestyle
- name: BaseStyleProperties
  property_count: 5
  slug: klaviyo-basestyleproperties
- name: BaseStyleStyles
  property_count: 15
  slug: klaviyo-basestylestyles
- name: BlockDisplayOptions
  property_count: 3
  slug: klaviyo-blockdisplayoptions
- name: Body
  property_count: 4
  slug: klaviyo-body
- name: BodyProperties
  property_count: 2
  slug: klaviyo-bodyproperties
- name: BodyStyles
  property_count: 2
  slug: klaviyo-bodystyles
- name: BooleanBranchLinks
  property_count: 2
  slug: klaviyo-booleanbranchlinks
- name: BooleanFilter
  property_count: 3
  slug: klaviyo-booleanfilter
- name: BorderStyle
  property_count: 4
  slug: klaviyo-borderstyle
- name: BounceDateFilter
  property_count: 2
  slug: klaviyo-bouncedatefilter
- name: BulkProfileSuppressionsCreateJobResponseObjectResource
  property_count: 5
  slug: klaviyo-bulkprofilesuppressionscreatejobresponseobjectresource
- name: BulkProfileSuppressionsRemoveJobResponseObjectResource
  property_count: 5
  slug: klaviyo-bulkprofilesuppressionsremovejobresponseobjectresource
- name: BulkRemoveMethodFilter
  property_count: 2
  slug: klaviyo-bulkremovemethodfilter
- name: Button
  property_count: 5
  slug: klaviyo-button
- name: ButtonBlockData
  property_count: 4
  slug: klaviyo-buttonblockdata
- name: ButtonBlockProperties
  property_count: 1
  slug: klaviyo-buttonblockproperties
- name: ButtonBlockStyles
  property_count: 25
  slug: klaviyo-buttonblockstyles
- name: ButtonBlockV0
  property_count: 3
  slug: klaviyo-buttonblockv0
- name: ButtonBlockV1
  property_count: 6
  slug: klaviyo-buttonblockv1
- name: ButtonDropShadowStyles
  property_count: 5
  slug: klaviyo-buttondropshadowstyles
- name: ButtonProperties
  property_count: 4
  slug: klaviyo-buttonproperties
- name: ButtonStyles
  property_count: 11
  slug: klaviyo-buttonstyles
- name: CalendarDateFilter
  property_count: 3
  slug: klaviyo-calendardatefilter
- name: CampaignCloneQuery
  property_count: 1
  slug: klaviyo-campaignclonequery
- name: CampaignCloneQueryResourceObject
  property_count: 3
  slug: klaviyo-campaignclonequeryresourceobject
- name: CampaignCreateQuery
  property_count: 1
  slug: klaviyo-campaigncreatequery
- name: CampaignCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-campaigncreatequeryresourceobject
- name: CampaignEnum
  property_count: 0
  slug: klaviyo-campaignenum
- name: CampaignMessageAssignTemplateQuery
  property_count: 1
  slug: klaviyo-campaignmessageassigntemplatequery
- name: CampaignMessageAssignTemplateQueryResourceObject
  property_count: 3
  slug: klaviyo-campaignmessageassigntemplatequeryresourceobject
- name: CampaignMessageCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-campaignmessagecreatequeryresourceobject
- name: CampaignMessageEnum
  property_count: 0
  slug: klaviyo-campaignmessageenum
- name: CampaignMessageImageUpdateQuery
  property_count: 1
  slug: klaviyo-campaignmessageimageupdatequery
- name: CampaignMessageIncrement
  property_count: 1
  slug: klaviyo-campaignmessageincrement
- name: CampaignMessagePartialUpdateQuery
  property_count: 1
  slug: klaviyo-campaignmessagepartialupdatequery
- name: CampaignMessagePartialUpdateQueryResourceObject
  property_count: 4
  slug: klaviyo-campaignmessagepartialupdatequeryresourceobject
- name: CampaignMessageProperty
  property_count: 2
  slug: klaviyo-campaignmessageproperty
- name: CampaignMessageResponseObjectResource
  property_count: 5
  slug: klaviyo-campaignmessageresponseobjectresource
- name: CampaignMessageStaticCount
  property_count: 2
  slug: klaviyo-campaignmessagestaticcount
- name: CampaignPartialUpdateQuery
  property_count: 1
  slug: klaviyo-campaignpartialupdatequery
- name: CampaignPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-campaignpartialupdatequeryresourceobject
- name: CampaignRecipientEstimationEnum
  property_count: 0
  slug: klaviyo-campaignrecipientestimationenum
- name: CampaignRecipientEstimationJobCreateQuery
  property_count: 1
  slug: klaviyo-campaignrecipientestimationjobcreatequery
- name: CampaignRecipientEstimationJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-campaignrecipientestimationjobcreatequeryresourceobject
- name: CampaignRecipientEstimationJobEnum
  property_count: 0
  slug: klaviyo-campaignrecipientestimationjobenum
- name: CampaignRecipientEstimationJobResponseObjectResource
  property_count: 4
  slug: klaviyo-campaignrecipientestimationjobresponseobjectresource
- name: CampaignRecipientEstimationResponseObjectResource
  property_count: 4
  slug: klaviyo-campaignrecipientestimationresponseobjectresource
- name: CampaignResponseObjectResource
  property_count: 5
  slug: klaviyo-campaignresponseobjectresource
- name: CampaignsEmailTrackingOptions
  property_count: 4
  slug: klaviyo-campaignsemailtrackingoptions
- name: CampaignSendJobCreateQuery
  property_count: 1
  slug: klaviyo-campaignsendjobcreatequery
- name: CampaignSendJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-campaignsendjobcreatequeryresourceobject
- name: CampaignSendJobEnum
  property_count: 0
  slug: klaviyo-campaignsendjobenum
- name: CampaignSendJobPartialUpdateQuery
  property_count: 1
  slug: klaviyo-campaignsendjobpartialupdatequery
- name: CampaignSendJobPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-campaignsendjobpartialupdatequeryresourceobject
- name: CampaignSendJobResponseObjectResource
  property_count: 4
  slug: klaviyo-campaignsendjobresponseobjectresource
- name: CampaignsSMSTrackingOptions
  property_count: 2
  slug: klaviyo-campaignssmstrackingoptions
- name: CampaignTrackingSettingDynamicParam
  property_count: 2
  slug: klaviyo-campaigntrackingsettingdynamicparam
- name: CampaignTrackingSettingStaticParam
  property_count: 2
  slug: klaviyo-campaigntrackingsettingstaticparam
- name: CampaignValuesReportEnum
  property_count: 0
  slug: klaviyo-campaignvaluesreportenum
- name: CampaignValuesRequestDTO
  property_count: 1
  slug: klaviyo-campaignvaluesrequestdto
- name: CampaignValuesRequestDTOResourceObject
  property_count: 2
  slug: klaviyo-campaignvaluesrequestdtoresourceobject
- name: CarrierDeactivationMethodFilter
  property_count: 2
  slug: klaviyo-carrierdeactivationmethodfilter
- name: CartItemCount
  property_count: 3
  slug: klaviyo-cartitemcount
- name: CartItemCountProperties
  property_count: 2
  slug: klaviyo-cartitemcountproperties
- name: CartProduct
  property_count: 3
  slug: klaviyo-cartproduct
- name: CartProductProperties
  property_count: 2
  slug: klaviyo-cartproductproperties
- name: CartValue
  property_count: 3
  slug: klaviyo-cartvalue
- name: CartValueProperties
  property_count: 2
  slug: klaviyo-cartvalueproperties
- name: CatalogCategoryBulkCreateJobEnum
  property_count: 0
  slug: klaviyo-catalogcategorybulkcreatejobenum
- name: CatalogCategoryBulkDeleteJobEnum
  property_count: 0
  slug: klaviyo-catalogcategorybulkdeletejobenum
- name: CatalogCategoryBulkUpdateJobEnum
  property_count: 0
  slug: klaviyo-catalogcategorybulkupdatejobenum
- name: CatalogCategoryCreateJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogcategorycreatejobcreatequery
- name: CatalogCategoryCreateJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogcategorycreatejobcreatequeryresourceobject
- name: CatalogCategoryCreateJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogcategorycreatejobresponseobjectresource
- name: CatalogCategoryCreateQuery
  property_count: 1
  slug: klaviyo-catalogcategorycreatequery
- name: CatalogCategoryCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-catalogcategorycreatequeryresourceobject
- name: CatalogCategoryDeleteJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogcategorydeletejobcreatequery
- name: CatalogCategoryDeleteJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogcategorydeletejobcreatequeryresourceobject
- name: CatalogCategoryDeleteJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogcategorydeletejobresponseobjectresource
- name: CatalogCategoryDeleteQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogcategorydeletequeryresourceobject
- name: CatalogCategoryEnum
  property_count: 0
  slug: klaviyo-catalogcategoryenum
- name: CatalogCategoryItemOp
  property_count: 1
  slug: klaviyo-catalogcategoryitemop
- name: CatalogCategoryResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogcategoryresponseobjectresource
- name: CatalogCategoryUpdateJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogcategoryupdatejobcreatequery
- name: CatalogCategoryUpdateJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogcategoryupdatejobcreatequeryresourceobject
- name: CatalogCategoryUpdateJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogcategoryupdatejobresponseobjectresource
- name: CatalogCategoryUpdateQuery
  property_count: 1
  slug: klaviyo-catalogcategoryupdatequery
- name: CatalogCategoryUpdateQueryResourceObject
  property_count: 4
  slug: klaviyo-catalogcategoryupdatequeryresourceobject
- name: CatalogItemBulkCreateJobEnum
  property_count: 0
  slug: klaviyo-catalogitembulkcreatejobenum
- name: CatalogItemBulkDeleteJobEnum
  property_count: 0
  slug: klaviyo-catalogitembulkdeletejobenum
- name: CatalogItemBulkUpdateJobEnum
  property_count: 0
  slug: klaviyo-catalogitembulkupdatejobenum
- name: CatalogItemCategoryOp
  property_count: 1
  slug: klaviyo-catalogitemcategoryop
- name: CatalogItemCreateJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogitemcreatejobcreatequery
- name: CatalogItemCreateJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogitemcreatejobcreatequeryresourceobject
- name: CatalogItemCreateJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogitemcreatejobresponseobjectresource
- name: CatalogItemCreateQuery
  property_count: 1
  slug: klaviyo-catalogitemcreatequery
- name: CatalogItemCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-catalogitemcreatequeryresourceobject
- name: CatalogItemDeleteJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogitemdeletejobcreatequery
- name: CatalogItemDeleteJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogitemdeletejobcreatequeryresourceobject
- name: CatalogItemDeleteJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogitemdeletejobresponseobjectresource
- name: CatalogItemDeleteQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogitemdeletequeryresourceobject
- name: CatalogItemEnum
  property_count: 0
  slug: klaviyo-catalogitemenum
- name: CatalogItemResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogitemresponseobjectresource
- name: CatalogItemUpdateJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogitemupdatejobcreatequery
- name: CatalogItemUpdateJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogitemupdatejobcreatequeryresourceobject
- name: CatalogItemUpdateJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogitemupdatejobresponseobjectresource
- name: CatalogItemUpdateQuery
  property_count: 1
  slug: klaviyo-catalogitemupdatequery
- name: CatalogItemUpdateQueryResourceObject
  property_count: 4
  slug: klaviyo-catalogitemupdatequeryresourceobject
- name: CatalogVariantBulkCreateJobEnum
  property_count: 0
  slug: klaviyo-catalogvariantbulkcreatejobenum
- name: CatalogVariantBulkDeleteJobEnum
  property_count: 0
  slug: klaviyo-catalogvariantbulkdeletejobenum
- name: CatalogVariantBulkUpdateJobEnum
  property_count: 0
  slug: klaviyo-catalogvariantbulkupdatejobenum
- name: CatalogVariantCreateJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogvariantcreatejobcreatequery
- name: CatalogVariantCreateJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogvariantcreatejobcreatequeryresourceobject
- name: CatalogVariantCreateJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogvariantcreatejobresponseobjectresource
- name: CatalogVariantCreateQuery
  property_count: 1
  slug: klaviyo-catalogvariantcreatequery
- name: CatalogVariantCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-catalogvariantcreatequeryresourceobject
- name: CatalogVariantDeleteJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogvariantdeletejobcreatequery
- name: CatalogVariantDeleteJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogvariantdeletejobcreatequeryresourceobject
- name: CatalogVariantDeleteJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogvariantdeletejobresponseobjectresource
- name: CatalogVariantDeleteQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogvariantdeletequeryresourceobject
- name: CatalogVariantEnum
  property_count: 0
  slug: klaviyo-catalogvariantenum
- name: CatalogVariantResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogvariantresponseobjectresource
- name: CatalogVariantUpdateJobCreateQuery
  property_count: 1
  slug: klaviyo-catalogvariantupdatejobcreatequery
- name: CatalogVariantUpdateJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-catalogvariantupdatejobcreatequeryresourceobject
- name: CatalogVariantUpdateJobResponseObjectResource
  property_count: 5
  slug: klaviyo-catalogvariantupdatejobresponseobjectresource
- name: CatalogVariantUpdateQuery
  property_count: 1
  slug: klaviyo-catalogvariantupdatequery
- name: CatalogVariantUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-catalogvariantupdatequeryresourceobject
- name: Channel
  property_count: 3
  slug: klaviyo-channel
- name: ChannelProperties
  property_count: 1
  slug: klaviyo-channelproperties
- name: ChannelSettings
  property_count: 2
  slug: klaviyo-channelsettings
- name: Checkboxes
  property_count: 4
  slug: klaviyo-checkboxes
- name: CheckboxesProperties
  property_count: 9
  slug: klaviyo-checkboxesproperties
- name: CheckboxesStyles
  property_count: 4
  slug: klaviyo-checkboxesstyles
- name: CheckoutMethodFilter
  property_count: 2
  slug: klaviyo-checkoutmethodfilter
- name: ClientBISSubscriptionCreateQuery
  property_count: 1
  slug: klaviyo-clientbissubscriptioncreatequery
- name: ClientBISSubscriptionCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-clientbissubscriptioncreatequeryresourceobject
- name: ClientReviewResponseDTOObjectResource
  property_count: 4
  slug: klaviyo-clientreviewresponsedtoobjectresource
- name: Close
  property_count: 4
  slug: klaviyo-close
- name: CloseButtonStyle
  property_count: 6
  slug: klaviyo-closebuttonstyle
- name: CloseProperties
  property_count: 1
  slug: klaviyo-closeproperties
- name: CodeAction
  property_count: 5
  slug: klaviyo-codeaction
- name: CollectionLinks
  property_count: 5
  slug: klaviyo-collectionlinks
- name: ColumnData
  property_count: 0
  slug: klaviyo-columndata
- name: ColumnStyles
  property_count: 2
  slug: klaviyo-columnstyles
- name: ColumnV0
  property_count: 3
  slug: klaviyo-columnv0
- name: ColumnV1
  property_count: 4
  slug: klaviyo-columnv1
- name: ConditionalBranchAction
  property_count: 5
  slug: klaviyo-conditionalbranchaction
- name: ConditionalBranchActionData
  property_count: 1
  slug: klaviyo-conditionalbranchactiondata
- name: ConditionGroup
  property_count: 1
  slug: klaviyo-conditiongroup
- name: ConstantContactIntegrationFilter
  property_count: 3
  slug: klaviyo-constantcontactintegrationfilter
- name: ConstantContactIntegrationMethodFilter
  property_count: 3
  slug: klaviyo-constantcontactintegrationmethodfilter
- name: ContactInformation
  property_count: 5
  slug: klaviyo-contactinformation
- name: ContentExperimentAction
  property_count: 5
  slug: klaviyo-contentexperimentaction
- name: ContentRepeatV0
  property_count: 2
  slug: klaviyo-contentrepeatv0
- name: ContentRepeatV1
  property_count: 2
  slug: klaviyo-contentrepeatv1
- name: ConversationEnum
  property_count: 0
  slug: klaviyo-conversationenum
- name: ConversationMessageCreateQuery
  property_count: 1
  slug: klaviyo-conversationmessagecreatequery
- name: ConversationMessageCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-conversationmessagecreatequeryresourceobject
- name: ConversationMessageEnum
  property_count: 0
  slug: klaviyo-conversationmessageenum
- name: ConversationResponseObjectResource
  property_count: 4
  slug: klaviyo-conversationresponseobjectresource
- name: CountdownDelayAction
  property_count: 5
  slug: klaviyo-countdowndelayaction
- name: CountdownDelayActionData
  property_count: 5
  slug: klaviyo-countdowndelayactiondata
- name: CountdownTimer
  property_count: 4
  slug: klaviyo-countdowntimer
- name: CountdownTimerProperties
  property_count: 5
  slug: klaviyo-countdowntimerproperties
- name: CountdownTimerStyles
  property_count: 6
  slug: klaviyo-countdowntimerstyles
- name: Coupon
  property_count: 4
  slug: klaviyo-coupon
- name: CouponBlockData
  property_count: 4
  slug: klaviyo-couponblockdata
- name: CouponBlockProperties
  property_count: 4
  slug: klaviyo-couponblockproperties
- name: CouponBlockStyles
  property_count: 30
  slug: klaviyo-couponblockstyles
- name: CouponBlockV0
  property_count: 3
  slug: klaviyo-couponblockv0
- name: CouponBlockV1
  property_count: 6
  slug: klaviyo-couponblockv1
- name: CouponCodeBulkCreateJobEnum
  property_count: 0
  slug: klaviyo-couponcodebulkcreatejobenum
- name: CouponCodeCreateJobCreateQuery
  property_count: 1
  slug: klaviyo-couponcodecreatejobcreatequery
- name: CouponCodeCreateJobCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-couponcodecreatejobcreatequeryresourceobject
- name: CouponCodeCreateJobResponseObjectResource
  property_count: 5
  slug: klaviyo-couponcodecreatejobresponseobjectresource
- name: CouponCodeCreateQuery
  property_count: 1
  slug: klaviyo-couponcodecreatequery
- name: CouponCodeCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-couponcodecreatequeryresourceobject
- name: CouponCodeEnum
  property_count: 0
  slug: klaviyo-couponcodeenum
- name: CouponCodeResponseObjectResource
  property_count: 5
  slug: klaviyo-couponcoderesponseobjectresource
- name: CouponCodeUpdateQuery
  property_count: 1
  slug: klaviyo-couponcodeupdatequery
- name: CouponCodeUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-couponcodeupdatequeryresourceobject
- name: CouponCreateQuery
  property_count: 1
  slug: klaviyo-couponcreatequery
- name: CouponCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-couponcreatequeryresourceobject
- name: CouponEnum
  property_count: 0
  slug: klaviyo-couponenum
- name: CouponProperties
  property_count: 4
  slug: klaviyo-couponproperties
- name: CouponResponseObjectResource
  property_count: 4
  slug: klaviyo-couponresponseobjectresource
- name: CouponStyles
  property_count: 5
  slug: klaviyo-couponstyles
- name: CouponUpdateQuery
  property_count: 1
  slug: klaviyo-couponupdatequery
- name: CouponUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-couponupdatequeryresourceobject
- name: CustomCss
  property_count: 2
  slug: klaviyo-customcss
- name: CustomJavascript
  property_count: 3
  slug: klaviyo-customjavascript
- name: CustomMetricCondition
  property_count: 2
  slug: klaviyo-custommetriccondition
- name: CustomMetricCreateQuery
  property_count: 1
  slug: klaviyo-custommetriccreatequery
- name: CustomMetricCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-custommetriccreatequeryresourceobject
- name: CustomMetricDefinition
  property_count: 2
  slug: klaviyo-custommetricdefinition
- name: CustomMetricEnum
  property_count: 0
  slug: klaviyo-custommetricenum
- name: CustomMetricGroup
  property_count: 3
  slug: klaviyo-custommetricgroup
- name: CustomMetricPartialUpdateQuery
  property_count: 1
  slug: klaviyo-custommetricpartialupdatequery
- name: CustomMetricPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-custommetricpartialupdatequeryresourceobject
- name: CustomMetricResponseObjectResource
  property_count: 5
  slug: klaviyo-custommetricresponseobjectresource
- name: CustomObjectPropertyCondition
  property_count: 4
  slug: klaviyo-customobjectpropertycondition
- name: CustomObjectTriggerCondition
  property_count: 3
  slug: klaviyo-customobjecttriggercondition
- name: CustomQuestionDTO
  property_count: 2
  slug: klaviyo-customquestiondto
- name: CustomSourceFilter
  property_count: 2
  slug: klaviyo-customsourcefilter
- name: CustomTimeframe
  property_count: 2
  slug: klaviyo-customtimeframe
- name: CustomTrackingParamDTO
  property_count: 3
  slug: klaviyo-customtrackingparamdto
- name: DataPrivacyCreateDeletionJobQuery
  property_count: 1
  slug: klaviyo-dataprivacycreatedeletionjobquery
- name: DataPrivacyCreateDeletionJobQueryResourceObject
  property_count: 2
  slug: klaviyo-dataprivacycreatedeletionjobqueryresourceobject
- name: DataPrivacyDeletionJobEnum
  property_count: 0
  slug: klaviyo-dataprivacydeletionjobenum
- name: DataPrivacyProfileQueryResourceObject
  property_count: 3
  slug: klaviyo-dataprivacyprofilequeryresourceobject
- name: DataSourceCreateQuery
  property_count: 1
  slug: klaviyo-datasourcecreatequery
- name: DataSourceCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-datasourcecreatequeryresourceobject
- name: DataSourceEnum
  property_count: 0
  slug: klaviyo-datasourceenum
- name: DataSourceRecordBulkCreateJobCreateQuery
  property_count: 1
  slug: klaviyo-datasourcerecordbulkcreatejobcreatequery
- name: DataSourceRecordBulkCreateJobCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-datasourcerecordbulkcreatejobcreatequeryresourceobject
- name: DataSourceRecordBulkCreateJobEnum
  property_count: 0
  slug: klaviyo-datasourcerecordbulkcreatejobenum
- name: DataSourceRecordCreateJobCreateQuery
  property_count: 1
  slug: klaviyo-datasourcerecordcreatejobcreatequery
- name: DataSourceRecordCreateJobCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-datasourcerecordcreatejobcreatequeryresourceobject
- name: DataSourceRecordCreateJobEnum
  property_count: 0
  slug: klaviyo-datasourcerecordcreatejobenum
- name: DataSourceRecordEnum
  property_count: 0
  slug: klaviyo-datasourcerecordenum
- name: DataSourceRecordResourceObject
  property_count: 2
  slug: klaviyo-datasourcerecordresourceobject
- name: DataSourceResponseObjectResource
  property_count: 4
  slug: klaviyo-datasourceresponseobjectresource
- name: DataWarehouseImportMethodFilter
  property_count: 2
  slug: klaviyo-datawarehouseimportmethodfilter
- name: Date
  property_count: 4
  slug: klaviyo-date
- name: DateProperties
  property_count: 9
  slug: klaviyo-dateproperties
- name: DateStyles
  property_count: 2
  slug: klaviyo-datestyles
- name: Delay
  property_count: 3
  slug: klaviyo-delay
- name: DelayProperties
  property_count: 1
  slug: klaviyo-delayproperties
- name: Device
  property_count: 3
  slug: klaviyo-device
- name: DeviceMetadata
  property_count: 12
  slug: klaviyo-devicemetadata
- name: DeviceProperties
  property_count: 1
  slug: klaviyo-deviceproperties
- name: DisplayOptions
  property_count: 3
  slug: klaviyo-displayoptions
- name: DoubleOptinFilter
  property_count: 2
  slug: klaviyo-doubleoptinfilter
- name: Dropdown
  property_count: 4
  slug: klaviyo-dropdown
- name: DropdownProperties
  property_count: 9
  slug: klaviyo-dropdownproperties
- name: DropdownStyles
  property_count: 2
  slug: klaviyo-dropdownstyles
- name: DropShadow
  property_count: 3
  slug: klaviyo-dropshadow
- name: DropShadowBlockData
  property_count: 2
  slug: klaviyo-dropshadowblockdata
- name: DropShadowBlockStyles
  property_count: 7
  slug: klaviyo-dropshadowblockstyles
- name: DropShadowBlockV0
  property_count: 3
  slug: klaviyo-dropshadowblockv0
- name: DropShadowBlockV1
  property_count: 6
  slug: klaviyo-dropshadowblockv1
- name: DynamicButton
  property_count: 3
  slug: klaviyo-dynamicbutton
- name: DynamicImageBlockProperties
  property_count: 4
  slug: klaviyo-dynamicimageblockproperties
- name: DynamicProductBlockProperties
  property_count: 16
  slug: klaviyo-dynamicproductblockproperties
- name: DynamicReviewBlockProperties
  property_count: 17
  slug: klaviyo-dynamicreviewblockproperties
- name: DynamicTableBlockProperties
  property_count: 6
  slug: klaviyo-dynamictableblockproperties
- name: DynamicTrackingParam
  property_count: 3
  slug: klaviyo-dynamictrackingparam
- name: EffectiveDateFilter
  property_count: 2
  slug: klaviyo-effectivedatefilter
- name: Email
  property_count: 4
  slug: klaviyo-email
- name: EmailChannel
  property_count: 1
  slug: klaviyo-emailchannel
- name: EmailContent
  property_count: 7
  slug: klaviyo-emailcontent
- name: EmailContentSubObject
  property_count: 7
  slug: klaviyo-emailcontentsubobject
- name: EmailMarketing
  property_count: 10
  slug: klaviyo-emailmarketing
- name: EmailMarketingListSuppression
  property_count: 3
  slug: klaviyo-emailmarketinglistsuppression
- name: EmailMarketingSuppression
  property_count: 2
  slug: klaviyo-emailmarketingsuppression
- name: EmailMessageDefinition
  property_count: 3
  slug: klaviyo-emailmessagedefinition
- name: EmailProperties
  property_count: 8
  slug: klaviyo-emailproperties
- name: EmailSendOptions
  property_count: 1
  slug: klaviyo-emailsendoptions
- name: EmailStyles
  property_count: 2
  slug: klaviyo-emailstyles
- name: EmailSubscriptionParameters
  property_count: 1
  slug: klaviyo-emailsubscriptionparameters
- name: EmailUnsubscriptionParameters
  property_count: 1
  slug: klaviyo-emailunsubscriptionparameters
- name: EncodedFormResponseObjectResource
  property_count: 4
  slug: klaviyo-encodedformresponseobjectresource
- name: EqualsStringFilter
  property_count: 3
  slug: klaviyo-equalsstringfilter
- name: ErrorMessages
  property_count: 2
  slug: klaviyo-errormessages
- name: ErrorSource
  property_count: 1
  slug: klaviyo-errorsource
- name: EventBulkCreateEnum
  property_count: 0
  slug: klaviyo-eventbulkcreateenum
- name: EventBulkCreateJobEnum
  property_count: 0
  slug: klaviyo-eventbulkcreatejobenum
- name: EventCreateQueryV2
  property_count: 1
  slug: klaviyo-eventcreatequeryv2
- name: EventCreateQueryV2ResourceObject
  property_count: 2
  slug: klaviyo-eventcreatequeryv2resourceobject
- name: EventEnum
  property_count: 0
  slug: klaviyo-eventenum
- name: EventProfileCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-eventprofilecreatequeryresourceobject
- name: EventResponseObjectResource
  property_count: 5
  slug: klaviyo-eventresponseobjectresource
- name: EventsBulkCreateJob
  property_count: 1
  slug: klaviyo-eventsbulkcreatejob
- name: EventsBulkCreateJobResourceObject
  property_count: 2
  slug: klaviyo-eventsbulkcreatejobresourceobject
- name: EventsBulkCreateQuery
  property_count: 1
  slug: klaviyo-eventsbulkcreatequery
- name: EventsBulkCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-eventsbulkcreatequeryresourceobject
- name: ExistenceOperatorExistenceFilter
  property_count: 2
  slug: klaviyo-existenceoperatorexistencefilter
- name: ExitIntent
  property_count: 3
  slug: klaviyo-exitintent
- name: ExplicitlyReachable
  property_count: 2
  slug: klaviyo-explicitlyreachable
- name: ExplicitlyUnreachable
  property_count: 2
  slug: klaviyo-explicitlyunreachable
- name: FailedAgeGateMethodFilter
  property_count: 2
  slug: klaviyo-failedagegatemethodfilter
- name: FixedTimerConfiguration
  property_count: 3
  slug: klaviyo-fixedtimerconfiguration
- name: FlowActionEncodedResponseObjectResource
  property_count: 5
  slug: klaviyo-flowactionencodedresponseobjectresource
- name: FlowActionEnum
  property_count: 0
  slug: klaviyo-flowactionenum
- name: FlowActionUpdateQuery
  property_count: 1
  slug: klaviyo-flowactionupdatequery
- name: FlowActionUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-flowactionupdatequeryresourceobject
- name: FlowCreateQuery
  property_count: 1
  slug: klaviyo-flowcreatequery
- name: FlowCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-flowcreatequeryresourceobject
- name: FlowDefinition
  property_count: 5
  slug: klaviyo-flowdefinition
- name: FlowEmail
  property_count: 15
  slug: klaviyo-flowemail
- name: FlowEnum
  property_count: 0
  slug: klaviyo-flowenum
- name: FlowInternalAlert
  property_count: 7
  slug: klaviyo-flowinternalalert
- name: FlowMessageEncodedResponseObjectResource
  property_count: 5
  slug: klaviyo-flowmessageencodedresponseobjectresource
- name: FlowMessageEnum
  property_count: 0
  slug: klaviyo-flowmessageenum
- name: FlowPushNotification
  property_count: 19
  slug: klaviyo-flowpushnotification
- name: FlowResponseObjectResource
  property_count: 5
  slug: klaviyo-flowresponseobjectresource
- name: FlowSeriesReportEnum
  property_count: 0
  slug: klaviyo-flowseriesreportenum
- name: FlowSeriesRequestDTO
  property_count: 1
  slug: klaviyo-flowseriesrequestdto
- name: FlowSeriesRequestDTOResourceObject
  property_count: 2
  slug: klaviyo-flowseriesrequestdtoresourceobject
- name: FlowSms
  property_count: 17
  slug: klaviyo-flowsms
- name: FlowsProfileMetricCondition
  property_count: 6
  slug: klaviyo-flowsprofilemetriccondition
- name: FlowTrackingSettingDynamicParam
  property_count: 2
  slug: klaviyo-flowtrackingsettingdynamicparam
- name: FlowTrackingSettingStaticParam
  property_count: 2
  slug: klaviyo-flowtrackingsettingstaticparam
- name: FlowUpdateQuery
  property_count: 1
  slug: klaviyo-flowupdatequery
- name: FlowUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-flowupdatequeryresourceobject
- name: FlowV2ResponseObjectResource
  property_count: 5
  slug: klaviyo-flowv2responseobjectresource
- name: FlowValuesReportEnum
  property_count: 0
  slug: klaviyo-flowvaluesreportenum
- name: FlowValuesRequestDTO
  property_count: 1
  slug: klaviyo-flowvaluesrequestdto
- name: FlowValuesRequestDTOResourceObject
  property_count: 2
  slug: klaviyo-flowvaluesrequestdtoresourceobject
- name: FlowWebhook
  property_count: 5
  slug: klaviyo-flowwebhook
- name: FlowWhatsApp
  property_count: 7
  slug: klaviyo-flowwhatsapp
- name: FormCreateQuery
  property_count: 1
  slug: klaviyo-formcreatequery
- name: FormCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-formcreatequeryresourceobject
- name: FormDefinition
  property_count: 1
  slug: klaviyo-formdefinition
- name: FormEnum
  property_count: 0
  slug: klaviyo-formenum
- name: FormMethodFilter
  property_count: 3
  slug: klaviyo-formmethodfilter
- name: FormResponseObjectResource
  property_count: 5
  slug: klaviyo-formresponseobjectresource
- name: FormSeriesReportEnum
  property_count: 0
  slug: klaviyo-formseriesreportenum
- name: FormSeriesRequestDTO
  property_count: 1
  slug: klaviyo-formseriesrequestdto
- name: FormSeriesRequestDTOResourceObject
  property_count: 2
  slug: klaviyo-formseriesrequestdtoresourceobject
- name: FormSubscribeFilter
  property_count: 3
  slug: klaviyo-formsubscribefilter
- name: FormValuesReportEnum
  property_count: 0
  slug: klaviyo-formvaluesreportenum
- name: FormValuesRequestDTO
  property_count: 1
  slug: klaviyo-formvaluesrequestdto
- name: FormValuesRequestDTOResourceObject
  property_count: 2
  slug: klaviyo-formvaluesrequestdtoresourceobject
- name: FormVersionABTest
  property_count: 1
  slug: klaviyo-formversionabtest
- name: FormVersionEnum
  property_count: 0
  slug: klaviyo-formversionenum
- name: FormVersionResponseObjectResource
  property_count: 4
  slug: klaviyo-formversionresponseobjectresource
- name: GeofenceEnum
  property_count: 0
  slug: klaviyo-geofenceenum
- name: GeofenceResponseObjectResource
  property_count: 4
  slug: klaviyo-geofenceresponseobjectresource
- name: GetAccountResponse
  property_count: 2
  slug: klaviyo-getaccountresponse
- name: GetAccountResponseCollection
  property_count: 2
  slug: klaviyo-getaccountresponsecollection
- name: GetBulkProfileSuppressionsCreateJobResponse
  property_count: 2
  slug: klaviyo-getbulkprofilesuppressionscreatejobresponse
- name: GetBulkProfileSuppressionsCreateJobResponseCollection
  property_count: 2
  slug: klaviyo-getbulkprofilesuppressionscreatejobresponsecollection
- name: GetBulkProfileSuppressionsRemoveJobResponse
  property_count: 2
  slug: klaviyo-getbulkprofilesuppressionsremovejobresponse
- name: GetBulkProfileSuppressionsRemoveJobResponseCollection
  property_count: 2
  slug: klaviyo-getbulkprofilesuppressionsremovejobresponsecollection
- name: GetCampaignMessageCampaignRelationshipResponse
  property_count: 2
  slug: klaviyo-getcampaignmessagecampaignrelationshipresponse
- name: GetCampaignMessageImageRelationshipResponse
  property_count: 2
  slug: klaviyo-getcampaignmessageimagerelationshipresponse
- name: GetCampaignMessageResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getcampaignmessageresponsecollectioncompounddocument
- name: GetCampaignMessageResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcampaignmessageresponsecompounddocument
- name: GetCampaignMessagesRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getcampaignmessagesrelationshipsresponsecollection
- name: GetCampaignMessageTemplateRelationshipResponse
  property_count: 2
  slug: klaviyo-getcampaignmessagetemplaterelationshipresponse
- name: GetCampaignRecipientEstimationJobResponse
  property_count: 2
  slug: klaviyo-getcampaignrecipientestimationjobresponse
- name: GetCampaignRecipientEstimationResponse
  property_count: 2
  slug: klaviyo-getcampaignrecipientestimationresponse
- name: GetCampaignResponse
  property_count: 2
  slug: klaviyo-getcampaignresponse
- name: GetCampaignResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getcampaignresponsecollectioncompounddocument
- name: GetCampaignResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcampaignresponsecompounddocument
- name: GetCampaignSendJobResponse
  property_count: 2
  slug: klaviyo-getcampaignsendjobresponse
- name: GetCampaignTagsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getcampaigntagsrelationshipsresponsecollection
- name: GetCatalogCategoryCreateJobResponseCollectionCompoundDocument
  property_count: 2
  slug: klaviyo-getcatalogcategorycreatejobresponsecollectioncompounddocumen
- name: GetCatalogCategoryCreateJobResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcatalogcategorycreatejobresponsecompounddocument
- name: GetCatalogCategoryDeleteJobResponse
  property_count: 2
  slug: klaviyo-getcatalogcategorydeletejobresponse
- name: GetCatalogCategoryDeleteJobResponseCollection
  property_count: 2
  slug: klaviyo-getcatalogcategorydeletejobresponsecollection
- name: GetCatalogCategoryItemsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getcatalogcategoryitemsrelationshipsresponsecollection
- name: GetCatalogCategoryResponse
  property_count: 2
  slug: klaviyo-getcatalogcategoryresponse
- name: GetCatalogCategoryResponseCollection
  property_count: 2
  slug: klaviyo-getcatalogcategoryresponsecollection
- name: GetCatalogCategoryUpdateJobResponseCollectionCompoundDocument
  property_count: 2
  slug: klaviyo-getcatalogcategoryupdatejobresponsecollectioncompounddocumen
- name: GetCatalogCategoryUpdateJobResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcatalogcategoryupdatejobresponsecompounddocument
- name: GetCatalogItemCategoriesRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getcatalogitemcategoriesrelationshipsresponsecollection
- name: GetCatalogItemCreateJobResponseCollectionCompoundDocument
  property_count: 2
  slug: klaviyo-getcatalogitemcreatejobresponsecollectioncompounddocument
- name: GetCatalogItemCreateJobResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcatalogitemcreatejobresponsecompounddocument
- name: GetCatalogItemDeleteJobResponse
  property_count: 2
  slug: klaviyo-getcatalogitemdeletejobresponse
- name: GetCatalogItemDeleteJobResponseCollection
  property_count: 2
  slug: klaviyo-getcatalogitemdeletejobresponsecollection
- name: GetCatalogItemResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getcatalogitemresponsecollectioncompounddocument
- name: GetCatalogItemResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcatalogitemresponsecompounddocument
- name: GetCatalogItemUpdateJobResponseCollectionCompoundDocument
  property_count: 2
  slug: klaviyo-getcatalogitemupdatejobresponsecollectioncompounddocument
- name: GetCatalogItemUpdateJobResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcatalogitemupdatejobresponsecompounddocument
- name: GetCatalogItemVariantsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getcatalogitemvariantsrelationshipsresponsecollection
- name: GetCatalogVariantCreateJobResponseCollectionCompoundDocument
  property_count: 2
  slug: klaviyo-getcatalogvariantcreatejobresponsecollectioncompounddocument
- name: GetCatalogVariantCreateJobResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcatalogvariantcreatejobresponsecompounddocument
- name: GetCatalogVariantDeleteJobResponse
  property_count: 2
  slug: klaviyo-getcatalogvariantdeletejobresponse
- name: GetCatalogVariantDeleteJobResponseCollection
  property_count: 2
  slug: klaviyo-getcatalogvariantdeletejobresponsecollection
- name: GetCatalogVariantResponse
  property_count: 2
  slug: klaviyo-getcatalogvariantresponse
- name: GetCatalogVariantResponseCollection
  property_count: 2
  slug: klaviyo-getcatalogvariantresponsecollection
- name: GetCatalogVariantUpdateJobResponseCollectionCompoundDocument
  property_count: 2
  slug: klaviyo-getcatalogvariantupdatejobresponsecollectioncompounddocument
- name: GetCatalogVariantUpdateJobResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcatalogvariantupdatejobresponsecompounddocument
- name: GetClientReviewResponseDTOCollection
  property_count: 2
  slug: klaviyo-getclientreviewresponsedtocollection
- name: GetConversationResponse
  property_count: 2
  slug: klaviyo-getconversationresponse
- name: GetCouponCodeCouponRelationshipResponse
  property_count: 2
  slug: klaviyo-getcouponcodecouponrelationshipresponse
- name: GetCouponCodeCreateJobResponseCollectionCompoundDocument
  property_count: 2
  slug: klaviyo-getcouponcodecreatejobresponsecollectioncompounddocument
- name: GetCouponCodeCreateJobResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcouponcodecreatejobresponsecompounddocument
- name: GetCouponCodeResponseCollection
  property_count: 2
  slug: klaviyo-getcouponcoderesponsecollection
- name: GetCouponCodeResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getcouponcoderesponsecollectioncompounddocument
- name: GetCouponCodeResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcouponcoderesponsecompounddocument
- name: GetCouponCodesRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getcouponcodesrelationshipsresponsecollection
- name: GetCouponResponse
  property_count: 2
  slug: klaviyo-getcouponresponse
- name: GetCouponResponseCollection
  property_count: 2
  slug: klaviyo-getcouponresponsecollection
- name: GetCustomMetricMetricsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getcustommetricmetricsrelationshipsresponsecollection
- name: GetCustomMetricResponse
  property_count: 2
  slug: klaviyo-getcustommetricresponse
- name: GetCustomMetricResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getcustommetricresponsecollectioncompounddocument
- name: GetCustomMetricResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getcustommetricresponsecompounddocument
- name: GetDataSourceResponse
  property_count: 2
  slug: klaviyo-getdatasourceresponse
- name: GetDataSourceResponseCollection
  property_count: 2
  slug: klaviyo-getdatasourceresponsecollection
- name: GetEncodedFormResponse
  property_count: 2
  slug: klaviyo-getencodedformresponse
- name: GetEventMetricRelationshipResponse
  property_count: 2
  slug: klaviyo-geteventmetricrelationshipresponse
- name: GetEventProfileRelationshipResponse
  property_count: 2
  slug: klaviyo-geteventprofilerelationshipresponse
- name: GetEventResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-geteventresponsecollectioncompounddocument
- name: GetEventResponseCompoundDocument
  property_count: 3
  slug: klaviyo-geteventresponsecompounddocument
- name: GetFlowActionEncodedResponse
  property_count: 2
  slug: klaviyo-getflowactionencodedresponse
- name: GetFlowActionEncodedResponseCollection
  property_count: 2
  slug: klaviyo-getflowactionencodedresponsecollection
- name: GetFlowActionEncodedResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getflowactionencodedresponsecompounddocument
- name: GetFlowActionFlowMessageRelationshipResponseCollection
  property_count: 2
  slug: klaviyo-getflowactionflowmessagerelationshipresponsecollection
- name: GetFlowActionFlowRelationshipResponse
  property_count: 2
  slug: klaviyo-getflowactionflowrelationshipresponse
- name: GetFlowFlowActionRelationshipListResponseCollection
  property_count: 2
  slug: klaviyo-getflowflowactionrelationshiplistresponsecollection
- name: GetFlowMessageActionRelationshipResponse
  property_count: 2
  slug: klaviyo-getflowmessageactionrelationshipresponse
- name: GetFlowMessageEncodedResponseCollection
  property_count: 2
  slug: klaviyo-getflowmessageencodedresponsecollection
- name: GetFlowMessageEncodedResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getflowmessageencodedresponsecompounddocument
- name: GetFlowMessageTemplateRelationshipResponse
  property_count: 2
  slug: klaviyo-getflowmessagetemplaterelationshipresponse
- name: GetFlowResponse
  property_count: 2
  slug: klaviyo-getflowresponse
- name: GetFlowResponseCollection
  property_count: 2
  slug: klaviyo-getflowresponsecollection
- name: GetFlowResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getflowresponsecollectioncompounddocument
- name: GetFlowTagsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getflowtagsrelationshipsresponsecollection
- name: GetFlowV2ResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getflowv2responsecompounddocument
- name: GetFormResponse
  property_count: 2
  slug: klaviyo-getformresponse
- name: GetFormResponseCollection
  property_count: 2
  slug: klaviyo-getformresponsecollection
- name: GetFormVersionFormRelationshipResponse
  property_count: 2
  slug: klaviyo-getformversionformrelationshipresponse
- name: GetFormVersionResponse
  property_count: 2
  slug: klaviyo-getformversionresponse
- name: GetFormVersionResponseCollection
  property_count: 2
  slug: klaviyo-getformversionresponsecollection
- name: GetFormVersionsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getformversionsrelationshipsresponsecollection
- name: GetGeofenceResponseCollection
  property_count: 2
  slug: klaviyo-getgeofenceresponsecollection
- name: GetImageResponse
  property_count: 2
  slug: klaviyo-getimageresponse
- name: GetImageResponseCollection
  property_count: 2
  slug: klaviyo-getimageresponsecollection
- name: GetImportErrorResponseCollection
  property_count: 2
  slug: klaviyo-getimporterrorresponsecollection
- name: GetListFlowTriggersRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getlistflowtriggersrelationshipsresponsecollection
- name: GetListListResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getlistlistresponsecollectioncompounddocument
- name: GetListMemberResponseCollection
  property_count: 2
  slug: klaviyo-getlistmemberresponsecollection
- name: GetListProfilesRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getlistprofilesrelationshipsresponsecollection
- name: GetListResponseCollection
  property_count: 2
  slug: klaviyo-getlistresponsecollection
- name: GetListRetrieveResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getlistretrieveresponsecompounddocument
- name: GetListTagsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getlisttagsrelationshipsresponsecollection
- name: GetMappedMetricCustomMetricRelationshipResponse
  property_count: 2
  slug: klaviyo-getmappedmetriccustommetricrelationshipresponse
- name: GetMappedMetricMetricRelationshipResponse
  property_count: 2
  slug: klaviyo-getmappedmetricmetricrelationshipresponse
- name: GetMappedMetricResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getmappedmetricresponsecollectioncompounddocument
- name: GetMappedMetricResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getmappedmetricresponsecompounddocument
- name: GetMetricFlowTriggersRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getmetricflowtriggersrelationshipsresponsecollection
- name: GetMetricPropertiesRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getmetricpropertiesrelationshipsresponsecollection
- name: GetMetricPropertyMetricRelationshipResponse
  property_count: 2
  slug: klaviyo-getmetricpropertymetricrelationshipresponse
- name: GetMetricPropertyResponseCollection
  property_count: 2
  slug: klaviyo-getmetricpropertyresponsecollection
- name: GetMetricPropertyResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getmetricpropertyresponsecompounddocument
- name: GetMetricResponse
  property_count: 2
  slug: klaviyo-getmetricresponse
- name: GetMetricResponseCollection
  property_count: 2
  slug: klaviyo-getmetricresponsecollection
- name: GetMetricResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getmetricresponsecollectioncompounddocument
- name: GetMetricResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getmetricresponsecompounddocument
- name: GetProfileBulkImportJobListsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getprofilebulkimportjoblistsrelationshipsresponsecollection
- name: GetProfileBulkImportJobProfilesRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getprofilebulkimportjobprofilesrelationshipsresponsecollecti
- name: GetProfileConversationRelationshipResponse
  property_count: 2
  slug: klaviyo-getprofileconversationrelationshipresponse
- name: GetProfileImportJobResponseCollectionCompoundDocument
  property_count: 2
  slug: klaviyo-getprofileimportjobresponsecollectioncompounddocument
- name: GetProfileImportJobResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getprofileimportjobresponsecompounddocument
- name: GetProfileListsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getprofilelistsrelationshipsresponsecollection
- name: GetProfilePushTokensRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getprofilepushtokensrelationshipsresponsecollection
- name: GetProfileResponse
  property_count: 2
  slug: klaviyo-getprofileresponse
- name: GetProfileResponseCollection
  property_count: 2
  slug: klaviyo-getprofileresponsecollection
- name: GetProfileResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getprofileresponsecollectioncompounddocument
- name: GetProfileResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getprofileresponsecompounddocument
- name: GetProfileSegmentsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getprofilesegmentsrelationshipsresponsecollection
- name: GetPushTokenProfileRelationshipResponse
  property_count: 2
  slug: klaviyo-getpushtokenprofilerelationshipresponse
- name: GetPushTokenResponseCollection
  property_count: 2
  slug: klaviyo-getpushtokenresponsecollection
- name: GetPushTokenResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getpushtokenresponsecollectioncompounddocument
- name: GetPushTokenResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getpushtokenresponsecompounddocument
- name: GetReviewResponseDTOCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getreviewresponsedtocollectioncompounddocument
- name: GetReviewResponseDTOCompoundDocument
  property_count: 3
  slug: klaviyo-getreviewresponsedtocompounddocument
- name: GetReviewValuesReportResponseCollection
  property_count: 2
  slug: klaviyo-getreviewvaluesreportresponsecollection
- name: GetSegmentFlowTriggersRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getsegmentflowtriggersrelationshipsresponsecollection
- name: GetSegmentListResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getsegmentlistresponsecollectioncompounddocument
- name: GetSegmentMemberResponseCollection
  property_count: 2
  slug: klaviyo-getsegmentmemberresponsecollection
- name: GetSegmentProfilesRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getsegmentprofilesrelationshipsresponsecollection
- name: GetSegmentResponseCollection
  property_count: 2
  slug: klaviyo-getsegmentresponsecollection
- name: GetSegmentRetrieveResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getsegmentretrieveresponsecompounddocument
- name: GetSegmentTagsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-getsegmenttagsrelationshipsresponsecollection
- name: GetTagCampaignRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-gettagcampaignrelationshipsresponsecollection
- name: GetTagFlowRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-gettagflowrelationshipsresponsecollection
- name: GetTagGroupRelationshipResponse
  property_count: 2
  slug: klaviyo-gettaggrouprelationshipresponse
- name: GetTagGroupResponse
  property_count: 2
  slug: klaviyo-gettaggroupresponse
- name: GetTagGroupResponseCollection
  property_count: 2
  slug: klaviyo-gettaggroupresponsecollection
- name: GetTagGroupTagsRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-gettaggrouptagsrelationshipsresponsecollection
- name: GetTagListRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-gettaglistrelationshipsresponsecollection
- name: GetTagResponseCollection
  property_count: 2
  slug: klaviyo-gettagresponsecollection
- name: GetTagResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-gettagresponsecollectioncompounddocument
- name: GetTagResponseCompoundDocument
  property_count: 3
  slug: klaviyo-gettagresponsecompounddocument
- name: GetTagSegmentRelationshipsResponseCollection
  property_count: 2
  slug: klaviyo-gettagsegmentrelationshipsresponsecollection
- name: GetTemplateDndResponse
  property_count: 2
  slug: klaviyo-gettemplatedndresponse
- name: GetTemplateDndResponseCollection
  property_count: 2
  slug: klaviyo-gettemplatedndresponsecollection
- name: GetTemplateResponse
  property_count: 2
  slug: klaviyo-gettemplateresponse
- name: GetTrackingSettingResponse
  property_count: 2
  slug: klaviyo-gettrackingsettingresponse
- name: GetTrackingSettingResponseCollection
  property_count: 2
  slug: klaviyo-gettrackingsettingresponsecollection
- name: GetUniversalContentResponse
  property_count: 2
  slug: klaviyo-getuniversalcontentresponse
- name: GetUniversalContentResponseCollection
  property_count: 2
  slug: klaviyo-getuniversalcontentresponsecollection
- name: GetWebFeedResponse
  property_count: 2
  slug: klaviyo-getwebfeedresponse
- name: GetWebFeedResponseCollection
  property_count: 2
  slug: klaviyo-getwebfeedresponsecollection
- name: GetWebhookResponseCollectionCompoundDocument
  property_count: 3
  slug: klaviyo-getwebhookresponsecollectioncompounddocument
- name: GetWebhookResponseCompoundDocument
  property_count: 3
  slug: klaviyo-getwebhookresponsecompounddocument
- name: GetWebhookTopicResponse
  property_count: 2
  slug: klaviyo-getwebhooktopicresponse
- name: GetWebhookTopicResponseCollection
  property_count: 2
  slug: klaviyo-getwebhooktopicresponsecollection
- name: GoToInbox
  property_count: 4
  slug: klaviyo-gotoinbox
- name: GreaterThanPositiveNumericFilter
  property_count: 3
  slug: klaviyo-greaterthanpositivenumericfilter
- name: GroupingCompany
  property_count: 1
  slug: klaviyo-groupingcompany
- name: GroupingProduct
  property_count: 1
  slug: klaviyo-groupingproduct
- name: HasEmailMarketing
  property_count: 2
  slug: klaviyo-hasemailmarketing
- name: HasEmailMarketingConsent
  property_count: 3
  slug: klaviyo-hasemailmarketingconsent
- name: HasEmailMarketingNeverSubscribed
  property_count: 2
  slug: klaviyo-hasemailmarketingneversubscribed
- name: HasEmailMarketingSubscribed
  property_count: 2
  slug: klaviyo-hasemailmarketingsubscribed
- name: HasPushMarketing
  property_count: 2
  slug: klaviyo-haspushmarketing
- name: HasPushMarketingConsent
  property_count: 3
  slug: klaviyo-haspushmarketingconsent
- name: HasSMSMarketingConsent
  property_count: 3
  slug: klaviyo-hassmsmarketingconsent
- name: HasSMSMarketingSubscribed
  property_count: 2
  slug: klaviyo-hassmsmarketingsubscribed
- name: HeaderBlockData
  property_count: 2
  slug: klaviyo-headerblockdata
- name: HeaderBlockStyles
  property_count: 30
  slug: klaviyo-headerblockstyles
- name: HeaderBlockV0
  property_count: 3
  slug: klaviyo-headerblockv0
- name: HeaderBlockV1
  property_count: 7
  slug: klaviyo-headerblockv1
- name: HeaderImageSubBlock
  property_count: 11
  slug: klaviyo-headerimagesubblock
- name: HeaderLinkSubBlock
  property_count: 7
  slug: klaviyo-headerlinksubblock
- name: HeaderLogoSubBlock
  property_count: 10
  slug: klaviyo-headerlogosubblock
- name: Heading1Style
  property_count: 3
  slug: klaviyo-heading1style
- name: Heading2Style
  property_count: 3
  slug: klaviyo-heading2style
- name: Heading3Style
  property_count: 3
  slug: klaviyo-heading3style
- name: Heading4Style
  property_count: 3
  slug: klaviyo-heading4style
- name: HeadingStyleStyles
  property_count: 12
  slug: klaviyo-headingstylestyles
- name: HorizontalRuleBlockData
  property_count: 2
  slug: klaviyo-horizontalruleblockdata
- name: HorizontalRuleBlockStyles
  property_count: 9
  slug: klaviyo-horizontalruleblockstyles
- name: HorizontalRuleBlockV0
  property_count: 3
  slug: klaviyo-horizontalruleblockv0
- name: HorizontalRuleBlockV1
  property_count: 6
  slug: klaviyo-horizontalruleblockv1
- name: HTMLBlockDataV0
  property_count: 2
  slug: klaviyo-htmlblockdatav0
- name: HTMLBlockDataV1
  property_count: 2
  slug: klaviyo-htmlblockdatav1
- name: HTMLBlockV0
  property_count: 3
  slug: klaviyo-htmlblockv0
- name: HTMLBlockV1
  property_count: 6
  slug: klaviyo-htmlblockv1
- name: HTMLText
  property_count: 4
  slug: klaviyo-htmltext
- name: HTMLTextProperties
  property_count: 3
  slug: klaviyo-htmltextproperties
- name: HTMLTextStyles
  property_count: 2
  slug: klaviyo-htmltextstyles
- name: IdentifiedProfiles
  property_count: 3
  slug: klaviyo-identifiedprofiles
- name: Image
  property_count: 5
  slug: klaviyo-image
- name: ImageAssetProperties
  property_count: 5
  slug: klaviyo-imageassetproperties
- name: ImageBlockCroppingProperties
  property_count: 7
  slug: klaviyo-imageblockcroppingproperties
- name: ImageBlockData
  property_count: 3
  slug: klaviyo-imageblockdata
- name: ImageBlockStyles
  property_count: 19
  slug: klaviyo-imageblockstyles
- name: ImageBlockV0
  property_count: 3
  slug: klaviyo-imageblockv0
- name: ImageBlockV1
  property_count: 6
  slug: klaviyo-imageblockv1
- name: ImageCreateQuery
  property_count: 1
  slug: klaviyo-imagecreatequery
- name: ImageCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-imagecreatequeryresourceobject
- name: ImageDropShadowStyles
  property_count: 5
  slug: klaviyo-imagedropshadowstyles
- name: ImageEnum
  property_count: 0
  slug: klaviyo-imageenum
- name: ImagePartialUpdateQuery
  property_count: 1
  slug: klaviyo-imagepartialupdatequery
- name: ImagePartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-imagepartialupdatequeryresourceobject
- name: ImageProperties
  property_count: 4
  slug: klaviyo-imageproperties
- name: ImageResponseObjectResource
  property_count: 4
  slug: klaviyo-imageresponseobjectresource
- name: ImageStyles
  property_count: 5
  slug: klaviyo-imagestyles
- name: ImageUploadQuery
  property_count: 3
  slug: klaviyo-imageuploadquery
- name: ImmediateSendStrategy
  property_count: 1
  slug: klaviyo-immediatesendstrategy
- name: ImplicitlyOrExplicitlyReachable
  property_count: 1
  slug: klaviyo-implicitlyorexplicitlyreachable
- name: ImplicitlyOrExplicitlyUnreachable
  property_count: 1
  slug: klaviyo-implicitlyorexplicitlyunreachable
- name: ImplicitlyReachable
  property_count: 1
  slug: klaviyo-implicitlyreachable
- name: ImplicitlyUnreachable
  property_count: 1
  slug: klaviyo-implicitlyunreachable
- name: ImportErrorEnum
  property_count: 0
  slug: klaviyo-importerrorenum
- name: ImportErrorResponseObjectResource
  property_count: 3
  slug: klaviyo-importerrorresponseobjectresource
- name: InboundMessageMethodFilter
  property_count: 2
  slug: klaviyo-inboundmessagemethodfilter
- name: Increment
  property_count: 1
  slug: klaviyo-increment
- name: InputStyles
  property_count: 10
  slug: klaviyo-inputstyles
- name: InStringArrayFilter
  property_count: 3
  slug: klaviyo-instringarrayfilter
- name: IntegerFilter
  property_count: 3
  slug: klaviyo-integerfilter
- name: InternalScheduledReportBuilderReportData
  property_count: 2
  slug: klaviyo-internalscheduledreportbuilderreportdata
- name: InternalScheduledReportData
  property_count: 2
  slug: klaviyo-internalscheduledreportdata
- name: InternalServiceAction
  property_count: 5
  slug: klaviyo-internalserviceaction
- name: InternalServiceActionData
  property_count: 2
  slug: klaviyo-internalserviceactiondata
- name: InternalTrackEventData
  property_count: 4
  slug: klaviyo-internaltrackeventdata
- name: InternalUnknownServiceData
  property_count: 1
  slug: klaviyo-internalunknownservicedata
- name: InTheLastBaseRelativeDateFilter
  property_count: 4
  slug: klaviyo-inthelastbaserelativedatefilter
- name: InvalidEmailDateFilter
  property_count: 2
  slug: klaviyo-invalidemaildatefilter
- name: IsSetExistenceFilter
  property_count: 2
  slug: klaviyo-issetexistencefilter
- name: LessThanPositiveNumericFilter
  property_count: 3
  slug: klaviyo-lessthanpositivenumericfilter
- name: Link
  property_count: 1
  slug: klaviyo-link
- name: LinkStyle
  property_count: 3
  slug: klaviyo-linkstyle
- name: LinkStyles
  property_count: 2
  slug: klaviyo-linkstyles
- name: LinkStyleStyles
  property_count: 4
  slug: klaviyo-linkstylestyles
- name: ListContainsOperatorListContainsFilter
  property_count: 3
  slug: klaviyo-listcontainsoperatorlistcontainsfilter
- name: ListCreateQuery
  property_count: 1
  slug: klaviyo-listcreatequery
- name: ListCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-listcreatequeryresourceobject
- name: ListEnum
  property_count: 0
  slug: klaviyo-listenum
- name: ListLengthFilter
  property_count: 3
  slug: klaviyo-listlengthfilter
- name: ListListResponseObjectResource
  property_count: 5
  slug: klaviyo-listlistresponseobjectresource
- name: ListMemberResponseObjectResource
  property_count: 5
  slug: klaviyo-listmemberresponseobjectresource
- name: ListMembersAddQuery
  property_count: 1
  slug: klaviyo-listmembersaddquery
- name: ListMembersDeleteQuery
  property_count: 1
  slug: klaviyo-listmembersdeletequery
- name: ListPartialUpdateQuery
  property_count: 1
  slug: klaviyo-listpartialupdatequery
- name: ListPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-listpartialupdatequeryresourceobject
- name: ListRegexOperatorListContainsFilter
  property_count: 3
  slug: klaviyo-listregexoperatorlistcontainsfilter
- name: ListResponseObjectResource
  property_count: 5
  slug: klaviyo-listresponseobjectresource
- name: ListRetrieveResponseObjectResource
  property_count: 5
  slug: klaviyo-listretrieveresponseobjectresource
- name: ListsAndSegments
  property_count: 3
  slug: klaviyo-listsandsegments
- name: ListsAndSegmentsProperties
  property_count: 2
  slug: klaviyo-listsandsegmentsproperties
- name: ListSetFilter
  property_count: 3
  slug: klaviyo-listsetfilter
- name: ListSubstringFilter
  property_count: 3
  slug: klaviyo-listsubstringfilter
- name: ListTrigger
  property_count: 2
  slug: klaviyo-listtrigger
- name: ListUpdateAction
  property_count: 5
  slug: klaviyo-listupdateaction
- name: ListUpdateActionData
  property_count: 4
  slug: klaviyo-listupdateactiondata
- name: LocalStaticSend
  property_count: 2
  slug: klaviyo-localstaticsend
- name: Location
  property_count: 3
  slug: klaviyo-location
- name: LocationProperties
  property_count: 2
  slug: klaviyo-locationproperties
- name: LowInventoryCondition
  property_count: 4
  slug: klaviyo-lowinventorycondition
- name: LowInventoryConditionConditionGroup
  property_count: 1
  slug: klaviyo-lowinventoryconditionconditiongroup
- name: LowInventoryConditionFilter
  property_count: 1
  slug: klaviyo-lowinventoryconditionfilter
- name: LowInventoryTrigger
  property_count: 6
  slug: klaviyo-lowinventorytrigger
- name: MailboxProviderMethodFilter
  property_count: 2
  slug: klaviyo-mailboxprovidermethodfilter
- name: ManualAddManualMethodFilter
  property_count: 3
  slug: klaviyo-manualaddmanualmethodfilter
- name: ManualImportManualMethodFilter
  property_count: 3
  slug: klaviyo-manualimportmanualmethodfilter
- name: ManualImportMethodFilter
  property_count: 2
  slug: klaviyo-manualimportmethodfilter
- name: ManualRemoveMethodFilter
  property_count: 2
  slug: klaviyo-manualremovemethodfilter
- name: ManualSuppressionDateFilter
  property_count: 2
  slug: klaviyo-manualsuppressiondatefilter
- name: MappedMetricEnum
  property_count: 0
  slug: klaviyo-mappedmetricenum
- name: MappedMetricPartialUpdateQuery
  property_count: 1
  slug: klaviyo-mappedmetricpartialupdatequery
- name: MappedMetricPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-mappedmetricpartialupdatequeryresourceobject
- name: MappedMetricResponseObjectResource
  property_count: 5
  slug: klaviyo-mappedmetricresponseobjectresource
- name: Margin
  property_count: 4
  slug: klaviyo-margin
- name: MessageBlockedMethodFilter
  property_count: 2
  slug: klaviyo-messageblockedmethodfilter
- name: MethodFilter
  property_count: 2
  slug: klaviyo-methodfilter
- name: MetricAggregateEnum
  property_count: 0
  slug: klaviyo-metricaggregateenum
- name: MetricAggregateQuery
  property_count: 1
  slug: klaviyo-metricaggregatequery
- name: MetricAggregateQueryResourceObject
  property_count: 2
  slug: klaviyo-metricaggregatequeryresourceobject
- name: MetricAggregateRowDTO
  property_count: 2
  slug: klaviyo-metricaggregaterowdto
- name: MetricCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-metriccreatequeryresourceobject
- name: MetricEnum
  property_count: 0
  slug: klaviyo-metricenum
- name: MetricPropertyCondition
  property_count: 4
  slug: klaviyo-metricpropertycondition
- name: MetricPropertyConditionConditionGroup
  property_count: 1
  slug: klaviyo-metricpropertyconditionconditiongroup
- name: MetricPropertyConditionFilter
  property_count: 1
  slug: klaviyo-metricpropertyconditionfilter
- name: MetricPropertyEnum
  property_count: 0
  slug: klaviyo-metricpropertyenum
- name: MetricPropertyResponseObjectResource
  property_count: 5
  slug: klaviyo-metricpropertyresponseobjectresource
- name: MetricResponseObjectResource
  property_count: 5
  slug: klaviyo-metricresponseobjectresource
- name: MetricTrigger
  property_count: 3
  slug: klaviyo-metrictrigger
- name: MobileOverlay
  property_count: 2
  slug: klaviyo-mobileoverlay
- name: MobilePushBadge
  property_count: 2
  slug: klaviyo-mobilepushbadge
- name: MobilePushContent
  property_count: 4
  slug: klaviyo-mobilepushcontent
- name: MobilePushContentCreate
  property_count: 4
  slug: klaviyo-mobilepushcontentcreate
- name: MobilePushContentUpdate
  property_count: 4
  slug: klaviyo-mobilepushcontentupdate
- name: MobilePushMessageSilentDefinition
  property_count: 3
  slug: klaviyo-mobilepushmessagesilentdefinition
- name: MobilePushMessageSilentDefinitionCreate
  property_count: 3
  slug: klaviyo-mobilepushmessagesilentdefinitioncreate
- name: MobilePushMessageSilentDefinitionUpdate
  property_count: 3
  slug: klaviyo-mobilepushmessagesilentdefinitionupdate
- name: MobilePushMessageStandardDefinition
  property_count: 5
  slug: klaviyo-mobilepushmessagestandarddefinition
- name: MobilePushMessageStandardDefinitionCreate
  property_count: 5
  slug: klaviyo-mobilepushmessagestandarddefinitioncreate
- name: MobilePushMessageStandardDefinitionUpdate
  property_count: 5
  slug: klaviyo-mobilepushmessagestandarddefinitionupdate
- name: MobilePushNoBadge
  property_count: 1
  slug: klaviyo-mobilepushnobadge
- name: MobilePushOptions
  property_count: 3
  slug: klaviyo-mobilepushoptions
- name: MobileStyle
  property_count: 4
  slug: klaviyo-mobilestyle
- name: MobileStyleProperties
  property_count: 1
  slug: klaviyo-mobilestyleproperties
- name: MobileStyleStyles
  property_count: 7
  slug: klaviyo-mobilestylestyles
- name: MultiBranchSplitAction
  property_count: 5
  slug: klaviyo-multibranchsplitaction
- name: MultiBranchSplitActionData
  property_count: 2
  slug: klaviyo-multibranchsplitactiondata
- name: MultiBranchSplitBranch
  property_count: 6
  slug: klaviyo-multibranchsplitbranch
- name: NextStep
  property_count: 4
  slug: klaviyo-nextstep
- name: NextStepProperties
  property_count: 1
  slug: klaviyo-nextstepproperties
- name: NoEmailMarketing
  property_count: 2
  slug: klaviyo-noemailmarketing
- name: NoEmailMarketingConsent
  property_count: 3
  slug: klaviyo-noemailmarketingconsent
- name: NoEmailMarketingNeverSubscribed
  property_count: 2
  slug: klaviyo-noemailmarketingneversubscribed
- name: NoEmailMarketingSubscribed
  property_count: 2
  slug: klaviyo-noemailmarketingsubscribed
- name: NoEmailMarketingUnsubscribed
  property_count: 2
  slug: klaviyo-noemailmarketingunsubscribed
- name: NonLocalStaticSend
  property_count: 1
  slug: klaviyo-nonlocalstaticsend
- name: NoPushMarketing
  property_count: 1
  slug: klaviyo-nopushmarketing
- name: NoPushMarketingConsent
  property_count: 3
  slug: klaviyo-nopushmarketingconsent
- name: NoSMSMarketing
  property_count: 1
  slug: klaviyo-nosmsmarketing
- name: NoSMSMarketingConsent
  property_count: 3
  slug: klaviyo-nosmsmarketingconsent
- name: NoSMSMarketingNeverSubscribed
  property_count: 1
  slug: klaviyo-nosmsmarketingneversubscribed
- name: NoSMSMarketingUnsubscribed
  property_count: 2
  slug: klaviyo-nosmsmarketingunsubscribed
- name: NumericOperatorNumericFilter
  property_count: 3
  slug: klaviyo-numericoperatornumericfilter
- name: NumericRangeFilter
  property_count: 4
  slug: klaviyo-numericrangefilter
- name: ObjectLinks
  property_count: 1
  slug: klaviyo-objectlinks
- name: OneClickUnsubscribeMethodFilter
  property_count: 2
  slug: klaviyo-oneclickunsubscribemethodfilter
- name: OnlyRelatedLinks
  property_count: 1
  slug: klaviyo-onlyrelatedlinks
- name: OnsiteProfileCreateQuery
  property_count: 1
  slug: klaviyo-onsiteprofilecreatequery
- name: OnsiteProfileCreateQueryResourceObject
  property_count: 4
  slug: klaviyo-onsiteprofilecreatequeryresourceobject
- name: OnsiteProfileMeta
  property_count: 2
  slug: klaviyo-onsiteprofilemeta
- name: OnsiteSubscriptionCreateQuery
  property_count: 1
  slug: klaviyo-onsitesubscriptioncreatequery
- name: OnsiteSubscriptionCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-onsitesubscriptioncreatequeryresourceobject
- name: OpenForm
  property_count: 4
  slug: klaviyo-openform
- name: OpenFormProperties
  property_count: 2
  slug: klaviyo-openformproperties
- name: OptInCode
  property_count: 4
  slug: klaviyo-optincode
- name: OptInCodeProperties
  property_count: 8
  slug: klaviyo-optincodeproperties
- name: OptInCodeStyles
  property_count: 2
  slug: klaviyo-optincodestyles
- name: OrderEnum
  property_count: 0
  slug: klaviyo-orderenum
- name: Padding
  property_count: 4
  slug: klaviyo-padding
- name: PageVisits
  property_count: 3
  slug: klaviyo-pagevisits
- name: PageVisitsProperties
  property_count: 1
  slug: klaviyo-pagevisitsproperties
- name: PatchCampaignMessageResponse
  property_count: 2
  slug: klaviyo-patchcampaignmessageresponse
- name: PatchCampaignResponse
  property_count: 2
  slug: klaviyo-patchcampaignresponse
- name: PatchCatalogCategoryResponse
  property_count: 2
  slug: klaviyo-patchcatalogcategoryresponse
- name: PatchCatalogItemResponse
  property_count: 2
  slug: klaviyo-patchcatalogitemresponse
- name: PatchCatalogVariantResponse
  property_count: 2
  slug: klaviyo-patchcatalogvariantresponse
- name: PatchCouponCodeResponse
  property_count: 2
  slug: klaviyo-patchcouponcoderesponse
- name: PatchCouponResponse
  property_count: 2
  slug: klaviyo-patchcouponresponse
- name: PatchCustomMetricResponse
  property_count: 2
  slug: klaviyo-patchcustommetricresponse
- name: PatchFlowActionEncodedResponse
  property_count: 2
  slug: klaviyo-patchflowactionencodedresponse
- name: PatchFlowResponse
  property_count: 2
  slug: klaviyo-patchflowresponse
- name: PatchIdentifiers
  property_count: 2
  slug: klaviyo-patchidentifiers
- name: PatchImageResponse
  property_count: 2
  slug: klaviyo-patchimageresponse
- name: PatchListPartialUpdateResponse
  property_count: 2
  slug: klaviyo-patchlistpartialupdateresponse
- name: PatchMappedMetricResponse
  property_count: 2
  slug: klaviyo-patchmappedmetricresponse
- name: PatchProfileResponse
  property_count: 2
  slug: klaviyo-patchprofileresponse
- name: PatchReviewResponseDTO
  property_count: 2
  slug: klaviyo-patchreviewresponsedto
- name: PatchSegmentPartialUpdateResponse
  property_count: 2
  slug: klaviyo-patchsegmentpartialupdateresponse
- name: PatchTemplateDndResponse
  property_count: 2
  slug: klaviyo-patchtemplatedndresponse
- name: PatchTrackingSettingResponse
  property_count: 2
  slug: klaviyo-patchtrackingsettingresponse
- name: PatchUniversalContentResponse
  property_count: 2
  slug: klaviyo-patchuniversalcontentresponse
- name: PatchWebFeedResponse
  property_count: 2
  slug: klaviyo-patchwebfeedresponse
- name: PatchWebhookResponse
  property_count: 2
  slug: klaviyo-patchwebhookresponse
- name: PhoneNumber
  property_count: 4
  slug: klaviyo-phonenumber
- name: PhoneNumberConsentChannelSettings
  property_count: 1
  slug: klaviyo-phonenumberconsentchannelsettings
- name: PhoneNumberProperties
  property_count: 10
  slug: klaviyo-phonenumberproperties
- name: PhoneNumberStyles
  property_count: 2
  slug: klaviyo-phonenumberstyles
- name: PostBulkProfileSuppressionsCreateJobResponse
  property_count: 2
  slug: klaviyo-postbulkprofilesuppressionscreatejobresponse
- name: PostBulkProfileSuppressionsRemoveJobResponse
  property_count: 2
  slug: klaviyo-postbulkprofilesuppressionsremovejobresponse
- name: PostCampaignMessageResponse
  property_count: 2
  slug: klaviyo-postcampaignmessageresponse
- name: PostCampaignRecipientEstimationJobResponse
  property_count: 2
  slug: klaviyo-postcampaignrecipientestimationjobresponse
- name: PostCampaignResponse
  property_count: 2
  slug: klaviyo-postcampaignresponse
- name: PostCampaignSendJobResponse
  property_count: 2
  slug: klaviyo-postcampaignsendjobresponse
- name: PostCampaignValuesResponseDTO
  property_count: 2
  slug: klaviyo-postcampaignvaluesresponsedto
- name: PostCatalogCategoryCreateJobResponse
  property_count: 2
  slug: klaviyo-postcatalogcategorycreatejobresponse
- name: PostCatalogCategoryDeleteJobResponse
  property_count: 2
  slug: klaviyo-postcatalogcategorydeletejobresponse
- name: PostCatalogCategoryResponse
  property_count: 2
  slug: klaviyo-postcatalogcategoryresponse
- name: PostCatalogCategoryUpdateJobResponse
  property_count: 2
  slug: klaviyo-postcatalogcategoryupdatejobresponse
- name: PostCatalogItemCreateJobResponse
  property_count: 2
  slug: klaviyo-postcatalogitemcreatejobresponse
- name: PostCatalogItemDeleteJobResponse
  property_count: 2
  slug: klaviyo-postcatalogitemdeletejobresponse
- name: PostCatalogItemResponse
  property_count: 2
  slug: klaviyo-postcatalogitemresponse
- name: PostCatalogItemUpdateJobResponse
  property_count: 2
  slug: klaviyo-postcatalogitemupdatejobresponse
- name: PostCatalogVariantCreateJobResponse
  property_count: 2
  slug: klaviyo-postcatalogvariantcreatejobresponse
- name: PostCatalogVariantDeleteJobResponse
  property_count: 2
  slug: klaviyo-postcatalogvariantdeletejobresponse
- name: PostCatalogVariantResponse
  property_count: 2
  slug: klaviyo-postcatalogvariantresponse
- name: PostCatalogVariantUpdateJobResponse
  property_count: 2
  slug: klaviyo-postcatalogvariantupdatejobresponse
- name: PostCouponCodeCreateJobResponse
  property_count: 2
  slug: klaviyo-postcouponcodecreatejobresponse
- name: PostCouponCodeResponse
  property_count: 2
  slug: klaviyo-postcouponcoderesponse
- name: PostCouponResponse
  property_count: 2
  slug: klaviyo-postcouponresponse
- name: PostCustomMetricResponse
  property_count: 2
  slug: klaviyo-postcustommetricresponse
- name: PostDataSourceResponse
  property_count: 2
  slug: klaviyo-postdatasourceresponse
- name: PostEncodedFormResponse
  property_count: 2
  slug: klaviyo-postencodedformresponse
- name: PostFlowSeriesResponseDTO
  property_count: 2
  slug: klaviyo-postflowseriesresponsedto
- name: PostFlowV2Response
  property_count: 2
  slug: klaviyo-postflowv2response
- name: PostFlowValuesResponseDTO
  property_count: 2
  slug: klaviyo-postflowvaluesresponsedto
- name: PostFormSeriesResponseDTO
  property_count: 2
  slug: klaviyo-postformseriesresponsedto
- name: PostFormValuesResponseDTO
  property_count: 2
  slug: klaviyo-postformvaluesresponsedto
- name: PostImageResponse
  property_count: 2
  slug: klaviyo-postimageresponse
- name: PostListCreateResponse
  property_count: 2
  slug: klaviyo-postlistcreateresponse
- name: PostMetricAggregateResponse
  property_count: 2
  slug: klaviyo-postmetricaggregateresponse
- name: PostProfileImportJobResponse
  property_count: 2
  slug: klaviyo-postprofileimportjobresponse
- name: PostProfileMergeResponse
  property_count: 2
  slug: klaviyo-postprofilemergeresponse
- name: PostProfileResponse
  property_count: 2
  slug: klaviyo-postprofileresponse
- name: PostSegmentCreateResponse
  property_count: 2
  slug: klaviyo-postsegmentcreateresponse
- name: PostSegmentSeriesResponseDTO
  property_count: 2
  slug: klaviyo-postsegmentseriesresponsedto
- name: PostSegmentValuesResponseDTO
  property_count: 2
  slug: klaviyo-postsegmentvaluesresponsedto
- name: PostTagGroupResponse
  property_count: 2
  slug: klaviyo-posttaggroupresponse
- name: PostTagResponse
  property_count: 2
  slug: klaviyo-posttagresponse
- name: PostTemplateDndResponse
  property_count: 2
  slug: klaviyo-posttemplatedndresponse
- name: PostTemplateResponse
  property_count: 2
  slug: klaviyo-posttemplateresponse
- name: PostUniversalContentResponse
  property_count: 2
  slug: klaviyo-postuniversalcontentresponse
- name: PostWebFeedResponse
  property_count: 2
  slug: klaviyo-postwebfeedresponse
- name: PostWebhookResponse
  property_count: 2
  slug: klaviyo-postwebhookresponse
- name: PredictiveAnalytics
  property_count: 10
  slug: klaviyo-predictiveanalytics
- name: PreferencePageFilter
  property_count: 3
  slug: klaviyo-preferencepagefilter
- name: PreferencePageMethodFilter
  property_count: 2
  slug: klaviyo-preferencepagemethodfilter
- name: PreviouslySubmitted
  property_count: 3
  slug: klaviyo-previouslysubmitted
- name: PriceDropCondition
  property_count: 4
  slug: klaviyo-pricedropcondition
- name: PriceDropConditionConditionGroup
  property_count: 1
  slug: klaviyo-pricedropconditionconditiongroup
- name: PriceDropConditionFilter
  property_count: 1
  slug: klaviyo-pricedropconditionfilter
- name: PriceDropTrigger
  property_count: 7
  slug: klaviyo-pricedroptrigger
- name: ProductBlockData
  property_count: 3
  slug: klaviyo-productblockdata
- name: ProductBlockStyles
  property_count: 78
  slug: klaviyo-productblockstyles
- name: ProductBlockV0
  property_count: 3
  slug: klaviyo-productblockv0
- name: ProductBlockV1
  property_count: 7
  slug: klaviyo-productblockv1
- name: ProductSubBlock
  property_count: 15
  slug: klaviyo-productsubblock
- name: ProfileBulkImportJobEnum
  property_count: 0
  slug: klaviyo-profilebulkimportjobenum
- name: ProfileCreateQuery
  property_count: 1
  slug: klaviyo-profilecreatequery
- name: ProfileCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-profilecreatequeryresourceobject
- name: ProfileEnum
  property_count: 0
  slug: klaviyo-profileenum
- name: ProfileEventTracked
  property_count: 3
  slug: klaviyo-profileeventtracked
- name: ProfileEventTrackedProperties
  property_count: 1
  slug: klaviyo-profileeventtrackedproperties
- name: ProfileHasCustomObjectCondition
  property_count: 5
  slug: klaviyo-profilehascustomobjectcondition
- name: ProfileHasCustomObjectFilter
  property_count: 2
  slug: klaviyo-profilehascustomobjectfilter
- name: ProfileHasGroupMembershipCondition
  property_count: 4
  slug: klaviyo-profilehasgroupmembershipcondition
- name: ProfileHasNotReceivedEmailMessageCondition
  property_count: 2
  slug: klaviyo-profilehasnotreceivedemailmessagecondition
- name: ProfileHasNotReceivedPushMessageCondition
  property_count: 2
  slug: klaviyo-profilehasnotreceivedpushmessagecondition
- name: ProfileHasNotReceivedSmsMessageCondition
  property_count: 2
  slug: klaviyo-profilehasnotreceivedsmsmessagecondition
- name: ProfileIdentifierDTOResourceObject
  property_count: 3
  slug: klaviyo-profileidentifierdtoresourceobject
- name: ProfileImportJobCreateQuery
  property_count: 1
  slug: klaviyo-profileimportjobcreatequery
- name: ProfileImportJobCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-profileimportjobcreatequeryresourceobject
- name: ProfileImportJobResponseObjectResource
  property_count: 5
  slug: klaviyo-profileimportjobresponseobjectresource
- name: ProfileLocation
  property_count: 10
  slug: klaviyo-profilelocation
- name: ProfileMarketingConsentCondition
  property_count: 2
  slug: klaviyo-profilemarketingconsentcondition
- name: ProfileMergeEnum
  property_count: 0
  slug: klaviyo-profilemergeenum
- name: ProfileMergeQuery
  property_count: 1
  slug: klaviyo-profilemergequery
- name: ProfileMergeQueryResourceObject
  property_count: 3
  slug: klaviyo-profilemergequeryresourceobject
- name: ProfileMeta
  property_count: 2
  slug: klaviyo-profilemeta
- name: ProfileMetaPatchProperties
  property_count: 3
  slug: klaviyo-profilemetapatchproperties
- name: ProfileMetricFunnelSteps
  property_count: 3
  slug: klaviyo-profilemetricfunnelsteps
- name: ProfileMetricPropertyFilter
  property_count: 2
  slug: klaviyo-profilemetricpropertyfilter
- name: ProfileModificationMethodFilter
  property_count: 2
  slug: klaviyo-profilemodificationmethodfilter
- name: ProfileNoGroupMembershipCondition
  property_count: 3
  slug: klaviyo-profilenogroupmembershipcondition
- name: ProfileNotInFlowCondition
  property_count: 2
  slug: klaviyo-profilenotinflowcondition
- name: ProfileOperationDelete
  property_count: 2
  slug: klaviyo-profileoperationdelete
- name: ProfileOperationUpdateOrCreateBoolean
  property_count: 4
  slug: klaviyo-profileoperationupdateorcreateboolean
- name: ProfileOperationUpdateOrCreateDate
  property_count: 4
  slug: klaviyo-profileoperationupdateorcreatedate
- name: ProfileOperationUpdateOrCreateList
  property_count: 5
  slug: klaviyo-profileoperationupdateorcreatelist
- name: ProfileOperationUpdateOrCreateNumeric
  property_count: 4
  slug: klaviyo-profileoperationupdateorcreatenumeric
- name: ProfileOperationUpdateOrCreateString
  property_count: 4
  slug: klaviyo-profileoperationupdateorcreatestring
- name: ProfilePartialUpdateQuery
  property_count: 1
  slug: klaviyo-profilepartialupdatequery
- name: ProfilePartialUpdateQueryResourceObject
  property_count: 4
  slug: klaviyo-profilepartialupdatequeryresourceobject
- name: ProfilePermissionsCondition
  property_count: 3
  slug: klaviyo-profilepermissionscondition
- name: ProfilePostalCodeDistanceCondition
  property_count: 5
  slug: klaviyo-profilepostalcodedistancecondition
- name: ProfilePredictiveAnalyticsChannelAffinityPriorityCondition
  property_count: 5
  slug: klaviyo-profilepredictiveanalyticschannelaffinityprioritycondition
- name: ProfilePredictiveAnalyticsChannelAffinityPriorityFilter
  property_count: 3
  slug: klaviyo-profilepredictiveanalyticschannelaffinitypriorityfilter
- name: ProfilePredictiveAnalyticsChannelAffinityRankCondition
  property_count: 5
  slug: klaviyo-profilepredictiveanalyticschannelaffinityrankcondition
- name: ProfilePredictiveAnalyticsChannelAffinityRankFilter
  property_count: 3
  slug: klaviyo-profilepredictiveanalyticschannelaffinityrankfilter
- name: ProfilePredictiveAnalyticsDateCondition
  property_count: 3
  slug: klaviyo-profilepredictiveanalyticsdatecondition
- name: ProfilePredictiveAnalyticsNumericCondition
  property_count: 3
  slug: klaviyo-profilepredictiveanalyticsnumericcondition
- name: ProfilePredictiveAnalyticsStringCondition
  property_count: 3
  slug: klaviyo-profilepredictiveanalyticsstringcondition
- name: ProfilePredictiveAnalyticsStringFilter
  property_count: 3
  slug: klaviyo-profilepredictiveanalyticsstringfilter
- name: ProfilePropertyCondition
  property_count: 3
  slug: klaviyo-profilepropertycondition
- name: ProfilePropertyDateTrigger
  property_count: 9
  slug: klaviyo-profilepropertydatetrigger
- name: ProfileRandomSampleCondition
  property_count: 2
  slug: klaviyo-profilerandomsamplecondition
- name: ProfileRegionCondition
  property_count: 3
  slug: klaviyo-profileregioncondition
- name: ProfileResponseObjectResource
  property_count: 5
  slug: klaviyo-profileresponseobjectresource
- name: ProfileSubscriptionBulkCreateJobEnum
  property_count: 0
  slug: klaviyo-profilesubscriptionbulkcreatejobenum
- name: ProfileSubscriptionBulkDeleteJobEnum
  property_count: 0
  slug: klaviyo-profilesubscriptionbulkdeletejobenum
- name: ProfileSubscriptionCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-profilesubscriptioncreatequeryresourceobject
- name: ProfileSubscriptionDeleteQueryResourceObject
  property_count: 2
  slug: klaviyo-profilesubscriptiondeletequeryresourceobject
- name: ProfileSuppressionBulkCreateJobEnum
  property_count: 0
  slug: klaviyo-profilesuppressionbulkcreatejobenum
- name: ProfileSuppressionBulkDeleteJobEnum
  property_count: 0
  slug: klaviyo-profilesuppressionbulkdeletejobenum
- name: ProfileSuppressionCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-profilesuppressioncreatequeryresourceobject
- name: ProfileSuppressionDeleteQueryResourceObject
  property_count: 2
  slug: klaviyo-profilesuppressiondeletequeryresourceobject
- name: ProfileUpsertQuery
  property_count: 1
  slug: klaviyo-profileupsertquery
- name: ProfileUpsertQueryResourceObject
  property_count: 4
  slug: klaviyo-profileupsertqueryresourceobject
- name: ProfileUpsertQueryWithSubscriptionsResourceObject
  property_count: 3
  slug: klaviyo-profileupsertquerywithsubscriptionsresourceobject
- name: PromotionalSMSSubscription
  property_count: 4
  slug: klaviyo-promotionalsmssubscription
- name: Property
  property_count: 2
  slug: klaviyo-property
- name: PropertyOption
  property_count: 2
  slug: klaviyo-propertyoption
- name: ProvidedLandlineMethodFilter
  property_count: 2
  slug: klaviyo-providedlandlinemethodfilter
- name: ProvidedNoAgeMethodFilter
  property_count: 2
  slug: klaviyo-providednoagemethodfilter
- name: PushActionButton
  property_count: 5
  slug: klaviyo-pushactionbutton
- name: PushActionButtonDefinition
  property_count: 4
  slug: klaviyo-pushactionbuttondefinition
- name: PushChannel
  property_count: 1
  slug: klaviyo-pushchannel
- name: PushMarketing
  property_count: 3
  slug: klaviyo-pushmarketing
- name: PushOnOpenApp
  property_count: 1
  slug: klaviyo-pushonopenapp
- name: PushOnOpenDeepLink
  property_count: 3
  slug: klaviyo-pushonopendeeplink
- name: PushProfileUpsertQueryResourceObject
  property_count: 3
  slug: klaviyo-pushprofileupsertqueryresourceobject
- name: PushSendOptions
  property_count: 1
  slug: klaviyo-pushsendoptions
- name: PushSubscriptionParameters
  property_count: 3
  slug: klaviyo-pushsubscriptionparameters
- name: PushTokenCreateQuery
  property_count: 1
  slug: klaviyo-pushtokencreatequery
- name: PushTokenCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-pushtokencreatequeryresourceobject
- name: PushTokenDeviceMetadata
  property_count: 12
  slug: klaviyo-pushtokendevicemetadata
- name: PushTokenEntry
  property_count: 6
  slug: klaviyo-pushtokenentry
- name: PushTokenEnum
  property_count: 0
  slug: klaviyo-pushtokenenum
- name: PushTokenResponseObjectResource
  property_count: 5
  slug: klaviyo-pushtokenresponseobjectresource
- name: PushTokenUnregisterEnum
  property_count: 0
  slug: klaviyo-pushtokenunregisterenum
- name: PushTokenUnregisterQuery
  property_count: 1
  slug: klaviyo-pushtokenunregisterquery
- name: PushTokenUnregisterQueryResourceObject
  property_count: 2
  slug: klaviyo-pushtokenunregisterqueryresourceobject
- name: PushUnsubscriptionParameters
  property_count: 2
  slug: klaviyo-pushunsubscriptionparameters
- name: QuoteStyle
  property_count: 7
  slug: klaviyo-quotestyle
- name: RadioButtons
  property_count: 4
  slug: klaviyo-radiobuttons
- name: RadioButtonsProperties
  property_count: 9
  slug: klaviyo-radiobuttonsproperties
- name: RadioButtonsStyles
  property_count: 4
  slug: klaviyo-radiobuttonsstyles
- name: RatingStyle
  property_count: 6
  slug: klaviyo-ratingstyle
- name: RecordedDateFilter
  property_count: 2
  slug: klaviyo-recordeddatefilter
- name: Redirect
  property_count: 4
  slug: klaviyo-redirect
- name: RedirectProperties
  property_count: 3
  slug: klaviyo-redirectproperties
- name: ReentryCriteria
  property_count: 2
  slug: klaviyo-reentrycriteria
- name: RejectReasonFake
  property_count: 1
  slug: klaviyo-rejectreasonfake
- name: RejectReasonMisleading
  property_count: 1
  slug: klaviyo-rejectreasonmisleading
- name: RejectReasonOther
  property_count: 2
  slug: klaviyo-rejectreasonother
- name: RejectReasonPrivateInformation
  property_count: 1
  slug: klaviyo-rejectreasonprivateinformation
- name: RejectReasonProfanity
  property_count: 1
  slug: klaviyo-rejectreasonprofanity
- name: RejectReasonUnrelated
  property_count: 1
  slug: klaviyo-rejectreasonunrelated
- name: RelationshipLinks
  property_count: 2
  slug: klaviyo-relationshiplinks
- name: RelativeAnniversaryDateFilter
  property_count: 4
  slug: klaviyo-relativeanniversarydatefilter
- name: RelativeDateOperatorBaseRelativeDateFilter
  property_count: 4
  slug: klaviyo-relativedateoperatorbaserelativedatefilter
- name: RelativeDateRangeFilter
  property_count: 5
  slug: klaviyo-relativedaterangefilter
- name: RenderOptions
  property_count: 4
  slug: klaviyo-renderoptions
- name: RenderOptionsSubObject
  property_count: 4
  slug: klaviyo-renderoptionssubobject
- name: ResendOptInCode
  property_count: 4
  slug: klaviyo-resendoptincode
- name: Review
  property_count: 4
  slug: klaviyo-review
- name: ReviewBlockData
  property_count: 3
  slug: klaviyo-reviewblockdata
- name: ReviewBlockStyles
  property_count: 54
  slug: klaviyo-reviewblockstyles
- name: ReviewBlockV0
  property_count: 3
  slug: klaviyo-reviewblockv0
- name: ReviewBlockV1
  property_count: 6
  slug: klaviyo-reviewblockv1
- name: ReviewCreateDTO
  property_count: 1
  slug: klaviyo-reviewcreatedto
- name: ReviewCreateDTOResourceObject
  property_count: 3
  slug: klaviyo-reviewcreatedtoresourceobject
- name: ReviewEnum
  property_count: 0
  slug: klaviyo-reviewenum
- name: ReviewerNameStyle
  property_count: 8
  slug: klaviyo-reviewernamestyle
- name: ReviewPatchQuery
  property_count: 1
  slug: klaviyo-reviewpatchquery
- name: ReviewPatchQueryResourceObject
  property_count: 3
  slug: klaviyo-reviewpatchqueryresourceobject
- name: ReviewProductDTO
  property_count: 4
  slug: klaviyo-reviewproductdto
- name: ReviewProductExternalId
  property_count: 2
  slug: klaviyo-reviewproductexternalid
- name: ReviewProperties
  property_count: 10
  slug: klaviyo-reviewproperties
- name: ReviewPublicReply
  property_count: 3
  slug: klaviyo-reviewpublicreply
- name: ReviewResponseDTOObjectResource
  property_count: 5
  slug: klaviyo-reviewresponsedtoobjectresource
- name: ReviewStatusFeatured
  property_count: 1
  slug: klaviyo-reviewstatusfeatured
- name: ReviewStatusPending
  property_count: 1
  slug: klaviyo-reviewstatuspending
- name: ReviewStatusPublished
  property_count: 1
  slug: klaviyo-reviewstatuspublished
- name: ReviewStatusRejected
  property_count: 2
  slug: klaviyo-reviewstatusrejected
- name: ReviewStatusUnpublished
  property_count: 1
  slug: klaviyo-reviewstatusunpublished
- name: ReviewStyles
  property_count: 6
  slug: klaviyo-reviewstyles
- name: ReviewValueReportGrouping
  property_count: 2
  slug: klaviyo-reviewvaluereportgrouping
- name: ReviewValuesReportEnum
  property_count: 0
  slug: klaviyo-reviewvaluesreportenum
- name: ReviewValuesReportResponseObjectResource
  property_count: 4
  slug: klaviyo-reviewvaluesreportresponseobjectresource
- name: RichTextMargin
  property_count: 4
  slug: klaviyo-richtextmargin
- name: RichTextStyle
  property_count: 10
  slug: klaviyo-richtextstyle
- name: RichTextStyles
  property_count: 8
  slug: klaviyo-richtextstyles
- name: RowData
  property_count: 1
  slug: klaviyo-rowdata
- name: RowStyles
  property_count: 1
  slug: klaviyo-rowstyles
- name: RowV0
  property_count: 2
  slug: klaviyo-rowv0
- name: RowV1
  property_count: 4
  slug: klaviyo-rowv1
- name: Scroll
  property_count: 3
  slug: klaviyo-scroll
- name: ScrollProperties
  property_count: 1
  slug: klaviyo-scrollproperties
- name: SectionData
  property_count: 3
  slug: klaviyo-sectiondata
- name: SectionProperties
  property_count: 2
  slug: klaviyo-sectionproperties
- name: SectionStyles
  property_count: 19
  slug: klaviyo-sectionstyles
- name: SectionV0
  property_count: 3
  slug: klaviyo-sectionv0
- name: SectionV1
  property_count: 7
  slug: klaviyo-sectionv1
- name: SegmentCreateQuery
  property_count: 1
  slug: klaviyo-segmentcreatequery
- name: SegmentCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-segmentcreatequeryresourceobject
- name: SegmentDefinition
  property_count: 1
  slug: klaviyo-segmentdefinition
- name: SegmentEnum
  property_count: 0
  slug: klaviyo-segmentenum
- name: SegmentListResponseObjectResource
  property_count: 5
  slug: klaviyo-segmentlistresponseobjectresource
- name: SegmentMemberResponseObjectResource
  property_count: 5
  slug: klaviyo-segmentmemberresponseobjectresource
- name: SegmentPartialUpdateQuery
  property_count: 1
  slug: klaviyo-segmentpartialupdatequery
- name: SegmentPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-segmentpartialupdatequeryresourceobject
- name: SegmentResponseObjectResource
  property_count: 5
  slug: klaviyo-segmentresponseobjectresource
- name: SegmentRetrieveResponseObjectResource
  property_count: 5
  slug: klaviyo-segmentretrieveresponseobjectresource
- name: SegmentSeriesReportEnum
  property_count: 0
  slug: klaviyo-segmentseriesreportenum
- name: SegmentSeriesRequestDTO
  property_count: 1
  slug: klaviyo-segmentseriesrequestdto
- name: SegmentSeriesRequestDTOResourceObject
  property_count: 2
  slug: klaviyo-segmentseriesrequestdtoresourceobject
- name: SegmentsProfileMetricCondition
  property_count: 6
  slug: klaviyo-segmentsprofilemetriccondition
- name: SegmentsProfileMetricFunnelCondition
  property_count: 4
  slug: klaviyo-segmentsprofilemetricfunnelcondition
- name: SegmentTrigger
  property_count: 2
  slug: klaviyo-segmenttrigger
- name: SegmentValuesReportEnum
  property_count: 0
  slug: klaviyo-segmentvaluesreportenum
- name: SegmentValuesRequestDTO
  property_count: 1
  slug: klaviyo-segmentvaluesrequestdto
- name: SegmentValuesRequestDTOResourceObject
  property_count: 2
  slug: klaviyo-segmentvaluesrequestdtoresourceobject
- name: SendEmailAction
  property_count: 5
  slug: klaviyo-sendemailaction
- name: SendEmailActionData
  property_count: 2
  slug: klaviyo-sendemailactiondata
- name: SendInternalAlertAction
  property_count: 5
  slug: klaviyo-sendinternalalertaction
- name: SendInternalAlertActionData
  property_count: 2
  slug: klaviyo-sendinternalalertactiondata
- name: SendPushNotificationAction
  property_count: 5
  slug: klaviyo-sendpushnotificationaction
- name: SendPushNotificationActionContentExperimentActionData
  property_count: 4
  slug: klaviyo-sendpushnotificationactioncontentexperimentactiondata
- name: SendPushNotificationActionCurrentExperiment
  property_count: 6
  slug: klaviyo-sendpushnotificationactioncurrentexperiment
- name: SendPushNotificationActionData
  property_count: 2
  slug: klaviyo-sendpushnotificationactiondata
- name: SendSmsAction
  property_count: 5
  slug: klaviyo-sendsmsaction
- name: SendSmsActionData
  property_count: 2
  slug: klaviyo-sendsmsactiondata
- name: SendTime
  property_count: 2
  slug: klaviyo-sendtime
- name: SendTimeSubObject
  property_count: 2
  slug: klaviyo-sendtimesubobject
- name: SendWebhookAction
  property_count: 5
  slug: klaviyo-sendwebhookaction
- name: SendWebhookActionData
  property_count: 2
  slug: klaviyo-sendwebhookactiondata
- name: SendWhatsAppAction
  property_count: 5
  slug: klaviyo-sendwhatsappaction
- name: SendWhatsAppActionData
  property_count: 2
  slug: klaviyo-sendwhatsappactiondata
- name: SeriesData
  property_count: 2
  slug: klaviyo-seriesdata
- name: ServerBISSubscriptionCreateQuery
  property_count: 1
  slug: klaviyo-serverbissubscriptioncreatequery
- name: ServerBISSubscriptionCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-serverbissubscriptioncreatequeryresourceobject
- name: SftpMethodFilter
  property_count: 2
  slug: klaviyo-sftpmethodfilter
- name: ShopifyIntegrationFilter
  property_count: 3
  slug: klaviyo-shopifyintegrationfilter
- name: ShopifyIntegrationMethodFilter
  property_count: 3
  slug: klaviyo-shopifyintegrationmethodfilter
- name: SideImageSettings
  property_count: 3
  slug: klaviyo-sideimagesettings
- name: SignupCounter
  property_count: 4
  slug: klaviyo-signupcounter
- name: SignupCounterProperties
  property_count: 5
  slug: klaviyo-signupcounterproperties
- name: SignupCounterStyles
  property_count: 2
  slug: klaviyo-signupcounterstyles
- name: SinceFlowStartDateFilter
  property_count: 2
  slug: klaviyo-sinceflowstartdatefilter
- name: SkipToSuccess
  property_count: 4
  slug: klaviyo-skiptosuccess
- name: SkipToSuccessProperties
  property_count: 0
  slug: klaviyo-skiptosuccessproperties
- name: SmartSendTimeStrategy
  property_count: 2
  slug: klaviyo-smartsendtimestrategy
- name: SMSChannel
  property_count: 2
  slug: klaviyo-smschannel
- name: SMSConsentCheckbox
  property_count: 4
  slug: klaviyo-smsconsentcheckbox
- name: SMSConsentCheckboxProperties
  property_count: 10
  slug: klaviyo-smsconsentcheckboxproperties
- name: SMSConsentCheckboxStyles
  property_count: 3
  slug: klaviyo-smsconsentcheckboxstyles
- name: SMSContent
  property_count: 2
  slug: klaviyo-smscontent
- name: SMSContentCreate
  property_count: 1
  slug: klaviyo-smscontentcreate
- name: SMSContentSubObject
  property_count: 2
  slug: klaviyo-smscontentsubobject
- name: SMSDisclosure
  property_count: 4
  slug: klaviyo-smsdisclosure
- name: SMSDisclosureAccountDefault
  property_count: 2
  slug: klaviyo-smsdisclosureaccountdefault
- name: SMSDisclosureCustom
  property_count: 5
  slug: klaviyo-smsdisclosurecustom
- name: SMSDisclosureProperties
  property_count: 3
  slug: klaviyo-smsdisclosureproperties
- name: SMSDisclosureStyles
  property_count: 4
  slug: klaviyo-smsdisclosurestyles
- name: SMSDisclosureTextStyle
  property_count: 7
  slug: klaviyo-smsdisclosuretextstyle
- name: SMSMarketing
  property_count: 6
  slug: klaviyo-smsmarketing
- name: SMSMessageDefinition
  property_count: 3
  slug: klaviyo-smsmessagedefinition
- name: SMSMessageDefinitionCreate
  property_count: 3
  slug: klaviyo-smsmessagedefinitioncreate
- name: SMSSendOptions
  property_count: 1
  slug: klaviyo-smssendoptions
- name: SMSSubscriptionParameters
  property_count: 2
  slug: klaviyo-smssubscriptionparameters
- name: SMSTransactional
  property_count: 6
  slug: klaviyo-smstransactional
- name: SMSUnsubscriptionParameters
  property_count: 2
  slug: klaviyo-smsunsubscriptionparameters
- name: SocialBlockData
  property_count: 3
  slug: klaviyo-socialblockdata
- name: SocialBlockProperties
  property_count: 1
  slug: klaviyo-socialblockproperties
- name: SocialBlockStyles
  property_count: 16
  slug: klaviyo-socialblockstyles
- name: SocialBlockV0
  property_count: 3
  slug: klaviyo-socialblockv0
- name: SocialBlockV1
  property_count: 7
  slug: klaviyo-socialblockv1
- name: SocialIconSubBlock
  property_count: 8
  slug: klaviyo-socialiconsubblock
- name: SocialSpacerSubBlock
  property_count: 3
  slug: klaviyo-socialspacersubblock
- name: SpacerBlockData
  property_count: 2
  slug: klaviyo-spacerblockdata
- name: SpacerBlockStyles
  property_count: 2
  slug: klaviyo-spacerblockstyles
- name: SpacerBlockV0
  property_count: 3
  slug: klaviyo-spacerblockv0
- name: SpacerBlockV1
  property_count: 6
  slug: klaviyo-spacerblockv1
- name: SpamComplaintMethodFilter
  property_count: 2
  slug: klaviyo-spamcomplaintmethodfilter
- name: SpinToWin
  property_count: 4
  slug: klaviyo-spintowin
- name: SpinToWinProperties
  property_count: 4
  slug: klaviyo-spintowinproperties
- name: SpinToWinSliceConfig
  property_count: 3
  slug: klaviyo-spintowinsliceconfig
- name: SpinToWinSliceStyle
  property_count: 2
  slug: klaviyo-spintowinslicestyle
- name: SpinToWinStyles
  property_count: 9
  slug: klaviyo-spintowinstyles
- name: SplitBlockData
  property_count: 2
  slug: klaviyo-splitblockdata
- name: SplitBlockStyles
  property_count: 8
  slug: klaviyo-splitblockstyles
- name: SplitBlockV0
  property_count: 3
  slug: klaviyo-splitblockv0
- name: SplitBlockV1
  property_count: 7
  slug: klaviyo-splitblockv1
- name: StaticCount
  property_count: 2
  slug: klaviyo-staticcount
- name: StaticCouponConfig
  property_count: 2
  slug: klaviyo-staticcouponconfig
- name: StaticDateFilter
  property_count: 3
  slug: klaviyo-staticdatefilter
- name: StaticDateRangeFilter
  property_count: 4
  slug: klaviyo-staticdaterangefilter
- name: StaticImageBlockProperties
  property_count: 6
  slug: klaviyo-staticimageblockproperties
- name: StaticProductBlockProperties
  property_count: 16
  slug: klaviyo-staticproductblockproperties
- name: StaticReviewBlockProperties
  property_count: 17
  slug: klaviyo-staticreviewblockproperties
- name: StaticSendStrategy
  property_count: 3
  slug: klaviyo-staticsendstrategy
- name: StaticTableBlockProperties
  property_count: 3
  slug: klaviyo-statictableblockproperties
- name: StaticTrackingParam
  property_count: 3
  slug: klaviyo-statictrackingparam
- name: StatisticsDTO
  property_count: 6
  slug: klaviyo-statisticsdto
- name: StatusDateFilter
  property_count: 2
  slug: klaviyo-statusdatefilter
- name: Step
  property_count: 4
  slug: klaviyo-step
- name: StreetAddress
  property_count: 6
  slug: klaviyo-streetaddress
- name: StringArrayOperatorStringArrayFilter
  property_count: 3
  slug: klaviyo-stringarrayoperatorstringarrayfilter
- name: StringInArrayFilter
  property_count: 3
  slug: klaviyo-stringinarrayfilter
- name: StringOperatorStringFilter
  property_count: 3
  slug: klaviyo-stringoperatorstringfilter
- name: StringPhoneOperatorStringArrayFilter
  property_count: 3
  slug: klaviyo-stringphoneoperatorstringarrayfilter
- name: SubmitBackInStock
  property_count: 4
  slug: klaviyo-submitbackinstock
- name: SubmitBackInStockProperties
  property_count: 1
  slug: klaviyo-submitbackinstockproperties
- name: SubmitOptInCode
  property_count: 4
  slug: klaviyo-submitoptincode
- name: SubscribedSMSIsRcsCapableFilter
  property_count: 2
  slug: klaviyo-subscribedsmsisrcscapablefilter
- name: SubscribeViaSMS
  property_count: 4
  slug: klaviyo-subscribeviasms
- name: SubscribeViaSMSProperties
  property_count: 3
  slug: klaviyo-subscribeviasmsproperties
- name: SubscribeViaWhatsApp
  property_count: 4
  slug: klaviyo-subscribeviawhatsapp
- name: SubscribeViaWhatsAppProperties
  property_count: 3
  slug: klaviyo-subscribeviawhatsappproperties
- name: SubscriptionChannels
  property_count: 4
  slug: klaviyo-subscriptionchannels
- name: SubscriptionCreateJobCreateQuery
  property_count: 1
  slug: klaviyo-subscriptioncreatejobcreatequery
- name: SubscriptionCreateJobCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-subscriptioncreatejobcreatequeryresourceobject
- name: SubscriptionDeleteJobCreateQuery
  property_count: 1
  slug: klaviyo-subscriptiondeletejobcreatequery
- name: SubscriptionDeleteJobCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-subscriptiondeletejobcreatequeryresourceobject
- name: SubscriptionEnum
  property_count: 0
  slug: klaviyo-subscriptionenum
- name: SubscriptionParameters
  property_count: 2
  slug: klaviyo-subscriptionparameters
- name: Subscriptions
  property_count: 4
  slug: klaviyo-subscriptions
- name: SuppressionCreateJobCreateQuery
  property_count: 1
  slug: klaviyo-suppressioncreatejobcreatequery
- name: SuppressionCreateJobCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-suppressioncreatejobcreatequeryresourceobject
- name: SuppressionDeleteJobCreateQuery
  property_count: 1
  slug: klaviyo-suppressiondeletejobcreatequery
- name: SuppressionDeleteJobCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-suppressiondeletejobcreatequeryresourceobject
- name: TableBlockData
  property_count: 3
  slug: klaviyo-tableblockdata
- name: TableBlockStyles
  property_count: 38
  slug: klaviyo-tableblockstyles
- name: TableBlockV0
  property_count: 3
  slug: klaviyo-tableblockv0
- name: TableBlockV1
  property_count: 7
  slug: klaviyo-tableblockv1
- name: TableFallbackHtmlSubBlock
  property_count: 4
  slug: klaviyo-tablefallbackhtmlsubblock
- name: TableFallbackImageSubBlock
  property_count: 21
  slug: klaviyo-tablefallbackimagesubblock
- name: TableFallbackTextSubBlock
  property_count: 13
  slug: klaviyo-tablefallbacktextsubblock
- name: TableHeaderSubBlock
  property_count: 13
  slug: klaviyo-tableheadersubblock
- name: TableHtmlSubBlock
  property_count: 4
  slug: klaviyo-tablehtmlsubblock
- name: TableImageSubBlock
  property_count: 21
  slug: klaviyo-tableimagesubblock
- name: TableTextSubBlock
  property_count: 13
  slug: klaviyo-tabletextsubblock
- name: TagCampaignOp
  property_count: 1
  slug: klaviyo-tagcampaignop
- name: TagCreateQuery
  property_count: 1
  slug: klaviyo-tagcreatequery
- name: TagCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-tagcreatequeryresourceobject
- name: TagEnum
  property_count: 0
  slug: klaviyo-tagenum
- name: TagFlowOp
  property_count: 1
  slug: klaviyo-tagflowop
- name: TagGroupCreateQuery
  property_count: 1
  slug: klaviyo-taggroupcreatequery
- name: TagGroupCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-taggroupcreatequeryresourceobject
- name: TagGroupEnum
  property_count: 0
  slug: klaviyo-taggroupenum
- name: TagGroupResponseObjectResource
  property_count: 5
  slug: klaviyo-taggroupresponseobjectresource
- name: TagGroupUpdateQuery
  property_count: 1
  slug: klaviyo-taggroupupdatequery
- name: TagGroupUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-taggroupupdatequeryresourceobject
- name: TagListOp
  property_count: 1
  slug: klaviyo-taglistop
- name: TagResponseObjectResource
  property_count: 5
  slug: klaviyo-tagresponseobjectresource
- name: TagSegmentOp
  property_count: 1
  slug: klaviyo-tagsegmentop
- name: TagUpdateQuery
  property_count: 1
  slug: klaviyo-tagupdatequery
- name: TagUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-tagupdatequeryresourceobject
- name: TargetDateAction
  property_count: 5
  slug: klaviyo-targetdateaction
- name: TargetDateActionData
  property_count: 3
  slug: klaviyo-targetdateactiondata
- name: Teaser
  property_count: 10
  slug: klaviyo-teaser
- name: TeaserStyles
  property_count: 6
  slug: klaviyo-teaserstyles
- name: TemplateCloneQuery
  property_count: 1
  slug: klaviyo-templateclonequery
- name: TemplateCloneQueryResourceObject
  property_count: 3
  slug: klaviyo-templateclonequeryresourceobject
- name: TemplateCreateHtmlOrDndQuery
  property_count: 1
  slug: klaviyo-templatecreatehtmlordndquery
- name: TemplateCreateHtmlOrDndQueryResourceObject
  property_count: 2
  slug: klaviyo-templatecreatehtmlordndqueryresourceobject
- name: TemplateDefinition
  property_count: 4
  slug: klaviyo-templatedefinition
- name: TemplateDndResponseObjectResource
  property_count: 4
  slug: klaviyo-templatedndresponseobjectresource
- name: TemplateEnum
  property_count: 0
  slug: klaviyo-templateenum
- name: TemplateRenderQuery
  property_count: 1
  slug: klaviyo-templaterenderquery
- name: TemplateRenderQueryResourceObject
  property_count: 3
  slug: klaviyo-templaterenderqueryresourceobject
- name: TemplateResponseObjectResource
  property_count: 4
  slug: klaviyo-templateresponseobjectresource
- name: TemplateUniversalContentEnum
  property_count: 0
  slug: klaviyo-templateuniversalcontentenum
- name: TemplateUpdateHtmlOrDndQuery
  property_count: 1
  slug: klaviyo-templateupdatehtmlordndquery
- name: TemplateUpdateHtmlOrDndQueryResourceObject
  property_count: 3
  slug: klaviyo-templateupdatehtmlordndqueryresourceobject
- name: Text
  property_count: 4
  slug: klaviyo-text
- name: TextBlockDataV0
  property_count: 3
  slug: klaviyo-textblockdatav0
- name: TextBlockDataV1
  property_count: 3
  slug: klaviyo-textblockdatav1
- name: TextBlockStylesV0
  property_count: 25
  slug: klaviyo-textblockstylesv0
- name: TextBlockStylesV1
  property_count: 25
  slug: klaviyo-textblockstylesv1
- name: TextBlockV0
  property_count: 3
  slug: klaviyo-textblockv0
- name: TextBlockV1
  property_count: 6
  slug: klaviyo-textblockv1
- name: TextProperties
  property_count: 8
  slug: klaviyo-textproperties
- name: TextStyles
  property_count: 2
  slug: klaviyo-textstyles
- name: TextStyleStyles
  property_count: 11
  slug: klaviyo-textstylestyles
- name: TextStyleV0
  property_count: 7
  slug: klaviyo-textstylev0
- name: TextStyleV1
  property_count: 3
  slug: klaviyo-textstylev1
- name: ThrottledSendStrategy
  property_count: 3
  slug: klaviyo-throttledsendstrategy
- name: TimeDelayAction
  property_count: 5
  slug: klaviyo-timedelayaction
- name: TimeDelayActionData
  property_count: 6
  slug: klaviyo-timedelayactiondata
- name: Timeframe
  property_count: 1
  slug: klaviyo-timeframe
- name: TrackingParamDTO
  property_count: 2
  slug: klaviyo-trackingparamdto
- name: TrackingSettingEnum
  property_count: 0
  slug: klaviyo-trackingsettingenum
- name: TrackingSettingPartialUpdateQuery
  property_count: 1
  slug: klaviyo-trackingsettingpartialupdatequery
- name: TrackingSettingPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-trackingsettingpartialupdatequeryresourceobject
- name: TrackingSettingResponseObjectResource
  property_count: 4
  slug: klaviyo-trackingsettingresponseobjectresource
- name: TriggerBaseProperties
  property_count: 0
  slug: klaviyo-triggerbaseproperties
- name: TriggerBranchAction
  property_count: 5
  slug: klaviyo-triggerbranchaction
- name: TriggerBranchActionData
  property_count: 4
  slug: klaviyo-triggerbranchactiondata
- name: UnidentifiedProfiles
  property_count: 3
  slug: klaviyo-unidentifiedprofiles
- name: UniqueCouponConfig
  property_count: 5
  slug: klaviyo-uniquecouponconfig
- name: UniversalContentCreateQuery
  property_count: 1
  slug: klaviyo-universalcontentcreatequery
- name: UniversalContentCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-universalcontentcreatequeryresourceobject
- name: UniversalContentPartialUpdateQuery
  property_count: 1
  slug: klaviyo-universalcontentpartialupdatequery
- name: UniversalContentPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-universalcontentpartialupdatequeryresourceobject
- name: UniversalContentResponseObjectResource
  property_count: 4
  slug: klaviyo-universalcontentresponseobjectresource
- name: UnsubscriptionChannels
  property_count: 4
  slug: klaviyo-unsubscriptionchannels
- name: UnsubscriptionParameters
  property_count: 1
  slug: klaviyo-unsubscriptionparameters
- name: UnsupportedBlock
  property_count: 3
  slug: klaviyo-unsupportedblock
- name: UnsupportedSendStrategy
  property_count: 1
  slug: klaviyo-unsupportedsendstrategy
- name: UpdateProfileAction
  property_count: 5
  slug: klaviyo-updateprofileaction
- name: UpdateProfileActionData
  property_count: 2
  slug: klaviyo-updateprofileactiondata
- name: URLPatterns
  property_count: 3
  slug: klaviyo-urlpatterns
- name: URLPatternsProperties
  property_count: 2
  slug: klaviyo-urlpatternsproperties
- name: UtmParam
  property_count: 2
  slug: klaviyo-utmparam
- name: ValuesData
  property_count: 2
  slug: klaviyo-valuesdata
- name: VariableTimerConfiguration
  property_count: 4
  slug: klaviyo-variabletimerconfiguration
- name: Version
  property_count: 13
  slug: klaviyo-version
- name: VersionProperties
  property_count: 5
  slug: klaviyo-versionproperties
- name: VersionStyles
  property_count: 17
  slug: klaviyo-versionstyles
- name: VideoBlockData
  property_count: 3
  slug: klaviyo-videoblockdata
- name: VideoBlockProperties
  property_count: 7
  slug: klaviyo-videoblockproperties
- name: VideoBlockStyles
  property_count: 19
  slug: klaviyo-videoblockstyles
- name: VideoBlockV0
  property_count: 3
  slug: klaviyo-videoblockv0
- name: VideoBlockV1
  property_count: 6
  slug: klaviyo-videoblockv1
- name: Visibility
  property_count: 3
  slug: klaviyo-visibility
- name: WebFeedCreateQuery
  property_count: 1
  slug: klaviyo-webfeedcreatequery
- name: WebFeedCreateQueryResourceObject
  property_count: 2
  slug: klaviyo-webfeedcreatequeryresourceobject
- name: WebFeedEnum
  property_count: 0
  slug: klaviyo-webfeedenum
- name: WebFeedPartialUpdateQuery
  property_count: 1
  slug: klaviyo-webfeedpartialupdatequery
- name: WebFeedPartialUpdateQueryResourceObject
  property_count: 3
  slug: klaviyo-webfeedpartialupdatequeryresourceobject
- name: WebFeedResponseObjectResource
  property_count: 4
  slug: klaviyo-webfeedresponseobjectresource
- name: WebhookCreateQuery
  property_count: 1
  slug: klaviyo-webhookcreatequery
- name: WebhookCreateQueryResourceObject
  property_count: 3
  slug: klaviyo-webhookcreatequeryresourceobject
- name: WebhookEnum
  property_count: 0
  slug: klaviyo-webhookenum
- name: WebhookPartialUpdateQuery
  property_count: 1
  slug: klaviyo-webhookpartialupdatequery
- name: WebhookPartialUpdateQueryResourceObject
  property_count: 4
  slug: klaviyo-webhookpartialupdatequeryresourceobject
- name: WebhookResponseObjectResource
  property_count: 5
  slug: klaviyo-webhookresponseobjectresource
- name: WebhookTopicEnum
  property_count: 0
  slug: klaviyo-webhooktopicenum
- name: WebhookTopicResponseObjectResource
  property_count: 3
  slug: klaviyo-webhooktopicresponseobjectresource
- name: WhatsappChannel
  property_count: 3
  slug: klaviyo-whatsappchannel
- name: WhatsappConversationalChannel
  property_count: 8
  slug: klaviyo-whatsappconversationalchannel
- name: WhatsappMarketingChannel
  property_count: 8
  slug: klaviyo-whatsappmarketingchannel
- name: WhatsAppSubscriptionParameters
  property_count: 2
  slug: klaviyo-whatsappsubscriptionparameters
- name: WhatsappTransactionalChannel
  property_count: 8
  slug: klaviyo-whatsapptransactionalchannel
- name: WhatsAppUnsubscriptionParameters
  property_count: 3
  slug: klaviyo-whatsappunsubscriptionparameters
json_structures:
- name: Klaviyo Structure
  property_count: 0
  slug: klaviyo-structure
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.klaviyo.com requiring OAuth; 28 tools listed.
  name: Klaviyo MCP Server
  slug: klaviyo-mcp-server
modified: '2026-08-13'
name: Klaviyo
nav: Providers
network: true
overview: 'Klaviyo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Accounts API, Campaigns API, Catalogs API, and 20 more. Tagged areas include Marketing, Email, SMS, Customer Data, and E-Commerce.


  The Klaviyo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Klaviyo''s developer surface includes authentication, developer portal, documentation, changelog, engineering blog, signup flow, pricing, and 56 more developer resources.'
plans:
- name: Klaviyo Plans Pricing
  plan_count: 2
  slug: klaviyo-plans-pricing
- name: Klaviyo Price Estimates
  plan_count: 0
  slug: klaviyo-price-estimates
random_paper: 7
rate_limits:
- limit_count: 11
  name: Klaviyo Rate Limits
  slug: klaviyo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Klaviyo — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: klaviyo-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Klaviyo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: klaviyo-jsonschema-spectral-rules
scopes:
- name: Klaviyo Scopes
  scope_count: 46
  slug: klaviyo-scopes
  summary_line: 46 scopes · authorizationCode
score:
  band: exemplar
  composite: 78.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.4
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 70.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.98
  coverage:
    artifact_dirs: 49
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 63.8
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/klaviyo/klaviyo-2026-06-20T184103.png
security:
- kind: authentication
  name: Klaviyo Authentication
  slug: klaviyo-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Klaviyo Domain Security
  slug: klaviyo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Klaviyo Vulnerability Disclosure
  slug: klaviyo-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: Klaviyo Trust Center
  slug: klaviyo-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 7
skills:
- name: Build a Klaviyo audience and manage marketing consent
  slug: klaviyo-build-audience-and-manage-consent
  url: https://artifacts.apis.io/klaviyo/skills/klaviyo-build-audience-and-manage-consent.md
- name: Create and send a Klaviyo email campaign
  slug: klaviyo-create-and-send-campaign
  url: https://artifacts.apis.io/klaviyo/skills/klaviyo-create-and-send-campaign.md
- name: Handle a Klaviyo data privacy deletion request
  slug: klaviyo-handle-data-privacy-requests
  url: https://artifacts.apis.io/klaviyo/skills/klaviyo-handle-data-privacy-requests.md
- name: Ingest customer profiles and events into Klaviyo
  slug: klaviyo-ingest-customer-events
  url: https://artifacts.apis.io/klaviyo/skills/klaviyo-ingest-customer-events.md
- name: Report on Klaviyo campaign, flow and metric performance
  slug: klaviyo-report-on-performance
  url: https://artifacts.apis.io/klaviyo/skills/klaviyo-report-on-performance.md
- name: Subscribe to Klaviyo webhooks and verify deliveries
  slug: klaviyo-subscribe-to-webhooks
  url: https://artifacts.apis.io/klaviyo/skills/klaviyo-subscribe-to-webhooks.md
- name: Sync a product catalog into Klaviyo
  slug: klaviyo-sync-product-catalog
  url: https://artifacts.apis.io/klaviyo/skills/klaviyo-sync-product-catalog.md
slug: klaviyo
tags:
- Marketing
- Email
- SMS
- Customer Data
- E-Commerce
- Automation
- Marketing Automation
- Email Marketing
website: https://www.klaviyo.com
---
