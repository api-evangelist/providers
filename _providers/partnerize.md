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
  trial: false
  try_now: false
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 151
  human_in_the_loop: 2
  name: Partnerize Agentic Access
  operation_count: 321
  slug: partnerize-agentic-access
  summary_line: 321 operations · 151 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: REST API for brands to manage networks, campaigns, payments, commissions, attribution, and partner relationships across the Partnerize platform.
  name: Partnerize Brands API
  phrasing_intents:
  - id: ListAllBrands
    intent: List brands on my network
    question: Which brand accounts exist on the network I belong to?
  - id: CreateBrandAccount
    intent: Create a brand account
    question: How do I add a new brand account to my network?
  - id: RetrieveABrand
    intent: Get a brand's details
    question: What are the details of a specific brand account?
  - id: UpdateABrand
    intent: Update a brand's details
    question: How do I change a brand's address or phone number?
  - id: getV3NetworkByNetworkIdBrands
    intent: List brands on a network
    question: Which brands belong to a particular network?
  - id: getV3Brand
    intent: List brands a user has access to
    question: Which brand accounts can I access?
  phrasing_ops: 6
  slug: brands-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Note: Attribution is a limited availability BETA feature. Attribution features allow you to control who the transaction is attributed to, based on the the configured rules. To process attribution rule'
  name: Partnerize Attribution API
  phrasing_intents:
  - id: get-partners-attribution
    intent: List a partner's attribution opportunities for a campaign
    question: Which ongoing and upcoming attribution opportunities does a partner have in a campaign?
  - id: get-v2-attribution
    intent: List a campaign's attribution settings
    question: What attribution settings are enabled on a campaign?
  - id: post-v2-attribution
    intent: Update a campaign's attribution settings
    question: How do I turn on code suppression for a campaign?
  phrasing_ops: 3
  slug: partnerize-attribution-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Available Commission API from Partnerize — 1 operation(s) for available commission.
  name: Partnerize Available Commission API
  phrasing_intents:
  - id: RetrieveAvailableCommission
    intent: Get a partner's available commission
    question: How much commission is available to a partner?
  phrasing_ops: 1
  slug: partnerize-available-commission-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Brand Clicks API from Partnerize — 1 operation(s) for brand clicks.
  name: Partnerize Brand Clicks API
  phrasing_intents:
  - id: brand-clicks
    intent: Download a brand click report
    question: How do I get the number of clicks on a brand's ads?
  phrasing_ops: 1
  slug: partnerize-brand-clicks-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Brand Conversions API from Partnerize — 1 operation(s) for brand conversions.
  name: Partnerize Brand Conversions API
  phrasing_intents:
  - id: brand-conversions
    intent: Download a brand conversion report
    question: Can I get basket-level conversion data for a brand campaign?
  phrasing_ops: 1
  slug: partnerize-brand-conversions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Brand Discovery (v2) API from Partnerize — 2 operation(s) for brand discovery (v2).
  name: Partnerize Brand Discovery (v2) API
  phrasing_intents:
  - id: getBrands
    intent: List brands and campaigns a partner can join
    question: Which brands and campaigns are available for my partner to join?
  - id: getBrand
    intent: Get one brand and its campaigns
    question: Which campaigns does a specific brand offer my partner?
  phrasing_ops: 2
  slug: partnerize-brand-discovery-v2-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Conversions API from Partnerize — 1 operation(s) for campaign conversions.
  name: Partnerize Campaign Conversions API
  phrasing_intents:
  - id: v3-conversion-bulk-update
    intent: Update many conversions in a campaign
    question: How do I update the status of several conversions in one campaign at once?
  phrasing_ops: 1
  slug: partnerize-campaign-conversions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Extra Fields API from Partnerize — 1 operation(s) for campaign extra fields.
  name: Partnerize Campaign Extra Fields API
  phrasing_intents:
  - id: ListAllCampaignExtraFields
    intent: List campaign extra fields
    question: What extra fields can I attach to a campaign?
  phrasing_ops: 1
  slug: partnerize-campaign-extra-fields-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Campaigns can be grouped together.
  name: Partnerize Campaign Group Campaigns API
  phrasing_intents:
  - id: RetrieveAListOfCampaignsInACampaignGroup
    intent: List campaigns in a campaign group
    question: Which campaigns belong to a given campaign group?
  phrasing_ops: 1
  slug: partnerize-campaign-group-campaigns-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Invitations (v2) API from Partnerize — 3 operation(s) for campaign invitations (v2).
  name: Partnerize Campaign Invitations (v2) API
  phrasing_intents:
  - id: ListInvitations
    intent: List invitations to join advertisers
    question: Which advertiser campaigns have invited me to join?
  - id: acceptInvitations
    intent: Accept invitations to advertiser campaigns
    question: How do I accept an invitation to join an advertiser's campaign?
  - id: declineInvitations
    intent: Decline invitations to advertiser campaigns
    question: Can I turn down an invitation to an advertiser's campaign?
  phrasing_ops: 3
  slug: partnerize-campaign-invitations-v2-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign References (v1) API from Partnerize — 1 operation(s) for campaign references (v1).
  name: Partnerize Campaign References (v1) API
  phrasing_intents:
  - id: ListCampaignReferences
    intent: List a publisher's campaign references
    question: Which campaign references are set up for a publisher?
  phrasing_ops: 1
  slug: partnerize-campaign-references-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Requests and Invites API from Partnerize — 8 operation(s) for campaign requests and invites.
  name: Partnerize Campaign Requests and Invites API
  phrasing_intents:
  - id: partner-requests-invites
    intent: List partners with campaign requests or invites
    question: Which partners have asked to join my campaigns?
  - id: partner-requests-invites-filters
    intent: List filters for campaign requests and invites
    question: What filters can I apply to campaign requests and invites?
  - id: partner-requests-invites-detail
    intent: Get a partner's campaign requests and invites
    question: What campaign requests and invites does a specific partner have?
  - id: accept-campaign-requests
    intent: Accept partner requests to join campaigns
    question: How do I accept several partners' requests to join my campaigns?
  - id: decline-campaign-requests
    intent: Decline partner requests to join campaigns
    question: How do I decline partner requests to join my campaigns?
  - id: post-v2-networks-network_id-invite-network-partners
    intent: Approve and invite partners to campaigns
    question: How does an advertiser invite network partners into their campaigns?
  - id: inviteDryRun
    intent: Preview invitations and approvals for partners
    question: Which partners would be invited or approved for my campaigns?
  - id: exportDryRun
    intent: Export pending invitations and approvals as CSV
    question: Can I export pending invitations and approvals as a CSV?
  phrasing_ops: 9
  slug: partnerize-campaign-requests-and-invites-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Requests (v2) API from Partnerize — 1 operation(s) for campaign requests (v2).
  name: Partnerize Campaign Requests (v2) API
  phrasing_intents:
  - id: createCampaignRequests
    intent: Request to join a campaign
    question: How does a partner ask to join a campaign?
  phrasing_ops: 1
  slug: partnerize-campaign-requests-v2-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for retrieving and management the confirmations of changes existing campaign terms and conditions. <br><br> Each change to a set of campaign terms and conditions are recoreded, these changes
  name: Partnerize Campaign Terms and Conditions Acknowledgments API
  phrasing_intents:
  - id: listCampaignTermAcknowledgments
    intent: List campaign T&C acknowledgments
    question: Which partners have acknowledged a campaign's terms and conditions?
  - id: createCampaignTermAcknowledgment
    intent: Acknowledge a campaign's terms and conditions
    question: How do I record that a partner accepted a campaign's T&Cs?
  - id: retrieveCampaignTermAcknowledgment
    intent: Get a campaign T&C acknowledgment
    question: What does a specific campaign T&C acknowledgment say?
  phrasing_ops: 3
  slug: partnerize-campaign-terms-and-conditions-acknowledgments-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Terms and Conditions API from Partnerize — 3 operation(s) for campaign terms and conditions.
  name: Partnerize Campaign Terms and Conditions API
  phrasing_intents:
  - id: listCampaignTerms
    intent: List campaign terms and conditions
    question: What terms and conditions apply to the campaigns I manage?
  - id: retrieveCampaignTerms
    intent: Get one campaign terms and conditions
    question: How do I fetch a single campaign terms and conditions record?
  - id: readCustomTerms
    intent: Get a campaign's custom terms
    question: Can I download a campaign's custom terms and conditions as a file?
  phrasing_ops: 3
  slug: partnerize-campaign-terms-and-conditions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Transaction Queries (TQs) allow Partners to raise disputes about conversions with a Brand. There are three types of Transaction Queries: - Untracked: A conversion has not been tracked. - Incorrect Com'
  name: Partnerize Campaign Transaction Queries API
  phrasing_intents:
  - id: ListAllTransactionQueries
    intent: List a campaign's transaction queries
    question: Which transaction queries have been raised on a campaign?
  - id: ApproveATransactionQuery
    intent: Approve a pending transaction query
    question: How do I approve a transaction query that's still pending?
  - id: PendATransactionQuery
    intent: Pend a rejected transaction query
    question: Can I put a rejected transaction query back into review?
  - id: RejectATransactionQuery
    intent: Reject a pending transaction query
    question: How do I reject a transaction query that's still pending?
  - id: BulkProcessTransactionQueries
    intent: Approve, reject or pend many transaction queries
    question: Can I approve, reject or pend several transaction queries in one call?
  phrasing_ops: 5
  slug: partnerize-campaign-transaction-queries-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign v3 API from Partnerize — 2 operation(s) for campaign v3.
  name: Partnerize Campaign v3 API
  phrasing_intents:
  - id: listCampaigns
    intent: List campaigns
    question: Which campaigns does my brand run?
  - id: getCampaign
    intent: Get a campaign
    question: What are the details of one campaign?
  - id: partialUpdateCampaign
    intent: Update a campaign
    question: Can I change a campaign's settings?
  phrasing_ops: 3
  slug: partnerize-campaign-v3-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Campaign is owned by a Brand and a Brand may have multiple Campaigns. A Campaign represents an entity which the Brand uses to represent something that they wish to allow Partners the chance to promo
  name: Partnerize Campaigns API
  phrasing_intents:
  - id: listAllCampaigns
    intent: List all campaigns on the network
    question: Which campaigns are attached to my network account?
  - id: createACampaign
    intent: Create a campaign
    question: How do I create a new campaign for my brand?
  - id: RetrieveACampaign
    intent: Get a campaign
    question: What are the details of one campaign?
  - id: DeleteACampaign
    intent: Delete a campaign
    question: How do I retire a campaign?
  - id: UpdateACampaign
    intent: Update a campaign
    question: How do I change the destination URL of an existing campaign?
  - id: ListAllBrandCampaigns
    intent: List a brand's campaigns
    question: Which campaigns belong to a particular brand?
  phrasing_ops: 6
  slug: partnerize-campaigns-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaigns (v1) API from Partnerize — 1 operation(s) for campaigns (v1).
  name: Partnerize Campaigns (v1) API
  phrasing_intents:
  - id: ListCampaigns
    intent: List a partner's campaigns
    question: Which campaigns is my partner participating in?
  - id: RequestAccessToCampaigns
    intent: Request access to campaigns
    question: How do I request access to campaigns I'm not yet participating in?
  phrasing_ops: 2
  slug: partnerize-campaigns-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for analysing click data
  name: Partnerize Clicks API
  phrasing_intents:
  - id: postClicksCount
    intent: Count partner clicks across date ranges
    question: How many clicks did a partner get over a date range?
  - id: postClicksExplode
    intent: Break down partner clicks by dimension
    question: How are a partner's clicks split across campaigns or devices?
  - id: postClicksFilter
    intent: List values for a partner click dimension
    question: What campaigns or devices exist for a partner's clicks?
  - id: postClicksTimeseries
    intent: Chart partner clicks over time
    question: How have a partner's clicks trended day by day?
  - id: postV3BrandAnalyticsClicksCount
    intent: Count brand clicks across date ranges
    question: How many clicks did a brand's campaigns get over a date range?
  - id: postV3BrandAnalyticsClicksExplode
    intent: Break down brand clicks by dimension
    question: How are a brand's campaign clicks split across dimensions?
  - id: postV3BrandAnalyticsClicksFilter
    intent: List values for a brand click dimension
    question: What values exist for a brand click dimension?
  - id: postV3BrandAnalyticsClicksTimeseries
    intent: Chart brand clicks over time
    question: How have a brand's campaign clicks trended over time?
  phrasing_ops: 8
  slug: partnerize-clicks-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Commission Groups API from Partnerize — 1 operation(s) for commission groups.
  name: Partnerize Commission Groups API
  phrasing_intents:
  - id: getV3NetworkByNetworkIdCommissionGroups
    intent: List commission groups for a network
    question: What commission groups exist for a network?
  phrasing_ops: 1
  slug: partnerize-commission-groups-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Commission Groups (v1) API from Partnerize — 1 operation(s) for commission groups (v1).
  name: Partnerize Commission Groups (v1) API
  phrasing_intents:
  - id: get-partner-commission-groups
    intent: List a partner's commission groups
    question: Which commission groups does a publisher belong to?
  phrasing_ops: 1
  slug: partnerize-commission-groups-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Commissions
  name: Partnerize Commissions API
  phrasing_intents:
  - id: get-publisher-commissions-default
    intent: Get a partner's default commission
    question: What default commission does a partner earn on a campaign?
  - id: get-publisher-commissions-campaign
    intent: List a partner's campaign commissions
    question: Which standard, voucher and promotional commissions apply to a partner on a campaign?
  - id: get-active-publisher-commissions
    intent: List a partner's active commissions
    question: What standard, voucher and promotional commissions are currently active for a partner?
  - id: get-commissions
    intent: List a campaign's upcoming and active commissions
    question: Which standard commissions are upcoming or active on a campaign?
  - id: create-commission
    intent: Create a standard commission
    question: How do I add a new standard commission to a campaign?
  - id: get-commission
    intent: Get a standard commission
    question: What are the rates and dates of a standard commission?
  - id: update-commission
    intent: Update a standard commission
    question: How do I change the end date of an active standard commission?
  - id: migrate-commission
    intent: Migrate a V1 commission to V2
    question: Can I migrate an older V1 commission to the V2 format?
  phrasing_ops: 9
  slug: partnerize-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Commissions CSV Download
  name: Partnerize Commissions CSV Download API
  phrasing_intents:
  - id: get-commission-csv-download
    intent: Download a campaign's commission CSV
    question: How do I download every commission type for a campaign as a CSV?
  phrasing_ops: 1
  slug: partnerize-commissions-csv-download-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Communication Templates API from Partnerize — 3 operation(s) for communication templates.
  name: Partnerize Communication Templates API
  phrasing_intents:
  - id: list-communication-template
    intent: List communication templates
    question: Which email templates are available for attribution emails?
  - id: create-communication-template
    intent: Create a communication template
    question: How do I create a new attribution email template?
  - id: read-communication-template
    intent: Get a communication template
    question: How do I view one communication template?
  - id: patch-communication-template
    intent: Update a communication template
    question: How do I edit an existing attribution template?
  - id: delete-communication-template
    intent: Delete a communication template
    question: How do I delete an old attribution template?
  - id: fetch-communication-template-thumbnail
    intent: Get a communication template's thumbnail
    question: How do I get the thumbnail image of a communication template?
  phrasing_ops: 6
  slug: partnerize-communication-templates-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Communications API from Partnerize — 7 operation(s) for communications.
  name: Partnerize Communications API
  phrasing_intents:
  - id: get-communications
    intent: List draft and sent communications
    question: Which draft communications have I created?
  - id: create-communication
    intent: Create a draft communication
    question: How do I create a draft email communication?
  - id: get-communication
    intent: Get a communication
    question: What are the details of a specific communication?
  - id: update-communication
    intent: Update a draft communication
    question: How do I change the subject or recipients of a draft communication?
  - id: delete-communication
    intent: Delete a draft communication
    question: How do I delete a draft communication I no longer need?
  - id: get-communication-content
    intent: Get the HTML content of a communication
    question: What HTML is inside a communication?
  - id: update-communication-content
    intent: Replace a communication's HTML content
    question: How do I change the HTML of an existing communication?
  - id: send-communication-preview
    intent: Preview a communication
    question: How do I preview how a communication will look before sending it?
  phrasing_ops: 11
  slug: partnerize-communications-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Conversion Metrics API from Partnerize — 1 operation(s) for conversion metrics.
  name: Partnerize Conversion Metrics API
  phrasing_intents:
  - id: ListConversionMetrics
    intent: List conversion metrics
    question: What conversion metrics can I report on?
  phrasing_ops: 1
  slug: partnerize-conversion-metrics-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Conversion Types API from Partnerize — 1 operation(s) for conversion types.
  name: Partnerize Conversion Types API
  phrasing_intents:
  - id: ListConversionType
    intent: List conversion types
    question: What conversion types are available for tracking conversions?
  phrasing_ops: 1
  slug: partnerize-conversion-types-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for analysing conversion data
  name: Partnerize Conversions API
  phrasing_intents:
  - id: postConversionsCount
    intent: Count partner conversions
    question: How many conversions did my partners generate last month?
  - id: postConversionsExplode
    intent: Break partner conversions into a table
    question: How are my partner conversions split out by brand or date?
  - id: postConversionsFilter
    intent: List partner conversion values for a dropdown
    question: Which partner conversion values can I filter by?
  - id: postConversionsTimeseries
    intent: Chart partner conversion totals over time
    question: How do I chart partner conversions for each day over a date range?
  - id: postV3BrandAnalyticsConversionsCount
    intent: Count brand conversions
    question: How many conversions did the brand generate?
  - id: postV3BrandAnalyticsConversionsExplode
    intent: Break brand conversions into a table
    question: How are the brand's conversions split out by brand or date?
  - id: postV3BrandAnalyticsConversionsFilter
    intent: List brand conversion values for a dropdown
    question: Which brand conversion values can I filter by?
  - id: postV3BrandAnalyticsConversionsTimeseries
    intent: Chart brand conversions over time
    question: How do I plot the brand's conversions per week on a time-based chart?
  phrasing_ops: 8
  slug: partnerize-conversions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Countries API from Partnerize — 1 operation(s) for countries.
  name: Partnerize Countries API
  phrasing_intents:
  - id: ListAllCountries
    intent: List countries
    question: Which countries are available for tracking?
  phrasing_ops: 1
  slug: partnerize-countries-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'A Brand may wish to offer pre-generated _Creative_ so that the Partners can advertise the Brand easily. It is possible to categorise Creative with tags and there are 3 distinct Creative formats: Image'
  name: Partnerize Creatives API
  phrasing_intents:
  - id: ListAllCreativesForACampaign
    intent: List a campaign's creatives
    question: What creatives are attached to a campaign?
  - id: CreateCampaignCreatives
    intent: Add creatives to a campaign
    question: How do I add new creatives to a campaign?
  - id: UpdateCampaignCreatives
    intent: Update a campaign's creatives
    question: How do I change the creatives on a campaign?
  - id: ListAllCreativeTagsForCampaign
    intent: List a campaign's creative tags
    question: Which creative tags are on a campaign?
  - id: CreateCampaignCreativeTags
    intent: Add creative tags to a campaign
    question: How do I add new tags to a campaign's creatives?
  - id: UpdateCampaignCreativeTags
    intent: Update a campaign's creative tags
    question: How do I change the tags on a campaign's creatives?
  - id: DeleteCampaignCreativeTags
    intent: Delete a campaign's creative tags
    question: How do I remove tags from a campaign's creatives?
  - id: ListAllCreativesForACampaignByTags
    intent: List a campaign's creatives filtered by tags
    question: Which creatives on a campaign match certain tags?
  phrasing_ops: 8
  slug: partnerize-creatives-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Creatives (v1) API from Partnerize — 2 operation(s) for creatives (v1).
  name: Partnerize Creatives (v1) API
  phrasing_intents:
  - id: ListAllCreativesOnEachParticipatingCampaign
    intent: List creatives across all campaigns
    question: Which creatives are available across every campaign a publisher participates in?
  - id: ListCreativesOnACampaign
    intent: List creatives on one campaign
    question: What creatives are available for a specific campaign?
  phrasing_ops: 2
  slug: partnerize-creatives-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Currencies API from Partnerize — 1 operation(s) for currencies.
  name: Partnerize Currencies API
  phrasing_intents:
  - id: ListAllCurrencies
    intent: List all supported currencies
    question: Which currencies can I pay partners in?
  phrasing_ops: 1
  slug: partnerize-currencies-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Currency countries API from Partnerize — 1 operation(s) for currency countries.
  name: Partnerize Currency countries API
  phrasing_intents:
  - id: ListCountryCurrencyCombinations
    intent: List country and currency combinations
    question: Which countries and currencies are supported for attribution?
  phrasing_ops: 1
  slug: partnerize-currency-countries-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for current User
  name: Partnerize Current User API
  phrasing_intents:
  - id: updateCurrentUser
    intent: Update my own user profile
    question: How do I change the email on my own Partnerize user account?
  - id: patchV3BrandUser
    intent: Update the signed-in user's profile
    question: Can I change the email address on the user I'm signed in as?
  phrasing_ops: 2
  slug: partnerize-current-user-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Manage partner specific terms and conditions. You can use this group of endpoints to create custom terms and conditions for certain partners.
  name: Partnerize Custom Terms and Conditions API
  phrasing_intents:
  - id: CreateCustomTermsAndConditions
    intent: Create custom terms for partners
    question: How do I add custom terms and conditions to a campaign?
  - id: ListTermsAndConditionsForAGivenCampaign
    intent: List a campaign's custom terms
    question: What custom terms and conditions apply to a campaign?
  - id: readPartnerCampaignCustomTerms
    intent: Get a partner's custom terms
    question: What custom terms does a partner see on a campaign?
  - id: deleteCampaignCustomTerms
    intent: Delete a campaign's custom terms
    question: How do I remove custom terms from a campaign?
  - id: createAssocCampaignCustomTerms
    intent: Associate custom terms with partners
    question: How do I attach custom terms to partners?
  - id: deleteAssocCampaignCustomTerms
    intent: Remove partner associations from custom terms
    question: How do I unlink partners from custom terms?
  phrasing_ops: 6
  slug: partnerize-custom-terms-and-conditions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Databases API from Partnerize — 2 operation(s) for databases.
  name: Partnerize Databases API
  phrasing_intents:
  - id: ListPartnerDatabases
    intent: List a partner's databases
    question: Which databases are attached to my partner account?
  - id: CreatePartnerDatabase
    intent: Create a partner database
    question: How do I add a new database to a partner account?
  - id: UpdatePartnerDatabases
    intent: Update a partner's databases
    question: How do I change the databases linked to a partner?
  - id: RetrieveAPartnerDatabase
    intent: Get one partner database
    question: What are the details of a specific database on my partner account?
  phrasing_ops: 4
  slug: partnerize-databases-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Brand may want to offer a specific Deal to Partners on a specific Campaign. These Deals represent a timed promotion which can be programmatically ingested into the Partner's platform and offered dyn
  name: Partnerize Deals API
  phrasing_intents:
  - id: ListAllCampaignDeals
    intent: List a campaign's deals
    question: What deals are running on a campaign?
  - id: CreateACampaignDeal
    intent: Create a deal on a campaign
    question: How do I add a new offer to a campaign?
  - id: RetrieveACampaignDeal
    intent: Get one campaign deal
    question: What are the details of a specific campaign deal?
  - id: UpdateACampaignDeal
    intent: Update a campaign deal
    question: Can I change the end date or coupon code of an existing campaign deal?
  - id: DeleteACampaign
    intent: Delete a campaign deal
    question: How do I remove a deal from a campaign?
  phrasing_ops: 5
  slug: partnerize-deals-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints dealing with the management of tracking deep link domains
  name: Partnerize Deep link domains API
  phrasing_intents:
  - id: get_deeplink_domains
    intent: List a brand's allowed deep link domains
    question: Which websites are allowed to deep link into my brand?
  - id: add_deeplink_domains
    intent: Add allowed deep link domains to a brand
    question: How do I allow new websites to deep link into my brand?
  - id: delete_deeplink_domains
    intent: Remove allowed deep link domains from a brand
    question: How do I stop deep linking from certain domains for a brand?
  phrasing_ops: 3
  slug: partnerize-deep-link-domains-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Devices API from Partnerize — 1 operation(s) for devices.
  name: Partnerize Devices API
  phrasing_intents:
  - id: ListAllDevices
    intent: List device types
    question: What device types can I track?
  phrasing_ops: 1
  slug: partnerize-devices-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Discovery Settings API from Partnerize — 1 operation(s) for discovery settings.
  name: Partnerize Discovery Settings API
  phrasing_intents:
  - id: getMarketplaceBrands
    intent: List brands' campaign discovery settings
    question: Which of my network's brands have campaign discovery turned on?
  - id: updateMarketplaceBrands
    intent: Update brands' campaign discovery settings
    question: How do I turn campaign discovery on or off for my brands?
  phrasing_ops: 2
  slug: partnerize-discovery-settings-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Exclusive codes are assigned to a partner. If a partner’s exclusive code is redeemed, the partner wins the sale - even if they don’t contribute any clicks.
  name: Partnerize Exclusive Code API
  phrasing_intents:
  - id: get-v2-attribution-exclusive-codes
    intent: List exclusive codes in a campaign
    question: What exclusive codes are configured for a campaign?
  - id: post-v2-campaigns-campaignId-attribution-exclusive-codes
    intent: Create an exclusive code
    question: How do I create a new exclusive code for a partner?
  - id: bulk-delete-v2-campaigns-campaignId-attribution-exclusive-codes
    intent: Delete several exclusive codes
    question: Can I delete several exclusive codes at once?
  - id: get-campaigns-campaignId-attribution-exclusive-codes-id
    intent: Get an exclusive code
    question: What partner and dates are set on one exclusive code?
  - id: patch-v2-campaigns-campaignId-attribution-exclusive-codes-id
    intent: Update an exclusive code
    question: Can I extend the expiry date of an exclusive code?
  - id: delete-campaigns-campaignId-attribution-exclusive-codes-id
    intent: Delete an exclusive code
    question: How do I remove one exclusive code from a campaign?
  phrasing_ops: 6
  slug: partnerize-exclusive-code-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Depending on the query parameters, an export request may need to be processed asynchronously. When that happens a background job will be automatically created, and the API response will describe the j
  name: Partnerize Exports API
  phrasing_intents:
  - id: ExportClicks
    intent: Export a granular click report
    question: How do I get a CSV of every click a partner made over a period?
  - id: ExportConversions
    intent: Export a basket-level conversion report
    question: Can I get each order basket line item in a conversion export?
  - id: ExportConversionItems
    intent: Export individual conversion items
    question: How do I see each item in a conversion with its own commission row?
  phrasing_ops: 3
  slug: partnerize-exports-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Feeds (v1) API from Partnerize — 1 operation(s) for feeds (v1).
  name: Partnerize Feeds (v1) API
  phrasing_intents:
  - id: ListAllAvailableFeeds
    intent: List feeds available to a publisher
    question: Which feed files are available to my publisher account?
  phrasing_ops: 1
  slug: partnerize-feeds-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Filter Sets API from Partnerize — 1 operation(s) for filter sets.
  name: Partnerize Filter Sets API
  phrasing_intents:
  - id: DeleteCampaignGroupSavedReport
    intent: Delete a saved report from a campaign group
    question: How do I remove a saved report from a campaign group?
  phrasing_ops: 1
  slug: partnerize-filter-sets-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for analysing impression data
  name: Partnerize Impressions API
  phrasing_intents:
  - id: postImpressionsCount
    intent: Count partner impressions
    question: How many impressions did my partner generate?
  - id: postImpressionsExplode
    intent: Break down partner impressions
    question: Which partner campaigns drove the most impressions?
  - id: postImpressionsFilter
    intent: List partner impression values for a dropdown
    question: What values are available for a partner impression dimension?
  - id: postImpressionsTimeseries
    intent: Chart partner impressions over time
    question: How have partner impressions trended over time?
  - id: postV3BrandAnalyticsImpressionsCount
    intent: Count brand impressions
    question: How many impressions did my brand generate?
  - id: postV3BrandAnalyticsImpressionsExplode
    intent: Break down brand impressions
    question: Which brand campaigns drove the most impressions?
  - id: postV3BrandAnalyticsImpressionsFilter
    intent: List brand impression values for a dropdown
    question: What values are available for a brand impression dimension?
  - id: postV3BrandAnalyticsImpressionsTimeseries
    intent: Chart brand impressions over time
    question: How have brand impressions trended over time?
  phrasing_ops: 8
  slug: partnerize-impressions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Define a period leading up to the time of purchase where clicks will be ignored and not attributed with a commission. Helps prevent last-click poaching.
  name: Partnerize In-Cart API
  phrasing_intents:
  - id: get-v2-attribution-in-cart
    intent: Get a campaign's in-cart settings
    question: What in-cart attribution settings are configured for a campaign?
  - id: post-v2-attribution-in-cart
    intent: Update a campaign's in-cart settings
    question: How do I change the in-cart attribution threshold for a campaign?
  phrasing_ops: 2
  slug: partnerize-in-cart-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Incidents API from Partnerize — 7 operation(s) for incidents.
  name: Partnerize Incidents API
  phrasing_intents:
  - id: get-incidents
    intent: List fraud incidents in a campaign
    question: Which fraudulent claims have been raised against partners in my campaign?
  - id: get-incident
    intent: Get one fraud incident
    question: What details are in a specific fraud incident?
  - id: delete-incident
    intent: Dismiss a fraud incident
    question: How do I dismiss a fraud incident I no longer consider valid?
  - id: get-incidents-aggregation
    intent: Total fraud incidents by day
    question: How many fraud incidents happened each day in a date range?
  - id: fraud-reject-partner
    intent: Reject a partner for fraud
    question: How do I stop a partner from earning commissions after a fraud claim?
  - id: fraud-reject-conversions
    intent: Reject fraudulent conversions
    question: Can I void the conversions that came from a fraudulent claim?
  - id: fraud-pend-conversions
    intent: Set fraudulent conversions to pending
    question: Can I hold fraudulent conversions in pending status instead of rejecting them?
  - id: get-incident-partners
    intent: List partners with fraud incidents
    question: Which partners have fraud incidents across my campaign?
  phrasing_ops: 8
  slug: partnerize-incidents-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: So that Brands can receive payment for all approved conversion events they have generated across a Brand's Campaigns, the Brand must raise an Invoice and send payment to Partnerize. Once the payment h
  name: Partnerize Invoices API
  phrasing_intents:
  - id: ListAllInvoices
    intent: List an advertiser's invoices
    question: Which invoices has my advertiser created?
  - id: RetrieveAnInvoice
    intent: View one invoice
    question: How do I open a single invoice?
  phrasing_ops: 2
  slug: partnerize-invoices-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Jobs API from Partnerize — 6 operation(s) for jobs.
  name: Partnerize Jobs API
  phrasing_intents:
  - id: get_jobs
    intent: List attribution jobs
    question: What jobs have been run for my account?
  - id: get_job
    intent: Get an attribution job
    question: What is the status of a particular attribution job?
  - id: get_job_tasks
    intent: List tasks in an attribution job
    question: Which tasks are in a given attribution job?
  - id: get_task
    intent: Get a task in an attribution job
    question: What happened when a specific task in an attribution job ran?
  - id: replay_job
    intent: Replay an attribution job
    question: Can I re-run an entire attribution job that failed?
  - id: postV3JobsByJobIDTasksByTaskIDReplay
    intent: Replay a task in an attribution job
    question: Can I retry just one failed task inside an attribution job?
  phrasing_ops: 6
  slug: partnerize-jobs-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Jobs (v1) API from Partnerize — 1 operation(s) for jobs (v1).
  name: Partnerize Jobs (v1) API
  phrasing_intents:
  - id: get_job_v1
    intent: Get a v1 job
    question: How do I check the status of a v1 job?
  phrasing_ops: 1
  slug: partnerize-jobs-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Locales API from Partnerize — 1 operation(s) for locales.
  name: Partnerize Locales API
  phrasing_intents:
  - id: ListAllLocales
    intent: List all locales
    question: Which locales are available for attribution?
  phrasing_ops: 1
  slug: partnerize-locales-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Based on all tracked events, a real-time cache of currencies and non standard conversion and conversion item attributes are kept for all Campaigns and Partners. This endpoint can be used to determine '
  name: Partnerize Meta Attributes API
  phrasing_intents:
  - id: ListAllMetaAttributesForCampaign
    intent: List a campaign's meta attributes
    question: What meta attributes are set on a campaign?
  phrasing_ops: 1
  slug: partnerize-meta-attributes-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Meta Fields Endpoints
  name: Partnerize Meta Fields API
  phrasing_intents:
  - id: get-meta-fields
    intent: List meta fields for commission filtering
    question: Which meta fields can I use to filter commissions for a campaign?
  - id: get-tier-meta-fields
    intent: List meta fields for commission tiers
    question: What meta fields can I use to define commission tiers?
  phrasing_ops: 2
  slug: partnerize-meta-fields-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Metrics API from Partnerize — 1 operation(s) for metrics.
  name: Partnerize Metrics API
  phrasing_intents:
  - id: get-fraud-metrics
    intent: Get fraud metrics for a campaign
    question: How many fraud incidents were reported for a campaign?
  phrasing_ops: 1
  slug: partnerize-metrics-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Information about the brands the authenticated partner is associated with
  name: Partnerize My Brands API
  phrasing_intents:
  - id: listMyBrands
    intent: List brands my partner account is associated with
    question: Which brands is my partner account linked to?
  phrasing_ops: 1
  slug: partnerize-my-brands-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Brand can view all Partners who are created on their network. This endpoint is not specific to a Campaign, therefore it pools all available Partners who have been created or are able to access their
  name: Partnerize Network Partners API
  phrasing_intents:
  - id: createNetworkPartners
    intent: Create a partner on the network
    question: How do I add a new partner to my network without a user account?
  - id: createNetworkUserPartners
    intent: Create a partner with a user account
    question: Can I create a partner who can log in to the Partnerize platform?
  - id: listAllPartnersOnTheNetwork
    intent: List all partners on a network
    question: Which partners are on my network?
  - id: updatePartnersNetworkStatus
    intent: Update partners' network status
    question: How do I change a partner's network status?
  phrasing_ops: 4
  slug: partnerize-network-partners-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Network Terms and Conditions Acknowledgments (v3) API from Partnerize — 1 operation(s) for network terms and conditions acknowledgments (v3).
  name: Partnerize Network Terms and Conditions Acknowledgments (v3) API
  phrasing_intents:
  - id: postV3BrandNetworkTermsAndConditionsAcknowledgments
    intent: Acknowledge network terms and conditions
    question: How do I acknowledge network T&Cs for a brand?
  phrasing_ops: 1
  slug: partnerize-network-terms-and-conditions-acknowledgments-v3-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Terms and conditions endpoint that returns terms and conditions that must be accepted by a partner to join the network.
  name: Partnerize Network Terms and Conditions API
  phrasing_intents:
  - id: List-network-terms-and-conditions
    intent: List a network's terms and conditions
    question: What are the terms and conditions for a network in a given country and locale?
  phrasing_ops: 1
  slug: partnerize-network-terms-and-conditions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Network Terms and Conditions (v3) API from Partnerize — 1 operation(s) for network terms and conditions (v3).
  name: Partnerize Network Terms and Conditions (v3) API
  phrasing_intents:
  - id: getV3BrandNetworkTermsAndConditions
    intent: List network terms and conditions
    question: Which network terms and conditions must a brand accept?
  phrasing_ops: 1
  slug: partnerize-network-terms-and-conditions-v3-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: All API calls are contextual to the User that is making the request, and all User accounts are associated with the Network that they are created on. Each network has a unique `application_user_key`.
  name: Partnerize Networks API
  phrasing_intents:
  - id: listNetworks
    intent: Get my network details
    question: Which network am I authenticated against?
  phrasing_ops: 1
  slug: partnerize-networks-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Paid Search Violations API from Partnerize — 2 operation(s) for paid search violations.
  name: Partnerize Paid Search Violations API
  phrasing_intents:
  - id: postV3BrandParticipationsByParticipationIdPaidSearchViolation
    intent: Record a paid search violation
    question: How do I flag a brand's paid search as a violation?
  - id: getV3BrandParticipationsByParticipationIdPaidSearchViolation
    intent: List paid search violations for a participation
    question: Has a brand's paid search been flagged for a violation?
  - id: deleteV3BrandParticipationsByParticipationIdPaidSearchViolationByPaidSearchViolationId
    intent: End or delete a paid search violation
    question: How do I end a paid search violation early?
  phrasing_ops: 3
  slug: partnerize-paid-search-violations-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Before Partners can generate conversions for a Campaign, they must be approved to do so. A Partner can apply to be part of a Campaign, or the Brand can choose to add the Partner(s) of their choice to '
  name: Partnerize Participating Partners API
  phrasing_intents:
  - id: ListAllParticipatingPartners
    intent: List partners participating in a campaign
    question: Which partners are participating in a given campaign?
  - id: update-partner-participation
    intent: Add partners to a campaign
    question: How do I add new publishers to a campaign?
  - id: RetrieveAParticipatingPartner
    intent: View one participating partner
    question: What is the status of one partner in a campaign?
  phrasing_ops: 3
  slug: partnerize-participating-partners-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Participations API from Partnerize — 1 operation(s) for participations.
  name: Partnerize Participations API
  phrasing_intents:
  - id: listPartnerParticipations
    intent: List a partner's participation in campaigns
    question: Which campaigns is my partner participating in?
  phrasing_ops: 1
  slug: partnerize-participations-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Clicks API from Partnerize — 1 operation(s) for partner clicks.
  name: Partnerize Partner Clicks API
  phrasing_intents:
  - id: partner-clicks
    intent: Download a partner click report
    question: Can I get a partner's click data for a date range?
  phrasing_ops: 1
  slug: partnerize-partner-clicks-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Partner Commissions Endpoints
  name: Partnerize Partner Commissions API
  phrasing_intents:
  - id: get-publisher-commissions
    intent: Get a partner's commission rates
    question: What commission rates does a partner earn on a campaign?
  phrasing_ops: 1
  slug: partnerize-partner-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Conversions API from Partnerize — 1 operation(s) for partner conversions.
  name: Partnerize Partner Conversions API
  phrasing_intents:
  - id: partner-conversions
    intent: Download a partner's conversion report
    question: How much has a partner earned in conversions over a date range?
  phrasing_ops: 1
  slug: partnerize-partner-conversions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Details API from Partnerize — 1 operation(s) for partner details.
  name: Partnerize Partner Details API
  phrasing_intents:
  - id: getPartner
    intent: Get a partner's details
    question: How do I look up a publisher's details by ID?
  - id: updatePartner
    intent: Update a partner's details
    question: Can I change a partner's contact email or VAT number?
  phrasing_ops: 2
  slug: partnerize-partner-details-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Campaign owner can organise Partners into Partner Groups, also known as Commission Groups. These Groups can be used for Reporting purposes, Commission offers and Voucher Code allocation.
  name: Partnerize Partner Groups API
  phrasing_intents:
  - id: ListPartnerGroups
    intent: List partner groups in a campaign
    question: Which partner groups belong to a campaign?
  - id: RetrieveAPartnerGroup
    intent: Get one partner group
    question: What are the details of a single partner group?
  - id: CreatePartnerGroups
    intent: Create partner groups
    question: How do I create new partner groups?
  - id: UpdatePartner(Commission)Groups
    intent: Update partner groups
    question: How do I change existing partner groups?
  phrasing_ops: 4
  slug: partnerize-partner-groups-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Payable API from Partnerize — 1 operation(s) for partner payable.
  name: Partnerize Partner Payable API
  phrasing_intents:
  - id: partner-payable
    intent: Get a partner's payable commission
    question: How much commission is owed to a partner?
  phrasing_ops: 1
  slug: partnerize-partner-payable-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Whitelisting API from Partnerize — 1 operation(s) for partner whitelisting.
  name: Partnerize Partner Whitelisting API
  phrasing_intents:
  - id: get-whitelisted-partners
    intent: List partners whitelisted for fraud
    question: Which partners are on the fraud whitelist for a campaign?
  - id: fraud-whitelist-partner
    intent: Whitelist a trusted partner
    question: How do I trust a partner so their clicks aren't blocked for fraud?
  - id: delete-whitelisted-partner
    intent: Remove a partner from the fraud whitelist
    question: How do I stop trusting a partner on a campaign?
  phrasing_ops: 3
  slug: partnerize-partner-whitelisting-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Partnerize Tag features are what power the Partnerize Tag, delivering Partnerize functionality to websites through the Partnerize Tag. <br><br> Partnerize Tag Features come in all shapes and sizes dep
  name: Partnerize Tag Features API
  phrasing_intents:
  - id: listPartnerizeTagFeatures
    intent: List features available for tags
    question: Which features can I enable on a Partnerize tag?
  - id: listPartnerizeTagEnabledFeatures
    intent: List features enabled on a partner tag
    question: Which features are currently turned on for my partner tag?
  - id: enablePartnerizeTagFeature
    intent: Enable a feature on a partner tag
    question: How do I turn on a feature for a partner tag?
  - id: disablePartnerizeTagFeature
    intent: Disable a feature on a partner tag
    question: How do I turn off a feature on a partner tag?
  - id: getV3BrandPartnerizeTagsFeatures
    intent: List features available to tags
    question: Which tag features can I enable on my Partnerize tag?
  - id: getV3BrandPartnerizeTagsByTagIdFeatures
    intent: List features enabled on a brand tag
    question: Which features are currently turned on for my brand tag?
  - id: postV3BrandPartnerizeTagsByTagIdFeatures
    intent: Enable a feature on a brand tag
    question: How do I turn on a feature for a brand tag?
  - id: deleteV3BrandPartnerizeTagsByTagIdFeaturesByFeatureName
    intent: Disable a feature on a brand tag
    question: How do I turn off a feature on a brand tag?
  phrasing_ops: 8
  slug: partnerize-partnerize-tag-features-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Partnerize Tags allow the creation, management and automated serving of various Partnerize features into websites. <br><br> All generated Partnerize Tags include a `url` of which can be embedded into '
  name: Partnerize Tags API
  phrasing_intents:
  - id: listPartnerizeTags
    intent: List partner-level Partnerize Tags
    question: Which Partnerize Tags are available to my partner?
  - id: createPartnerizeTag
    intent: Create a partner-level Partnerize Tag
    question: How do I create a new Partnerize Tag for my partner?
  - id: getPartnerizeTag
    intent: Get a partner-level Partnerize Tag
    question: What scope and features does a specific partner tag have?
  - id: updatePartnerizeTag
    intent: Update a partner-level Partnerize Tag
    question: Can I rename a partner tag or deactivate it?
  - id: deletePartnerizeTag
    intent: Delete a partner-level Partnerize Tag
    question: How do I delete a Partnerize Tag my partner no longer uses?
  - id: getV3BrandPartnerizeTags
    intent: List brand-level Partnerize Tags
    question: Which Partnerize Tags exist for a brand?
  - id: postV3BrandPartnerizeTags
    intent: Create a brand-level Partnerize Tag
    question: How do I create a Partnerize Tag for a brand?
  - id: getV3BrandPartnerizeTagsByPartnerizeTagId
    intent: Get a brand-level Partnerize Tag
    question: What scope and features does a brand tag have?
  phrasing_ops: 10
  slug: partnerize-partnerize-tags-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partnership Models API from Partnerize — 1 operation(s) for partnership models.
  name: Partnerize Partnership Models API
  phrasing_intents:
  - id: ListPartnershipModels
    intent: List partnership models
    question: What partnership models are available to set up?
  phrasing_ops: 1
  slug: partnerize-partnership-models-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Payment Details API from Partnerize — 1 operation(s) for payment details.
  name: Partnerize Payment Details API
  phrasing_intents:
  - id: ListPaymentDetails
    intent: List a partner's payment details
    question: What payment details have I set up for a partner?
  - id: CreatePaymentDetails
    intent: Set up payment details for a partner
    question: How do I add a payment method for a partner?
  phrasing_ops: 2
  slug: partnerize-payment-details-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Placeholders API from Partnerize — 1 operation(s) for placeholders.
  name: Partnerize Placeholders API
  phrasing_intents:
  - id: get-communication-placeholders
    intent: List communication placeholders
    question: What placeholders can I use in emails and notifications?
  phrasing_ops: 1
  slug: partnerize-placeholders-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Platform Communications API from Partnerize — 5 operation(s) for platform communications.
  name: Partnerize Platform Communications API
  phrasing_intents:
  - id: get-platform-communication-events
    intent: List events that trigger platform communications
    question: Which events can trigger a platform communication?
  - id: create-platform-communication
    intent: Create a platform communication
    question: How do I send an email automatically when an event happens?
  - id: get-platform-communications
    intent: List existing platform communications
    question: What platform communications are set up?
  - id: delete-platform-communication
    intent: Delete a platform communication
    question: How do I stop a platform communication from being sent?
  - id: update-platform-communication
    intent: Update a platform communication's HTML content
    question: How do I change the message body of an existing platform communication?
  - id: get-platform-communication-content
    intent: Get a platform communication's HTML content
    question: What HTML does a platform communication currently send?
  - id: validate-platform-communication-content
    intent: Validate platform communication HTML
    question: How do I check that the HTML of a communication is valid before saving it?
  phrasing_ops: 7
  slug: partnerize-platform-communications-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Campaigns can have one preferred partner at any time. A sale will be attributed to a preferred partner if they contribute any clicks to that sale.
  name: Partnerize Preferred Partner API
  phrasing_intents:
  - id: get-v2-attribution-preferred-partner
    intent: List a campaign's preferred partners
    question: Which partners are set as preferred for a campaign?
  - id: post-v2-campaigns-campaignId-attribution-preferred-partners
    intent: Make a partner the preferred attribution partner
    question: For a campaign, how can I make one partner the preferred partner for a date range?
  - id: bulk-delete-v2-campaigns-campaignId-attribution-preferred-partners
    intent: Remove several preferred partners from a campaign
    question: Can I remove several preferred partners from a campaign at once?
  - id: delete-v2-campaigns-campaignId-attribution-preferred-partners-id
    intent: Remove one preferred partner
    question: How do I take a partner off a campaign's preferred list?
  - id: get-v2-campaigns-campaignId-attribution-preferred-partners-id
    intent: Get one preferred partner
    question: What partner and date range does one preferred partner entry cover?
  - id: patch-v2-campaigns-campaignId-attribution-preferred-partners-id
    intent: Update a preferred partner
    question: Can I change the partner or dates of an existing preferred partner?
  phrasing_ops: 6
  slug: partnerize-preferred-partner-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Brand may want to offer a selection of Product Feeds to their Partners on a specific Campaign. When a Product Feed is created, it will be periodically downloaded and parsed for all Partners who part
  name: Partnerize Product Feeds API
  phrasing_intents:
  - id: ListAllProductFeeds
    intent: List a campaign's product feeds
    question: Which product feeds are attached to a campaign?
  - id: CreateAProductFeedForACampaign
    intent: Create product feeds for a campaign
    question: How do I add a new product feed to a campaign?
  - id: UpdateACampaignFeed
    intent: Update a campaign's product feeds
    question: Can I deactivate a feed by setting active to no?
  phrasing_ops: 3
  slug: partnerize-product-feeds-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Promotional Commission Endpoints
  name: Partnerize Promotional Commissions API
  phrasing_intents:
  - id: get-publisher-commissions-promotion
    intent: List a partner's promotional commissions
    question: How much commission is a specific partner earning on a promotional campaign?
  - id: get-promotional-commissions
    intent: List a campaign's promotional commissions
    question: What promotional commissions are active or scheduled for a campaign?
  - id: create-promotional-commission
    intent: Create a promotional commission
    question: How do I add a new promotional commission to a campaign?
  - id: get-promotional-commission
    intent: Get a promotional commission
    question: What are the details of one promotional commission?
  - id: delete-promotional-commission
    intent: Delete a promotional commission
    question: How do I permanently remove a promotional commission?
  - id: update-promotional-commission
    intent: Modify a promotional commission
    question: Can I change the performance value of an existing promotional commission?
  - id: retire-promotional-commission
    intent: Retire a promotional commission
    question: How do I retire a promotional commission so it stops paying?
  phrasing_ops: 7
  slug: partnerize-promotional-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Promotional Methods API from Partnerize — 1 operation(s) for promotional methods.
  name: Partnerize Promotional Methods API
  phrasing_intents:
  - id: ListAllPromotionalMethod
    intent: List promotional methods
    question: What promotional methods can I use for tracking?
  phrasing_ops: 1
  slug: partnerize-promotional-methods-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Partner management endpoints
  name: Partnerize Publishers API
  phrasing_intents:
  - id: get-publishers
    intent: List publishers in a network
    question: Which publishers are signed up to my network?
  - id: export-publishers
    intent: Export publishers as CSV
    question: Can I download a CSV of all publishers in my network?
  - id: get-publisher-details
    intent: Get a publisher's details
    question: What are the details of one publisher in my network?
  - id: get-publishers-ids
    intent: List publisher IDs
    question: Can I get just the IDs of publishers in my network?
  - id: post-publisher-collection
    intent: Create a publisher collection
    question: Can I group publishers into a collection?
  - id: deleteV2NetworksByNetworkIdPartnerCollectionsByCollectionId
    intent: Delete a publisher collection
    question: Can I delete a publisher collection?
  - id: post-publisher-collection-partners
    intent: Add publishers to a collection
    question: Can I add publishers to an existing collection?
  - id: delete-publisher-collection-partners
    intent: Remove publishers from a collection
    question: Can I take publishers out of a collection?
  phrasing_ops: 8
  slug: partnerize-publishers-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Reporting Meta is functionality that allows Brands to generate reports based on specific meta data.
  name: Partnerize Reporting on Meta data API
  phrasing_intents:
  - id: ListAllMetaReportsForACampaign
    intent: List a campaign's Meta reports
    question: Which Meta reports have been saved for a campaign?
  - id: CreateMetaReport
    intent: Create a Meta report for a campaign
    question: How do I save a Meta report for a campaign?
  - id: DeleteMetaReport
    intent: Delete a Meta report
    question: How do I delete a Meta report I no longer need?
  - id: RetrieveMetaReport
    intent: Get a Meta report
    question: What are the settings of a saved Meta report?
  - id: ViewMetaReportResults
    intent: View a Meta report's results
    question: What are the results of a Meta report?
  - id: ListMetaValues
    intent: List a campaign's Meta values
    question: Which Meta values are available for a campaign?
  - id: ListMetaWhitelistKeys
    intent: List a campaign's Meta whitelist keys
    question: Which Meta keys are whitelisted for a campaign?
  phrasing_ops: 7
  slug: partnerize-reporting-on-meta-data-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Manage sets of filters for reporting. Those can be saved for either a single campaign or a campaign group.
  name: Partnerize Saved Reports API
  phrasing_intents:
  - id: RetrieveCampaignGroupSavedReport
    intent: Get a saved report for a campaign group
    question: How do I open a saved report for a campaign group?
  - id: UpdateCampaignGroupSavedReport
    intent: Update a saved report for a campaign group
    question: How do I rename a saved report for a campaign group?
  phrasing_ops: 2
  slug: partnerize-saved-reports-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Once funds have been received from the Brand, Partnerize will allocate all Commissions to the relevant Partners.
  name: Partnerize Self-billing API
  phrasing_intents:
  - id: ListAllSelfbills
    intent: List self-billing invoices
    question: Which self-billing invoices have I created?
  - id: RetrieveASelfbill
    intent: Get a self-billing invoice
    question: What are the details of one self-billing invoice?
  phrasing_ops: 2
  slug: partnerize-self-billing-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Split all CPA commissions between the initiator (first click), contributors (supporting click) and convertor (last click) in the click chain.
  name: Partnerize Split API
  phrasing_intents:
  - id: get-v2-campaigns-campaignId-attribution-split
    intent: Get a campaign's split attribution settings
    question: What split attribution settings are configured for a campaign?
  - id: patch-v2-campaigns-campaignId-attribution-split
    intent: Update a campaign's split attribution settings
    question: How do I change how a campaign splits attribution between initiator, contributor and converter?
  phrasing_ops: 2
  slug: partnerize-split-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Summary API from Partnerize — 1 operation(s) for summary.
  name: Partnerize Summary API
  phrasing_intents:
  - id: PartnerPaymentsSummary
    intent: Summarize a partner's conversion value
    question: How much money is pending, approved, confirmed, available and paid for my conversions?
  phrasing_ops: 1
  slug: partnerize-summary-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Suppressed codes are assigned to a campaign. If a suppressed code is matched, the sale is no longer rewarded - even if there are supporting clicks.
  name: Partnerize Suppressed Code API
  phrasing_intents:
  - id: get-v2-attribution-suppressed-codes
    intent: List a campaign's suppressed codes
    question: Which voucher codes are suppressed for a campaign?
  - id: post-v2-campaigns-campaignId-attribution-suppressed-codes
    intent: Suppress a voucher code
    question: How do I stop a voucher code from being attributed to a campaign?
  - id: bulk-delete-v2-campaigns-campaignId-attribution-suppressed-codes
    intent: Delete several suppressed codes
    question: Can I remove several suppressed codes at once?
  - id: get-campaigns-campaignId-attribution-suppressed-codes-id
    intent: Get a suppressed code
    question: What start and end dates does a suppressed code have?
  - id: patch-v2-campaigns-campaignId-attribution-suppressed-codes-id
    intent: Update a suppressed code
    question: Can I change the end date of a suppressed code?
  - id: delete-campaigns-campaignId-attribution-suppressed-codes-id
    intent: Delete a suppressed code
    question: How do I delete a single suppressed code?
  phrasing_ops: 6
  slug: partnerize-suppressed-code-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Terms and Conditions API from Partnerize — 2 operation(s) for terms and conditions.
  name: Partnerize Terms and Conditions API
  phrasing_intents:
  - id: RetrievePartnerCustomTermsAndConditions
    intent: Get a partner's custom terms
    question: How do I read the custom terms a partner wrote for a campaign?
  - id: getV2PublishersByPublisherIdCampaignsTerms?campaigns={campaigns}
    intent: Get combined terms for campaigns
    question: What terms apply to a partner's campaigns, with custom terms in place?
  phrasing_ops: 2
  slug: partnerize-terms-and-conditions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Tiered Commissions API from Partnerize — 1 operation(s) for tiered commissions.
  name: Partnerize Tiered Commissions API
  phrasing_intents:
  - id: get-publisher-commissions-tier
    intent: List a partner's tiered commissions
    question: What tiered commission rates does a partner earn on a campaign?
  phrasing_ops: 1
  slug: partnerize-tiered-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Commission Tiers Endpoints
  name: Partnerize Tiers API
  phrasing_intents:
  - id: get-commission-tiers
    intent: List a campaign's commission tiers
    question: Which commission tiers are active or upcoming for a campaign?
  - id: create-commission-tier
    intent: Create a commission tier
    question: How do I add a new commission tier to a campaign?
  - id: delete-commission-tier
    intent: Delete a commission tier
    question: Can I remove a commission tier from a campaign?
  - id: update-commission-tier
    intent: Modify a commission tier
    question: Can I change the end date of an existing commission tier?
  phrasing_ops: 4
  slug: partnerize-tiers-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Timezones API from Partnerize — 1 operation(s) for timezones.
  name: Partnerize Timezones API
  phrasing_intents:
  - id: ListAllTimezones
    intent: List all timezones
    question: Which timezone codes can I use for reporting?
  phrasing_ops: 1
  slug: partnerize-timezones-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Tracking Links API from Partnerize — 2 operation(s) for tracking links.
  name: Partnerize Tracking Links API
  phrasing_intents:
  - id: RetrieveTrackingLinks
    intent: List a partner's tracking links
    question: What short tracking links does a partner have?
  - id: CreateTrackingLinks
    intent: Create tracking links for a campaign
    question: How do I generate tracking links for a campaign?
  - id: RetrieveATrackingLink
    intent: Get one tracking link
    question: What destination and parameters does a specific tracking link have?
  - id: UpdateATrackingLink
    intent: Update a tracking link
    question: How do I deactivate a tracking link?
  phrasing_ops: 4
  slug: partnerize-tracking-links-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Traffic Sources API from Partnerize — 1 operation(s) for traffic sources.
  name: Partnerize Traffic Sources API
  phrasing_intents:
  - id: ListTrafficSources
    intent: List traffic source types
    question: What traffic source types can I use for tracking?
  phrasing_ops: 1
  slug: partnerize-traffic-sources-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Transaction Queries API from Partnerize — 3 operation(s) for transaction queries.
  name: Partnerize Transaction Queries API
  phrasing_intents:
  - id: ListTransactionQueries
    intent: List a publisher's transaction queries
    question: Which transaction queries has my publisher account created?
  - id: CreateTransactionQueries
    intent: Create transaction queries
    question: How do I submit a transaction query for a conversion that was missed?
  - id: DeleteATransactionQuery
    intent: Delete a transaction query
    question: Can I delete a transaction query after it has been approved?
  phrasing_ops: 3
  slug: partnerize-transaction-queries-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Transaction Query Reasons API from Partnerize — 2 operation(s) for transaction query reasons.
  name: Partnerize Transaction Query Reasons API
  phrasing_intents:
  - id: ListTransactionQueryReasons
    intent: List saved transaction query reasons
    question: What reasons can I save for rejecting transaction queries?
  - id: CreateATransactionQueryReason
    intent: Save a reason for rejecting transaction queries
    question: How do I add a reason I can reject transaction queries with?
  - id: DeleteATransactionQueryReason
    intent: Delete a saved transaction query reason
    question: How do I remove a saved transaction query reason?
  phrasing_ops: 3
  slug: partnerize-transaction-query-reasons-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The US States API from Partnerize — 1 operation(s) for us states.
  name: Partnerize US States API
  phrasing_intents:
  - id: ListUSStates
    intent: List US states
    question: Which US states are available for attribution?
  phrasing_ops: 1
  slug: partnerize-us-states-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The User Contexts API from Partnerize — 1 operation(s) for user contexts.
  name: Partnerize User Contexts API
  phrasing_intents:
  - id: ListAllUserContexts
    intent: List user context types
    question: Which user context types can I use for tracking?
  phrasing_ops: 1
  slug: partnerize-user-contexts-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Verticals API from Partnerize — 1 operation(s) for verticals.
  name: Partnerize Verticals API
  phrasing_intents:
  - id: ListAllVerticals
    intent: List all verticals
    question: Which verticals are available for attribution?
  phrasing_ops: 1
  slug: partnerize-verticals-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Voucher references a coupon code, or voucher code which the Brand offers to their customers to usually perform a price discount at the end of the transaction. Specific rules can be set to defined Vo
  name: Partnerize Voucher Codes API
  phrasing_intents:
  - id: ListAllVoucherCodes
    intent: List a campaign's voucher codes
    question: What voucher codes have been issued for a campaign?
  - id: CreateVoucherCodes
    intent: Create voucher codes
    question: How do I generate new discount codes for a campaign?
  - id: UpdateVoucherCodes
    intent: Update voucher codes
    question: Can I edit the codes or groups of existing voucher codes?
  - id: RetrieveAVoucherCode
    intent: Get one voucher code
    question: What are the details of a single voucher code?
  phrasing_ops: 4
  slug: partnerize-voucher-codes-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Voucher Codes (v1) API from Partnerize — 1 operation(s) for voucher codes (v1).
  name: Partnerize Voucher Codes (v1) API
  phrasing_intents:
  - id: ListCampaignVoucherCodes
    intent: List voucher codes for a campaign
    question: What voucher codes have been issued for a campaign?
  phrasing_ops: 1
  slug: partnerize-voucher-codes-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Voucher Commission Endpoints
  name: Partnerize Voucher Commissions API
  phrasing_intents:
  - id: get-publisher-commissions-voucher
    intent: List voucher commissions for a partner
    question: How much are my partners earning on voucher redemptions for a campaign?
  - id: get-voucher-commissions
    intent: List active and scheduled voucher commissions
    question: Which voucher commissions are active or scheduled for a campaign?
  - id: post-voucher-commission
    intent: Create a voucher commission
    question: How do I add a new voucher commission to a campaign?
  - id: get-voucher-commission
    intent: Get one voucher commission
    question: What are the details of a specific voucher commission?
  - id: putCampaignByCampaignIdOptimisationVoucherCommissionByCommissionId
    intent: Edit a voucher commission
    question: How do I change the performance value of an existing voucher commission?
  - id: delete-voucher-commission
    intent: Delete a scheduled voucher commission
    question: How do I remove a voucher commission that hasn't started yet?
  - id: retire-voucher-commission
    intent: Retire an active voucher commission
    question: How do I stop an active voucher commission from paying out?
  phrasing_ops: 7
  slug: partnerize-voucher-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Website Types API from Partnerize — 1 operation(s) for website types.
  name: Partnerize Website Types API
  phrasing_intents:
  - id: ListWebsiteTypes
    intent: List website types
    question: What website types can I attribute to?
  phrasing_ops: 1
  slug: partnerize-website-types-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Websites API from Partnerize — 2 operation(s) for websites.
  name: Partnerize Websites API
  phrasing_intents:
  - id: ListAllPartnerWebsites
    intent: List a partner's websites
    question: Which websites are attached to my partner account?
  - id: CreatePartnerWebsite
    intent: Create websites for a partner
    question: How do I add a new website to my partner account?
  - id: UpdatePartnerWebsites
    intent: Update a partner's websites
    question: How do I change the details of websites on my partner account?
  - id: RetrieveAPartnerWebsite
    intent: Get one partner website
    question: What are the details of a specific website on my partner account?
  phrasing_ops: 4
  slug: partnerize-websites-api
artifact_total: 223
collections:
- collection_type: open
  name: Partnerize Brands Attribution API
  slug: open-partnerize-attribution-api
- collection_type: open
  name: Partnerize Brands Attribution Available Commission API
  slug: open-partnerize-available-commission-api
- collection_type: open
  name: Partnerize Brands Attribution Brand Clicks API
  slug: open-partnerize-brand-clicks-api
- collection_type: open
  name: Partnerize Brands Attribution Brand Conversions API
  slug: open-partnerize-brand-conversions-api
- collection_type: open
  name: Partnerize Brands Attribution Brand Discovery (v2) API
  slug: open-partnerize-brand-discovery-v2-api
- collection_type: open
  name: Partnerize Attribution Brands API
  slug: open-partnerize-brands-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Conversions API
  slug: open-partnerize-campaign-conversions-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Extra Fields API
  slug: open-partnerize-campaign-extra-fields-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Group Campaigns API
  slug: open-partnerize-campaign-group-campaigns-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Invitations (v2) API
  slug: open-partnerize-campaign-invitations-v2-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign References (v1) API
  slug: open-partnerize-campaign-references-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Requests and Invites API
  slug: open-partnerize-campaign-requests-and-invites-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Requests (v2) API
  slug: open-partnerize-campaign-requests-v2-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Terms and Conditions Acknowledgments API
  slug: open-partnerize-campaign-terms-and-conditions-acknowledgments-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Terms and Conditions API
  slug: open-partnerize-campaign-terms-and-conditions-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Transaction Queries API
  slug: open-partnerize-campaign-transaction-queries-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign v3 API
  slug: open-partnerize-campaign-v3-api
- collection_type: open
  name: Partnerize Brands Attribution Campaigns API
  slug: open-partnerize-campaigns-api
- collection_type: open
  name: Partnerize Brands Attribution Campaigns (v1) API
  slug: open-partnerize-campaigns-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Clicks API
  slug: open-partnerize-clicks-api
- collection_type: open
  name: Partnerize Brands Attribution Commission Groups API
  slug: open-partnerize-commission-groups-api
- collection_type: open
  name: Partnerize Brands Attribution Commission Groups (v1) API
  slug: open-partnerize-commission-groups-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Commissions API
  slug: open-partnerize-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Commissions CSV Download API
  slug: open-partnerize-commissions-csv-download-api
- collection_type: open
  name: Partnerize Brands Attribution Communication Templates API
  slug: open-partnerize-communication-templates-api
- collection_type: open
  name: Partnerize Brands Attribution Communications API
  slug: open-partnerize-communications-api
- collection_type: open
  name: Partnerize Brands Attribution Conversion Metrics API
  slug: open-partnerize-conversion-metrics-api
- collection_type: open
  name: Partnerize Brands Attribution Conversion Types API
  slug: open-partnerize-conversion-types-api
- collection_type: open
  name: Partnerize Brands Attribution Conversions API
  slug: open-partnerize-conversions-api
- collection_type: open
  name: Partnerize Brands Attribution Countries API
  slug: open-partnerize-countries-api
- collection_type: open
  name: Partnerize Brands Attribution Creatives API
  slug: open-partnerize-creatives-api
- collection_type: open
  name: Partnerize Brands Attribution Creatives (v1) API
  slug: open-partnerize-creatives-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Currencies API
  slug: open-partnerize-currencies-api
- collection_type: open
  name: Partnerize Brands Attribution Currency countries API
  slug: open-partnerize-currency-countries-api
- collection_type: open
  name: Partnerize Brands Attribution Current User API
  slug: open-partnerize-current-user-api
- collection_type: open
  name: Partnerize Brands Attribution Custom Terms and Conditions API
  slug: open-partnerize-custom-terms-and-conditions-api
- collection_type: open
  name: Partnerize Brands Attribution Databases API
  slug: open-partnerize-databases-api
- collection_type: open
  name: Partnerize Brands Attribution Deals API
  slug: open-partnerize-deals-api
- collection_type: open
  name: Partnerize Brands Attribution Deep link domains API
  slug: open-partnerize-deep-link-domains-api
- collection_type: open
  name: Partnerize Brands Attribution Devices API
  slug: open-partnerize-devices-api
- collection_type: open
  name: Partnerize Brands Attribution Discovery Settings API
  slug: open-partnerize-discovery-settings-api
- collection_type: open
  name: Partnerize Brands Attribution Exclusive Code API
  slug: open-partnerize-exclusive-code-api
- collection_type: open
  name: Partnerize Brands Attribution Exports API
  slug: open-partnerize-exports-api
- collection_type: open
  name: Partnerize Brands Attribution Feeds (v1) API
  slug: open-partnerize-feeds-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Filter Sets API
  slug: open-partnerize-filter-sets-api
- collection_type: open
  name: Partnerize Brands Attribution Impressions API
  slug: open-partnerize-impressions-api
- collection_type: open
  name: Partnerize Brands Attribution In-Cart API
  slug: open-partnerize-in-cart-api
- collection_type: open
  name: Partnerize Brands Attribution Incidents API
  slug: open-partnerize-incidents-api
- collection_type: open
  name: Partnerize Brands Attribution Invoices API
  slug: open-partnerize-invoices-api
- collection_type: open
  name: Partnerize Brands Attribution Jobs API
  slug: open-partnerize-jobs-api
- collection_type: open
  name: Partnerize Brands Attribution Jobs (v1) API
  slug: open-partnerize-jobs-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Locales API
  slug: open-partnerize-locales-api
- collection_type: open
  name: Partnerize Brands Attribution Meta Attributes API
  slug: open-partnerize-meta-attributes-api
- collection_type: open
  name: Partnerize Brands Attribution Meta Fields API
  slug: open-partnerize-meta-fields-api
- collection_type: open
  name: Partnerize Brands Attribution Metrics API
  slug: open-partnerize-metrics-api
- collection_type: open
  name: Partnerize Brands Attribution My Brands API
  slug: open-partnerize-my-brands-api
- collection_type: open
  name: Partnerize Brands Attribution Network Partners API
  slug: open-partnerize-network-partners-api
- collection_type: open
  name: Partnerize Brands Attribution Network Terms and Conditions Acknowledgments (v3) API
  slug: open-partnerize-network-terms-and-conditions-acknowledgments-v3-api
- collection_type: open
  name: Partnerize Brands Attribution Network Terms and Conditions API
  slug: open-partnerize-network-terms-and-conditions-api
- collection_type: open
  name: Partnerize Brands Attribution Network Terms and Conditions (v3) API
  slug: open-partnerize-network-terms-and-conditions-v3-api
- collection_type: open
  name: Partnerize Brands Attribution Networks API
  slug: open-partnerize-networks-api
- collection_type: open
  name: Partnerize Brands Attribution Paid Search Violations API
  slug: open-partnerize-paid-search-violations-api
- collection_type: open
  name: Partnerize Brands Attribution Participating Partners API
  slug: open-partnerize-participating-partners-api
- collection_type: open
  name: Partnerize Brands Attribution Participations API
  slug: open-partnerize-participations-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Clicks API
  slug: open-partnerize-partner-clicks-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Commissions API
  slug: open-partnerize-partner-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Conversions API
  slug: open-partnerize-partner-conversions-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Details API
  slug: open-partnerize-partner-details-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Groups API
  slug: open-partnerize-partner-groups-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Payable API
  slug: open-partnerize-partner-payable-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Whitelisting API
  slug: open-partnerize-partner-whitelisting-api
- collection_type: open
  name: Partnerize Brands Attribution Partnerize Tag Features API
  slug: open-partnerize-partnerize-tag-features-api
- collection_type: open
  name: Partnerize Brands Attribution Partnerize Tags API
  slug: open-partnerize-partnerize-tags-api
- collection_type: open
  name: Partnerize Brands Attribution Partnership Models API
  slug: open-partnerize-partnership-models-api
- collection_type: open
  name: Partnerize Brands Attribution Payment Details API
  slug: open-partnerize-payment-details-api
- collection_type: open
  name: Partnerize Brands Attribution Placeholders API
  slug: open-partnerize-placeholders-api
- collection_type: open
  name: Partnerize Brands Attribution Platform Communications API
  slug: open-partnerize-platform-communications-api
- collection_type: open
  name: Partnerize Brands Attribution Preferred Partner API
  slug: open-partnerize-preferred-partner-api
- collection_type: open
  name: Partnerize Brands Attribution Product Feeds API
  slug: open-partnerize-product-feeds-api
- collection_type: open
  name: Partnerize Brands Attribution Promotional Commissions API
  slug: open-partnerize-promotional-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Promotional Methods API
  slug: open-partnerize-promotional-methods-api
- collection_type: open
  name: Partnerize Brands Attribution Publishers API
  slug: open-partnerize-publishers-api
- collection_type: open
  name: Partnerize Brands Attribution Reporting on Meta data API
  slug: open-partnerize-reporting-on-meta-data-api
- collection_type: open
  name: Partnerize Brands Attribution Saved Reports API
  slug: open-partnerize-saved-reports-api
- collection_type: open
  name: Partnerize Brands Attribution Self-billing API
  slug: open-partnerize-self-billing-api
- collection_type: open
  name: Partnerize Brands Attribution Split API
  slug: open-partnerize-split-api
- collection_type: open
  name: Partnerize Brands Attribution Summary API
  slug: open-partnerize-summary-api
- collection_type: open
  name: Partnerize Brands Attribution Suppressed Code API
  slug: open-partnerize-suppressed-code-api
- collection_type: open
  name: Partnerize Brands Attribution Terms and Conditions API
  slug: open-partnerize-terms-and-conditions-api
- collection_type: open
  name: Partnerize Brands Attribution Tiered Commissions API
  slug: open-partnerize-tiered-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Tiers API
  slug: open-partnerize-tiers-api
- collection_type: open
  name: Partnerize Brands Attribution Timezones API
  slug: open-partnerize-timezones-api
- collection_type: open
  name: Partnerize Brands Attribution Tracking Links API
  slug: open-partnerize-tracking-links-api
- collection_type: open
  name: Partnerize Brands Attribution Traffic Sources API
  slug: open-partnerize-traffic-sources-api
- collection_type: open
  name: Partnerize Brands Attribution Transaction Queries API
  slug: open-partnerize-transaction-queries-api
- collection_type: open
  name: Partnerize Brands Attribution Transaction Query Reasons API
  slug: open-partnerize-transaction-query-reasons-api
- collection_type: open
  name: Partnerize Brands Attribution US States API
  slug: open-partnerize-us-states-api
- collection_type: open
  name: Partnerize Brands Attribution User Contexts API
  slug: open-partnerize-user-contexts-api
- collection_type: open
  name: Partnerize Brands Attribution Verticals API
  slug: open-partnerize-verticals-api
- collection_type: open
  name: Partnerize Brands Attribution Voucher Codes API
  slug: open-partnerize-voucher-codes-api
- collection_type: open
  name: Partnerize Brands Attribution Voucher Codes (v1) API
  slug: open-partnerize-voucher-codes-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Voucher Commissions API
  slug: open-partnerize-voucher-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Website Types API
  slug: open-partnerize-website-types-api
- collection_type: open
  name: Partnerize Brands Attribution Websites API
  slug: open-partnerize-websites-api
common:
- group: other
  href: https://artifacts.apis.io/partnerize/capabilities/partnerize-capability-edges.yml
  title: Partnerize Business Capability Map
  type: CapabilityMap
  url: capabilities/partnerize-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/partnerize/agentic-access/partnerize-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/partnerize-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/partnerize/security/partnerize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partnerize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partnerize.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.partnerize.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/performancehorizongroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/partnerize
- group: company
  title: ''
  type: Blog
  url: https://partnerize.com/resources/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://partnerize.com/feed
- group: design
  href: https://artifacts.apis.io/partnerize/vocabulary/partnerize-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/partnerize-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/partnerize/json-ld/partnerize-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/partnerize-context.jsonld
- group: build
  href: https://artifacts.apis.io/partnerize/examples/partnerize-examples.json
  title: ''
  type: Examples
  url: examples/partnerize-examples.json
- group: commercial
  title: ''
  type: Pricing
  url: https://partnerize.com/pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/partnerize
- group: commercial
  href: https://artifacts.apis.io/partnerize/plans/partnerize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/partnerize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/partnerize/rate-limits/partnerize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/partnerize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/partnerize/finops/partnerize-finops.yml
  title: ''
  type: FinOps
  url: finops/partnerize-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.partnerize.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.partnerize.com/brand/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.partnerize.com/brand/#section/Quick-Start
- group: operate
  title: ''
  type: Support
  url: https://partnerize.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://signup.partnerize.com/signup/en
- group: start
  title: ''
  type: Login
  url: https://console.partnerize.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partnerize.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partnerize.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/performancehorizongroup
- group: build
  href: https://artifacts.apis.io/partnerize/packages/partnerize-packages.yml
  title: ''
  type: Packages
  url: packages/partnerize-packages.yml
- group: build
  href: https://artifacts.apis.io/partnerize/packages/partnerize-packages.yml
  title: ''
  type: SDKs
  url: packages/partnerize-packages.yml
- group: agent
  href: https://artifacts.apis.io/partnerize/llms/partnerize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partnerize-llms.txt
- group: auth
  href: https://artifacts.apis.io/partnerize/authentication/partnerize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/partnerize-authentication.yml
- group: design
  href: https://artifacts.apis.io/partnerize/conventions/partnerize-conventions.yml
  title: ''
  type: Conventions
  url: conventions/partnerize-conventions.yml
- group: design
  href: https://artifacts.apis.io/partnerize/errors/partnerize-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/partnerize-problem-types.yml
- group: design
  href: https://artifacts.apis.io/partnerize/errors/partnerize-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/partnerize-error-codes.yml
- group: design
  href: https://artifacts.apis.io/partnerize/lifecycle/partnerize-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/partnerize-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://api-docs.partnerize.com/brand/#section/API-Change-Management-Policy
- group: operate
  href: https://artifacts.apis.io/partnerize/changelog/partnerize-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/partnerize-changelog.yml
- group: design
  href: https://artifacts.apis.io/partnerize/conformance/partnerize-conformance.yml
  title: ''
  type: Conformance
  url: conformance/partnerize-conformance.yml
- group: design
  href: https://artifacts.apis.io/partnerize/data-model/partnerize-data-model.yml
  title: ''
  type: DataModel
  url: data-model/partnerize-data-model.yml
- group: agent
  href: https://artifacts.apis.io/partnerize/mcp/partnerize-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/partnerize-mcp.yml
- group: agent
  href: https://artifacts.apis.io/partnerize/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/partnerize/terms/partnerize-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/partnerize-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/partnerize/privacy/partnerize-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/partnerize-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/partnerize/deprecation/partnerize-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/partnerize-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/partnerize/eligibility/partnerize-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/partnerize-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/partnerize/data-license/partnerize-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/partnerize-data-license.yml
created: '2026-06-13'
description: Partnerize is a partnership-automation platform for affiliate, influencer and performance marketing, used by brands to discover and recruit partners, track clicks and conversions, calculate and pay commissions, guard against fraud, and report on channel performance. Its API is built API-first — the Partnerize console runs on top of it — and is published as two OpenAPI documents, a Brands API and a Partners API, covering 327 operations across three concurrent versions (v1, v2 and v3) on api.partnerize.com, authenticated with HTTP Basic over an application key and a user API key.
examples:
- key_count: 3
  name: Partnerize Examples
  slug: partnerize-examples
finops:
- has_sources: true
  method: derived
  name: Partnerize Finops
  primary_unit: ''
  service_category: ''
  slug: partnerize-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/partnerize.png
json_schemas:
- name: Partnerize Brands API Schemas
  property_count: 0
  slug: partnerize-brands-api
- name: Partnerize Partners API Schemas
  property_count: 0
  slug: partnerize-partners-api
jsonld:
- class_count: 396
  name: Partnerize Context
  property_count: 4
  slug: partnerize-context
layout: provider
modified: '2026-09-16'
name: Partnerize
nav: Providers
network: true
overview: 'Partnerize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 104 APIs, including Brands API, Attribution API, Available Commission API, and 101 more. Tagged areas include Affiliate Marketing, Partner Marketing, Partnerships, Performance Marketing, and Commissions.


  The Partnerize catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Partnerize''s developer surface includes documentation, engineering blog, code examples, pricing, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Partnerize Plans Pricing
  plan_count: 0
  slug: partnerize-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Partnerize Rate Limits
  slug: partnerize-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Partnerize — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: partnerize-jsonschema-spectral-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.12
  coverage:
    artifact_dirs: 41
    catalog_earned: 66.2
    catalog_earned_first_party: 8.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 28.0
    contract_quality: 64.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 104
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/partnerize/partnerize-2026-06-20T191430.png
security:
- kind: authentication
  name: Partnerize Authentication
  slug: partnerize-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Partnerize Domain Security
  slug: partnerize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Submit bulk conversions to Partnerize and monitor the job
  slug: partnerize-bulk-conversions-and-jobs
  url: https://artifacts.apis.io/partnerize/skills/partnerize-bulk-conversions-and-jobs.md
- name: Review Partnerize commissions and reconcile partner payables
  slug: partnerize-commission-and-payables-review
  url: https://artifacts.apis.io/partnerize/skills/partnerize-commission-and-payables-review.md
- name: Recruit and onboard a partner onto a Partnerize campaign
  slug: partnerize-onboard-partner-to-campaign
  url: https://artifacts.apis.io/partnerize/skills/partnerize-onboard-partner-to-campaign.md
- name: Report on partner performance in a Partnerize campaign
  slug: partnerize-partner-performance-report
  url: https://artifacts.apis.io/partnerize/skills/partnerize-partner-performance-report.md
slug: partnerize
tags:
- Affiliate Marketing
- Partner Marketing
- Partnerships
- Performance Marketing
- Commissions
- Tracking
- Analytics
website: https://partnerize.com
---
