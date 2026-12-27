---
access_model:
  confidence: high
  label: Contact sales · Campaign Manager 360 contract required
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 105
  human_in_the_loop: 0
  name: Google Campaign Manager Agentic Access
  operation_count: 218
  slug: google-campaign-manager-agentic-access
  summary_line: 218 operations · 105 acting
api_count: 49
apis:
- description: Data Transfer v2.0 provides raw, event-level reporting data from Campaign Manager 360 beyond what is available through standard reporting. Data is delivered to Google Cloud Storage as CSV files for ad
  name: Campaign Manager 360 Data Transfer v2.0
  slug: campaign-manager-360-data-transfer-v2-0
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: Manage ad configurations within campaigns. Ads define the creative content, delivery schedules, targeting rules, and placement assignments that determine how and where advertising is served to users.
  name: Google Campaign Manager Ads API
  slug: google-campaign-manager-ads-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: Manage advertising campaigns. Campaigns serve as top-level organizational containers that group ads, placements, and creatives under a single advertiser with shared start and end dates, budgets, and t
  name: Google Campaign Manager Campaigns API
  slug: google-campaign-manager-campaigns-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: Manage placements representing ad inventory on publisher sites. Placements define the size, format, pricing, and site location where ads can be served, and generate the ad tags that publishers install
  name: Google Campaign Manager Placements API
  slug: google-campaign-manager-placements-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: Create, configure, and run reports to analyze campaign performance. Reports support multiple types including standard, reach, path to conversion, cross-dimension reach, floodlight, and cross-media rea
  name: Google Campaign Manager Reports API
  slug: google-campaign-manager-reports-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Accounts API from Google Campaign Manager — 2 operation(s) for campaign manager accounts.
  name: Google Campaign Manager Campaign Manager Accounts API
  phrasing_intents:
  - id: dfareporting.accounts.list
    intent: List advertiser accounts
    question: Which advertiser accounts exist in Campaign Manager 360?
  - id: dfareporting.accounts.update
    intent: Update an existing account's settings
    question: How do I change the currency and default creative size on my Campaign Manager account?
  - id: dfareporting.accounts.patch
    intent: Partially update an account
    question: Can I rename just one account without resending the rest of its settings?
  - id: dfareporting.accounts.get
    intent: Get one advertiser account
    question: What are the settings of a single account?
  phrasing_ops: 4
  slug: google-campaign-manager-accounts-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Advertisers API from Google Campaign Manager — 2 operation(s) for campaign manager advertisers.
  name: Google Campaign Manager Campaign Manager Advertisers API
  phrasing_intents:
  - id: dfareporting.advertisers.get
    intent: Get an advertiser
    question: How do I look up one advertiser's details by ID?
  - id: dfareporting.advertisers.list
    intent: List advertisers
    question: Which advertisers are in my account?
  - id: dfareporting.advertisers.patch
    intent: Partially update an advertiser
    question: Can I change just an advertiser's status without resending the rest of its details?
  - id: dfareporting.advertisers.insert
    intent: Create an advertiser
    question: How do I create a new advertiser in my account?
  - id: dfareporting.advertisers.update
    intent: Replace an advertiser's details
    question: How do I overwrite an advertiser's name and status in one full update?
  phrasing_ops: 5
  slug: google-campaign-manager-advertisers-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Browsers API from Google Campaign Manager — 1 operation(s) for campaign manager browsers.
  name: Google Campaign Manager Campaign Manager Browsers API
  phrasing_intents:
  - id: dfareporting.browsers.list
    intent: List browsers available for targeting
    question: Which browsers can I target in Campaign Manager 360?
  phrasing_ops: 1
  slug: google-campaign-manager-browsers-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Cities API from Google Campaign Manager — 1 operation(s) for campaign manager cities.
  name: Google Campaign Manager Campaign Manager Cities API
  phrasing_intents:
  - id: dfareporting.cities.list
    intent: List cities
    question: Which cities are available in Campaign Manager 360?
  phrasing_ops: 1
  slug: google-campaign-manager-cities-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Conversions API from Google Campaign Manager — 2 operation(s) for campaign manager conversions.
  name: Google Campaign Manager Campaign Manager Conversions API
  phrasing_intents:
  - id: dfareporting.conversions.batchupdate
    intent: Update existing conversions
    question: How do I update conversions that were already recorded?
  - id: dfareporting.conversions.batchinsert
    intent: Insert new conversions
    question: How do I record new conversions from my site?
  phrasing_ops: 2
  slug: google-campaign-manager-conversions-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Countries API from Google Campaign Manager — 2 operation(s) for campaign manager countries.
  name: Google Campaign Manager Campaign Manager Countries API
  phrasing_intents:
  - id: dfareporting.countries.list
    intent: List countries
    question: Which countries can I target in Campaign Manager 360?
  - id: dfareporting.countries.get
    intent: Get a country
    question: How do I look up one country by ID?
  phrasing_ops: 2
  slug: google-campaign-manager-countries-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Creatives API from Google Campaign Manager — 2 operation(s) for campaign manager creatives.
  name: Google Campaign Manager Campaign Manager Creatives API
  phrasing_intents:
  - id: dfareporting.creatives.update
    intent: Update a creative
    question: How do I change the HTML code of an existing creative?
  - id: dfareporting.creatives.insert
    intent: Create a creative
    question: How do I upload a new banner or video creative?
  - id: dfareporting.creatives.list
    intent: List creatives
    question: Which creatives are currently active in my account?
  - id: dfareporting.creatives.patch
    intent: Update a creative
    question: Can I change the HTML code of an existing creative?
  - id: dfareporting.creatives.get
    intent: Get a creative
    question: What type and size is a given creative?
  phrasing_ops: 5
  slug: google-campaign-manager-creatives-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Files API from Google Campaign Manager — 2 operation(s) for campaign manager files.
  name: Google Campaign Manager Campaign Manager Files API
  phrasing_intents:
  - id: dfareporting.files.get
    intent: Download a report file
    question: How do I download a specific file from a Campaign Manager report?
  - id: dfareporting.files.list
    intent: List report files for a user profile
    question: Which report files have been generated for my user profile?
  phrasing_ops: 2
  slug: google-campaign-manager-files-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Languages API from Google Campaign Manager — 1 operation(s) for campaign manager languages.
  name: Google Campaign Manager Campaign Manager Languages API
  phrasing_intents:
  - id: dfareporting.languages.list
    intent: List languages available for targeting
    question: Which languages can I target in Campaign Manager 360?
  phrasing_ops: 1
  slug: google-campaign-manager-languages-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Metros API from Google Campaign Manager — 1 operation(s) for campaign manager metros.
  name: Google Campaign Manager Campaign Manager Metros API
  phrasing_intents:
  - id: dfareporting.metros.list
    intent: List metros
    question: What metros are available for targeting in Campaign Manager?
  phrasing_ops: 1
  slug: google-campaign-manager-metros-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Regions API from Google Campaign Manager — 1 operation(s) for campaign manager regions.
  name: Google Campaign Manager Campaign Manager Regions API
  phrasing_intents:
  - id: dfareporting.regions.list
    intent: List regions
    question: Which regions can I target in Campaign Manager 360?
  phrasing_ops: 1
  slug: google-campaign-manager-regions-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Sites API from Google Campaign Manager — 2 operation(s) for campaign manager sites.
  name: Google Campaign Manager Campaign Manager Sites API
  phrasing_intents:
  - id: dfareporting.sites.list
    intent: List publisher sites
    question: Which publisher sites are set up in Campaign Manager 360?
  - id: dfareporting.sites.insert
    intent: Create a publisher site
    question: How do I add a new publisher site?
  - id: dfareporting.sites.update
    intent: Replace a publisher site
    question: How do I change the name of an existing publisher site?
  - id: dfareporting.sites.patch
    intent: Partially update a publisher site
    question: Can I change just the name of a publisher site without resending the rest?
  - id: dfareporting.sites.get
    intent: Get one publisher site
    question: What are the details of a single publisher site?
  phrasing_ops: 5
  slug: google-campaign-manager-sites-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Sizes API from Google Campaign Manager — 2 operation(s) for campaign manager sizes.
  name: Google Campaign Manager Campaign Manager Sizes API
  phrasing_intents:
  - id: dfareporting.sizes.list
    intent: List creative sizes
    question: Which creative sizes are available in Campaign Manager?
  - id: dfareporting.sizes.insert
    intent: Add a creative size
    question: How do I add a custom creative size?
  - id: dfareporting.sizes.get
    intent: Get a creative size
    question: How do I look up one creative size by ID?
  phrasing_ops: 3
  slug: google-campaign-manager-sizes-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Campaign Manager Subaccounts API from Google Campaign Manager — 2 operation(s) for campaign manager subaccounts.
  name: Google Campaign Manager Campaign Manager Subaccounts API
  phrasing_intents:
  - id: dfareporting.subaccounts.list
    intent: List subaccounts
    question: Which subaccounts exist under my account?
  - id: dfareporting.subaccounts.insert
    intent: Create a subaccount
    question: How do I create a new subaccount?
  - id: dfareporting.subaccounts.patch
    intent: Partially update a subaccount
    question: Can I change just one field of a subaccount without resending the rest?
  - id: dfareporting.subaccounts.update
    intent: Update a subaccount
    question: How do I rename an existing subaccount?
  - id: dfareporting.subaccounts.get
    intent: Get one subaccount
    question: What are the details of a single subaccount?
  phrasing_ops: 5
  slug: google-campaign-manager-subaccounts-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The AccountActiveAdSummaries API from Google Campaign Manager — 1 operation(s) for accountactiveadsummaries.
  name: Google Campaign Manager Account Active Ad Summaries API
  phrasing_intents:
  - id: dfareporting.accountActiveAdSummaries.get
    intent: Get an account's active ad summary
    question: How many active ads does my account have?
  phrasing_ops: 1
  slug: google-campaign-manager-accountactiveadsummaries-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The AccountPermissionGroups API from Google Campaign Manager — 2 operation(s) for accountpermissiongroups.
  name: Google Campaign Manager Account Permission Groups API
  phrasing_intents:
  - id: dfareporting.accountPermissionGroups.get
    intent: Get an account permission group
    question: How do I look up one account permission group by ID?
  - id: dfareporting.accountPermissionGroups.list
    intent: List account permission groups
    question: Which permission groups exist in my account?
  phrasing_ops: 2
  slug: google-campaign-manager-accountpermissiongroups-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The AccountPermissions API from Google Campaign Manager — 2 operation(s) for accountpermissions.
  name: Google Campaign Manager Account Permissions API
  phrasing_intents:
  - id: dfareporting.accountPermissions.list
    intent: List account permissions
    question: Which account permissions exist in Campaign Manager 360?
  - id: dfareporting.accountPermissions.get
    intent: Get an account permission
    question: What does a single account permission allow?
  phrasing_ops: 2
  slug: google-campaign-manager-accountpermissions-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The AccountUserProfiles API from Google Campaign Manager — 2 operation(s) for accountuserprofiles.
  name: Google Campaign Manager Account User Profiles API
  phrasing_intents:
  - id: dfareporting.accountUserProfiles.patch
    intent: Partially update an account user profile
    question: Can I change just one field of a user profile without resending the rest?
  - id: dfareporting.accountUserProfiles.update
    intent: Replace an account user profile
    question: How do I change an existing user profile's role or email?
  - id: dfareporting.accountUserProfiles.insert
    intent: Add a user profile to an account
    question: How do I add a new user to my account?
  - id: dfareporting.accountUserProfiles.list
    intent: List account user profiles
    question: Which users have access to my Campaign Manager account?
  - id: dfareporting.accountUserProfiles.get
    intent: Get an account user profile
    question: What role and email does a specific user profile have?
  phrasing_ops: 5
  slug: google-campaign-manager-accountuserprofiles-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The AdvertiserGroups API from Google Campaign Manager — 2 operation(s) for advertisergroups.
  name: Google Campaign Manager Advertiser Groups API
  phrasing_intents:
  - id: dfareporting.advertiserGroups.insert
    intent: Create an advertiser group
    question: How do I group advertisers together?
  - id: dfareporting.advertiserGroups.update
    intent: Replace an advertiser group
    question: How do I rename an existing advertiser group?
  - id: dfareporting.advertiserGroups.list
    intent: List advertiser groups
    question: Which advertiser groups exist in my account?
  - id: dfareporting.advertiserGroups.patch
    intent: Partially update an advertiser group
    question: Can I change just one field of an advertiser group without sending the whole thing?
  - id: dfareporting.advertiserGroups.get
    intent: Get an advertiser group
    question: What are the details of one advertiser group?
  - id: dfareporting.advertiserGroups.delete
    intent: Delete an advertiser group
    question: How do I delete an advertiser group?
  phrasing_ops: 6
  slug: google-campaign-manager-advertisergroups-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The AdvertiserInvoices API from Google Campaign Manager — 1 operation(s) for advertiserinvoices.
  name: Google Campaign Manager Advertiser Invoices API
  phrasing_intents:
  - id: dfareporting.advertiserInvoices.list
    intent: List an advertiser's invoices for a month
    question: What invoices has an advertiser been charged for a given month?
  phrasing_ops: 1
  slug: google-campaign-manager-advertiserinvoices-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The AdvertiserLandingPages API from Google Campaign Manager — 2 operation(s) for advertiserlandingpages.
  name: Google Campaign Manager Advertiser Landing Pages API
  phrasing_intents:
  - id: dfareporting.advertiserLandingPages.get
    intent: Get an advertiser landing page
    question: What URL and deep links does a specific landing page have?
  - id: dfareporting.advertiserLandingPages.patch
    intent: Update a landing page
    question: Can I change the name of an existing landing page without resending everything?
  - id: dfareporting.advertiserLandingPages.update
    intent: Replace an advertiser landing page
    question: How do I change the URL of a landing page I already created?
  - id: dfareporting.advertiserLandingPages.insert
    intent: Add a landing page
    question: How do I add a new landing page for an advertiser?
  - id: dfareporting.advertiserLandingPages.list
    intent: List advertiser landing pages
    question: Which landing pages are set up for a specific advertiser?
  phrasing_ops: 5
  slug: google-campaign-manager-advertiserlandingpages-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The BillingAssignments API from Google Campaign Manager — 1 operation(s) for billingassignments.
  name: Google Campaign Manager Billing Assignments API
  phrasing_intents:
  - id: dfareporting.billingAssignments.list
    intent: List billing assignments
    question: Which advertisers and campaigns are assigned to a billing profile?
  - id: dfareporting.billingAssignments.insert
    intent: Assign an advertiser or campaign to a billing profile
    question: How do I bill an advertiser's campaigns to its billing profile?
  phrasing_ops: 2
  slug: google-campaign-manager-billingassignments-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The BillingRates API from Google Campaign Manager — 1 operation(s) for billingrates.
  name: Google Campaign Manager Billing Rates API
  phrasing_intents:
  - id: dfareporting.billingRates.list
    intent: List billing rates for a profile
    question: What billing rates are set up for a given billing profile?
  phrasing_ops: 1
  slug: google-campaign-manager-billingrates-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The CampaignCreativeAssociations API from Google Campaign Manager — 1 operation(s) for campaigncreativeassociations.
  name: Google Campaign Manager Campaign Creative Associations API
  phrasing_intents:
  - id: dfareporting.campaignCreativeAssociations.insert
    intent: Associate a creative with a campaign
    question: How do I attach a creative to a campaign?
  - id: dfareporting.campaignCreativeAssociations.list
    intent: List creatives associated with a campaign
    question: Which creatives are linked to a given campaign?
  phrasing_ops: 2
  slug: google-campaign-manager-campaigncreativeassociations-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The ChangeLogs API from Google Campaign Manager — 2 operation(s) for changelogs.
  name: Google Campaign Manager Change Logs API
  phrasing_intents:
  - id: dfareporting.changeLogs.get
    intent: Get one change log
    question: How do I see the details of a single change log?
  - id: dfareporting.changeLogs.list
    intent: List change logs
    question: Who changed what in Campaign Manager over a date range?
  phrasing_ops: 2
  slug: google-campaign-manager-changelogs-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The ConnectionTypes API from Google Campaign Manager — 2 operation(s) for connectiontypes.
  name: Google Campaign Manager Connection Types API
  phrasing_intents:
  - id: dfareporting.connectionTypes.get
    intent: Get a connection type
    question: What are the details of one connection type in Campaign Manager 360?
  - id: dfareporting.connectionTypes.list
    intent: List connection types
    question: Which connection types are available in Campaign Manager 360?
  phrasing_ops: 2
  slug: google-campaign-manager-connectiontypes-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The ContentCategories API from Google Campaign Manager — 2 operation(s) for contentcategories.
  name: Google Campaign Manager Content Categories API
  phrasing_intents:
  - id: dfareporting.contentCategories.update
    intent: Replace a content category
    question: How do I rename an existing content category?
  - id: dfareporting.contentCategories.insert
    intent: Create a content category
    question: How do I add a new content category for filtering ads?
  - id: dfareporting.contentCategories.patch
    intent: Rename an existing content category
    question: Can I change just the name of a content category without resending the rest?
  - id: dfareporting.contentCategories.list
    intent: List content categories
    question: Which content categories are set up in my Campaign Manager account?
  - id: dfareporting.contentCategories.get
    intent: Get one content category
    question: What name and ID does a specific content category have?
  - id: dfareporting.contentCategories.delete
    intent: Delete a content category
    question: How do I remove a content category I no longer use?
  phrasing_ops: 6
  slug: google-campaign-manager-contentcategories-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The CreativeAssets API from Google Campaign Manager — 1 operation(s) for creativeassets.
  name: Google Campaign Manager Creative Assets API
  phrasing_intents:
  - id: dfareporting.creativeAssets.insert
    intent: Upload a creative asset
    question: How do I upload a new creative asset for a creative?
  phrasing_ops: 1
  slug: google-campaign-manager-creativeassets-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The CreativeFields API from Google Campaign Manager — 2 operation(s) for creativefields.
  name: Google Campaign Manager Creative Fields API
  phrasing_intents:
  - id: dfareporting.creativeFields.insert
    intent: Create a creative field
    question: How do I add a new creative field for an advertiser?
  - id: dfareporting.creativeFields.list
    intent: List creative fields
    question: Which creative fields exist in my Campaign Manager 360 account?
  - id: dfareporting.creativeFields.update
    intent: Replace a creative field
    question: How do I overwrite a creative field's name in Campaign Manager 360?
  - id: dfareporting.creativeFields.patch
    intent: Update a creative field
    question: Can I rename just one creative field without resending the rest?
  - id: dfareporting.creativeFields.get
    intent: Get a creative field
    question: What advertiser and name does a given creative field have?
  - id: dfareporting.creativeFields.delete
    intent: Delete a creative field
    question: How do I delete a creative field I no longer use?
  phrasing_ops: 6
  slug: google-campaign-manager-creativefields-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The CreativeFieldValues API from Google Campaign Manager — 2 operation(s) for creativefieldvalues.
  name: Google Campaign Manager Creative Field Values API
  phrasing_intents:
  - id: dfareporting.creativeFieldValues.insert
    intent: Add a creative field value
    question: How do I add a new value to a creative field?
  - id: dfareporting.creativeFieldValues.update
    intent: Replace a creative field value
    question: How do I change an existing creative field value?
  - id: dfareporting.creativeFieldValues.list
    intent: List creative field values
    question: What values are defined for a creative field?
  - id: dfareporting.creativeFieldValues.patch
    intent: Change part of a creative field value
    question: Can I change just the value of a creative field value without resending the rest?
  - id: dfareporting.creativeFieldValues.delete
    intent: Delete a creative field value
    question: How do I remove a value from a creative field?
  - id: dfareporting.creativeFieldValues.get
    intent: Get one creative field value
    question: What value is stored for a given creative field value ID?
  phrasing_ops: 6
  slug: google-campaign-manager-creativefieldvalues-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The CreativeGroups API from Google Campaign Manager — 2 operation(s) for creativegroups.
  name: Google Campaign Manager Creative Groups API
  phrasing_intents:
  - id: dfareporting.creativeGroups.patch
    intent: Change a creative group
    question: Can I rename just one creative group without resending the rest?
  - id: dfareporting.creativeGroups.update
    intent: Replace a creative group
    question: How do I rename an existing creative group?
  - id: dfareporting.creativeGroups.insert
    intent: Create a creative group
    question: How do I create a new creative group for an advertiser?
  - id: dfareporting.creativeGroups.list
    intent: List creative groups
    question: Which creative groups exist in my Campaign Manager 360 account?
  - id: dfareporting.creativeGroups.get
    intent: Get a creative group
    question: What advertiser and name does one creative group have?
  phrasing_ops: 5
  slug: google-campaign-manager-creativegroups-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The DimensionValues API from Google Campaign Manager — 1 operation(s) for dimensionvalues.
  name: Google Campaign Manager Dimension Values API
  phrasing_intents:
  - id: dfareporting.dimensionValues.query
    intent: List values of a report dimension
    question: What values of a report dimension are available for a date range?
  phrasing_ops: 1
  slug: google-campaign-manager-dimensionvalues-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The DirectorySites API from Google Campaign Manager — 2 operation(s) for directorysites.
  name: Google Campaign Manager Directory Sites API
  phrasing_intents:
  - id: dfareporting.directorySites.get
    intent: Get a directory site
    question: How do I look up one directory site by ID?
  - id: dfareporting.directorySites.list
    intent: List directory sites
    question: Which directory sites accept publisher-paid placements?
  - id: dfareporting.directorySites.insert
    intent: Create a directory site
    question: How do I add a new directory site for a publisher?
  phrasing_ops: 3
  slug: google-campaign-manager-directorysites-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The DynamicFeeds API from Google Campaign Manager — 3 operation(s) for dynamicfeeds.
  name: Google Campaign Manager Dynamic Feeds API
  phrasing_intents:
  - id: dfareporting.dynamicFeeds.update
    intent: Update a Studio dynamic feed
    question: Can I edit a Studio dynamic feed after creating it?
  - id: dfareporting.dynamicFeeds.insert
    intent: Create a dynamic feed
    question: How do I upload a new feed for dynamic creative?
  - id: dfareporting.dynamicFeeds.retransform
    intent: Retransform a draft dynamic feed
    question: Can I reprocess a draft feed after fixing its source file?
  - id: dfareporting.dynamicFeeds.get
    intent: Get a dynamic feed
    question: What is the schedule of a given dynamic feed?
  phrasing_ops: 4
  slug: google-campaign-manager-dynamicfeeds-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The DynamicProfiles API from Google Campaign Manager — 4 operation(s) for dynamicprofiles.
  name: Google Campaign Manager Dynamic Profiles API
  phrasing_intents:
  - id: dfareporting.dynamicProfiles.get
    intent: Get a dynamic profile
    question: How do I look up a dynamic profile by ID?
  - id: dfareporting.dynamicProfiles.publish
    intent: Publish a dynamic profile
    question: How do I publish a dynamic profile so it can be used?
  - id: dfareporting.dynamicProfiles.generateCode
    intent: Generate code for a dynamic profile
    question: How do I get the tracking code for a dynamic profile?
  - id: dfareporting.dynamicProfiles.insert
    intent: Create a dynamic profile
    question: How do I create a new dynamic profile for an advertiser?
  - id: dfareporting.dynamicProfiles.update
    intent: Update a dynamic profile
    question: How do I change the description of an existing dynamic profile?
  phrasing_ops: 5
  slug: google-campaign-manager-dynamicprofiles-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The DynamicTargetingKeys API from Google Campaign Manager — 2 operation(s) for dynamictargetingkeys.
  name: Google Campaign Manager Dynamic Targeting Keys API
  phrasing_intents:
  - id: dfareporting.dynamicTargetingKeys.insert
    intent: Insert a dynamic targeting key
    question: How do I create a dynamic targeting key for my ads?
  - id: dfareporting.dynamicTargetingKeys.list
    intent: List dynamic targeting keys
    question: Which dynamic targeting keys exist in my Campaign Manager account?
  - id: dfareporting.dynamicTargetingKeys.delete
    intent: Delete a dynamic targeting key
    question: How do I remove a dynamic targeting key I no longer need in Campaign Manager 360?
  phrasing_ops: 3
  slug: google-campaign-manager-dynamictargetingkeys-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The EventTags API from Google Campaign Manager — 2 operation(s) for eventtags.
  name: Google Campaign Manager Event Tags API
  phrasing_intents:
  - id: dfareporting.eventTags.delete
    intent: Delete an event tag
    question: How do I remove an event tag I no longer use?
  - id: dfareporting.eventTags.get
    intent: Get an event tag
    question: How do I look up one event tag by ID?
  - id: dfareporting.eventTags.list
    intent: List event tags
    question: Which event tags are set up for an advertiser?
  - id: dfareporting.eventTags.insert
    intent: Create a new event tag
    question: How do I add a new tracking pixel or URL as an event tag on a campaign?
  - id: dfareporting.eventTags.patch
    intent: Partially update an event tag
    question: Can I change just the URL of an existing event tag?
  - id: dfareporting.eventTags.update
    intent: Replace an event tag
    question: How do I overwrite an existing event tag with a new URL?
  phrasing_ops: 6
  slug: google-campaign-manager-eventtags-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The FloodlightActivities API from Google Campaign Manager — 3 operation(s) for floodlightactivities.
  name: Google Campaign Manager Floodlight Activities API
  phrasing_intents:
  - id: dfareporting.floodlightActivities.generatetag
    intent: Generate a tag for a Floodlight activity
    question: How do I get the tracking tag for a Floodlight activity?
  - id: dfareporting.floodlightActivities.patch
    intent: Partially update a Floodlight activity
    question: Can I change just the status of a Floodlight activity without resending the rest?
  - id: dfareporting.floodlightActivities.list
    intent: List Floodlight activities with filters
    question: Which Floodlight conversion tracking tags are set up in Campaign Manager?
  - id: dfareporting.floodlightActivities.update
    intent: Replace a Floodlight activity
    question: How do I overwrite a Floodlight activity's settings?
  - id: dfareporting.floodlightActivities.insert
    intent: Create a Floodlight activity
    question: How do I add a new Floodlight activity for conversion tracking?
  - id: dfareporting.floodlightActivities.delete
    intent: Delete a Floodlight activity
    question: How do I remove a Floodlight activity I no longer use?
  - id: dfareporting.floodlightActivities.get
    intent: Get one Floodlight activity
    question: What settings does a specific Floodlight activity have?
  phrasing_ops: 7
  slug: google-campaign-manager-floodlightactivities-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The FloodlightActivityGroups API from Google Campaign Manager — 2 operation(s) for floodlightactivitygroups.
  name: Google Campaign Manager Floodlight Activity Groups API
  phrasing_intents:
  - id: dfareporting.floodlightActivityGroups.patch
    intent: Partially update a Floodlight activity group
    question: Can I change just the tag string on a Floodlight activity group without resending everything?
  - id: dfareporting.floodlightActivityGroups.update
    intent: Update an existing Floodlight activity group
    question: Can I rename a Floodlight activity group that already exists?
  - id: dfareporting.floodlightActivityGroups.insert
    intent: Create a Floodlight activity group
    question: How do I create a new Floodlight activity group for an advertiser?
  - id: dfareporting.floodlightActivityGroups.list
    intent: List Floodlight activity groups
    question: Which Floodlight activity groups exist for an advertiser?
  - id: dfareporting.floodlightActivityGroups.get
    intent: Get a Floodlight activity group
    question: What tag string does a specific Floodlight activity group use?
  phrasing_ops: 5
  slug: google-campaign-manager-floodlightactivitygroups-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The FloodlightConfigurations API from Google Campaign Manager — 2 operation(s) for floodlightconfigurations.
  name: Google Campaign Manager Floodlight Configurations API
  phrasing_intents:
  - id: dfareporting.floodlightConfigurations.list
    intent: List Floodlight configurations
    question: Which Floodlight configurations exist in my Campaign Manager 360 account?
  - id: dfareporting.floodlightConfigurations.update
    intent: Update a Floodlight configuration
    question: Can I change the lookback window on an existing Floodlight configuration?
  - id: dfareporting.floodlightConfigurations.patch
    intent: Update a Floodlight configuration
    question: Can I change just the exposure-to-conversion setting on a Floodlight configuration?
  - id: dfareporting.floodlightConfigurations.get
    intent: Get a Floodlight configuration
    question: What are the settings of one Floodlight configuration?
  phrasing_ops: 4
  slug: google-campaign-manager-floodlightconfigurations-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The MobileCarriers API from Google Campaign Manager — 2 operation(s) for mobilecarriers.
  name: Google Campaign Manager Mobile Carriers API
  phrasing_intents:
  - id: dfareporting.mobileCarriers.list
    intent: List mobile carriers
    question: Which mobile carriers can I target in Campaign Manager 360?
  - id: dfareporting.mobileCarriers.get
    intent: Get a mobile carrier
    question: How do I look up one mobile carrier by ID?
  phrasing_ops: 2
  slug: google-campaign-manager-mobilecarriers-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The OperatingSystems API from Google Campaign Manager — 2 operation(s) for operatingsystems.
  name: Google Campaign Manager Operating Systems API
  phrasing_intents:
  - id: dfareporting.operatingSystems.list
    intent: List operating systems
    question: Which operating systems can I target in Campaign Manager 360?
  - id: dfareporting.operatingSystems.get
    intent: Get an operating system
    question: How do I look up one operating system by DART ID?
  phrasing_ops: 2
  slug: google-campaign-manager-operatingsystems-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The OperatingSystemVersions API from Google Campaign Manager — 2 operation(s) for operatingsystemversions.
  name: Google Campaign Manager Operating System Versions API
  phrasing_intents:
  - id: dfareporting.operatingSystemVersions.get
    intent: Get an operating system version
    question: What is the name of a specific operating system version?
  - id: dfareporting.operatingSystemVersions.list
    intent: List operating system versions
    question: Which operating system versions are available for user profile targeting?
  phrasing_ops: 2
  slug: google-campaign-manager-operatingsystemversions-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The PlacementGroups API from Google Campaign Manager — 2 operation(s) for placementgroups.
  name: Google Campaign Manager Placement Groups API
  phrasing_intents:
  - id: dfareporting.placementGroups.get
    intent: Get a placement group
    question: How do I look up one placement group by ID?
  - id: dfareporting.placementGroups.patch
    intent: Partially update a placement group
    question: Can I change just the name of a placement group without resending everything?
  - id: dfareporting.placementGroups.list
    intent: List and filter placement groups
    question: How do I list placement groups within an advertiser in Campaign Manager 360?
  - id: dfareporting.placementGroups.insert
    intent: Create a placement group
    question: How do I create a new placement group for a campaign?
  - id: dfareporting.placementGroups.update
    intent: Replace a placement group
    question: How do I overwrite an existing placement group's settings?
  phrasing_ops: 5
  slug: google-campaign-manager-placementgroups-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The PlacementStrategies API from Google Campaign Manager — 2 operation(s) for placementstrategies.
  name: Google Campaign Manager Placement Strategies API
  phrasing_intents:
  - id: dfareporting.placementStrategies.delete
    intent: Delete a placement strategy
    question: How do I delete a placement strategy?
  - id: dfareporting.placementStrategies.get
    intent: Get a placement strategy
    question: How do I look up one placement strategy by ID?
  - id: dfareporting.placementStrategies.list
    intent: List placement strategies
    question: Which placement strategies exist in my account?
  - id: dfareporting.placementStrategies.insert
    intent: Create a placement strategy
    question: How do I create a new placement strategy?
  - id: dfareporting.placementStrategies.update
    intent: Replace a placement strategy
    question: How do I overwrite a placement strategy's name?
  - id: dfareporting.placementStrategies.patch
    intent: Update a placement strategy
    question: Can I change just the name of a placement strategy?
  phrasing_ops: 6
  slug: google-campaign-manager-placementstrategies-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The PlatformTypes API from Google Campaign Manager — 2 operation(s) for platformtypes.
  name: Google Campaign Manager Platform Types API
  phrasing_intents:
  - id: dfareporting.platformTypes.get
    intent: Get a platform type
    question: What details are stored for one platform type?
  - id: dfareporting.platformTypes.list
    intent: List platform types
    question: Which platform types are available for reporting?
  phrasing_ops: 2
  slug: google-campaign-manager-platformtypes-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The PostalCodes API from Google Campaign Manager — 2 operation(s) for postalcodes.
  name: Google Campaign Manager Postal Codes API
  phrasing_intents:
  - id: dfareporting.postalCodes.get
    intent: Get a postal code
    question: What are the details of one postal code in Campaign Manager 360?
  - id: dfareporting.postalCodes.list
    intent: List postal codes
    question: Which postal codes are available in my Campaign Manager 360 user profile?
  phrasing_ops: 2
  slug: google-campaign-manager-postalcodes-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The RemarketingLists API from Google Campaign Manager — 2 operation(s) for remarketinglists.
  name: Google Campaign Manager Remarketing Lists API
  phrasing_intents:
  - id: dfareporting.remarketingLists.get
    intent: Get a remarketing list
    question: How do I look up one remarketing list by ID?
  - id: dfareporting.remarketingLists.update
    intent: Replace a remarketing list
    question: How do I overwrite a remarketing list's name and description?
  - id: dfareporting.remarketingLists.patch
    intent: Partially update a remarketing list
    question: Can I deactivate a remarketing list without resending the whole object?
  - id: dfareporting.remarketingLists.insert
    intent: Create a remarketing list
    question: How do I create a new remarketing list for an advertiser?
  - id: dfareporting.remarketingLists.list
    intent: List an advertiser's remarketing lists
    question: Which remarketing lists exist for an advertiser?
  phrasing_ops: 5
  slug: google-campaign-manager-remarketinglists-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The RemarketingListShares API from Google Campaign Manager — 2 operation(s) for remarketinglistshares.
  name: Google Campaign Manager Remarketing List Shares API
  phrasing_intents:
  - id: dfareporting.remarketingListShares.update
    intent: Update a remarketing list share
    question: How do I change which advertisers a remarketing list is shared with?
  - id: dfareporting.remarketingListShares.patch
    intent: Partially update a remarketing list share
    question: Can I add one advertiser to a remarketing list share without resending the others?
  - id: dfareporting.remarketingListShares.get
    intent: Get a remarketing list share
    question: Which advertisers is a particular remarketing list shared with?
  phrasing_ops: 3
  slug: google-campaign-manager-remarketinglistshares-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The ReportData API from Google Campaign Manager — 1 operation(s) for reportdata.
  name: Google Campaign Manager Report Data API
  phrasing_intents:
  - id: dfareporting.reportData.query
    intent: Run an ad-hoc report query
    question: How do I pull raw report data for a date range?
  phrasing_ops: 1
  slug: google-campaign-manager-reportdata-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The StudioCreativeAssets API from Google Campaign Manager — 1 operation(s) for studiocreativeassets.
  name: Google Campaign Manager Studio Creative Assets API
  phrasing_intents:
  - id: dfareporting.studioCreativeAssets.insert
    intent: Upload a studio creative asset
    question: How do I upload a video or image asset for a studio creative?
  phrasing_ops: 1
  slug: google-campaign-manager-studiocreativeassets-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The StudioCreatives API from Google Campaign Manager — 3 operation(s) for studiocreatives.
  name: Google Campaign Manager Studio Creatives API
  phrasing_intents:
  - id: dfareporting.studioCreatives.get
    intent: Get a studio creative
    question: How do I look up a studio creative by ID?
  - id: dfareporting.studioCreatives.insert
    intent: Create a studio creative
    question: How do I upload a new studio creative?
  - id: dfareporting.studioCreatives.publish
    intent: Publish a studio creative
    question: How do I publish a studio creative so it can serve?
  phrasing_ops: 3
  slug: google-campaign-manager-studiocreatives-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The TargetableRemarketingLists API from Google Campaign Manager — 2 operation(s) for targetableremarketinglists.
  name: Google Campaign Manager Targetable Remarketing Lists API
  phrasing_intents:
  - id: dfareporting.targetableRemarketingLists.list
    intent: List targetable remarketing lists for an advertiser
    question: Which remarketing lists can an advertiser target in Campaign Manager 360?
  - id: dfareporting.targetableRemarketingLists.get
    intent: Get one audience available for targeting
    question: What are the settings of one audience I can target?
  phrasing_ops: 2
  slug: google-campaign-manager-targetableremarketinglists-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The TargetingTemplates API from Google Campaign Manager — 2 operation(s) for targetingtemplates.
  name: Google Campaign Manager Targeting Templates API
  phrasing_intents:
  - id: dfareporting.targetingTemplates.list
    intent: List targeting templates
    question: Which targeting templates exist in my account?
  - id: dfareporting.targetingTemplates.patch
    intent: Edit some fields of a targeting template
    question: Can I partially update a targeting template without resending the whole object?
  - id: dfareporting.targetingTemplates.insert
    intent: Create a targeting template
    question: How do I save a set of targeting settings as a reusable template?
  - id: dfareporting.targetingTemplates.update
    intent: Replace a targeting template
    question: How do I overwrite an existing targeting template with new settings?
  - id: dfareporting.targetingTemplates.get
    intent: Get one targeting template
    question: How do I view the settings of one targeting template?
  phrasing_ops: 5
  slug: google-campaign-manager-targetingtemplates-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The TvCampaignDetails API from Google Campaign Manager — 1 operation(s) for tvcampaigndetails.
  name: Google Campaign Manager Tv Campaign Details API
  phrasing_intents:
  - id: dfareporting.tvCampaignDetails.get
    intent: Get a TV campaign's details by ID
    question: How do I look up the details of a TV campaign by its ID in Campaign Manager 360?
  phrasing_ops: 1
  slug: google-campaign-manager-tvcampaigndetails-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The TvCampaignSummaries API from Google Campaign Manager — 1 operation(s) for tvcampaignsummaries.
  name: Google Campaign Manager Tv Campaign Summaries API
  phrasing_intents:
  - id: dfareporting.tvCampaignSummaries.list
    intent: List TV campaign summaries by name
    question: How do I find TV campaign summaries whose name contains a certain word?
  phrasing_ops: 1
  slug: google-campaign-manager-tvcampaignsummaries-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The UserRolePermissionGroups API from Google Campaign Manager — 2 operation(s) for userrolepermissiongroups.
  name: Google Campaign Manager User Role Permission Groups API
  phrasing_intents:
  - id: dfareporting.userRolePermissionGroups.list
    intent: List user role permission groups
    question: Which user role permission groups are available in Campaign Manager 360?
  - id: dfareporting.userRolePermissionGroups.get
    intent: Get a user role permission group
    question: What permissions does one user role permission group grant?
  phrasing_ops: 2
  slug: google-campaign-manager-userrolepermissiongroups-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The UserRolePermissions API from Google Campaign Manager — 2 operation(s) for userrolepermissions.
  name: Google Campaign Manager User Role Permissions API
  phrasing_intents:
  - id: dfareporting.userRolePermissions.list
    intent: List user role permissions
    question: Which permissions can a user role have in Campaign Manager?
  - id: dfareporting.userRolePermissions.get
    intent: Get one user role permission
    question: What does a single user role permission allow?
  phrasing_ops: 2
  slug: google-campaign-manager-userrolepermissions-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The UserRoles API from Google Campaign Manager — 2 operation(s) for userroles.
  name: Google Campaign Manager User Roles API
  phrasing_intents:
  - id: dfareporting.userRoles.get
    intent: Get a user role
    question: What permissions are granted by a particular user role?
  - id: dfareporting.userRoles.delete
    intent: Delete a user role
    question: How do I remove a user role I no longer need?
  - id: dfareporting.userRoles.insert
    intent: Create a user role
    question: How do I create a new user role with a set of permissions?
  - id: dfareporting.userRoles.update
    intent: Replace a user role's permissions
    question: How do I change the permissions on an existing user role?
  - id: dfareporting.userRoles.list
    intent: List user roles
    question: Which user roles exist in my account?
  - id: dfareporting.userRoles.patch
    intent: Change a user role's permissions
    question: Can I change just the permissions on a user role without resending the rest?
  phrasing_ops: 6
  slug: google-campaign-manager-userroles-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The VideoFormats API from Google Campaign Manager — 2 operation(s) for videoformats.
  name: Google Campaign Manager Video Formats API
  phrasing_intents:
  - id: dfareporting.videoFormats.list
    intent: List video formats
    question: Which video formats can I serve in Campaign Manager 360?
  - id: dfareporting.videoFormats.get
    intent: Get a video format
    question: How do I look up one video format by ID?
  phrasing_ops: 2
  slug: google-campaign-manager-videoformats-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Billing Profiles API from Google Campaign Manager — 2 operation(s) for billing profiles.
  name: Google Campaign Manager Billing Profiles API
  phrasing_intents:
  - id: dfareporting.billingProfiles.update
    intent: Update a billing profile
    question: How do I change the name of a billing profile?
  - id: dfareporting.billingProfiles.list
    intent: List billing profiles
    question: Which billing profiles exist in my Campaign Manager 360 account?
  - id: dfareporting.billingProfiles.get
    intent: Get a billing profile
    question: What are the details of one billing profile?
  phrasing_ops: 3
  slug: google-campaign-manager-billing-profiles-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The Mobile Apps API from Google Campaign Manager — 2 operation(s) for mobile apps.
  name: Google Campaign Manager Mobile Apps API
  phrasing_intents:
  - id: dfareporting.mobileApps.list
    intent: List mobile apps available for mobile targeting
    question: Which mobile apps can I target in Campaign Manager 360?
  - id: dfareporting.mobileApps.get
    intent: Get a mobile app by ID
    question: How do I look up one mobile app by its ID?
  phrasing_ops: 2
  slug: google-campaign-manager-mobile-apps-api
- baseURL: https://dfareporting.googleapis.com
  baseurl_source: declared
  description: The User Profiles API from Google Campaign Manager — 2 operation(s) for user profiles.
  name: Google Campaign Manager User Profiles API
  phrasing_intents:
  - id: dfareporting.userProfiles.list
    intent: List user profiles
    question: Which user profiles exist in Campaign Manager 360?
  - id: dfareporting.userProfiles.get
    intent: Get a user profile
    question: How do I look up one user profile by ID?
  phrasing_ops: 2
  slug: google-campaign-manager-user-profiles-api
artifact_total: 404
collections:
- collection_type: open
  name: Google Campaign Manager Campaign Manager 360 Ads API
  slug: open-google-campaign-manager-ads-api
- collection_type: open
  name: Google Campaign Manager Campaign Manager 360 Ads Campaigns API
  slug: open-google-campaign-manager-campaigns-api
- collection_type: open
  name: Google Campaign Manager Campaign Manager 360 Ads Placements API
  slug: open-google-campaign-manager-placements-api
- collection_type: open
  name: Google Campaign Manager Campaign Manager 360 Ads Reports API
  slug: open-google-campaign-manager-reports-api
- collection_type: open
  name: Google Campaign Manager Campaign Manager 360 API
  slug: open-google-campaign-manager
common:
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/rules/google-campaign-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-campaign-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/rules/google-campaign-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/google-campaign-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/rules/google-campaign-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-campaign-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/vocabulary/google-campaign-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-campaign-manager-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/google-campaign-manager/hosts/google-campaign-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-campaign-manager-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-campaign-manager/integrations/google-campaign-manager-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-campaign-manager-integration-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-campaign-manager/overview
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-campaign-manager/capabilities/google-campaign-manager-capability-edges.yml
  title: Google Campaign Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/google-campaign-manager-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-campaign-manager/agentic-access/google-campaign-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-campaign-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-campaign-manager/security/google-campaign-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-campaign-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-campaign-manager/security/google-campaign-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-campaign-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-campaign-manager/authentication/google-campaign-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-campaign-manager-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-campaign-manager/scopes/google-campaign-manager-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-campaign-manager-scopes.yml
- group: other
  href: https://artifacts.apis.io/google-campaign-manager/discovery/google-campaign-manager-dfareporting-v5-discovery.json
  title: ''
  type: Discovery
  url: discovery/google-campaign-manager-dfareporting-v5-discovery.json
- group: build
  href: https://artifacts.apis.io/google-campaign-manager/packages/google-campaign-manager-packages.yml
  title: ''
  type: Packages
  url: packages/google-campaign-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/google-campaign-manager/packages/google-campaign-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/google-campaign-manager-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-campaign-manager/well-known/google-campaign-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-campaign-manager-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-campaign-manager/well-known/google-campaign-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-campaign-manager-security.txt
- group: auth
  href: https://artifacts.apis.io/google-campaign-manager/security/google-campaign-manager-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/google-campaign-manager-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/google-campaign-manager/mcp/google-campaign-manager-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/google-campaign-manager-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-campaign-manager/llms/google-campaign-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-campaign-manager-llms.txt
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/conformance/google-campaign-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-campaign-manager-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/errors/google-campaign-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-campaign-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/lifecycle/google-campaign-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-campaign-manager-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/google-campaign-manager/lifecycle/google-campaign-manager-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-campaign-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/conventions/google-campaign-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-campaign-manager-conventions.yml
- group: operate
  href: https://artifacts.apis.io/google-campaign-manager/changelog/google-campaign-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-campaign-manager-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/data-model/google-campaign-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-campaign-manager-data-model.yml
- group: agent
  href: https://artifacts.apis.io/google-campaign-manager/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/google-campaign-manager/plans/google-campaign-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-campaign-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-campaign-manager/rate-limits/google-campaign-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-campaign-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-campaign-manager/finops/google-campaign-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/google-campaign-manager-finops.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/rules/google-campaign-manager-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-campaign-manager-jsonschema-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/google-campaign-manager/collections/google-campaign-manager.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/google-campaign-manager.postman_collection.json
- group: build
  href: https://artifacts.apis.io/google-campaign-manager/collections/google-campaign-manager.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/google-campaign-manager.opencollection.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/doubleclick-advertisers
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/doubleclick-advertisers
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/doubleclick-advertisers/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/doubleclick-advertisers/getting_started
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/doubleclick-advertisers/get-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.google.com/campaignmanager
- group: operate
  title: ''
  type: Forum
  url: https://groups.google.com/g/dfa-api
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developers.google.com/doubleclick-advertisers/rel_notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleads
- group: commercial
  title: ''
  type: Pricing
  url: https://marketingplatform.google.com/about/campaign-manager-360/
- group: start
  title: ''
  type: SignUp
  url: https://marketingplatform.google.com/about/campaign-manager-360/
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/apis/library/dfareporting.googleapis.com
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2
- group: company
  title: ''
  type: Blog
  url: https://blog.google/products/marketingplatform/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/googleads/googleads-dfa-reporting-samples
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/json-ld/google-campaign-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-campaign-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/rules/google-campaign-manager-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-campaign-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-campaign-manager/vocabulary/google-campaign-manager-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/google-campaign-manager-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/google-campaign-manager/terms/google-campaign-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-campaign-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-campaign-manager/privacy/google-campaign-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-campaign-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-campaign-manager/eligibility/google-campaign-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-campaign-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-campaign-manager/ai-preferences/google-campaign-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-campaign-manager-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-campaign-manager/data-license/google-campaign-manager-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-campaign-manager-data-license.yml
created: '2024-01-01'
description: Campaign Manager 360 is Google's ad-serving, trafficking and measurement platform for advertisers and agencies. Its API — service name dfareporting — lets developers programmatically manage advertisers, campaigns, ads, creatives, placements, floodlight conversion tags and remarketing lists, generate publisher ad tags, and define, run and download standard, reach, path-to-conversion, floodlight and cross-media reach reports. Access is OAuth 2.0 only and every path is scoped to a Campaign Manager 360 user profile. The current version is v5; v4 has been fully sunset. Google publishes a Discovery Document rather than an OpenAPI, plus Data Transfer v2.0 for bulk event-level delivery to Cloud Storage.
examples:
- key_count: 3
  name: Google Campaign Manager Activities Example
  slug: google-campaign-manager-activities-example
- key_count: 2
  name: Google Campaign Manager Ad Blocking Configuration Example
  slug: google-campaign-manager-ad-blocking-configuration-example
- key_count: 16
  name: Google Campaign Manager Ad Example
  slug: google-campaign-manager-ad-example
- key_count: 3
  name: Google Campaign Manager Ads List Response Example
  slug: google-campaign-manager-ads-list-response-example
- key_count: 3
  name: Google Campaign Manager Audience Segment Example
  slug: google-campaign-manager-audience-segment-example
- key_count: 3
  name: Google Campaign Manager Audience Segment Group Example
  slug: google-campaign-manager-audience-segment-group-example
- key_count: 6
  name: Google Campaign Manager Browser Example
  slug: google-campaign-manager-browser-example
- key_count: 19
  name: Google Campaign Manager Campaign Example
  slug: google-campaign-manager-campaign-example
- key_count: 3
  name: Google Campaign Manager Campaigns List Response Example
  slug: google-campaign-manager-campaigns-list-response-example
- key_count: 9
  name: Google Campaign Manager City Example
  slug: google-campaign-manager-city-example
- key_count: 4
  name: Google Campaign Manager Click Through Url Example
  slug: google-campaign-manager-click-through-url-example
- key_count: 2
  name: Google Campaign Manager Click Through Url Suffix Properties Example
  slug: google-campaign-manager-click-through-url-suffix-properties-example
- key_count: 3
  name: Google Campaign Manager Connection Type Example
  slug: google-campaign-manager-connection-type-example
- key_count: 1
  name: Google Campaign Manager Conversion Domain Override Example
  slug: google-campaign-manager-conversion-domain-override-example
- key_count: 5
  name: Google Campaign Manager Country Example
  slug: google-campaign-manager-country-example
- key_count: 7
  name: Google Campaign Manager Creative Assignment Example
  slug: google-campaign-manager-creative-assignment-example
- key_count: 4
  name: Google Campaign Manager Creative Optimization Configuration Example
  slug: google-campaign-manager-creative-optimization-configuration-example
- key_count: 4
  name: Google Campaign Manager Creative Rotation Example
  slug: google-campaign-manager-creative-rotation-example
- key_count: 2
  name: Google Campaign Manager Custom Rich Media Events Example
  slug: google-campaign-manager-custom-rich-media-events-example
- key_count: 4
  name: Google Campaign Manager Date Range Example
  slug: google-campaign-manager-date-range-example
- key_count: 3
  name: Google Campaign Manager Day Part Targeting Example
  slug: google-campaign-manager-day-part-targeting-example
- key_count: 2
  name: Google Campaign Manager Default Click Through Event Tag Properties Example
  slug: google-campaign-manager-default-click-through-event-tag-properties-example
- key_count: 3
  name: Google Campaign Manager Delivery Schedule Example
  slug: google-campaign-manager-delivery-schedule-example
- key_count: 6
  name: Google Campaign Manager Dimension Value Example
  slug: google-campaign-manager-dimension-value-example
- key_count: 1
  name: Google Campaign Manager Error Example
  slug: google-campaign-manager-error-example
- key_count: 2
  name: Google Campaign Manager Event Tag Override Example
  slug: google-campaign-manager-event-tag-override-example
- key_count: 9
  name: Google Campaign Manager File Example
  slug: google-campaign-manager-file-example
- key_count: 2
  name: Google Campaign Manager Frequency Cap Example
  slug: google-campaign-manager-frequency-cap-example
- key_count: 6
  name: Google Campaign Manager Geo Targeting Example
  slug: google-campaign-manager-geo-targeting-example
- key_count: 1
  name: Google Campaign Manager Last Modified Info Example
  slug: google-campaign-manager-last-modified-info-example
- key_count: 2
  name: Google Campaign Manager Lookback Configuration Example
  slug: google-campaign-manager-lookback-configuration-example
- key_count: 3
  name: Google Campaign Manager Measurement Partner Link Example
  slug: google-campaign-manager-measurement-partner-link-example
- key_count: 4
  name: Google Campaign Manager Measurement Partner Wrapping Data Example
  slug: google-campaign-manager-measurement-partner-wrapping-data-example
- key_count: 7
  name: Google Campaign Manager Metro Example
  slug: google-campaign-manager-metro-example
- key_count: 5
  name: Google Campaign Manager Mobile Carrier Example
  slug: google-campaign-manager-mobile-carrier-example
- key_count: 5
  name: Google Campaign Manager Operating System Example
  slug: google-campaign-manager-operating-system-example
- key_count: 5
  name: Google Campaign Manager Operating System Version Example
  slug: google-campaign-manager-operating-system-version-example
- key_count: 2
  name: Google Campaign Manager Optimization Activity Example
  slug: google-campaign-manager-optimization-activity-example
- key_count: 3
  name: Google Campaign Manager Placement Assignment Example
  slug: google-campaign-manager-placement-assignment-example
- key_count: 28
  name: Google Campaign Manager Placement Example
  slug: google-campaign-manager-placement-example
- key_count: 2
  name: Google Campaign Manager Placement Tag Example
  slug: google-campaign-manager-placement-tag-example
- key_count: 2
  name: Google Campaign Manager Placements Generate Tags Response Example
  slug: google-campaign-manager-placements-generate-tags-response-example
- key_count: 3
  name: Google Campaign Manager Placements List Response Example
  slug: google-campaign-manager-placements-list-response-example
- key_count: 3
  name: Google Campaign Manager Platform Example
  slug: google-campaign-manager-platform-example
- key_count: 5
  name: Google Campaign Manager Postal Code Example
  slug: google-campaign-manager-postal-code-example
- key_count: 6
  name: Google Campaign Manager Pricing Schedule Example
  slug: google-campaign-manager-pricing-schedule-example
- key_count: 5
  name: Google Campaign Manager Pricing Schedule Pricing Period Example
  slug: google-campaign-manager-pricing-schedule-pricing-period-example
- key_count: 2
  name: Google Campaign Manager Recipient Example
  slug: google-campaign-manager-recipient-example
- key_count: 6
  name: Google Campaign Manager Region Example
  slug: google-campaign-manager-region-example
- key_count: 3
  name: Google Campaign Manager Report Criteria Example
  slug: google-campaign-manager-report-criteria-example
- key_count: 6
  name: Google Campaign Manager Report Cross Dimension Reach Criteria Example
  slug: google-campaign-manager-report-cross-dimension-reach-criteria-example
- key_count: 2
  name: Google Campaign Manager Report Cross Media Reach Criteria Example
  slug: google-campaign-manager-report-cross-media-reach-criteria-example
- key_count: 4
  name: Google Campaign Manager Report Delivery Example
  slug: google-campaign-manager-report-delivery-example
- key_count: 11
  name: Google Campaign Manager Report Example
  slug: google-campaign-manager-report-example
- key_count: 4
  name: Google Campaign Manager Report Floodlight Criteria Example
  slug: google-campaign-manager-report-floodlight-criteria-example
- key_count: 4
  name: Google Campaign Manager Report Path To Conversion Criteria Example
  slug: google-campaign-manager-report-path-to-conversion-criteria-example
- key_count: 5
  name: Google Campaign Manager Report Reach Criteria Example
  slug: google-campaign-manager-report-reach-criteria-example
- key_count: 7
  name: Google Campaign Manager Report Schedule Example
  slug: google-campaign-manager-report-schedule-example
- key_count: 4
  name: Google Campaign Manager Reports List Response Example
  slug: google-campaign-manager-reports-list-response-example
- key_count: 5
  name: Google Campaign Manager Size Example
  slug: google-campaign-manager-size-example
- key_count: 3
  name: Google Campaign Manager Sorted Dimension Example
  slug: google-campaign-manager-sorted-dimension-example
- key_count: 4
  name: Google Campaign Manager Tag Setting Example
  slug: google-campaign-manager-tag-setting-example
- key_count: 6
  name: Google Campaign Manager Technology Targeting Example
  slug: google-campaign-manager-technology-targeting-example
- key_count: 7
  name: Google Campaign Manager Video Settings Example
  slug: google-campaign-manager-video-settings-example
features:
- description: Create, update, and manage advertising campaigns from inception through completion with full programmatic control.
  name: Campaign Lifecycle Management
- description: Automate the placement and scheduling of ads across publisher sites with targeting and delivery rules.
  name: Ad Trafficking
- description: Generate standard, reach, path-to-conversion, cross-dimension, floodlight, and cross-media reach reports.
  name: Multi-Format Reporting
- description: Automatically generate ad tags for publishers to install on their pages.
  name: Placement Tag Generation
- description: Configure geo-targeting, technology targeting, day-part targeting, and audience segment rules.
  name: Audience Targeting
- description: Track and attribute conversions using Floodlight tags for cross-channel measurement.
  name: Floodlight Conversion Tracking
finops:
- has_sources: true
  method: derived
  name: Google Campaign Manager Finops
  primary_unit: ''
  service_category: ''
  slug: google-campaign-manager-finops
  template: true
image: https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png
integrations:
- description: Combine Campaign Manager 360 data with Google Analytics for unified web analytics and attribution.
  name: Google Analytics
- description: Coordinate campaign management between Campaign Manager 360 and Google Ads platforms.
  name: Google Ads
- description: Integrate with DV360 for programmatic buying and campaign execution.
  name: Display & Video 360
- description: Export raw event-level data via Data Transfer for advanced analysis in BigQuery or other tools.
  name: Google Cloud Storage
- description: Automate Campaign Manager operations using Google Apps Script advanced service.
  name: Google Apps Script
json_schemas:
- name: AccountActiveAdSummary
  property_count: 5
  slug: google-campaign-manager-account-active-ad-summary
- name: AccountPermissionGroup
  property_count: 3
  slug: google-campaign-manager-account-permission-group
- name: AccountPermissionGroupsListResponse
  property_count: 2
  slug: google-campaign-manager-account-permission-groups-list-response
- name: AccountPermission
  property_count: 6
  slug: google-campaign-manager-account-permission
- name: AccountPermissionsListResponse
  property_count: 2
  slug: google-campaign-manager-account-permissions-list-response
- name: Account
  property_count: 19
  slug: google-campaign-manager-account
- name: AccountUserProfile
  property_count: 16
  slug: google-campaign-manager-account-user-profile
- name: AccountUserProfilesListResponse
  property_count: 3
  slug: google-campaign-manager-account-user-profiles-list-response
- name: AccountsListResponse
  property_count: 3
  slug: google-campaign-manager-accounts-list-response
- name: Activities
  property_count: 3
  slug: google-campaign-manager-activities
- name: AdBlockingConfiguration
  property_count: 2
  slug: google-campaign-manager-ad-blocking-configuration
- name: Ad
  property_count: 16
  slug: google-campaign-manager-ad
- name: AdsListResponse
  property_count: 3
  slug: google-campaign-manager-ads-list-response
- name: AdvertiserGroup
  property_count: 4
  slug: google-campaign-manager-advertiser-group
- name: AdvertiserGroupsListResponse
  property_count: 3
  slug: google-campaign-manager-advertiser-groups-list-response
- name: AdvertiserInvoicesListResponse
  property_count: 3
  slug: google-campaign-manager-advertiser-invoices-list-response
- name: AdvertiserLandingPagesListResponse
  property_count: 3
  slug: google-campaign-manager-advertiser-landing-pages-list-response
- name: Advertiser
  property_count: 17
  slug: google-campaign-manager-advertiser
- name: AdvertisersListResponse
  property_count: 3
  slug: google-campaign-manager-advertisers-list-response
- name: AudienceSegmentGroup
  property_count: 3
  slug: google-campaign-manager-audience-segment-group
- name: AudienceSegment
  property_count: 3
  slug: google-campaign-manager-audience-segment
- name: BillingAssignment
  property_count: 5
  slug: google-campaign-manager-billing-assignment
- name: BillingAssignmentsListResponse
  property_count: 2
  slug: google-campaign-manager-billing-assignments-list-response
- name: BillingProfile
  property_count: 13
  slug: google-campaign-manager-billing-profile
- name: BillingProfilesListResponse
  property_count: 3
  slug: google-campaign-manager-billing-profiles-list-response
- name: BillingRatesListResponse
  property_count: 3
  slug: google-campaign-manager-billing-rates-list-response
- name: Browser
  property_count: 6
  slug: google-campaign-manager-browser
- name: BrowsersListResponse
  property_count: 2
  slug: google-campaign-manager-browsers-list-response
- name: CampaignCreativeAssociation
  property_count: 2
  slug: google-campaign-manager-campaign-creative-association
- name: CampaignCreativeAssociationsListResponse
  property_count: 3
  slug: google-campaign-manager-campaign-creative-associations-list-response
- name: Campaign
  property_count: 19
  slug: google-campaign-manager-campaign
- name: CampaignsListResponse
  property_count: 3
  slug: google-campaign-manager-campaigns-list-response
- name: ChangeLog
  property_count: 14
  slug: google-campaign-manager-change-log
- name: ChangeLogsListResponse
  property_count: 3
  slug: google-campaign-manager-change-logs-list-response
- name: CitiesListResponse
  property_count: 2
  slug: google-campaign-manager-cities-list-response
- name: City
  property_count: 9
  slug: google-campaign-manager-city
- name: ClickThroughUrl
  property_count: 4
  slug: google-campaign-manager-click-through-url
- name: ClickThroughUrlSuffixProperties
  property_count: 2
  slug: google-campaign-manager-click-through-url-suffix-properties
- name: ConnectionType
  property_count: 3
  slug: google-campaign-manager-connection-type
- name: ConnectionTypesListResponse
  property_count: 2
  slug: google-campaign-manager-connection-types-list-response
- name: ContentCategoriesListResponse
  property_count: 3
  slug: google-campaign-manager-content-categories-list-response
- name: ContentCategory
  property_count: 4
  slug: google-campaign-manager-content-category
- name: ConversionDomainOverride
  property_count: 1
  slug: google-campaign-manager-conversion-domain-override
- name: ConversionsBatchInsertRequest
  property_count: 3
  slug: google-campaign-manager-conversions-batch-insert-request
- name: ConversionsBatchInsertResponse
  property_count: 3
  slug: google-campaign-manager-conversions-batch-insert-response
- name: ConversionsBatchUpdateRequest
  property_count: 3
  slug: google-campaign-manager-conversions-batch-update-request
- name: ConversionsBatchUpdateResponse
  property_count: 3
  slug: google-campaign-manager-conversions-batch-update-response
- name: CountriesListResponse
  property_count: 2
  slug: google-campaign-manager-countries-list-response
- name: Country
  property_count: 5
  slug: google-campaign-manager-country
- name: CreativeAssetMetadata
  property_count: 11
  slug: google-campaign-manager-creative-asset-metadata
- name: CreativeAssignment
  property_count: 7
  slug: google-campaign-manager-creative-assignment
- name: CreativeField
  property_count: 7
  slug: google-campaign-manager-creative-field
- name: CreativeFieldValue
  property_count: 3
  slug: google-campaign-manager-creative-field-value
- name: CreativeFieldValuesListResponse
  property_count: 3
  slug: google-campaign-manager-creative-field-values-list-response
- name: CreativeFieldsListResponse
  property_count: 3
  slug: google-campaign-manager-creative-fields-list-response
- name: CreativeGroup
  property_count: 8
  slug: google-campaign-manager-creative-group
- name: CreativeGroupsListResponse
  property_count: 3
  slug: google-campaign-manager-creative-groups-list-response
- name: CreativeOptimizationConfiguration
  property_count: 4
  slug: google-campaign-manager-creative-optimization-configuration
- name: CreativeRotation
  property_count: 4
  slug: google-campaign-manager-creative-rotation
- name: Creative
  property_count: 65
  slug: google-campaign-manager-creative
- name: CreativesListResponse
  property_count: 3
  slug: google-campaign-manager-creatives-list-response
- name: CustomRichMediaEvents
  property_count: 2
  slug: google-campaign-manager-custom-rich-media-events
- name: DateRange
  property_count: 4
  slug: google-campaign-manager-date-range
- name: DayPartTargeting
  property_count: 3
  slug: google-campaign-manager-day-part-targeting
- name: DefaultClickThroughEventTagProperties
  property_count: 2
  slug: google-campaign-manager-default-click-through-event-tag-properties
- name: DeliverySchedule
  property_count: 3
  slug: google-campaign-manager-delivery-schedule
- name: DfareportingStudioCreativeAssetsInsertRequest
  property_count: 3
  slug: google-campaign-manager-dfareporting-studio-creative-assets-insert-request
- name: DimensionValueList
  property_count: 4
  slug: google-campaign-manager-dimension-value-list
- name: DimensionValueRequest
  property_count: 5
  slug: google-campaign-manager-dimension-value-request
- name: DimensionValue
  property_count: 6
  slug: google-campaign-manager-dimension-value
- name: DirectorySite
  property_count: 9
  slug: google-campaign-manager-directory-site
- name: DirectorySitesListResponse
  property_count: 3
  slug: google-campaign-manager-directory-sites-list-response
- name: DynamicFeed
  property_count: 11
  slug: google-campaign-manager-dynamic-feed
- name: DynamicFeedsInsertRequest
  property_count: 2
  slug: google-campaign-manager-dynamic-feeds-insert-request
- name: DynamicProfileGenerateCodeResponse
  property_count: 1
  slug: google-campaign-manager-dynamic-profile-generate-code-response
- name: DynamicProfile
  property_count: 11
  slug: google-campaign-manager-dynamic-profile
- name: DynamicTargetingKey
  property_count: 4
  slug: google-campaign-manager-dynamic-targeting-key
- name: DynamicTargetingKeysListResponse
  property_count: 2
  slug: google-campaign-manager-dynamic-targeting-keys-list-response
- name: Error
  property_count: 1
  slug: google-campaign-manager-error
- name: EventTagOverride
  property_count: 2
  slug: google-campaign-manager-event-tag-override
- name: EventTag
  property_count: 18
  slug: google-campaign-manager-event-tag
- name: EventTagsListResponse
  property_count: 2
  slug: google-campaign-manager-event-tags-list-response
- name: FileList
  property_count: 4
  slug: google-campaign-manager-file-list
- name: File
  property_count: 9
  slug: google-campaign-manager-file
- name: FloodlightActivitiesGenerateTagResponse
  property_count: 3
  slug: google-campaign-manager-floodlight-activities-generate-tag-response
- name: FloodlightActivitiesListResponse
  property_count: 3
  slug: google-campaign-manager-floodlight-activities-list-response
- name: FloodlightActivityGroup
  property_count: 12
  slug: google-campaign-manager-floodlight-activity-group
- name: FloodlightActivityGroupsListResponse
  property_count: 3
  slug: google-campaign-manager-floodlight-activity-groups-list-response
- name: FloodlightActivity
  property_count: 30
  slug: google-campaign-manager-floodlight-activity
- name: FloodlightConfiguration
  property_count: 18
  slug: google-campaign-manager-floodlight-configuration
- name: FloodlightConfigurationsListResponse
  property_count: 2
  slug: google-campaign-manager-floodlight-configurations-list-response
- name: FrequencyCap
  property_count: 2
  slug: google-campaign-manager-frequency-cap
- name: GeoTargeting
  property_count: 6
  slug: google-campaign-manager-geo-targeting
- name: LandingPage
  property_count: 7
  slug: google-campaign-manager-landing-page
- name: LanguagesListResponse
  property_count: 2
  slug: google-campaign-manager-languages-list-response
- name: LastModifiedInfo
  property_count: 1
  slug: google-campaign-manager-last-modified-info
- name: LookbackConfiguration
  property_count: 2
  slug: google-campaign-manager-lookback-configuration
- name: MeasurementPartnerLink
  property_count: 3
  slug: google-campaign-manager-measurement-partner-link
- name: MeasurementPartnerWrappingData
  property_count: 4
  slug: google-campaign-manager-measurement-partner-wrapping-data
- name: Metro
  property_count: 7
  slug: google-campaign-manager-metro
- name: MetrosListResponse
  property_count: 2
  slug: google-campaign-manager-metros-list-response
- name: MobileApp
  property_count: 5
  slug: google-campaign-manager-mobile-app
- name: MobileAppsListResponse
  property_count: 3
  slug: google-campaign-manager-mobile-apps-list-response
- name: MobileCarrier
  property_count: 5
  slug: google-campaign-manager-mobile-carrier
- name: MobileCarriersListResponse
  property_count: 2
  slug: google-campaign-manager-mobile-carriers-list-response
- name: OperatingSystem
  property_count: 5
  slug: google-campaign-manager-operating-system
- name: OperatingSystemVersion
  property_count: 5
  slug: google-campaign-manager-operating-system-version
- name: OperatingSystemVersionsListResponse
  property_count: 2
  slug: google-campaign-manager-operating-system-versions-list-response
- name: OperatingSystemsListResponse
  property_count: 2
  slug: google-campaign-manager-operating-systems-list-response
- name: OptimizationActivity
  property_count: 2
  slug: google-campaign-manager-optimization-activity
- name: PlacementAssignment
  property_count: 3
  slug: google-campaign-manager-placement-assignment
- name: PlacementGroup
  property_count: 26
  slug: google-campaign-manager-placement-group
- name: PlacementGroupsListResponse
  property_count: 3
  slug: google-campaign-manager-placement-groups-list-response
- name: Placement
  property_count: 28
  slug: google-campaign-manager-placement
- name: PlacementStrategiesListResponse
  property_count: 3
  slug: google-campaign-manager-placement-strategies-list-response
- name: PlacementStrategy
  property_count: 4
  slug: google-campaign-manager-placement-strategy
- name: PlacementTag
  property_count: 2
  slug: google-campaign-manager-placement-tag
- name: PlacementsGenerateTagsResponse
  property_count: 2
  slug: google-campaign-manager-placements-generate-tags-response
- name: PlacementsListResponse
  property_count: 3
  slug: google-campaign-manager-placements-list-response
- name: Platform
  property_count: 3
  slug: google-campaign-manager-platform
- name: PlatformType
  property_count: 3
  slug: google-campaign-manager-platform-type
- name: PlatformTypesListResponse
  property_count: 2
  slug: google-campaign-manager-platform-types-list-response
- name: PostalCode
  property_count: 5
  slug: google-campaign-manager-postal-code
- name: PostalCodesListResponse
  property_count: 2
  slug: google-campaign-manager-postal-codes-list-response
- name: PricingSchedulePricingPeriod
  property_count: 5
  slug: google-campaign-manager-pricing-schedule-pricing-period
- name: PricingSchedule
  property_count: 6
  slug: google-campaign-manager-pricing-schedule
- name: Recipient
  property_count: 2
  slug: google-campaign-manager-recipient
- name: Region
  property_count: 6
  slug: google-campaign-manager-region
- name: RegionsListResponse
  property_count: 2
  slug: google-campaign-manager-regions-list-response
- name: RemarketingList
  property_count: 13
  slug: google-campaign-manager-remarketing-list
- name: RemarketingListShare
  property_count: 4
  slug: google-campaign-manager-remarketing-list-share
- name: RemarketingListsListResponse
  property_count: 3
  slug: google-campaign-manager-remarketing-lists-list-response
- name: ReportCriteria
  property_count: 3
  slug: google-campaign-manager-report-criteria
- name: ReportCrossDimensionReachCriteria
  property_count: 6
  slug: google-campaign-manager-report-cross-dimension-reach-criteria
- name: ReportCrossMediaReachCriteria
  property_count: 2
  slug: google-campaign-manager-report-cross-media-reach-criteria
- name: ReportDataQueryRequest
  property_count: 7
  slug: google-campaign-manager-report-data-query-request
- name: ReportDataResponse
  property_count: 4
  slug: google-campaign-manager-report-data-response
- name: ReportDelivery
  property_count: 4
  slug: google-campaign-manager-report-delivery
- name: ReportFloodlightCriteria
  property_count: 4
  slug: google-campaign-manager-report-floodlight-criteria
- name: ReportPathToConversionCriteria
  property_count: 4
  slug: google-campaign-manager-report-path-to-conversion-criteria
- name: ReportReachCriteria
  property_count: 5
  slug: google-campaign-manager-report-reach-criteria
- name: ReportSchedule
  property_count: 7
  slug: google-campaign-manager-report-schedule
- name: Report
  property_count: 11
  slug: google-campaign-manager-report
- name: ReportsListResponse
  property_count: 4
  slug: google-campaign-manager-reports-list-response
- name: Site
  property_count: 14
  slug: google-campaign-manager-site
- name: SitesListResponse
  property_count: 3
  slug: google-campaign-manager-sites-list-response
- name: Size
  property_count: 5
  slug: google-campaign-manager-size
- name: SizesListResponse
  property_count: 2
  slug: google-campaign-manager-sizes-list-response
- name: SortedDimension
  property_count: 3
  slug: google-campaign-manager-sorted-dimension
- name: StudioCreativeAssetsResponse
  property_count: 1
  slug: google-campaign-manager-studio-creative-assets-response
- name: StudioCreative
  property_count: 13
  slug: google-campaign-manager-studio-creative
- name: Subaccount
  property_count: 5
  slug: google-campaign-manager-subaccount
- name: SubaccountsListResponse
  property_count: 3
  slug: google-campaign-manager-subaccounts-list-response
- name: TagSetting
  property_count: 4
  slug: google-campaign-manager-tag-setting
- name: TargetableRemarketingList
  property_count: 12
  slug: google-campaign-manager-targetable-remarketing-list
- name: TargetableRemarketingListsListResponse
  property_count: 3
  slug: google-campaign-manager-targetable-remarketing-lists-list-response
- name: TargetingTemplate
  property_count: 14
  slug: google-campaign-manager-targeting-template
- name: TargetingTemplatesListResponse
  property_count: 3
  slug: google-campaign-manager-targeting-templates-list-response
- name: TechnologyTargeting
  property_count: 6
  slug: google-campaign-manager-technology-targeting
- name: TvCampaignDetail
  property_count: 3
  slug: google-campaign-manager-tv-campaign-detail
- name: TvCampaignSummariesListResponse
  property_count: 2
  slug: google-campaign-manager-tv-campaign-summaries-list-response
- name: UserProfileList
  property_count: 3
  slug: google-campaign-manager-user-profile-list
- name: UserProfile
  property_count: 8
  slug: google-campaign-manager-user-profile
- name: UserRolePermissionGroup
  property_count: 3
  slug: google-campaign-manager-user-role-permission-group
- name: UserRolePermissionGroupsListResponse
  property_count: 2
  slug: google-campaign-manager-user-role-permission-groups-list-response
- name: UserRolePermission
  property_count: 5
  slug: google-campaign-manager-user-role-permission
- name: UserRolePermissionsListResponse
  property_count: 2
  slug: google-campaign-manager-user-role-permissions-list-response
- name: UserRole
  property_count: 8
  slug: google-campaign-manager-user-role
- name: UserRolesListResponse
  property_count: 3
  slug: google-campaign-manager-user-roles-list-response
- name: VideoFormat
  property_count: 5
  slug: google-campaign-manager-video-format
- name: VideoFormatsListResponse
  property_count: 2
  slug: google-campaign-manager-video-formats-list-response
- name: VideoSettings
  property_count: 7
  slug: google-campaign-manager-video-settings
json_structures:
- name: Google Campaign Manager Activities Structure
  property_count: 3
  slug: google-campaign-manager-activities-structure
- name: Google Campaign Manager Ad Blocking Configuration Structure
  property_count: 2
  slug: google-campaign-manager-ad-blocking-configuration-structure
- name: Google Campaign Manager Ad Structure
  property_count: 16
  slug: google-campaign-manager-ad-structure
- name: Google Campaign Manager Ads List Response Structure
  property_count: 3
  slug: google-campaign-manager-ads-list-response-structure
- name: Google Campaign Manager Audience Segment Group Structure
  property_count: 3
  slug: google-campaign-manager-audience-segment-group-structure
- name: Google Campaign Manager Audience Segment Structure
  property_count: 3
  slug: google-campaign-manager-audience-segment-structure
- name: Google Campaign Manager Browser Structure
  property_count: 6
  slug: google-campaign-manager-browser-structure
- name: Google Campaign Manager Campaign Structure
  property_count: 19
  slug: google-campaign-manager-campaign-structure
- name: Google Campaign Manager Campaigns List Response Structure
  property_count: 3
  slug: google-campaign-manager-campaigns-list-response-structure
- name: Google Campaign Manager City Structure
  property_count: 9
  slug: google-campaign-manager-city-structure
- name: Google Campaign Manager Click Through Url Structure
  property_count: 4
  slug: google-campaign-manager-click-through-url-structure
- name: Google Campaign Manager Click Through Url Suffix Properties Structure
  property_count: 2
  slug: google-campaign-manager-click-through-url-suffix-properties-structure
- name: Google Campaign Manager Connection Type Structure
  property_count: 3
  slug: google-campaign-manager-connection-type-structure
- name: Google Campaign Manager Conversion Domain Override Structure
  property_count: 1
  slug: google-campaign-manager-conversion-domain-override-structure
- name: Google Campaign Manager Country Structure
  property_count: 5
  slug: google-campaign-manager-country-structure
- name: Google Campaign Manager Creative Assignment Structure
  property_count: 7
  slug: google-campaign-manager-creative-assignment-structure
- name: Google Campaign Manager Creative Optimization Configuration Structure
  property_count: 4
  slug: google-campaign-manager-creative-optimization-configuration-structure
- name: Google Campaign Manager Creative Rotation Structure
  property_count: 4
  slug: google-campaign-manager-creative-rotation-structure
- name: Google Campaign Manager Custom Rich Media Events Structure
  property_count: 2
  slug: google-campaign-manager-custom-rich-media-events-structure
- name: Google Campaign Manager Date Range Structure
  property_count: 4
  slug: google-campaign-manager-date-range-structure
- name: Google Campaign Manager Day Part Targeting Structure
  property_count: 3
  slug: google-campaign-manager-day-part-targeting-structure
- name: Google Campaign Manager Default Click Through Event Tag Properties Structure
  property_count: 2
  slug: google-campaign-manager-default-click-through-event-tag-properties-structure
- name: Google Campaign Manager Delivery Schedule Structure
  property_count: 3
  slug: google-campaign-manager-delivery-schedule-structure
- name: Google Campaign Manager Dimension Value Structure
  property_count: 6
  slug: google-campaign-manager-dimension-value-structure
- name: Google Campaign Manager Error Structure
  property_count: 1
  slug: google-campaign-manager-error-structure
- name: Google Campaign Manager Event Tag Override Structure
  property_count: 2
  slug: google-campaign-manager-event-tag-override-structure
- name: Google Campaign Manager File Structure
  property_count: 9
  slug: google-campaign-manager-file-structure
- name: Google Campaign Manager Frequency Cap Structure
  property_count: 2
  slug: google-campaign-manager-frequency-cap-structure
- name: Google Campaign Manager Geo Targeting Structure
  property_count: 6
  slug: google-campaign-manager-geo-targeting-structure
- name: Google Campaign Manager Last Modified Info Structure
  property_count: 1
  slug: google-campaign-manager-last-modified-info-structure
- name: Google Campaign Manager Lookback Configuration Structure
  property_count: 2
  slug: google-campaign-manager-lookback-configuration-structure
- name: Google Campaign Manager Measurement Partner Link Structure
  property_count: 3
  slug: google-campaign-manager-measurement-partner-link-structure
- name: Google Campaign Manager Measurement Partner Wrapping Data Structure
  property_count: 4
  slug: google-campaign-manager-measurement-partner-wrapping-data-structure
- name: Google Campaign Manager Metro Structure
  property_count: 7
  slug: google-campaign-manager-metro-structure
- name: Google Campaign Manager Mobile Carrier Structure
  property_count: 5
  slug: google-campaign-manager-mobile-carrier-structure
- name: Google Campaign Manager Operating System Structure
  property_count: 5
  slug: google-campaign-manager-operating-system-structure
- name: Google Campaign Manager Operating System Version Structure
  property_count: 5
  slug: google-campaign-manager-operating-system-version-structure
- name: Google Campaign Manager Optimization Activity Structure
  property_count: 2
  slug: google-campaign-manager-optimization-activity-structure
- name: Google Campaign Manager Placement Assignment Structure
  property_count: 3
  slug: google-campaign-manager-placement-assignment-structure
- name: Google Campaign Manager Placement Structure
  property_count: 28
  slug: google-campaign-manager-placement-structure
- name: Google Campaign Manager Placement Tag Structure
  property_count: 2
  slug: google-campaign-manager-placement-tag-structure
- name: Google Campaign Manager Placements Generate Tags Response Structure
  property_count: 2
  slug: google-campaign-manager-placements-generate-tags-response-structure
- name: Google Campaign Manager Placements List Response Structure
  property_count: 3
  slug: google-campaign-manager-placements-list-response-structure
- name: Google Campaign Manager Platform Structure
  property_count: 3
  slug: google-campaign-manager-platform-structure
- name: Google Campaign Manager Postal Code Structure
  property_count: 5
  slug: google-campaign-manager-postal-code-structure
- name: Google Campaign Manager Pricing Schedule Pricing Period Structure
  property_count: 5
  slug: google-campaign-manager-pricing-schedule-pricing-period-structure
- name: Google Campaign Manager Pricing Schedule Structure
  property_count: 6
  slug: google-campaign-manager-pricing-schedule-structure
- name: Google Campaign Manager Recipient Structure
  property_count: 2
  slug: google-campaign-manager-recipient-structure
- name: Google Campaign Manager Region Structure
  property_count: 6
  slug: google-campaign-manager-region-structure
- name: Google Campaign Manager Report Criteria Structure
  property_count: 3
  slug: google-campaign-manager-report-criteria-structure
- name: Google Campaign Manager Report Cross Dimension Reach Criteria Structure
  property_count: 6
  slug: google-campaign-manager-report-cross-dimension-reach-criteria-structure
- name: Google Campaign Manager Report Cross Media Reach Criteria Structure
  property_count: 2
  slug: google-campaign-manager-report-cross-media-reach-criteria-structure
- name: Google Campaign Manager Report Delivery Structure
  property_count: 4
  slug: google-campaign-manager-report-delivery-structure
- name: Google Campaign Manager Report Floodlight Criteria Structure
  property_count: 4
  slug: google-campaign-manager-report-floodlight-criteria-structure
- name: Google Campaign Manager Report Path To Conversion Criteria Structure
  property_count: 4
  slug: google-campaign-manager-report-path-to-conversion-criteria-structure
- name: Google Campaign Manager Report Reach Criteria Structure
  property_count: 5
  slug: google-campaign-manager-report-reach-criteria-structure
- name: Google Campaign Manager Report Schedule Structure
  property_count: 7
  slug: google-campaign-manager-report-schedule-structure
- name: Google Campaign Manager Report Structure
  property_count: 11
  slug: google-campaign-manager-report-structure
- name: Google Campaign Manager Reports List Response Structure
  property_count: 4
  slug: google-campaign-manager-reports-list-response-structure
- name: Google Campaign Manager Size Structure
  property_count: 5
  slug: google-campaign-manager-size-structure
- name: Google Campaign Manager Sorted Dimension Structure
  property_count: 3
  slug: google-campaign-manager-sorted-dimension-structure
- name: Google Campaign Manager Tag Setting Structure
  property_count: 4
  slug: google-campaign-manager-tag-setting-structure
- name: Google Campaign Manager Technology Targeting Structure
  property_count: 6
  slug: google-campaign-manager-technology-targeting-structure
- name: Google Campaign Manager Video Settings Structure
  property_count: 7
  slug: google-campaign-manager-video-settings-structure
jsonld:
- class_count: 0
  name: Google Campaign Manager Context
  property_count: 0
  slug: google-campaign-manager-context
layout: provider
modified: '2026-08-13'
name: Google Campaign Manager
nav: Providers
network: true
overview: 'Google Campaign Manager publishes 49 API contracts, indexed on the [APIs.io](https://apis.io/) network as 68 APIs, including Ads API, Campaigns API, Placements API, and 65 more. Tagged areas include Advertising, Analytics, Campaign Management, Digital Marketing, and Reporting.


  The Google Campaign Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Google Campaign Manager''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, release notes, and 56 more developer resources.'
plans:
- name: Google Campaign Manager Plans Pricing
  plan_count: 1
  slug: google-campaign-manager-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Google Campaign Manager Rate Limits
  slug: google-campaign-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Campaign Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-campaign-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Google Campaign Manager API Rules
  rule_count: 67
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 10
  slug: google-campaign-manager-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Google Campaign Manager API Rules
  rule_count: 18
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 9
  slug: google-campaign-manager-spectral-rules
scopes:
- name: Google Campaign Manager Scopes
  scope_count: 3
  slug: google-campaign-manager-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 68.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 63.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.0
  coverage:
    artifact_dirs: 47
    catalog_earned: 78.0
    catalog_earned_first_party: 20.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 73.3
    developer_ergonomics: 65.7
    discoverability: 62.5
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 68.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 67
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/google-campaign-manager/google-campaign-manager-2026-06-20T182032.png
security:
- kind: authentication
  name: Google Campaign Manager Authentication
  slug: google-campaign-manager-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Campaign Manager Domain Security
  slug: google-campaign-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Campaign Manager Vulnerability Disclosure
  slug: google-campaign-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: google-campaign-manager-generate-placement-tags
  slug: google-campaign-manager-generate-placement-tags
  url: https://artifacts.apis.io/google-campaign-manager/skills/google-campaign-manager-generate-placement-tags.md
- name: google-campaign-manager-launch-campaign
  slug: google-campaign-manager-launch-campaign
  url: https://artifacts.apis.io/google-campaign-manager/skills/google-campaign-manager-launch-campaign.md
- name: google-campaign-manager-run-report
  slug: google-campaign-manager-run-report
  url: https://artifacts.apis.io/google-campaign-manager/skills/google-campaign-manager-run-report.md
- name: google-campaign-manager-traffic-ad
  slug: google-campaign-manager-traffic-ad
  url: https://artifacts.apis.io/google-campaign-manager/skills/google-campaign-manager-traffic-ad.md
slug: google-campaign-manager
tags:
- Advertising
- Analytics
- Campaign Management
- Digital Marketing
- Reporting
- Ad Serving
- Ad Trafficking
- Attribution
- Conversion Tracking
- Marketing
- Media Buying
- Google Marketing Platform
use_cases:
- description: Automate the creation and configuration of advertising campaigns, ads, and placements across publisher inventory.
  name: Programmatic Campaign Setup
- description: Generate and schedule reports to analyze campaign performance, reach, and conversion data.
  name: Performance Reporting
- description: Use path-to-conversion and cross-media reach reports to understand multi-channel advertising impact.
  name: Cross-Channel Attribution
- description: Streamline trafficking workflows including placement creation, tag generation, and creative assignment.
  name: Ad Operations Automation
website: https://www.google.com/
---
