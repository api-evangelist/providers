---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 112
  human_in_the_loop: 2
  name: MOLOCO Agentic Access
  operation_count: 212
  slug: moloco-agentic-access
  summary_line: 212 operations · 112 acting · 2 human-in-the-loop
api_count: 6
apis:
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The AdManagerAccount API from MOLOCO — 2 operation(s) for admanageraccount.
  name: MOLOCO Ad Manager Account API
  phrasing_intents:
  - id: RmpManagementApi_ListAdManagerAccounts
    intent: List ad manager accounts
    question: Which ad manager accounts exist on my platform?
  - id: RmpManagementApi_CreateAdManagerAccount
    intent: Create an ad manager account
    question: How do I create a new ad manager account for my platform?
  - id: RmpManagementApi_ReadAdManagerAccount
    intent: Get an ad manager account
    question: What are the details of one ad manager account?
  - id: RmpManagementApi_UpdateAdManagerAccount
    intent: Update an ad manager account
    question: How do I change the settings of an existing ad manager account?
  phrasing_ops: 4
  slug: moloco-admanageraccount-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Analytics API from MOLOCO — 3 operation(s) for analytics.
  name: MOLOCO Analytics API
  phrasing_intents:
  - id: DspApi_QueryAnalyticsDetail
    intent: Get detailed ad performance analytics
    question: How do I break down ad performance by day and creative?
  - id: DspApi_QueryAnalyticsOverview
    intent: Get an overview of ad performance
    question: What are my total clicks and spend across campaigns?
  - id: DspApi_QueryAnalyticsSKAdNetwork
    intent: Get SKAdNetwork ad performance analytics
    question: How do I get SKAdNetwork conversion performance for my campaigns?
  phrasing_ops: 3
  slug: moloco-analytics-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Asset API from MOLOCO — 6 operation(s) for asset.
  name: MOLOCO Asset API
  phrasing_intents:
  - id: RmpManagementApi_ListImageAssets
    intent: List image assets
    question: Which image assets are available in my ad account?
  - id: RmpManagementApi_CreateImageAsset
    intent: Upload an image asset
    question: How do I upload a new image for my ads?
  - id: RmpManagementApi_CreateBulkImageUploadSession
    intent: Create a session for bulk image upload
    question: How do I upload many images at once?
  - id: RmpManagementApi_ReadImageAsset
    intent: Get an image asset
    question: What are the details of one image asset?
  - id: RmpManagementApi_ListVideoAssets
    intent: List video assets
    question: Which video assets have been uploaded to my ad account?
  - id: RmpManagementApi_CreateVideoAsset
    intent: Upload a video asset
    question: How do I upload a video for my ads?
  - id: RmpManagementApi_CreateBulkVideoUploadSession
    intent: Start a bulk video upload session
    question: How do I upload many videos to an ad account at once?
  - id: RmpManagementApi_ReadVideoAsset
    intent: Get a video asset
    question: What are the details of one video asset?
  phrasing_ops: 8
  slug: moloco-asset-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The AudienceTarget API from MOLOCO — 2 operation(s) for audiencetarget.
  name: MOLOCO Audience Target API
  phrasing_intents:
  - id: DspApi_ListAudienceTargets
    intent: List audience targets
    question: Which audience targets exist in my ad account?
  - id: DspApi_CreateAudienceTarget
    intent: Create an audience target
    question: How do I create a new audience target for my ad account?
  - id: DspApi_ReadAudienceTarget
    intent: Get an audience target
    question: What targeting condition does a specific audience target use?
  - id: DspApi_DeleteAudienceTarget
    intent: Delete an audience target
    question: How do I remove an audience target I no longer use?
  - id: DspApi_UpdateAudienceTarget
    intent: Update an audience target
    question: Can I change the targeting condition of an existing audience target?
  phrasing_ops: 5
  slug: moloco-audiencetarget-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Campaign API from MOLOCO — 9 operation(s) for campaign.
  name: MOLOCO Campaign API
  phrasing_intents:
  - id: RmpManagementApi_ListCampaignReviews
    intent: List reviews of campaign components
    question: Which assets or landing pages in a campaign are awaiting review?
  - id: RmpManagementApi_CreateCampaignReview
    intent: Submit a review of a campaign component
    question: How do I submit a review for an asset or landing page in a campaign?
  - id: RmpManagementApi_UpdateCampaignReviewsBulk
    intent: Update several campaign component reviews at once
    question: Can I approve or reject many campaign components in one request?
  - id: RmpManagementApi_UpdateCampaignReview
    intent: Update one campaign component review
    question: How do I change the status of a single asset review?
  - id: RmpManagementApi_ListCampaigns
    intent: List campaigns in an ad account
    question: What campaigns does an ad account have?
  - id: RmpManagementApi_CreateCampaign
    intent: Create a campaign
    question: How do I create a new campaign for an ad account?
  - id: RmpManagementApi_ReadCampaign
    intent: Get a campaign
    question: What are the settings of a specific campaign?
  - id: RmpManagementApi_UpdateCampaign
    intent: Update a campaign
    question: How do I change the budget or schedule of an existing campaign?
  phrasing_ops: 15
  slug: moloco-campaign-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The CampaignSummary API from MOLOCO — 2 operation(s) for campaignsummary.
  name: MOLOCO Campaign Summary API
  phrasing_intents:
  - id: DspApi_ListReportActionEvents
    intent: List report action events
    question: What conversion events can I report on for an ad account?
  - id: DspApi_ListReportFilters
    intent: List report filter options
    question: Which filters can I apply when reporting on an ad account?
  phrasing_ops: 2
  slug: moloco-campaignsummary-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The CohortSummary API from MOLOCO — 1 operation(s) for cohortsummary.
  name: MOLOCO Cohort Summary API
  phrasing_intents:
  - id: DspApi_ReadCohortSummary
    intent: Get a cohort summary for an ad account
    question: How do I see a cohort summary of an ad account for a date range?
  phrasing_ops: 1
  slug: moloco-cohortsummary-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Creative API from MOLOCO — 5 operation(s) for creative.
  name: MOLOCO Creative API
  phrasing_intents:
  - id: DspApi_CreateAssetUploadSession
    intent: Upload creative assets for an ad account
    question: How do I upload a new image or video creative before I create an ad?
  - id: DspApi_ListCreativeReviews
    intent: Review creatives under review or blocked
    question: Which creatives in my account are still under review or blocked?
  - id: DspApi_ListCreatives
    intent: List creatives for an ad account or product
    question: What creatives exist for a given product?
  - id: DspApi_DeleteCreativesBulk
    intent: Delete several creatives at once
    question: Can I delete multiple creatives in one request?
  - id: DspApi_CreateCreative
    intent: Create a new creative
    question: How do I create a new ad creative with an image or video?
  - id: DspApi_CopyCreativesSync
    intent: Copy creatives to another product
    question: How do I duplicate creatives from one product to another?
  - id: DspApi_ReadCreative
    intent: Get one creative
    question: What are the details of a single creative?
  - id: DspApi_DeleteCreative
    intent: Delete a creative
    question: Can I remove a creative from a campaign?
  phrasing_ops: 9
  slug: moloco-creative-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The CreativeGroup API from MOLOCO — 3 operation(s) for creativegroup.
  name: MOLOCO Creative Group API
  phrasing_intents:
  - id: DspApi_ListCreativeGroups
    intent: List creative groups
    question: Which creative groups exist in my ad account?
  - id: DspApi_DeleteCreativeGroupsBulk
    intent: Delete several creative groups
    question: Can I delete multiple creative groups at once?
  - id: DspApi_CreateCreativeGroup
    intent: Create a creative group
    question: How do I group creatives together for a product?
  - id: DspApi_CopyCreativeGroupsSync
    intent: Copy creative groups to another product
    question: How do I duplicate creative groups from one product to another?
  - id: DspApi_ReadCreativeGroup
    intent: Get one creative group
    question: What creatives are in a particular creative group?
  - id: DspApi_DeleteCreativeGroup
    intent: Delete one creative group
    question: How do I delete a single creative group?
  - id: DspApi_UpdateCreativeGroup
    intent: Update a creative group
    question: How do I change the creatives in an existing creative group?
  phrasing_ops: 7
  slug: moloco-creativegroup-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The CustomerSet API from MOLOCO — 2 operation(s) for customerset.
  name: MOLOCO Customer Set API
  phrasing_intents:
  - id: DspApi_ListCustomerSets
    intent: List customer sets
    question: Which customer sets have I uploaded for audience targeting?
  - id: DspApi_CreateCustomerSet
    intent: Create a customer set
    question: How do I upload a list of users as a customer set?
  - id: DspApi_ReadCustomerSet
    intent: Get a customer set
    question: What type and status is a customer set?
  - id: DspApi_DeleteCustomerSet
    intent: Delete a customer set
    question: How do I remove a customer set I no longer use?
  - id: DspApi_UpdateCustomerSet
    intent: Update a customer set
    question: Can I change the file path of an existing customer set?
  phrasing_ops: 5
  slug: moloco-customerset-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The CustomTargeting API from MOLOCO — 6 operation(s) for customtargeting.
  name: MOLOCO Custom Targeting API
  phrasing_intents:
  - id: RmpManagementApi_ReadCustomTargetKeysBulk
    intent: Look up custom target keys in bulk
    question: How do I fetch several custom targeting keys at once for an ad account?
  - id: RmpManagementApi_ReadCustomTargetValuesBulk
    intent: Look up custom target values in bulk
    question: How do I fetch several custom targeting values for one key at once?
  - id: RmpManagementApi_QueryCustomTargetDailySummary2
    intent: Get a custom targeting daily report (legacy GET)
    question: Can I pull a custom targeting daily summary report for a line item with a GET request?
  - id: RmpManagementApi_QueryCustomTargetDailySummary
    intent: Get a custom-targeting daily report for a line item
    question: Can I get daily custom targeting performance for one line item?
  - id: RmpManagementApi_ReadCustomTargetKeysWithCustomReportBulk
    intent: List custom-targeting keys with report data
    question: Which custom targeting keys on a line item have report data?
  - id: RmpManagementApi_QueryCustomTargetKeys
    intent: List custom targeting keys for an ad type
    question: What custom targeting keys are available for a given ad type?
  - id: RmpManagementApi_QueryCustomTargetValues
    intent: List custom targeting values for a key
    question: What values can I target under a custom targeting key?
  phrasing_ops: 7
  slug: moloco-customtargeting-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Decision API from MOLOCO — 4 operation(s) for decision.
  name: MOLOCO Decision API
  phrasing_intents:
  - id: RmpDecisionApi_DecideAdBrands
    intent: Get brand ads for a brand auction
    question: How do I request brand ads through the brand auction for a platform?
  - id: RmpDecisionApi_DecideAdDisplay
    intent: Get display ads for a display auction
    question: How do I request display ads through the display auction for a platform?
  - id: RmpDecisionApi_DecideAdProducts
    intent: Get product ads for a product auction
    question: How do I request product ads through the product auction for a platform?
  - id: RmpDecisionApi_DecideAdReservedDisplay
    intent: Request reserved display ads
    question: Can I request reserved display ads for specific inventories on a platform?
  phrasing_ops: 4
  slug: moloco-decision-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Event API from MOLOCO — 1 operation(s) for event.
  name: MOLOCO Event API
  phrasing_intents:
  - id: RmpEventApi_PostUserEvent
    intent: Send a user event to Moloco
    question: How do I send a user action like a purchase or page view to Moloco?
  phrasing_ops: 1
  slug: moloco-event-api
- baseURL: https://morse-us-prod.adsmoloco.com
  baseurl_source: contract
  description: The Health API from MOLOCO — 1 operation(s) for health.
  name: MOLOCO Health API
  phrasing_intents:
  - id: v1_health_check
    intent: Check the health of the auth service
    question: Is the MOLOCO Cloud Auth service up and responding?
  phrasing_ops: 1
  slug: moloco-health-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Intelligence API from MOLOCO — 4 operation(s) for intelligence.
  name: MOLOCO Intelligence API
  phrasing_intents:
  - id: RmpManagementApi_ReadCampaignForecast
    intent: Forecast a campaign's performance
    question: How many clicks and purchases can a campaign expect before launch?
  - id: RmpManagementApi_ReadCampaignGuidance
    intent: Get setup guidance for a campaign
    question: What budget and bid should I set for a new campaign?
  - id: RmpManagementApi_ReadItemBasedCampaignGuidance
    intent: Get item-based campaign optimization guidance
    question: Which products should I focus on in a campaign based on item performance?
  - id: RmpManagementApi_QuerySuggestedItems
    intent: Search suggested catalog items
    question: Which catalog items are suggested for my ad account?
  phrasing_ops: 4
  slug: moloco-intelligence-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Item API from MOLOCO — 1 operation(s) for item.
  name: MOLOCO Item API
  phrasing_intents:
  - id: RmpManagementApi_UpdateItemStatusBulk
    intent: Kill items from ad serving in bulk
    question: How do I stop several items from serving ads right away?
  phrasing_ops: 1
  slug: moloco-item-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Log API from MOLOCO — 3 operation(s) for log.
  name: MOLOCO Log API
  phrasing_intents:
  - id: DspApi_ListLogs
    intent: List log files for an account
    question: Which log files are available for my ad account?
  - id: DspApi_CreateLog
    intent: Request a log file
    question: How do I request a daily log file for my account?
  - id: DspApi_ReadLog
    intent: Get a log file
    question: How do I fetch a log file once it's ready?
  - id: DspApi_DeleteLog
    intent: Delete a log file
    question: How do I delete a log file I no longer need?
  - id: DspApi_ReadLogStatus
    intent: Check a log's status and URLs
    question: Where can I download the log once it's ready?
  phrasing_ops: 5
  slug: moloco-log-api
- baseURL: https://morse-us-prod.adsmoloco.com
  baseurl_source: contract
  description: The Password API from MOLOCO — 1 operation(s) for password.
  name: MOLOCO Password API
  phrasing_intents:
  - id: v1_update_user_password
    intent: Set a new password with a reset token
    question: How do I set a new password for a user using a password reset token?
  - id: v1_delete_user_password
    intent: Reset a user's password and send a reset email
    question: How do I reset a user's password and send them a reset link?
  phrasing_ops: 2
  slug: moloco-password-api
- baseURL: https://morse-us-prod.adsmoloco.com
  baseurl_source: contract
  description: The Permission API from MOLOCO — 1 operation(s) for permission.
  name: MOLOCO Permission API
  phrasing_intents:
  - id: v1_list_permissions
    intent: List a user's permissions on a platform
    question: Which permissions has a user been given on a platform?
  phrasing_ops: 1
  slug: moloco-permission-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Product API from MOLOCO — 5 operation(s) for product.
  name: MOLOCO Product API
  phrasing_intents:
  - id: DspApi_ListProducts
    intent: List products of an ad account
    question: Which products are set up under my ad account?
  - id: DspApi_CreateProduct
    intent: Create a product for an ad account
    question: How do I add a new product to an ad account?
  - id: DspApi_ReadProduct
    intent: Get a product
    question: What are the details of one product?
  - id: DspApi_DeleteProduct
    intent: Delete a product
    question: Can I delete a product I no longer use?
  - id: DspApi_UpdateProduct
    intent: Update a product
    question: Can I change the domain or name of an existing product?
  - id: DspApi_ReadProductAppEventSummary
    intent: Get app event summary for a product
    question: What app events has a product generated?
  - id: DspApi_ReadProductSKANConversionConfigFromMmp
    intent: Read SKAdNetwork config from the MMP
    question: Where is the SKAdNetwork conversion value config stored for a product?
  - id: DspApi_ReadProductSKANConversionConfig
    intent: Get a product's SKAdNetwork config
    question: What SKAdNetwork conversion values are set on a product?
  phrasing_ops: 9
  slug: moloco-product-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The ReadEntityCount API from MOLOCO — 1 operation(s) for readentitycount.
  name: MOLOCO Read Entity Count API
  phrasing_intents:
  - id: DspApi_ReadEntityCount
    intent: Count entities under an ancestor
    question: How many campaigns exist under a given product?
  phrasing_ops: 1
  slug: moloco-readentitycount-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Report API from MOLOCO — 9 operation(s) for report.
  name: MOLOCO Report API
  phrasing_intents:
  - id: RmpManagementApi_QueryAudienceSummary
    intent: Summarize an ad account's audience targeting
    question: How do I see how my campaigns are targeting audiences on a given platform?
  - id: RmpManagementApi_QueryKeywordSummary
    intent: Summarize a campaign's keyword performance
    question: Which keywords is a campaign performing best on?
  - id: RmpManagementApi_QueryPlacementSummary
    intent: Summarize a campaign's placement targeting
    question: How are my campaigns performing on each placement?
  - id: RmpManagementApi_QueryAdAccountSummary
    intent: Summarize an ad account's performance
    question: What are the overall performance numbers for one ad account?
  - id: RmpManagementApi_QueryAdManagerAccountSummary
    intent: Summarize an ad manager account's results
    question: How much did my ad manager account spend and earn this month?
  - id: RmpManagementApi_QueryPlatformSummary
    intent: Summarize a platform's performance
    question: What does the platform-wide performance look like for a date range?
  - id: DspApi_ListReports
    intent: List reports for an ad account
    question: Which reports have been created for an ad account?
  - id: DspApi_CreateReport
    intent: Create a report
    question: How do I schedule a new report for an ad account?
  phrasing_ops: 11
  slug: moloco-report-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The ReservedDisplay API from MOLOCO — 5 operation(s) for reserveddisplay.
  name: MOLOCO Reserved Display API
  phrasing_intents:
  - id: RmpManagementApi_UpsertOrderWithLineItems
    intent: Create or update an order with its line items
    question: How do I create an order along with its line items in one atomic step?
  - id: RmpManagementApi_ReadOrder
    intent: Get an order with its line items
    question: What are the details of an order and its line items?
  - id: RmpManagementApi_QueryLineItemDailySummary
    intent: Get daily summary reports for a line item
    question: How do I get daily spend and impressions for one line item?
  - id: RmpManagementApi_ListReservedDisplayInventories
    intent: List reserved display inventories
    question: Which reserved display inventories are available?
  - id: RmpManagementApi_QueryReservedInventoryForecast
    intent: Forecast impressions for reserved inventory
    question: How many impressions can I expect for a reserved display inventory?
  phrasing_ops: 5
  slug: moloco-reserveddisplay-api
- baseURL: https://morse-us-prod.adsmoloco.com
  baseurl_source: contract
  description: The RmpAdAccount API from MOLOCO — 2 operation(s) for rmpadaccount.
  name: MOLOCO Rmp Ad Account API
  phrasing_intents:
  - id: v1_list_rmp_ad_account_registrations
    intent: List users registered to an ad account
    question: Who is registered to an ad account on a given platform?
  - id: v1_create_rmp_ad_account_registration
    intent: Register a user to an ad account
    question: How do I add a user to an ad account in the same workplace?
  - id: v1_delete_rmp_ad_account_registration
    intent: Remove a user from an ad account
    question: How do I remove a user from an ad account?
  phrasing_ops: 3
  slug: moloco-rmpadaccount-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Role API from MOLOCO — 2 operation(s) for role.
  name: MOLOCO Role API
  phrasing_intents:
  - id: DspApi_GrantRole
    intent: Grant a user a role
    question: How do I give a user a role in the campaign management system?
  - id: DspApi_RevokeRole
    intent: Revoke a user's role
    question: How do I take a role away from a user?
  phrasing_ops: 2
  slug: moloco-role-api
- baseURL: https://morse-us-prod.adsmoloco.com
  baseurl_source: contract
  description: The RoleGrant API from MOLOCO — 1 operation(s) for rolegrant.
  name: MOLOCO Role Grant API
  phrasing_intents:
  - id: v1_list_role_grants
    intent: List a user's role grants
    question: Which roles has a user been granted on a platform?
  - id: v1_create_role_grants
    intent: Grant roles to a user on a resource
    question: How do I give a user roles on a specific resource instance?
  - id: v1_delete_role_grants
    intent: Revoke a role from a user on a resource
    question: How do I take a role away from a user on a resource?
  phrasing_ops: 3
  slug: moloco-rolegrant-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The SpendCap API from MOLOCO — 2 operation(s) for spendcap.
  name: MOLOCO Spend Cap API
  phrasing_intents:
  - id: RmpManagementApi_ListSpendCaps
    intent: List an ad account's spend caps
    question: What daily spend caps are set on my ad account?
  - id: RmpManagementApi_CreateSpendCap
    intent: Create a spend cap on an ad account
    question: How do I cap how much an ad account spends each day?
  - id: RmpManagementApi_ReadSpendCap
    intent: Get one spend cap
    question: What budget and status does a specific spend cap have?
  - id: RmpManagementApi_UpdateSpendCap
    intent: Update a spend cap
    question: Can I change the budget of an existing spend cap?
  phrasing_ops: 4
  slug: moloco-spendcap-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The SpendingLimit API from MOLOCO — 8 operation(s) for spendinglimit.
  name: MOLOCO Spending Limit API
  phrasing_intents:
  - id: RmpManagementApi_ListCredits
    intent: List credits on an ad account
    question: Which credits are available on an ad account with spending limits?
  - id: RmpManagementApi_TopUpCredit
    intent: Top up an ad account credit
    question: How do I add money to an ad account's credit balance?
  - id: RmpManagementApi_QuerySpendingLimitCreditHistory
    intent: Query a credit's transaction history
    question: What transactions have happened on an ad account credit?
  - id: RmpManagementApi_WithdrawCredit
    intent: Withdraw money from an ad account credit
    question: How do I take money out of an ad account's credit balance?
  - id: RmpManagementApi_ListSpendingLimits
    intent: List spending limits on an ad account
    question: What spending limits are set on an ad account?
  - id: RmpManagementApi_ReadSpendingLimit
    intent: Read one spending limit
    question: How do I read a single spending limit on an ad account?
  - id: RmpManagementApi_UpdateSpendingLimit
    intent: Update a spending limit
    question: How do I raise or lower an ad account's spending limit?
  - id: RmpManagementApi_QueryCredits
    intent: Query all credits for a platform
    question: Which credits exist across all ad accounts on a platform?
  phrasing_ops: 9
  slug: moloco-spendinglimit-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Token API from MOLOCO — 2 operation(s) for token.
  name: MOLOCO Token API
  phrasing_intents:
  - id: DspApi_CreateToken
    intent: Issue a DSP access token
    question: How do I get a token to call the Moloco Ads APIs?
  - id: v1_refresh_token
    intent: Refresh an expired token
    question: Can I renew a token that has already expired?
  - id: v1_create_token
    intent: Create a token with email and password
    question: How do I create a token using my email and password?
  phrasing_ops: 3
  slug: moloco-token-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The User API from MOLOCO — 18 operation(s) for user.
  name: MOLOCO User API
  phrasing_intents:
  - id: DspApi_ListAdAccountUsers
    intent: List users under an ad account
    question: Who has access to a particular ad account?
  - id: DspApi_UpdatePassword
    intent: Change a user's password
    question: How do I change my own password?
  - id: DspApi_ListWorkplaceUsers
    intent: List users in a workplace
    question: Which users belong to my workplace?
  - id: DspApi_CompleteSignup
    intent: Complete a new user's signup
    question: How does a new user finish signing up with their email and password?
  - id: DspApi_ExpelUser
    intent: Remove a user from a workplace
    question: How do I remove someone from my workplace?
  - id: DspApi_ForgotPassword
    intent: Send a password reset email
    question: What do I do if I forgot my password?
  - id: DspApi_InviteUser
    intent: Invite a user to a workplace
    question: How do I invite a new person to my workplace?
  - id: DspApi_ResetPassword
    intent: Reset a user's password with a token
    question: How do I reset a user's password using the token from the reset email?
  phrasing_ops: 26
  slug: moloco-user-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The UserDataDeletionRequest API from MOLOCO — 1 operation(s) for userdatadeletionrequest.
  name: MOLOCO User Data Deletion Request API
  phrasing_intents:
  - id: RmpManagementApi_CreateUserDataDeletionRequest
    intent: Request deletion of user event data
    question: How do I delete a user's event data across my platform?
  phrasing_ops: 1
  slug: moloco-userdatadeletionrequest-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Wallet API from MOLOCO — 5 operation(s) for wallet.
  name: MOLOCO Wallet API
  phrasing_intents:
  - id: RmpManagementApi_ListWallets
    intent: List an ad account's wallets
    question: Which wallets does an ad account have?
  - id: RmpManagementApi_TopUpWallet
    intent: Top up a platform wallet
    question: Can I add money to a platform ad account's wallet?
  - id: RmpManagementApi_QueryWalletTransactionHistory
    intent: Query an ad account wallet's transaction history
    question: What has happened in an ad account's wallet over a time range?
  - id: RmpManagementApi_WithdrawWallet
    intent: Withdraw money from a platform wallet
    question: Can I take money out of a platform ad account's wallet?
  - id: RmpManagementApi_QueryWallets
    intent: Query wallets across a platform
    question: Which wallets exist across all ad accounts on a platform?
  phrasing_ops: 5
  slug: moloco-wallet-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Workplace API from MOLOCO — 6 operation(s) for workplace.
  name: MOLOCO Workplace API
  phrasing_intents:
  - id: DspApi_ReadWorkplace
    intent: Read my signed workplace
    question: Which workplace am I signed into?
  - id: v1_create_platform
    intent: Create a workplace
    question: How do I create a new workplace for campaign management?
  - id: v1_read_platform
    intent: Read a workplace's information
    question: What are the details of a specific workplace?
  - id: v1_update_platform
    intent: Update a workplace's information
    question: How do I change the information stored for a workplace?
  - id: v1_delete_platform
    intent: Delete a workplace
    question: How do I delete a workplace?
  - id: v1_upload_platform_logo
    intent: Upload a workplace logo
    question: How do I upload a logo for my workplace?
  - id: v1_register_user_to_platform
    intent: Add a user to a workplace
    question: How do I add a user to a workplace?
  - id: v1_delete_user_from_platform
    intent: Remove a user from a workplace
    question: How do I remove a user from a workplace?
  phrasing_ops: 9
  slug: moloco-workplace-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The WorkplaceSummary API from MOLOCO — 1 operation(s) for workplacesummary.
  name: MOLOCO Workplace Summary API
  phrasing_intents:
  - id: DspApi_ReadWorkplaceSummary
    intent: Get a workplace summary for a date range
    question: How do I get a summary of my account's performance for a month range?
  phrasing_ops: 1
  slug: moloco-workplacesummary-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Ad Account API from MOLOCO — 7 operation(s) for ad account.
  name: MOLOCO Ad Account API
  phrasing_intents:
  - id: RmpManagementApi_ListAdAccounts
    intent: List ad accounts on a platform
    question: Which ad accounts exist on a given platform?
  - id: RmpManagementApi_CreateAdAccount
    intent: Create an ad account on a platform
    question: How do I create a new ad account on a platform?
  - id: RmpManagementApi_ReadAdAccount
    intent: Get an ad account on a platform
    question: What are the details of one ad account on a platform?
  - id: RmpManagementApi_UpdateAdAccount
    intent: Update an ad account on a platform
    question: How do I change the settings of an ad account on a platform?
  - id: RmpManagementApi_UpdateAdAccountStateInfo
    intent: Update an ad account's state info
    question: Can I update the state info of an ad account?
  - id: DspApi_ListAdAccounts
    intent: List ad accounts in the current workplace
    question: Which ad accounts can I access in my current workplace?
  - id: DspApi_CreateAdAccount
    intent: Create an ad account in the current workplace
    question: How do I create a new ad account in my workplace?
  - id: DspApi_ReadAdAccount
    intent: Get an ad account in the current workplace
    question: What are the details of a specific ad account in my workplace?
  phrasing_ops: 13
  slug: moloco-ad-account-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Ad Group API from MOLOCO — 2 operation(s) for ad group.
  name: MOLOCO Ad Group API
  phrasing_intents:
  - id: DspApi_ListAdGroups
    intent: List ad groups in a campaign
    question: Which ad groups are running in a given campaign?
  - id: DspApi_CreateAdGroup
    intent: Create an ad group
    question: How do I create an ad group within a campaign?
  - id: DspApi_ReadAdGroup
    intent: Get an ad group
    question: What audience and creative groups does a specific ad group target?
  - id: DspApi_DeleteAdGroup
    intent: Delete an ad group
    question: How do I remove an ad group from a campaign?
  - id: DspApi_UpdateAdGroup
    intent: Update an ad group
    question: How do I change the audience of an existing ad group?
  phrasing_ops: 5
  slug: moloco-ad-group-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Change History API from MOLOCO — 5 operation(s) for change history.
  name: MOLOCO Change History API
  phrasing_intents:
  - id: RmpManagementApi_QueryCampaignChangeLogItems
    intent: List change items on a campaign
    question: What changes were made to a campaign, and when?
  - id: RmpManagementApi_QueryCampaignChangeLogs
    intent: Get a campaign's full change history
    question: How has a campaign changed over time?
  - id: RmpManagementApi_QueryCreditHistory
    intent: Show a spending limit credit's history
    question: What happened to a spending limit credit?
  - id: RmpManagementApi_QueryWalletAccountHistory
    intent: Show a wallet's transaction history
    question: What transactions went through an ad account wallet?
  - id: RmpManagementApi_QueryAdManagerAccountChangeLogs
    intent: Get an ad manager account's change history
    question: What changes were made to an ad manager account?
  phrasing_ops: 5
  slug: moloco-change-history-api
- baseURL: https://<platform>-mgmt.mcm-api.moloco.com
  baseurl_source: contract
  description: The Data Export API from MOLOCO — 1 operation(s) for data export.
  name: MOLOCO Data Export API
  phrasing_intents:
  - id: RmpManagementApi_RotateDataExportKey
    intent: Rotate a platform's data export key
    question: How do I rotate the data export key for a platform?
  phrasing_ops: 1
  slug: moloco-data-export-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Report Export API from MOLOCO — 2 operation(s) for report export.
  name: MOLOCO Report Export API
  phrasing_intents:
  - id: DspApi_ListReportExports
    intent: List report exports
    question: Which report exports have been created for my ad account?
  - id: DspApi_CreateReportExport
    intent: Export reports for a campaign
    question: How do I export reports for my campaigns?
  - id: DspApi_ReadReportExport
    intent: Get a report export
    question: What are the details of a report export I already created?
  - id: DspApi_DeleteReportExport
    intent: Delete a report export
    question: How do I remove a report export I no longer need?
  phrasing_ops: 4
  slug: moloco-report-export-api
- baseURL: https://api.moloco.cloud
  baseurl_source: declared
  description: The Tracking Link API from MOLOCO — 3 operation(s) for tracking link.
  name: MOLOCO Tracking Link API
  phrasing_intents:
  - id: DspApi_ListTrackingLinks
    intent: List tracking links for an ad account
    question: Which tracking links are set up for my ad account?
  - id: DspApi_CreateTrackingLink
    intent: Create a tracking link
    question: How do I create a tracking link for a product?
  - id: DspApi_ValidateTrackingLink
    intent: Validate a tracking link
    question: Can I check whether a tracking link is valid before I apply it?
  - id: DspApi_ReadTrackingLink
    intent: Get a tracking link
    question: What click-through and view-through links does a tracking link have?
  - id: DspApi_DeleteTrackingLink
    intent: Delete a tracking link
    question: How do I remove a tracking link?
  - id: DspApi_UpdateTrackingLink
    intent: Update a tracking link
    question: How do I change the click-through link on an existing tracking link?
  phrasing_ops: 6
  slug: moloco-tracking-link-api
- baseURL: https://morse-us-prod.adsmoloco.com
  baseurl_source: contract
  description: The User Space API from MOLOCO — 1 operation(s) for user space.
  name: MOLOCO User Space API
  phrasing_intents:
  - id: v1_list_userspace_platforms
    intent: List workplaces in a userspace
    question: Which workplaces are available to a user in a userspace?
  phrasing_ops: 1
  slug: moloco-user-space-api
artifact_total: 64
asyncapis:
- description: ''
  name: Moloco Commerce Media Webhooks
  slug: moloco-commerce-media-webhooks
collections:
- collection_type: open
  name: Moloco Ads Campaign Management API
  slug: open-moloco-ads-campaign-management
- collection_type: open
  name: MOLOCO Cloud Auth API
  slug: open-moloco-cloud-auth
- collection_type: open
  name: Decision API
  slug: open-moloco-commerce-media-decision
- collection_type: open
  name: Event API
  slug: open-moloco-commerce-media-event
- collection_type: open
  name: Management API
  slug: open-moloco-commerce-media-management
- collection_type: open
  name: MCM Webhooks
  slug: open-moloco-commerce-media-webhooks
common:
- group: other
  href: https://artifacts.apis.io/moloco/capabilities/moloco-capability-edges.yml
  title: MOLOCO Business Capability Map
  type: CapabilityMap
  url: capabilities/moloco-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/moloco/overlays/moloco-ads-campaign-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moloco-ads-campaign-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/moloco/overlays/moloco-cloud-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moloco-cloud-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/moloco/overlays/moloco-commerce-media-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moloco-commerce-media-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/moloco/overlays/moloco-commerce-media-decision-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moloco-commerce-media-decision-overlay.yaml
- group: other
  href: https://artifacts.apis.io/moloco/overlays/moloco-commerce-media-event-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moloco-commerce-media-event-overlay.yaml
- group: other
  href: https://artifacts.apis.io/moloco/overlays/moloco-commerce-media-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moloco-commerce-media-webhooks-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/moloco/agentic-access/moloco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moloco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moloco/security/moloco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moloco-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moloco/security/moloco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moloco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moloco/authentication/moloco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moloco-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.moloco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.moloco.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.moloco.cloud/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.moloco.cloud/reference/dspapi_listadaccounts-1
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.moloco.cloud/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.moloco.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.moloco.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moloco-mcm
- group: start
  title: ''
  type: SignUp
  url: https://portal.moloco.cloud/signin
- group: start
  title: ''
  type: Login
  url: https://portal.moloco.cloud/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moloco.com/terms-and-policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moloco.com/terms-and-policies/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.moloco.com/terms-and-policies/security
- group: auth
  title: ''
  type: Compliance
  url: https://trust.moloco.com/
- group: build
  title: ''
  type: Postman
  url: https://github.com/moloco-mcm/mcm-postman-templates
- group: operate
  href: https://artifacts.apis.io/moloco/changelog/moloco-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moloco-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.moloco.cloud/page/release-notes
- group: operate
  href: https://artifacts.apis.io/moloco/rate-limits/moloco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moloco-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/moloco/llms/moloco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moloco-llms.txt
- group: build
  href: https://artifacts.apis.io/moloco/packages/moloco-packages.yml
  title: ''
  type: Packages
  url: packages/moloco-packages.yml
- group: build
  href: https://artifacts.apis.io/moloco/packages/moloco-packages.yml
  title: ''
  type: SDKs
  url: packages/moloco-packages.yml
- group: build
  href: https://artifacts.apis.io/moloco/cli/moloco-cli.yml
  title: ''
  type: CLI
  url: cli/moloco-cli.yml
- group: agent
  href: https://artifacts.apis.io/moloco/mcp/moloco-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moloco-mcp.yml
- group: build
  href: https://artifacts.apis.io/moloco/mcp/moloco-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/moloco-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/moloco/well-known/moloco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moloco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/moloco/scopes/moloco-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moloco-scopes.yml
- group: design
  href: https://artifacts.apis.io/moloco/conventions/moloco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moloco-conventions.yml
- group: design
  href: https://artifacts.apis.io/moloco/conventions/moloco-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/moloco-conventions.yml
- group: design
  href: https://artifacts.apis.io/moloco/errors/moloco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moloco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moloco/errors/moloco-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/moloco-error-codes.yml
- group: design
  href: https://artifacts.apis.io/moloco/lifecycle/moloco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moloco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moloco/conformance/moloco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moloco-conformance.yml
- group: start
  href: https://artifacts.apis.io/moloco/sandbox/moloco-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moloco-sandbox.yml
- group: design
  href: https://artifacts.apis.io/moloco/components/moloco-components.yml
  title: ''
  type: Components
  url: components/moloco-components.yml
- group: design
  href: https://artifacts.apis.io/moloco/data-model/moloco-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moloco-data-model.yml
- group: agent
  href: https://artifacts.apis.io/moloco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moloco/asyncapi/moloco-commerce-media-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moloco-commerce-media-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/moloco/llms/moloco-commerce-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moloco-commerce-media-llms.txt
- group: commercial
  href: https://artifacts.apis.io/moloco/plans/moloco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moloco-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://help.moloco.com/hc/en-us/articles/15764588719255-Pricing
- group: commercial
  href: https://artifacts.apis.io/moloco/terms/moloco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moloco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moloco/privacy/moloco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moloco-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/moloco/deprecation/moloco-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/moloco-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/moloco/compliance/moloco-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moloco-compliance.yml
- group: other
  href: https://artifacts.apis.io/moloco/eligibility/moloco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moloco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moloco/ai-preferences/moloco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moloco-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/moloco-mcm/agent-skills
created: '2026-07-31'
description: 'Moloco is a machine-learning advertising company that operates three developer-facing platforms: Moloco Ads (a performance demand-side platform for app marketers), Moloco Commerce Media / MCM (a retail-media platform that lets marketplaces and retailers run sponsored product, brand, display and reserved-display ads on their own inventory), and Moloco Streaming Monetization. Its public API surface spans a Campaign Management API and a Cloud Auth API on api.moloco.cloud for the DSP side, plus MCM Management, Decision, Event and Webhook APIs on mcm-api.moloco.com for the commerce-media side, covering ad accounts, products, campaigns, ad groups, creatives, audience targets, catalog items, wallets, spending limits, reporting, log export, real-time ad decisioning and first-party user-event ingestion.'
finops:
- has_sources: true
  method: derived
  name: MOLOCO Finops
  primary_unit: ''
  service_category: ''
  slug: moloco-finops
  template: true
image: https://cdn.prod.website-files.com/6237fca0466ffd9274a1dbdd/6a4b55676ce1b724bd4b3bb2_Open%20Graph%20image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.moloco.cloud.
  name: MOLOCO MCP Server
  slug: moloco-mcp-yml
modified: '2026-08-13'
name: MOLOCO
nav: Providers
network: true
overview: 'MOLOCO publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Ad Manager Account API, Analytics API, Asset API, and 38 more. Tagged areas include Advertising, AdTech, DSP, Retail Media, and Commerce Media.


  The MOLOCO catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MOLOCO''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 51 more developer resources.'
plans:
- name: MOLOCO Plans Pricing
  plan_count: 0
  slug: moloco-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 11
  name: MOLOCO Rate Limits
  slug: moloco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: MOLOCO API Rules
  rule_count: 56
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 16
  slug: moloco-rules
scopes:
- name: MOLOCO Scopes
  scope_count: 2
  slug: moloco-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 5.96
      facet: upsert
      mean: 7.06
      score: 66.7
      weight: 0.1
    base: 63.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.82
  coverage:
    artifact_dirs: 45
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 66.5
    developer_ergonomics: 85.5
    discoverability: 80.0
    operational_transparency: 72.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 56.1
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 66.7
screenshot: https://apis.io/screenshots/moloco/moloco-2026-08-07T184114.png
security:
- kind: authentication
  name: MOLOCO Authentication
  slug: moloco-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: MOLOCO Domain Security
  slug: moloco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: MOLOCO Trust Center
  slug: moloco-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 6
skills:
- name: ad-preview-template
  slug: moloco-ad-preview-template
  url: https://artifacts.apis.io/moloco/skills/moloco-ad-preview-template.md
- name: moloco-ads-reporting
  slug: moloco-ads-reporting
  url: https://artifacts.apis.io/moloco/skills/moloco-ads-reporting.md
- name: moloco-consume-mcm-webhooks
  slug: moloco-consume-mcm-webhooks
  url: https://artifacts.apis.io/moloco/skills/moloco-consume-mcm-webhooks.md
- name: moloco-launch-ads-campaign
  slug: moloco-launch-ads-campaign
  url: https://artifacts.apis.io/moloco/skills/moloco-launch-ads-campaign.md
- name: moloco-manage-mcm-budget
  slug: moloco-manage-mcm-budget
  url: https://artifacts.apis.io/moloco/skills/moloco-manage-mcm-budget.md
- name: moloco-serve-retail-media-ad
  slug: moloco-serve-retail-media-ad
  url: https://artifacts.apis.io/moloco/skills/moloco-serve-retail-media-ad.md
slug: moloco
tags:
- Advertising
- AdTech
- DSP
- Retail Media
- Commerce Media
- Programmatic Advertising
- Campaign Management
- Ad Serving
- Machine Learning
- Mobile Marketing
- Reporting
- User Events
website: https://www.moloco.com/
---
