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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: false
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
  score: 41.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official hosted remote MCP server, in public beta, exposing a catalogue of 131 tools (97 read, 34 write) across campaigns, segments, customer profiles, catalogs, templates, shared assets, tags, report
  name: Blueshift MCP Server
  slug: blueshift-mcp-server
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Adapters are entities that provide integration to various services with Blueshift. For example, we provide adapters for various services such as Mailgun, Sendgrid, and Sparkpost for sending emails, an
  name: Blueshift Adapters API
  phrasing_intents:
  - id: getApiV1AccountAdapters
    intent: List adapters in an account
    question: Which adapters are connected to my account?
  phrasing_ops: 1
  slug: blueshift-adapters-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Manage your campaigns in Blueshift.
  name: Blueshift Campaigns API
  phrasing_intents:
  - id: getApiV1CampaignsJson
    intent: Export campaign performance for a date range
    question: How do I get the performance of all campaigns between two dates?
  - id: putApiV1CampaignsBulkArchive
    intent: Archive several campaigns at once
    question: Can I archive multiple campaigns in one request?
  - id: postApiV1CampaignsBulkExecute
    intent: Trigger many campaigns at once
    question: Can I fire off a batch of campaigns in one call?
  - id: putApiV1CampaignsBulkUnarchive
    intent: Restore several archived campaigns
    question: Can I unarchive multiple campaigns in one request?
  - id: postApiV1CampaignsExecute
    intent: Trigger a campaign for one user
    question: How do I send a triggered campaign to a specific customer?
  - id: postApiV1CampaignsByCampaignType
    intent: Create a campaign
    question: How do I create a new one-time or recurring campaign?
  - id: getApiV1Campaigns{campaignUuid}Json
    intent: Get a campaign's report without stats
    question: Can I get the detailed report of a campaign without its statistics?
  - id: putApiV1CampaignsByCampaignUuidArchive
    intent: Archive a campaign
    question: How do I archive a single campaign?
  phrasing_ops: 15
  slug: blueshift-campaigns-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: A catalog is a list of items which may include content or products.
  name: Blueshift Catalog API
  phrasing_intents:
  - id: getApiV1Catalogs
    intent: List catalogs
    question: Which catalogs exist in my account?
  - id: postApiV1Catalogs
    intent: Create a catalog
    question: How do I create a new catalog for my products?
  - id: getApiV1Catalogs{catalogUuid}Json
    intent: Get a catalog's details
    question: What are the details of one catalog?
  - id: putApiV1Catalogs{catalogUuid}Json
    intent: Add items to a catalog
    question: How do I add products to an existing catalog?
  phrasing_ops: 4
  slug: blueshift-catalog-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: A custom user list contains information about the users of your site such as name, email, phone number, and location. You can use this list as a segment and run campaigns for them.
  name: Blueshift Custom user lists API
  phrasing_intents:
  - id: putApiV1CustomUserListsAddUserToListByListId
    intent: Add one user to a custom list
    question: How do I add a single customer to a custom user list by email or customer ID?
  - id: putApiV1CustomUserListsBulkAddUsersToListByListId
    intent: Bulk add users to a custom list
    question: How do I add many customers to a custom list at once?
  - id: putApiV1CustomUserListsBulkRemoveUsersFromListByListId
    intent: Bulk remove users from a custom list
    question: How do I remove many customers from a custom list at once?
  - id: postApiV1CustomUserListsCreate
    intent: Create an empty custom user list
    question: How do I create a blank custom user list for segmenting customers?
  - id: getApiV1CustomUserListsIdByCustomUserListId
    intent: Get a custom user list's details
    question: What are the details of a custom user list?
  - id: putApiV1CustomUserListsOverwriteListByListId
    intent: Overwrite all users in a custom list
    question: How do I replace every user in a custom list with a new file?
  - id: putApiV1CustomUserListsRemoveUserFromListByListId
    intent: Remove a user from a custom list
    question: Can I take a single customer off a custom list?
  - id: getApiV1CustomUserListsSeedLists
    intent: List seed lists in the account
    question: Which seed lists exist in my account?
  phrasing_ops: 8
  slug: blueshift-custom-user-lists-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Blueshift hosts 360 degree customer profile for each of your users to represent all of their demographic, behavioral and engagement activity.
  name: Blueshift Customer API
  phrasing_intents:
  - id: postApiV1CustomerAttributesTriggerImport
    intent: Trigger a customer attributes import
    question: How do I kick off a customer attributes import from my S3 bucket?
  - id: getApiV1Customers
    intent: Search a customer by email
    question: How do I find a customer's profile by their email address?
  - id: postApiV1Customers
    intent: Create or update a customer
    question: How do I create a new customer or update an existing one?
  - id: postApiV1CustomersBulk
    intent: Create or update many customers at once
    question: How do I bulk import a list of customers?
  - id: postApiV1CustomersDelete
    intent: Permanently delete a customer
    question: How do I permanently delete a customer's personal data?
  - id: postApiV1CustomersForget
    intent: Stop tracking a customer
    question: How do I stop tracking a customer and delete their personal data?
  - id: postApiV1CustomersMerge
    intent: Merge duplicate customers
    question: How do I merge two duplicate customer profiles?
  - id: postApiV1CustomersUnforget
    intent: Start tracking a customer again
    question: How do I start tracking a customer again after forgetting them?
  phrasing_ops: 9
  slug: blueshift-customer-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Customer groups link multiple customer profiles to a common parent entity with shared attributes. Use these endpoints to delete a group or remove a user from a group.
  name: Blueshift Customer groups API
  phrasing_intents:
  - id: deleteApiV1CustomerGroupByGroupId
    intent: Delete a customer group
    question: How do I delete a customer group?
  - id: deleteApiV1CustomerGroupByGroupIdUserByUserUuid
    intent: Remove a user from a customer group
    question: How do I take a user out of a customer group?
  phrasing_ops: 2
  slug: blueshift-customer-groups-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Email template lifecycle management
  name: Blueshift Email template API
  phrasing_intents:
  - id: getApiV1EmailTemplatesJson
    intent: List email templates
    question: Which email templates do I have in Blueshift?
  - id: postApiV1EmailTemplatesJson
    intent: Create an email template
    question: How do I create a new email template?
  - id: postApiV1EmailTemplatesTestSendJson
    intent: Send a test email
    question: How do I send a test email to myself?
  - id: getApiV1EmailTemplates{TEMPLATEUUID}Json
    intent: Get an email template's details
    question: What does a particular email template contain?
  - id: putApiV1EmailTemplates{TEMPLATEUUID}Json
    intent: Update an email template
    question: How do I change the content of an existing email template?
  phrasing_ops: 5
  slug: blueshift-email-template-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Validate single or bulk email addresses to assess deliverability and risk.
  name: Blueshift Email validation API
  phrasing_intents:
  - id: postApiV1EmailsBulkValidate
    intent: Validate up to 30 email addresses
    question: How do I check deliverability for a batch of email addresses at once?
  - id: getApiV1EmailsValidate
    intent: Validate one email address
    question: What is the deliverability score and risk profile for a single email address?
  phrasing_ops: 2
  slug: blueshift-email-validation-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Use the event APIs to send events from your servers.
  name: Blueshift Event API
  phrasing_intents:
  - id: postApiV1Bulkevents
    intent: Send many events in one call
    question: How do I send a batch of events from my server instead of one at a time?
  - id: getApiV1DataConnectorsByDataConnectorUuidDebug
    intent: Debug an event export
    question: How do I see the first 10 events a data connector exported in the last 5 minutes?
  - id: postApiV1Event
    intent: Send a single event
    question: How do I send an identify or purchase event from my server?
  - id: getApiV1EventDebug
    intent: See the most recent events
    question: What is the most recent event Blueshift has received?
  - id: getApiV1EventHistory
    intent: Get recent events of one type
    question: How do I see the last 50 successful purchases?
  - id: postApiV1EventSummaryJson
    intent: Summarize counted events
    question: How many events were counted over the last 7 days?
  phrasing_ops: 6
  slug: blueshift-event-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: External fetch is a Blueshift capability that lets you include dynamic content from external servers that is fetched “just in time” before sending a message.
  name: Blueshift External fetch API
  phrasing_intents:
  - id: getApiV1ExternalFetchesJson
    intent: List external fetch templates
    question: Which external data fetch templates are set up in Blueshift?
  - id: postApiV1ExternalFetchesJson
    intent: Create an external fetch template
    question: How do I pull data from an external URL into Blueshift?
  - id: putApiV1ExternalFetchesByTemplateUuid
    intent: Update an external fetch template
    question: Can I change the URL or auth on an existing external fetch template?
  phrasing_ops: 3
  slug: blueshift-external-fetch-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Interest alerts store information about users' interests. When an event occurs in an area or topic in which multiple users are interested, you can trigger a single API call to send a notification to a
  name: Blueshift Interest alerts API
  phrasing_intents:
  - id: postApiV1InterestsAlert
    intent: Send an interest alert to subscribers
    question: How do I alert customers who follow a topic they subscribed to?
  - id: getApiV1InterestsUserSubscriptions
    intent: List topics a customer follows
    question: Which topics has a particular customer subscribed to?
  phrasing_ops: 2
  slug: blueshift-interest-alerts-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: The Live Activities API from Blueshift — 2 operation(s) for live activities.
  name: Blueshift Live Activities API
  phrasing_intents:
  - id: postApiV1LiveActivityStart
    intent: Start a Live Activity on devices
    question: How do I start a Live Activity on a customer's Dynamic Island?
  - id: postApiV1LiveActivityUpdate
    intent: Update or end a Live Activity
    question: How do I update the content of a Live Activity already on a customer's device?
  phrasing_ops: 2
  slug: blueshift-live-activities-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Use the Live content API endpoint to insert content recommendations in your website and mobile apps.
  name: Blueshift Live content API
  phrasing_intents:
  - id: getApiV1OnsiteSlotsJson
    intent: List live content slots
    question: Which live content slots are available on my site?
  - id: postLive
    intent: Insert live content recommendations
    question: How do I show live content recommendations on my website?
  phrasing_ops: 2
  slug: blueshift-live-content-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Promotions allows you to manage promo codes that you may wish to send to your customers through Blueshift Campaigns
  name: Blueshift Promotions API
  phrasing_intents:
  - id: putApiV1PromotionsByPromotionUuidAddPromocodes
    intent: Add promo codes to a promotion
    question: How do I add new promo codes to an existing promotion?
  - id: putApiV1PromotionsByPromotionUuidOverwrite
    intent: Replace all promo codes in a promotion
    question: How do I replace every promo code in a promotion with a new list?
  phrasing_ops: 2
  slug: blueshift-promotions-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Push template lifecycle management
  name: Blueshift Push template API
  phrasing_intents:
  - id: getApiV1PushTemplatesJson
    intent: List push templates
    question: Which push templates are available for sending push notifications?
  - id: postApiV1PushTemplatesJson
    intent: Create a push template
    question: How do I create a new push template for sending push notifications?
  - id: postApiV1PushTemplatesTestPushJson
    intent: Send a test push message
    question: How do I send a test push notification to a user?
  - id: putApiV1PushTemplatesByTemplateUuid
    intent: Update a push template
    question: How do I change the settings of an existing push template?
  phrasing_ops: 4
  slug: blueshift-push-template-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: You can use the `customer_search` API to search for events associated with a customer.
  name: Blueshift Search API
  phrasing_intents:
  - id: getApiV1CustomerSearchShowEvents
    intent: Get a customer's events
    question: What events has a particular customer triggered?
  phrasing_ops: 1
  slug: blueshift-search-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: A segment is a list of users that satisfy a criteria. For example, you can create a segment for users who are located in the San Francisco area and run campaigns for them.
  name: Blueshift Segments API
  phrasing_intents:
  - id: getApiV1SegmentsList
    intent: List segments
    question: Which segments exist in my Blueshift account?
  - id: getApiV1SegmentsBySegmentUuidMatchingUsersJson
    intent: Count users in a segment
    question: How many users are in a segment?
  phrasing_ops: 2
  slug: blueshift-segments-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Manage reusable assets such as HTML, rich text, subject lines, and visual editor content.
  name: Blueshift Shared assets API
  phrasing_intents:
  - id: getApiV1SharedAssetsJson
    intent: List shared HTML, subject lines and rich text
    question: Which HTML snippets and subject lines are shared across my account?
  - id: postApiV1SharedAssetsJson
    intent: Create a shared HTML or subject line
    question: How do I share a reusable subject line across my account?
  - id: putApiV1SharedAssets{uuid}Json
    intent: Update a shared asset
    question: How do I edit the content of a shared asset?
  phrasing_ops: 3
  slug: blueshift-shared-assets-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: SMS template lifecycle management
  name: Blueshift SMS template API
  phrasing_intents:
  - id: getApiV1SmsTemplatesJson
    intent: List SMS templates
    question: Which SMS templates are available for sending text messages?
  - id: postApiV1SmsTemplatesJson
    intent: Create an SMS template
    question: How do I create a new SMS template for text messages?
  - id: postApiV1SmsTemplatesTestSendJson
    intent: Send a test SMS
    question: How do I preview an SMS template before sending it?
  - id: putApiV1SmsTemplatesByTemplateUuid
    intent: Update an SMS template
    question: How do I change the content of an existing SMS template?
  phrasing_ops: 4
  slug: blueshift-sms-template-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Retrieve subscription groups and view detailed information for each subscription group.
  name: Blueshift Subscription groups API
  phrasing_intents:
  - id: getApiV1SubscriptionGroups
    intent: List all subscription groups
    question: Which subscription groups exist in my account?
  - id: getApiV1SubscriptionGroupsIndexLite
    intent: List subscription groups without metadata
    question: Is there a lightweight list of subscription groups without metadata?
  - id: getApiV1SubscriptionGroupsByUuid
    intent: Get a subscription group
    question: How do I look up a subscription group by its UUID?
  phrasing_ops: 3
  slug: blueshift-subscription-groups-api
- baseURL: https://api.getblueshift.com
  baseurl_source: declared
  description: Tags are folder-based entities that you can use to organize your resources. Each tag folder contains its own isolated set of tags.
  name: Blueshift Tags API
  phrasing_intents:
  - id: getApiV1TagContextsList
    intent: List tags and tag folders
    question: Which tags and tag folders exist in my account?
  phrasing_ops: 1
  slug: blueshift-tags-api
artifact_total: 38
asyncapis:
- description: ''
  name: Blueshift Webhooks
  slug: blueshift-webhooks
collections:
- collection_type: open
  name: Blueshift APIs
  slug: open-blueshift
common:
- group: operate
  href: https://artifacts.apis.io/blueshift/rate-limits/blueshift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blueshift-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blueshift.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/blueshift/capabilities/blueshift-capability-edges.yml
  title: Blueshift Business Capability Map
  type: CapabilityMap
  url: capabilities/blueshift-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/blueshift/overlays/blueshift-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blueshift-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/blueshift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/blueshift/security/blueshift-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blueshift-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blueshift/security/blueshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueshift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueshift.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.blueshift.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.blueshift.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.blueshift.com/reference/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.blueshift.com/docs/generate-api-keys
- group: operate
  title: ''
  type: Support
  url: https://help.blueshift.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.blueshift.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blueshift.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blueshift-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://blueshift.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://blueshift.com/request-demo/
- group: start
  title: ''
  type: Login
  url: https://app.getblueshift.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blueshift.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blueshift.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/blueshift/postman/blueshift-postman-collection.json
  title: ''
  type: Postman
  url: postman/blueshift-postman-collection.json
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blueshift.com/
- group: auth
  href: https://artifacts.apis.io/blueshift/conformance/blueshift-conformance.yml
  title: ''
  type: Compliance
  url: conformance/blueshift-conformance.yml
- group: design
  href: https://artifacts.apis.io/blueshift/conformance/blueshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blueshift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blueshift/llms/blueshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueshift-llms.txt
- group: build
  href: https://artifacts.apis.io/blueshift/packages/blueshift-packages.yml
  title: ''
  type: Packages
  url: packages/blueshift-packages.yml
- group: build
  href: https://artifacts.apis.io/blueshift/packages/blueshift-packages.yml
  title: ''
  type: SDKs
  url: packages/blueshift-packages.yml
- group: design
  href: https://artifacts.apis.io/blueshift/lifecycle/blueshift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blueshift-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/blueshift/changelog/blueshift-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blueshift-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/blueshift/plans/blueshift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blueshift-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blueshift/components/blueshift-components.yml
  title: ''
  type: Components
  url: components/blueshift-components.yml
created: '2026-08-12'
description: Blueshift is an AI-powered customer engagement and customer data platform (CDP) that unifies customer profiles, product and content catalogs, and behavioural event streams, then activates them across email, SMS, push, in-app messaging, mobile inbox, iOS Live Activities and on-site live content. Its public surface is a REST API on api.getblueshift.com (US) and api.eu.getblueshift.com (EU) covering customers, events, catalogs, segments, custom user lists, campaigns, templates, shared assets, promotions, external fetches, interest alerts, subscription groups and email validation, documented operation-by-operation with a machine-readable OpenAPI 3.0 document behind every reference page. Blueshift also runs an official OAuth 2.0 remote MCP server in public beta, and ships first-party SDKs for iOS, Android, React Native, Flutter and Cordova.
finops:
- has_sources: true
  method: derived
  name: Blueshift Finops
  primary_unit: subscription
  service_category: ''
  slug: blueshift-finops
  template: false
image: https://blueshift.com/wp-content/uploads/2025/10/web-featured-image.webp
layout: provider
mcp_servers:
- description: Blueshift operates an official hosted remote MCP server, in public beta, at https://app.getblueshift.com/mcp (US and rest of world) and https://app.eu.getblueshift.com/mcp (EU). Transport is streamabl
  name: Blueshift MCP Server
  slug: blueshift
modified: '2026-10-06'
name: Blueshift
nav: Providers
network: true
overview: 'Blueshift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Adapters API, Campaigns API, Catalog API, and 19 more. Tagged areas include Customer Data Platform, Customer Engagement, Marketing Automation, Cross-Channel Messaging, and Email.


  The Blueshift catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Blueshift''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Blueshift Plans Pricing
  plan_count: 3
  slug: blueshift-plans-pricing
- name: Blueshift Price Estimates
  plan_count: 0
  slug: blueshift-price-estimates
random_paper: 6
rate_limits:
- limit_count: 6
  name: Blueshift Rate Limits
  slug: blueshift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Blueshift API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 12
  slug: blueshift-rules
scopes:
- name: Blueshift Scopes
  scope_count: 8
  slug: blueshift-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 20.4
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.81
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 13.6
    contract_quality: 60.0
    developer_ergonomics: 68.0
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 65.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/blueshift/blueshift-2026-08-17T080647.png
security:
- kind: authentication
  name: Blueshift Authentication
  slug: blueshift-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Blueshift Domain Security
  slug: blueshift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Blueshift Trust Center
  slug: blueshift-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: Build an audience and launch a campaign against it
  slug: blueshift-build-audience-and-launch
  url: https://artifacts.apis.io/blueshift/skills/blueshift-build-audience-and-launch.md
- name: Ingest a customer profile and their behavioural events
  slug: blueshift-ingest-customer-and-event
  url: https://artifacts.apis.io/blueshift/skills/blueshift-ingest-customer-and-event.md
- name: Personalize a site or app with catalogs and live content
  slug: blueshift-personalize-with-catalogs-and-live-content
  url: https://artifacts.apis.io/blueshift/skills/blueshift-personalize-with-catalogs-and-live-content.md
- name: Trigger a transactional campaign without sending it twice
  slug: blueshift-trigger-transactional-campaign
  url: https://artifacts.apis.io/blueshift/skills/blueshift-trigger-transactional-campaign.md
slug: blueshift
tags:
- Customer Data Platform
- Customer Engagement
- Marketing Automation
- Cross-Channel Messaging
- Email
- SMS
- Push Notifications
- Segmentation
- Personalization
- Product Recommendations
- Event Tracking
- Product Catalog
- MarTech
- MCP
- Agent-Native
website: https://blueshift.com/
---
