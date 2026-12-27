---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 989
  human_in_the_loop: 12
  name: Kibo Commerce Agentic Access
  operation_count: 1704
  slug: kibo-commerce-agentic-access
  summary_line: 1704 operations · 989 acting · 12 human-in-the-loop
api_count: 29
apis:
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The AccountRankingRule API from Kibo Commerce — 4 operation(s) for accountrankingrule.
  name: Kibo Commerce Account Ranking Rule API
  phrasing_intents:
  - id: postCommerceRulesCustomerEvaluateByCustomerAccountId
    intent: Evaluate a customer against account ranking rules
    question: How do I score a customer against account ranking rules?
  - id: getCommerceRulesCustomer
    intent: List account ranking rules
    question: What account ranking rules are configured?
  - id: postCommerceRulesCustomer
    intent: Create an account ranking rule
    question: How do I create a new account ranking rule?
  - id: deleteCommerceRulesCustomerByCode
    intent: Delete an account ranking rule
    question: How do I delete a customer ranking rule?
  - id: getCommerceRulesCustomerByCode
    intent: Get an account ranking rule
    question: What expression does a specific ranking rule use?
  - id: putCommerceRulesCustomerByCode
    intent: Update an account ranking rule
    question: How do I change the expression of an existing ranking rule?
  - id: getCommerceRulesCustomerByCodeUsages
    intent: List where a ranking rule is used
    question: Which customers use a given ranking rule?
  phrasing_ops: 7
  slug: kibo-commerce-accountrankingrule-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The AddressValidation API from Kibo Commerce — 1 operation(s) for addressvalidation.
  name: Kibo Commerce Address Validation API
  phrasing_intents:
  - id: postCommerceCustomerAddressvalidation
    intent: Validate an address
    question: How do I check whether a customer's address is valid?
  phrasing_ops: 1
  slug: kibo-commerce-addressvalidation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The AdminAuthTicket API from Kibo Commerce — 5 operation(s) for adminauthticket.
  name: Kibo Commerce Admin Auth Ticket API
  phrasing_intents:
  - id: postPlatformAdminuserAuthticketsTenants
    intent: Log an admin user into a tenant
    question: How do I authenticate an admin user for a specific tenant?
  - id: putPlatformAdminuserAuthticketsTenants
    intent: Reauthenticate the admin user for a tenant
    question: How do I switch an admin user to a different tenant?
  - id: postPlatformAdminuserAuthticketsWsfedAuthById
    intent: Create an admin auth ticket from a WS-Fed challenge
    question: How do I create an admin auth ticket using a WS-Fed challenge ID?
  - id: deletePlatformAdminuserAuthtickets
    intent: Log an admin user out by deleting their refresh token
    question: How do I log an admin user out of the platform?
  - id: getPlatformAdminuserAuthticketsWsfedChallengeById
    intent: Get the WS-Fed challenge URL for an admin user
    question: Where do I send an admin user to authenticate with WS-Fed?
  - id: getPlatformAdminuserAuthticketsWsfedSignOutById
    intent: Get the WS-Fed sign-out URL for an admin user
    question: How do I log an admin user out of WS-Fed?
  phrasing_ops: 6
  slug: kibo-commerce-adminauthticket-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The AdminGroup API from Kibo Commerce — 4 operation(s) for admingroup.
  name: Kibo Commerce Admin Group API
  phrasing_intents:
  - id: postPlatformAdminuserGroupsByGroupCodeAddusers
    intent: Add users to an admin group
    question: How do I add several users to an admin group at once?
  - id: deletePlatformAdminuserGroupsByGroupCode
    intent: Delete an admin group
    question: How do I delete an admin group?
  - id: getPlatformAdminuserGroupsByGroupCode
    intent: Get an admin group
    question: What users belong to a particular admin group?
  - id: putPlatformAdminuserGroupsByGroupCode
    intent: Update an admin group
    question: How do I rename an admin group or change its scope?
  - id: getPlatformAdminuserGroups
    intent: List admin groups
    question: Which admin groups exist in the system?
  - id: postPlatformAdminuserGroups
    intent: Create an admin group
    question: How do I create a new admin group?
  - id: postPlatformAdminuserGroupsByGroupCodeRemoveusers
    intent: Remove users from an admin group
    question: How do I take users out of an admin group?
  phrasing_ops: 7
  slug: kibo-commerce-admingroup-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The AdminUser API from Kibo Commerce — 10 operation(s) for adminuser.
  name: Kibo Commerce Admin User API
  phrasing_intents:
  - id: deletePlatformAdminuserAccountsByUserIdRolesByRoleId
    intent: Remove a role from an admin user
    question: How do I take a role away from an admin user?
  - id: postPlatformAdminuserAccountsByUserIdRolesByRoleId
    intent: Add a role to an admin user
    question: How do I give an admin user a new role?
  - id: postPlatformAdminuserAccountsByUserIdChangePassword
    intent: Change an admin user's password
    question: How do I change an admin user's password?
  - id: postPlatformAdminuserAccountsByUserIdChangeUserPassword
    intent: Change a user's password via Change-User-Password
    question: How do I use the Change-User-Password call to give a user a new password in Kibo?
  - id: getPlatformAdminuserAccountsByUserIdTenants
    intent: Get a user's tenant scope
    question: Which tenants can a given admin user access?
  - id: deletePlatformAdminuserAccountsByUserId
    intent: Delete an admin user
    question: How do I remove an admin user account?
  - id: getPlatformAdminuserAccountsByUserId
    intent: Get an admin user's details
    question: What are the details of a specific admin user?
  - id: putPlatformAdminuserAccountsByUserId
    intent: Update an admin user
    question: How do I change an admin user's email or phone number?
  phrasing_ops: 14
  slug: kibo-commerce-adminuser-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The AppAuthTickets API from Kibo Commerce — 4 operation(s) for appauthtickets.
  name: Kibo Commerce App Auth Tickets API
  phrasing_intents:
  - id: postPlatformApplicationsAuthtickets
    intent: Authenticate an application with a shared secret
    question: How do I get auth tokens for an application using its shared secret?
  - id: deletePlatformApplicationsAuthticketsByRefreshToken
    intent: Revoke an application's refresh token
    question: How do I force an app to re-authenticate by expiring its refresh token?
  - id: postPlatformApplicationsAuthticketsOauth
    intent: Authenticate an application with OAuth
    question: Can I authenticate an app using OAuth instead of a shared secret?
  - id: putPlatformApplicationsAuthticketsRefreshTicket
    intent: Refresh an application's auth ticket
    question: How do I get a new access token without re-authenticating the app?
  phrasing_ops: 4
  slug: kibo-commerce-appauthtickets-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The AppEvent API from Kibo Commerce — 3 operation(s) for appevent.
  name: Kibo Commerce App Event API
  phrasing_intents:
  - id: postPlatformAppdevAppsubscriptionsEvents
    intent: Subscribe an app to events
    question: How do I get my app notified when certain events fire?
  - id: putPlatformAppdevAppsubscriptionsEvents
    intent: Update an application event subscription
    question: How do I change the callback URL of an existing app event subscription?
  - id: deletePlatformAppdevAppsubscriptionsEventsByApplicationSubscriptionId
    intent: Delete an application event subscription
    question: How do I unsubscribe an app from events by its subscription ID?
  - id: getPlatformAppdevAppsubscriptionsBySubscriptionId
    intent: Get an application event subscription
    question: Which events is a particular app subscription listening for?
  phrasing_ops: 4
  slug: kibo-commerce-appevent-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The AppInstall API from Kibo Commerce — 5 operation(s) for appinstall.
  name: Kibo Commerce App Install API
  phrasing_intents:
  - id: getPlatformAppdevAppinstallApplicationEntitlementByApplicationEntitlementId
    intent: Get one app entitlement
    question: How do I look up a single installed app's entitlement?
  - id: getPlatformAppdevAppinstallApplicationEntitlement
    intent: List installed apps
    question: Which apps are installed in my dev account?
  - id: postPlatformAppdevAppinstallApplicationEntitlement
    intent: Install an app entitlement
    question: How do I install an app into my dev account?
  - id: getPlatformAppdevAppinstallApplicationversionByApplicationIdEntitlements
    intent: List entitlements for an app
    question: Which tenants have a particular app installed?
  - id: getPlatformAppdevAppinstallTenantByTenantIdEntitlements
    intent: List app entitlements for a tenant
    question: What apps are installed in a specific tenant?
  - id: postPlatformAppdevAppinstallToproductiontenant
    intent: Install an app into production
    question: How do I install an app into a production tenant?
  phrasing_ops: 6
  slug: kibo-commerce-appinstall-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The B2BAccount API from Kibo Commerce — 31 operation(s) for b2baccount.
  name: Kibo Commerce B2B Account API
  phrasing_intents:
  - id: deleteCommerceCustomerB2baccountsByAccountIdSalesrepByUserId
    intent: Remove a sales rep from a B2B account
    question: How do I take a sales rep off a B2B account?
  - id: postCommerceCustomerB2baccountsByAccountIdSalesrepByUserId
    intent: Add a sales rep to a B2B account
    question: How do I assign a sales rep to a B2B account?
  - id: postCommerceCustomerB2baccountsByAccountIdAddsalesreps
    intent: Add several sales reps to a B2B account
    question: Can I add a batch of sales reps to a B2B account at once?
  - id: postCommerceCustomerB2baccountsByAccountIdUser
    intent: Add a user to a B2B account
    question: How do I add a new user to a B2B account?
  - id: deleteCommerceCustomerB2baccountsByAccountIdUserByUserIdRolesByRoleId
    intent: Remove a role from a user on a B2B account
    question: How do I take a role away from a B2B user?
  - id: postCommerceCustomerB2baccountsByAccountIdUserByUserIdRolesByRoleId
    intent: Give a user a role on a B2B account
    question: How do I make a B2B user an admin or purchaser?
  - id: deleteCommerceCustomerB2baccountsRolesByRoleIdAccountsByAccountId
    intent: Remove a role from a B2B account
    question: How do I take a role off a B2B account?
  - id: putCommerceCustomerB2baccountsRolesByRoleIdAccountsByAccountId
    intent: Assign a role to a B2B account
    question: How do I give a role to a whole B2B account?
  phrasing_ops: 41
  slug: kibo-commerce-b2baccount-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The B2BContact API from Kibo Commerce — 1 operation(s) for b2bcontact.
  name: Kibo Commerce B2B Contact API
  phrasing_intents:
  - id: getCommerceCustomerB2bcontacts
    intent: List B2B contacts
    question: Which B2B contacts are set up for my business customers?
  phrasing_ops: 1
  slug: kibo-commerce-b2bcontact-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The B2BSettings API from Kibo Commerce — 1 operation(s) for b2bsettings.
  name: Kibo Commerce B2B Settings API
  phrasing_intents:
  - id: getCommerceSettingsB2bB2bsettings
    intent: Get B2B settings
    question: What B2B settings are configured for my B2B store?
  - id: postCommerceSettingsB2bB2bsettings
    intent: Create B2B settings
    question: How do I set up B2B settings for the first time?
  - id: putCommerceSettingsB2bB2bsettings
    intent: Update B2B settings
    question: How do I change the blanket order or call-off order settings for B2B?
  phrasing_ops: 3
  slug: kibo-commerce-b2bsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The BackorderRebalancingRules API from Kibo Commerce — 3 operation(s) for backorderrebalancingrules.
  name: Kibo Commerce Backorder Rebalancing Rules API
  phrasing_intents:
  - id: deleteCommerceRulesBackorderrebalancingByCode
    intent: Delete a backorder rebalancing rule
    question: How do I remove a backorder rebalancing rule?
  - id: getCommerceRulesBackorderrebalancingByCode
    intent: Get a backorder rebalancing rule
    question: How do I see the product and shipment rules in one backorder rebalancing rule?
  - id: putCommerceRulesBackorderrebalancingByCode
    intent: Update a backorder rebalancing rule
    question: Can I change the product rules on an existing backorder rebalancing rule?
  - id: getCommerceRulesBackorderrebalancing
    intent: List backorder rebalancing rules
    question: Which backorder rebalancing rules are currently active?
  - id: postCommerceRulesBackorderrebalancing
    intent: Create a backorder rebalancing rule
    question: How do I create a backorder rebalancing rule for a product?
  - id: putCommerceRulesBackorderrebalancingByCodeRank
    intent: Reorder backorder rebalancing rules by rank
    question: How do I move a backorder rebalancing rule to a different rank?
  phrasing_ops: 6
  slug: kibo-commerce-backorderrebalancingrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The BatchJob API from Kibo Commerce — 7 operation(s) for batchjob.
  name: Kibo Commerce Batch Job API
  phrasing_intents:
  - id: getPlatformDataBatchJobActionsByCode
    intent: List actions available for a batch job
    question: What actions can I perform on a batch job, like start or cancel?
  - id: postPlatformDataBatchJobActionsByCode
    intent: Perform an action on a batch job
    question: How do I start a batch job?
  - id: deletePlatformDataBatchJobByCode
    intent: Delete a batch job
    question: How do I delete a batch job?
  - id: getPlatformDataBatchJobByCode
    intent: Get a batch job
    question: What is the status of a specific batch job?
  - id: putPlatformDataBatchJobByCode
    intent: Rename a batch job
    question: Can I rename an existing batch job?
  - id: postPlatformDataBatchJobActionsByCodeItemsByCorrelationId
    intent: Get one item in a batch job
    question: How do I see the result of a single item in a batch job?
  - id: postPlatformDataBatchJobActionsByCodeItems
    intent: List items in a batch job
    question: Which items in a batch job have failed processing?
  - id: getPlatformDataBatchJobActionsSummaries
    intent: List batch job summaries
    question: What batch jobs have been run recently?
  phrasing_ops: 11
  slug: kibo-commerce-batchjob-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The BlanketOrder API from Kibo Commerce — 17 operation(s) for blanketorder.
  name: Kibo Commerce Blanket Order API
  phrasing_intents:
  - id: postCommerceBlanketordersByBlanketOrderIdItems
    intent: Add a product to a blanket order
    question: How do I add a product to a blanket order?
  - id: getCommerceBlanketordersAggregate
    intent: Sum blanket order remaining quantities
    question: How much blanket order quantity is still available across my orders?
  - id: postCommerceBlanketordersActionsBulkCancel
    intent: Cancel several blanket orders at once
    question: Can I cancel many blanket orders in one request?
  - id: postCommerceBlanketordersByBlanketOrderIdCancel
    intent: Cancel a blanket order
    question: How do I cancel a blanket order?
  - id: postCommerceBlanketordersByBlanketOrderIdItemsByItemIdCancel
    intent: Cancel one item on a blanket order
    question: Can I cancel just one product line on a blanket order?
  - id: deleteCommerceBlanketordersByBlanketOrderIdAttributesByAttributeFqn
    intent: Delete a blanket order header attribute
    question: How do I remove a custom attribute from a blanket order?
  - id: deleteCommerceBlanketordersByBlanketOrderIdItemsByItemIdAttributesByAttributeFqn
    intent: Delete a blanket order item attribute
    question: How do I remove a custom attribute from one line of a blanket order?
  - id: deleteCommerceBlanketordersByBlanketOrderId
    intent: Delete a blanket order
    question: How do I delete a blanket order?
  phrasing_ops: 26
  slug: kibo-commerce-blanketorder-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CallOffOrder API from Kibo Commerce — 19 operation(s) for callofforder.
  name: Kibo Commerce Call Off Order API
  phrasing_intents:
  - id: postCommerceCalloffordersByCallOffOrderIdItems
    intent: Add an item to a call-off order
    question: How do I add a product to a call-off order?
  - id: getCommerceCalloffordersAggregate
    intent: Aggregate call-off order quantities
    question: How many units have been requested across all call-off orders?
  - id: postCommerceCalloffordersActionsBulkCancel
    intent: Cancel several call-off orders at once
    question: Can I cancel many call-off orders in one request?
  - id: postCommerceCalloffordersByCallOffOrderIdItemsByItemIdCancel
    intent: Cancel one item on a call-off order
    question: How do I cancel a single item on a call-off order?
  - id: deleteCommerceCalloffordersByCallOffOrderIdAttributesByAttributeFqn
    intent: Delete a call-off order header attribute
    question: How do I remove a custom attribute from a call-off order?
  - id: deleteCommerceCalloffordersByCallOffOrderIdItemsByItemIdAttributesByAttributeFqn
    intent: Delete a line-level attribute on a call-off item
    question: How do I remove a custom attribute from one item on a call-off order?
  - id: getCommerceCalloffordersByCallOffOrderIdAttributes
    intent: Get a call-off order's header attributes
    question: What custom attributes are set on a call-off order?
  - id: postCommerceCalloffordersByCallOffOrderIdAttributes
    intent: Create attributes on a call-off order header
    question: Can I create attributes on a call-off order header without overwriting existing ones?
  phrasing_ops: 26
  slug: kibo-commerce-callofforder-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CallOffOrderRule API from Kibo Commerce — 4 operation(s) for callofforderrule.
  name: Kibo Commerce Call Off Order Rule API
  phrasing_intents:
  - id: postCommerceRulesCallOffOrderByCodeEvaluate
    intent: Evaluate a call-off order rule
    question: Which call-off orders match a given rule?
  - id: getCommerceRulesCallOffOrder
    intent: List call-off order rules
    question: What call-off order rules exist in my tenant?
  - id: postCommerceRulesCallOffOrder
    intent: Create a call-off order rule
    question: How do I create a rule that limits call-off orders?
  - id: deleteCommerceRulesCallOffOrderByCode
    intent: Delete a call-off order rule
    question: How do I hard-delete a call-off order rule?
  - id: getCommerceRulesCallOffOrderByCode
    intent: Get a call-off order rule
    question: What does a specific call-off order rule contain?
  - id: putCommerceRulesCallOffOrderByCode
    intent: Update a call-off order rule
    question: How do I change the expression of an existing call-off order rule?
  - id: getCommerceRulesCallOffOrderSchema
    intent: Get the call-off order rule authoring schema
    question: Which expression fields and operators can I write in call-off order rules?
  phrasing_ops: 7
  slug: kibo-commerce-callofforderrule-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CallOffReleaseRules API from Kibo Commerce — 3 operation(s) for calloffreleaserules.
  name: Kibo Commerce Call Off Release Rules API
  phrasing_intents:
  - id: deleteCommerceRulesCalloffreleaseByCode
    intent: Delete a call-off release rule
    question: How do I permanently delete a call-off release rule?
  - id: getCommerceRulesCalloffreleaseByCode
    intent: Get a call-off release rule
    question: How do I look up one call-off release rule by its code?
  - id: putCommerceRulesCalloffreleaseByCode
    intent: Update a call-off release rule
    question: How do I change the days before ship date a call-off release rule applies?
  - id: getCommerceRulesCalloffrelease
    intent: List call-off release rules
    question: Which call-off release rules are currently active?
  - id: postCommerceRulesCalloffrelease
    intent: Create a call-off release rule
    question: How do I create a new call-off release rule for a product?
  - id: putCommerceRulesCalloffreleaseByCodeRank
    intent: Reorder a call-off release rule's rank
    question: How do I change the priority rank of a call-off release rule?
  phrasing_ops: 6
  slug: kibo-commerce-calloffreleaserules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Campaigns API from Kibo Commerce — 2 operation(s) for campaigns.
  name: Kibo Commerce Campaigns API
  phrasing_intents:
  - id: getCommerceCatalogStorefrontCampaignsByCampaignId
    intent: Get a search campaign
    question: How do I look up one search campaign by its ID?
  - id: getCommerceCatalogStorefrontCampaignsAll
    intent: List search campaigns
    question: Which search campaigns are configured in the storefront?
  phrasing_ops: 2
  slug: kibo-commerce-campaigns-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CancelReasons API from Kibo Commerce — 1 operation(s) for cancelreasons.
  name: Kibo Commerce Cancel Reasons API
  phrasing_intents:
  - id: getCancelReasons
    intent: List order cancellation reasons
    question: What reasons can shoppers give for cancelling an order?
  phrasing_ops: 1
  slug: kibo-commerce-cancelreasons-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CarrierConfiguration API from Kibo Commerce — 2 operation(s) for carrierconfiguration.
  name: Kibo Commerce Carrier Configuration API
  phrasing_intents:
  - id: deleteCommerceShippingAdminCarriersByCarrierId
    intent: Delete a carrier configuration
    question: How do I remove a shipping carrier configuration?
  - id: getCommerceShippingAdminCarriersByCarrierId
    intent: Get a carrier configuration
    question: What settings are configured for a particular shipping carrier?
  - id: postCommerceShippingAdminCarriersByCarrierId
    intent: Create a carrier configuration
    question: How do I add a new shipping carrier to my store?
  - id: putCommerceShippingAdminCarriersByCarrierId
    intent: Update a carrier configuration
    question: How do I change the settings of an existing shipping carrier?
  - id: getCommerceShippingAdminCarriers
    intent: List shipping carrier configurations
    question: Which shipping carriers are configured in my store?
  phrasing_ops: 5
  slug: kibo-commerce-carrierconfiguration-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CarrierConfigurationGlobal API from Kibo Commerce — 3 operation(s) for carrierconfigurationglobal.
  name: Kibo Commerce Carrier Configuration Global API
  phrasing_intents:
  - id: getCommerceShippingGlobalCarriersByCarrierIdServiceTypesByLocaleCode
    intent: List service types for a carrier
    question: What service types does a given carrier offer in a locale?
  - id: getCommerceShippingGlobalCarriersServiceTypesByLocaleCode
    intent: List service types for all carriers
    question: Which service types are available across all carriers?
  - id: getCommerceShippingGlobalCarriersSignatureOptions
    intent: List signature options for shipping
    question: What signature options are available for shipping labels?
  phrasing_ops: 3
  slug: kibo-commerce-carrierconfigurationglobal-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CarrierCredential API from Kibo Commerce — 2 operation(s) for carriercredential.
  name: Kibo Commerce Carrier Credential API
  phrasing_intents:
  - id: getCommerceShippingAdminCarriersCredentials
    intent: List carrier shipping credentials
    question: Which carriers have shipping credentials set up?
  - id: deleteCommerceShippingAdminCarriersCredentialsByCarrierId
    intent: Delete carrier shipping credentials
    question: Can I remove a carrier's credentials?
  - id: getCommerceShippingAdminCarriersCredentialsByCarrierId
    intent: Get a carrier's shipping credentials
    question: What credentials are stored for one carrier?
  - id: postCommerceShippingAdminCarriersCredentialsByCarrierId
    intent: Create carrier shipping credentials
    question: How do I set up API credentials for a shipping carrier?
  - id: putCommerceShippingAdminCarriersCredentialsByCarrierId
    intent: Update a carrier's shipping credentials
    question: How do I change the API keys stored for a carrier?
  phrasing_ops: 5
  slug: kibo-commerce-carriercredential-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CarrierCredentialSet API from Kibo Commerce — 3 operation(s) for carriercredentialset.
  name: Kibo Commerce Carrier Credential Set API
  phrasing_intents:
  - id: postCommerceShippingAdminCarriersCredentialSetsByCarrierId
    intent: Create a carrier credential set
    question: How do I store a carrier's API credentials so my store can ship with them?
  - id: deleteCommerceShippingAdminCarriersCredentialSetsByCarrierIdByCode
    intent: Delete a carrier credential set
    question: How do I remove a carrier credential set I no longer ship with?
  - id: getCommerceShippingAdminCarriersCredentialSetsByCarrierIdByCode
    intent: Get a carrier credential set
    question: How do I look up one credential set for a carrier by its code?
  - id: putCommerceShippingAdminCarriersCredentialSetsByCarrierIdByCode
    intent: Update a carrier credential set
    question: How do I rotate the API keys stored in a carrier credential set?
  - id: getCommerceShippingAdminCarriersCredentialSets
    intent: List carrier credential sets
    question: Which credential sets are configured for my carriers?
  phrasing_ops: 5
  slug: kibo-commerce-carriercredentialset-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CarrierDefinition API from Kibo Commerce — 2 operation(s) for carrierdefinition.
  name: Kibo Commerce Carrier Definition API
  phrasing_intents:
  - id: getCommerceShippingAdminCarriersDefinitionsByCarrierId
    intent: Get one shipping carrier definition
    question: How do I look up the settings of a single shipping carrier?
  - id: getCommerceShippingAdminCarriersDefinitions
    intent: List shipping carrier definitions
    question: Which shipping carriers are defined for my tenant?
  phrasing_ops: 2
  slug: kibo-commerce-carrierdefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Cart API from Kibo Commerce — 23 operation(s) for cart.
  name: Kibo Commerce Cart API
  phrasing_intents:
  - id: postCommerceCartsCurrentBulkitems
    intent: Add several items to the current cart
    question: How do I add multiple products to my own shopping cart in one request?
  - id: putCommerceCartsCurrentBulkitems
    intent: Update several items in the current cart
    question: How do I change the quantities of several items in my own cart at once?
  - id: postCommerceCartsByCartIdBulkitems
    intent: Add several items to a named cart
    question: How do I add multiple products to a cart I own?
  - id: putCommerceCartsByCartIdBulkitems
    intent: Update several items in a named cart
    question: How do I change quantities in a specific cart I own?
  - id: deleteCommerceCartsByCartIdCouponsByCouponCode
    intent: Remove a coupon from a cart
    question: How do I remove a coupon I already applied to a cart?
  - id: putCommerceCartsByCartIdCouponsByCouponCode
    intent: Apply a coupon to a cart
    question: How do I apply a discount coupon to a cart?
  - id: putCommerceCartsCurrentBulkitemsDelete
    intent: Remove several items from the current cart
    question: How do I remove multiple items from my own cart in one request?
  - id: putCommerceCartsByCartIdBulkitemsDelete
    intent: Remove several items from a named cart
    question: How do I bulk remove items from a cart I own?
  phrasing_ops: 46
  slug: kibo-commerce-cart-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CartSettings API from Kibo Commerce — 1 operation(s) for cartsettings.
  name: Kibo Commerce Cart Settings API
  phrasing_intents:
  - id: getCommerceSettingsCartCartsettings
    intent: Get the cart settings
    question: What cart settings are currently configured?
  - id: postCommerceSettingsCartCartsettings
    intent: Create cart settings
    question: How do I set up cart settings for the first time?
  - id: putCommerceSettingsCartCartsettings
    intent: Update the cart settings
    question: How do I change the cart settings?
  phrasing_ops: 3
  slug: kibo-commerce-cartsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Categories API from Kibo Commerce — 13 operation(s) for categories.
  name: Kibo Commerce Categories API
  phrasing_intents:
  - id: postCommerceCatalogAdminCategoriesByCategoryIdAddProducts
    intent: Add products to a category
    question: How do I add several products to a category at once?
  - id: getCommerceCatalogAdminCategories
    intent: List catalog categories
    question: What categories exist in my catalog?
  - id: postCommerceCatalogAdminCategories
    intent: Create a category
    question: How do I add a new category to the catalog?
  - id: deleteCommerceCatalogAdminCategoriesByCategoryId
    intent: Delete a category
    question: How do I delete a category?
  - id: getCommerceCatalogAdminCategoriesByCategoryId
    intent: Get a category
    question: What are the details of one category?
  - id: putCommerceCatalogAdminCategoriesByCategoryId
    intent: Update a category
    question: How do I rename or move a category?
  - id: deleteCommerceCatalogAdminCategoriesByCategoryIdAttributesByAttributeFQN
    intent: Delete a category attribute
    question: How do I remove an attribute from a category?
  - id: getCommerceCatalogAdminCategoriesByCategoryIdAttributesByAttributeFQN
    intent: Get a category attribute
    question: What values does a category attribute accept?
  phrasing_ops: 19
  slug: kibo-commerce-categories-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CategoryAttributeDefinition API from Kibo Commerce — 3 operation(s) for categoryattributedefinition.
  name: Kibo Commerce Category Attribute Definition API
  phrasing_intents:
  - id: getCommerceCatalogAdminCategoryattributedefinitionAttributesByAttributeFQN
    intent: Get a category attribute definition
    question: What is the definition of a category attribute by its FQN?
  - id: putCommerceCatalogAdminCategoryattributedefinitionAttributesByAttributeFQN
    intent: Update a category attribute definition
    question: How do I change the display group or value type of a category attribute?
  - id: getCommerceCatalogAdminCategoryattributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List a category attribute's vocabulary values
    question: What values are in the vocabulary of a category attribute?
  - id: getCommerceCatalogAdminCategoryattributedefinitionAttributes
    intent: List category attribute definitions
    question: Which category attributes are defined in the catalog?
  - id: postCommerceCatalogAdminCategoryattributedefinitionAttributes
    intent: Create a category attribute definition
    question: How do I add a new attribute to product categories?
  phrasing_ops: 5
  slug: kibo-commerce-categoryattributedefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Channel API from Kibo Commerce — 2 operation(s) for channel.
  name: Kibo Commerce Channel API
  phrasing_intents:
  - id: deleteCommerceChannelsByCode
    intent: Delete a commerce channel
    question: How do I delete a channel I no longer use?
  - id: getCommerceChannelsByCode
    intent: Get a commerce channel
    question: How do I look up one channel by its code?
  - id: putCommerceChannelsByCode
    intent: Update a commerce channel
    question: How do I rename or reassign a channel?
  - id: getCommerceChannels
    intent: List commerce channels
    question: Which channels exist for financial reporting?
  - id: postCommerceChannels
    intent: Create a commerce channel
    question: How do I create a new channel for a new region?
  phrasing_ops: 5
  slug: kibo-commerce-channel-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ChannelGroup API from Kibo Commerce — 2 operation(s) for channelgroup.
  name: Kibo Commerce Channel Group API
  phrasing_intents:
  - id: deleteCommerceChannelgroupsByCode
    intent: Delete a channel group
    question: How do I delete a channel group?
  - id: getCommerceChannelgroupsByCode
    intent: Get a channel group
    question: How do I look up one channel group by its code?
  - id: putCommerceChannelgroupsByCode
    intent: Update a channel group
    question: Can I rename an existing channel group?
  - id: getCommerceChannelgroups
    intent: List channel groups
    question: Which channel groups exist in my store?
  - id: postCommerceChannelgroups
    intent: Create a channel group
    question: How do I create a new channel group?
  phrasing_ops: 5
  slug: kibo-commerce-channelgroup-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Checkout API from Kibo Commerce — 25 operation(s) for checkout.
  name: Kibo Commerce Checkout API
  phrasing_intents:
  - id: postCommerceCheckoutsByCheckoutIdItems
    intent: Add a product to a checkout
    question: How do I add a product to a shopper's cart?
  - id: deleteCommerceCheckoutsByCheckoutIdCouponsByCouponCode
    intent: Remove a coupon from a checkout
    question: How do I remove a coupon from a shopper's cart?
  - id: putCommerceCheckoutsByCheckoutIdCouponsByCouponCode
    intent: Apply a coupon to a checkout
    question: How do I apply a discount coupon to a shopper's cart?
  - id: postCommerceCheckoutsByCheckoutIdItemsDestinations
    intent: Assign checkout items to destinations
    question: How do I ship different items in a cart to different addresses?
  - id: putCommerceCheckoutsByCheckoutIdPriceList
    intent: Change the price list on a checkout
    question: How do I switch a shopper's cart to a different price list?
  - id: postCommerceCheckoutsByCheckoutIdPaymentsActions
    intent: Take a payment action on a checkout
    question: How do I capture or void a payment on a checkout?
  - id: deleteCommerceCheckoutsByCheckoutIdItemsByItemId
    intent: Remove an item from a checkout
    question: How do I remove a product from a shopper's cart?
  - id: getCommerceCheckoutsByCheckoutIdActions
    intent: List actions available on a checkout
    question: What actions can I take on a shopper's cart?
  phrasing_ops: 35
  slug: kibo-commerce-checkout-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CheckoutSettings API from Kibo Commerce — 5 operation(s) for checkoutsettings.
  name: Kibo Commerce Checkout Settings API
  phrasing_intents:
  - id: deleteCommerceSettingsCheckoutPaymentsettingsThirdpartyworkflowsByFullyQualifiedName
    intent: Delete a third-party payment workflow
    question: How do I remove a third-party payment workflow from my checkout?
  - id: getCommerceSettingsCheckout
    intent: Get all checkout settings
    question: What payment gateway and credentials are set for checkout?
  - id: getCommerceSettingsCheckoutCustomercheckoutsettings
    intent: Get customer checkout settings
    question: Is login required to check out?
  - id: putCommerceSettingsCheckoutCustomercheckoutsettings
    intent: Update customer checkout settings
    question: How do I make login required for checkout?
  - id: getCommerceSettingsCheckoutPaymentsettingsThirdpartyworkflowByFullyQualifiedName
    intent: Get a third-party payment workflow
    question: What does a specific third-party payment workflow do?
  - id: getCommerceSettingsCheckoutPaymentsettingsThirdpartyworkflows
    intent: List third-party payment workflows
    question: Which third-party payment workflows are defined?
  - id: putCommerceSettingsCheckoutPaymentsettingsThirdpartyworkflows
    intent: Add a third-party payment workflow
    question: How do I add a new payment provider workflow to checkout?
  phrasing_ops: 7
  slug: kibo-commerce-checkoutsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CouponSets API from Kibo Commerce — 9 operation(s) for couponsets.
  name: Kibo Commerce Coupon Sets API
  phrasing_intents:
  - id: postCommerceCatalogAdminCouponsetsByCouponSetCodeCouponcodesRemove
    intent: Remove coupons from a coupon set
    question: How do I take coupons out of a coupon set?
  - id: getCommerceCatalogAdminCouponsetsByCouponSetCodeAssigneddiscounts
    intent: List discounts assigned to a coupon set
    question: Which discounts are assigned to a coupon set?
  - id: postCommerceCatalogAdminCouponsetsByCouponSetCodeAssigneddiscounts
    intent: Assign a discount to a coupon set
    question: How do I attach an existing discount to a coupon set?
  - id: deleteCommerceCatalogAdminCouponsetsByCouponSetCodeCouponcodesByCouponCode
    intent: Delete one coupon from a coupon set
    question: How do I remove a single coupon code from a coupon set?
  - id: getCommerceCatalogAdminCouponsetsByCouponSetCodeCouponcodesByCouponCode
    intent: Get one coupon in a coupon set
    question: How do I look up a single coupon code in a coupon set?
  - id: deleteCommerceCatalogAdminCouponsetsByCouponSetCode
    intent: Delete a coupon set
    question: How do I delete a coupon set?
  - id: getCommerceCatalogAdminCouponsetsByCouponSetCode
    intent: Get a coupon set
    question: How do I view the details of a coupon set?
  - id: putCommerceCatalogAdminCouponsetsByCouponSetCode
    intent: Update a coupon set
    question: How do I change the name or dates of a coupon set?
  phrasing_ops: 15
  slug: kibo-commerce-couponsets-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Credit API from Kibo Commerce — 6 operation(s) for credit.
  name: Kibo Commerce Credit API
  phrasing_intents:
  - id: putCommerceCustomerCreditsByCodeAssociateToShopper
    intent: Associate a credit to a shopper
    question: How do I link a credit code to a specific shopper?
  - id: getCommerceCustomerCreditsByCodeAuditentries
    intent: List audit entries for a credit
    question: Who changed a credit and when?
  - id: deleteCommerceCustomerCreditsByCode
    intent: Delete a credit
    question: How do I remove a credit code?
  - id: getCommerceCustomerCreditsByCode
    intent: Get a credit by code
    question: What is the balance and expiry of a credit code?
  - id: putCommerceCustomerCreditsByCode
    intent: Update a credit
    question: Can I change the expiry date of a credit?
  - id: getCommerceCustomerCredits
    intent: List customer credits
    question: Which customers have store credit?
  - id: postCommerceCustomerCredits
    intent: Add store credit to a customer
    question: How do I give a customer store credit?
  - id: getCommerceCustomerCreditsByCodeTransactions
    intent: List transactions on a credit
    question: What has been spent and added to a credit?
  phrasing_ops: 10
  slug: kibo-commerce-credit-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Currencies API from Kibo Commerce — 1 operation(s) for currencies.
  name: Kibo Commerce Currencies API
  phrasing_intents:
  - id: getCommerceCatalogStorefrontCurrenciesExchangerates
    intent: Get currency exchange rates
    question: What are the current exchange rates for my store's currency?
  phrasing_ops: 1
  slug: kibo-commerce-currencies-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Currency API from Kibo Commerce — 4 operation(s) for currency.
  name: Kibo Commerce Currency API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminCurrencyByCurrencyCodeExchangeratesByToCurrencyCode
    intent: Delete a currency exchange rate
    question: How do I remove the exchange rate from one currency to another?
  - id: getCommerceCatalogAdminCurrencyByCurrencyCodeExchangeratesByToCurrencyCode
    intent: Get one exchange rate between currencies
    question: What is the exchange rate from USD to EUR?
  - id: getCommerceCatalogAdminCurrencyByCurrencyCodeExchangerates
    intent: List exchange rates for a currency
    question: What exchange rates are set for USD?
  - id: postCommerceCatalogAdminCurrencyByCurrencyCodeExchangerates
    intent: Update a currency's exchange rates
    question: Can I change the exchange rates for a currency?
  - id: putCommerceCatalogAdminCurrencyByCurrencyCodeExchangerates
    intent: Bulk update exchange rates for a currency
    question: Can I update many exchange rates for one currency at once?
  - id: deleteCommerceCatalogAdminCurrencyByCurrencyCode
    intent: Delete a currency localization
    question: Can I remove a currency from the catalog?
  - id: getCommerceCatalogAdminCurrencyByCurrencyCode
    intent: Get a currency localization
    question: What decimal places and rounding does a currency use?
  - id: putCommerceCatalogAdminCurrencyByCurrencyCode
    intent: Update a currency localization
    question: Can I change the number of decimal places on a currency?
  phrasing_ops: 10
  slug: kibo-commerce-currency-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CustomerAccount API from Kibo Commerce — 31 operation(s) for customeraccount.
  name: Kibo Commerce Customer Account API
  phrasing_intents:
  - id: postCommerceCustomerAccountsAddAccountAndLogin
    intent: Create a new customer account and log them in
    question: How do I sign up a new shopper and log them in automatically?
  - id: postCommerceCustomerAccountsBulk
    intent: Create many shopper accounts at once
    question: How do I bulk-create new shopper accounts for a site?
  - id: postCommerceCustomerAccountsByAccountIdCreateLogin
    intent: Add a login to an existing customer account
    question: How do I give an existing customer a login so they can sign in?
  - id: postCommerceCustomerAccountsByAccountIdChangePassword
    intent: Change a shopper's password
    question: How do I let a shopper change their own password?
  - id: postCommerceCustomerAccountsChangePasswords
    intent: Change several shoppers' passwords
    question: Can I change the passwords of many shoppers in a single request?
  - id: deleteCommerceCustomerAccountsByAccountId
    intent: Delete a customer account
    question: How do I delete a customer account?
  - id: getCommerceCustomerAccountsByAccountId
    intent: Get a customer account
    question: What are the details of a specific customer account?
  - id: putCommerceCustomerAccountsByAccountId
    intent: Update a customer account
    question: How do I change the billing contact on an existing customer account?
  phrasing_ops: 51
  slug: kibo-commerce-customeraccount-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CustomerAccountAttributeDefinitions API from Kibo Commerce — 3 operation(s) for customeraccountattributedefinitions.
  name: Kibo Commerce Customer Account Attribute Definitions API
  phrasing_intents:
  - id: getCommerceCustomerAccountattributedefinitionAttributesByAttributeFQN
    intent: Get a customer account attribute definition
    question: How do I look up a customer attribute definition by its FQN?
  - id: putCommerceCustomerAccountattributedefinitionAttributesByAttributeFQN
    intent: Update a customer account attribute definition
    question: Can I rename an existing customer attribute definition?
  - id: getCommerceCustomerAccountattributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: Get a customer attribute's vocabulary values
    question: What values are allowed for a customer attribute?
  - id: getCommerceCustomerAccountattributedefinitionAttributes
    intent: List customer account attribute definitions
    question: Which customer attributes are defined in my store?
  - id: postCommerceCustomerAccountattributedefinitionAttributes
    intent: Create a customer account attribute definition
    question: How do I add a new customer attribute like loyalty tier or membership level?
  phrasing_ops: 5
  slug: kibo-commerce-customeraccountattributedefinitions-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CustomerAttributeDefinition API from Kibo Commerce — 3 operation(s) for customerattributedefinition.
  name: Kibo Commerce Customer Attribute Definition API
  phrasing_intents:
  - id: getCommerceCustomerAttributedefinitionAttributesByAttributeFQN
    intent: Get a customer attribute definition by FQN
    question: How do I find a customer attribute definition using its FQN?
  - id: putCommerceCustomerAttributedefinitionAttributesByAttributeFQN
    intent: Update a customer attribute definition
    question: How do I change the display group or data type of an existing customer attribute?
  - id: getCommerceCustomerAttributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List a customer attribute's vocabulary values
    question: What values can a customer attribute take?
  - id: getCommerceCustomerAttributedefinitionAttributes
    intent: List customer attribute definitions
    question: Which customer attributes are defined in my store?
  - id: postCommerceCustomerAttributedefinitionAttributes
    intent: Create a customer attribute definition
    question: How do I add a custom attribute to customer accounts?
  phrasing_ops: 5
  slug: kibo-commerce-customerattributedefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CustomerSegment API from Kibo Commerce — 4 operation(s) for customersegment.
  name: Kibo Commerce Customer Segment API
  phrasing_intents:
  - id: postCommerceCustomerSegmentsByIdAccounts
    intent: Add accounts to a customer segment
    question: How do I add several accounts to a customer segment at once?
  - id: deleteCommerceCustomerSegmentsById
    intent: Delete a customer segment
    question: What happens to accounts that contain a segment I delete?
  - id: getCommerceCustomerSegmentsById
    intent: Get a customer segment
    question: What code and description does a customer segment have?
  - id: putCommerceCustomerSegmentsById
    intent: Update a customer segment
    question: Can I rename a customer segment or change its description?
  - id: getCommerceCustomerSegments
    intent: List customer segments
    question: Which customer segments exist on my site?
  - id: postCommerceCustomerSegments
    intent: Create a customer segment
    question: How do I create a new segment for VIP customers?
  - id: deleteCommerceCustomerSegmentsByIdAccountsByAccountId
    intent: Remove an account from a segment
    question: How do I take one account out of a customer segment?
  phrasing_ops: 7
  slug: kibo-commerce-customersegment-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CustomerSet API from Kibo Commerce — 2 operation(s) for customerset.
  name: Kibo Commerce Customer Set API
  phrasing_intents:
  - id: getCommerceCustomerCustomerSetsByCode
    intent: Get a customer group
    question: How do I look up a customer group by its code?
  - id: getCommerceCustomerCustomerSets
    intent: List customer groups
    question: Which customer groups are defined on my site?
  phrasing_ops: 2
  slug: kibo-commerce-customerset-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CustomerSurvey API from Kibo Commerce — 2 operation(s) for customersurvey.
  name: Kibo Commerce Customer Survey API
  phrasing_intents:
  - id: getCommerceShipmentsSurveysById
    intent: Get a customer survey
    question: How do I look up one customer survey by ID?
  - id: getCommerceShipmentsByShipmentNumberSurveys
    intent: List customer surveys for a shipment
    question: What customer surveys are attached to a shipment?
  - id: postCommerceShipmentsByShipmentNumberSurveys
    intent: Create a customer survey for a shipment
    question: How do I add a customer survey to a shipment?
  phrasing_ops: 3
  slug: kibo-commerce-customersurvey-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CustomerVisit API from Kibo Commerce — 2 operation(s) for customervisit.
  name: Kibo Commerce Customer Visit API
  phrasing_intents:
  - id: getCommerceCustomerVisitsByVisitId
    intent: Get a customer visit
    question: How do I see the details of one visit a customer made?
  - id: putCommerceCustomerVisitsByVisitId
    intent: Update a customer visit
    question: Can I change the browser location code on a visit?
  - id: getCommerceCustomerVisits
    intent: List a customer's visits
    question: What visits has a customer made to my site?
  - id: postCommerceCustomerVisits
    intent: Record a customer visit
    question: How do I log a new visit from a customer?
  phrasing_ops: 4
  slug: kibo-commerce-customervisit-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The CutoffTimeOverride API from Kibo Commerce — 1 operation(s) for cutofftimeoverride.
  name: Kibo Commerce Cutoff Time Override API
  phrasing_intents:
  - id: postCommerceAdminLocationsByLocationCodeCutofftime
    intent: Get a location's cut-off time override
    question: What cut-off time is set for a store location?
  phrasing_ops: 1
  slug: kibo-commerce-cutofftimeoverride-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DeveloperAdminAuthTicket API from Kibo Commerce — 1 operation(s) for developeradminauthticket.
  name: Kibo Commerce Developer Admin Auth Ticket API
  phrasing_intents:
  - id: deletePlatformDeveloperAuthtickets
    intent: Log out a developer by deleting their refresh token
    question: How do I log a developer out of a tenant?
  - id: postPlatformDeveloperAuthtickets
    intent: Get an auth ticket for a developer user
    question: How do I sign in to a tenant as a developer through the API?
  - id: putPlatformDeveloperAuthtickets
    intent: Reauthenticate a developer for a tenant
    question: How do I switch a developer's auth ticket to a different tenant?
  phrasing_ops: 3
  slug: kibo-commerce-developeradminauthticket-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Discounts API from Kibo Commerce — 20 operation(s) for discounts.
  name: Kibo Commerce Discounts API
  phrasing_intents:
  - id: getCommerceCatalogAdminDiscountsGenerateRandomCoupon
    intent: Generate a random coupon code
    question: Can I generate a random code for a new discount?
  - id: deleteCommerceCatalogAdminDiscountsByDiscountId
    intent: Delete a discount
    question: How do I remove a discount I no longer offer?
  - id: getCommerceCatalogAdminDiscountsByDiscountId
    intent: Get a discount's details
    question: What is the amount and scope of a particular discount?
  - id: putCommerceCatalogAdminDiscountsByDiscountId
    intent: Update a discount's amount and scope
    question: How do I change the amount of an existing discount?
  - id: getCommerceCatalogAdminDiscountsByDiscountIdContent
    intent: Get a discount's localized name
    question: What is the localized name of a discount in a given language?
  - id: putCommerceCatalogAdminDiscountsByDiscountIdContent
    intent: Rename a discount in a language
    question: How do I rename a discount without changing its amount?
  - id: getCommerceCatalogAdminDiscountsByDiscountIdTags
    intent: List a discount's tags
    question: Which tags are attached to a discount?
  - id: getCommerceCatalogAdminDiscountsByDiscountIdTarget
    intent: Get a discount's eligible products or shipping
    question: Which products or shipping methods are eligible for a discount?
  phrasing_ops: 25
  slug: kibo-commerce-discounts-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DiscountSettings API from Kibo Commerce — 1 operation(s) for discountsettings.
  name: Kibo Commerce Discount Settings API
  phrasing_intents:
  - id: getCommerceCatalogAdminDiscountsettingsByCatalogId
    intent: Get a catalog's discount settings
    question: What discount settings are configured for a catalog?
  - id: putCommerceCatalogAdminDiscountsettingsByCatalogId
    intent: Update a catalog's discount settings
    question: How do I stop discounts from applying to handling fees?
  phrasing_ops: 2
  slug: kibo-commerce-discountsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DisruptionEvents API from Kibo Commerce — 3 operation(s) for disruptionevents.
  name: Kibo Commerce Disruption Events API
  phrasing_intents:
  - id: getCommerceFulfillmentRebalancerDisruptionsReservations
    intent: List inventory reservation disruptions
    question: Which inventory reservations were disrupted by a rebalancing run?
  - id: getCommerceFulfillmentRebalancerRunsByRunIdEvents
    intent: List events for a rebalancing run
    question: What events happened during a particular rebalancing run?
  - id: getCommerceFulfillmentRebalancerDisruptionsShipments
    intent: List shipment disruptions
    question: Which shipments were disrupted by a rebalancing run?
  phrasing_ops: 3
  slug: kibo-commerce-disruptionevents-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DocumentList API from Kibo Commerce — 2 operation(s) for documentlist.
  name: Kibo Commerce Document List API
  phrasing_intents:
  - id: deleteContentDocumentlistsByDocumentListName
    intent: Delete a document list
    question: How do I delete a document list?
  - id: getContentDocumentlistsByDocumentListName
    intent: Get a document list
    question: How do I read the settings of one document list?
  - id: putContentDocumentlistsByDocumentListName
    intent: Update a document list
    question: How do I change the document types a document list supports?
  - id: getContentDocumentlists
    intent: List document lists
    question: Which document lists exist in my catalog?
  - id: postContentDocumentlists
    intent: Create a document list
    question: How do I create a document list for a catalog?
  phrasing_ops: 5
  slug: kibo-commerce-documentlist-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DocumentListType API from Kibo Commerce — 2 operation(s) for documentlisttype.
  name: Kibo Commerce Document List Type API
  phrasing_intents:
  - id: getContentDocumentlistTypesByDocumentListTypeFQN
    intent: Get a document list type
    question: What documents can be stored in a given document list type?
  - id: putContentDocumentlistTypesByDocumentListTypeFQN
    intent: Update a document list type
    question: How do I change the default documents in a document list type?
  - id: getContentDocumentlistTypes
    intent: List document list types
    question: Which document list types exist in my tenant?
  - id: postContentDocumentlistTypes
    intent: Create a document list type
    question: How do I create a new type of document list?
  phrasing_ops: 4
  slug: kibo-commerce-documentlisttype-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DocumentPropertyType API from Kibo Commerce — 2 operation(s) for documentpropertytype.
  name: Kibo Commerce Document Property Type API
  phrasing_intents:
  - id: deleteContentPropertytypesByPropertyTypeName
    intent: Delete a document property type
    question: How do I remove a custom property type?
  - id: getContentPropertytypesByPropertyTypeName
    intent: Get a content property type
    question: What fields does a content property type have?
  - id: putContentPropertytypesByPropertyTypeName
    intent: Update a document property type
    question: Can I change the data type of an existing property type?
  - id: getContentPropertytypes
    intent: List document property types
    question: Which property types are defined in my content?
  - id: postContentPropertytypes
    intent: Create a document property type
    question: How do I add a new property type to content?
  phrasing_ops: 5
  slug: kibo-commerce-documentpropertytype-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DocumentPublishing API from Kibo Commerce — 2 operation(s) for documentpublishing.
  name: Kibo Commerce Document Publishing API
  phrasing_intents:
  - id: getContentDocumentpublishingDraft
    intent: List document draft summaries
    question: Which documents have drafts waiting to be published?
  - id: postContentDocumentpublishingDraft
    intent: Delete document drafts
    question: How do I remove a document's draft version?
  - id: putContentDocumentpublishingActive
    intent: Publish document drafts
    question: How do I publish the final version of a document?
  phrasing_ops: 3
  slug: kibo-commerce-documentpublishing-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DocumentPublishSet API from Kibo Commerce — 3 operation(s) for documentpublishset.
  name: Kibo Commerce Document Publish Set API
  phrasing_intents:
  - id: postContentPublishsetsByCode
    intent: Add documents to a publish set
    question: How do I add a batch of documents to a publish set by id?
  - id: getContentPublishsets
    intent: List content publish sets
    question: Which content publish sets exist and how many drafts are in each?
  - id: getContentPublishsetsByCodeItems
    intent: List items in a publish set
    question: What documents are in a given publish set?
  - id: putContentPublishsetsByCodeItems
    intent: Add documents to a content publish set
    question: How do I add documents by ID to a content publish set?
  phrasing_ops: 4
  slug: kibo-commerce-documentpublishset-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Documents API from Kibo Commerce — 9 operation(s) for documents.
  name: Kibo Commerce Documents API
  phrasing_intents:
  - id: putContentDocumentlistsByDocumentListNameDocumentsCopy
    intent: Copy documents between document lists
    question: How do I copy documents from one document list to another?
  - id: deleteContentDocumentlistsByDocumentListNameDocumentsByDocumentId
    intent: Delete a document
    question: How do I delete a single document?
  - id: getContentDocumentlistsByDocumentListNameDocumentsByDocumentId
    intent: Get a document by id
    question: How do I fetch a single document by its id?
  - id: patchContentDocumentlistsByDocumentListNameDocumentsByDocumentId
    intent: Patch a document's properties
    question: Can I partially update a document's properties without resending the whole thing?
  - id: putContentDocumentlistsByDocumentListNameDocumentsByDocumentId
    intent: Update a document
    question: How do I change a document's name or properties?
  - id: getContentDocumentlistsByDocumentListNameDocumentTreeByDocumentName
    intent: Get a content document by path
    question: How do I retrieve a document from a ContentCollection folder?
  - id: deleteContentDocumentlistsByDocumentListNameDocumentsByDocumentIdContent
    intent: Delete a document's content
    question: How do I clear the file content of a document?
  - id: getContentDocumentlistsByDocumentListNameDocumentsByDocumentIdContent
    intent: Get a document's content
    question: How do I download the file content of a document?
  phrasing_ops: 20
  slug: kibo-commerce-documents-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The DropShip API from Kibo Commerce — 3 operation(s) for dropship.
  name: Kibo Commerce Drop Ship API
  phrasing_intents:
  - id: getCommerceDropshipInvoiceByShipmentNumber
    intent: Generate an EDI 810 invoice for a shipment
    question: How do I get the EDI 810 invoice for a dropship shipment?
  - id: getCommerceDropshipPurchaseorderByShipmentNumber
    intent: Generate an EDI 850 purchase order for a shipment
    question: How do I generate a purchase order for a dropship shipment?
  - id: getCommerceDropshipTranslateByShipmentNumber
    intent: Translate a shipment into vendor mappings
    question: How do I map a shipment's SKUs to vendor SKUs and get contracted pricing?
  phrasing_ops: 3
  slug: kibo-commerce-dropship-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Entities API from Kibo Commerce — 4 operation(s) for entities.
  name: Kibo Commerce Entities API
  phrasing_intents:
  - id: getPlatformEntitylistsByEntityListFullNameEntities
    intent: List entities in an entity list
    question: How do I pull all the entities from an entity list?
  - id: postPlatformEntitylistsByEntityListFullNameEntities
    intent: Add an entity to an entity list
    question: How do I add a new entity to an entity list?
  - id: deletePlatformEntitylistsByEntityListFullNameEntitiesById
    intent: Delete an entity from an entity list
    question: How do I remove an entity from an entity list?
  - id: getPlatformEntitylistsByEntityListFullNameEntitiesById
    intent: Get an entity from an entity list
    question: How do I fetch one entity by its id from an entity list?
  - id: putPlatformEntitylistsByEntityListFullNameEntitiesById
    intent: Update an entity in an entity list
    question: How do I change an existing entity in an entity list?
  - id: getPlatformEntitylistsByEntityListFullNameViewsByViewNameEntities
    intent: List entities in a view of an entity list
    question: How do I list the entities shown in a view of an entity list?
  - id: getPlatformEntitylistsByEntityListFullNameViewsByViewNameEntitiesByEntityId
    intent: Get an entity from a view of an entity list
    question: How do I fetch one entity from a view of an entity list?
  phrasing_ops: 7
  slug: kibo-commerce-entities-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The EntityContainers API from Kibo Commerce — 4 operation(s) for entitycontainers.
  name: Kibo Commerce Entity Containers API
  phrasing_intents:
  - id: getPlatformEntitylistsByEntityListFullNameViewsByViewNameEntityContainersByEntityId
    intent: Get one entity container in a list view
    question: How do I read a single entity container from a ListView?
  - id: getPlatformEntitylistsByEntityListFullNameEntityContainersById
    intent: Get an entity container from an entity list
    question: How do I fetch a single entity container from an entity list by ID?
  - id: getPlatformEntitylistsByEntityListFullNameEntityContainers
    intent: List entity containers in an entity list
    question: How do I list all entity containers in an entity list?
  - id: getPlatformEntitylistsByEntityListFullNameViewsByViewNameEntityContainers
    intent: List entity containers in a list view
    question: How do I list entity containers for a specific ListView?
  phrasing_ops: 4
  slug: kibo-commerce-entitycontainers-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The EntityLists API from Kibo Commerce — 2 operation(s) for entitylists.
  name: Kibo Commerce Entity Lists API
  phrasing_intents:
  - id: deletePlatformEntitylistsByEntityListFullName
    intent: Delete an entity list
    question: Does deleting an entity list also remove all its entities?
  - id: getPlatformEntitylistsByEntityListFullName
    intent: Get an entity list definition
    question: What are the settings of a named entity list?
  - id: putPlatformEntitylistsByEntityListFullName
    intent: Update an entity list
    question: Can I change the views or usages of an existing entity list?
  - id: getPlatformEntitylists
    intent: List entity lists
    question: Which entity lists exist for my tenant?
  - id: postPlatformEntitylists
    intent: Create an entity list
    question: How do I create a new entity list for my tenant?
  phrasing_ops: 5
  slug: kibo-commerce-entitylists-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Event API from Kibo Commerce — 2 operation(s) for event.
  name: Kibo Commerce Event API
  phrasing_intents:
  - id: getEventPullByEventId
    intent: Get one event
    question: Can I fetch a single event by its ID?
  - id: getEventPull
    intent: List events
    question: How do I list events that match a filter?
  phrasing_ops: 2
  slug: kibo-commerce-event-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The EventSubscription API from Kibo Commerce — 4 operation(s) for eventsubscription.
  name: Kibo Commerce Event Subscription API
  phrasing_intents:
  - id: getEventPushSubscriptionsBySubscriptionIdDeliveryattempts
    intent: List delivery attempts for one subscription
    question: How do I see which webhook deliveries failed for a single subscription?
  - id: getEventPushSubscriptionsDeliveryattempts
    intent: List delivery attempts across all subscriptions
    question: Which webhook deliveries failed across all subscriptions?
  - id: getEventPushSubscriptionsBySubscriptionIdDeliveryattemptsByProcessId
    intent: Get one delivery attempt
    question: What happened when a specific delivery attempt for a subscription failed?
  - id: getEventPushSubscriptions
    intent: List event push subscriptions
    question: Which event push subscriptions are configured for my store?
  phrasing_ops: 4
  slug: kibo-commerce-eventsubscription-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Export API from Kibo Commerce — 2 operation(s) for export.
  name: Kibo Commerce Export API
  phrasing_intents:
  - id: deletePlatformDataExportById
    intent: Delete an export job
    question: How do I cancel and remove an export job?
  - id: getPlatformDataExportById
    intent: Get an export job
    question: How do I check the status of a data export job?
  - id: getPlatformDataExport
    intent: List export jobs
    question: Which data export jobs have been run?
  - id: postPlatformDataExport
    intent: Create a data export job
    question: How do I export customer or product data to a file?
  phrasing_ops: 4
  slug: kibo-commerce-export-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ExportInventory API from Kibo Commerce — 10 operation(s) for exportinventory.
  name: Kibo Commerce Export Inventory API
  phrasing_intents:
  - id: postCommerceInventoryV1ExportCreate
    intent: Create an inventory export configuration
    question: How do I set up a new inventory export to FTP or S3?
  - id: postCommerceInventoryV1ExportFtpCreate
    intent: Add FTP settings to an export configuration
    question: How do I add a new FTP endpoint to an existing inventory export?
  - id: postCommerceInventoryV1ExportS3Create
    intent: Add S3 settings to an export configuration
    question: How do I export inventory to a new S3 bucket?
  - id: deleteCommerceInventoryV1ExportByExportSettingsName
    intent: Delete an export configuration
    question: How do I remove an entire inventory export configuration?
  - id: deleteCommerceInventoryV1ExportFtpByExportSettingsNameByExportSettingsFTPName
    intent: Delete FTP settings from an export configuration
    question: How do I remove just the FTP settings from an export configuration?
  - id: deleteCommerceInventoryV1ExportS3ByExportSettingsNameByExportSettingsS3Name
    intent: Delete S3 settings from an export configuration
    question: How do I remove just the S3 settings from an export configuration?
  - id: getCommerceInventoryV1Export
    intent: Get an inventory export configuration
    question: What FTP and S3 endpoints are configured for an inventory export?
  - id: postCommerceInventoryV1Export
    intent: Run an inventory export job
    question: How do I kick off an inventory export to FTP or S3?
  phrasing_ops: 11
  slug: kibo-commerce-exportinventory-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Facets API from Kibo Commerce — 5 operation(s) for facets.
  name: Kibo Commerce Facets API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminFacetsByFacetId
    intent: Delete a facet definition
    question: How do I remove a facet definition from the store?
  - id: getCommerceCatalogAdminFacetsByFacetId
    intent: Get a facet definition
    question: What type and ranges does a particular facet have?
  - id: putCommerceCatalogAdminFacetsByFacetId
    intent: Update a facet definition
    question: How do I change the ranges on an existing facet?
  - id: getCommerceCatalogAdminFacetsCategory
    intent: List facets for a category
    question: Which facets are configured for a category?
  - id: getCommerceCatalogAdminFacetsCategoryByCategoryId
    intent: List facets for a category (legacy)
    question: What does the older facet list call return for a category?
  - id: getCommerceCatalogAdminFacets
    intent: List all facet definitions
    question: What facet definitions exist in the catalog?
  - id: postCommerceCatalogAdminFacets
    intent: Add a facet to a category
    question: How do I add a new facet to a category?
  - id: postCommerceCatalogAdminFacetsSetEdit
    intent: Update the facet set for a category
    question: How do I change which facets are configured for a category?
  phrasing_ops: 8
  slug: kibo-commerce-facets-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The FieldTypeDefinition API from Kibo Commerce — 1 operation(s) for fieldtypedefinition.
  name: Kibo Commerce Field Type Definition API
  phrasing_intents:
  - id: getCommerceCatalogAdminSearchSchemaFieldTypesByLanguage
    intent: List search field types for a language
    question: Which field types are available for search schema in a given language?
  phrasing_ops: 1
  slug: kibo-commerce-fieldtypedefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The FilebasedPackage API from Kibo Commerce — 1 operation(s) for filebasedpackage.
  name: Kibo Commerce Filebased Package API
  phrasing_intents:
  - id: getPlatformAppdevFilebasedpackagePackagesByApplicationKey
    intent: Download an application package file
    question: How do I download the file of an app package I uploaded?
  phrasing_ops: 1
  slug: kibo-commerce-filebasedpackage-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Files API from Kibo Commerce — 4 operation(s) for files.
  name: Kibo Commerce Files API
  phrasing_intents:
  - id: getPlatformDataFilesByIdContent
    intent: Download a data file
    question: How do I download an export or import file by ID?
  - id: getPlatformDataFilesById
    intent: Get a file's details
    question: What is the name and size of a file?
  - id: postPlatformDataFilesByIdGeneratelink
    intent: Generate a public link to a file
    question: How do I share a file with someone who doesn't have a Kibo account?
  - id: postPlatformDataFiles
    intent: Upload a file
    question: How do I upload a file to Kibo Commerce?
  phrasing_ops: 4
  slug: kibo-commerce-files-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Fulfillment API from Kibo Commerce — 3 operation(s) for fulfillment.
  name: Kibo Commerce Fulfillment API
  phrasing_intents:
  - id: getCommerceFulfillmentFeatures
    intent: Get fulfillment features
    question: What fulfillment features does my store have?
  - id: getCommerceFulfillmentSettings
    intent: Get public fulfillment settings
    question: What public fulfillment settings are configured?
  - id: getCommerceFulfillmentTenantAttributes
    intent: Get fulfillment tenant attributes
    question: What attributes are set on my fulfillment tenant?
  phrasing_ops: 3
  slug: kibo-commerce-fulfillment-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The FulfillmentSettings API from Kibo Commerce — 1 operation(s) for fulfillmentsettings.
  name: Kibo Commerce Fulfillment Settings API
  phrasing_intents:
  - id: getCommerceSettingsFulfillmentFulfillmentsettings
    intent: Get the site's fulfillment settings
    question: What fulfillment settings are configured on my site right now?
  - id: postCommerceSettingsFulfillmentFulfillmentsettings
    intent: Set site-wide fulfillment settings
    question: How do I set default back order days across the store?
  - id: putCommerceSettingsFulfillmentFulfillmentsettings
    intent: Update the site's fulfillment settings
    question: How do I change the default backorder days on my site?
  phrasing_ops: 3
  slug: kibo-commerce-fulfillmentsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The FutureShipment API from Kibo Commerce — 4 operation(s) for futureshipment.
  name: Kibo Commerce Future Shipment API
  phrasing_intents:
  - id: postCommerceShipmentsByShipmentNumberFutureItems
    intent: Create a future shipment for future items
    question: How do I add items to a shipment that ships later?
  - id: postCommerceShipmentsByShipmentNumberFutureAllocatableItems
    intent: Create future shipments for allocatable items
    question: Can I create future shipments for items that are still allocatable?
  - id: putCommerceShipmentsByShipmentNumberFutureToReady
    intent: Move a future shipment to Ready
    question: How do I move a future shipment into Ready status?
  - id: putCommerceShipmentsByShipmentNumberFutureUpdateDate
    intent: Change a future shipment's expected date
    question: How do I change when a future shipment ships?
  phrasing_ops: 4
  slug: kibo-commerce-futureshipment-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The FutureShipmentRebalancingRules API from Kibo Commerce — 3 operation(s) for futureshipmentrebalancingrules.
  name: Kibo Commerce Future Shipment Rebalancing Rules API
  phrasing_intents:
  - id: deleteCommerceRulesFutureshipmentrebalancingByCode
    intent: Delete a future shipment rebalancing rule
    question: How do I remove a future shipment rebalancing rule?
  - id: getCommerceRulesFutureshipmentrebalancingByCode
    intent: Get a future shipment rebalancing rule
    question: How do I see the customer and product rules behind a future shipment rebalancing rule?
  - id: putCommerceRulesFutureshipmentrebalancingByCode
    intent: Update a future shipment rebalancing rule
    question: Can I change the customer rules on a future shipment rebalancing rule?
  - id: getCommerceRulesFutureshipmentrebalancing
    intent: List future shipment rebalancing rules
    question: Which future shipment rebalancing rules are currently enabled?
  - id: postCommerceRulesFutureshipmentrebalancing
    intent: Create a future shipment rebalancing rule
    question: How do I create a new future shipment rebalancing rule?
  - id: putCommerceRulesFutureshipmentrebalancingByCodeRank
    intent: Change a rebalancing rule's rank
    question: How do I move a future shipment rebalancing rule up or down in priority?
  phrasing_ops: 6
  slug: kibo-commerce-futureshipmentrebalancingrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The GeneralSettings API from Kibo Commerce — 3 operation(s) for generalsettings.
  name: Kibo Commerce General Settings API
  phrasing_intents:
  - id: deleteCommerceSettingsGeneralCustomroutes
    intent: Delete custom route settings
    question: How do I remove the custom route settings entirely?
  - id: getCommerceSettingsGeneralCustomroutes
    intent: Get custom route settings
    question: What SEO-friendly custom routes are configured for my site?
  - id: postCommerceSettingsGeneralCustomroutes
    intent: Create custom route settings
    question: How do I add a new custom route mapping for a product page?
  - id: putCommerceSettingsGeneralCustomroutes
    intent: Update custom route settings
    question: How do I change the custom route mappings or validators?
  - id: getCommerceSettingsGeneral
    intent: Get the site's general settings
    question: What theme is my store on, and is address validation enabled?
  - id: putCommerceSettingsGeneral
    intent: Update general site settings
    question: How do I change the site theme, sender email or Google Analytics?
  - id: getCommerceSettingsGeneralTaxableterritories
    intent: List the site's taxable territories
    question: Which countries or regions are taxable on my site?
  - id: postCommerceSettingsGeneralTaxableterritories
    intent: Add a taxable territory
    question: How do I make a new country taxable on my site?
  phrasing_ops: 9
  slug: kibo-commerce-generalsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The GiftReceipt API from Kibo Commerce — 2 operation(s) for giftreceipt.
  name: Kibo Commerce Gift Receipt API
  phrasing_intents:
  - id: putCommerceShipmentsByShipmentNumberItemGiftReceipt
    intent: Add a gift message to an item
    question: Can I add a gift message to a single item on a shipment?
  - id: putCommerceShipmentsByOrderIdShipmentGiftReceipt
    intent: Add a gift message to a shipment
    question: Can I add a gift message to an entire shipment?
  phrasing_ops: 2
  slug: kibo-commerce-giftreceipt-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The HeadlessApp API from Kibo Commerce — 8 operation(s) for headlessapp.
  name: Kibo Commerce Headless App API
  phrasing_intents:
  - id: deletePlatformAppdevHeadlessAppEnvByBranchNameByVariableName
    intent: Delete an environment variable from a branch
    question: How do I remove an environment variable from a branch of my hosted headless app?
  - id: deletePlatformAppdevHeadlessAppSecretsByBranchNameBySecretName
    intent: Delete a secret from a branch
    question: How do I delete a secret stored on a branch of my hosted headless app?
  - id: getPlatformAppdevHeadlessAppBuildsByBranchName
    intent: List builds of a branch
    question: What builds have run on a branch of my hosted headless app?
  - id: getPlatformAppdevHeadlessAppBuildsByBranchNameLogsByJobId
    intent: Get build logs for a job
    question: How do I read the logs from a specific build of my hosted headless app?
  - id: getPlatformAppdevHeadlessAppEnvByBranchName
    intent: List environment variables on a branch
    question: Which environment variables are set on a branch of my hosted headless app?
  - id: putPlatformAppdevHeadlessAppEnvByBranchName
    intent: Set an environment variable on a branch
    question: How do I set a plaintext environment variable on a branch of my hosted headless app?
  - id: getPlatformAppdevHeadlessAppLogsRuntime
    intent: Get runtime logs of a hosted headless app
    question: How do I fetch the runtime logs of my hosted headless app?
  - id: getPlatformAppdevHeadlessAppSecretsByBranchName
    intent: List secrets on a branch
    question: Which secrets are stored on a branch of my hosted headless app?
  phrasing_ops: 10
  slug: kibo-commerce-headlessapp-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The History API from Kibo Commerce — 5 operation(s) for history.
  name: Kibo Commerce History API
  phrasing_intents:
  - id: getHistoryByRightHistoryIdByLeftHistoryIdDownload
    intent: Download a ZIP of two history records
    question: How do I download the changes between two audit history records as a ZIP?
  - id: getHistoryByHistoryIdDownload
    intent: Download one history record as JSON
    question: How do I download a single audit history record as a JSON file?
  - id: getHistory
    intent: List audit history records
    question: What changes have been made to my store over time?
  - id: getHistoryByHistoryId
    intent: Get one history record
    question: What does a single audit history record contain?
  - id: getHistoryByHistoryIdDiff
    intent: Get the diff of a history record
    question: What changed in a history record compared with the previous version?
  phrasing_ops: 5
  slug: kibo-commerce-history-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Import API from Kibo Commerce — 2 operation(s) for import.
  name: Kibo Commerce Import API
  phrasing_intents:
  - id: deletePlatformDataImportById
    intent: Delete an import job
    question: How do I cancel an import job that hasn't started?
  - id: getPlatformDataImportById
    intent: Get an import job
    question: How do I check the status of one import job?
  - id: getPlatformDataImport
    intent: List import jobs
    question: Which import jobs have run on my store?
  - id: postPlatformDataImport
    intent: Create an import job
    question: How do I start a new product import?
  phrasing_ops: 4
  slug: kibo-commerce-import-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InStockNotificationSubscription API from Kibo Commerce — 2 operation(s) for instocknotificationsubscription.
  name: Kibo Commerce In Stock Notification Subscription API
  phrasing_intents:
  - id: deleteCommerceInstocknotificationsById
    intent: Delete an in stock notification subscription
    question: How do I stop a customer from getting notified when a product comes back in stock?
  - id: getCommerceInstocknotificationsById
    intent: Get a back-in-stock notification subscription
    question: How do I look up a customer's back-in-stock notification subscription?
  - id: getCommerceInstocknotifications
    intent: List in stock notification subscriptions
    question: Which customers are subscribed to back-in-stock notifications?
  - id: postCommerceInstocknotifications
    intent: Subscribe a customer to back-in-stock notifications
    question: How do I notify a customer when a product comes back in stock?
  phrasing_ops: 4
  slug: kibo-commerce-instocknotificationsubscription-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Inventory API from Kibo Commerce — 2 operation(s) for inventory.
  name: Kibo Commerce Inventory API
  phrasing_intents:
  - id: postCommerceInventoryV5InventoryAggregate
    intent: Aggregate inventory across locations
    question: How do I get total inventory across all locations for a set of items?
  - id: postCommerceInventoryV5Inventory
    intent: Get inventory at a location
    question: How much stock is available at one store location?
  phrasing_ops: 2
  slug: kibo-commerce-inventory-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryAllocation API from Kibo Commerce — 5 operation(s) for inventoryallocation.
  name: Kibo Commerce Inventory Allocation API
  phrasing_intents:
  - id: putCommerceShipmentsByShipmentNumberItemsByLineIdUpdateInventoryAllocation
    intent: Update an item's inventory allocation on a shipment
    question: How do I change the allocated quantity of one line item on a shipment?
  - id: postCommerceInventoryV5InventoryAllocate
    intent: Allocate inventory for an order
    question: How do I reserve inventory for an order before it ships?
  - id: postCommerceInventoryV5InventoryDeallocate
    intent: Release allocated inventory
    question: How do I clear inventory that is stuck in allocated status?
  - id: postCommerceInventoryV5InventoryFulfill
    intent: Fulfill allocated inventory
    question: How do I mark allocated inventory as fulfilled?
  - id: postCommerceInventoryV5InventoryTransitionCart
    intent: Convert a cart's allocation to an order allocation
    question: How do I turn a cart's reserved inventory into a normal order allocation?
  phrasing_ops: 5
  slug: kibo-commerce-inventoryallocation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryBin API from Kibo Commerce — 7 operation(s) for inventorybin.
  name: Kibo Commerce Inventory Bin API
  phrasing_intents:
  - id: getCommerceInventoryV1BinBinStatuses
    intent: List bin statuses
    question: What bin statuses can I set on a bin?
  - id: getCommerceInventoryV1BinBinTypes
    intent: List bin types
    question: What bin types exist for organizing bins?
  - id: getCommerceInventoryV1Bin
    intent: List bins in a location
    question: Which bins are in a given location?
  - id: postCommerceInventoryV1Bin
    intent: Create a bin
    question: How do I create a new bin in a location?
  - id: postCommerceInventoryV1BinLoadInventory
    intent: Load inventory into bins
    question: How do I load stock into several bins at once?
  - id: postCommerceInventoryV1BinSearchInventory
    intent: Search bins for a product
    question: Which bins hold a particular product?
  - id: postCommerceInventoryV1BinByBinId
    intent: Update one bin
    question: How do I change a single bin's type or status?
  - id: postCommerceInventoryV1BinUpdateBins
    intent: Update many bins at once
    question: Can I update several bins in one request?
  phrasing_ops: 8
  slug: kibo-commerce-inventorybin-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryBlockAssignment API from Kibo Commerce — 1 operation(s) for inventoryblockassignment.
  name: Kibo Commerce Inventory Block Assignment API
  phrasing_intents:
  - id: postCommerceInventoryV5InventoryBlockAssignment
    intent: Block inventory for location items
    question: How do I block inventory for an item at a location?
  phrasing_ops: 1
  slug: kibo-commerce-inventoryblockassignment-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryFetchFileConfig API from Kibo Commerce — 3 operation(s) for inventoryfetchfileconfig.
  name: Kibo Commerce Inventory Fetch File Config API
  phrasing_intents:
  - id: deleteCommerceInventoryV1ConfigFetchfileByFetchFileConfigID
    intent: Delete an inventory fetch file config
    question: How do I remove an FTP or SFTP fetch file configuration?
  - id: getCommerceInventoryV1ConfigFetchfile
    intent: List inventory fetch file configs
    question: Which FTP and SFTP fetch file configurations exist for my tenant?
  - id: postCommerceInventoryV1ConfigFetchfile
    intent: Save an inventory fetch file config
    question: How do I configure a daily FTP sync of inventory files?
  - id: getCommerceInventoryV1ConfigFetchfileTestConnectionByFetchFileConfigID
    intent: Test a fetch file configuration connection
    question: Can I test a file fetch config before using it?
  phrasing_ops: 4
  slug: kibo-commerce-inventoryfetchfileconfig-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryFutureDate API from Kibo Commerce — 1 operation(s) for inventoryfuturedate.
  name: Kibo Commerce Inventory Future Date API
  phrasing_intents:
  - id: putAdjustFutureDateByFutureInventoryID
    intent: Change when future inventory is allocated
    question: Can I move up the future date a future inventory allocation is booked for?
  phrasing_ops: 1
  slug: kibo-commerce-inventoryfuturedate-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryJob API from Kibo Commerce — 4 operation(s) for inventoryjob.
  name: Kibo Commerce Inventory Job API
  phrasing_intents:
  - id: deleteCommerceInventoryV1DeleteOldInventoryAllSiloByMonths
    intent: Delete inventory older than a number of months
    question: How do I purge inventory records older than a set number of months across all silos?
  - id: deleteCommerceInventoryV1DeleteOldInventoryByMonths
    intent: Delete old records from the inventory table
    question: How do I clean out inventory records older than a certain number of months?
  - id: getCommerceInventoryV1QueueByJobID
    intent: Check an inventory job's status
    question: Has my bulk inventory upload or deletion job finished?
  - id: getCommerceInventoryV1Queue
    intent: List inventory jobs
    question: Which inventory jobs are currently running?
  phrasing_ops: 4
  slug: kibo-commerce-inventoryjob-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryLocation API from Kibo Commerce — 3 operation(s) for inventorylocation.
  name: Kibo Commerce Inventory Location API
  phrasing_intents:
  - id: getCommerceInventoryV1LocationByLocationCode
    intent: Get an inventory location by code
    question: How do I look up a warehouse location by its code?
  - id: getCommerceInventoryV1LocationByLocationGroupCode
    intent: Get an inventory location group
    question: How do I look up a location group by its code?
  - id: getCommerceInventoryV1Location
    intent: List inventory locations
    question: Which warehouse locations are set up in Kibo Commerce?
  - id: postCommerceInventoryV1Location
    intent: Create an inventory location
    question: How do I add a new warehouse location?
  phrasing_ops: 4
  slug: kibo-commerce-inventorylocation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryLocationGroup API from Kibo Commerce — 1 operation(s) for inventorylocationgroup.
  name: Kibo Commerce Inventory Location Group API
  phrasing_intents:
  - id: getCommerceInventoryV1LocationGroup
    intent: List inventory location groups
    question: Which location groups are set up for inventory?
  phrasing_ops: 1
  slug: kibo-commerce-inventorylocationgroup-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryOrderItem API from Kibo Commerce — 1 operation(s) for inventoryorderitem.
  name: Kibo Commerce Inventory Order Item API
  phrasing_intents:
  - id: postCommerceInventoryV5InventoryGetOrderItemInformation
    intent: Get inventory information for order items
    question: What stock levels and details are held for the items on a particular order?
  phrasing_ops: 1
  slug: kibo-commerce-inventoryorderitem-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventorySettings API from Kibo Commerce — 1 operation(s) for inventorysettings.
  name: Kibo Commerce Inventory Settings API
  phrasing_intents:
  - id: getCommerceSettingsInventoryInventorySettings
    intent: Get the site's inventory settings
    question: What inventory export job settings are configured for my site?
  - id: postCommerceSettingsInventoryInventorySettings
    intent: Create inventory settings for the site
    question: How do I set up inventory export job settings for the first time?
  - id: putCommerceSettingsInventoryInventorySettings
    intent: Update the site's inventory settings
    question: How do I change the inventory export job settings?
  phrasing_ops: 3
  slug: kibo-commerce-inventorysettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventorySilo API from Kibo Commerce — 1 operation(s) for inventorysilo.
  name: Kibo Commerce Inventory Silo API
  phrasing_intents:
  - id: postCommerceInventoryV1SiloSiloConfig
    intent: Update the inventory silo configuration
    question: How do I change the number of batch workers for the inventory silo?
  phrasing_ops: 1
  slug: kibo-commerce-inventorysilo-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryTag API from Kibo Commerce — 2 operation(s) for inventorytag.
  name: Kibo Commerce Inventory Tag API
  phrasing_intents:
  - id: postCommerceInventoryV1TagCategoryByTagCategoryNameTag
    intent: Create a tag in an inventory category
    question: How do I add a new tag to an inventory tag category?
  - id: deleteCommerceInventoryV1TagCategoryByTagCategoryNameTagByTagValue
    intent: Delete an inventory tag
    question: How do I remove a tag from an inventory category?
  - id: getCommerceInventoryV1TagCategoryByTagCategoryNameTagByTagValue
    intent: Get an inventory tag
    question: What percentage is a given tag set to in an inventory category?
  - id: putCommerceInventoryV1TagCategoryByTagCategoryNameTagByTagValue
    intent: Update an inventory tag
    question: How do I change the percentage a tag gets in inventory?
  phrasing_ops: 4
  slug: kibo-commerce-inventorytag-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The InventoryTagCategory API from Kibo Commerce — 2 operation(s) for inventorytagcategory.
  name: Kibo Commerce Inventory Tag Category API
  phrasing_intents:
  - id: getCommerceInventoryV1TagCategoryByTagCategoryName
    intent: Get one tag category
    question: What tags belong to a specific tag category?
  - id: deleteCommerceInventoryV1TagCategoryByTagCategoryName
    intent: Delete a tag category
    question: Can I delete a tag category I no longer use?
  - id: putCommerceInventoryV1TagCategoryByTagCategoryName
    intent: Update a tag category
    question: How do I rename a tag category?
  - id: getCommerceInventoryV1TagCategory
    intent: List all tag categories
    question: Which tag categories exist in my store?
  phrasing_ops: 4
  slug: kibo-commerce-inventorytagcategory-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Job API from Kibo Commerce — 1 operation(s) for job.
  name: Kibo Commerce Job API
  phrasing_intents:
  - id: postCommerceJobsB2bOrderRelease
    intent: Trigger a B2B order release job
    question: How do I release a B2B order on demand?
  phrasing_ops: 1
  slug: kibo-commerce-job-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Location API from Kibo Commerce — 8 operation(s) for location.
  name: Kibo Commerce Location API
  phrasing_intents:
  - id: getCommerceStorefrontLocationUsageTypesCSLocation
    intent: Get the curbside pickup location
    question: Where is the curbside pickup location for my site?
  - id: getCommerceStorefrontLocationUsageTypesDLLocation
    intent: Get the delivery location
    question: What is the default delivery location for my site?
  - id: getCommerceStorefrontLocationUsageTypesDLLocations
    intent: List delivery locations
    question: Which delivery locations are set up for my site?
  - id: getCommerceStorefrontLocationUsageTypesDSLocation
    intent: Get the direct ship location
    question: Where is the direct ship location for my site?
  - id: getCommerceStorefrontLocationUsageTypesSPLocationsByLocationCode
    intent: Get an in-store pickup location
    question: What are the details of a specific in-store pickup location?
  - id: getCommerceStorefrontLocationUsageTypesSPLocations
    intent: List in-store pickup locations
    question: Which stores offer in-store pickup?
  - id: getCommerceStorefrontLocationsByLocationCode
    intent: Get a location by code
    question: How do I look up a location by its code?
  - id: getCommerceStorefrontLocationUsageTypesByLocationUsageTypeLocations
    intent: List locations by usage type
    question: Which locations are set up for a given usage type?
  phrasing_ops: 8
  slug: kibo-commerce-location-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The LocationAdmin API from Kibo Commerce — 7 operation(s) for locationadmin.
  name: Kibo Commerce Location Admin API
  phrasing_intents:
  - id: postCommerceAdminLocationsByLocationCodeCutofftime
    intent: Get a location's cut-off time
    question: What time does a location close for orders?
  - id: postCommerceAdminLocationsByLocationCodeAttributes
    intent: Add an attribute to a location
    question: How do I attach a custom attribute to a store location?
  - id: getCommerceAdminLocationsCutoffoverrides
    intent: List cut-off time overrides
    question: Which stores have cut-off time overrides?
  - id: postCommerceAdminLocationsCutoffoverrides
    intent: Create a cut-off time override
    question: How do I make a store close earlier on a holiday?
  - id: deleteCommerceAdminLocationsCutoffoverridesByOverrideId
    intent: Delete a cut-off override
    question: How do I remove a store's holiday cut-off override?
  - id: getCommerceAdminLocationsCutoffoverridesByOverrideId
    intent: Get one cut-off override
    question: What start and end times does a specific cut-off override have?
  - id: getCommerceAdminLocationsByLocationCode
    intent: Get a location
    question: What are the details of one store location?
  - id: patchCommerceAdminLocationsByLocationCode
    intent: Partially update a location
    question: Can I change just a location's phone number without resending everything?
  phrasing_ops: 14
  slug: kibo-commerce-locationadmin-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The LocationAttributeDefinitions API from Kibo Commerce — 3 operation(s) for locationattributedefinitions.
  name: Kibo Commerce Location Attribute Definitions API
  phrasing_intents:
  - id: getCommerceAdminLocationsAttributedefinitionAttributesByAttributeFQN
    intent: Get a location attribute by FQN
    question: How do I look up a location attribute definition by its fully qualified name?
  - id: putCommerceAdminLocationsAttributedefinitionAttributesByAttributeFQN
    intent: Update a location attribute
    question: How do I change the display group or value type of an existing location attribute?
  - id: getCommerceAdminLocationsAttributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List a location attribute's vocabulary values
    question: What values are defined for a location attribute's vocabulary?
  - id: getCommerceAdminLocationsAttributedefinitionAttributes
    intent: List location attributes
    question: Which location attributes are defined in my store?
  - id: postCommerceAdminLocationsAttributedefinitionAttributes
    intent: Create a location attribute
    question: How do I add a new attribute to locations, like a store type or region?
  phrasing_ops: 5
  slug: kibo-commerce-locationattributedefinitions-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The LocationGroup API from Kibo Commerce — 3 operation(s) for locationgroup.
  name: Kibo Commerce Location Group API
  phrasing_intents:
  - id: deleteCommerceAdminLocationGroupsByLocationGroupCodeLocationCodes
    intent: Remove location codes from a location group
    question: How do I take a store location out of a location group?
  - id: postCommerceAdminLocationGroupsByLocationGroupCodeLocationCodes
    intent: Add location codes to a location group
    question: How do I add several store locations to a location group?
  - id: deleteCommerceAdminLocationGroupsByLocationGroupCode
    intent: Delete a location group
    question: How do I delete a location group?
  - id: getCommerceAdminLocationGroupsByLocationGroupCode
    intent: Get a location group
    question: What location codes belong to a particular location group?
  - id: patchCommerceAdminLocationGroupsByLocationGroupCode
    intent: Update a location group with JSON Patch
    question: How do I rename a location group using a JSON patch?
  - id: putCommerceAdminLocationGroupsByLocationGroupCode
    intent: Replace a location group
    question: How do I overwrite a location group's name and site IDs?
  - id: getCommerceAdminLocationGroups
    intent: List location groups
    question: Which location groups exist in my store?
  - id: postCommerceAdminLocationGroups
    intent: Create a location group
    question: How do I create a new location group?
  phrasing_ops: 8
  slug: kibo-commerce-locationgroup-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The LocationGroupConfiguration API from Kibo Commerce — 2 operation(s) for locationgroupconfiguration.
  name: Kibo Commerce Location Group Configuration API
  phrasing_intents:
  - id: getCommerceAdminLocationGroupConfigurationLocationByLocationCode
    intent: Get a location group's configuration by location code
    question: What does a specific location's group configuration allow, like returns and carriers?
  - id: getCommerceAdminLocationGroupConfigurationByLocationGroupCode
    intent: Get a location group's configuration by group code
    question: How do I look up the configuration values for a location group using its group code?
  - id: putCommerceAdminLocationGroupConfigurationByLocationGroupCode
    intent: Set a location group's configuration
    question: How do I set the default carrier and return settings for a location group?
  phrasing_ops: 3
  slug: kibo-commerce-locationgroupconfiguration-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The LocationInventoryAttributeDefinition API from Kibo Commerce — 3 operation(s) for locationinventoryattributedefinition.
  name: Kibo Commerce Location Inventory Attribute Definition API
  phrasing_intents:
  - id: getCommerceAdminLocationsInventoryAttributedefinitionAttributesByAttributeFQN
    intent: Get a location inventory attribute
    question: How do I read one attribute definition used in location inventory?
  - id: putCommerceAdminLocationsInventoryAttributedefinitionAttributesByAttributeFQN
    intent: Update a location inventory attribute
    question: How do I change the display group or value type of a location inventory attribute?
  - id: getCommerceAdminLocationsInventoryAttributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List a location inventory attribute's values
    question: What values can I pick for a location inventory attribute?
  - id: getCommerceAdminLocationsInventoryAttributedefinitionAttributes
    intent: List location inventory attributes
    question: Which attributes are defined for location inventory?
  - id: postCommerceAdminLocationsInventoryAttributedefinitionAttributes
    intent: Create a location inventory attribute
    question: How do I add a new attribute to location inventory?
  phrasing_ops: 5
  slug: kibo-commerce-locationinventoryattributedefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The LocationSettings API from Kibo Commerce — 2 operation(s) for locationsettings.
  name: Kibo Commerce Location Settings API
  phrasing_intents:
  - id: getCommerceSettingsLocationUsagesByCode
    intent: Get a location usage
    question: Which location codes are assigned to a given location usage?
  - id: putCommerceSettingsLocationUsagesByCode
    intent: Update a location usage
    question: How do I change the location codes assigned to a location usage?
  - id: getCommerceSettingsLocationUsages
    intent: List location usages
    question: What location usages are configured for my site?
  phrasing_ops: 3
  slug: kibo-commerce-locationsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The LocationType API from Kibo Commerce — 3 operation(s) for locationtype.
  name: Kibo Commerce Location Type API
  phrasing_intents:
  - id: deleteCommerceAdminLocationtypesByLocationTypeCode
    intent: Delete a location type
    question: How do I delete a location type?
  - id: getCommerceAdminLocationtypesByLocationTypeCode
    intent: Get a location type
    question: What is the code and name of a location type?
  - id: putCommerceAdminLocationtypesByLocationTypeCode
    intent: Update a location type
    question: How do I rename a location type?
  - id: getCommerceAdminLocationtypes
    intent: List location types
    question: What location types are defined in the store?
  - id: postCommerceAdminLocationtypes
    intent: Create a location type
    question: How do I add a new location type?
  - id: getCommerceAdminLocationtypesWithpagination
    intent: List location types with pagination
    question: Can I page through location types?
  phrasing_ops: 6
  slug: kibo-commerce-locationtype-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Manifest API from Kibo Commerce — 3 operation(s) for manifest.
  name: Kibo Commerce Manifest API
  phrasing_intents:
  - id: getCommerceFulfillmentShippingManifestsEligibleShipments
    intent: List shipments eligible for a manifest
    question: Which shipments at a fulfillment location are eligible to go on a shipping manifest?
  - id: getCommerceFulfillmentShippingManifestsByManifestId
    intent: Get a shipping manifest
    question: How do I view the details of one shipping manifest?
  - id: getCommerceFulfillmentShippingManifests
    intent: List shipping manifests
    question: What shipping manifests have been created for a fulfillment location?
  - id: postCommerceFulfillmentShippingManifests
    intent: Create a shipping manifest
    question: How do I create a shipping manifest for a carrier?
  phrasing_ops: 4
  slug: kibo-commerce-manifest-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The MasterCatalogPublishSettings API from Kibo Commerce — 2 operation(s) for mastercatalogpublishsettings.
  name: Kibo Commerce Master Catalog Publish Settings API
  phrasing_intents:
  - id: getCommerceCatalogAdminMastercatalogsByMasterCatalogId
    intent: Get a master catalog
    question: How do I retrieve a master catalog by its ID?
  - id: putCommerceCatalogAdminMastercatalogsByMasterCatalogId
    intent: Change a master catalog's publishing mode
    question: How do I switch a master catalog's product publishing mode?
  - id: getCommerceCatalogAdminMastercatalogs
    intent: List master catalogs
    question: Which master catalogs exist in my catalog admin?
  phrasing_ops: 3
  slug: kibo-commerce-mastercatalogpublishsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ModifyInventory API from Kibo Commerce — 8 operation(s) for modifyinventory.
  name: Kibo Commerce Modify Inventory API
  phrasing_intents:
  - id: postCommerceInventoryV5InventoryAdjust
    intent: Adjust inventory at a location
    question: How do I increase or decrease stock at one location by a set number?
  - id: postCommerceInventoryV5InventoryDeleteFutureInventory
    intent: Delete future inventory
    question: How do I remove inventory that hasn't arrived yet?
  - id: postCommerceInventoryV5InventoryDelete
    intent: Delete inventory for a product
    question: How do I remove all stock of a product at a location?
  - id: postCommerceInventoryV5InventoryDeleteItems
    intent: Delete inventory for many products
    question: How do I bulk remove stock for a list of products?
  - id: postCommerceInventoryV5InventoryRedistribute
    intent: Redistribute inventory across tags
    question: How do I move inventory between inventory tags?
  - id: postCommerceInventoryV5InventoryRefresh
    intent: Set inventory at a location
    question: How do I set the exact stock count for a location?
  - id: postCommerceInventoryV5InventorySmartAdjust
    intent: Adjust inventory with smart routing
    question: How does inventory adjustment smart adjust split large batches between sync and async?
  - id: postCommerceInventoryV5InventorySmartRefresh
    intent: Refresh inventory with smart routing
    question: Can inventory refreshes be routed to sync or async depending on size?
  phrasing_ops: 8
  slug: kibo-commerce-modifyinventory-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Order API from Kibo Commerce — 91 operation(s) for order.
  name: Kibo Commerce Order API
  phrasing_intents:
  - id: putCommerceOrdersByOrderIdUpsertalternatecontact
    intent: Add or update an alternate contact on an order
    question: How do I add a secondary contact email to an order?
  - id: deleteCommerceOrdersByOrderIdAdjustment
    intent: Remove a general price adjustment from an order
    question: How do I remove an adjustment I added to an order?
  - id: putCommerceOrdersByOrderIdAdjustment
    intent: Apply a general price adjustment to an order
    question: How do I add a discount or fee to an order?
  - id: deleteCommerceOrdersByOrderIdCouponsByCouponCode
    intent: Remove a coupon from an order
    question: How do I remove a coupon I applied to an order?
  - id: putCommerceOrdersByOrderIdCouponsByCouponCode
    intent: Apply a coupon to an order
    question: How do I apply a discount coupon to an order?
  - id: deleteCommerceOrdersByOrderIdAdjustmentHandling
    intent: Remove a handling fee adjustment from an order
    question: How do I remove a handling fee I added to an order?
  - id: putCommerceOrdersByOrderIdAdjustmentHandling
    intent: Apply a handling fee adjustment to an order
    question: How do I add a handling fee to an order?
  - id: postCommerceOrdersByOrderIdPackages
    intent: Apply a package to an order
    question: How do I add a physical package to an order?
  phrasing_ops: 127
  slug: kibo-commerce-order-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The OrderAttributeDefinitions API from Kibo Commerce — 3 operation(s) for orderattributedefinitions.
  name: Kibo Commerce Order Attribute Definitions API
  phrasing_intents:
  - id: getCommerceOrdersAttributedefinitionAttributesByAttributeFQN
    intent: Get an order attribute definition
    question: How do I look up one order attribute definition by its FQN?
  - id: putCommerceOrdersAttributedefinitionAttributesByAttributeFQN
    intent: Update an order attribute definition
    question: How do I change the display group or value type of an order attribute definition?
  - id: getCommerceOrdersAttributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List an order attribute's vocabulary values
    question: What values are allowed for an order attribute?
  - id: getCommerceOrdersAttributedefinitionAttributes
    intent: List order attribute definitions
    question: Which order attribute definitions exist in my store?
  - id: postCommerceOrdersAttributedefinitionAttributes
    intent: Create an order attribute definition
    question: How do I add a custom attribute to orders?
  phrasing_ops: 5
  slug: kibo-commerce-orderattributedefinitions-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The OrderLineAttributeDefinition API from Kibo Commerce — 3 operation(s) for orderlineattributedefinition.
  name: Kibo Commerce Order Line Attribute Definition API
  phrasing_intents:
  - id: getCommerceOrdersLineitemsAttributedefinitionAttributesByAttributeFQN
    intent: Get an order line attribute definition by FQN
    question: Can I look up an order line attribute definition by its fully qualified name?
  - id: putCommerceOrdersLineitemsAttributedefinitionAttributesByAttributeFQN
    intent: Update an order line attribute definition
    question: How do I change the display group or value type of an existing order attribute definition?
  - id: getCommerceOrdersLineitemsAttributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List values of an order attribute definition
    question: What values can be picked for an order line attribute definition?
  - id: getCommerceOrdersLineitemsAttributedefinitionAttributes
    intent: List order line attribute definitions
    question: Which order line attribute definitions exist in my store?
  - id: postCommerceOrdersLineitemsAttributedefinitionAttributes
    intent: Create an order line attribute definition
    question: How do I add a new custom attribute to order line items?
  phrasing_ops: 5
  slug: kibo-commerce-orderlineattributedefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: New UI API - Manage custom data lists for filtering
  name: Kibo Commerce Order Routing Custom Data List API
  phrasing_intents:
  - id: getCommerceOrdersOrderroutingApiV1FilterDataListsByListIdDownload
    intent: Export a custom data list as CSV
    question: Can I download a custom data list as a CSV file?
  - id: deleteCommerceOrdersOrderroutingApiV1FilterDataListsByListId
    intent: Delete a custom data list
    question: Can I remove a custom data list I no longer use?
  - id: getCommerceOrdersOrderroutingApiV1FilterDataListsByListId
    intent: Get a custom data list
    question: What data types and entries does a custom data list contain?
  - id: putCommerceOrdersOrderroutingApiV1FilterDataListsByListId
    intent: Update a custom data list
    question: Can I change the entries in an existing custom data list?
  - id: getCommerceOrdersOrderroutingApiV1FilterDataLists
    intent: List custom data lists
    question: Which custom data lists exist for order routing?
  - id: postCommerceOrdersOrderroutingApiV1FilterDataLists
    intent: Create a custom data list from a file
    question: How do I load a list of values into order routing?
  phrasing_ops: 6
  slug: kibo-commerce-orderroutingcustomdatalist-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: Classic UI API - Manage custom data lists
  name: Kibo Commerce Order Routing Data List API
  phrasing_intents:
  - id: postCommerceOrdersOrderroutingApiV1DataList
    intent: Create a custom order routing data list
    question: How do I create a custom data list for order routing?
  - id: deleteCommerceOrdersOrderroutingApiV1DataListByDataListID
    intent: Delete a custom order routing data list
    question: How do I delete a custom data list?
  - id: getCommerceOrdersOrderroutingApiV1DataListByDataListID
    intent: Get a custom order routing data list
    question: What entries are in a custom order routing data list?
  - id: putCommerceOrdersOrderroutingApiV1DataListByDataListID
    intent: Update a custom order routing data list
    question: How do I change the entries in an existing data list?
  phrasing_ops: 4
  slug: kibo-commerce-orderroutingdatalist-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: New UI API - Estimated delivery date routing
  name: Kibo Commerce Order Routing EDD API
  phrasing_intents:
  - id: postCommerceOrdersOrderroutingApiV1RoutingEddSuggestion
    intent: Suggest Estimated Delivery Dates for items
    question: Can I get an estimated delivery date suggestion for a batch of items?
  phrasing_ops: 1
  slug: kibo-commerce-orderroutingedd-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: Classic UI API - Configure routing filters
  name: Kibo Commerce Order Routing Filter API
  phrasing_intents:
  - id: deleteCommerceOrdersOrderroutingApiV1FilterDeleteByFilterID
    intent: Delete an order routing filter
    question: How do I delete an order routing filter?
  - id: getCommerceOrdersOrderroutingApiV1FilterByFilterID
    intent: Get an order routing filter
    question: What does a specific order routing filter contain?
  - id: postCommerceOrdersOrderroutingApiV1FilterCriteriaSet
    intent: Save a criteria set order routing filter
    question: How do I save a filter that routes orders by criteria sets?
  - id: postCommerceOrdersOrderroutingApiV1FilterCustomDataListFilter
    intent: Save a custom data list order routing filter
    question: How do I route orders by a custom data list?
  - id: postCommerceOrdersOrderroutingApiV1FilterCustomDataValueFilter
    intent: Save a custom data value filtering rule
    question: How do I create a filter that matches an order's custom data value?
  - id: getCommerceOrdersOrderroutingApiV1FilterTestcriteria
    intent: Test a filter against sample orders
    question: Can I test a filter against sample orders before saving it?
  - id: getCommerceOrdersOrderroutingApiV1FilterTestset
    intent: Test a set filter
    question: Can I test a set filter against my orders before saving it?
  phrasing_ops: 7
  slug: kibo-commerce-orderroutingfilter-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: New UI API - Filter data for routing scenarios
  name: Kibo Commerce Order Routing Filter Data API
  phrasing_intents:
  - id: getCommerceOrdersOrderroutingApiV1RoutingFilterAttributes
    intent: List order routing filter attributes
    question: What filter attributes can I use in order routing rules?
  - id: getCommerceOrdersOrderroutingApiV1RoutingScenariosByScenarioIdFilterLogicalGroups
    intent: List filter logical groups in a routing scenario
    question: What logical groups exist in an order routing scenario?
  - id: getCommerceOrdersOrderroutingApiV1RoutingFilterOperators
    intent: List filter operators for an attribute type
    question: Which comparison operators can I use for a given attribute type?
  - id: getCommerceOrdersOrderroutingApiV1RoutingFilterTypes
    intent: List filter types
    question: What filter types are available for order routing?
  - id: getCommerceOrdersOrderroutingApiV1RoutingScenariosByScenarioIdFilters
    intent: List filters in a routing scenario
    question: What filters are defined in an order routing scenario?
  phrasing_ops: 5
  slug: kibo-commerce-orderroutingfilterdata-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: Classic UI API - Manage routing groups
  name: Kibo Commerce Order Routing Group API
  phrasing_intents:
  - id: deleteCommerceOrdersOrderroutingApiV1GroupDeleteByGroupID
    intent: Delete an order routing group
    question: How do I delete an order routing group?
  - id: getCommerceOrdersOrderroutingApiV1GroupByGroupID
    intent: Get an order routing group
    question: What filters and rank does a routing group have?
  - id: postCommerceOrdersOrderroutingApiV1Group
    intent: Create an order routing group
    question: How do I route orders to a set of locations?
  - id: postCommerceOrdersOrderroutingApiV1GroupByGroupIDSetFilters
    intent: Set a routing group's filters
    question: How do I change which orders a routing group picks up by setting filters?
  - id: postCommerceOrdersOrderroutingApiV1GroupByGroupIDSetSorts
    intent: Set a routing group's sort order
    question: How do I control the order in which orders are picked from a routing group?
  - id: getCommerceOrdersOrderroutingApiV1GroupTest
    intent: Test a routing group
    question: Can I test a routing group against sample orders?
  phrasing_ops: 6
  slug: kibo-commerce-orderroutinggroup-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: Classic UI API - Location information
  name: Kibo Commerce Order Routing Location API
  phrasing_intents:
  - id: getCommerceOrdersOrderroutingApiV1LocationByLocationCode
    intent: Get a location by its code
    question: How do I look up a single store location by its location code?
  - id: getCommerceOrdersOrderroutingApiV1Location
    intent: List store locations for routing
    question: Which store locations can I route orders to?
  phrasing_ops: 2
  slug: kibo-commerce-orderroutinglocation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: New UI API - Manage routing scenarios
  name: Kibo Commerce Order Routing Scenario API
  phrasing_intents:
  - id: getCommerceOrdersOrderroutingApiV1StrategiesByStrategyIDScenariosExportCsv
    intent: Export an order routing scenario list to CSV
    question: Can I export the order routing scenarios for a given strategy as a CSV file?
  - id: deleteCommerceOrdersOrderroutingApiV1StrategiesByStrategyIDScenariosByScenarioID
    intent: Delete an order routing scenario
    question: How do I remove a scenario from an order routing strategy?
  - id: getCommerceOrdersOrderroutingApiV1StrategiesByStrategyIDScenariosByScenarioID
    intent: Get an order routing scenario
    question: What filters and sorting does a specific order routing scenario use?
  - id: putCommerceOrdersOrderroutingApiV1StrategiesByStrategyIDScenariosByScenarioID
    intent: Update an order routing scenario
    question: How do I change the filters on an existing order routing scenario?
  - id: postCommerceOrdersOrderroutingApiV1StrategiesByStrategyIDScenariosImportCsv
    intent: Import order routing scenarios from CSV
    question: Can I bulk import several order routing scenarios from a CSV file?
  - id: postCommerceOrdersOrderroutingApiV1StrategiesByStrategyIDScenarios
    intent: Create an order routing scenario
    question: How do I add a new scenario to an order routing strategy?
  phrasing_ops: 6
  slug: kibo-commerce-orderroutingscenario-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: Classic UI API - Order Routing Settings configuration
  name: Kibo Commerce Order Routing Settings API
  phrasing_intents:
  - id: deleteCommerceOrdersOrderroutingApiV1SettingsFilterAttributesByAttributeName
    intent: Delete an order routing filter attribute
    question: How do I remove a filter attribute from order routing?
  - id: getCommerceOrdersOrderroutingApiV1SettingsFilterAttributesByAttributeName
    intent: Get one order routing filter attribute
    question: How do I look up a single order routing filter attribute by name?
  - id: getCommerceOrdersOrderroutingApiV1SettingsFilterAttributes
    intent: List order routing filter attributes
    question: Which filter attributes are configured for order routing?
  - id: putCommerceOrdersOrderroutingApiV1SettingsFilterAttributes
    intent: Save an order routing filter attribute
    question: How do I add a new filter attribute to order routing?
  - id: deleteCommerceOrdersOrderroutingApiV1Settings
    intent: Delete order routing settings
    question: How do I reset order routing settings for a site?
  - id: getCommerceOrdersOrderroutingApiV1Settings
    intent: Get order routing settings
    question: What order routing settings are configured for my site?
  - id: putCommerceOrdersOrderroutingApiV1Settings
    intent: Save order routing settings
    question: How do I change how orders are routed to locations?
  phrasing_ops: 7
  slug: kibo-commerce-orderroutingsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: New UI API - Manage routing strategies
  name: Kibo Commerce Order Routing Strategy API
  phrasing_intents:
  - id: getCommerceOrdersOrderroutingApiV1StrategiesCandidateSortStrategies
    intent: List candidate sort strategies
    question: Which candidate sort strategies are available for order routing?
  - id: getCommerceOrdersOrderroutingApiV1StrategiesFailOverActions
    intent: List failover actions for an order type
    question: What failover actions exist for a given order type?
  - id: getCommerceOrdersOrderroutingApiV1StrategiesOrderTypes
    intent: List order types for routing
    question: Which order types can I route orders by?
  - id: getCommerceOrdersOrderroutingApiV1StrategiesSortCriteria
    intent: List sort criteria for routing
    question: What sort criteria can I use when routing orders?
  - id: deleteCommerceOrdersOrderroutingApiV1StrategiesByStrategyID
    intent: Delete an order routing strategy
    question: How do I remove an order routing strategy?
  - id: getCommerceOrdersOrderroutingApiV1StrategiesByStrategyID
    intent: Get an order routing strategy
    question: How do I look up one order routing strategy by ID?
  - id: putCommerceOrdersOrderroutingApiV1StrategiesByStrategyID
    intent: Update an order routing strategy
    question: How do I change the sort strategy or order type of an existing routing strategy?
  - id: getCommerceOrdersOrderroutingApiV1Strategies
    intent: List order routing strategies
    question: Which order routing strategies are configured?
  phrasing_ops: 10
  slug: kibo-commerce-orderroutingstrategy-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: New UI API - Export and import strategies
  name: Kibo Commerce Order Routing Strategy Export API
  phrasing_intents:
  - id: getCommerceOrdersOrderroutingApiV1StrategiesByStrategyIdExport
    intent: Export an order routing strategy
    question: How do I download an order routing strategy as a file?
  - id: postCommerceOrdersOrderroutingApiV1StrategiesImport
    intent: Import an order routing strategy
    question: How do I import a new order routing strategy?
  phrasing_ops: 2
  slug: kibo-commerce-orderroutingstrategyexport-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Package API from Kibo Commerce — 8 operation(s) for package.
  name: Kibo Commerce Package API
  phrasing_intents:
  - id: postPlatformAppdevApppackagesByApplicationKeyCloneByPackageName
    intent: Clone an application package
    question: How do I copy an existing app package to a new one?
  - id: postPlatformAppdevApppackagesCreate
    intent: Save a new core package
    question: How do I save a new version of the application core with only a release package?
  - id: postPlatformAppdevApppackagesProject
    intent: Create a new application package
    question: How do I create a new application package for a project?
  - id: getPlatformAppdevApppackagesAppsByAppId
    intent: List child packages of an app
    question: Which packages belong to a given application?
  - id: getPlatformAppdevApppackagesCollection
    intent: List application packages
    question: What application packages are available in app development?
  - id: getPlatformAppdevApppackagesByApplicationKey
    intent: Get an application package
    question: How do I retrieve one app package by its application key?
  - id: putPlatformAppdevApppackagesByApplicationKey
    intent: Update an application package
    question: How do I update an existing app package?
  - id: getPlatformAppdevApppackagesByPackageIdBehaviors
    intent: List a package's behaviors
    question: What behaviors does a given package have?
  phrasing_ops: 10
  slug: kibo-commerce-package-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PackageConsolidation API from Kibo Commerce — 9 operation(s) for packageconsolidation.
  name: Kibo Commerce Package Consolidation API
  phrasing_intents:
  - id: putCommerceShipmentsByShipmentNumberConsolidatedPackagesByPackageConsolidationIdAddByPackageId
    intent: Add a package to a package consolidation
    question: How do I add a single package to an existing package consolidation?
  - id: putCommerceShipmentsByShipmentNumberConsolidatedPackagesTracking
    intent: Add tracking to all packages in a shipment
    question: How do I add tracking numbers for every package consolidated in a shipment?
  - id: putCommerceShipmentsByShipmentNumberConsolidatedPackagesByPackageConsolidationIdTracking
    intent: Add tracking to one consolidated package
    question: How do I add tracking to a single package that was consolidated into a shipment?
  - id: postCommerceShipmentsByShipmentNumberConsolidatedPackages
    intent: Create a package consolidation
    question: How do I create a package consolidation for a shipment?
  - id: deleteCommerceShipmentsByShipmentNumberConsolidatedPackagesByPackageConsolidationId
    intent: Delete a package consolidation
    question: How do I delete a package consolidation?
  - id: getCommerceShipmentsByShipmentNumberConsolidatedPackagesByPackageConsolidationId
    intent: Get a package consolidation
    question: What packages are in a particular package consolidation?
  - id: deleteCommerceShipmentsByShipmentNumberConsolidatedPackagesRemoveBulk
    intent: Remove all package consolidations from a shipment
    question: How do I clear every package consolidation off a shipment?
  - id: deleteCommerceShipmentsByShipmentNumberConsolidatedPackagesByPackageConsolidationIdRemove
    intent: Remove a shipment from a package consolidation
    question: How do I take a shipment out of a package consolidation?
  phrasing_ops: 10
  slug: kibo-commerce-packageconsolidation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PackingSuggestion API from Kibo Commerce — 4 operation(s) for packingsuggestion.
  name: Kibo Commerce Packing Suggestion API
  phrasing_intents:
  - id: postCommerceShipmentsCartonizationPackingSuggestions
    intent: Get carton packing suggestions
    question: Which boxes can I pack this cart of items into?
  - id: getCommerceShipmentsCartonizationRejectionReasons
    intent: List cartonization rejection reasons
    question: Why would a cartonization suggestion get rejected in Kibo?
  - id: postCommerceShipmentsByShipmentNumberCartonizationPackingSuggestions
    intent: Get packing suggestions for a shipment
    question: Can I get packing suggestions for one shipment?
  - id: postCommerceShipmentsByShipmentNumberCartonizationReject
    intent: Reject a packing suggestion
    question: How do I reject a packing suggestion on a shipment?
  phrasing_ops: 4
  slug: kibo-commerce-packingsuggestion-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PaymentInvoiceManagement API from Kibo Commerce — 1 operation(s) for paymentinvoicemanagement.
  name: Kibo Commerce Payment Invoice Management API
  phrasing_intents:
  - id: deleteCommerceShipmentsByShipmentNumberInvoice
    intent: Delete a shipment's payment invoice
    question: How do I remove the payment invoice from a shipment?
  - id: getCommerceShipmentsByShipmentNumberInvoice
    intent: Get a shipment's payment invoice
    question: What does the payment invoice look like for a shipment?
  - id: patchCommerceShipmentsByShipmentNumberInvoice
    intent: Partially update a shipment's payment invoice
    question: How do I change just the vendor on a shipment's invoice?
  - id: postCommerceShipmentsByShipmentNumberInvoice
    intent: Create a payment invoice for a shipment
    question: How do I create a payment invoice for a shipment?
  - id: putCommerceShipmentsByShipmentNumberInvoice
    intent: Replace a shipment's payment invoice
    question: How do I overwrite the full payment invoice on a shipment?
  phrasing_ops: 5
  slug: kibo-commerce-paymentinvoicemanagement-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PickWave API from Kibo Commerce — 10 operation(s) for pickwave.
  name: Kibo Commerce Pick Wave API
  phrasing_intents:
  - id: putCommercePickwavesByPickWaveNumberClosed
    intent: Close a pick wave
    question: How do I close a pick wave so picking stops?
  - id: postCommercePickwaves
    intent: Create a pick wave
    question: How do I group shipments into a new pick wave?
  - id: postCommercePickwavesRuleBased
    intent: Create a rule-based pick wave
    question: Can I create a pick wave from a rule instead of a list of shipments?
  - id: getCommercePickwavesOpenByFulfillmentLocationCode
    intent: List open pick waves at a location
    question: Which pick waves are still open at a fulfillment location?
  - id: getCommercePickwavesByPickWaveNumber
    intent: Get a pick wave
    question: What are the details of a specific pick wave?
  - id: getCommercePickwavesByPickWaveNumberPickWaveDetails
    intent: Get a pick wave's contents
    question: Which products and bins are in a pick wave?
  - id: getCommercePickwavesByPickWaveNumberShipments
    intent: List shipments in a pick wave
    question: Which shipments are included in a pick wave?
  - id: getCommercePickwavesEnabledByLocationCode
    intent: Check if pick wave is enabled at a location
    question: Is pick wave enabled at a fulfillment location?
  phrasing_ops: 10
  slug: kibo-commerce-pickwave-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PickWaveRuleEvaluate API from Kibo Commerce — 1 operation(s) for pickwaveruleevaluate.
  name: Kibo Commerce Pick Wave Rule Evaluate API
  phrasing_intents:
  - id: postCommerceRulesPickwaveEvaluate
    intent: Evaluate pick wave rules for products
    question: Can I check which pick wave rule applies to a batch of products?
  phrasing_ops: 1
  slug: kibo-commerce-pickwaveruleevaluate-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PickWaveRules API from Kibo Commerce — 2 operation(s) for pickwaverules.
  name: Kibo Commerce Pick Wave Rules API
  phrasing_intents:
  - id: deleteCommerceRulesPickwaveByCode
    intent: Delete a pick wave rule
    question: How do I delete a pick wave rule?
  - id: getCommerceRulesPickwaveByCode
    intent: Get a pick wave rule
    question: How do I look up the details of a pick wave rule by its code?
  - id: putCommerceRulesPickwaveByCode
    intent: Update a pick wave rule
    question: How do I change the start and end dates of a pick wave rule?
  - id: getCommerceRulesPickwave
    intent: List pick wave rules
    question: Which pick wave rules are currently active?
  - id: postCommerceRulesPickwave
    intent: Create a pick wave rule
    question: How do I create a new pick wave rule?
  phrasing_ops: 5
  slug: kibo-commerce-pickwaverules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PriceListEntries API from Kibo Commerce — 5 operation(s) for pricelistentries.
  name: Kibo Commerce Price List Entries API
  phrasing_intents:
  - id: postCommerceCatalogAdminPricelistsBulkaddentries
    intent: Bulk add price list entries
    question: How do I load many prices into a price list in one request?
  - id: postCommerceCatalogAdminPricelistsBulkdeleteentries
    intent: Bulk delete price list entries
    question: How do I remove many prices from a price list at once?
  - id: postCommerceCatalogAdminPricelistsBulkupdateentries
    intent: Bulk upsert price list entries
    question: How do I bulk update prices in a price list, adding missing entries?
  - id: getCommerceCatalogAdminPricelistsByPriceListCodeEntries
    intent: List price list entries
    question: What prices are set for a price list?
  - id: postCommerceCatalogAdminPricelistsByPriceListCodeEntries
    intent: Add one price list entry
    question: How do I add a single price for a product in a price list?
  - id: deleteCommerceCatalogAdminPricelistsByPriceListCodeEntriesByProductCodeByCurrencyCode
    intent: Delete one price list entry for a currency
    question: How do I remove a single price for a product in a price list for one currency?
  - id: getCommerceCatalogAdminPricelistsByPriceListCodeEntriesByProductCodeByCurrencyCode
    intent: Get one price list entry for a currency
    question: What price is set for a product in a price list for one currency?
  - id: putCommerceCatalogAdminPricelistsByPriceListCodeEntriesByProductCodeByCurrencyCode
    intent: Update one price list entry for a currency
    question: How do I change the price of a product in a price list for one currency?
  phrasing_ops: 8
  slug: kibo-commerce-pricelistentries-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductAttributes API from Kibo Commerce — 9 operation(s) for productattributes.
  name: Kibo Commerce Product Attributes API
  phrasing_intents:
  - id: getCommerceCatalogAdminAttributedefinitionAttributesTyperules
    intent: List attribute type rules
    question: What type rules govern how attributes can be used?
  - id: getCommerceCatalogAdminAttributedefinitionAttributesByAttributeFQNLocalizedContent
    intent: Get all localized content for an attribute
    question: How do I see every language version of an attribute's name and description?
  - id: postCommerceCatalogAdminAttributedefinitionAttributesByAttributeFQNLocalizedContent
    intent: Add a language version of an attribute
    question: How do I add a name and description for an attribute in a new language?
  - id: putCommerceCatalogAdminAttributedefinitionAttributesByAttributeFQNLocalizedContent
    intent: Replace all localized content of a product attribute
    question: How do I replace the localized names and descriptions of a product attribute in every language at once?
  - id: deleteCommerceCatalogAdminAttributedefinitionAttributesByAttributeFQNLocalizedContentByLocaleCode
    intent: Delete one language version of an attribute
    question: How do I remove the name and description of an attribute in one language?
  - id: getCommerceCatalogAdminAttributedefinitionAttributesByAttributeFQNLocalizedContentByLocaleCode
    intent: Get one language version of an attribute
    question: What is the name and description of an attribute in a single language?
  - id: putCommerceCatalogAdminAttributedefinitionAttributesByAttributeFQNLocalizedContentByLocaleCode
    intent: Update one language version of an attribute
    question: How do I change the name of an attribute in one language?
  - id: deleteCommerceCatalogAdminAttributedefinitionAttributesByAttributeFQN
    intent: Delete a product attribute
    question: How do I delete a product attribute I no longer use?
  phrasing_ops: 24
  slug: kibo-commerce-productattributes-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductExtras API from Kibo Commerce — 4 operation(s) for productextras.
  name: Kibo Commerce Product Extras API
  phrasing_intents:
  - id: getCommerceCatalogAdminProductsByProductCodeExtrasByAttributeFQNValuesByValueLocalizedDeltaPrice
    intent: Get a product extra value's delta price
    question: What is the localized delta price for a product extra value in the default currency?
  - id: postCommerceCatalogAdminProductsByProductCodeExtrasByAttributeFQNValuesByValueLocalizedDeltaPrice
    intent: Add a product extra value's delta price
    question: How do I add a price difference for a product extra value in a specific currency?
  - id: putCommerceCatalogAdminProductsByProductCodeExtrasByAttributeFQNValuesByValueLocalizedDeltaPrice
    intent: Update a product extra value's delta price
    question: How do I change the price difference a product extra value adds?
  - id: deleteCommerceCatalogAdminProductsByProductCodeExtrasByAttributeFQNValuesByValueLocalizedDeltaPriceByCurrencyCode
    intent: Delete a localized extra value price
    question: Can I remove the localized price of an extra value option?
  - id: getCommerceCatalogAdminProductsByProductCodeExtrasByAttributeFQNValuesByValueLocalizedDeltaPriceByCurrencyCode
    intent: Get a localized extra value price
    question: What is the localized price delta for an extra value in one currency?
  - id: putCommerceCatalogAdminProductsByProductCodeExtrasByAttributeFQNValuesByValueLocalizedDeltaPriceByCurrencyCode
    intent: Set a localized extra value price
    question: How do I change the localized price of an extra value option?
  - id: deleteCommerceCatalogAdminProductsByProductCodeExtrasByAttributeFQN
    intent: Delete a product extra
    question: How do I remove an extra from a product?
  - id: getCommerceCatalogAdminProductsByProductCodeExtrasByAttributeFQN
    intent: Get a product extra
    question: What is the configuration of a product extra, like its values?
  phrasing_ops: 11
  slug: kibo-commerce-productextras-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductOptions API from Kibo Commerce — 2 operation(s) for productoptions.
  name: Kibo Commerce Product Options API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminProductsByProductCodeOptionsByAttributeFQN
    intent: Delete an option from a product
    question: How do I remove an option from a product?
  - id: getCommerceCatalogAdminProductsByProductCodeOptionsByAttributeFQN
    intent: Get one option on a product
    question: How do I read a single option value for a product?
  - id: putCommerceCatalogAdminProductsByProductCodeOptionsByAttributeFQN
    intent: Update one option on a product
    question: How do I change the values of an existing product option?
  - id: getCommerceCatalogAdminProductsByProductCodeOptions
    intent: List a product's options
    question: What options does a product have?
  - id: postCommerceCatalogAdminProductsByProductCodeOptions
    intent: Add an option to a product
    question: How do I add a new option to a product?
  phrasing_ops: 5
  slug: kibo-commerce-productoptions-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductProperties API from Kibo Commerce — 4 operation(s) for productproperties.
  name: Kibo Commerce Product Properties API
  phrasing_intents:
  - id: getCommerceCatalogAdminProductsByProductCodeProperties
    intent: List a product's properties
    question: What properties are set on a product?
  - id: postCommerceCatalogAdminProductsByProductCodeProperties
    intent: Add a property to a product
    question: How do I add a new attribute value to a product?
  - id: deleteCommerceCatalogAdminProductsByProductCodePropertiesByAttributeFQN
    intent: Remove a property from a product
    question: How do I remove an attribute value from a product?
  - id: getCommerceCatalogAdminProductsByProductCodePropertiesByAttributeFQN
    intent: Get one property of a product
    question: What value does a product hold for one attribute?
  - id: putCommerceCatalogAdminProductsByProductCodePropertiesByAttributeFQN
    intent: Update a product's property
    question: How do I change the values a product holds for an attribute?
  - id: deleteCommerceCatalogAdminProductsByProductCodePropertiesByAttributeFQNValuesByValueLocalizedContentByLocaleCode
    intent: Remove a localized value of a property
    question: How do I delete a translation of a product attribute value?
  - id: getCommerceCatalogAdminProductsByProductCodePropertiesByAttributeFQNValuesByValueLocalizedContentByLocaleCode
    intent: Get one localized value of a property
    question: What does a product attribute value say in a given language?
  - id: putCommerceCatalogAdminProductsByProductCodePropertiesByAttributeFQNValuesByValueLocalizedContentByLocaleCode
    intent: Update one localized value of a property
    question: How do I change how a product attribute value is translated into another language?
  phrasing_ops: 11
  slug: kibo-commerce-productproperties-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductPublishing API from Kibo Commerce — 3 operation(s) for productpublishing.
  name: Kibo Commerce Product Publishing API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminPublishingPublishsetsByPublishSetCode
    intent: Delete a product publish set
    question: How do I remove a publish set and its product drafts?
  - id: getCommerceCatalogAdminPublishingPublishsetsByPublishSetCode
    intent: Get a product publish set
    question: What products are in a particular publish set?
  - id: getCommerceCatalogAdminPublishingPublishsets
    intent: List product publish sets
    question: Which publish sets exist and how many products are in each?
  - id: postCommerceCatalogAdminPublishingPublishsets
    intent: Assign products to a publish set
    question: How do I add specific products to a publish set?
  - id: postCommerceCatalogAdminPublishingPublishdrafts
    intent: Publish draft products
    question: How do I publish products that are still in draft?
  phrasing_ops: 5
  slug: kibo-commerce-productpublishing-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductQuickEdit API from Kibo Commerce — 4 operation(s) for productquickedit.
  name: Kibo Commerce Product Quick Edit API
  phrasing_intents:
  - id: postCommerceCatalogAdminQuickeditProductsProducttype
    intent: Apply product type updates
    question: How do I change the product type of several products at once?
  - id: postCommerceCatalogAdminQuickeditProductsProductincatalog
    intent: Quick edit products already in the catalog
    question: Can I update products that are already in the catalog through quick edit?
  - id: postCommerceCatalogAdminQuickeditProducts
    intent: Apply top-level product updates
    question: How do I update top-level product fields like name and SKU in one call?
  - id: postCommerceCatalogAdminQuickeditProductsProperties
    intent: Quick edit product properties
    question: Can I add or change product properties through quick edit?
  phrasing_ops: 4
  slug: kibo-commerce-productquickedit-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductRule API from Kibo Commerce — 1 operation(s) for productrule.
  name: Kibo Commerce Product Rule API
  phrasing_intents:
  - id: postCommerceRulesProductEvaluatePreview
    intent: Preview a product rule
    question: How do I test a product rule against my catalog before saving it?
  phrasing_ops: 1
  slug: kibo-commerce-productrule-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductRules API from Kibo Commerce — 4 operation(s) for productrules.
  name: Kibo Commerce Product Rules API
  phrasing_intents:
  - id: getCommerceRulesProductProductRuleFields
    intent: Get the fields available for product rules expressions
    question: Which fields can I use in a product rule expression?
  - id: deleteCommerceRulesProductByCode
    intent: Delete a product rule
    question: How do I delete a product rule I no longer need?
  - id: getCommerceRulesProductByCode
    intent: Get a product rule by code
    question: How do I look up one product rule by its code?
  - id: putCommerceRulesProductByCode
    intent: Update a product rule
    question: How do I change the expression of an existing product rule?
  - id: getCommerceRulesProduct
    intent: List product rules
    question: Which product rules are defined in my catalog?
  - id: postCommerceRulesProduct
    intent: Create a product rule
    question: How do I create a new product rule?
  - id: postCommerceRulesProductValidate
    intent: Validate a product rule expression
    question: Is my product rule expression syntactically valid?
  phrasing_ops: 7
  slug: kibo-commerce-productrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductRuleUsages API from Kibo Commerce — 1 operation(s) for productruleusages.
  name: Kibo Commerce Product Rule Usages API
  phrasing_intents:
  - id: getCommerceRulesProductByCodeUsages
    intent: List where a product rule is used
    question: Which product rules use a given product rule code?
  phrasing_ops: 1
  slug: kibo-commerce-productruleusages-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Products API from Kibo Commerce — 9 operation(s) for products.
  name: Kibo Commerce Products API
  phrasing_intents:
  - id: postCommerceCatalogAdminProductsByProductCodeChangeproducttype
    intent: Change a product's product type
    question: How do I change a product's type, for example from a simple product to a bundle?
  - id: deleteCommerceCatalogAdminProductsByProductCode
    intent: Delete a product
    question: How do I delete a product by its code?
  - id: getCommerceCatalogAdminProductsByProductCode
    intent: Get a product's details
    question: What are the price, inventory and options of a product?
  - id: putCommerceCatalogAdminProductsByProductCode
    intent: Update a product
    question: How do I change a product's price or inventory?
  - id: deleteCommerceCatalogAdminProductsByProductCodeProductInCatalogsByCatalogId
    intent: Remove a product from one catalog
    question: How do I take a product out of a single catalog?
  - id: getCommerceCatalogAdminProductsByProductCodeProductInCatalogsByCatalogId
    intent: Get a product's listing in one catalog
    question: Is a product active and priced in a particular catalog?
  - id: putCommerceCatalogAdminProductsByProductCodeProductInCatalogsByCatalogId
    intent: Update a product in one catalog
    question: How do I deactivate a product in a single catalog?
  - id: getCommerceCatalogAdminProducts
    intent: List products in the catalog
    question: Which products are in my catalog?
  phrasing_ops: 16
  slug: kibo-commerce-products-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductsV1 API from Kibo Commerce — 4 operation(s) for productsv1.
  name: Kibo Commerce Products V1 API
  phrasing_intents:
  - id: getCommerceCatalogAdminProductsV1ByProductCode
    intent: Get a product by SKU (legacy)
    question: How do I look up a product's details by its SKU using the legacy Products API?
  - id: putCommerceCatalogAdminProductsV1ByProductCode
    intent: Update a product by SKU (legacy)
    question: How do I change a product's price or description with the legacy Products API?
  - id: getCommerceCatalogAdminProductsV1ByProductCodeProductInCatalogsByCatalogId
    intent: Get a product's catalog listing
    question: How do I see which price a product has in a specific catalog?
  - id: putCommerceCatalogAdminProductsV1ByProductCodeProductInCatalogsByCatalogId
    intent: Update a product's catalog listing
    question: How do I deactivate a product in one catalog without touching the master catalog?
  - id: getCommerceCatalogAdminProductsV1
    intent: List products (legacy)
    question: How do I list all products in the catalog using the legacy Products API?
  - id: postCommerceCatalogAdminProductsV1
    intent: Create a product (legacy)
    question: How do I add a new product to the catalog with the legacy Products API?
  - id: getCommerceCatalogAdminProductsV1ByProductCodeProductInCatalogs
    intent: List where a product is in catalogs (legacy)
    question: How do I see which catalogs a product is active in, using the legacy Products API?
  - id: postCommerceCatalogAdminProductsV1ByProductCodeProductInCatalogs
    intent: Add an existing product to a catalog
    question: How do I put a product that already exists in the master catalog into a specific catalog?
  phrasing_ops: 9
  slug: kibo-commerce-productsv1-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductTypes API from Kibo Commerce — 11 operation(s) for producttypes.
  name: Kibo Commerce Product Types API
  phrasing_intents:
  - id: postCommerceCatalogAdminAttributedefinitionProducttypesByProductTypeIdVariations
    intent: Generate product variations for a product type
    question: How do I generate all the variations for a product type?
  - id: deleteCommerceCatalogAdminAttributedefinitionProducttypesByProductTypeId
    intent: Delete a product type
    question: How do I delete a product type?
  - id: getCommerceCatalogAdminAttributedefinitionProducttypesByProductTypeId
    intent: Get a product type
    question: What attributes and options does a product type have?
  - id: putCommerceCatalogAdminAttributedefinitionProducttypesByProductTypeId
    intent: Update a product type
    question: How do I rename a product type?
  - id: deleteCommerceCatalogAdminAttributedefinitionProducttypesByProductTypeIdExtrasByAttributeFQN
    intent: Delete a product type extra
    question: How do I remove an extra attribute from a product type?
  - id: getCommerceCatalogAdminAttributedefinitionProducttypesByProductTypeIdExtrasByAttributeFQN
    intent: Get a product type extra
    question: What is a specific extra attribute on a product type?
  - id: putCommerceCatalogAdminAttributedefinitionProducttypesByProductTypeIdExtrasByAttributeFQN
    intent: Update a product type extra
    question: How do I change the display order of an extra on a product type?
  - id: getCommerceCatalogAdminAttributedefinitionProducttypesByProductTypeIdExtras
    intent: List a product type's extras
    question: Which extra attributes are on a product type?
  phrasing_ops: 26
  slug: kibo-commerce-producttypes-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ProductVariations API from Kibo Commerce — 6 operation(s) for productvariations.
  name: Kibo Commerce Product Variations API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminProductsByProductCodeVariationsByVariationKey
    intent: Delete a product variation
    question: How do I remove a variation from a product?
  - id: getCommerceCatalogAdminProductsByProductCodeVariationsByVariationKey
    intent: Get one product variation
    question: How do I read a single variation of a product by its variation key?
  - id: putCommerceCatalogAdminProductsByProductCodeVariationsByVariationKey
    intent: Update one product variation
    question: How do I change the price of one product variation?
  - id: deleteCommerceCatalogAdminProductsByProductCodeVariationsByVariationKeyLocalizedDeltaPriceByCurrencyCode
    intent: Delete a variation's delta price in one currency
    question: How do I remove a variation's delta price for one currency?
  - id: getCommerceCatalogAdminProductsByProductCodeVariationsByVariationKeyLocalizedDeltaPriceByCurrencyCode
    intent: Get a variation's delta price in one currency
    question: What does a product variation cost extra in a specific currency?
  - id: putCommerceCatalogAdminProductsByProductCodeVariationsByVariationKeyLocalizedDeltaPriceByCurrencyCode
    intent: Update a variation's delta price in one currency
    question: How do I change how much a variation costs extra in one currency?
  - id: getCommerceCatalogAdminProductsByProductCodeVariationsByVariationKeyLocalizedDeltaPrice
    intent: Get a variation's delta prices across currencies
    question: What does a variation cost extra in every currency?
  - id: postCommerceCatalogAdminProductsByProductCodeVariationsByVariationKeyLocalizedDeltaPrice
    intent: Add a variation's localized delta price
    question: Can I charge a variation a different price in one store currency?
  phrasing_ops: 17
  slug: kibo-commerce-productvariations-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PublicApplication API from Kibo Commerce — 6 operation(s) for publicapplication.
  name: Kibo Commerce Public Application API
  phrasing_intents:
  - id: getPlatformDeveloperApplicationsByApplicationKeyPackagenames
    intent: List an app's package names
    question: Which package names belong to an application?
  - id: getPlatformDeveloperApplicationsVersionsByNsAndAppId
    intent: List an app's versions
    question: What versions exist for an application?
  - id: getPlatformDeveloperPackagesByApplicationKeyFilemetadataByFilepath
    intent: Get a package file's metadata
    question: What metadata is stored for a file in an app package?
  - id: getPlatformDeveloperPackagesByApplicationKeyMetadata
    intent: Get an app package's metadata
    question: What metadata is stored for an app package?
  - id: postPlatformDeveloperPackagesByApplicationKeyFilesRename
    intent: Rename a package file
    question: How do I rename a file inside an app package?
  - id: deletePlatformDeveloperPackagesByApplicationKeyFilesByFilepath
    intent: Delete a package file
    question: How do I remove a file from an app package?
  - id: postPlatformDeveloperPackagesByApplicationKeyFilesByFilepath
    intent: Replace a package file
    question: How do I upload a new version of a file in an app package?
  phrasing_ops: 7
  slug: kibo-commerce-publicapplication-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Publishing API from Kibo Commerce — 1 operation(s) for publishing.
  name: Kibo Commerce Publishing API
  phrasing_intents:
  - id: postCommerceCatalogAdminPublishingDiscarddrafts
    intent: Discard pending product draft changes
    question: How do I throw away the draft changes I made to products before publishing?
  phrasing_ops: 1
  slug: kibo-commerce-publishing-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The PurchaseLimitRules API from Kibo Commerce — 3 operation(s) for purchaselimitrules.
  name: Kibo Commerce Purchase Limit Rules API
  phrasing_intents:
  - id: deleteCommerceRulesPurchaselimitByCode
    intent: Delete a purchase limit rule
    question: How do I remove a purchase limit rule?
  - id: getCommerceRulesPurchaselimitByCode
    intent: Get a purchase limit rule
    question: How do I look up a purchase limit rule by its code?
  - id: putCommerceRulesPurchaselimitByCode
    intent: Update a purchase limit rule
    question: How do I change the maximum quantity on an existing purchase limit rule?
  - id: getCommerceRulesPurchaselimit
    intent: List purchase limit rules
    question: Which purchase limit rules are currently active?
  - id: postCommerceRulesPurchaselimit
    intent: Create a purchase limit rule
    question: How do I create a purchase limit rule that caps how much one customer can buy?
  - id: putCommerceRulesPurchaselimitByCodeRank
    intent: Change a purchase limit rule's rank
    question: How do I move a purchase limit rule up or down in priority?
  phrasing_ops: 6
  slug: kibo-commerce-purchaselimitrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Quote API from Kibo Commerce — 19 operation(s) for quote.
  name: Kibo Commerce Quote API
  phrasing_intents:
  - id: deleteCommerceQuotesByQuoteIdCouponsByCouponCode
    intent: Remove a coupon from a quote
    question: How do I take a coupon off a quote?
  - id: putCommerceQuotesByQuoteIdCouponsByCouponCode
    intent: Apply a coupon to a quote
    question: How do I give a customer a discount on a quote by applying a coupon code?
  - id: postCommerceQuotesByQuoteIdCopy
    intent: Copy a quote
    question: How do I duplicate an existing quote to start a new one?
  - id: postCommerceQuotesCreateByCartId
    intent: Create a quote from a cart
    question: How do I turn a shopper's cart into a quote?
  - id: getCommerceQuotesByQuoteIdComments
    intent: List comments on a quote
    question: What comments have been left on a quote?
  - id: postCommerceQuotesByQuoteIdComments
    intent: Add a comment to a quote
    question: How do I leave a comment on a quote?
  - id: getCommerceQuotesByQuoteIdShippingMethods
    intent: List shipping methods for a quote
    question: Which shipping methods are available for a quote?
  - id: deleteCommerceQuotesByQuoteId
    intent: Delete a quote
    question: How do I delete a quote?
  phrasing_ops: 26
  slug: kibo-commerce-quote-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The RateShopping API from Kibo Commerce — 1 operation(s) for rateshopping.
  name: Kibo Commerce Rate Shopping API
  phrasing_intents:
  - id: postCommerceRateShoppingRecommend
    intent: Get recommended shipping rates
    question: Which carriers recommend the cheapest shipping for my shipment?
  phrasing_ops: 1
  slug: kibo-commerce-rateshopping-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Rebalance API from Kibo Commerce — 1 operation(s) for rebalance.
  name: Kibo Commerce Rebalance API
  phrasing_intents:
  - id: postCommerceFulfillmentRebalancerRuns
    intent: Trigger a fulfillment rebalancing run
    question: How do I kick off a rebalancing run for fulfillment queues?
  phrasing_ops: 1
  slug: kibo-commerce-rebalance-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The RebalanceRead API from Kibo Commerce — 3 operation(s) for rebalanceread.
  name: Kibo Commerce Rebalance Read API
  phrasing_intents:
  - id: getCommerceFulfillmentRebalancerRunsCurrentShipments
    intent: List ranked shipments in a rebalance run
    question: Which shipments are ranked highest in the current rebalance run?
  - id: getCommerceFulfillmentRebalancerRunsCurrent
    intent: Get the current rebalance run
    question: What is the status of the rebalance run that is running right now?
  - id: getCommerceFulfillmentRebalancerRunsByJobIdShipments
    intent: List ranked shipments for a rebalance job
    question: What shipments were ranked in a specific rebalance job?
  phrasing_ops: 3
  slug: kibo-commerce-rebalanceread-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The RebalancerRunAudit API from Kibo Commerce — 17 operation(s) for rebalancerrunaudit.
  name: Kibo Commerce Rebalancer Run Audit API
  phrasing_intents:
  - id: getCommerceFulfillmentRebalancerAuditRunsByRunIdReservationsByReservationId
    intent: Get one rebalancing audit reservation
    question: What did the rebalancer decide about a single reservation in an audit run?
  - id: getCommerceFulfillmentRebalancerAuditRunsByRunIdReservationsByReservationIdSourcing
    intent: Get sourcing for a reservation
    question: Which sourcing rules apply to a reservation in a rebalancing run?
  - id: getCommerceFulfillmentRebalancerAuditRunsByRunId
    intent: Get a rebalancing audit run
    question: What were the results of one rebalancing audit run?
  - id: getCommerceFulfillmentRebalancerAuditRunsByRunIdShipmentsByShipmentNumber
    intent: Get a shipment from a rebalancing run
    question: What did the rebalancer do with one shipment in an audit run?
  - id: getCommerceFulfillmentRebalancerAuditRules
    intent: List rebalancing audit rules
    question: What rules does the rebalancing audit use?
  - id: getCommerceFulfillmentRebalancerAuditRunsByRunIdBackorderRules
    intent: List backorder rules for a run
    question: Which backorder rules apply to a rebalancing run?
  - id: getCommerceFulfillmentRebalancerAuditRunsByRunIdChanges
    intent: List changes in a rebalancing run
    question: What changes did the rebalancer make in an audit run?
  - id: getCommerceFulfillmentRebalancerAuditBackorderShipments
    intent: List current backorder shipments
    question: Which shipments are still backordered right now?
  phrasing_ops: 17
  slug: kibo-commerce-rebalancerrunaudit-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The RebalanceRuleEvaluation API from Kibo Commerce — 2 operation(s) for rebalanceruleevaluation.
  name: Kibo Commerce Rebalance Rule Evaluation API
  phrasing_intents:
  - id: postCommerceRebalanceEvaluateBackorder
    intent: Evaluate backorder rebalancing
    question: Can Kibo Commerce check whether backorders can be rebalanced across sites?
  - id: postCommerceRebalanceEvaluateFuture
    intent: Evaluate future rebalancing
    question: Can I forecast future inventory rebalancing before it happens?
  phrasing_ops: 2
  slug: kibo-commerce-rebalanceruleevaluation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Redaction API from Kibo Commerce — 3 operation(s) for redaction.
  name: Kibo Commerce Redaction API
  phrasing_intents:
  - id: postPlatformDataRedactionExecuteByReportId
    intent: Execute a redaction report
    question: How do I permanently erase a data subject's PII from the platform?
  - id: getPlatformDataRedactionReportByReportId
    intent: Get a redaction report
    question: What PII does a redaction report identify?
  - id: getPlatformDataRedactionReport
    intent: List redaction reports
    question: Which redaction reports are still drafts?
  - id: postPlatformDataRedactionReport
    intent: Generate a redaction report
    question: How do I scan the platform for a customer's PII?
  phrasing_ops: 4
  slug: kibo-commerce-redaction-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ReleaseRules API from Kibo Commerce — 5 operation(s) for releaserules.
  name: Kibo Commerce Release Rules API
  phrasing_intents:
  - id: getCommerceJobsReleaseRulesCallOffsByCallOffOrderIdRuns
    intent: List audit runs touching a call-off order
    question: Which release rule runs touched a given call-off order?
  - id: getCommerceJobsReleaseRulesRulesByRuleIdRecent
    intent: List recent runs of one release rule
    question: What has a particular release rule done recently?
  - id: getCommerceJobsReleaseRulesRuns
    intent: Summarize release rule runs
    question: Did my commerce release rules run successfully recently?
  - id: getCommerceJobsReleaseRulesRunsByRunId
    intent: List audit records from one run
    question: What did a single release rule run produce?
  - id: postCommerceJobsReleaseRulesRun
    intent: Trigger an on-demand release rule run
    question: How do I kick off the release rule engine on demand?
  phrasing_ops: 5
  slug: kibo-commerce-releaserules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Rendition API from Kibo Commerce — 2 operation(s) for rendition.
  name: Kibo Commerce Rendition API
  phrasing_intents:
  - id: getCommerceFulfillmentOrdersByOrderIdSummaryHtml
    intent: Render an order summary as HTML
    question: Can I get a printable HTML summary of an order?
  - id: getCommerceFulfillmentReturnsByReturnIdReceiptHtml
    intent: Render a return receipt as HTML
    question: Can I generate a return receipt as HTML for a customer?
  phrasing_ops: 2
  slug: kibo-commerce-rendition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Reservation API from Kibo Commerce — 13 operation(s) for reservation.
  name: Kibo Commerce Reservation API
  phrasing_intents:
  - id: putCommerceReservationByReservationIdActivate
    intent: Activate a reservation
    question: How do I activate a reservation so it can be converted to an order?
  - id: postCommerceReservationByReservationIdItems
    intent: Add an item to a reservation
    question: How do I add a product to a reservation?
  - id: putCommerceReservationByReservationIdClose
    intent: Close a reservation
    question: How do I close a reservation so it can't be converted to an order?
  - id: postCommerceReservationByReservationIdConverttoorderreservation
    intent: Convert a cart reservation to an order reservation
    question: How do I convert a reservation tied to a cart into an order reservation?
  - id: getCommerceReservationByReservationIdGetallocationstatus
    intent: Check allocation status of a reservation
    question: Are the items in my reservation still allocated?
  - id: deleteCommerceReservationByReservationId
    intent: Delete a reservation
    question: How do I delete a reservation?
  - id: getCommerceReservationByReservationId
    intent: Get a reservation
    question: What is the status of a specific reservation?
  - id: putCommerceReservationByReservationId
    intent: Update a reservation
    question: Can I change the expiration date of an existing reservation?
  phrasing_ops: 17
  slug: kibo-commerce-reservation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ReservationRules API from Kibo Commerce — 8 operation(s) for reservationrules.
  name: Kibo Commerce Reservation Rules API
  phrasing_intents:
  - id: deleteCommerceRulesReservationByCode
    intent: Delete a reservation rule
    question: How do I permanently remove a reservation rule?
  - id: getCommerceRulesReservationByCode
    intent: Get a reservation rule by code
    question: How do I look up a single reservation rule when I know its code?
  - id: putCommerceRulesReservationByCode
    intent: Update a reservation rule
    question: How do I change the time fence on an existing reservation rule?
  - id: getCommerceRulesReservation
    intent: List reservation rules
    question: Which reservation rules are configured in my catalog?
  - id: postCommerceRulesReservation
    intent: Create a reservation rule
    question: How do I create a new reservation rule?
  - id: putCommerceRulesReservationByCodeRank
    intent: Change a reservation rule's rank
    question: How do I change the priority rank of a reservation rule?
  - id: getCommerceJobsReservationRulesCallOffsByCallOffOrderIdRuns
    intent: List reservation rule runs touching an order
    question: Which reservation rule runs touched a particular call-off order?
  - id: getCommerceJobsReservationRulesRulesByRuleIdRecent
    intent: List recent runs of one reservation rule
    question: How has a specific reservation rule performed recently?
  phrasing_ops: 11
  slug: kibo-commerce-reservationrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ReservationStealForRules API from Kibo Commerce — 3 operation(s) for reservationstealforrules.
  name: Kibo Commerce Reservation Steal For Rules API
  phrasing_intents:
  - id: deleteCommerceRulesReservationstealforByCode
    intent: Delete a reservation steal-for rule
    question: How do I permanently delete a reservation steal-for rule?
  - id: getCommerceRulesReservationstealforByCode
    intent: Get a reservation steal-for rule
    question: How do I look up one reservation steal-for rule by its code?
  - id: putCommerceRulesReservationstealforByCode
    intent: Update a reservation steal-for rule
    question: How do I change the product rules a reservation steal-for rule uses?
  - id: getCommerceRulesReservationstealfor
    intent: List reservation steal-for rules
    question: Which reservation steal-for rules exist in my catalog?
  - id: postCommerceRulesReservationstealfor
    intent: Create a reservation steal-for rule
    question: How do I create a steal-for rule that applies to certain sites?
  - id: putCommerceRulesReservationstealforByCodeRank
    intent: Reorder a reservation steal-for rule
    question: How do I change a steal-for rule's rank and reorder all steal-for rules?
  phrasing_ops: 6
  slug: kibo-commerce-reservationstealforrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ReservationStealFromRules API from Kibo Commerce — 3 operation(s) for reservationstealfromrules.
  name: Kibo Commerce Reservation Steal From Rules API
  phrasing_intents:
  - id: deleteCommerceRulesReservationstealfromByCode
    intent: Delete a reservation steal-from rule
    question: How do I permanently remove a reservation steal-from rule?
  - id: getCommerceRulesReservationstealfromByCode
    intent: Get a reservation steal-from rule
    question: How do I look up a reservation steal-from rule by its code?
  - id: putCommerceRulesReservationstealfromByCode
    intent: Update a reservation steal-from rule
    question: How do I change the product or customer rules on an existing steal-from rule?
  - id: getCommerceRulesReservationstealfrom
    intent: List reservation steal-from rules
    question: Which reservation steal-from rules are currently active?
  - id: postCommerceRulesReservationstealfrom
    intent: Create a reservation steal-from rule
    question: How do I create a new reservation steal-from rule?
  - id: putCommerceRulesReservationstealfromByCodeRank
    intent: Reorder a reservation steal-from rule
    question: How do I change the priority rank of a steal-from rule?
  phrasing_ops: 6
  slug: kibo-commerce-reservationstealfromrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Return API from Kibo Commerce — 29 operation(s) for return.
  name: Kibo Commerce Return API
  phrasing_intents:
  - id: postCommerceReturnsByReturnIdPackages
    intent: Add a package to a return
    question: How do I attach a shipping package to a return?
  - id: postCommerceReturnsByReturnIdAutorefund
    intent: Automatically refund a return
    question: Can the system automatically refund a return?
  - id: postCommerceReturnsByReturnIdPaymentsActions
    intent: Record a payment action on a return
    question: How do I pay for a return by check or store credit?
  - id: postCommerceReturnsByReturnIdShipments
    intent: Create a shipment for a return
    question: How do I group return packages into a shipment?
  - id: postCommerceReturnsByReturnIdShip
    intent: Create a replacement shipping order for a return
    question: How do I create a replacement order for a return?
  - id: deleteCommerceReturnsByOrderIdItemsByOrderItemId
    intent: Remove a return item
    question: How do I remove one item from a return?
  - id: postCommerceReturnsByReturnIdDisposition
    intent: Restock returned items
    question: How do I restock items returned to stock?
  - id: getCommerceReturnsByReturnIdActions
    intent: List actions available on a return
    question: What actions can I take on a return?
  phrasing_ops: 43
  slug: kibo-commerce-return-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ReturnAttributeDefinitions API from Kibo Commerce — 3 operation(s) for returnattributedefinitions.
  name: Kibo Commerce Return Attribute Definitions API
  phrasing_intents:
  - id: getCommerceReturnsAttributedefinitionAttributesByAttributeFQN
    intent: Look up a return attribute definition
    question: What is the name and type of a defined return attribute?
  - id: putCommerceReturnsAttributedefinitionAttributesByAttributeFQN
    intent: Update a return attribute definition
    question: How do I change the display group of a return attribute definition?
  - id: getCommerceReturnsAttributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List values of a return attribute definition
    question: What values are allowed in a return attribute definition's vocabulary?
  - id: getCommerceReturnsAttributedefinitionAttributes
    intent: List return attribute definitions
    question: Which return attribute definitions exist in my store?
  - id: postCommerceReturnsAttributedefinitionAttributes
    intent: Create a return attribute definition
    question: How do I add a new attribute to return forms?
  phrasing_ops: 5
  slug: kibo-commerce-returnattributedefinitions-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ReturnRules API from Kibo Commerce — 3 operation(s) for returnrules.
  name: Kibo Commerce Return Rules API
  phrasing_intents:
  - id: deleteCommerceRulesReturnByCode
    intent: Delete a return rule
    question: How do I remove a return rule I no longer use?
  - id: getCommerceRulesReturnByCode
    intent: Get a return rule by code
    question: What does a particular return rule cover, like max days and which products?
  - id: putCommerceRulesReturnByCode
    intent: Update a return rule
    question: How do I change the max days a customer can return an item?
  - id: getCommerceRulesReturn
    intent: List return rules
    question: Which return rules are currently in effect?
  - id: postCommerceRulesReturn
    intent: Create a return rule
    question: How do I create a return rule that limits how many days an item can be returned?
  - id: putCommerceRulesReturnByCodeRank
    intent: Reorder return rules by rank
    question: How do I make one return rule take priority over others?
  phrasing_ops: 6
  slug: kibo-commerce-returnrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ReturnSettings API from Kibo Commerce — 1 operation(s) for returnsettings.
  name: Kibo Commerce Return Settings API
  phrasing_intents:
  - id: getCommerceSettingsReturnReturnsettings
    intent: Get return settings
    question: What return processing fee and shipping location are set for returns?
  - id: postCommerceSettingsReturnReturnsettings
    intent: Create return settings
    question: How do I set up return processing fees and shipping locations for the first time?
  - id: putCommerceSettingsReturnReturnsettings
    intent: Update return settings
    question: How do I change the return processing fee?
  phrasing_ops: 3
  slug: kibo-commerce-returnsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Role API from Kibo Commerce — 1 operation(s) for role.
  name: Kibo Commerce Role API
  phrasing_intents:
  - id: getPlatformAdminuserRoles
    intent: List roles defined for the tenant
    question: Which roles are defined for my tenant?
  phrasing_ops: 1
  slug: kibo-commerce-role-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: Classic UI API - Routing testing and debugging
  name: Kibo Commerce Routing API
  phrasing_intents:
  - id: getCommerceOrdersOrderroutingApiV1RoutingEddCalculationLog
    intent: Look up an order's estimated delivery date calculation
    question: How do I see the EDD calculation history for an order?
  - id: getCommerceOrdersOrderroutingApiV1RoutingSamplerequest
    intent: Get a sample routing suggestion request
    question: Can I see a sample request body for an order routing suggestion?
  - id: getCommerceOrdersOrderroutingApiV1RoutingSuggestionLog
    intent: Look up routing suggestion history for an order
    question: Where can I see the routing suggestions made for an order?
  - id: postCommerceOrdersOrderroutingApiV1RoutingReverseLogisticsSuggestion
    intent: Suggest a return location for a return
    question: How do I suggest a location for a return shipment?
  - id: postCommerceOrdersOrderroutingApiV1RoutingCandidates
    intent: Suggest routing candidates for an order
    question: Which locations should I route an order to, given its items and destination?
  - id: postCommerceOrdersOrderroutingApiV1RoutingSuggestion
    intent: Suggest a routing assignment for an order
    question: How do I get a single location assigned to an order?
  - id: postCommerceOrdersOrderroutingApiV1RoutingSuggestionTest
    intent: Test the routing suggestion logic
    question: How do I test routing logic for a store location?
  phrasing_ops: 7
  slug: kibo-commerce-routing-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Rules API from Kibo Commerce — 3 operation(s) for rules.
  name: Kibo Commerce Rules API
  phrasing_intents:
  - id: postCommerceRulesPurchaselimitEvaluate
    intent: Evaluate purchase limits for a customer
    question: How many of a product can a customer buy?
  - id: postCommerceRulesReturnEvaluate
    intent: Evaluate return eligibility for items
    question: Which items can a customer return?
  - id: postCommerceRulesSafetystockEvaluate
    intent: Evaluate safety stock for products and locations
    question: How do I check whether products need safety stock at a location?
  phrasing_ops: 3
  slug: kibo-commerce-rules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The RulesEngineJobs API from Kibo Commerce — 1 operation(s) for rulesenginejobs.
  name: Kibo Commerce Rules Engine Jobs API
  phrasing_intents:
  - id: postCommerceRulesJobs
    intent: Create a rules engine job
    question: How do I create a rules engine job that updates matching MZDB event statuses?
  phrasing_ops: 1
  slug: kibo-commerce-rulesenginejobs-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The RunHistoryLog API from Kibo Commerce — 1 operation(s) for runhistorylog.
  name: Kibo Commerce Run History Log API
  phrasing_intents:
  - id: deleteCommerceFulfillmentRebalancerAuditRunsByRunIdLog
    intent: Clear a rebalancer audit run's log
    question: How do I clear the log of a rebalancer audit run?
  - id: postCommerceFulfillmentRebalancerAuditRunsByRunIdLog
    intent: Log entries for a rebalancer audit run
    question: How do I add log entries to a rebalancer audit run?
  phrasing_ops: 2
  slug: kibo-commerce-runhistorylog-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SafetyStockRules API from Kibo Commerce — 3 operation(s) for safetystockrules.
  name: Kibo Commerce Safety Stock Rules API
  phrasing_intents:
  - id: deleteCommerceRulesSafetystockByCode
    intent: Delete a safety stock rule
    question: How do I remove a safety stock rule I no longer need?
  - id: getCommerceRulesSafetystockByCode
    intent: Get a safety stock rule
    question: How do I look up one safety stock rule by its code?
  - id: putCommerceRulesSafetystockByCode
    intent: Update a safety stock rule
    question: How do I change the quantity or locations on an existing safety stock rule?
  - id: getCommerceRulesSafetystock
    intent: List safety stock rules
    question: Which safety stock rules are currently active?
  - id: postCommerceRulesSafetystock
    intent: Create a safety stock rule
    question: How do I set up a new safety stock rule for a product?
  - id: putCommerceRulesSafetystockByCodeRank
    intent: Reorder safety stock rules by rank
    question: How do I change the priority of a safety stock rule?
  phrasing_ops: 6
  slug: kibo-commerce-safetystockrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SchemaDefinition API from Kibo Commerce — 4 operation(s) for schemadefinition.
  name: Kibo Commerce Schema Definition API
  phrasing_intents:
  - id: getCommerceCatalogAdminSearchSchemaDefinitionByLanguage
    intent: Get a language's search schema definition
    question: What does the search schema definition look like for a given language?
  - id: putCommerceCatalogAdminSearchSchemaDefinitionByLanguage
    intent: Update a language's search schema definition
    question: How do I change the fields used in spell correction for a language?
  - id: getCommerceCatalogAdminSearchSchemaDefinition
    intent: List all language search schema definitions
    question: Which languages have a search schema definition?
  - id: postCommerceCatalogAdminSearchSchemaDefinitionByLanguagePublish
    intent: Publish a language's search schema definition
    question: How do I publish the search schema definition for a language?
  - id: postCommerceCatalogAdminSearchSchemaDefinitionByLanguageRevert
    intent: Revert a language's search schema definition
    question: How do I roll back the search schema definition for a language?
  phrasing_ops: 5
  slug: kibo-commerce-schemadefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchCategorySuggestSettings API from Kibo Commerce — 1 operation(s) for searchcategorysuggestsettings.
  name: Kibo Commerce Search Category Suggest Settings API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminSearchByNameCategorysuggestsettings
    intent: Delete a search setting's category suggest settings
    question: How do I remove category suggest settings from a search setting?
  - id: getCommerceCatalogAdminSearchByNameCategorysuggestsettings
    intent: Get a search setting's category suggest settings
    question: What category suggest settings does a particular search setting have?
  - id: putCommerceCatalogAdminSearchByNameCategorysuggestsettings
    intent: Update a search setting's category suggest settings
    question: How do I change the field weights used for category suggestions in a search setting?
  phrasing_ops: 3
  slug: kibo-commerce-searchcategorysuggestsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchListingSettings API from Kibo Commerce — 1 operation(s) for searchlistingsettings.
  name: Kibo Commerce Search Listing Settings API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminSearchByNameListingsettings
    intent: Delete a search listing settings profile
    question: How do I remove the listing settings for a search profile?
  - id: getCommerceCatalogAdminSearchByNameListingsettings
    intent: Get a search listing settings profile
    question: How do I see the listing settings for a search profile?
  - id: putCommerceCatalogAdminSearchByNameListingsettings
    intent: Update a search listing settings profile
    question: How do I change the boost settings for a search profile?
  phrasing_ops: 3
  slug: kibo-commerce-searchlistingsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchMerchandizingRule API from Kibo Commerce — 3 operation(s) for searchmerchandizingrule.
  name: Kibo Commerce Search Merchandizing Rule API
  phrasing_intents:
  - id: getCommerceCatalogAdminSearchmerchandizingrulesByCodeClone
    intent: Clone a search merchandizing rule
    question: How do I duplicate a search merchandizing rule by its code?
  - id: deleteCommerceCatalogAdminSearchmerchandizingrulesByCode
    intent: Delete a search merchandizing rule
    question: How do I remove a search merchandizing rule I no longer use?
  - id: getCommerceCatalogAdminSearchmerchandizingrulesByCode
    intent: Get a search merchandizing rule
    question: What conditions and impact does a particular search merchandizing rule apply?
  - id: putCommerceCatalogAdminSearchmerchandizingrulesByCode
    intent: Update a search merchandizing rule
    question: How do I change the conditions of an existing search merchandizing rule?
  - id: getCommerceCatalogAdminSearchmerchandizingrules
    intent: List search merchandizing rules
    question: Which search merchandizing rules are configured in the catalog?
  - id: postCommerceCatalogAdminSearchmerchandizingrules
    intent: Create a search merchandizing rule
    question: How do I create a new search merchandizing rule?
  phrasing_ops: 6
  slug: kibo-commerce-searchmerchandizingrule-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchMerchandizingRules API from Kibo Commerce — 1 operation(s) for searchmerchandizingrules.
  name: Kibo Commerce Search Merchandizing Rules API
  phrasing_intents:
  - id: postCommerceCatalogStorefrontSearchmerchandizingrulesPreviewsearchmerchandizingrule
    intent: Preview search results for a merchandizing rule
    question: How do I preview search results using a merchandizing rule before applying it?
  phrasing_ops: 1
  slug: kibo-commerce-searchmerchandizingrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchPreview API from Kibo Commerce — 2 operation(s) for searchpreview.
  name: Kibo Commerce Search Preview API
  phrasing_intents:
  - id: postCommerceCatalogStorefrontProductsearchPreview
    intent: Preview product search results
    question: Can I preview product search results before showing them on the storefront?
  - id: postCommerceCatalogStorefrontProductsearchSitesearchpreview
    intent: Preview site-wide search results
    question: Can I preview site-wide search results across all products?
  phrasing_ops: 2
  slug: kibo-commerce-searchpreview-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchProductSuggestSettings API from Kibo Commerce — 1 operation(s) for searchproductsuggestsettings.
  name: Kibo Commerce Search Product Suggest Settings API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminSearchByNameProductsuggestsettings
    intent: Delete product suggest settings for a search
    question: How do I remove the product suggest settings from a search?
  - id: getCommerceCatalogAdminSearchByNameProductsuggestsettings
    intent: Get product suggest settings for a search
    question: What product suggest settings are configured for a given search?
  - id: putCommerceCatalogAdminSearchByNameProductsuggestsettings
    intent: Update product suggest settings for a search
    question: How do I change the field weights or boosts used for a search's product suggestions?
  phrasing_ops: 3
  slug: kibo-commerce-searchproductsuggestsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchRedirect API from Kibo Commerce — 2 operation(s) for searchredirect.
  name: Kibo Commerce Search Redirect API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminSearchRedirectByRedirectId
    intent: Remove a search redirect
    question: Can I delete one search redirect from my site?
  - id: getCommerceCatalogAdminSearchRedirectByRedirectId
    intent: Get a search redirect
    question: How do I look up one search redirect by its ID?
  - id: putCommerceCatalogAdminSearchRedirectByRedirectId
    intent: Update a search redirect
    question: How do I change the URL a search term redirects to?
  - id: getCommerceCatalogAdminSearchRedirect
    intent: List search redirects
    question: What search redirects are set up for my site?
  - id: postCommerceCatalogAdminSearchRedirect
    intent: Add a search redirect
    question: How do I send searches for a term to a new URL?
  phrasing_ops: 5
  slug: kibo-commerce-searchredirect-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchSettings API from Kibo Commerce — 5 operation(s) for searchsettings.
  name: Kibo Commerce Search Settings API
  phrasing_intents:
  - id: getCommerceCatalogAdminSearchSettings
    intent: List site search settings
    question: What site search settings are configured for my catalog?
  - id: postCommerceCatalogAdminSearchSettings
    intent: Add site search settings
    question: How do I create a new search settings configuration for my site?
  - id: deleteCommerceCatalogAdminSearchSettingsByName
    intent: Delete a site search settings record
    question: How do I remove a search settings record?
  - id: getCommerceCatalogAdminSearchSettingsByName
    intent: Get a site search settings record
    question: What are the settings of one search settings record?
  - id: putCommerceCatalogAdminSearchSettingsByName
    intent: Update site search settings by name
    question: Can I change the search settings for one site's configuration?
  - id: deleteCommerceCatalogAdminSearchByNameSitesearchsettings
    intent: Delete a site's search settings
    question: How do I remove the site search settings from a search settings record?
  - id: getCommerceCatalogAdminSearchByNameSitesearchsettings
    intent: Get a site's search settings
    question: What site search settings does a particular search settings record have?
  - id: putCommerceCatalogAdminSearchByNameSitesearchsettings
    intent: Update a site's search configuration
    question: Can I change how a site's search matches terms and boosts results?
  phrasing_ops: 10
  slug: kibo-commerce-searchsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SearchSynonyms API from Kibo Commerce — 4 operation(s) for searchsynonyms.
  name: Kibo Commerce Search Synonyms API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminSearchSynonymsBySynonymId
    intent: Delete a synonym definition
    question: How do I remove a synonym definition?
  - id: getCommerceCatalogAdminSearchSynonymsBySynonymId
    intent: Get one synonym definition
    question: How do I look up a single synonym definition by its ID?
  - id: putCommerceCatalogAdminSearchSynonymsBySynonymId
    intent: Update a synonym definition
    question: Can I change the synonyms in an existing synonym definition?
  - id: getCommerceCatalogAdminSearchSynonymDefinitionsByLocaleCode
    intent: Get synonym definitions for a locale
    question: Which synonym definitions exist for a given language locale?
  - id: postCommerceCatalogAdminSearchSynonymDefinitionsByLocaleCode
    intent: Add or update synonym definitions for a locale
    question: How do I bulk add synonym definitions for a locale?
  - id: getCommerceCatalogAdminSearchMasterCatalogSynonymDefinitionsByLanguageCode
    intent: Get master synonym definitions for a language
    question: What are the master synonym definitions for a language?
  - id: getCommerceCatalogAdminSearchSynonyms
    intent: List synonym definitions
    question: What synonym definitions exist in the catalog?
  - id: postCommerceCatalogAdminSearchSynonyms
    intent: Add a synonym definition
    question: How do I add a new synonym definition?
  phrasing_ops: 8
  slug: kibo-commerce-searchsynonyms-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Shipment API from Kibo Commerce — 53 operation(s) for shipment.
  name: Kibo Commerce Shipment API
  phrasing_intents:
  - id: postCommerceShipmentsByShipmentNumberBackorderedItems
    intent: Backorder items from a shipment
    question: How do I backorder specific items from a shipment?
  - id: putCommerceShipmentsByShipmentNumberBackorderedItems
    intent: Update a shipment's backordered items
    question: How do I record which items on a shipment are backordered?
  - id: postCommerceShipmentsByShipmentNumberBackordered
    intent: Backorder a shipment
    question: How do I backorder an entire shipment?
  - id: putCommerceShipmentsByShipmentNumberCanceledItems
    intent: Cancel items from a shipment
    question: How do I cancel specific items on a shipment?
  - id: putCommerceShipmentsOrderByOrderIdCanceled
    intent: Cancel all shipments of an order
    question: How do I cancel every shipment of an order?
  - id: putCommerceShipmentsByShipmentNumberCanceled
    intent: Cancel a shipment
    question: How do I cancel one shipment?
  - id: postCommerceShipmentsBulk
    intent: Create shipments in bulk
    question: How do I create many shipments at once?
  - id: putCommerceShipmentsByShipmentNumberCustomerAtCurbside
    intent: Mark a customer as at curbside
    question: How do I mark a customer as ready for curbside pickup?
  phrasing_ops: 59
  slug: kibo-commerce-shipment-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentAttributeDefinition API from Kibo Commerce — 4 operation(s) for shipmentattributedefinition.
  name: Kibo Commerce Shipment Attribute Definition API
  phrasing_intents:
  - id: getCommerceShipmentsAttributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List a shipment attribute's vocabulary values
    question: What predefined values does a shipment attribute accept?
  - id: getCommerceShipmentsAttributedefinitionAttributes
    intent: List shipment attribute definitions
    question: Which attributes can I attach to shipments?
  - id: getCommerceShipmentsAttributedefinitionItemsAttributes
    intent: List shipment line item attribute definitions
    question: Which attributes can I attach to individual shipment line items?
  - id: getCommerceShipmentsAttributedefinitionAttributesByAttributeFQN
    intent: Get a shipment attribute definition
    question: What type and settings does a shipment attribute have?
  phrasing_ops: 4
  slug: kibo-commerce-shipmentattributedefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentAttributes API from Kibo Commerce — 2 operation(s) for shipmentattributes.
  name: Kibo Commerce Shipment Attributes API
  phrasing_intents:
  - id: getCommerceShipmentsByShipmentNumberAttributes
    intent: Get a shipment's attributes
    question: What attributes are set on a shipment?
  - id: postCommerceShipmentsByShipmentNumberAttributes
    intent: Create attributes on a shipment
    question: Can I create a new attribute on a shipment?
  - id: putCommerceShipmentsByShipmentNumberAttributes
    intent: Replace a shipment's attributes
    question: How do I overwrite all attributes on a shipment?
  - id: deleteCommerceShipmentsByShipmentNumberAttributesByKey
    intent: Delete a shipment attribute
    question: Can I remove an attribute from a shipment?
  - id: getCommerceShipmentsByShipmentNumberAttributesByKey
    intent: Get one shipment attribute
    question: What is the value of a single attribute on a shipment?
  - id: putCommerceShipmentsByShipmentNumberAttributesByKey
    intent: Set a shipment attribute value
    question: How do I set the value of one attribute on a shipment?
  phrasing_ops: 6
  slug: kibo-commerce-shipmentattributes-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentConsolidation API from Kibo Commerce — 7 operation(s) for shipmentconsolidation.
  name: Kibo Commerce Shipment Consolidation API
  phrasing_intents:
  - id: putCommerceShipmentsByShipmentNumberConsolidatedShipmentsAddByShipmentNumberToAdd
    intent: Add a shipment to a consolidation group by ID
    question: How do I add a shipment to a consolidation group using its consolidation ID?
  - id: putCommerceShipmentsByShipmentNumberConsolidatedShipmentsByShipmentConsolidationIdAddByShipmentNumberToAdd
    intent: Add a shipment to an existing consolidation group
    question: How do I add a shipment to a consolidation group using the consolidation ID?
  - id: deleteCommerceShipmentsByShipmentNumberConsolidatedShipments
    intent: Remove a shipment from its consolidation group
    question: How do I take a shipment out of its consolidation group?
  - id: getCommerceShipmentsByShipmentNumberConsolidatedShipments
    intent: List shipments in a consolidation group
    question: Which shipments are in a particular consolidation group?
  - id: postCommerceShipmentsByShipmentNumberConsolidatedShipments
    intent: Consolidate shipments into a group
    question: How do I group several shipments together into one consolidation group?
  - id: getCommerceShipmentsByShipmentNumberConsolidatedShipmentsCandidates
    intent: Find shipments that can be consolidated
    question: Which shipments can I group together into a consolidation group?
  - id: deleteCommerceShipmentsByShipmentNumberConsolidatedShipmentsByShipmentConsolidationId
    intent: Remove a shipment from a consolidation group by ID
    question: How do I detach the current shipment from a specific consolidation group ID?
  - id: getCommerceShipmentsByShipmentNumberConsolidatedShipmentsByShipmentConsolidationId
    intent: Get a consolidation group by ID
    question: What is in a consolidation group with a given ID?
  phrasing_ops: 11
  slug: kibo-commerce-shipmentconsolidation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentContact API from Kibo Commerce — 3 operation(s) for shipmentcontact.
  name: Kibo Commerce Shipment Contact API
  phrasing_intents:
  - id: deleteCommerceShipmentsByShipmentNumberAlternateContact
    intent: Clear a shipment's alternate contact
    question: Can I remove the alternate contact from a shipment?
  - id: getCommerceShipmentsByShipmentNumberAlternateContact
    intent: Get a shipment's alternate contact
    question: Who is the alternate contact listed on a shipment?
  - id: putCommerceShipmentsByShipmentNumberAlternateContact
    intent: Set or update a shipment's alternate contact
    question: How do I change the alternate contact on a shipment?
  - id: getCommerceShipmentsByShipmentNumberCustomerContact
    intent: Get a shipment's customer contact
    question: What customer contact details are on a shipment?
  - id: putCommerceShipmentsByShipmentNumberCustomerContact
    intent: Update a shipment's customer contact
    question: How do I change the customer contact on a shipment?
  - id: getCommerceShipmentsByShipmentNumberDestinationContact
    intent: Get a shipment's destination contact
    question: Who is the destination contact for a shipment?
  - id: putCommerceShipmentsByShipmentNumberDestinationContact
    intent: Update a shipment's destination contact
    question: How do I change the destination contact on a shipment?
  phrasing_ops: 7
  slug: kibo-commerce-shipmentcontact-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentData API from Kibo Commerce — 4 operation(s) for shipmentdata.
  name: Kibo Commerce Shipment Data API
  phrasing_intents:
  - id: deleteCommerceShipmentsByShipmentNumberDataByKey
    intent: Delete a shipment data entry by key
    question: How do I remove a single shipment data entry by its key?
  - id: deleteCommerceShipmentsByShipmentNumberItemsByLineIdDataByKey
    intent: Delete a shipment line item's data by key
    question: Can I delete just one data entry on a shipment line item?
  - id: deleteCommerceShipmentsByShipmentNumberData
    intent: Delete a shipment's data
    question: How do I clear all data from a shipment?
  - id: getCommerceShipmentsByShipmentNumberData
    intent: Get a shipment's data
    question: Where can I read the full data of a shipment?
  - id: putCommerceShipmentsByShipmentNumberData
    intent: Replace a shipment's data
    question: How do I overwrite all the data on a shipment?
  - id: deleteCommerceShipmentsByShipmentNumberItemsByLineIdData
    intent: Delete a shipment line item's data
    question: How do I clear all data from one shipment line item?
  - id: getCommerceShipmentsByShipmentNumberItemsByLineIdData
    intent: Get a shipment line item's data
    question: What data is stored on one line item of a shipment?
  - id: putCommerceShipmentsByShipmentNumberItemsByLineIdData
    intent: Replace a shipment line item's data
    question: How do I overwrite the data on a single shipment line item?
  phrasing_ops: 8
  slug: kibo-commerce-shipmentdata-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentHold API from Kibo Commerce — 3 operation(s) for shipmenthold.
  name: Kibo Commerce Shipment Hold API
  phrasing_intents:
  - id: putCommerceShipmentsByShipmentNumberHold
    intent: Place a shipment on hold
    question: How do I pause fulfillment on a shipment?
  - id: putCommerceShipmentsByShipmentNumberHoldRelease
    intent: Release a shipment from hold
    question: How do I resume fulfillment on a shipment on hold?
  - id: putCommerceShipmentsByShipmentNumberHoldReleaseDate
    intent: Change a shipment's hold release date
    question: Can I reschedule when a held shipment is released?
  phrasing_ops: 3
  slug: kibo-commerce-shipmenthold-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentInventoryAllocation API from Kibo Commerce — 1 operation(s) for shipmentinventoryallocation.
  name: Kibo Commerce Shipment Inventory Allocation API
  phrasing_intents:
  - id: postCommerceInventoryV5InventoryShipmentInventoryAllocations
    intent: Get future inventory allocations by shipment
    question: Which inventory is allocated to future shipments?
  phrasing_ops: 1
  slug: kibo-commerce-shipmentinventoryallocation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentItemAttributes API from Kibo Commerce — 3 operation(s) for shipmentitemattributes.
  name: Kibo Commerce Shipment Item Attributes API
  phrasing_intents:
  - id: getCommerceShipmentsByShipmentNumberItemsAttributes
    intent: Get attributes for items in a shipment
    question: What attributes are set on the items in a shipment?
  - id: postCommerceShipmentsByShipmentNumberItemsAttributes
    intent: Create item attributes for a shipment
    question: How do I set attributes on the items in a shipment?
  - id: putCommerceShipmentsByShipmentNumberItemsAttributesBulk
    intent: Update many shipment item attributes at once
    question: Can I update attributes on several items in a shipment in one request?
  - id: putCommerceShipmentsByShipmentNumberItemsAttributesByLineId
    intent: Update one item's attributes in a shipment
    question: How do I change the attributes on a single item in a shipment?
  phrasing_ops: 4
  slug: kibo-commerce-shipmentitemattributes-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentMetadata API from Kibo Commerce — 2 operation(s) for shipmentmetadata.
  name: Kibo Commerce Shipment Metadata API
  phrasing_intents:
  - id: getCommerceShipmentsMetadataQueryDescriptor
    intent: Get the shipment metadata query descriptor
    question: What fields can I use to query shipment metadata?
  - id: getCommerceShipmentsMetadataRuleFields
    intent: List fields used in shipment metadata rules
    question: Which metadata fields can be used in shipment metadata rules?
  phrasing_ops: 2
  slug: kibo-commerce-shipmentmetadata-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentMutability API from Kibo Commerce — 2 operation(s) for shipmentmutability.
  name: Kibo Commerce Shipment Mutability API
  phrasing_intents:
  - id: putCommerceShipmentsByShipmentNumberImmutable
    intent: Make a shipment immutable
    question: How do I stop a shipment from being edited?
  - id: putCommerceShipmentsByShipmentNumberMutable
    intent: Make a shipment mutable again
    question: Can I undo the immutable lock on a shipment?
  phrasing_ops: 2
  slug: kibo-commerce-shipmentmutability-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentNotes API from Kibo Commerce — 2 operation(s) for shipmentnotes.
  name: Kibo Commerce Shipment Notes API
  phrasing_intents:
  - id: postCommerceShipmentsByShipmentNumberNotes
    intent: Add a note to a shipment
    question: How do I add a note to a shipment for a carrier or warehouse?
  - id: deleteCommerceShipmentsByShipmentNumberNotesByNoteId
    intent: Delete a shipment note
    question: How do I remove a note from a shipment?
  - id: putCommerceShipmentsByShipmentNumberNotesByNoteId
    intent: Update a shipment note
    question: Can I edit an existing note on a shipment?
  phrasing_ops: 3
  slug: kibo-commerce-shipmentnotes-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentPackages API from Kibo Commerce — 8 operation(s) for shipmentpackages.
  name: Kibo Commerce Shipment Packages API
  phrasing_intents:
  - id: deleteCommerceShipmentsByShipmentNumberPackagesBulk
    intent: Delete packages from a shipment in bulk
    question: How do I remove all packages from a shipment at once?
  - id: postCommerceShipmentsByShipmentNumberPackagesBulk
    intent: Create packages for a shipment in bulk
    question: How do I add several new packages to a shipment at once?
  - id: postCommerceShipmentsByShipmentNumberPackages
    intent: Create one package for a shipment
    question: How do I add a single package to a shipment?
  - id: putCommerceShipmentsByShipmentNumberPackagesByPackageIdReceived
    intent: Mark a package in a shipment as received
    question: How do I record that a package in a shipment has been received?
  - id: putCommerceShipmentsPackagesReceivedBySearch
    intent: Mark a package as received by tracking number
    question: How do I mark a package as received using its tracking number?
  - id: deleteCommerceShipmentsByShipmentNumberPackagesBulkShipping
    intent: Remove shipping info from a shipment's packages
    question: How do I clear the shipping details from all packages on a shipment?
  - id: putCommerceShipmentsByShipmentNumberPackagesMps
    intent: Save multi-piece shipment packages
    question: How do I save several packages as one multi-piece shipment?
  - id: deleteCommerceShipmentsByShipmentNumberPackagesByPackageId
    intent: Delete a shipment package
    question: How do I remove one package from a shipment?
  phrasing_ops: 10
  slug: kibo-commerce-shipmentpackages-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentPriority API from Kibo Commerce — 3 operation(s) for shipmentpriority.
  name: Kibo Commerce Shipment Priority API
  phrasing_intents:
  - id: getCommerceShipmentsPrioritiesByShipmentNumberHistory
    intent: Get a shipment's priority history
    question: What priority rules have been applied to a shipment over time?
  - id: getCommerceShipmentsPrioritiesByShipmentNumber
    intent: Get a shipment's current priority
    question: What priority is a shipment currently set to?
  - id: putCommerceShipmentsPriorities
    intent: Update shipment priorities
    question: How do I change the priority of several shipments at once?
  phrasing_ops: 3
  slug: kibo-commerce-shipmentpriority-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentRelease API from Kibo Commerce — 1 operation(s) for shipmentrelease.
  name: Kibo Commerce Shipment Release API
  phrasing_intents:
  - id: deleteCommerceShipmentsByShipmentNumberRelease
    intent: Clear a shipment's release info
    question: Can I clear the release date from a shipment?
  - id: getCommerceShipmentsByShipmentNumberRelease
    intent: Get a shipment's release info
    question: Has a particular shipment been released yet?
  - id: patchCommerceShipmentsByShipmentNumberRelease
    intent: Patch a shipment's release info
    question: Can I change just the release date of a shipment?
  - id: putCommerceShipmentsByShipmentNumberRelease
    intent: Set a shipment's release info
    question: How do I set the release date on a shipment?
  phrasing_ops: 4
  slug: kibo-commerce-shipmentrelease-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentReleaseRules API from Kibo Commerce — 3 operation(s) for shipmentreleaserules.
  name: Kibo Commerce Shipment Release Rules API
  phrasing_intents:
  - id: deleteCommerceRulesShipmentreleaseByCode
    intent: Delete a shipment release rule
    question: How do I remove a shipment release rule?
  - id: getCommerceRulesShipmentreleaseByCode
    intent: Get a shipment release rule
    question: What does a particular shipment release rule cover?
  - id: putCommerceRulesShipmentreleaseByCode
    intent: Update a shipment release rule
    question: How do I change the customer or product rules in an existing shipment release rule?
  - id: getCommerceRulesShipmentrelease
    intent: List shipment release rules
    question: Which shipment release rules are configured?
  - id: postCommerceRulesShipmentrelease
    intent: Create a shipment release rule
    question: How do I create a new rule that releases shipments for certain customers or products?
  - id: putCommerceRulesShipmentreleaseByCodeRank
    intent: Reorder shipment release rules by rank
    question: How do I change the order in which shipment release rules are evaluated?
  phrasing_ops: 6
  slug: kibo-commerce-shipmentreleaserules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentResendEmail API from Kibo Commerce — 2 operation(s) for shipmentresendemail.
  name: Kibo Commerce Shipment Resend Email API
  phrasing_intents:
  - id: putCommerceShipmentsByShipmentNumberResendCanceledEmail
    intent: Resend the email sent when a shipment is canceled
    question: Can I resend the notification email that was sent when a shipment was canceled?
  - id: putCommerceShipmentsByShipmentNumberResendFulfilledEmail
    intent: Resend the email sent when a shipment is fulfilled
    question: Can I resend the email that was sent when a shipment was fulfilled?
  phrasing_ops: 2
  slug: kibo-commerce-shipmentresendemail-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentRules API from Kibo Commerce — 3 operation(s) for shipmentrules.
  name: Kibo Commerce Shipment Rules API
  phrasing_intents:
  - id: deleteCommerceRulesShipmentByCode
    intent: Delete a shipment rule
    question: Can I remove a shipping rule I no longer use?
  - id: getCommerceRulesShipmentByCode
    intent: Get a shipment rule
    question: What does a particular shipment rule match?
  - id: putCommerceRulesShipmentByCode
    intent: Update a shipment rule
    question: How do I change the expression of an existing shipping rule?
  - id: getCommerceRulesShipment
    intent: List shipment rules
    question: Which shipping rules are configured in my store?
  - id: postCommerceRulesShipment
    intent: Create a shipment rule
    question: How do I create a new shipping rule?
  - id: postCommerceRulesShipmentExpressionParse
    intent: Parse a shipment expression
    question: Can I turn a shipping rule expression into a query string?
  phrasing_ops: 6
  slug: kibo-commerce-shipmentrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShipmentsAggregation API from Kibo Commerce — 1 operation(s) for shipmentsaggregation.
  name: Kibo Commerce Shipments Aggregation API
  phrasing_intents:
  - id: getCommerceShipmentsAggregation
    intent: Aggregate shipment data across locations
    question: Can I get shipment counts per location for a time period?
  phrasing_ops: 1
  slug: kibo-commerce-shipmentsaggregation-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Shipping API from Kibo Commerce — 6 operation(s) for shipping.
  name: Kibo Commerce Shipping API
  phrasing_intents:
  - id: getCommerceCatalogStorefrontShippingCarriers
    intent: List supported shipping carriers
    question: Which shipping carriers can I ship with?
  - id: postCommerceCatalogStorefrontShippingRequestLabels
    intent: Request a shipping label for a shipment
    question: How do I get a shipping label for a package I'm about to ship?
  - id: postCommerceCatalogStorefrontShippingGetLabels
    intent: Get a shipping label by tracking number
    question: Can I retrieve a shipping label using its tracking number?
  - id: postCommerceCatalogStorefrontShippingRequestMultiRates
    intent: Get rates for several shipments at once
    question: Can I request shipping rates for a batch of shipments in one call?
  - id: postCommerceCatalogStorefrontShippingRequestRates
    intent: Get shipping rates for an order
    question: How much will it cost to ship this order to a given address?
  - id: postCommerceCatalogStorefrontShippingTransitTimes
    intent: Estimate delivery transit times
    question: How long will it take a shipment to arrive at its destination?
  phrasing_ops: 6
  slug: kibo-commerce-shipping-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShippingNotification API from Kibo Commerce — 1 operation(s) for shippingnotification.
  name: Kibo Commerce Shipping Notification API
  phrasing_intents:
  - id: postCommerceFulfillmentShippingNotificationsByCarrier
    intent: Handle a carrier's shipping notification
    question: How do I accept a tracking update from a carrier?
  phrasing_ops: 1
  slug: kibo-commerce-shippingnotification-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShippingProfile API from Kibo Commerce — 8 operation(s) for shippingprofile.
  name: Kibo Commerce Shipping Profile API
  phrasing_intents:
  - id: getCommerceShippingAdminProfilesByProfilecodeShippingstates
    intent: List the states a shipping profile covers
    question: Which states are configured on a shipping profile?
  - id: putCommerceShippingAdminProfilesByProfilecodeShippingstates
    intent: Update the states a shipping profile covers
    question: How do I change the states a shipping profile ships to?
  - id: deleteCommerceShippingAdminProfilesByProfilecodeRulesOrderhandlingfeesById
    intent: Delete an order handling fee rule
    question: How do I remove an order handling fee rule?
  - id: getCommerceShippingAdminProfilesByProfilecodeRulesOrderhandlingfeesById
    intent: Get an order handling fee rule
    question: What does one order handling fee rule on a profile cost?
  - id: putCommerceShippingAdminProfilesByProfilecodeRulesOrderhandlingfeesById
    intent: Update an order handling fee rule
    question: How do I change the cost of an existing order handling fee rule?
  - id: getCommerceShippingAdminProfilesByProfilecodeRulesOrderhandlingfees
    intent: List order handling fee rules
    question: What order handling fee rules exist on a profile?
  - id: postCommerceShippingAdminProfilesByProfilecodeRulesOrderhandlingfees
    intent: Create an order handling fee rule
    question: How do I charge a handling fee on orders shipped to certain states?
  - id: deleteCommerceShippingAdminProfilesByProfilecodeRulesProducthandlingfeesById
    intent: Delete a product handling fee rule
    question: How do I remove a product handling fee rule?
  phrasing_ops: 18
  slug: kibo-commerce-shippingprofile-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The ShippingSettings API from Kibo Commerce — 2 operation(s) for shippingsettings.
  name: Kibo Commerce Shipping Settings API
  phrasing_intents:
  - id: getCommerceSettingsShippingOrderhandlingfee
    intent: Get the order handling fee
    question: What is the site's order handling fee?
  - id: postCommerceSettingsShippingOrderhandlingfee
    intent: Create the order handling fee
    question: How do I set up a handling fee for the first time?
  - id: putCommerceSettingsShippingOrderhandlingfee
    intent: Update the order handling fee
    question: How do I change the order handling fee?
  - id: getCommerceSettingsShipping
    intent: Get site shipping settings
    question: Which shipping methods are active?
  phrasing_ops: 4
  slug: kibo-commerce-shippingsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The StopWords API from Kibo Commerce — 1 operation(s) for stopwords.
  name: Kibo Commerce Stop Words API
  phrasing_intents:
  - id: getCommerceCatalogAdminSearchSchemaStopwordsByLanguage
    intent: Download a language's stopwords file
    question: How do I download the stopwords list for a language?
  - id: putCommerceCatalogAdminSearchSchemaStopwordsByLanguage
    intent: Upload a language's stopwords file
    question: How do I upload a custom stopwords list for a language?
  phrasing_ops: 2
  slug: kibo-commerce-stopwords-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Storefront API from Kibo Commerce — 2 operation(s) for storefront.
  name: Kibo Commerce Storefront API
  phrasing_intents:
  - id: getCommerceFulfillmentStorefrontShipmentsByShipmentNumber
    intent: Get a storefront shipment
    question: Can a customer look up a shipment by number on the storefront?
  - id: getCommerceFulfillmentStorefrontShipments
    intent: List storefront shipments
    question: Which shipments are late?
  phrasing_ops: 2
  slug: kibo-commerce-storefront-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The StorefrontAuthTicket API from Kibo Commerce — 8 operation(s) for storefrontauthticket.
  name: Kibo Commerce Storefront Auth Ticket API
  phrasing_intents:
  - id: getCommerceCustomerAuthticketsAnonymousshopper
    intent: Authenticate an anonymous shopper
    question: How do I get an auth ticket for a guest shopper?
  - id: postCommerceCustomerAuthtickets2faAuth
    intent: Validate a 2FA code and create a ticket
    question: How do I validate a 2FA code and get a customer auth ticket?
  - id: postCommerceCustomerAuthtickets
    intent: Authenticate a logged-in user
    question: How do I log in a customer and get an auth ticket?
  - id: postCommerceCustomerAuthtickets2faRequest
    intent: Generate a 2FA code by email
    question: How do I send a 2FA code to a user's email?
  - id: postCommerceCustomerAuthticketsOtpRequest
    intent: Generate an OTP code by email
    question: How do I generate a six-digit OTP code for a user and email it?
  - id: postCommerceCustomerAuthticketsImpersonatecart
    intent: Impersonate a user's cart
    question: How do I impersonate a user's cart for admin access?
  - id: putCommerceCustomerAuthticketsRefresh
    intent: Refresh a user's auth ticket
    question: How do I refresh a customer's expired auth ticket?
  - id: postCommerceCustomerAuthticketsOtpAuth
    intent: Validate an OTP and create an admin auth ticket
    question: How do I validate an OTP code sent to an admin and create an auth ticket?
  phrasing_ops: 8
  slug: kibo-commerce-storefrontauthticket-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The StorefrontPriceLists API from Kibo Commerce — 2 operation(s) for storefrontpricelists.
  name: Kibo Commerce Storefront Price Lists API
  phrasing_intents:
  - id: getCommerceCatalogStorefrontPricelistsByPriceListCode
    intent: Get a storefront price list
    question: How do I look up one price list by its code?
  - id: getCommerceCatalogStorefrontPricelistsResolved
    intent: Get the price list a shopper resolves to
    question: Which price list does a shopper resolve to when placing an order?
  - id: postCommerceCatalogStorefrontPricelistsResolved
    intent: Resolve a price list for an offline order
    question: How do I resolve a price list for an offline order?
  phrasing_ops: 3
  slug: kibo-commerce-storefrontpricelists-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The StorefrontProducts API from Kibo Commerce — 10 operation(s) for storefrontproducts.
  name: Kibo Commerce Storefront Products API
  phrasing_intents:
  - id: postCommerceCatalogStorefrontProductsByProductCodeConfigure
    intent: Configure a product option selection
    question: How do I let a shopper pick options on a configurable product?
  - id: postCommerceCatalogStorefrontProductsLocationinventory
    intent: Get location inventories for several products
    question: How much stock of several products is held at each store location?
  - id: getCommerceCatalogStorefrontProductsByProductCodeLocationinventory
    intent: Get stock of one product at a location
    question: How many units of a product are in stock at a specific location?
  - id: getCommerceCatalogStorefrontProductsByProductCode
    intent: Get a product's details
    question: What are the details of a product by its SKU?
  - id: postCommerceCatalogStorefrontProductsCosts
    intent: Get a product's cost to the merchant
    question: How much does the merchant pay for a product, not the shopper price?
  - id: getCommerceCatalogStorefrontProductsIndexingByProductCode
    intent: Get a product for search indexing
    question: What does a product need to look like for the search engine to index it?
  - id: getCommerceCatalogStorefrontProductsByProductCodeSubstitutions
    intent: Find products that substitute for one
    question: What products can replace a given product code?
  - id: getCommerceCatalogStorefrontProducts
    intent: List storefront products
    question: Which products appear on the storefront?
  phrasing_ops: 10
  slug: kibo-commerce-storefrontproducts-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The StorefrontSearchRedirect API from Kibo Commerce — 2 operation(s) for storefrontsearchredirect.
  name: Kibo Commerce Storefront Search Redirect API
  phrasing_intents:
  - id: getCommerceCatalogStorefrontSearchredirectByRedirectId
    intent: Get one storefront search redirect
    question: How do I look up a single search redirect by its ID?
  - id: getCommerceCatalogStorefrontSearchredirectRedirects
    intent: List storefront search redirects
    question: Which search redirects are set up for my storefront?
  phrasing_ops: 2
  slug: kibo-commerce-storefrontsearchredirect-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Subscription API from Kibo Commerce — 31 operation(s) for subscription.
  name: Kibo Commerce Subscription API
  phrasing_intents:
  - id: postCommerceSubscriptionsBySubscriptionIdItems
    intent: Add an item to a subscription
    question: How do I add a new product to an existing subscription?
  - id: putCommerceSubscriptionsBySubscriptionIdCouponsByCouponCode
    intent: Apply a coupon to a subscription
    question: How do I give a customer a discount on their subscription with a coupon code?
  - id: putCommerceSubscriptionsBySubscriptionIdPriceList
    intent: Change a subscription's price list
    question: How do I switch a subscription to a different price list?
  - id: putCommerceSubscriptionsBySubscriptionIdConverttoorder
    intent: Convert a subscription to an order
    question: How do I turn a subscription into a one-time order?
  - id: deleteCommerceSubscriptionsBySubscriptionIdItemsBySubscriptionItemIdAttributesByAttributeFqn
    intent: Remove a line-level attribute from a subscription item
    question: How do I clear a custom attribute on a subscription item?
  - id: putCommerceSubscriptionsBySubscriptionIdCleardraft
    intent: Delete a subscription draft
    question: How do I delete the draft version of a subscription?
  - id: putCommerceSubscriptionsBySubscriptionIdItemsBySubscriptionItemIdRemove
    intent: Remove a subscription item
    question: How do I remove a product from a subscription?
  - id: getCommerceSubscriptionsBySubscriptionIdItemsBySubscriptionItemIdAttributes
    intent: List line-level attributes on a subscription item
    question: What custom attributes are set on a subscription item?
  phrasing_ops: 39
  slug: kibo-commerce-subscription-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SubscriptionSettings API from Kibo Commerce — 1 operation(s) for subscriptionsettings.
  name: Kibo Commerce Subscription Settings API
  phrasing_intents:
  - id: getCommerceSettingsSubscriptionSubscriptionsettings
    intent: Get a site's subscription settings
    question: What subscription settings are configured for my site?
  - id: postCommerceSettingsSubscriptionSubscriptionsettings
    intent: Create a site's subscription settings
    question: How do I set up subscription settings for a new site?
  - id: putCommerceSettingsSubscriptionSubscriptionsettings
    intent: Update a site's subscription settings
    question: How do I change how continuity orders are created for my site?
  phrasing_ops: 3
  slug: kibo-commerce-subscriptionsettings-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Substitutions API from Kibo Commerce — 2 operation(s) for substitutions.
  name: Kibo Commerce Substitutions API
  phrasing_intents:
  - id: getCommerceShipmentsByShipmentNumberSubstituteItems
    intent: List substitute items on a shipment
    question: Which substitute items have been assigned to a shipment?
  - id: putCommerceShipmentsByShipmentNumberSubstituteItems
    intent: Add substitute items to a shipment
    question: How do I replace an item on a shipment with a substitute?
  - id: putCommerceShipmentsByShipmentNumberSubstituteItemsRemove
    intent: Remove substitute items from a shipment
    question: How do I undo a substitute item on a shipment?
  phrasing_ops: 3
  slug: kibo-commerce-substitutions-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The SuggestDefinition API from Kibo Commerce — 2 operation(s) for suggestdefinition.
  name: Kibo Commerce Suggest Definition API
  phrasing_intents:
  - id: getCommerceCatalogAdminSearchSchemaSuggestByLanguage
    intent: Download the suggest file for a language
    question: How do I download the suggest file for a site's search suggestions in a given language?
  - id: putCommerceCatalogAdminSearchSchemaSuggestByLanguage
    intent: Upload a suggest file for a language
    question: How do I upload a new suggest file for a site's search suggestions in a language?
  - id: getCommerceCatalogAdminSearchSchemaSuggestSettingsByLanguage
    intent: Get the suggester settings for a language
    question: What suggester settings are configured for a site's search suggestions in a language?
  - id: putCommerceCatalogAdminSearchSchemaSuggestSettingsByLanguage
    intent: Update the suggester settings for a language
    question: How do I change the suggester settings for a site's search suggestions in a language?
  phrasing_ops: 4
  slug: kibo-commerce-suggestdefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Synonym API from Kibo Commerce — 2 operation(s) for synonym.
  name: Kibo Commerce Synonym API
  phrasing_intents:
  - id: getCommerceCatalogAdminSearchSchemaSynonyms
    intent: List synonyms for the search schema
    question: What synonyms are configured for the catalog search schema?
  - id: postCommerceCatalogAdminSearchSchemaSynonymsReload
    intent: Reload synonyms for the search schema
    question: How do I reload the synonyms used by the search schema?
  phrasing_ops: 2
  slug: kibo-commerce-synonym-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Tag API from Kibo Commerce — 3 operation(s) for tag.
  name: Kibo Commerce Tag API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminTagsByTagCode
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  - id: getCommerceCatalogAdminTagsByTagCode
    intent: Get a tag by code
    question: How do I look up one tag's details from its tag code?
  - id: putCommerceCatalogAdminTagsByTagCode
    intent: Update a tag
    question: How do I rename an existing tag?
  - id: getCommerceCatalogAdminTagsNodeTree
    intent: Get the tag hierarchy as a tree
    question: How do I see the tag tree for a given tag code?
  - id: getCommerceCatalogAdminTags
    intent: List tags
    question: What tags are in my catalog?
  - id: postCommerceCatalogAdminTags
    intent: Create a tag
    question: How do I add a new tag to the catalog?
  phrasing_ops: 6
  slug: kibo-commerce-tag-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The TargetRules API from Kibo Commerce — 3 operation(s) for targetrules.
  name: Kibo Commerce Target Rules API
  phrasing_intents:
  - id: deleteCommerceTargetrulesByCode
    intent: Delete a shipping target rule
    question: How do I delete a target rule that no longer applies?
  - id: getCommerceTargetrulesByCode
    intent: Get a target rule
    question: How do I look up one target rule by its code?
  - id: putCommerceTargetrulesByCode
    intent: Update a target rule
    question: How do I change the expression of an existing target rule?
  - id: getCommerceTargetrules
    intent: List target rules
    question: Which target rules exist in my store?
  - id: postCommerceTargetrules
    intent: Create a target rule
    question: How do I create a new target rule for products or orders?
  - id: postCommerceTargetrulesValidate
    intent: Validate a target rule expression
    question: Can I check a target rule expression is valid before saving it?
  phrasing_ops: 6
  slug: kibo-commerce-targetrules-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Taxes API from Kibo Commerce — 1 operation(s) for taxes.
  name: Kibo Commerce Taxes API
  phrasing_intents:
  - id: postCommerceCatalogStorefrontTaxEstimateOrder
    intent: Estimate tax on a storefront order
    question: How much tax will a shopper pay on an order before checkout?
  phrasing_ops: 1
  slug: kibo-commerce-taxes-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Tenants API from Kibo Commerce — 1 operation(s) for tenants.
  name: Kibo Commerce Tenants API
  phrasing_intents:
  - id: getPlatformTenantsByTenantId
    intent: Get a tenant's information
    question: How do I look up a tenant's details by its ID?
  phrasing_ops: 1
  slug: kibo-commerce-tenants-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The TransferTimes API from Kibo Commerce — 3 operation(s) for transfertimes.
  name: Kibo Commerce Transfer Times API
  phrasing_intents:
  - id: deleteCommerceAdminLocationsTransfertimesById
    intent: Delete a transfer time
    question: How do I remove a transfer time between two locations?
  - id: getCommerceAdminLocationsTransfertimesById
    intent: Get a transfer time
    question: How long does it take to transfer stock between two specific locations?
  - id: putCommerceAdminLocationsTransfertimesById
    intent: Update an existing transfer time record
    question: How do I change the hours it takes to move stock on a transfer time I already created?
  - id: getCommerceAdminLocationsTransfertimes
    intent: List transfer times
    question: What are the transfer times between my locations?
  - id: postCommerceAdminLocationsTransfertimes
    intent: Create transfer times between locations
    question: How do I set up transfer times between several locations?
  - id: postCommerceAdminLocationsTransfertimesByTolocationcode
    intent: List transfer times to a location
    question: What transfer times exist from other locations to a given location?
  phrasing_ops: 6
  slug: kibo-commerce-transfertimes-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Vendor API from Kibo Commerce — 23 operation(s) for vendor.
  name: Kibo Commerce Vendor API
  phrasing_intents:
  - id: postCommerceVendorsByVendorCodeAttributes
    intent: Add attributes to a vendor
    question: How do I set custom attributes on a vendor?
  - id: putCommerceVendorsByVendorCodeDocumentsByTemplateIdApprove
    intent: Approve a vendor document
    question: How do I approve a vendor's submitted document?
  - id: postCommerceVendorsByVendorCodeStatus
    intent: Change a vendor's status
    question: How do I activate a vendor?
  - id: getCommerceVendorsByVendorCodeDocumentsByTemplateIdDownload
    intent: Download a vendor document file
    question: How do I download a vendor's document as a file?
  - id: deleteCommerceVendorsByVendorCodeDocumentsByTemplateId
    intent: Delete a vendor document
    question: How do I remove a document a vendor submitted?
  - id: getCommerceVendorsByVendorCodeDocumentsByTemplateId
    intent: Get one vendor document
    question: What is the status of a specific document a vendor submitted?
  - id: postCommerceVendorsByVendorCodeDocumentsByTemplateId
    intent: Upload a document to a vendor
    question: How do I upload a file to a vendor's document folder?
  - id: getCommerceVendorsDocumentTemplatesByTemplateId
    intent: Get one vendor document template
    question: What does a specific vendor document template look like?
  phrasing_ops: 39
  slug: kibo-commerce-vendor-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The VendorAttributeDefinition API from Kibo Commerce — 3 operation(s) for vendorattributedefinition.
  name: Kibo Commerce Vendor Attribute Definition API
  phrasing_intents:
  - id: getCommerceAdminVendorsAttributedefinitionAttributesByAttributeFQN
    intent: Get a vendor attribute definition
    question: What does a specific vendor attribute definition contain?
  - id: putCommerceAdminVendorsAttributedefinitionAttributesByAttributeFQN
    intent: Update a vendor attribute definition
    question: How do I change the display group of an existing vendor attribute?
  - id: getCommerceAdminVendorsAttributedefinitionAttributesByAttributeFQNVocabularyValues
    intent: List a vendor attribute's vocabulary values
    question: What values are allowed for a vendor attribute?
  - id: getCommerceAdminVendorsAttributedefinitionAttributes
    intent: List vendor attribute definitions
    question: Which vendor attributes are defined in my store?
  - id: postCommerceAdminVendorsAttributedefinitionAttributes
    intent: Create a vendor attribute definition
    question: How do I add a new vendor attribute like brand or size?
  phrasing_ops: 5
  slug: kibo-commerce-vendorattributedefinition-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Views API from Kibo Commerce — 1 operation(s) for views.
  name: Kibo Commerce Views API
  phrasing_intents:
  - id: getContentDocumentlistsByDocumentListNameViewsByViewNameDocuments
    intent: List documents in a content view
    question: How do I list the documents in a content view?
  phrasing_ops: 1
  slug: kibo-commerce-views-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Wishlist API from Kibo Commerce — 7 operation(s) for wishlist.
  name: Kibo Commerce Wishlist API
  phrasing_intents:
  - id: deleteCommerceWishlistsByWishlistId
    intent: Delete a wishlist
    question: How do I delete a wishlist entirely?
  - id: getCommerceWishlistsByWishlistId
    intent: Get a wishlist
    question: How do I see the items in a shopper's wishlist?
  - id: putCommerceWishlistsByWishlistId
    intent: Update a wishlist
    question: How do I rename a wishlist or change its privacy?
  - id: getCommerceWishlistsCustomersByCustomerAccountIdByWishlistName
    intent: Get a wishlist by name
    question: How do I find a shopper's wishlist by its name?
  - id: deleteCommerceWishlistsByWishlistIdItemsByWishlistItemId
    intent: Remove a single item from a wishlist
    question: How do I remove one item from a wishlist?
  - id: getCommerceWishlistsByWishlistIdItemsByWishlistItemId
    intent: Get a wishlist item
    question: How do I see one item inside a wishlist?
  - id: putCommerceWishlistsByWishlistIdItemsByWishlistItemId
    intent: Update a wishlist item
    question: How do I change the quantity of an item in a wishlist?
  - id: deleteCommerceWishlistsByWishlistIdItems
    intent: Clear all items from a wishlist
    question: How do I empty a shopper's wishlist?
  phrasing_ops: 14
  slug: kibo-commerce-wishlist-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The WorkflowProcess API from Kibo Commerce — 6 operation(s) for workflowprocess.
  name: Kibo Commerce Workflow Process API
  phrasing_intents:
  - id: getCommerceProcessesDefinitionsByContainerIdOrAliasByProcessId
    intent: Get a workflow process definition
    question: How do I look up a workflow process definition by its ID?
  - id: getCommerceProcessesDefinitionImageByContainerIdOrAliasByProcessId
    intent: Get a workflow process definition image
    question: Can I download the diagram image of a workflow process definition?
  - id: getCommerceProcessesDefinitions
    intent: List workflow process definitions
    question: Which workflow processes are defined in my store?
  - id: getCommerceProcessesShipmentTypeByShipmentType
    intent: Get the workflow for a shipment type
    question: What workflow process handles a particular shipment type?
  - id: getCommerceProcessesShipmentTypeByShipmentTypeLocationByLocationCode
    intent: Get the workflow for a shipment type at a location
    question: What workflow runs for a shipment type at one specific location?
  - id: getCommerceProcessesShipmentTypeByShipmentTypeLocationGroupByLocationGroupCode
    intent: Get the workflow for a shipment type by location group
    question: What workflow runs for a shipment type across a group of locations?
  phrasing_ops: 6
  slug: kibo-commerce-workflowprocess-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Document type API from Kibo Commerce — 2 operation(s) for document type.
  name: Kibo Commerce Document type API
  phrasing_intents:
  - id: getContentDocumenttypesByDocumentTypeName
    intent: Get a document type
    question: What schema does a specific document type define?
  - id: putContentDocumenttypesByDocumentTypeName
    intent: Update a document type
    question: Can I change the schema of an existing document type?
  - id: getContentDocumenttypes
    intent: List document types
    question: Which document types are available in my content repository?
  - id: postContentDocumenttypes
    intent: Create a document type
    question: How do I define a new document type with its own schema?
  phrasing_ops: 4
  slug: kibo-commerce-document-type-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The List Views API from Kibo Commerce — 2 operation(s) for list views.
  name: Kibo Commerce List Views API
  phrasing_intents:
  - id: getPlatformEntitylistsByEntityListFullNameViews
    intent: List the views defined on an entity list
    question: What views are defined on a custom entity list?
  - id: postPlatformEntitylistsByEntityListFullNameViews
    intent: Create a view on an entity list
    question: How do I create a new view on a custom entity list?
  - id: deletePlatformEntitylistsByEntityListFullNameViewsByViewName
    intent: Delete a view from an entity list
    question: How do I delete a view I no longer use on an entity list?
  - id: getPlatformEntitylistsByEntityListFullNameViewsByViewName
    intent: Get one view on an entity list
    question: What fields and filter does a specific view on an entity list use?
  - id: putPlatformEntitylistsByEntityListFullNameViewsByViewName
    intent: Update an existing view on an entity list
    question: How do I change the fields or filter of a view that already exists?
  phrasing_ops: 5
  slug: kibo-commerce-list-views-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Price Lists API from Kibo Commerce — 2 operation(s) for price lists.
  name: Kibo Commerce Price Lists API
  phrasing_intents:
  - id: deleteCommerceCatalogAdminPricelistsByPriceListCode
    intent: Delete a price list
    question: How do I remove a price list?
  - id: getCommerceCatalogAdminPricelistsByPriceListCode
    intent: Get a price list by code
    question: How do I look up one price list by its code?
  - id: putCommerceCatalogAdminPricelistsByPriceListCode
    intent: Update a price list
    question: How do I rename or disable a price list?
  - id: getCommerceCatalogAdminPricelists
    intent: List price lists
    question: What price lists are configured in the catalog?
  - id: postCommerceCatalogAdminPricelists
    intent: Create a price list
    question: How do I add a new price list?
  phrasing_ops: 5
  slug: kibo-commerce-price-lists-api
- baseURL: https://t1000000.sb.usc1.gcp.kibocommerce.com/api
  baseurl_source: declared
  description: The Product Search API from Kibo Commerce — 8 operation(s) for product search.
  name: Kibo Commerce Product Search API
  phrasing_intents:
  - id: getCommerceCatalogStorefrontProductsearchSuggest
    intent: Suggest search terms as the shopper types
    question: What autocomplete suggestions come up as a shopper types a search term?
  - id: getCommerceCatalogStorefrontProductsearchRandomAccessCursor
    intent: Generate cursors for deep paging through products
    question: How do I page through all products efficiently with deep paging?
  - id: getCommerceCatalogStorefrontProductsearchSuggest2
    intent: Get search suggestions (Suggest2)
    question: Is there a Suggest2 endpoint that returns suggestions based on search settings?
  - id: getCommerceCatalogStorefrontProductsearchSearchDebug
    intent: Debug a storefront search
    question: How do I debug why a search term returns no results on the storefront?
  - id: getCommerceCatalogStorefrontProductsearchSearch
    intent: Search storefront products
    question: How do I search the storefront for products a shopper typed in?
  - id: getCommerceCatalogStorefrontProductsearchSuggestdebug
    intent: Debug search suggestions
    question: How do I debug the autocomplete suggestions for a search term?
  - id: getCommerceCatalogStorefrontProductsearchSiteSearch
    intent: Search the storefront site-wide
    question: How do I run a site-wide search across the storefront?
  - id: getCommerceCatalogStorefrontProductsearchVisualsearch
    intent: Search by image type-ahead
    question: How do I implement type-ahead search from an image?
  phrasing_ops: 8
  slug: kibo-commerce-product-search-api
artifact_total: 349
common:
- group: build
  href: https://artifacts.apis.io/kibo-commerce/integrations/kibo-commerce-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kibo-commerce-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kibocommerce.com/terms-of-service/
- group: other
  href: https://artifacts.apis.io/kibo-commerce/capabilities/kibo-commerce-capability-edges.yml
  title: Kibo Commerce Business Capability Map
  type: CapabilityMap
  url: capabilities/kibo-commerce-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kibo-commerce/agentic-access/kibo-commerce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kibo-commerce-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kibo-commerce/rate-limits/kibo-commerce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kibo-commerce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kibo-commerce/plans/kibo-commerce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kibo-commerce-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kibo-commerce/rules/kibo-commerce-rules.yml
  title: ''
  type: Spectral
  url: rules/kibo-commerce-rules.yml
- group: design
  href: https://artifacts.apis.io/kibo-commerce/json-ld/kibo-commerce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kibo-commerce-context.jsonld
- group: design
  href: https://artifacts.apis.io/kibo-commerce/vocabulary/kibo-commerce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kibo-commerce-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kibo-commerce/data-model/kibo-commerce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kibo-commerce-data-model.yml
- group: design
  href: https://artifacts.apis.io/kibo-commerce/components/kibo-commerce-components.yml
  title: ''
  type: Components
  url: components/kibo-commerce-components.yml
- group: build
  href: https://artifacts.apis.io/kibo-commerce/cli/kibo-commerce-cli.yml
  title: ''
  type: CLI
  url: cli/kibo-commerce-cli.yml
- group: operate
  href: https://artifacts.apis.io/kibo-commerce/changelog/kibo-commerce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kibo-commerce-changelog.yml
- group: design
  href: https://artifacts.apis.io/kibo-commerce/conventions/kibo-commerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kibo-commerce-conventions.yml
- group: design
  href: https://artifacts.apis.io/kibo-commerce/lifecycle/kibo-commerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kibo-commerce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kibo-commerce/errors/kibo-commerce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kibo-commerce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kibo-commerce/conformance/kibo-commerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kibo-commerce-conformance.yml
- group: other
  href: https://artifacts.apis.io/kibo-commerce/overlays/kibo-commerce-appdevelopement-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kibo-commerce-appdevelopement-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kibo-commerce/llms/kibo-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kibo-commerce-llms.txt
- group: other
  href: https://artifacts.apis.io/kibo-commerce/a2a/kibo-commerce-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kibo-commerce-a2a.yml
- group: build
  href: https://artifacts.apis.io/kibo-commerce/mcp/kibo-commerce-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kibo-commerce-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kibo-commerce/mcp/kibo-commerce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kibo-commerce-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kibo-commerce/well-known/kibo-commerce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kibo-commerce-well-known.yml
- group: other
  href: https://artifacts.apis.io/kibo-commerce/hosts/kibo-commerce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kibo-commerce-hosts.yml
- group: other
  href: https://artifacts.apis.io/kibo-commerce/vendors/kibo-commerce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kibo-commerce-vendors.yml
- group: build
  href: https://artifacts.apis.io/kibo-commerce/packages/kibo-commerce-packages.yml
  title: ''
  type: Packages
  url: packages/kibo-commerce-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.kibocommerce.com/concept-guides/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kibocommerce.com\
- group: auth
  href: https://artifacts.apis.io/kibo-commerce/authentication/kibo-commerce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kibo-commerce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kibo-commerce/security/kibo-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kibo-commerce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kibocommerce.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kibocommerce.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kibocommerce.com/api-overviews/getting-started
- group: build
  title: ''
  type: SDKs
  url: https://docs.kibocommerce.com/api-overviews/sdks-and-toolkits
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kibocommerce.com/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://kibocommerce.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KiboSoftware
- group: operate
  title: ''
  type: Support
  url: https://kibocommerce.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.kibocommerce.com/s/
- group: operate
  title: ''
  type: Community
  url: https://community.kibocommerce.com/
- group: learn
  title: ''
  type: Training
  url: https://academy.kibocommerce.com/
- group: company
  title: ''
  type: Partners
  url: https://partners.kibocommerce.com/service
- group: start
  title: ''
  type: Login
  url: https://kibocommerce.com/login/
- group: operate
  title: ''
  type: Contact
  url: https://kibocommerce.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kibocommerce.com/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://kibocommerce.com/trust-center/
- group: other
  title: ''
  type: Leadership
  url: https://kibocommerce.com/about-kibo/leadership/
- group: company
  title: ''
  type: Newsroom
  url: https://kibocommerce.com/press/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/KiboCommerce
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kibocommerce/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/kibocommerce
- group: commercial
  href: https://artifacts.apis.io/kibo-commerce/terms/kibo-commerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kibo-commerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kibo-commerce/privacy/kibo-commerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kibo-commerce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kibo-commerce/compliance/kibo-commerce-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kibo-commerce-compliance.yml
- group: other
  href: https://artifacts.apis.io/kibo-commerce/eligibility/kibo-commerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kibo-commerce-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kibo-commerce/data-license/kibo-commerce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kibo-commerce-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.kibocommerce.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.kibocommerce.com/.well-known/skills/index.json
created: '2026-10-18'
description: Kibo Commerce (KIBO) offers a unified, headless commerce and order management (OMS) platform for B2B and B2C ecommerce, with modular capabilities including AI-driven search, real-time inventory, order routing and fulfillment, subscriptions, pricing and promotions. Its Kibo Composable Commerce Platform is exposed through REST APIs (catalog, commerce, customer, fulfillment, inventory, location and more), API Extensions, SDKs and headless storefront starters documented at docs.kibocommerce.com.
finops:
- has_sources: true
  method: derived
  name: Kibo Commerce Finops
  primary_unit: ''
  service_category: ''
  slug: kibo-commerce-finops
  template: true
image: https://kibocommerce.com/wp-content/uploads/2023/01/63d020a481e1f-e1679686366467.png
json_schemas:
- name: AbstractFilter
  property_count: 30
  slug: kibo-commerce-abstract-filter
- name: ApplicationEntitlement
  property_count: 26
  slug: kibo-commerce-application-entitlement
- name: ApplicationSubscription
  property_count: 5
  slug: kibo-commerce-application-subscription
- name: ApplicationSummary
  property_count: 18
  slug: kibo-commerce-application-summary
- name: AutoAddDiscountTarget
  property_count: 3
  slug: kibo-commerce-auto-add-discount-target
- name: B2BAccount
  property_count: 23
  slug: kibo-commerce-b2-baccount
- name: B2BUser
  property_count: 13
  slug: kibo-commerce-b2-buser
- name: BatchJobItemResultSet
  property_count: 5
  slug: kibo-commerce-batch-job-item-result-set
- name: BatchJob
  property_count: 8
  slug: kibo-commerce-batch-job
- name: BatchJobSummaryCollection
  property_count: 5
  slug: kibo-commerce-batch-job-summary-collection
- name: BatchJobSummary
  property_count: 6
  slug: kibo-commerce-batch-job-summary
- name: CampaignResult
  property_count: 13
  slug: kibo-commerce-campaign-result
- name: CarrierConfiguration
  property_count: 8
  slug: kibo-commerce-carrier-configuration
- name: CarrierCredential
  property_count: 6
  slug: kibo-commerce-carrier-credential
- name: CarrierCredentialSet
  property_count: 6
  slug: kibo-commerce-carrier-credential-set
- name: CarrierDefinition
  property_count: 9
  slug: kibo-commerce-carrier-definition
- name: CartItem
  property_count: 54
  slug: kibo-commerce-cart-item
- name: Cart
  property_count: 47
  slug: kibo-commerce-cart
- name: CatalogAdminsAttribute
  property_count: 24
  slug: kibo-commerce-catalog-admins-attribute
- name: CatalogAdminsDiscount
  property_count: 36
  slug: kibo-commerce-catalog-admins-discount
- name: CatalogAdminsDiscountTarget
  property_count: 15
  slug: kibo-commerce-catalog-admins-discount-target
- name: CatalogAdminsProduct
  property_count: 44
  slug: kibo-commerce-catalog-admins-product
- name: CatalogRuntimesCategory
  property_count: 11
  slug: kibo-commerce-catalog-runtimes-category
- name: CatalogRuntimesProduct
  property_count: 51
  slug: kibo-commerce-catalog-runtimes-product
- name: CheckoutSettings
  property_count: 3
  slug: kibo-commerce-checkout-settings
- name: ConfiguredProduct
  property_count: 18
  slug: kibo-commerce-configured-product
- name: ContentHttpRequestMessage
  property_count: 8
  slug: kibo-commerce-content-http-request-message
- name: CreateReportRequest
  property_count: 4
  slug: kibo-commerce-create-report-request
- name: CustomDataListFilter
  property_count: 31
  slug: kibo-commerce-custom-data-list-filter
- name: CustomDataValueFilter
  property_count: 31
  slug: kibo-commerce-custom-data-value-filter
- name: CustomerAccount
  property_count: 27
  slug: kibo-commerce-customer-account
- name: CustomerAttribute2
  property_count: 22
  slug: kibo-commerce-customer-attribute2
- name: CustomerCredit
  property_count: 11
  slug: kibo-commerce-customer-credit
- name: CutoffTimeOverride
  property_count: 10
  slug: kibo-commerce-cutoff-time-override
- name: Delete Item Response
  property_count: 8
  slug: kibo-commerce-delete-item-response
- name: DocumentList
  property_count: 15
  slug: kibo-commerce-document-list
- name: DocumentListType
  property_count: 15
  slug: kibo-commerce-document-list-type
- name: Document
  property_count: 15
  slug: kibo-commerce-document
- name: DocumentType
  property_count: 8
  slug: kibo-commerce-document-type
- name: EntityContainerCollection
  property_count: 5
  slug: kibo-commerce-entity-container-collection
- name: EntityContainer
  property_count: 13
  slug: kibo-commerce-entity-container
- name: EntityListCollection
  property_count: 5
  slug: kibo-commerce-entity-list-collection
- name: EntityList
  property_count: 19
  slug: kibo-commerce-entity-list
- name: EntityModelOfShipment
  property_count: 118
  slug: kibo-commerce-entity-model-of-shipment
- name: EventCollection
  property_count: 5
  slug: kibo-commerce-event-collection
- name: EventDeliverySummaryCollection
  property_count: 5
  slug: kibo-commerce-event-delivery-summary-collection
- name: EventDeliverySummary
  property_count: 10
  slug: kibo-commerce-event-delivery-summary
- name: EventEvent
  property_count: 11
  slug: kibo-commerce-event-event
- name: ExportJob
  property_count: 17
  slug: kibo-commerce-export-job
- name: ExternalPaymentWorkflowDefinition
  property_count: 7
  slug: kibo-commerce-external-payment-workflow-definition
- name: FindDiscountsResponse
  property_count: 3
  slug: kibo-commerce-find-discounts-response
- name: FindItemDiscountsRequest
  property_count: 8
  slug: kibo-commerce-find-item-discounts-request
- name: Package
  property_count: 31
  slug: kibo-commerce-fulfillment-apipackage
- name: Shipment
  property_count: 117
  slug: kibo-commerce-fulfillment-apishipment
- name: FulfillmentInf
  property_count: 5
  slug: kibo-commerce-fulfillment-inf
- name: FulfillmentSettings
  property_count: 17
  slug: kibo-commerce-fulfillment-settings
- name: GeneralSettings
  property_count: 40
  slug: kibo-commerce-general-settings
- name: HandlingFeeRule
  property_count: 11
  slug: kibo-commerce-handling-fee-rule
- name: HeadlessAppRuntimeLogResponse
  property_count: 5
  slug: kibo-commerce-headless-app-runtime-log-response
- name: HistoryCollection
  property_count: 5
  slug: kibo-commerce-history-collection
- name: History
  property_count: 13
  slug: kibo-commerce-history
- name: HttpResponseMessage
  property_count: 8
  slug: kibo-commerce-http-response-message
- name: ImportJob
  property_count: 15
  slug: kibo-commerce-import-job
- name: Inventory Response
  property_count: 27
  slug: kibo-commerce-inventory-response
- name: ItemAuditDetailDto
  property_count: 35
  slug: kibo-commerce-item-audit-detail-dto
- name: Item
  property_count: 93
  slug: kibo-commerce-item
- name: Job Queue Response
  property_count: 14
  slug: kibo-commerce-job-queue-response
- name: ListViewCollection
  property_count: 5
  slug: kibo-commerce-list-view-collection
- name: ListView
  property_count: 7
  slug: kibo-commerce-list-view
- name: LocationAdminAttribute
  property_count: 25
  slug: kibo-commerce-location-admin-attribute
- name: LocationAttribute2
  property_count: 25
  slug: kibo-commerce-location-attribute2
- name: LocationCollection
  property_count: 5
  slug: kibo-commerce-location-collection
- name: LocationCriteriaSetFilter
  property_count: 33
  slug: kibo-commerce-location-criteria-set-filter
- name: LocationGroupConfiguration
  property_count: 41
  slug: kibo-commerce-location-group-configuration
- name: LocationResponse
  property_count: 19
  slug: kibo-commerce-location-response
- name: Location
  property_count: 31
  slug: kibo-commerce-location
- name: M_FetchFileConfig
  property_count: 36
  slug: kibo-commerce-m-fetch-file-config
- name: Order Item Information
  property_count: 25
  slug: kibo-commerce-order-item-information
- name: OrderItem
  property_count: 68
  slug: kibo-commerce-order-item
- name: OrderReservati
  property_count: 5
  slug: kibo-commerce-order-reservati
- name: Order
  property_count: 122
  slug: kibo-commerce-order
- name: OrderTaxContext
  property_count: 5
  slug: kibo-commerce-order-tax-context
- name: Package
  property_count: 53
  slug: kibo-commerce-package
- name: Payment
  property_count: 21
  slug: kibo-commerce-payment
- name: PricingRuntimeDiscount
  property_count: 35
  slug: kibo-commerce-pricing-runtime-discount
- name: ProductForIndexing
  property_count: 53
  slug: kibo-commerce-product-for-indexing
- name: ProductV1
  property_count: 42
  slug: kibo-commerce-product-v1
- name: ProductValidationSummary
  property_count: 22
  slug: kibo-commerce-product-validation-summary
- name: ProductVariation
  property_count: 16
  slug: kibo-commerce-product-variation
- name: PropertyType
  property_count: 10
  slug: kibo-commerce-property-type
- name: PurchaseOrderTransaction
  property_count: 15
  slug: kibo-commerce-purchase-order-transaction
- name: RateRequest
  property_count: 18
  slug: kibo-commerce-rate-request
- name: RatesResponse
  property_count: 4
  slug: kibo-commerce-rates-response
- name: RedactionReportResponse
  property_count: 13
  slug: kibo-commerce-redaction-report-response
- name: Reservati
  property_count: 18
  slug: kibo-commerce-reservati
- name: ReservationAggregateSummary
  property_count: 6
  slug: kibo-commerce-reservation-aggregate-summary
- name: ReservationCollecti
  property_count: 5
  slug: kibo-commerce-reservation-collecti
- name: ReservationItem
  property_count: 17
  slug: kibo-commerce-reservation-item
- name: ReturnItem
  property_count: 36
  slug: kibo-commerce-return-item
- name: ScenarioResponse
  property_count: 19
  slug: kibo-commerce-scenario-response
- name: ShipmentRequest
  property_count: 18
  slug: kibo-commerce-shipment-request
- name: ShipmentResponse
  property_count: 6
  slug: kibo-commerce-shipment-response
- name: ShipmentRuleFieldDto
  property_count: 13
  slug: kibo-commerce-shipment-rule-field-dto
- name: ShippingInclusionRule
  property_count: 6
  slug: kibo-commerce-shipping-inclusion-rule
- name: SiteShippingSettings
  property_count: 3
  slug: kibo-commerce-site-shipping-settings
- name: SubscriptionCollection
  property_count: 5
  slug: kibo-commerce-subscription-collection
- name: SubscriptionItem
  property_count: 57
  slug: kibo-commerce-subscription-item
- name: SubscriptionRuntimeSubscription
  property_count: 87
  slug: kibo-commerce-subscription-runtime-subscription
- name: SubscriptionSettings
  property_count: 12
  slug: kibo-commerce-subscription-settings
- name: TaxableOrder
  property_count: 21
  slug: kibo-commerce-taxable-order
- name: TransactionSet
  property_count: 33
  slug: kibo-commerce-transaction-set
- name: TransactionSet810
  property_count: 14
  slug: kibo-commerce-transaction-set810
- name: TransitTimesRequest
  property_count: 8
  slug: kibo-commerce-transit-times-request
- name: TransitTimesResponse
  property_count: 6
  slug: kibo-commerce-transit-times-response
- name: TranslatedShipment
  property_count: 6
  slug: kibo-commerce-translated-shipment
- name: UpsertScenarioRequest
  property_count: 16
  slug: kibo-commerce-upsert-scenario-request
- name: VendorDocument
  property_count: 10
  slug: kibo-commerce-vendor-document
- name: Vendor
  property_count: 14
  slug: kibo-commerce-vendor
- name: WishlistItem
  property_count: 54
  slug: kibo-commerce-wishlist-item
jsonld:
- class_count: 120
  name: Kibo Commerce Context
  property_count: 496
  slug: kibo-commerce-context
layout: provider
mcp_servers:
- description: 'Kibo publishes two hosted MCP servers: the Commerce MCP Server, a tenant-hosted HTTP endpoint at https://{host}/mcp/admin/{toolCategories?} exposing 500+ admin/runtime API operations filtered by tool '
  name: Kibo Commerce MCP servers
  slug: kibo-commerce-mcp-servers
modified: '2026-10-18'
name: Kibo Commerce
nav: Providers
network: true
overview: 'Kibo Commerce publishes 29 API contracts, indexed on the [APIs.io](https://apis.io/) network as 221 APIs, including Account Ranking Rule API, Address Validation API, Admin Auth Ticket API, and 218 more. Tagged areas include Company, Commerce, E-Commerce, Headless Commerce, and Order Management.


  The Kibo Commerce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kibo Commerce''s developer surface includes CLI, changelog, pricing, authentication, documentation, getting-started guide, engineering blog, and 51 more developer resources.'
plans:
- name: Kibo Commerce Plans Pricing
  plan_count: 6
  slug: kibo-commerce-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 9
  name: Kibo Commerce Rate Limits
  slug: kibo-commerce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Kibo Commerce API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 14
  slug: kibo-commerce-rules
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 64.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.84
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 66.7
    discoverability: 83.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.5
      total: 221
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/kibo-commerce/kibo-commerce-2026-11-03T134408.png
security:
- kind: authentication
  name: Kibo Commerce Authentication
  slug: kibo-commerce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kibo Commerce Domain Security
  slug: kibo-commerce-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: kibo-commerce
tags:
- Company
- Commerce
- E-Commerce
- Headless Commerce
- Order Management
- B2B
- Consumer
- Inventory
- Fulfillment
website: https://kibocommerce.com
---
