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
  band: agent-aware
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Incentivio describes an API-first, composable data platform that unifies guest data across POS, loyalty, app, web, and marketplace channels into a single persistent Guest ID, with reverse ETL to sync '
  name: Incentivio Connect Platform API
  slug: rest-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The admin-controller API from Incentivio — 10 operation(s) for admin-controller.
  name: Incentivio Admin Controller API
  phrasing_intents:
  - id: home_3
    intent: Update the home page
    question: How do I change the home page content?
  - id: home_2
    intent: Create the home page
    question: How do I set up the home page for the first time?
  - id: home_4
    intent: Delete the home page
    question: How do I remove the home page?
  - id: home_7
    intent: Get home page options
    question: What methods does the home page support?
  - id: home_6
    intent: Check the home page
    question: Is the home page up?
  - id: home_5
    intent: Patch the home page
    question: Can I partially update the home page?
  - id: userDomain
    intent: Get the user domain
    question: What is configured for the user domain?
  - id: userDomain_2
    intent: Update the user domain
    question: How do I change the user domain settings?
  phrasing_ops: 69
  slug: incentivio-admin-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The app-configuration-controller API from Incentivio — 1 operation(s) for app-configuration-controller.
  name: Incentivio App Configuration Controller API
  phrasing_intents:
  - id: getAppConfiguration
    intent: Get the app configuration
    question: What app configuration is set for my client?
  phrasing_ops: 1
  slug: incentivio-app-configuration-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The app-content-controller API from Incentivio — 1 operation(s) for app-content-controller.
  name: Incentivio App Content Controller API
  phrasing_intents:
  - id: retrieveCustomerAppContent
    intent: Get the app content shown to a customer
    question: What content does the app show a particular customer?
  phrasing_ops: 1
  slug: incentivio-app-content-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The app-home-config-controller API from Incentivio — 11 operation(s) for app-home-config-controller.
  name: Incentivio App Home Config Controller API
  phrasing_intents:
  - id: updatePreview
    intent: Preview a client app home background
    question: How do I preview a background image for a client's app home?
  - id: updateSchedule
    intent: Update a scheduled background
    question: How do I change the days a scheduled background runs?
  - id: deleteSchedule
    intent: Delete a scheduled background
    question: How do I remove a background schedule I no longer need?
  - id: stageDefaultBackground
    intent: Stage a default app home background
    question: How do I upload a default background image for the app home?
  - id: removeDefaultBackground
    intent: Remove the default app home background
    question: How do I clear the default background from the app home?
  - id: addSchedule
    intent: Add a scheduled background
    question: How do I schedule a background image to show on weekdays?
  - id: publishDefaultBackground
    intent: Publish the staged default background
    question: How do I make my staged default background live?
  - id: getAppHomeConfig
    intent: Get a client's app home config
    question: What background and schedule settings does a client have for their app home?
  phrasing_ops: 13
  slug: incentivio-app-home-config-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The bulk-image-upload-controller API from Incentivio — 3 operation(s) for bulk-image-upload-controller.
  name: Incentivio Bulk Image Upload Controller API
  phrasing_intents:
  - id: read
    intent: Get a bulk image upload
    question: What status and files does a bulk image upload have?
  - id: update
    intent: Update a bulk image upload
    question: How do I mark a bulk image upload as processed?
  - id: search_1
    intent: List bulk image uploads
    question: Which image uploads were created this month?
  - id: create
    intent: Start a bulk image upload
    question: How do I start a bulk upload of menu images?
  - id: process
    intent: Process a bulk image upload
    question: How do I kick off processing on an image upload?
  phrasing_ops: 5
  slug: incentivio-bulk-image-upload-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The campaign-controller API from Incentivio — 1 operation(s) for campaign-controller.
  name: Incentivio Campaign Controller API
  phrasing_intents:
  - id: findCampaignsByClientAndMerchantId
    intent: List a merchant's campaigns
    question: Which loyalty campaigns are running for a merchant?
  phrasing_ops: 1
  slug: incentivio-campaign-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The catalog-controller API from Incentivio — 7 operation(s) for catalog-controller.
  name: Incentivio Catalog Controller API
  phrasing_intents:
  - id: viewItemById
    intent: Get a catalog item
    question: How do I look up one item in a catalog by its ID?
  - id: getOutOfStockItemIdsByLocation
    intent: List out-of-stock item IDs at a store
    question: Which items are out of stock at a particular store location?
  - id: viewGroupById
    intent: Get a catalog group
    question: How do I read a catalog group's details for a specific date?
  - id: listCatalogs
    intent: List a store's catalog versions
    question: Which catalog versions exist for a store in a given language?
  - id: readCachedItem
    intent: Read a cached catalog item
    question: How do I read a cached item from a catalog by its ID?
  - id: retrieveCachedCatalogs
    intent: Retrieve cached catalog versions
    question: How do I fetch cached catalog versions for a store?
  - id: getCompressedCachedCatalog
    intent: Download a compressed cached catalog
    question: Can I download a compressed cached catalog for a store?
  phrasing_ops: 7
  slug: incentivio-catalog-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The client-admin-controller API from Incentivio — 13 operation(s) for client-admin-controller.
  name: Incentivio Client Admin Controller API
  phrasing_intents:
  - id: findAdminUser
    intent: Get an admin user
    question: How do I look up one admin user's details by ID?
  - id: updateAdminUser
    intent: Update an admin user
    question: How do I change an admin user's email or password?
  - id: deleteAdminUser
    intent: Delete an admin user
    question: How do I remove an admin user from a client?
  - id: incentivioAdminPasswordReset
    intent: Reset an admin password
    question: How do I reset an admin's password through the admin password reset endpoint?
  - id: searchAdminUser
    intent: Search admin users
    question: How do I find an admin user by email for a client?
  - id: createAdminUser
    intent: Create an admin user
    question: How do I add a new admin user to a client?
  - id: verifyAdminUserAccount
    intent: Verify an admin account
    question: How do I verify an admin user's account after they sign up?
  - id: updatePassword
    intent: Change an admin's password
    question: How do I change an admin's password using their old one?
  phrasing_ops: 16
  slug: incentivio-client-admin-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The client-config-controller API from Incentivio — 1 operation(s) for client-config-controller.
  name: Incentivio Client Config Controller API
  phrasing_intents:
  - id: findClientConfigReachStatus
    intent: Check whether a client config is reachable
    question: Is the client config for a given client reachable?
  phrasing_ops: 1
  slug: incentivio-client-config-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The client-configuration-controller API from Incentivio — 3 operation(s) for client-configuration-controller.
  name: Incentivio Client Configuration Controller API
  phrasing_intents:
  - id: getEmailConfig
    intent: Get the client's email configuration
    question: What email handler and from address is my client configured with?
  - id: updateEmailConfig
    intent: Update the client's email configuration
    question: How do I change the from address or reply-to on a client's emails?
  - id: verifyDomain
    intent: Verify an email domain
    question: How do I verify a domain so it can be used for sending?
  - id: createEmailDomain
    intent: Create an email domain for a client
    question: How do I add a new sending domain for a client?
  phrasing_ops: 4
  slug: incentivio-client-configuration-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The client-controller API from Incentivio — 3 operation(s) for client-controller.
  name: Incentivio Client Controller API
  phrasing_intents:
  - id: findStoresByClient
    intent: Find stores within a radius of a location
    question: Which stores are within a radius of a given latitude and longitude?
  - id: getAliasByClientId
    intent: Get a client's alias
    question: What alias is assigned to a client?
  - id: getClientIdByAlias
    intent: Look up a client id from its alias
    question: How do I find a client's id when I only have its alias?
  phrasing_ops: 3
  slug: incentivio-client-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The client-domain-controller API from Incentivio — 1 operation(s) for client-domain-controller.
  name: Incentivio Client Domain Controller API
  phrasing_intents:
  - id: getClientDomainByClientAlias
    intent: Look up a client domain by alias
    question: Which client domain does a given client alias point to?
  phrasing_ops: 1
  slug: incentivio-client-domain-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The client-email-template-controller API from Incentivio — 6 operation(s) for client-email-template-controller.
  name: Incentivio Client Email Template Controller API
  phrasing_intents:
  - id: getClientTemplate
    intent: Get a client email template
    question: How do I read the subject and body of an email template?
  - id: updateClientTemplate
    intent: Update a client email template
    question: How do I change the subject of an existing client email template?
  - id: deleteClientTemplate
    intent: Delete a client email template
    question: How do I delete a client email template?
  - id: searchClientTemplates
    intent: Search client email templates
    question: Which client templates are reusable?
  - id: createClientTemplate
    intent: Create a client email template
    question: How do I create a reusable client email template?
  - id: getOffersOrMessagesByTemplateId
    intent: List offers or messages using a template
    question: Which offers or messages use a given client template?
  - id: getTemplateTags
    intent: List tags for client email templates
    question: What tags are used on client email templates?
  - id: getEventBasedClientTemplate
    intent: Get an event-based client template
    question: How do I get the client template for a specific event?
  phrasing_ops: 9
  slug: incentivio-client-email-template-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The client-merchant-controller API from Incentivio — 6 operation(s) for client-merchant-controller.
  name: Incentivio Client Merchant Controller API
  phrasing_intents:
  - id: updateMerchant_1
    intent: Update a merchant's settings
    question: How do I change a merchant's processing time or payment gateway?
  - id: deleteMerchant_1
    intent: Delete a merchant
    question: How do I remove a merchant from a client?
  - id: searchMerchant
    intent: Search a client's merchants
    question: Which merchants does a client have?
  - id: createMerchant
    intent: Create a merchant
    question: How do I add a new merchant to a client?
  - id: isMerchantEditable
    intent: Check if a merchant is editable
    question: Can I still edit a merchant?
  - id: existsMerchant
    intent: Check if a merchant exists
    question: Does a merchant exist?
  - id: listMerchantByMerchantIds
    intent: Look up several merchants by ID
    question: Can I fetch several merchants at once by their IDs?
  - id: readMerchant
    intent: Get a merchant's settings
    question: What processing time and payment gateway does a merchant have?
  phrasing_ops: 8
  slug: incentivio-client-merchant-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The customer-report-controller API from Incentivio — 5 operation(s) for customer-report-controller.
  name: Incentivio Customer Report Controller API
  phrasing_intents:
  - id: downloadActiveCustomers
    intent: Download active customers
    question: How do I get a list of active customers for a client?
  - id: retrieveTotalSignUps
    intent: Count a client's sign-ups
    question: How many customers has a client signed up in total?
  - id: retrieveNewSignUpsForPreviousMonth
    intent: Count a client's sign-ups last month
    question: How many new customers did a client sign up last month?
  - id: retrieveNewSignUps
    intent: Count a client's sign-ups in a date range
    question: How many new customers did a client sign up between two dates?
  - id: customersDownload
    intent: Download a client's customers
    question: How do I download the full customer list for a client?
  phrasing_ops: 5
  slug: incentivio-customer-report-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The customer-segment-tag-controller API from Incentivio — 1 operation(s) for customer-segment-tag-controller.
  name: Incentivio Customer Segment Tag Controller API
  phrasing_intents:
  - id: findSegmentsByCustomer
    intent: List segments a customer belongs to
    question: Which customer segments does a given customer belong to?
  phrasing_ops: 1
  slug: incentivio-customer-segment-tag-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The customer-tag-and-rule-controller API from Incentivio — 4 operation(s) for customer-tag-and-rule-controller.
  name: Incentivio Customer Tag And Rule Controller API
  phrasing_intents:
  - id: findCustomerTagById
    intent: Look up a customer tag by id
    question: What type and values does a customer tag have?
  - id: updateCustomerTag
    intent: Rename or change a customer tag
    question: How do I rename a customer tag?
  - id: deleteCustomerTag
    intent: Delete a customer tag
    question: How do I remove a customer tag?
  - id: findPaginatedTagsAndRulesByClientId
    intent: List tags and rules for a client
    question: Which tags and rules exist for a client?
  - id: createCustomerTag
    intent: Create a customer tag
    question: How do I create a tag to group customers?
  - id: findTagsAndRulesByClientId
    intent: List client tags and rules
    question: Which tags and rules apply to a given client ID?
  - id: findCustomerTagTypesByClientId
    intent: List customer tag types for a client
    question: What tag types can a client use?
  phrasing_ops: 7
  slug: incentivio-customer-tag-and-rule-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The deliveries-by-location-report-controller API from Incentivio — 1 operation(s) for deliveries-by-location-report-controller.
  name: Incentivio Deliveries By Location Report Controller API
  phrasing_intents:
  - id: retrieveDeliveriesByLocationReport
    intent: Report deliveries by location
    question: How many deliveries went to each store location over a period?
  phrasing_ops: 1
  slug: incentivio-deliveries-by-location-report-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The delivery-address-controller API from Incentivio — 3 operation(s) for delivery-address-controller.
  name: Incentivio Delivery Address Controller API
  phrasing_intents:
  - id: addOrUpdateSingleDeliveryAddress
    intent: Save one delivery address
    question: How do I set a single delivery address for a user?
  - id: addOrUpdateMultipleDeliveryAddress
    intent: Save several delivery addresses
    question: Can I save a list of delivery addresses for a user at once?
  - id: getDeliveryAddressListByClientIdAndUserId
    intent: List a user's delivery addresses
    question: What delivery addresses are on file for a user?
  - id: deleteDeliveryAddressByIds
    intent: Delete delivery addresses
    question: How do I remove delivery addresses by id?
  phrasing_ops: 4
  slug: incentivio-delivery-address-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  conformant_ops: 0
  description: The dynamic-env-controller API from Incentivio — 1 operation(s) for dynamic-env-controller.
  name: Incentivio Dynamic Env Controller API
  phrasing_intents:
  - id: getDynamicEnvList
    intent: List dynamic environments
    question: Which dynamic environments are configured?
  - id: saveDynamicEnv
    intent: Create or update a dynamic environment
    question: How do I add a dynamic environment?
  - id: deleteDynamicEnv
    intent: Delete a dynamic environment
    question: How do I remove a dynamic environment?
  phrasing_ops: 3
  slug: incentivio-dynamic-env-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The email-pulse-controller API from Incentivio — 8 operation(s) for email-pulse-controller.
  name: Incentivio Email Pulse Controller API
  phrasing_intents:
  - id: getDataGridCsv
    intent: Export an email Pulse report as CSV
    question: Can I download the Pulse email report as a CSV for a date range?
  - id: getOpened
    intent: Get email opens for a Pulse report
    question: How many recipients opened the emails in a Pulse report?
  - id: getDataGrid
    intent: List email Pulse report rows
    question: What are the individual email sends in a Pulse report?
  - id: getEmailPulseCards
    intent: Get Pulse email summary cards
    question: What are the summary cards for a Pulse email report?
  - id: getBounced
    intent: Get bounced emails from a Pulse report
    question: Which emails bounced in a Pulse report?
  - id: getOverviewTrends
    intent: Get Pulse email trends overview
    question: What are the overall email trends in Pulse?
  - id: getOffers
    intent: List offers used in Pulse emails
    question: Which offers have been sent in Pulse emails?
  - id: getMessages
    intent: List messages used in Pulse emails
    question: Which messages have been sent in Pulse emails?
  phrasing_ops: 8
  slug: incentivio-email-pulse-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The external-link-controller API from Incentivio — 1 operation(s) for external-link-controller.
  name: Incentivio External Link Controller API
  phrasing_intents:
  - id: getExternalLinksList
    intent: List external links
    question: Which external links are configured for a given type?
  phrasing_ops: 1
  slug: incentivio-external-link-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The file-controller API from Incentivio — 4 operation(s) for file-controller.
  name: Incentivio File Controller API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file to a client's media
    question: How do I upload a photo or video to a client's media?
  - id: retrieveFile
    intent: Download a client's uploaded file
    question: How do I download a file a client uploaded?
  - id: deleteFile
    intent: Delete a client's uploaded file
    question: How do I delete a file a client uploaded?
  - id: postClientsByClientidMedia
    intent: Upload a file to a client's media
    question: How do I upload a file to a client's media through the clients endpoint?
  phrasing_ops: 4
  slug: incentivio-file-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The fund-transfer-config-controller API from Incentivio — 3 operation(s) for fund-transfer-config-controller.
  name: Incentivio Fund Transfer Config Controller API
  phrasing_intents:
  - id: updatePoolAccountFundTransferConfig
    intent: Activate or deactivate the pool account fund transfer
    question: How do I turn on ACH transfers for the gift card pool account?
  - id: updateLocationFundTransferConfig
    intent: Activate or deactivate fund transfer for a location
    question: How do I enable ACH transfers for one location?
  - id: retrieveFundTransferConfig_1
    intent: Get the fund transfer config
    question: What is the current fund transfer config?
  phrasing_ops: 3
  slug: incentivio-fund-transfer-config-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The fund-transfer-controller API from Incentivio — 3 operation(s) for fund-transfer-controller.
  name: Incentivio Fund Transfer Controller API
  phrasing_intents:
  - id: cancelTransfer
    intent: Cancel an ACH transfer
    question: Can I stop an ACH transfer that is still pending?
  - id: retrieveFundTransferConfig
    intent: Get the fund transfer config
    question: What ACH locations are set up for fund transfers?
  - id: createOrUpdateFundTransferConfig
    intent: Set up or update fund transfer locations
    question: How do I set which ACH locations receive fund transfers?
  - id: retrieveTransferHistory
    intent: List fund transfer history for a location
    question: Which fund transfers have gone through at a location?
  phrasing_ops: 4
  slug: incentivio-fund-transfer-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The gift-card-ach-controller API from Incentivio — 13 operation(s) for gift-card-ach-controller.
  name: Incentivio Gift Card Ach Controller API
  phrasing_intents:
  - id: retrieveACHLocationsForAdmin
    intent: List ACH locations for the admin
    question: Which ACH locations are set up for my gift card program?
  - id: updateLocation_1
    intent: Update ACH locations for a merchant
    question: How do I update the ACH locations for a merchant?
  - id: retrieveLocationsByACHLocationIDs
    intent: Look up ACH locations by ID
    question: Can I fetch ACH locations using their IDs?
  - id: updateFundingAccount
    intent: Set a location's funding account
    question: How do I change the funding account for an ACH location?
  - id: retryVerification
    intent: Retry ACH verification for a location
    question: Can I retry ACH verification for a location?
  - id: retrieveClientToken
    intent: Get a client token for ACH
    question: How do I get a client token for ACH onboarding?
  - id: updateLocationStatus
    intent: Change an ACH location's status
    question: How do I change the status of an ACH location?
  - id: verifyMicroDeposits
    intent: Confirm a funding account with micro deposits
    question: How do I confirm a bank account by its micro deposits?
  phrasing_ops: 15
  slug: incentivio-gift-card-ach-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The gift-card-balance-report-controller API from Incentivio — 2 operation(s) for gift-card-balance-report-controller.
  name: Incentivio Gift Card Balance Report Controller API
  phrasing_intents:
  - id: generateBalanceReport
    intent: Generate a gift card balance report
    question: How do I pull a gift card balance report for a client as of a liability date?
  - id: exportGiftCardBalanceReport
    intent: Export a gift card balance report
    question: Can I export a client's gift card balance report as a file?
  phrasing_ops: 2
  slug: incentivio-gift-card-balance-report-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The gift-card-client-onboard-controller API from Incentivio — 6 operation(s) for gift-card-client-onboard-controller.
  name: Incentivio Gift Card Client Onboard Controller API
  phrasing_intents:
  - id: updateGiftCardLocationConfig
    intent: Update a gift card location's settings
    question: How do I change the gift card settings for one location?
  - id: updateGiftCardClientConfig
    intent: Update a client's gift card settings
    question: How do I change the gift card provider or security code settings for a client?
  - id: getGiftCardLocationConfig
    intent: Get a gift card location's settings
    question: What gift card settings are configured for a location?
  - id: getGiftCardProviders
    intent: List gift card providers
    question: Which gift card providers can I use?
  - id: getGiftCardLocationsConfig
    intent: List gift card locations' configs
    question: What gift card settings are configured across all locations?
  - id: getGiftCardClientConfig
    intent: Get a gift card client's settings
    question: What gift card settings does a client have?
  phrasing_ops: 6
  slug: incentivio-gift-card-client-onboard-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The gift-card-controller API from Incentivio — 25 operation(s) for gift-card-controller.
  name: Incentivio Gift Card Controller API
  phrasing_intents:
  - id: importGiftCards
    intent: Import gift cards from a file
    question: How do I bulk import a CSV of gift cards?
  - id: removeGiftCards
    intent: Remove gift cards from a batch
    question: How do I remove gift cards that were imported in a batch?
  - id: createCard
    intent: Create a gift card
    question: How do I create a new gift card for a recipient?
  - id: resetBalanceGiftCard
    intent: Reset a gift card's balance
    question: How do I zero out a gift card's balance?
  - id: resendEmail
    intent: Resend a gift card email
    question: How do I resend the gift card email to the recipient?
  - id: removeValueFromGiftCard
    intent: Remove value from a gift card
    question: How do I take money off a gift card?
  - id: deactivateGiftCard
    intent: Deactivate a gift card
    question: How do I deactivate a lost gift card?
  - id: addValueToGiftCard
    intent: Add value to a gift card
    question: How do I reload a gift card with more money?
  phrasing_ops: 25
  slug: incentivio-gift-card-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The gift-card-payment-controller API from Incentivio — 4 operation(s) for gift-card-payment-controller.
  name: Incentivio Gift Card Payment Controller API
  phrasing_intents:
  - id: purchaseAndEmailGiftCardPreparePayment
    intent: Prepare a payment to email a gift card
    question: How do I email a gift card to someone with a payment?
  - id: addValueToGiftCardPreparePayment
    intent: Prepare a payment to add value to a gift card
    question: How do I top up an existing gift card?
  - id: purchaseECardPreparePayment
    intent: Prepare a payment to purchase an e-card
    question: How do I buy an e-card for a customer?
  - id: checkTxPaymentStatus
    intent: Check a gift card transaction's payment status
    question: Has the payment for a gift card transaction gone through?
  phrasing_ops: 4
  slug: incentivio-gift-card-payment-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The gift-card-report-controller API from Incentivio — 3 operation(s) for gift-card-report-controller.
  name: Incentivio Gift Card Report Controller API
  phrasing_intents:
  - id: getGiftCardPoolSummaryReport
    intent: Summarize a gift card pool
    question: How many gift cards were issued and redeemed in a gift card pool?
  - id: downloadGiftCardPoolSummaryAsCSV2
    intent: Download a gift card pool summary as CSV
    question: Can I download a gift card pool summary as a CSV file?
  - id: downloadGiftCardPoolSummaryAsCSVS3Url
    intent: Get a link to a gift card pool summary CSV
    question: Can I get a presigned S3 URL for a gift card pool summary CSV?
  phrasing_ops: 3
  slug: incentivio-gift-card-report-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The group-controller API from Incentivio — 7 operation(s) for group-controller.
  name: Incentivio Group Controller API
  phrasing_intents:
  - id: listGroupsByCatalogId
    intent: List groups in a catalog
    question: Which groups are available in a given catalog?
  - id: addOrUpdateGroup
    intent: Add or update a group
    question: How do I create a new group for a merchant?
  - id: patchGroups
    intent: Patch several groups at once
    question: Can I change a field on many groups in one request?
  - id: listGroups
    intent: List groups with a POST body filter
    question: Can I list groups using a POST body filter?
  - id: deleteGroups
    intent: Delete groups by POST body
    question: Is there a POST endpoint to delete groups by ID?
  - id: viewGroupById
    intent: View a group by ID
    question: What items and settings does a group contain?
  - id: downloadGroupsCSV
    intent: Download groups as CSV
    question: Can I export all groups to CSV?
  - id: getGroupByDisplayInfoTitleForAdmin
    intent: Find a group by its display info title
    question: How do I find a group by its display info title?
  phrasing_ops: 9
  slug: incentivio-group-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The guest-journey-controller API from Incentivio — 6 operation(s) for guest-journey-controller.
  name: Incentivio Guest Journey Controller API
  phrasing_intents:
  - id: viewGuestJourney
    intent: View a guest's journey
    question: What has a guest done on the journey so far?
  - id: viewGuestSummary
    intent: View a guest journey summary
    question: How many guests have we engaged with?
  - id: viewGuestRevenueSummary
    intent: View guest revenue
    question: How much revenue have guests generated?
  - id: viewGuestCountSummary
    intent: View guest count
    question: How many guests have we had?
  - id: viewGuestRevenueSummaryByStore
    intent: Get total guest revenue per store
    question: How much revenue did guests bring in at each store?
  - id: viewGuestCountSummaryByStore
    intent: Count guests by store
    question: How many guests visited each store?
  phrasing_ops: 6
  slug: incentivio-guest-journey-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The guest-journey-report-controller API from Incentivio — 1 operation(s) for guest-journey-report-controller.
  name: Incentivio Guest Journey Report Controller API
  phrasing_intents:
  - id: exportGuestJourneyAnalysis
    intent: Export guest journey analysis
    question: Can I export guest journey analysis for a date range?
  phrasing_ops: 1
  slug: incentivio-guest-journey-report-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The guest-order-verification-controller API from Incentivio — 2 operation(s) for guest-order-verification-controller.
  name: Incentivio Guest Order Verification Controller API
  phrasing_intents:
  - id: validateGuestOrderVerificationCode
    intent: Validate a guest's order verification code
    question: How do I confirm a guest's verification code for an order?
  - id: sendGuestOrderVerificationCode
    intent: Send a verification code to a guest
    question: How do I send a verification code to a guest who ordered as a guest?
  phrasing_ops: 2
  slug: incentivio-guest-order-verification-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The home-controller API from Incentivio — 2 operation(s) for home-controller.
  name: Incentivio Home Controller API
  phrasing_intents:
  - id: home
    intent: Open the home controller dashboard
    question: How do I open the home controller dashboard?
  - id: home_1
    intent: Open the home controller root page
    question: How do I open the root page of the home controller?
  phrasing_ops: 2
  slug: incentivio-home-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The im-here-controller API from Incentivio — 2 operation(s) for im-here-controller.
  name: Incentivio Im Here Controller API
  phrasing_intents:
  - id: markAnOrderImHere
    intent: Mark an order as scanned in
    question: How do I mark an order as scanned in at the store?
  - id: markAnOrderImHere_1
    intent: Mark an order as scanned in
    question: How do I mark an order scanned in by its ID?
  phrasing_ops: 2
  slug: incentivio-im-here-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The item-controller API from Incentivio — 9 operation(s) for item-controller.
  name: Incentivio Item Controller API
  phrasing_intents:
  - id: addOrUpdateItem
    intent: Add or update a catalog item
    question: How do I add a new product to the catalog with its price and display rank?
  - id: patchItems
    intent: Update several items at once
    question: Can I change a field on many items in one call?
  - id: listItems
    intent: List catalog items
    question: Which items are in the catalog for a given client?
  - id: deleteItems
    intent: Delete several items
    question: Can I remove multiple items from the catalog at once?
  - id: patchItem
    intent: Update an item
    question: How do I change an item's price or name?
  - id: listItemByGroupAndTimeForAdmin
    intent: List items in a group for an admin
    question: Which items belong to a group and catalog?
  - id: viewItemByIdForAdmin
    intent: View an item by ID for an admin
    question: How do I see one item's details as an admin?
  - id: downloadItemsCSV
    intent: Download the item catalog as CSV
    question: Can I export the whole item catalog to a CSV file?
  phrasing_ops: 10
  slug: incentivio-item-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The job-status-controller API from Incentivio — 1 operation(s) for job-status-controller.
  name: Incentivio Job Status Controller API
  phrasing_intents:
  - id: getCurrentJobStatuses
    intent: Get the status of all report jobs
    question: Which of my report jobs are still running?
  phrasing_ops: 1
  slug: incentivio-job-status-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The location-controller API from Incentivio — 8 operation(s) for location-controller.
  name: Incentivio Location Controller API
  phrasing_intents:
  - id: getLocationById_1
    intent: Get a location by ID
    question: How do I look up a location's details when I know its ID?
  - id: updateLocation
    intent: Update a location's settings
    question: How do I change a location's delivery radius or order hours?
  - id: deleteLocation
    intent: Delete a location
    question: How do I permanently remove a location?
  - id: patchLocation
    intent: Update a store location
    question: How do I change a store's details through the location controller?
  - id: addLocation
    intent: Add a new location
    question: How do I add a new store location to the ordering service?
  - id: patchLocationOrderingSettingsForAdmin
    intent: Update a location's ordering settings
    question: How do I change a location's ordering settings through the admin API?
  - id: findAllLocations
    intent: List a merchant's locations
    question: Which locations belong to a given merchant?
  - id: findAllLocationsByClient
    intent: List all locations for a client
    question: How do I get every location across all merchants for one client?
  phrasing_ops: 11
  slug: incentivio-location-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The loyalty-controller API from Incentivio — 7 operation(s) for loyalty-controller.
  name: Incentivio Loyalty Controller API
  phrasing_intents:
  - id: viewLoyalAccountHistory
    intent: View a loyalty account's transaction history
    question: How has a member's loyalty account been used over time?
  - id: viewLoyaltyAccount
    intent: View a loyalty account
    question: What are the points and tier of a loyalty account?
  - id: upsertLoyaltyAccountExternalId
    intent: Link an external ID to a loyalty account
    question: How do I tie a loyalty account to an ID from my own system?
  - id: upsertLoyaltyCardId
    intent: Link a loyalty card ID to a loyalty account
    question: How do I record the physical card a member uses for loyalty?
  - id: findLoyaltyPointsSummary
    intent: Get a summary of loyalty points
    question: How many loyalty points do I have across all accounts?
  - id: getNextExpiringLoyaltyPoints
    intent: Find the next loyalty points to expire
    question: Which loyalty points will expire next?
  - id: getExpiringLoyaltyPoints
    intent: List loyalty points expiring within a date range
    question: Which loyalty points are about to expire?
  - id: getLoyaltyaccountsAccounthistory
    intent: View loyalty account history across accounts
    question: How do I see the transaction history of all loyalty accounts?
  phrasing_ops: 8
  slug: incentivio-loyalty-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The loyalty-report-controller API from Incentivio — 18 operation(s) for loyalty-report-controller.
  name: Incentivio Loyalty Report Controller API
  phrasing_intents:
  - id: getLoyaltyReportOfferTrendsCSV
    intent: Export offer trend data as CSV
    question: How do I download a CSV of offer trends for certain stores?
  - id: getLoyaltyReportOfferPerformanceCSV
    intent: Export offer performance for a client
    question: How do I export offer performance as a CSV for a client?
  - id: getLoyaltyReportLocationTrendsCSV
    intent: Export location trend data as CSV
    question: How do I download a CSV of store trends?
  - id: getLoyaltyReportLocationPerformanceCSV
    intent: Export store performance for a client
    question: Can I export location performance data for a client over a date range?
  - id: getLoyaltyReportOffersTrendsPage
    intent: Get a page of offer trend data
    question: How do I page through offer trend data for a date range?
  - id: getLoyaltyReportOfferPerformanceSummary
    intent: Get a summary of offer performance
    question: How do I get a summary of how offers performed?
  - id: getLoyaltyReportOfferPerformanceData
    intent: Get paginated offer performance data
    question: How do I page through detailed offer performance data?
  - id: getLoyaltyReportLocationsTrendsPage
    intent: Get a page of location trend data
    question: How do I page through store trend data?
  phrasing_ops: 18
  slug: incentivio-loyalty-report-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The media-file-controller API from Incentivio — 1 operation(s) for media-file-controller.
  name: Incentivio Media File Controller API
  phrasing_intents:
  - id: presignedUrlsClient
    intent: Get presigned URLs for media files
    question: How do I upload a media file to a presigned URL?
  phrasing_ops: 1
  slug: incentivio-media-file-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The menu-import-controller API from Incentivio — 8 operation(s) for menu-import-controller.
  name: Incentivio Menu Import Controller API
  phrasing_intents:
  - id: runAllImports
    intent: Run menu imports across all locations
    question: How do I kick off menu imports for every location at once?
  - id: runFullImport
    intent: Run a full menu import for one location
    question: How do I force a full menu import for a single location?
  - id: markMenuImportFailed
    intent: Mark a menu import as failed
    question: How do I record that a menu import failed?
  - id: requestMenuImport
    intent: Request a menu import for a location
    question: How do I request a menu import for a location?
  - id: viewExternalLocationCatalogs
    intent: View an external catalog for a location
    question: What menu items does an external connector return for a location?
  - id: retrieveMostRecentMenuImports
    intent: List a merchant's most recent menu imports
    question: What were the most recent menu imports for a merchant?
  - id: retrievePastMenuImports
    intent: List past menu imports for a location
    question: What menu imports has a location had in the past?
  - id: executeMenuImport
    intent: Execute a menu import request
    question: How do I run a menu import request for a client?
  phrasing_ops: 8
  slug: incentivio-menu-import-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The menu-intelligence-controller API from Incentivio — 4 operation(s) for menu-intelligence-controller.
  name: Incentivio Menu Intelligence Controller API
  phrasing_intents:
  - id: getMenuIntelligenceLocations
    intent: List locations for menu intelligence
    question: Which restaurant locations have menu intelligence data?
  - id: getMenuIntelligenceItemMetrics
    intent: Get menu item metrics for a location
    question: How do I get menu item performance metrics for one location?
  - id: getMenuIntelligenceItemMetricsCSVString
    intent: Export menu item metrics as CSV
    question: Can I download menu item metrics as a CSV file?
  - id: getMenuIntelligenceGroups
    intent: List menu intelligence groups
    question: What menu intelligence groups exist?
  phrasing_ops: 4
  slug: incentivio-menu-intelligence-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The menu-search-pass-through-controller API from Incentivio — 2 operation(s) for menu-search-pass-through-controller.
  name: Incentivio Menu Search Pass Through Controller API
  phrasing_intents:
  - id: search
    intent: Search menu items
    question: Can I search menu items by item type and status?
  - id: searchLocations
    intent: Find locations serving a product type
    question: Which locations serve a given product type?
  phrasing_ops: 2
  slug: incentivio-menu-search-pass-through-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The merchant-controller API from Incentivio — 2 operation(s) for merchant-controller.
  name: Incentivio Merchant Controller API
  phrasing_intents:
  - id: getLocationById
    intent: Get a merchant's ordering location
    question: What are the ordering settings for a merchant?
  - id: updateMerchant
    intent: Update a merchant's ordering location
    question: How do I change a merchant's processing times or payment gateway?
  - id: deleteMerchant
    intent: Delete a merchant's ordering location
    question: How do I remove a merchant from the ordering service?
  - id: addMerchant
    intent: Add a merchant to the ordering service
    question: How do I onboard a new merchant into the ordering service?
  phrasing_ops: 4
  slug: incentivio-merchant-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The message-controller API from Incentivio — 5 operation(s) for message-controller.
  name: Incentivio Message Controller API
  phrasing_intents:
  - id: distributeActivityMessages
    intent: Distribute activity-based messages
    question: How do I push activity messages to a user's app?
  - id: updateDistributedMessageStatus
    intent: Update a distributed message's status
    question: How do I mark a distributed message as delivered?
  - id: findMessage
    intent: Get a message by ID
    question: How do I fetch a single message by its ID?
  - id: getDistributedMessage
    intent: Get a distributed message
    question: How do I check the status of a message I distributed?
  - id: findAppMessages
    intent: List a merchant's app messages
    question: Which app messages are waiting for a merchant?
  phrasing_ops: 5
  slug: incentivio-message-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The ml-controller API from Incentivio — 7 operation(s) for ml-controller.
  name: Incentivio Ml Controller API
  phrasing_intents:
  - id: deleteRecommendationRule
    intent: Delete a recommendation rule
    question: How do I remove a recommendation rule for a client?
  - id: createRecommendationRules
    intent: Create recommendation rules
    question: How do I add a batch of recommendation rules for a client?
  - id: updateLocations
    intent: Update a client's recommendation locations
    question: How do I change the locations a client's recommendations are shown in?
  - id: changeItemCategory
    intent: Move an item to a new category
    question: How do I reclassify an item from one category to another?
  - id: updateConfiguration
    intent: Update a client's recommendation configuration
    question: How do I change how many main, side and beverage items a client gets recommended?
  - id: startTrainingProcess
    intent: Start training a client's recommendation model
    question: How do I kick off training for a client's recommendation model?
  - id: routeMLRequest
    intent: Route an ML request to the recommendation portal
    question: How do I send a generic ML request to the recommendation portal?
  - id: routeMLRequest_2
    intent: Route an ML request to the recommendation portal (PUT)
    question: Can I send a PUT ML request to the recommendation portal?
  phrasing_ops: 20
  slug: incentivio-ml-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The multilingual-message-controller API from Incentivio — 1 operation(s) for multilingual-message-controller.
  name: Incentivio Multilingual Message Controller API
  phrasing_intents:
  - id: getAppDisplayMessage
    intent: Get the app display message for a client
    question: What text is shown on the app screen for a client?
  phrasing_ops: 1
  slug: incentivio-multilingual-message-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The offer-distribution-controller API from Incentivio — 2 operation(s) for offer-distribution-controller.
  name: Incentivio Offer Distribution Controller API
  phrasing_intents:
  - id: distributeSynchronousActivityOffer
    intent: Distribute a synchronous activity offer
    question: How do I push a synchronous activity offer to a user?
  - id: markTheDistributedOfferAsDeleted
    intent: Delete a distributed offer
    question: How do I delete an offer I already distributed to a user?
  phrasing_ops: 2
  slug: incentivio-offer-distribution-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The offers-controller API from Incentivio — 11 operation(s) for offers-controller.
  name: Incentivio Offers Controller API
  phrasing_intents:
  - id: redeemById
    intent: Redeem an offer by its id
    question: How do I redeem an offer when I have its id?
  - id: deleteOffer
    intent: Delete an offer
    question: How do I delete an offer from a merchant?
  - id: postRedeemofferbyid
    intent: Redeem an offer by id (legacy endpoint)
    question: Is there an older endpoint that redeems an offer by id?
  - id: processQRCode
    intent: Process a QR code for an offer
    question: How do I redeem an offer by scanning its QR code?
  - id: getOffersBasedOnUserActivity
    intent: Get offers based on user activity
    question: What offers would a user get based on their recent activity?
  - id: getActivityBasedContent
    intent: Get activity-based content
    question: What activity-based content is available for a user?
  - id: updateDistributedOfferStatus
    intent: Update a distributed offer's status
    question: How do I mark a distributed offer as redeemed?
  - id: getOffer
    intent: Get an offer
    question: What are the details of a specific offer?
  phrasing_ops: 11
  slug: incentivio-offers-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The offers-report-controller API from Incentivio — 2 operation(s) for offers-report-controller.
  name: Incentivio Offers Report Controller API
  phrasing_intents:
  - id: exportOfferPerformanceReport
    intent: Export an offer performance report
    question: How do I export offer performance data for a date range?
  - id: retrieveOfferPerformanceReport
    intent: Get an offer performance report
    question: What are the offer performance numbers for a client?
  phrasing_ops: 2
  slug: incentivio-offers-report-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The order-availability-controller API from Incentivio — 3 operation(s) for order-availability-controller.
  name: Incentivio Order Availability Controller API
  phrasing_intents:
  - id: oldGetOrderAvailability
    intent: Check order availability at a location
    question: Can I check whether an order is available at a location for a given address?
  - id: newGetOrderAvailability
    intent: Check order availability with a preset order ID
    question: Can I check order availability using a preset order configuration ID?
  - id: calculateAsapDuration
    intent: Estimate ASAP order duration
    question: How long would an ASAP order take at a location?
  - id: isWithinDeliveryRadius
    intent: Check if a location is in the delivery radius
    question: Is a location within the delivery radius for a given latitude?
  phrasing_ops: 4
  slug: incentivio-order-availability-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The order-controller API from Incentivio — 26 operation(s) for order-controller.
  name: Incentivio Order Controller API
  phrasing_intents:
  - id: updateAuditEvent
    intent: Resolve an order audit event
    question: How do I mark an audit event on an order as resolved?
  - id: addOrUpdateCatalog
    intent: Add or update a catalog
    question: How do I create a new catalog for a merchant?
  - id: patchCatalogs
    intent: Patch several catalogs at once
    question: Can I change a field on many catalogs in one request?
  - id: adminOrdersForLastFiveMins
    intent: List admin orders received in the last five minutes
    question: Which orders have been received by admin in the last five minutes?
  - id: getOrderNotifications
    intent: Get notifications sent on an order
    question: What notifications have been sent for an order?
  - id: sendOrderNotification
    intent: Send a notification to a customer about an order
    question: How do I notify a customer that their order is ready?
  - id: cancelOrder
    intent: Cancel an order
    question: How do I cancel an order that hasn't been fulfilled yet?
  - id: exportDailySalesReportForAdmin
    intent: Export a daily sales report for admin
    question: Can an admin export daily sales for a date range?
  phrasing_ops: 29
  slug: incentivio-order-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The order-item-controller API from Incentivio — 5 operation(s) for order-item-controller.
  name: Incentivio Order Item Controller API
  phrasing_intents:
  - id: updateOrderItem
    intent: Update an item in an order
    question: How do I change the quantity or details of an item already in an order?
  - id: addOrderItem
    intent: Add one item to an order
    question: How do I add a single product to an order?
  - id: addOrderItemList
    intent: Add several items to an order
    question: How do I bulk add multiple items to an order at once?
  - id: getOrderItemPrice
    intent: Get the price of an item in an order
    question: What will an item cost in my order before I add it?
  - id: deleteOrderItem
    intent: Remove an item from an order
    question: How do I remove a single item from an order?
  phrasing_ops: 5
  slug: incentivio-order-item-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The order-offers-controller API from Incentivio — 5 operation(s) for order-offers-controller.
  name: Incentivio Order Offers Controller API
  phrasing_intents:
  - id: removeDiscount
    intent: Remove a discount from an order
    question: How do I take a discount off a customer's order?
  - id: applyDiscount
    intent: Apply a discount to an order
    question: How do I apply a points discount to an order?
  - id: getOrderOfferList
    intent: List offers available for an order
    question: What offers are available for an order at a location?
  - id: applyOfferOnNextVisit
    intent: Apply an offer for the next visit
    question: How do I apply an offer to a guest's next visit?
  - id: disableNextVisitOffers
    intent: Turn off next-visit offers
    question: How do I stop offering discounts on a guest's next visit?
  phrasing_ops: 5
  slug: incentivio-order-offers-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The order-payment-controller API from Incentivio — 6 operation(s) for order-payment-controller.
  name: Incentivio Order Payment Controller API
  phrasing_intents:
  - id: prepareOrderPayment
    intent: Prepare a paying guest's order payment
    question: How do I prepare a paying guest's order for payment?
  - id: prepareGuestOrderPayment
    intent: Prepare a guest payment for an order
    question: How do I collect a credit card for a guest placing an order at the counter?
  - id: makeOrderPayment
    intent: Charge a paying guest's order
    question: How do I charge a paying guest's order?
  - id: makeGuestOrderPayment
    intent: Charge a guest's order
    question: How do I actually charge the card on a guest order?
  - id: initOrder
    intent: Initialize an order payment
    question: How do I initialize an order payment?
  - id: checkOrderPaymentStatus
    intent: Check an order's payment status
    question: Has a guest's order been paid yet?
  phrasing_ops: 6
  slug: incentivio-order-payment-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The package-controller API from Incentivio — 2 operation(s) for package-controller.
  name: Incentivio Package Controller API
  phrasing_intents:
  - id: listPackagesByClientId
    intent: List packages for a client
    question: Which packages are available to a client?
  - id: addOrUpdatePackage_1
    intent: Add or update a package
    question: How do I add a package to a client's catalog?
  - id: viewPackageById
    intent: View a package
    question: What items and price does a package include?
  - id: deletePackage
    intent: Delete a package
    question: How do I remove a package from a client's catalog?
  phrasing_ops: 4
  slug: incentivio-package-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The passwordless-auth-controller API from Incentivio — 2 operation(s) for passwordless-auth-controller.
  name: Incentivio Passwordless Auth Controller API
  phrasing_intents:
  - id: completeProfile
    intent: Complete a user's profile
    question: How do I finish setting up a user's profile with their email and phone?
  - id: authInit
    intent: Start a passwordless login
    question: How do I start a passwordless login for a user?
  phrasing_ops: 2
  slug: incentivio-passwordless-auth-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The payments-controller API from Incentivio — 2 operation(s) for payments-controller.
  name: Incentivio Payments Controller API
  phrasing_intents:
  - id: uploadFileToStripe
    intent: Upload a file to a dispute
    question: How do I attach evidence to a Stripe charge dispute?
  - id: service
    intent: Check the payments controller health
    question: Is the payments controller up?
  - id: service_2
    intent: Update payments controller settings
    question: Can I change the payments controller configuration?
  - id: service_1
    intent: Create a payment with the payments controller
    question: How do I create a payment through the payments controller?
  - id: service_3
    intent: Delete a payment with the payments controller
    question: Can I cancel a payment through the payments controller?
  - id: service_6
    intent: Get the payments controller's allowed methods
    question: Which HTTP methods does the payments controller accept?
  - id: service_5
    intent: Check the payments controller exists
    question: Can I confirm the payments controller is reachable with a HEAD request?
  - id: service_4
    intent: Patch payments controller settings
    question: Can I partially update the payments controller configuration?
  phrasing_ops: 8
  slug: incentivio-payments-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The persona-controller API from Incentivio — 1 operation(s) for persona-controller.
  name: Incentivio Persona Controller API
  phrasing_intents:
  - id: personaDataSource
    intent: Get a merchant's persona data source
    question: Which persona data source does a merchant use?
  phrasing_ops: 1
  slug: incentivio-persona-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The preset-order-controller API from Incentivio — 3 operation(s) for preset-order-controller.
  name: Incentivio Preset Order Controller API
  phrasing_intents:
  - id: getPresetOrderConfig
    intent: Get a preset order configuration
    question: What items and charges are in a preset order config?
  - id: updatePresetOrderConfig
    intent: Update a preset order configuration
    question: Can I change the items or charges in a preset order config?
  - id: deletePresetOrderConfig
    intent: Delete a preset order configuration
    question: Can I delete a preset order config I no longer use?
  - id: listPresetOrderConfig
    intent: List preset order configurations
    question: Which preset order configs exist for a client?
  - id: createPresetOrderConfig
    intent: Create a preset order configuration
    question: How do I save a reusable order config with items and charges?
  - id: getPresetOrder
    intent: Get a preset order by code
    question: What does a preset order look like when I fetch it by its code?
  phrasing_ops: 6
  slug: incentivio-preset-order-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The recaptcha-controller API from Incentivio — 1 operation(s) for recaptcha-controller.
  name: Incentivio Recaptcha Controller API
  phrasing_intents:
  - id: getCache
    intent: Get the reCAPTCHA cache for a client
    question: How do I check the reCAPTCHA cache for a client?
  phrasing_ops: 1
  slug: incentivio-recaptcha-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The recommendation-report-controller API from Incentivio — 4 operation(s) for recommendation-report-controller.
  name: Incentivio Recommendation Report Controller API
  phrasing_intents:
  - id: getTopRecommendedItemsReport
    intent: Get the top recommended items
    question: Which products are top-recommended for a merchant in a date range?
  - id: getRecommendationSummary
    intent: Get a summary of product recommendations
    question: How do I get a summary of the product recommendations for a client?
  - id: getAverageBasketValueReport
    intent: Get average basket value by store
    question: What is the average basket value for a merchant's stores?
  - id: getItemImagesByDisplayTitles
    intent: Get product images by display title
    question: How do I fetch the images for products by their display title?
  phrasing_ops: 4
  slug: incentivio-recommendation-report-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The refunds-controller API from Incentivio — 2 operation(s) for refunds-controller.
  name: Incentivio Refunds Controller API
  phrasing_intents:
  - id: refundTransaction
    intent: Refund a gift card transaction
    question: How do I refund a gift card transaction?
  - id: refundOrder
    intent: Refund an order's payment
    question: How do I refund the payment on an order?
  phrasing_ops: 2
  slug: incentivio-refunds-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The report-controller API from Incentivio — 36 operation(s) for report-controller.
  name: Incentivio Report Controller API
  phrasing_intents:
  - id: getSurveyReport
    intent: Get a client's survey report
    question: How do I pull the survey results for a client?
  - id: getSalesByOrderTypeReport
    intent: Get sales by order type for a client
    question: How do I see a client's sales broken down by order type?
  - id: getSalesByLocationReport
    intent: Get sales by location for a client
    question: How do I see a client's sales by store location?
  - id: getSalesByChannelOverTimeReport
    intent: Get a client's sales over time by channel
    question: How do I see a client's sales trended by channel over time?
  - id: getSalesByChannelReport
    intent: Get a client's sales by channel
    question: How do I see a client's total sales by channel?
  - id: getOrdersBySignInStatusReport
    intent: Get a client's orders by sign-in status
    question: How do I see which of a client's orders came from signed-in vs guest users?
  - id: getOrdersByOrderTypeReport
    intent: Report orders by order type
    question: How are my orders split by order type (online, in-store) across a date range?
  - id: getOrdersByLocationReport
    intent: Report orders by store location
    question: Which store locations drove the most orders during a period?
  phrasing_ops: 36
  slug: incentivio-report-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The role-module-permission-controller API from Incentivio — 6 operation(s) for role-module-permission-controller.
  name: Incentivio Role Module Permission Controller API
  phrasing_intents:
  - id: updateRole
    intent: Update a client role
    question: How do I change the modules or description of an existing role?
  - id: createRole
    intent: Create a client role
    question: How do I create a new role with specific modules for a client?
  - id: searchRoles
    intent: Search a client's roles
    question: Which roles exist for a particular user in my client?
  - id: findPermissions
    intent: List a client's permissions
    question: What permissions are available to assign to roles in my client?
  - id: findRole
    intent: Get a client role
    question: How do I look up one role by its ID in a client?
  - id: deleteRole
    intent: Delete a client role
    question: How do I remove a role from a client?
  phrasing_ops: 6
  slug: incentivio-role-module-permission-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The sales-report-controller API from Incentivio — 4 operation(s) for sales-report-controller.
  name: Incentivio Sales Report Controller API
  phrasing_intents:
  - id: retrieveSalesByPosCategoryReport
    intent: Report sales by POS category
    question: How much has each point-of-sale category sold for a merchant?
  - id: retrieveSalesByOrderSourceReport
    intent: Report sales by order source
    question: Which order sources brought in the most sales for a merchant?
  - id: retrieveSalesByLocationReport
    intent: Report sales by store location
    question: How are sales distributed across a merchant's store locations?
  - id: retrieveSalesByLocationForPreviousMonthReport
    intent: Report last month's sales by location
    question: What were a merchant's sales by location last month?
  phrasing_ops: 4
  slug: incentivio-sales-report-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The secure-signature-controller API from Incentivio — 1 operation(s) for secure-signature-controller.
  name: Incentivio Secure Signature Controller API
  phrasing_intents:
  - id: generateSignature
    intent: Generate a signature for a channel link
    question: How do I get a signature for a channel link?
  phrasing_ops: 1
  slug: incentivio-secure-signature-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The segment-controller API from Incentivio — 5 operation(s) for segment-controller.
  name: Incentivio Segment Controller API
  phrasing_intents:
  - id: findSegment
    intent: Get one auto-tagging segment
    question: How do I look up a single auto-tagging segment by ID?
  - id: updateSegment
    intent: Update an auto-tagging segment
    question: How do I change the rules of an existing auto-tagging segment?
  - id: deleteSegment
    intent: Delete an auto-tagging segment
    question: How do I permanently delete an auto-tagging segment?
  - id: deactivateSegment
    intent: Deactivate an auto-tagging segment
    question: How do I pause an auto-tagging segment without deleting it?
  - id: findAllSegments
    intent: List auto-tagging segments
    question: Which auto-tagging segments exist in my account?
  - id: createSegment
    intent: Create an auto-tagging segment
    question: How do I create a new auto-tagging segment with rules?
  - id: reactivateSegment
    intent: Reactivate a deactivated segment
    question: How do I turn a deactivated segment back on?
  - id: findSegmentsByCustomer
    intent: List segments for a customer
    question: Which auto-tagging segments apply to a given customer?
  phrasing_ops: 8
  slug: incentivio-segment-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The sms-reports-controller API from Incentivio — 4 operation(s) for sms-reports-controller.
  name: Incentivio Sms Reports Controller API
  phrasing_intents:
  - id: orderConfirmationSmsReportDownload
    intent: Download order confirmation SMS reports
    question: How do I download the order confirmation SMS report for a merchant?
  - id: marketingSmsReportDownload
    intent: Download marketing SMS reports
    question: How do I download the marketing SMS report for a client?
  - id: guestCheckoutVerificationSmsReportDownload
    intent: Download guest checkout verification SMS reports
    question: How do I download the guest checkout verification SMS report?
  - id: accountVerificationSmsReportDownload
    intent: Download account verification SMS reports
    question: How do I download the account verification SMS report?
  phrasing_ops: 4
  slug: incentivio-sms-reports-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The spreedly-connector-controller API from Incentivio — 2 operation(s) for spreedly-connector-controller.
  name: Incentivio Spreedly Connector Controller API
  phrasing_intents:
  - id: setToastSettings
    intent: Set the toast settings suffix
    question: How do I change the suffix shown on toast notifications?
  - id: clearToastSettingsCache
    intent: Clear the toast settings cache
    question: How do I clear the cached toast settings?
  phrasing_ops: 2
  slug: incentivio-spreedly-connector-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The spreedly-payment-gateway-controller API from Incentivio — 2 operation(s) for spreedly-payment-gateway-controller.
  name: Incentivio Spreedly Payment Gateway Controller API
  phrasing_intents:
  - id: createPaymentGateway
    intent: Create a payment gateway
    question: How do I set up a new payment gateway for my store?
  - id: createEnvironmentRequest
    intent: Create a Spreedly environment
    question: How do I create a new Spreedly environment?
  phrasing_ops: 2
  slug: incentivio-spreedly-payment-gateway-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The store-controller API from Incentivio — 13 operation(s) for store-controller.
  name: Incentivio Store Controller API
  phrasing_intents:
  - id: updateStore
    intent: Update a store
    question: Can I change the address and phone number of a store?
  - id: deleteStore
    intent: Delete a store
    question: How do I permanently close and remove a store?
  - id: readReachDisplayInfo
    intent: Get reach display info for a store
    question: How do I read the reach display info for a store?
  - id: searchStoreByMerchant
    intent: Search a merchant's stores
    question: What stores belong to one merchant?
  - id: createStore
    intent: Create a store for a merchant
    question: How do I add a new store to a merchant?
  - id: listStoreTypeByClientId
    intent: List store types for a client
    question: What store types does a client support?
  - id: searchStoreByClient
    intent: Find stores near a coordinate
    question: Which stores are near a given latitude and longitude?
  - id: readStoreByClientAndIdentifier
    intent: Look up a store by client identifier
    question: How do I find a store using a client-side identifier?
  phrasing_ops: 15
  slug: incentivio-store-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The sub-item-controller API from Incentivio — 4 operation(s) for sub-item-controller.
  name: Incentivio Sub Item Controller API
  phrasing_intents:
  - id: addOrUpdatePackage
    intent: Add or update a sub item package
    question: How do I add a new sub item package for a merchant?
  - id: listSubItemsByClientIdAndItemIdForAdmin
    intent: List sub items for an item
    question: Which sub items belong to a given item?
  - id: viewSubItemByIdForAdmin
    intent: View a sub item
    question: What are the details of one sub item?
  - id: deleteSubItems
    intent: Delete a sub item
    question: How do I delete a sub item?
  phrasing_ops: 4
  slug: incentivio-sub-item-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The survey-answer-controller API from Incentivio — 2 operation(s) for survey-answer-controller.
  name: Incentivio Survey Answer Controller API
  phrasing_intents:
  - id: submitAnswers
    intent: Submit a survey's answers
    question: How do I submit a batch of answers to a survey?
  - id: submitAnswer
    intent: Answer one question on a survey
    question: How do I answer a single question on a survey?
  phrasing_ops: 2
  slug: incentivio-survey-answer-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The survey-controller API from Incentivio — 1 operation(s) for survey-controller.
  name: Incentivio Survey Controller API
  phrasing_intents:
  - id: getSurvey
    intent: Get a survey
    question: How do I fetch the questions and settings of a survey?
  phrasing_ops: 1
  slug: incentivio-survey-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The tablet-app-compatibility-controller API from Incentivio — 1 operation(s) for tablet-app-compatibility-controller.
  name: Incentivio Tablet App Compatibility Controller API
  phrasing_intents:
  - id: checkTabletAppCompatibility
    intent: Check whether a tablet app version is compatible
    question: Is this tablet app version compatible with the client?
  phrasing_ops: 1
  slug: incentivio-tablet-app-compatibility-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The total-controller API from Incentivio — 2 operation(s) for total-controller.
  name: Incentivio Total Controller API
  phrasing_intents:
  - id: calculateOrderTotalForItems
    intent: Calculate a location's order total
    question: How do I calculate the total for an order at a store location?
  - id: calculatePrice
    intent: Calculate an order's total
    question: What will my order cost before I place it?
  phrasing_ops: 2
  slug: incentivio-total-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The transaction-controller API from Incentivio — 2 operation(s) for transaction-controller.
  name: Incentivio Transaction Controller API
  phrasing_intents:
  - id: findTransactions
    intent: List a client's transactions
    question: Which transactions has a particular user made?
  - id: getTransaction
    intent: Get one transaction
    question: How do I look up a single transaction by its ID?
  phrasing_ops: 2
  slug: incentivio-transaction-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The transactions-controller API from Incentivio — 1 operation(s) for transactions-controller.
  name: Incentivio Transactions Controller API
  phrasing_intents:
  - id: findTransactions
    intent: List transactions
    question: How do I see the transactions for a merchant?
  phrasing_ops: 1
  slug: incentivio-transactions-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The user-controller API from Incentivio — 22 operation(s) for user-controller.
  name: Incentivio User Controller API
  phrasing_intents:
  - id: unblockUserAccount
    intent: Unblock a blocked user account
    question: How do I lift the block on a user account?
  - id: blockUserAccount
    intent: Block a user account
    question: How do I block a user account?
  - id: createPasswordResetToken
    intent: Request a password reset link
    question: How do I send a user a password reset link?
  - id: unBounceEmail
    intent: Unbounce a bounced email address
    question: How do I unblock an email address that was bounced?
  - id: findUserAccount
    intent: Find a user account
    question: How do I look up a user account by client and user ID?
  - id: patchUserAccount
    intent: Update a user account
    question: How do I change a user's details without resending the whole profile?
  - id: findAllChangeLogByUseCases
    intent: List a user's account change logs
    question: How do I see the change history for a user account?
  - id: findUserAccountsByFilterMethod
    intent: Find users in a client by filter
    question: How do I find users in a client by email or phone number?
  phrasing_ops: 27
  slug: incentivio-user-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The wallet-controller API from Incentivio — 3 operation(s) for wallet-controller.
  name: Incentivio Wallet Controller API
  phrasing_intents:
  - id: getWalletConfig
    intent: Get a client's wallet configuration
    question: What gateway is a client's wallet configured to use?
  - id: setWalletConfig
    intent: Set a client's wallet configuration
    question: How do I change which gateway a client's wallet uses?
  - id: deleteWalletConfig
    intent: Delete a client's wallet configuration
    question: How do I clear the wallet settings for a client?
  - id: getScanToPaySalesSummary
    intent: Summarize scan-to-pay sales
    question: How much did scan-to-pay sales bring in at a location?
  - id: listPaymentInstruments
    intent: List payment instruments
    question: Which cards are saved as payment instruments?
  - id: addPaymentInstrument
    intent: Add a payment instrument
    question: How do I save a card as a payment instrument?
  phrasing_ops: 6
  slug: incentivio-wallet-controller-api
- baseURL: https://adminapi.incentivio.com/incentivio-admin-api
  baseurl_source: contract
  description: The web-app-config-controller API from Incentivio — 1 operation(s) for web-app-config-controller.
  name: Incentivio Web App Config Controller API
  phrasing_intents:
  - id: getWebAppConfig
    intent: Get a client's web app configuration
    question: What colors, fonts and loyalty settings are configured for a client's web app?
  - id: addOrUpdateWebAppConfig
    intent: Update a client's web app configuration
    question: How do I change the colors and fonts shown in a client's web app?
  phrasing_ops: 2
  slug: incentivio-web-app-config-controller-api
- baseURL: https://mobile.incentivio.com/incentivio-mobile-api
  baseurl_source: declared
  description: The o auth 2 controller API from Incentivio — 1 operation(s) for o auth 2 controller.
  name: Incentivio o auth 2 controller API
  phrasing_intents:
  - id: authorizationCode
    intent: Exchange a Google authorization code for a token
    question: How do I turn a Google authorization code into an access token?
  phrasing_ops: 1
  slug: incentivio-o-auth-2-controller-api
artifact_total: 100
asyncapis:
- description: ''
  name: Incentivio Webhooks
  slug: incentivio-webhooks
collections:
- collection_type: open
  name: OpenAPI definition
  slug: open-incentivio-admin-api
- collection_type: open
  name: OpenAPI definition
  slug: open-incentivio-mobile-api
common:
- group: other
  href: https://artifacts.apis.io/incentivio/capabilities/incentivio-capability-edges.yml
  title: Incentivio Business Capability Map
  type: CapabilityMap
  url: capabilities/incentivio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/incentivio/overlays/incentivio-mobile-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/incentivio-mobile-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/incentivio/overlays/incentivio-admin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/incentivio-admin-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/incentivio/security/incentivio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incentivio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incentivio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.incentivio.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://incentivio.com/demo/
- group: operate
  title: ''
  type: Support
  url: https://incentivio.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://incentivio.com/blog/
- group: start
  title: ''
  type: Signup
  url: https://admin.incentivio.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/incentivio
- group: other
  title: ''
  type: X
  url: https://x.com/incentivio
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.incentivio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://incentivio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://incentivio.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://admin.incentivio.com/
- group: auth
  href: https://artifacts.apis.io/incentivio/authentication/incentivio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/incentivio-authentication.yml
- group: design
  href: https://artifacts.apis.io/incentivio/conventions/incentivio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/incentivio-conventions.yml
- group: design
  href: https://artifacts.apis.io/incentivio/errors/incentivio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/incentivio-error-codes.yml
- group: design
  href: https://artifacts.apis.io/incentivio/data-model/incentivio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/incentivio-data-model.yml
- group: design
  href: https://artifacts.apis.io/incentivio/lifecycle/incentivio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/incentivio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/incentivio/conformance/incentivio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incentivio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/incentivio/conformance/incentivio-conformance.yml
  title: ''
  type: Compliance
  url: conformance/incentivio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/incentivio/well-known/incentivio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incentivio-well-known.yml
- group: operate
  href: https://artifacts.apis.io/incentivio/rate-limits/incentivio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/incentivio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/incentivio/plans/incentivio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/incentivio-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/incentivio/packages/incentivio-packages.yml
  title: ''
  type: Packages
  url: packages/incentivio-packages.yml
- group: agent
  href: https://artifacts.apis.io/incentivio/mcp/incentivio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/incentivio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/incentivio/llms/incentivio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incentivio-llms.txt
- group: agent
  href: https://artifacts.apis.io/incentivio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/incentivio/terms/incentivio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/incentivio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/incentivio/privacy/incentivio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/incentivio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/incentivio/eligibility/incentivio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/incentivio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/incentivio/ai-preferences/incentivio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/incentivio-ai-preferences.yml
created: '2026-06-02'
description: 'Incentivio is a Boston-based digital guest engagement platform for multi-unit restaurant brands, unifying online ordering, loyalty, marketing automation, and guest analytics into a single system. Its Incentivio Connect product is an AI-powered, API-first restaurant data platform that ingests data from POS, loyalty, mobile apps, web, and marketplaces, resolves it into a single persistent Guest ID, and scores guests for lifetime value, churn risk, visit frequency, journey stage, propensity-to-purchase, and offer sensitivity. The platform is BigQuery-native with a Star Schema data model, SOC 2 aligned with encryption at rest and in transit and RBAC, and pairs an API-first surface with reverse ETL to sync unified guest records back to existing CRM and ad platforms. Incentivio is built on modern APIs and offers deep partner integrations with POS, payments, delivery, and marketing systems such as Toast, Oracle Simphony, Square, SpotOn, and PAR Brink. Incentivio runs a Theneo-hosted
  developer portal at apidocs.incentivio.com that publishes no public projects, but two production Spring Boot services expose live, unauthenticated springdoc OpenAPI definitions on Incentivio''s own hosts: the guest-facing Mobile & Ordering API (125 operations) and the operator-facing Admin API (421 operations), both fronted by an OAuth 2.0 authorization server advertised via RFC 8414 metadata. Narrative documentation, pricing, and self-service onboarding remain gated behind partnership and enterprise onboarding (the Connect Enterprise tier markets dedicated API SLAs).'
finops:
- has_sources: true
  method: derived
  name: Incentivio Finops
  primary_unit: ''
  service_category: ''
  slug: incentivio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/incentivio.png
layout: provider
modified: '2026-08-13'
name: Incentivio
nav: Providers
network: true
overview: 'Incentivio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 87 APIs, including Admin Controller API, App Configuration Controller API, App Content Controller API, and 84 more. Tagged areas include Restaurant, Guest Engagement, Online Ordering, Loyalty, and Customer Data Platform.


  The Incentivio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Incentivio''s developer surface includes documentation, pricing, support, engineering blog, signup flow, authentication, and 28 more developer resources.'
plans:
- name: Incentivio Plans Pricing
  plan_count: 0
  slug: incentivio-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Incentivio Rate Limits
  slug: incentivio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Incentivio API Rules
  rule_count: 42
  severity_counts:
    error: 31
    hint: 0
    info: 4
    warn: 7
  slug: incentivio-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 38.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.74
  coverage:
    artifact_dirs: 36
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 50.9
    developer_ergonomics: 39.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 86
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/incentivio/incentivio-2026-06-20T183307.png
security:
- kind: authentication
  name: Incentivio Authentication
  slug: incentivio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Incentivio Domain Security
  slug: incentivio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: incentivio-brand-reporting
  slug: incentivio-brand-reporting
  url: https://artifacts.apis.io/incentivio/skills/incentivio-brand-reporting.md
- name: incentivio-gift-cards
  slug: incentivio-gift-cards
  url: https://artifacts.apis.io/incentivio/skills/incentivio-gift-cards.md
- name: incentivio-loyalty-and-offers
  slug: incentivio-loyalty-and-offers
  url: https://artifacts.apis.io/incentivio/skills/incentivio-loyalty-and-offers.md
- name: incentivio-place-guest-order
  slug: incentivio-place-guest-order
  url: https://artifacts.apis.io/incentivio/skills/incentivio-place-guest-order.md
slug: incentivio
tags:
- Restaurant
- Guest Engagement
- Online Ordering
- Loyalty
- Customer Data Platform
- Marketing Automation
- Analytics
- Reverse ETL
- Restaurant Technology
- Point-of-Sale
- Gift Cards
- Mobile Ordering
website: https://incentivio.com/
---
