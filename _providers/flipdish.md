---
access_model:
  confidence: medium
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
  - security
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 323
  human_in_the_loop: 9
  name: Flipdish Agentic Access
  operation_count: 597
  slug: flipdish-agentic-access
  summary_line: 597 operations · 323 acting · 9 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Accounts.
  name: Flipdish Accounts API
  phrasing_intents:
  - id: GetAccountDetails
    intent: Get my account details
    question: What are the details of my Flipdish account?
  - id: UpdateAccount
    intent: Update my account settings
    question: How do I change the language my account uses?
  - id: CreateAccount
    intent: Create a new account
    question: How do I create a new Flipdish account for a store?
  - id: GetLocalisedTimeZones
    intent: List time zones for my account
    question: Which time zones can I choose for my account?
  - id: ChangePassword
    intent: Change my account password
    question: How do I change the password on my account?
  - id: PasswordResetWithToken
    intent: Reset my password with a token
    question: How do I reset my password using a reset token?
  - id: Login
    intent: Log in to my account
    question: How do I log in to my Flipdish account?
  - id: Logout
    intent: Log out of my account
    question: How do I log out of my account?
  phrasing_ops: 14
  slug: flipdish-accounts-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Address.
  name: Flipdish Address API
  phrasing_intents:
  - id: GetCountries
    intent: List countries for address forms
    question: Which countries can I offer for addresses in my app?
  - id: FormByApp
    intent: Get the address form for an app
    question: What does the address form look like for a particular app?
  - id: FormByCountry
    intent: Get the address form for a country
    question: What fields does the address form ask for in a given country?
  - id: AddressTemplates
    intent: Create address templates
    question: How do I save a reusable address template for a country?
  - id: FormatGoogleAddress
    intent: Format a Google Places address result
    question: How do I turn a Google Places result into a formatted address?
  phrasing_ops: 5
  slug: flipdish-address-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Apm.
  name: Flipdish Apm API
  phrasing_intents:
  - id: GetApmStatus
    intent: Get APM status for an app
    question: Is the application performance monitoring for my app up?
  - id: GetBasicStatistics
    intent: Get basic APM statistics
    question: What are the basic APM statistics for my app?
  - id: GetCalendarWeekStatistics
    intent: Get APM statistics by calendar week
    question: How are APM calls distributed across calendar weeks?
  - id: GetPaginatedCallList
    intent: List APM calls
    question: Which APM calls has my app made?
  - id: GetCallsStatistics
    intent: Get APM call statistics
    question: How many APM calls did my app make, grouped by day or week?
  - id: GetOrderStatistics
    intent: Get APM order statistics
    question: How are APM orders distributed over time?
  phrasing_ops: 6
  slug: flipdish-apm-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for Apps.
  name: Flipdish Apps API
  phrasing_intents:
  - id: GetApp
    intent: Get an app by ID
    question: How do I look up an app's details from its app ID?
  - id: GetAppName
    intent: Get an app's name
    question: What is the name of a given app?
  - id: GetSupportedCountries
    intent: List countries an app can be used in
    question: Which countries can an app be deployed in?
  - id: GetCompliance
    intent: Check an app's compliance
    question: Is my app compliant with the latest requirements?
  - id: SetCompliance
    intent: Set an app's compliance type
    question: How do I mark an app as compliant with a given standard?
  - id: GetPanaceaVanityUrl
    intent: Get an app's Panacea vanity URL
    question: What vanity URL is set for an app's Panacea website?
  - id: SetPanaceaVanityUrl
    intent: Set an app's Panacea vanity URL
    question: How do I give an app its own vanity URL on Panacea?
  - id: LookupByWhitelabelId
    intent: Look up an app by its whitelabel ID
    question: How do I find an app from its whitelabel ID?
  phrasing_ops: 21
  slug: flipdish-apps-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for App Store Configurations.
  name: Flipdish AppStoreConfigurations API
  phrasing_intents:
  - id: GetConfiguredApps
    intent: List app store apps configured for a store
    question: Which app store apps are configured for my store?
  - id: GetConfiguredAppSingleApp
    intent: Get one app store app for a store
    question: What are the settings of one app store app on my store?
  - id: AppStoreConfigurations_AppStoreHandleOauthResponseCode
    intent: Complete OAuth for an app store app
    question: How do I finish the OAuth setup for an app store app?
  - id: GetAppStoreConfig
    intent: Get an app store app's configuration
    question: What settings does an app store app use?
  - id: UpdateAppStoreConfig
    intent: Enable or disable an app store app
    question: How do I turn an app store app on or off?
  - id: DeleteAppStoreConfig
    intent: Delete an app store app configuration
    question: How do I remove an app store app's configuration?
  - id: CreateAppStoreConfig
    intent: Create an app store app configuration
    question: How do I set up a new app store app for my store?
  - id: ExecuteConfigurationAction
    intent: Run an action on an app store app config
    question: How do I trigger an action on an app store app's configuration?
  phrasing_ops: 9
  slug: flipdish-appstoreconfigurations-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for App Store Developer.
  name: Flipdish AppStoreDeveloper API
  phrasing_intents:
  - id: GetAppExternalProduct
    intent: Get an app's external product
    question: What external product does my app store app use?
  - id: UpdateExternalProduct
    intent: Update an app's external product
    question: How do I change the external product of an app store app?
  - id: GetExternalFunctionSigningKey
    intent: Get an app's external function signing key
    question: Where do I find the signing key for an app's external function?
  - id: UpdateAppStoreApp
    intent: Update an app store app
    question: Can I change an app's name, description or countries in the app store?
  - id: DeleteAppStoreApp
    intent: Delete an app store app
    question: How do I remove an app from the app store?
  - id: AppVerificationUpdate
    intent: Update an app's verification status
    question: How do I mark an app as verified or rejected?
  - id: CreateAppStoreApp
    intent: Create an app store app
    question: How do I list my app on the app store?
  - id: UploadAppStoreAppLogo
    intent: Upload an app store app logo
    question: How do I upload a logo for my app store app?
  phrasing_ops: 8
  slug: flipdish-appstoredeveloper-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for App Store Entitlements.
  name: Flipdish AppStoreEntitlements API
  phrasing_intents:
  - id: GetAppStoreAppEntitlements
    intent: Get an app store app's entitlements
    question: Which app store apps does a given app have access to?
  phrasing_ops: 1
  slug: flipdish-appstoreentitlements-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Campaigns.
  name: Flipdish Campaigns API
  phrasing_intents:
  - id: GetLoyaltyCampaignsForApp
    intent: List loyalty campaigns for an app
    question: Which loyalty campaigns are set up for my app?
  - id: CreateLoyaltyCampaign
    intent: Create a loyalty campaign
    question: How do I reward customers with a voucher after a set number of orders?
  - id: GetRetentionCampaignsForApp
    intent: List retention campaigns for an app
    question: Which customer retention campaigns exist for my app?
  - id: CreateRetentionCampaign
    intent: Create a customer retention campaign
    question: How do I send a discount to customers who haven't ordered for a while?
  - id: GetLoyaltyCampaignsForStore
    intent: List loyalty campaigns for a store
    question: Which loyalty campaigns run in a specific store?
  - id: GetRetentionCampaignsForStore
    intent: List retention campaigns for a store
    question: Which customer retention campaigns run in a specific store?
  - id: GetStoreList
    intent: List stores in an app
    question: Which stores are set up in my app?
  - id: UpdateLoyaltyCampaign
    intent: Update a loyalty campaign
    question: How do I change the discount amount of an existing loyalty campaign?
  phrasing_ops: 10
  slug: flipdish-campaigns-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Card Readers.
  name: Flipdish CardReaders API
  phrasing_intents:
  - id: GetStripeConnectionToken
    intent: Get a Stripe connection token for a kiosk
    question: How do I get a Stripe connection token for a kiosk device?
  - id: CardReaders_GetReader
    intent: Get a Stripe card reader
    question: What is the status of a Stripe card reader?
  - id: GetKioskStripeLocation
    intent: Get the Stripe location of a kiosk
    question: Which Stripe location is a kiosk device registered to?
  - id: GetBluetoothTerminalStatus
    intent: Check a kiosk's Bluetooth terminal status
    question: Is the Bluetooth terminal on a kiosk connected?
  - id: GenerateStripeTerminalLocation
    intent: Generate a Stripe location for a kiosk
    question: How do I create a Stripe location for a kiosk device?
  - id: RegisterStripeTerminal
    intent: Register a Stripe card reader
    question: How do I register a Stripe card reader with a kiosk?
  - id: CancelReaderAction
    intent: Cancel a Stripe reader action
    question: How do I cancel an action a Stripe reader is in the middle of?
  - id: InitiateReaderProcessPaymentIntent
    intent: Process a payment intent on a Stripe reader
    question: How do I start a payment on a Stripe card reader?
  phrasing_ops: 14
  slug: flipdish-cardreaders-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Catalog Changes.
  name: Flipdish CatalogChanges API
  phrasing_intents:
  - id: GetPendingMenuChangesSummaries
    intent: Summarize pending menu changes
    question: What changes are waiting to be published to my menus?
  - id: GetPendingMenuChanges
    intent: List pending menu changes
    question: Which menu items have pending changes?
  - id: PublishPendingMenuChanges
    intent: Publish pending menu changes
    question: How do I publish the pending changes to my menus?
  phrasing_ops: 3
  slug: flipdish-catalogchanges-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Catalog Images.
  name: Flipdish CatalogImages API
  phrasing_intents:
  - id: UploadCatalogImage
    intent: Upload a catalog image
    question: How do I upload an image for a menu item?
  phrasing_ops: 1
  slug: flipdish-catalogimages-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Channels.
  name: Flipdish Channels API
  phrasing_intents:
  - id: GetChannels
    intent: List sales channels
    question: Which sales channels are set up for my app?
  - id: GetChannel
    intent: Get a sales channel
    question: What are the settings of one sales channel?
  - id: GetAssignedChannels
    intent: List channels assigned to my app
    question: Which channels has my app been assigned to?
  - id: GetAvailableChannels
    intent: List channels available to an app
    question: Which delivery and pickup channels can I add to my app?
  - id: GetStoresBySalesChannel
    intent: List stores on a sales channel
    question: Which stores are on a given sales channel?
  - id: DetachAllStoresFromSalesChannel
    intent: Remove all stores from a sales channel
    question: How do I detach every store from a sales channel?
  - id: GetStoresAssignedToChannel
    intent: List stores assigned to a channel
    question: Which stores are assigned to a sales channel?
  - id: AssignAppIdToSalesChannel
    intent: Assign an app ID to a sales channel
    question: How do I assign an app ID to a sales channel?
  phrasing_ops: 12
  slug: flipdish-channels-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Clients.
  name: Flipdish Clients API
  phrasing_intents:
  - id: GetClient
    intent: Get a client
    question: How do I look up a client by ID?
  - id: SetStripeCustomerId
    intent: Link a client to a Stripe customer
    question: How do I connect a client to a Stripe customer?
  - id: SetSalesForceContactId
    intent: Link a client to a Salesforce contact
    question: How do I connect a client to a Salesforce contact?
  phrasing_ops: 3
  slug: flipdish-clients-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Content Security Policy.
  name: Flipdish ContentSecurityPolicy API
  phrasing_intents:
  - id: ContentSecurityPolicy_Report
    intent: Report a content security policy violation
    question: How do I send a browser Content-Security-Policy violation report to Flipdish?
  phrasing_ops: 1
  slug: flipdish-contentsecuritypolicy-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Cross Sell.
  name: Flipdish CrossSell API
  phrasing_intents:
  - id: GetCrossSellMenuItems
    intent: Get a cross-sell item for a menu
    question: Which cross-sell items can I show on a menu?
  phrasing_ops: 1
  slug: flipdish-crosssell-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Customers.
  name: Flipdish Customers API
  phrasing_intents:
  - id: GetCustomerById
    intent: Get a customer by id
    question: How do I look up a customer's profile by their id?
  - id: UpdateCustomerById
    intent: Update a customer's settings
    question: How do I stop a customer from placing card orders?
  - id: GetCustomers
    intent: Find a customer by phone number
    question: How do I find a customer by their phone number?
  - id: CreateCustomer
    intent: Create a customer
    question: How do I add a new customer to an app?
  phrasing_ops: 4
  slug: flipdish-customers-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Delivery Zone.
  name: Flipdish DeliveryZone API
  phrasing_intents:
  - id: GetDeliveryZones
    intent: List a store's delivery zones
    question: Which areas does my store deliver to?
  - id: AddDeliveryZone
    intent: Add a delivery zone
    question: How do I add a new delivery zone to a store?
  - id: UpdateDeliveryZone
    intent: Update a delivery zone
    question: Can I change the radius or minimum order amount of an existing delivery zone?
  - id: RemoveDeliveryZone
    intent: Remove a delivery zone
    question: How do I stop delivering to an area?
  phrasing_ops: 4
  slug: flipdish-deliveryzone-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Device.
  name: Flipdish Device API
  phrasing_intents:
  - id: GetDeviceDetails
    intent: Get a device's details
    question: What are the details of a specific device model and ID?
  - id: SearchDevices
    intent: Search devices by model or store
    question: Which iPads are enrolled at a store?
  - id: AssignDevice
    intent: Assign a device to a store
    question: How do I assign a device to a store?
  - id: EnrollDevice
    intent: Enroll a device
    question: How do I enroll a new iPad as a device?
  phrasing_ops: 4
  slug: flipdish-device-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Drivers.
  name: Flipdish Drivers API
  phrasing_intents:
  - id: Drivers_GetDriverProfile
    intent: Get my driver profile
    question: What profile details are stored for me as a driver?
  - id: Drivers_UpdateDriverProfile
    intent: Update my driver profile
    question: How do I change my name on my driver profile?
  - id: Drivers_GetStoresForDriver
    intent: List stores assigned to me
    question: Which stores am I assigned to as a driver?
  - id: Drivers_DriverRequestLoginCodeSms
    intent: Request a login code by SMS
    question: How do I get a login code sent to my phone?
  - id: Drivers_DriverLogin
    intent: Log in with a phone and code
    question: How do I log in to my driver account with a code?
  - id: Drivers_AddDriverNotificationToken
    intent: Add a push notification token
    question: How do I register a push token so I get driver notifications?
  - id: Drivers_RemoveDriverNotificationToken
    intent: Remove a push notification token
    question: How do I stop push notifications by removing my token?
  - id: Drivers_SetDriverProfileImage
    intent: Upload a driver profile image
    question: How do I upload a photo for my driver profile?
  phrasing_ops: 11
  slug: flipdish-drivers-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Events.
  name: Flipdish Events API
  phrasing_intents:
  - id: GetEventsById
    intent: Get one event by id
    question: How do I fetch a single event by its id?
  - id: GetMenuEvents
    intent: Get events for a menu
    question: How do I see the events that happened on a menu?
  - id: GetUserEvents
    intent: Get events for a user
    question: How do I see all the events a user has had?
  - id: GetOrderEvents
    intent: Get events for an order
    question: How do I see the events that happened on an order?
  - id: GetStoreEvents
    intent: Get events for a store
    question: How do I see the events that happened at a store?
  - id: GetCustomerEvents
    intent: Get events for a customer
    question: How do I see the events a customer has had?
  - id: GetWhiteLabelEvents
    intent: Get events for a white label
    question: How do I see the events that happened under a white label?
  - id: GetOrderEventsByCustomer
    intent: List order events for a customer
    question: What order events has a particular customer generated?
  phrasing_ops: 9
  slug: flipdish-events-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Features.
  name: Flipdish Features API
  phrasing_intents:
  - id: EnableFeatures
    intent: Enable features on an app
    question: How do I turn on a feature for a Flipdish app?
  - id: DisableFeatures
    intent: Disable features on an app
    question: How do I turn off a feature for a Flipdish app?
  phrasing_ops: 2
  slug: flipdish-features-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Firebase Apps.
  name: Flipdish FirebaseApps API
  phrasing_intents:
  - id: FirebaseApps_GetFirebaseApp
    intent: Get a Firebase app for a whitelabel
    question: Which Firebase app is configured for my whitelabel?
  - id: FirebaseApps_AddFirebaseApp
    intent: Add a Firebase app to a whitelabel
    question: How do I connect a Firebase app to my whitelabel?
  - id: FirebaseApps_DeleteFirebaseApp
    intent: Remove a Firebase app from a whitelabel
    question: How do I disconnect a Firebase app from a whitelabel?
  phrasing_ops: 3
  slug: flipdish-firebaseapps-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Fpm.
  name: Flipdish Fpm API
  phrasing_intents:
  - id: GetFpmForStore
    intent: Get a store's free-phone number
    question: What free-phone number is set up for my store?
  - id: CreateFpmForStore
    intent: Set up a free-phone number for a store
    question: How do I set up a free-phone number for a store?
  - id: DeleteFpmForStore
    intent: Remove a store's free-phone number
    question: How do I remove the free-phone number from a store?
  - id: EditFpmForStore
    intent: Edit a store's free-phone number settings
    question: Can I change the phone number a store's free-phone number uses?
  phrasing_ops: 4
  slug: flipdish-fpm-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Fulfillment State Configuration.
  name: Flipdish FulfillmentStateConfiguration API
  phrasing_intents:
  - id: SearchFulfillmentStatesConfigurations
    intent: List fulfillment states configurations
    question: Which fulfillment states configurations are set up for my app?
  - id: CreateFulfillmentStatesConfig
    intent: Create a fulfillment states configuration
    question: How do I define the order states for a set of stores?
  - id: GetFulfillmentStatesConfigurationTemplate
    intent: Get the fulfillment states template
    question: What does the default order state configuration template look like?
  - id: GetFulfillmentStatesConfiguration
    intent: Get a fulfillment states configuration
    question: What states and transitions are in a particular fulfillment states config?
  - id: UpdateFulfillmentStatesConfig
    intent: Update a fulfillment states configuration
    question: Can I change the states or store selector on an existing fulfillment states config?
  - id: DeleteFulfillmentStatesConfig
    intent: Delete a fulfillment states configuration
    question: How do I remove an order state configuration I no longer use?
  phrasing_ops: 6
  slug: flipdish-fulfillmentstateconfiguration-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  conformant_ops: 1
  description: Operations for Heartbeat.
  name: Flipdish Heartbeat API
  phrasing_intents:
  - id: Ping
    intent: Ping the API to check it is up
    question: Is the Flipdish API up right now?
  - id: HeadPing
    intent: Send a HEAD request to the heartbeat endpoint
    question: Can I send a HEAD request to the heartbeat URL to check it responds?
  - id: Hostname
    intent: Get the server hostname from the heartbeat endpoint
    question: Which server hostname does the heartbeat endpoint report?
  - id: HeadHostname
    intent: Send a HEAD request to the hostname heartbeat endpoint
    question: Can I send a HEAD request to the hostname heartbeat URL?
  phrasing_ops: 4
  slug: flipdish-heartbeat-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  conformant_ops: 1
  description: Operations for Home.
  name: Flipdish Home API
  phrasing_intents:
  - id: GetHomeActions
    intent: Get the home screen actions for an app
    question: What tasks does the home screen show for my app?
  - id: GetOktaPortalFeatureFlag
    intent: Check whether the Okta portal is enabled
    question: Is the Okta portal feature flag turned on?
  - id: GetHomeStatistics
    intent: Get home screen statistics for an app
    question: What are the home screen statistics for my app?
  - id: CompleteHomeAction
    intent: Mark a home action as completed
    question: How do I mark an onboarding task on the home screen as done?
  phrasing_ops: 4
  slug: flipdish-home-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Hydra.
  name: Flipdish Hydra API
  phrasing_intents:
  - id: GetSettings
    intent: Get the Hydra settings
    question: What Hydra settings are configured for my app?
  - id: GetAblyToken
    intent: Get an Ably token for Hydra
    question: How do I get an Ably token for my Hydra app?
  - id: GetRegistration
    intent: Get the Hydra registration
    question: Has my Hydra app been registered yet?
  - id: Hydra_GetEmvsForAppId
    intent: List EMV terminals attached to an app
    question: Which EMV terminals are attached to my Hydra app?
  - id: Hydra_CreateEmv
    intent: Register a new EMV terminal
    question: How do I register a new card terminal with Hydra?
  - id: GetEMVTerminalDetails
    intent: Get details of an EMV terminal
    question: What are the details of a specific card terminal?
  - id: GetKioskSettings
    intent: Get kiosk settings for a device
    question: What settings are configured for a kiosk device?
  - id: UpdateKioskSettings
    intent: Update kiosk settings
    question: How do I hide the logo on a kiosk's front page?
  phrasing_ops: 24
  slug: flipdish-hydra-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Intercom.
  name: Flipdish Intercom API
  phrasing_intents:
  - id: UserHash
    intent: Get an Intercom user hash
    question: How do I get a hash for a customer to link them to Intercom?
  phrasing_ops: 1
  slug: flipdish-intercom-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Invoices.
  name: Flipdish Invoices API
  phrasing_intents:
  - id: InvoicePdf
    intent: Download an invoice as a PDF
    question: How do I download a Flipdish invoice as a PDF?
  - id: ListInvoices
    intent: List invoices for a store
    question: How do I get the invoices for one store?
  - id: GetInvoices
    intent: Search invoices with date and number filters
    question: Can I search invoices by date range or invoice number?
  - id: ListSubscriptionInvoices
    intent: List a subscription's invoices
    question: What invoices has one subscription generated?
  phrasing_ops: 4
  slug: flipdish-invoices-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Kiosk Entitlements.
  name: Flipdish KioskEntitlements API
  phrasing_intents:
  - id: QueryKioskEntitlementsByOrgId
    intent: List kiosk entitlements for an organization
    question: Which kiosks are entitled to my restaurant's menu?
  phrasing_ops: 1
  slug: flipdish-kioskentitlements-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Kiosk Iot.
  name: Flipdish KioskIot API
  phrasing_intents:
  - id: GetKioskIotConnection
    intent: Connect to a kiosk's IoT stream
    question: How do I connect to a kiosk's IoT telemetry stream?
  - id: QueryTelemetrySeries
    intent: Query kiosk IoT telemetry time series
    question: Can I get a kiosk's IoT sensor readings as a time series?
  phrasing_ops: 2
  slug: flipdish-kioskiot-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Lightspeed.
  name: Flipdish Lightspeed API
  phrasing_intents:
  - id: Lightspeed_GetStoreSettings
    intent: Get a store's Lightspeed settings
    question: What Lightspeed settings are configured for my store?
  - id: Lightspeed_SaveStoreSettings
    intent: Save a store's Lightspeed settings
    question: How do I set the estimated delivery time for a store?
  - id: Lightspeed_GenerateMenu
    intent: Generate a store's Lightspeed menu
    question: How do I generate a Lightspeed menu for a store?
  phrasing_ops: 3
  slug: flipdish-lightspeed-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Location.
  name: Flipdish Location API
  phrasing_intents:
  - id: CreateLocation
    intent: Create a location in a location area
    question: How do I add a new location to a location area?
  - id: UpdateLocation
    intent: Update a location's name or display order
    question: Can I rename an existing location or change its display order?
  - id: MoveLocation
    intent: Move a location to another location area
    question: Can I move a location from one location area to another?
  - id: MapLocationToExternalId
    intent: Map a location to an external system ID
    question: Can I link a location to an ID from my POS or inventory system?
  - id: DeleteLocation
    intent: Delete a location
    question: How do I delete a location I no longer use?
  phrasing_ops: 5
  slug: flipdish-location-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Looker Dashboard.
  name: Flipdish LookerDashboard API
  phrasing_intents:
  - id: LookerDashboard.GetAll
    intent: List Looker dashboards
    question: Which Looker dashboards are available for my app?
  phrasing_ops: 1
  slug: flipdish-lookerdashboard-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Looker Single Sign On.
  name: Flipdish LookerSingleSignOn API
  phrasing_intents:
  - id: GetSSOEndpoint
    intent: Get a Looker SSO endpoint
    question: How do I get the Looker single sign-on endpoint for an app?
  phrasing_ops: 1
  slug: flipdish-lookersinglesignon-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Menu Option Set Items.
  name: Flipdish MenuOptionSetItems API
  phrasing_intents:
  - id: GetMenuItemOptionSetItems
    intent: List the options in a menu item option set
    question: What options are available on a menu item's option set?
  - id: AddMenuItemOptionSetItem
    intent: Add an option to a menu item option set
    question: How do I add a new option to a menu item's option set?
  - id: GetMenuItemOptionSetItemById
    intent: Get one option from a menu item option set
    question: What price and image does a specific option in a menu item option set have?
  - id: UpdateMenuItemOptionSetItem
    intent: Update an option in a menu item option set
    question: How do I change the price of an option on a menu item?
  - id: RemoveMenuItemOptionSetItem
    intent: Remove an option from a menu item option set
    question: How do I delete an option from a menu item option set?
  - id: UploadOptionSetItemImage
    intent: Upload an image for a menu item option
    question: How do I add a photo to an option on a menu item?
  - id: DeleteOptionSetItemImage
    intent: Remove the image from a menu item option
    question: How do I remove the photo from an option on a menu item?
  - id: SetOptionSetItemTax
    intent: Set a tax rate on a menu item option
    question: How do I apply a tax rate to an option on a menu item?
  phrasing_ops: 8
  slug: flipdish-menuoptionsetitems-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Menu Option Sets.
  name: Flipdish MenuOptionSets API
  phrasing_intents:
  - id: GetMenuItemOptionSets
    intent: List option sets on a menu item
    question: What option sets are available on a menu item?
  - id: CreateMenuItemOptionSet
    intent: Create an option set on a menu item
    question: How do I add a choice like size or add-ons to a menu item?
  - id: GetMenuItemOptionSetById
    intent: Get one option set on a menu item
    question: How do I look up a single option set on a menu item?
  - id: UpdateMenuItemOptionSet
    intent: Update an option set on a menu item
    question: Can I change the choices offered on a menu item?
  - id: DeleteMenuItemOptionSet
    intent: Delete an option set from a menu item
    question: How do I remove a choice from a menu item?
  - id: UploadOptionSetImage
    intent: Upload an image to an option set
    question: Can I add a picture to a menu item choice?
  - id: DeleteOptionSetImage
    intent: Remove an image from an option set
    question: How do I take a picture off a menu item choice?
  phrasing_ops: 7
  slug: flipdish-menuoptionsets-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Menus.
  name: Flipdish Menus API
  phrasing_intents:
  - id: GetMenusByAppId
    intent: List menus for an app
    question: Which menus are available for my app?
  - id: CreateNewMenuForApp
    intent: Create a menu (deprecated sync)
    question: Can I still create a menu with the older sync endpoint?
  - id: GetMenuById
    intent: Get a menu
    question: What sections and tax rates does a particular menu have?
  - id: UpdateMenu
    intent: Update a menu
    question: Can I change the tax type or section behaviour of an existing menu?
  - id: DeleteMenu
    intent: Mark a menu as deleted
    question: How do I delete a menu so it's no longer shown?
  - id: GetMenuTaxDetails
    intent: Get a menu's tax details
    question: What tax rates apply to a menu?
  - id: GetMenuName
    intent: Get a menu's name
    question: What is the name of a particular menu?
  - id: SetMenuName
    intent: Rename a menu
    question: How do I rename a menu's name?
  phrasing_ops: 31
  slug: flipdish-menus-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Menu Section Items.
  name: Flipdish MenuSectionItems API
  phrasing_intents:
  - id: GetMenuItems
    intent: List items in a menu section
    question: What items are in a particular section of my menu?
  - id: CreateMenuSectionItem
    intent: Add an item to a menu section
    question: How do I add a new dish to a section of my menu?
  - id: GetMenuItemById
    intent: Get one item from a menu section
    question: How do I look up a single item in a menu section by its ID?
  - id: UpdateMenuSectionItem
    intent: Update an item in a menu section
    question: How do I change the price or description of an item already in a menu section?
  - id: DeleteMenuSectionItem
    intent: Remove an item from a menu section
    question: How do I remove a dish from a menu section?
  - id: CreateMenuSectionItemFromCatalogItems
    intent: Add several catalog items to a menu section
    question: Can I add a batch of catalog items to a menu section at once?
  - id: CloneMenuSectionItem
    intent: Clone a menu section item
    question: How do I duplicate an existing menu item into the same section?
  - id: UploadMenuSectionItemImage
    intent: Upload an image to a menu section item
    question: How do I upload a photo for a menu item?
  phrasing_ops: 11
  slug: flipdish-menusectionitems-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Menu Sections.
  name: Flipdish MenuSections API
  phrasing_intents:
  - id: GetMenuSections
    intent: List sections of a menu
    question: What sections are in a menu?
  - id: CreateMenuSection
    intent: Add a section to a menu
    question: How do I add a new section to a menu?
  - id: GetMenuSectionById
    intent: Get a menu section
    question: How do I look up one section of a menu by ID?
  - id: UpdateMenuSection
    intent: Update a menu section
    question: Can I hide a menu section from customers?
  - id: DeleteMenuSection
    intent: Delete a menu section
    question: How do I remove a section from a menu?
  - id: CloneMenuSection
    intent: Clone a menu section
    question: Can I duplicate a section to another menu?
  - id: UploadMenuSectionImage
    intent: Upload an image for a menu section
    question: How do I add a picture to a menu section?
  - id: DeleteMenuSectionImage
    intent: Remove a menu section's image
    question: How do I clear the picture from a menu section?
  phrasing_ops: 11
  slug: flipdish-menusections-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Menus Nutrition Info.
  name: Flipdish MenusNutritionInfo API
  phrasing_intents:
  - id: GetMenuNutritionInfoByMenuId
    intent: Get a menu's nutrition info
    question: What allergens and nutrition facts are on a menu?
  - id: AddOrUpdateMenuNutritionInfoByMenuId
    intent: Add or update a menu's nutrition info
    question: How do I add or update the nutrition facts for an entire menu?
  - id: DeleteMenuNutritionInfoByMenuId
    intent: Delete a menu's nutrition info
    question: How do I remove all nutrition information from a menu?
  - id: GetAllergens
    intent: List allergens for a menu app
    question: What allergens are supported for a menu app?
  - id: AddOrUpdateMenuItemNutritionInfo
    intent: Add or update a menu item's nutrition info
    question: How do I add nutrition facts to a single menu item?
  - id: AddOrUpdateMenuItemOptionSetItemNutritionInfo
    intent: Add or update an optionset item's nutrition info
    question: How do I add or update the nutrition info for a single optionset item on a menu item?
  phrasing_ops: 6
  slug: flipdish-menusnutritioninfo-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Menus Nutrition Info V2.
  name: Flipdish MenusNutritionInfoV2 API
  phrasing_intents:
  - id: GetMenuNutritionInfoV2ByMenuId
    intent: Get a menu's nutrition info
    question: What nutrition facts are on a menu, like calories and allergens?
  - id: GetAllergensV2
    intent: List allergens
    question: Which allergens are supported for menu nutrition?
  - id: AddOrUpdateMenuItemNutritionInfoV2
    intent: Add or update a menu item's nutrition
    question: How do I add allergens to a menu item?
  - id: AddOrUpdateMenuItemOptionSetItemNutritionInfoV2
    intent: Add or update an option set item's nutrition
    question: How do I add allergens to an option set item?
  phrasing_ops: 4
  slug: flipdish-menusnutritioninfov2-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Menu Zones.
  name: Flipdish MenuZones API
  phrasing_intents:
  - id: GetMenuZonesForMenuId
    intent: List the zones on a menu
    question: What zones are set up on a menu?
  - id: AddMenuZone
    intent: Add a zone to a menu
    question: How do I add a new zone to a menu?
  - id: GetMenuZone
    intent: Get one menu zone
    question: What name and image does a specific menu zone have?
  - id: UpdateMenuZone
    intent: Update a menu zone
    question: How do I rename an existing menu zone?
  - id: DeleteMenuZone
    intent: Delete a menu zone
    question: How do I remove a zone from a menu?
  - id: SetMenuZoneDescription
    intent: Set a menu zone's description
    question: How do I add a description to a menu zone?
  - id: FlipMenuZones
    intent: Swap two menu zones
    question: How do I swap the positions of two menu zones?
  - id: SetMenuZoneName
    intent: Rename a menu zone
    question: How can I change the title of a zone on one of my menus?
  phrasing_ops: 11
  slug: flipdish-menuzones-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Metafield Definitions.
  name: Flipdish MetafieldDefinitions API
  phrasing_intents:
  - id: GetOwnerEntityConfigurations
    intent: List metafield definitions for an app
    question: Which metafield definitions are available for my app?
  - id: GetMetafieldDefinitionByKey
    intent: Get one metafield definition
    question: What type and behaviors does a particular metafield definition have?
  - id: UpdateMetafieldDefinition
    intent: Update a metafield definition
    question: Can I rename or change the description of an existing metafield definition?
  - id: GetMetafieldDefinitions
    intent: List metafield definitions for an owner entity
    question: What metafield definitions exist for a given entity like menu or order?
  - id: CreateMetafieldDefinition
    intent: Create a metafield definition
    question: How do I add a custom metafield to an owner entity?
  - id: GetOwnerEntityRecommendations
    intent: Get MetafieldDefinition recommendations for an owner entity
    question: Which metafield definitions are recommended for a given owner entity?
  phrasing_ops: 6
  slug: flipdish-metafielddefinitions-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Onboarding.
  name: Flipdish Onboarding API
  phrasing_intents:
  - id: Onboarding_GetOnboardingConfig
    intent: Get the onboarding config for a client
    question: Is onboarding enabled for my client?
  - id: Onboarding_UpdateOnboardingConfig
    intent: Update the onboarding config for a client
    question: How do I turn on onboarding for a client?
  - id: Onboarding_GetOnboardingConfigs
    intent: List onboarding configs for a client
    question: Which onboarding configs exist for a client?
  - id: Onboarding_GetOnboardingItems
    intent: Get onboarding items for a store
    question: What onboarding tasks are left for a store?
  - id: Onboarding_GetOnboardingItemsV2
    intent: List a store's onboarding items
    question: What tasks does the onboarding checklist for a store need to complete?
  - id: Onboarding_UpdateOnboardingConfigById
    intent: Update an onboarding config by id
    question: Can I change one onboarding config by its id?
  - id: Onboarding_UpdateOnboardingItem
    intent: Set a store onboarding item's status
    question: How do I mark a store onboarding task as complete?
  - id: Onboarding_UpdateOnboardingItemV2
    intent: Mark an app-wide onboarding item done
    question: Can I tick off an onboarding item across all stores?
  phrasing_ops: 8
  slug: flipdish-onboarding-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Order Batching Configuration.
  name: Flipdish OrderBatchingConfiguration API
  phrasing_intents:
  - id: Get
    intent: Get a store's order batching configuration
    question: What order batching interval is set for my store?
  - id: Post
    intent: Set a store's order batching configuration
    question: How do I change the order batching interval for a store?
  phrasing_ops: 2
  slug: flipdish-orderbatchingconfiguration-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Orders.
  name: Flipdish Orders API
  phrasing_intents:
  - id: GetOrderById
    intent: Get an order
    question: Can I fetch one order by its ID?
  - id: GetDeliveryInformation
    intent: Get an order's delivery information
    question: What delivery address and tracking info is on an order?
  - id: UpdateDeliveryInformation
    intent: Update an order's delivery information
    question: Can I update the delivery status of an order?
  - id: GetFulfillmentState
    intent: Get an order's fulfillment state
    question: What fulfillment state is an order in?
  - id: UpdateFulfillmentState
    intent: Update an order's fulfillment state
    question: Can I change an order's fulfillment status?
  - id: GetFulfillmentStatusWithDetailsAndActions
    intent: Get fulfillment status with details and actions
    question: What actions can I take on an order's fulfillment state?
  - id: SearchFulfillmentStatuses
    intent: Look up fulfillment statuses for orders
    question: Can I check the fulfillment status of several orders at once?
  - id: GetReadyToProcess
    intent: List orders ready to process
    question: Which orders are ready for the kitchen to process?
  phrasing_ops: 15
  slug: flipdish-orders-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Payments.
  name: Flipdish Payments API
  phrasing_intents:
  - id: GetOrderPaymentInformation
    intent: Check how much of an order can be refunded
    question: How much of an order can I still refund?
  phrasing_ops: 1
  slug: flipdish-payments-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Payout Reports.
  name: Flipdish PayoutReports API
  phrasing_intents:
  - id: GetPayoutReport3Overview
    intent: Get the overview of a payout report
    question: What does the overall payout report for a bank account look like?
  - id: GetPayoutReport3Stores
    intent: List stores in a payout report
    question: Which stores are included in a payout report?
  - id: GetPayoutReport3Details
    intent: Get details of a payout report
    question: Can I see the individual transactions behind a payout?
  - id: GetPayoutReport3RefundedOrders
    intent: List refunded orders in a payout report
    question: Which refunded orders were included in a payout?
  - id: GetPayoutReport3PropertyDetails
    intent: Get property totals on a payout report
    question: What are the property totals on a payout report?
  phrasing_ops: 5
  slug: flipdish-payoutreports-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Payouts.
  name: Flipdish Payouts API
  phrasing_intents:
  - id: GetPayout
    intent: Get one payout
    question: How do I see the details of a single payout?
  - id: GetPayoutSummaries
    intent: Summarize payouts
    question: How much has been paid out to each bank account?
  - id: GetPayouts
    intent: List payouts
    question: Which payouts have been made to my bank accounts?
  - id: GetPayoutOrders
    intent: List orders in a payout
    question: Which orders made up a particular payout?
  - id: GetPayoutRefunds
    intent: List refunds on a payout
    question: Which refunds were issued against a payout?
  - id: GetPayoutChargebacks
    intent: List chargebacks on a payout
    question: Which chargebacks were raised against a payout?
  - id: GetPayoutOtherCharges
    intent: List other charges on a payout
    question: Which other charges were applied to a payout?
  phrasing_ops: 7
  slug: flipdish-payouts-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Processing Fee Configs.
  name: Flipdish ProcessingFeeConfigs API
  phrasing_intents:
  - id: GetProcessingFeeConfigsByStoreIds
    intent: Get processing fee configs for stores
    question: What processing fee config applies to each of my stores?
  phrasing_ops: 1
  slug: flipdish-processingfeeconfigs-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Receipts.
  name: Flipdish Receipts API
  phrasing_intents:
  - id: GetReceipt
    intent: Get a receipt for an order
    question: Can I get the receipt for a completed order?
  phrasing_ops: 1
  slug: flipdish-receipts-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Restaurant Vouchers Pay Green.
  name: Flipdish RestaurantVouchersPayGreen API
  phrasing_intents:
  - id: GetPayGreenConfigurations
    intent: Get the PayGreen configuration
    question: What PayGreen configuration is set up for my restaurant?
  - id: CreatePayGreenConfiguration
    intent: Create a PayGreen configuration
    question: How do I set up PayGreen for my restaurant?
  - id: GetElegibleStores
    intent: List stores eligible for PayGreen
    question: Which stores can use PayGreen?
  - id: GetStorePayGreenConfiguration
    intent: Get a store's PayGreen configuration
    question: Which PayGreen configuration is a specific store using?
  - id: UpdateStorePayGreenConfiguration
    intent: Activate or deactivate a store's PayGreen
    question: How do I turn PayGreen on or off for one store?
  - id: ListPayGreenConfigurations
    intent: Get one PayGreen configuration
    question: What are the details of a particular PayGreen configuration?
  - id: UpdatePayGreenConfiguration
    intent: Rename or reassign a PayGreen configuration
    question: Can I rename a PayGreen configuration?
  - id: DeletePayGreenConfiguration
    intent: Delete a PayGreen configuration
    question: How do I remove a PayGreen configuration?
  phrasing_ops: 9
  slug: flipdish-restaurantvoucherspaygreen-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Search.
  name: Flipdish Search API
  phrasing_intents:
  - id: SearchRestaurants
    intent: Search restaurants by keyword
    question: Which restaurants serve pizza in a given country?
  phrasing_ops: 1
  slug: flipdish-search-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Sms Provider Credentials.
  name: Flipdish SmsProviderCredentials API
  phrasing_intents:
  - id: GetBrandSmsProviderCredentials
    intent: Get a brand's SMS provider credentials
    question: What SMS credentials are configured for my brand?
  - id: GetBrandSmsProviderCredentialByServiceType
    intent: Get one SMS provider credential for a brand
    question: What sender ID is set for a specific SMS service type on my brand?
  - id: SmsProviderCredentialUpdate
    intent: Update a brand's SMS provider credential
    question: How do I change the sender ID or auth token for a brand's SMS provider?
  - id: SmsProviderCredentialDelete
    intent: Delete a brand's SMS provider credential
    question: Can I remove the SMS credentials for a brand?
  - id: SmsProviderCredentialsBulkUpsert
    intent: Bulk upsert SMS provider credentials
    question: Can I set SMS credentials for many brands in one request?
  phrasing_ops: 5
  slug: flipdish-smsprovidercredentials-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Store Groups.
  name: Flipdish StoreGroups API
  phrasing_intents:
  - id: GetStoreGroup
    intent: Get a store group
    question: How do I look up one store group by its ID?
  - id: UpdateStoreGroup
    intent: Rename or change a store group's currency
    question: Can I rename a store group or change the currency it uses?
  - id: RemoveStoreGroup
    intent: Delete a store group
    question: How do I delete a store group?
  - id: GetStoreGroups
    intent: List a store group app's store groups
    question: Which store groups belong to my app?
  - id: CreateStoreGroup
    intent: Create a store group
    question: How do I create a new store group for my app?
  - id: GetStoreGroupsExtended
    intent: List store groups with radius filtering
    question: Can I list store groups grouped within a radius of a location?
  - id: SetCustomerMessages
    intent: Set delivery and pickup messages for a store group
    question: How do I show a custom message on the delivery menu for a store group?
  - id: AssignStoresToStoreGroup
    intent: Assign stores to a store group
    question: How do I add stores to an existing store group?
  phrasing_ops: 8
  slug: flipdish-storegroups-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Store Order Capacity.
  name: Flipdish StoreOrderCapacity API
  phrasing_intents:
  - id: GetStoreOrderCapacity
    intent: Get a store's order capacity
    question: How many orders can a store take each day?
  - id: UpdateStoreOrderCapacityConfig
    intent: Update a store's order capacity periods
    question: How do I change the order capacity periods for one of my stores in Flipdish?
  phrasing_ops: 2
  slug: flipdish-storeordercapacity-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Stores.
  name: Flipdish Stores API
  phrasing_intents:
  - id: GetStoreById
    intent: Get a store's details
    question: What are the details of a specific store?
  - id: UpdateStore
    intent: Update a store's settings
    question: How do I change a store's phone number or hours?
  - id: GetStoreFeeConfig
    intent: Get a store's fee configuration
    question: What are the fees configured for a store?
  - id: GetStoreLeadTimes
    intent: Get a store's lead times
    question: How long does it take to prepare food for a store?
  - id: SetStoreLeadTimes
    intent: Set a store's lead times
    question: How do I change how long it takes for a store to prepare orders?
  - id: GetBankAccountForStore
    intent: Get a store's bank account
    question: What bank account is linked to a store?
  - id: GetStoreServiceCharge
    intent: Get a store's service charge
    question: What service charge is set on a store?
  - id: ConfigureStoreServiceCharge
    intent: Configure a store's service charge
    question: How do I turn on a service charge for a store?
  phrasing_ops: 40
  slug: flipdish-stores-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Stripe Custom Connect.
  name: Flipdish StripeCustomConnect API
  phrasing_intents:
  - id: GetCustomConnect
    intent: Get a store's custom Stripe connect details
    question: Which Stripe connected account is linked to my store?
  - id: StripeCustomConnect_Refresh
    intent: Refresh a Stripe custom connect link
    question: How do I get a new Stripe connect link for a link request?
  - id: CreateBankAccountAndConnectedAccount
    intent: Create a bank account and connected account
    question: How do I add a new bank account and create a connected Stripe account?
  - id: CreateStripeConnectedAccount
    intent: Create a connected account from a bank account
    question: How do I turn a bank account into a Stripe connected account?
  - id: SetBankAccountBusinessType
    intent: Set a connected bank account's business type
    question: How do I mark a Stripe-connected bank account as a business account?
  - id: UpdateBankAccountDetails
    intent: Update a bank account's details
    question: How do I correct the IBAN on a bank account?
  - id: CreateStripeConnectedAccountLink
    intent: Create a link to onboard a connected account
    question: How do I send a merchant a link to set up their connected account?
  - id: UpdatePayoutSchedule
    intent: Change a connected account's payout schedule
    question: How do I change a connected account's payout schedule?
  phrasing_ops: 8
  slug: flipdish-stripecustomconnect-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Stuart.
  name: Flipdish Stuart API
  phrasing_intents:
  - id: Stuart_GetStuartSettings
    intent: Get Stuart delivery settings for a store
    question: What Stuart delivery settings are configured for my store?
  - id: Stuart_PostStuartSettings
    intent: Set Stuart delivery settings for a store
    question: How do I connect Stuart to my store?
  - id: Stuart_GetJob
    intent: Get a Stuart delivery job
    question: What is the status of a Stuart delivery job?
  - id: Stuart_CancelJob
    intent: Cancel a Stuart delivery job
    question: How do I cancel a Stuart delivery job?
  phrasing_ops: 4
  slug: flipdish-stuart-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Subscriptions.
  name: Flipdish Subscriptions API
  phrasing_intents:
  - id: GetSubscriptionById
    intent: Get a subscription
    question: How do I look up one subscription by its ID?
  - id: HasCustomerGotPaymentMethodOnFile
    intent: Check if a customer has a payment method
    question: Does a customer have a payment method on file?
  - id: GetSubscriptionsForApp
    intent: List subscriptions for an app
    question: Which subscriptions exist in my app?
  phrasing_ops: 3
  slug: flipdish-subscriptions-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Teammates.
  name: Flipdish Teammates API
  phrasing_intents:
  - id: GetTeammatesByAppId
    intent: List the team members of an app
    question: Who are the team members of my Flipdish app?
  - id: CreateTeammate
    intent: Invite a teammate to an app
    question: How do I invite a new teammate to my app?
  - id: GetTeammateByAppIdAndTeammateId
    intent: Get one teammate of an app
    question: What access level does a specific teammate have?
  - id: UpdateTeammate
    intent: Change a teammate's access
    question: How do I change a teammate's access level?
  - id: DeleteTeammate
    intent: Remove a teammate from an app
    question: How do I remove a teammate from my app?
  - id: Teammates_PendingInvitations
    intent: List pending teammate invitations
    question: Which teammate invitations are still pending?
  - id: Teammates_AcceptInvitation
    intent: Accept a teammate invitation
    question: How do I accept a teammate invitation from the mobile app?
  - id: RedeemInvitation
    intent: Redeem a teammate invitation
    question: Can I redeem a teammate invitation code?
  phrasing_ops: 11
  slug: flipdish-teammates-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Terminal Iot.
  name: Flipdish TerminalIot API
  phrasing_intents:
  - id: GetTerminalIotConnection
    intent: Connect a terminal to IoT
    question: How do I connect a terminal to the IoT service?
  phrasing_ops: 1
  slug: flipdish-terminaliot-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Tips.
  name: Flipdish Tips API
  phrasing_intents:
  - id: TipConfig.Get
    intent: Get a store's tip settings
    question: Are tips enabled for this store?
  - id: TipConfig.Upsert
    intent: Set a store's tip settings
    question: How do I turn on tips for a store?
  phrasing_ops: 2
  slug: flipdish-tips-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Users.
  name: Flipdish Users API
  phrasing_intents:
  - id: GetRoles
    intent: List user roles
    question: Which user roles exist in Flipdish?
  - id: GetUserById
    intent: Get a user
    question: How do I look up a user by their ID?
  - id: GetRolesAndUnassignedRoles
    intent: List a user's roles and unassigned roles
    question: Which roles is a user assigned, and which are still unassigned?
  - id: GetUserNotes
    intent: Get a user's notes
    question: What notes have been added about a user?
  - id: GetUserOrderByIdForAdmin
    intent: Get an order placed by a user
    question: How do I pull up one order a user placed?
  - id: GetRestaurantUserStores
    intent: List stores a restaurant user has access to
    question: Which stores can a restaurant user see?
  - id: GetRestaurantUserAccounts
    intent: List restaurant accounts a restaurant user has
    question: What restaurant accounts does a restaurant user have?
  - id: GetPreviousOrderCountForStore
    intent: Get a user's previous order count at a store
    question: How many times has a user ordered at a store before?
  phrasing_ops: 32
  slug: flipdish-users-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Vouchers.
  name: Flipdish Vouchers API
  phrasing_intents:
  - id: GetVoucherById
    intent: Get a voucher by id
    question: How do I look up a voucher's details from its id?
  - id: UpdateVoucher
    intent: Update a voucher's details
    question: How do I change the discount amount on an existing voucher?
  - id: GetVoucherByCode
    intent: Look up a voucher by code
    question: Is a particular promotional voucher still valid?
  - id: GetVouchersByCustomerForApp
    intent: List a customer's vouchers
    question: Which vouchers have been issued to a particular customer?
  - id: GetVoucherValidityPeriods
    intent: Get a voucher's validity periods
    question: When is a voucher valid each day?
  - id: GetVoucherStatsById
    intent: Get a voucher's redemption stats
    question: How many times has a voucher been redeemed?
  - id: GetVouchers
    intent: List vouchers
    question: How do I list all vouchers in an app?
  - id: CreateVoucher
    intent: Create a voucher
    question: How do I create a new discount voucher?
  phrasing_ops: 10
  slug: flipdish-vouchers-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Webhooks.
  name: Flipdish Webhooks API
  phrasing_intents:
  - id: GetWebhookEventNames
    intent: List webhook event names
    question: Which events can I subscribe a webhook to?
  - id: GetWebhookSubscriptions
    intent: List webhook subscriptions
    question: What webhook subscriptions exist for my OAuth app?
  - id: CreateWebhookSubscription
    intent: Subscribe to webhook events
    question: How do I get Flipdish to POST order events to my server?
  - id: GetWebhookEventNamesBySubscriptionId
    intent: List events on a webhook subscription
    question: Which events are enabled on a particular webhook subscription?
  - id: GetWebhookEventSample
    intent: Get a sample webhook payload
    question: Can I see what a webhook payload looks like before subscribing?
  - id: GetWebhookLogs
    intent: Get webhook delivery logs
    question: Did my webhook subscription receive the events it subscribed to?
  - id: UpdateWebhookSubscription
    intent: Update a webhook subscription
    question: How do I change the callback URL of an existing webhook subscription?
  - id: DeleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop webhook events from being sent to my server?
  phrasing_ops: 10
  slug: flipdish-webhooks-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: Operations for Website.
  name: Flipdish Website API
  phrasing_intents:
  - id: GetIndexConfiguration
    intent: Get the website index configuration
    question: How do I see which sections are enabled on my restaurant's website?
  - id: SetIndexConfiguration
    intent: Configure sections on the website
    question: How do I turn on the contact form section on my website?
  - id: Website_CheckNow
    intent: Check the website DNS settings
    question: How do I verify my website's DNS records?
  - id: AddTestimonial
    intent: Add a testimonial to the website
    question: How do I add a customer testimonial to my restaurant's website?
  - id: UploadWebsiteImage
    intent: Upload an image to the website
    question: How do I upload a logo image to my website?
  - id: EditTestimonial
    intent: Edit a testimonial on the website
    question: How do I change the message of an existing testimonial?
  - id: DeleteTestimonial
    intent: Delete a testimonial from the website
    question: How do I remove a testimonial from my website?
  - id: DeleteWebsiteImage
    intent: Delete an image from the website
    question: How do I remove a logo image from my website?
  phrasing_ops: 8
  slug: flipdish-website-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for White Label Builds.
  name: Flipdish WhiteLabelBuilds API
  phrasing_intents:
  - id: HealthCheck
    intent: Check the white label builds service
    question: Is the white label builds service up?
  - id: SubmitAndroidBuild
    intent: Submit an Android build for an app
    question: How do I build an Android app for a white label?
  - id: SubmitIosApps
    intent: Submit iOS builds for several apps
    question: Can I submit iOS builds for multiple white label apps at once?
  - id: SubmitIosBuild
    intent: Submit an iOS build for an app
    question: How do I submit an iOS build for a white label app?
  - id: SubmitAndroidApps
    intent: Submit white label Android apps for build
    question: How do I get my white label Android apps built?
  phrasing_ops: 5
  slug: flipdish-whitelabelbuilds-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for White Label Config.
  name: Flipdish WhiteLabelConfig API
  phrasing_intents:
  - id: HealthCheck
    intent: Check the white label config service
    question: Is the white label config service up?
  - id: GetWhiteLabelConfig
    intent: Get a white label config by ID
    question: How do I fetch the white label config for a white label ID?
  - id: GetWhiteLabelConfigByAppNameId
    intent: Get a white label config by app name ID
    question: Can I look up a white label config by its app name ID?
  - id: GetAppGeneralConfig
    intent: Get an app's general white label settings
    question: What general settings are configured for an app's white label?
  - id: UpdateAppGeneralConfig
    intent: Update an app's general white label settings
    question: How do I turn on delivery for an app's white label?
  - id: GetAppStoreConfig
    intent: Get an app's App Store settings
    question: What App Store settings are configured for an app?
  - id: UpdateAppStoreConfig
    intent: Update an app's App Store settings
    question: How do I set the App Store name for an app?
  - id: GetPlayStoreConfig
    intent: Get a white-labeled Android Play Store config
    question: How do I see the Play Store metadata Flipdish configures for my white-labeled app?
  phrasing_ops: 10
  slug: flipdish-whitelabelconfig-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The EndUserFees API from Flipdish — 2 operation(s) for enduserfees.
  name: Flipdish End User Fees API
  phrasing_intents:
  - id: GetEndUserFeesForStore
    intent: List end user fees for a store
    question: What end user fees are set up for my store?
  - id: CreateEndUserFeeConfig
    intent: Add an end user fee for a channel and payment method
    question: How do I charge a percentage fee on card payments?
  - id: SetV2FeeCalculation
    intent: Enable tiered end user fee calculation
    question: Can I turn on the tiered fee calculation for end user fees?
  phrasing_ops: 3
  slug: flipdish-enduserfees-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The IntegrationMetadataCatalogue API from Flipdish — 1 operation(s) for integrationmetadatacatalogue.
  name: Flipdish Integration Metadata Catalogue API
  phrasing_intents:
  - id: IntegrationMetadataCatalogue.GetPixelPointProducts
    intent: List Pixel Point products for a store
    question: Which Pixel Point products are available in a store?
  phrasing_ops: 1
  slug: flipdish-integrationmetadatacatalogue-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The WhiteLabelContactFormType API from Flipdish — 1 operation(s) for whitelabelcontactformtype.
  name: Flipdish White Label Contact Form Type API
  phrasing_intents:
  - id: GetAppContactFormType
    intent: Get the contact form type for a white-label app
    question: Which contact form type is set up for my white-label app?
  - id: UpdateAppContactFormType
    intent: Set the contact form type for a white-label app
    question: How do I change the contact form type on my white-label app?
  phrasing_ops: 2
  slug: flipdish-whitelabelcontactformtype-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The WebOrderPage API from Flipdish — 1 operation(s) for weborderpage.
  name: Flipdish Web Order Page API
  slug: flipdish-weborderpage-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The App Store API from Flipdish — 2 operation(s) for app store.
  name: Flipdish App Store API
  phrasing_intents:
  - id: GetAppStoreApp
    intent: Get an app store app
    question: How do I look up one app in the app store by its ID?
  - id: GetAppStoreApps
    intent: Search the app store
    question: Which apps are available in the app store?
  phrasing_ops: 2
  slug: flipdish-app-store-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Audit Logs API from Flipdish — 2 operation(s) for audit logs.
  name: Flipdish Audit Logs API
  phrasing_intents:
  - id: AddOrderAuditLog
    intent: Add an audit log entry for an order
    question: How do I log an action taken on an order for compliance?
  - id: AddStoreAuditLogEvent
    intent: Add an audit log event for a store
    question: How do I record a store-level action in the audit log?
  phrasing_ops: 2
  slug: flipdish-audit-logs-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Authorization Tokens API from Flipdish — 2 operation(s) for authorization tokens.
  name: Flipdish Authorization Tokens API
  phrasing_intents:
  - id: GetAuthorizationTokens
    intent: Get authorization tokens for an OAuth app
    question: Which authorization tokens exist for a Flipdish OAuth app?
  - id: RevokeToken
    intent: Revoke an authorization token
    question: How do I revoke an OAuth token?
  phrasing_ops: 2
  slug: flipdish-authorization-tokens-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Bank Account API from Flipdish — 6 operation(s) for bank account.
  name: Flipdish Bank Account API
  phrasing_intents:
  - id: GetBankAccounts
    intent: List bank accounts
    question: Which bank accounts are set up for my app?
  - id: CreateBankAccount
    intent: Create a payout bank account
    question: How do I add a new payout bank account to my Flipdish app?
  - id: GetBankAccountById
    intent: Get a bank account
    question: What are the details of one bank account?
  - id: UpdateBankAccount
    intent: Update a bank account
    question: How do I change the IBAN on an existing bank account?
  - id: DeleteBankAccount
    intent: Delete a bank account
    question: How do I remove a bank account?
  - id: GetFieldDefinitions
    intent: List bank account field definitions
    question: What fields does a bank account need?
  - id: GetCountriesWithFieldDefinitions
    intent: List countries with bank account fields
    question: Which countries have bank account field definitions?
  - id: UpdateBankAccountState
    intent: Change a bank account state
    question: How do I approve a bank account's verification?
  phrasing_ops: 9
  slug: flipdish-bank-account-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Catalog Groups API from Flipdish — 4 operation(s) for catalog groups.
  name: Flipdish Catalog Groups API
  phrasing_intents:
  - id: GetGroupById
    intent: Get a catalog group
    question: How do I look up one menu group by its ID?
  - id: UpdateGroup
    intent: Update a catalog group
    question: Can I change the products in an existing menu group?
  - id: GetGroups
    intent: List catalog groups
    question: Which menu groups are available for a given app?
  - id: CreateGroup
    intent: Create a catalog group
    question: How do I add a new menu group to my app?
  - id: ArchiveGroup
    intent: Archive a catalog group
    question: Can I archive a menu group so it stops showing?
  - id: DuplicateGroup
    intent: Duplicate a catalog group
    question: Can I copy an existing menu group to make a new one?
  phrasing_ops: 6
  slug: flipdish-catalog-groups-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Catalog Items API from Flipdish — 4 operation(s) for catalog items.
  name: Flipdish Catalog Items API
  phrasing_intents:
  - id: GetCatalogItemById
    intent: Get a catalog item
    question: How do I look up one menu item by its ID?
  - id: UpdateCatalogItem
    intent: Update a catalog item
    question: How do I change the price or name of an existing menu item?
  - id: GetItems
    intent: List catalog items of a type
    question: How do I list all products or modifiers in a catalog app?
  - id: CreateCatalogItem
    intent: Add a catalog item
    question: How do I add a new product to a catalog app?
  - id: ArchiveCatalogItem
    intent: Archive a catalog item
    question: How do I hide a menu item from the catalog without deleting it?
  - id: DuplicateCatalogItem
    intent: Duplicate a catalog item
    question: How do I make a copy of a menu item?
  phrasing_ops: 6
  slug: flipdish-catalog-items-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Catalog Products API from Flipdish — 4 operation(s) for catalog products.
  name: Flipdish Catalog Products API
  phrasing_intents:
  - id: GetProductById
    intent: Get a product by id
    question: How do I look up one product in my catalog by its id?
  - id: UpdateProduct
    intent: Update a product
    question: How do I change the price of an existing product?
  - id: GetProducts
    intent: List products of a type
    question: How do I list all products of a given type in my app?
  - id: CreateProduct
    intent: Create a product
    question: How do I add a new product to my menu?
  - id: ArchiveProduct
    intent: Archive a product
    question: How do I remove a product from my menu without deleting it?
  - id: DuplicateProduct
    intent: Duplicate a product
    question: How do I make a copy of an existing product?
  phrasing_ops: 6
  slug: flipdish-catalog-products-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Location Areas API from Flipdish — 3 operation(s) for location areas.
  name: Flipdish Location Areas API
  phrasing_intents:
  - id: GetLocationAreasForStore
    intent: List a store's location areas
    question: Which location areas are set up for a store?
  - id: CreateLocationArea
    intent: Create a location area
    question: How do I add a new zone to a store?
  - id: GetLocationArea
    intent: Get a location area
    question: What is the name of one location area?
  - id: UpdateLocationArea
    intent: Rename or delete a location area
    question: How do I rename an existing location area?
  phrasing_ops: 4
  slug: flipdish-location-areas-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Mobile Apps API from Flipdish — 10 operation(s) for mobile apps.
  name: Flipdish Mobile Apps API
  phrasing_intents:
  - id: GetSubmissionDetails
    intent: Get a mobile app submission's details
    question: What details are recorded on a mobile app submission?
  - id: GetAppConfigSalesChannel
    intent: Get a mobile app's sales channel settings
    question: What sales channel settings are configured for my mobile app?
  - id: GetSubmissionStatus
    intent: Check a mobile app submission's status
    question: Has my mobile app submission been approved yet?
  - id: UpdateSubmissionStatus
    intent: Update a mobile app submission's status
    question: Can I change the status of a mobile app submission?
  - id: GetStatistics
    intent: Get mobile app statistics
    question: How many installs and revenue does my mobile app have?
  - id: Submission
    intent: Submit a mobile app
    question: How do I submit a new mobile app for review?
  - id: Resubmission
    intent: Resubmit a mobile app
    question: Can I resubmit a mobile app after it was rejected?
  - id: UpdateAppConfigSalesChannel
    intent: Update a mobile app's sales channel settings
    question: Can I change how my mobile app collects customer email?
  phrasing_ops: 11
  slug: flipdish-mobile-apps-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The OAuth Clients API from Flipdish — 7 operation(s) for oauth clients.
  name: Flipdish OAuth Clients API
  phrasing_intents:
  - id: OAuthClients_GetApplications
    intent: List OAuth client names for an app
    question: Which OAuth client names are registered for my app?
  - id: GetOAuthClientByClientId
    intent: Get an OAuth client by its ID
    question: How do I look up one OAuth client by its client ID?
  - id: UpdateOAuthApp
    intent: Update an OAuth app
    question: Can I change the redirect URIs or logo of an existing OAuth app?
  - id: DeleteOAuthApp
    intent: Delete an OAuth app
    question: How do I remove an OAuth app I no longer use?
  - id: GetOAuthClientSecret
    intent: Get an OAuth app's client secret
    question: Where do I find the client secret for an OAuth app?
  - id: GetOauthAccessToken
    intent: Get an OAuth app's access token
    question: How do I fetch the current access token for an OAuth app?
  - id: GetRedirectUris
    intent: List an OAuth app's redirect URIs
    question: Which redirect URIs are set on an OAuth app?
  - id: AddRedirectUri
    intent: Add a redirect URI to an OAuth app
    question: How do I add a new redirect URL to an OAuth app?
  phrasing_ops: 11
  slug: flipdish-oauth-clients-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Order Batches API from Flipdish — 2 operation(s) for order batches.
  name: Flipdish Order Batches API
  phrasing_intents:
  - id: GetOrderBatch
    intent: Get one order batch
    question: Can I fetch a single order batch by its ID?
  - id: GetAllOrderBatches
    intent: List order batches
    question: Which order batches have been created in my app?
  phrasing_ops: 2
  slug: flipdish-order-batches-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Payment Intents API from Flipdish — 1 operation(s) for payment intents.
  name: Flipdish Payment Intents API
  phrasing_intents:
  - id: GetPaymentIntent
    intent: Get a payment intent
    question: What is the status of a payment intent?
  phrasing_ops: 1
  slug: flipdish-payment-intents-api
- baseURL: https://api.flipdish.co
  baseurl_source: declared
  description: The Push Notifications API from Flipdish — 2 operation(s) for push notifications.
  name: Flipdish Push Notifications API
  phrasing_intents:
  - id: GetPushNotifications
    intent: List scheduled push notifications
    question: Which push notifications are scheduled for my app?
  - id: SchedulePushNotification
    intent: Schedule a push notification
    question: How do I send a push notification to my app's users?
  - id: UpdatePushNotification
    intent: Update a scheduled push notification
    question: Can I change the message of a scheduled push notification?
  - id: DeletePushNotification
    intent: Delete a scheduled push notification
    question: How do I cancel a scheduled push notification?
  phrasing_ops: 4
  slug: flipdish-push-notifications-api
artifact_total: 1362
collections:
- collection_type: postman
  name: Flipdish API - Apps Accounts API
  slug: postman-flipdish-accounts-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Address API
  slug: postman-flipdish-address-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Apm API
  slug: postman-flipdish-apm-api
- collection_type: postman
  name: Flipdish API - Accounts Apps API
  slug: postman-flipdish-apps-api
- collection_type: postman
  name: Flipdish API - Apps Accounts AppStore API
  slug: postman-flipdish-appstore-api
- collection_type: postman
  name: Flipdish API - Apps Accounts AppStoreConfigurations API
  slug: postman-flipdish-appstoreconfigurations-api
- collection_type: postman
  name: Flipdish API - Apps Accounts AppStoreDeveloper API
  slug: postman-flipdish-appstoredeveloper-api
- collection_type: postman
  name: Flipdish API - Apps Accounts AppStoreEntitlements API
  slug: postman-flipdish-appstoreentitlements-api
- collection_type: postman
  name: Flipdish API - Apps Accounts AuditLogs API
  slug: postman-flipdish-auditlogs-api
- collection_type: postman
  name: Flipdish API - Apps Accounts AuthorizationTokens API
  slug: postman-flipdish-authorizationtokens-api
- collection_type: postman
  name: Flipdish API - Apps Accounts BankAccount API
  slug: postman-flipdish-bankaccount-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Campaigns API
  slug: postman-flipdish-campaigns-api
- collection_type: postman
  name: Flipdish API - Apps Accounts CardReaders API
  slug: postman-flipdish-cardreaders-api
- collection_type: postman
  name: Flipdish API - Apps Accounts CatalogChanges API
  slug: postman-flipdish-catalogchanges-api
- collection_type: postman
  name: Flipdish API - Apps Accounts CatalogGroups API
  slug: postman-flipdish-cataloggroups-api
- collection_type: postman
  name: Flipdish API - Apps Accounts CatalogImages API
  slug: postman-flipdish-catalogimages-api
- collection_type: postman
  name: Flipdish API - Apps Accounts CatalogItems API
  slug: postman-flipdish-catalogitems-api
- collection_type: postman
  name: Flipdish API - Apps Accounts CatalogProducts API
  slug: postman-flipdish-catalogproducts-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Channels API
  slug: postman-flipdish-channels-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Clients API
  slug: postman-flipdish-clients-api
- collection_type: postman
  name: Flipdish API - Apps Accounts ContentSecurityPolicy API
  slug: postman-flipdish-contentsecuritypolicy-api
- collection_type: postman
  name: Flipdish API - Apps Accounts CrossSell API
  slug: postman-flipdish-crosssell-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Customers API
  slug: postman-flipdish-customers-api
- collection_type: postman
  name: Flipdish API - Apps Accounts DeliveryZone API
  slug: postman-flipdish-deliveryzone-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Device API
  slug: postman-flipdish-device-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Drivers API
  slug: postman-flipdish-drivers-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Events API
  slug: postman-flipdish-events-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Features API
  slug: postman-flipdish-features-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Files API
  slug: postman-flipdish-files-api
- collection_type: postman
  name: Flipdish API - Apps Accounts FirebaseApps API
  slug: postman-flipdish-firebaseapps-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Fpm API
  slug: postman-flipdish-fpm-api
- collection_type: postman
  name: Flipdish API - Apps Accounts FulfillmentStateConfiguration API
  slug: postman-flipdish-fulfillmentstateconfiguration-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Heartbeat API
  slug: postman-flipdish-heartbeat-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Home API
  slug: postman-flipdish-home-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Hydra API
  slug: postman-flipdish-hydra-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Intercom API
  slug: postman-flipdish-intercom-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Invoices API
  slug: postman-flipdish-invoices-api
- collection_type: postman
  name: Flipdish API - Apps Accounts KioskEntitlements API
  slug: postman-flipdish-kioskentitlements-api
- collection_type: postman
  name: Flipdish API - Apps Accounts KioskIot API
  slug: postman-flipdish-kioskiot-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Lightspeed API
  slug: postman-flipdish-lightspeed-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Location API
  slug: postman-flipdish-location-api
- collection_type: postman
  name: Flipdish API - Apps Accounts LocationAreas API
  slug: postman-flipdish-locationareas-api
- collection_type: postman
  name: Flipdish API - Apps Accounts LookerDashboard API
  slug: postman-flipdish-lookerdashboard-api
- collection_type: postman
  name: Flipdish API - Apps Accounts LookerSingleSignOn API
  slug: postman-flipdish-lookersinglesignon-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MenuOptionSetItems API
  slug: postman-flipdish-menuoptionsetitems-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MenuOptionSets API
  slug: postman-flipdish-menuoptionsets-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Menus API
  slug: postman-flipdish-menus-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MenuSectionItems API
  slug: postman-flipdish-menusectionitems-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MenuSections API
  slug: postman-flipdish-menusections-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MenusNutritionInfo API
  slug: postman-flipdish-menusnutritioninfo-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MenusNutritionInfoV2 API
  slug: postman-flipdish-menusnutritioninfov2-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MenuZones API
  slug: postman-flipdish-menuzones-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MetafieldDefinitions API
  slug: postman-flipdish-metafielddefinitions-api
- collection_type: postman
  name: Flipdish API - Apps Accounts MobileApps API
  slug: postman-flipdish-mobileapps-api
- collection_type: postman
  name: Flipdish API - Apps Accounts OAuthClients API
  slug: postman-flipdish-oauthclients-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Onboarding API
  slug: postman-flipdish-onboarding-api
- collection_type: postman
  name: Flipdish API - Apps Accounts OrderBatches API
  slug: postman-flipdish-orderbatches-api
- collection_type: postman
  name: Flipdish API - Apps Accounts OrderBatchingConfiguration API
  slug: postman-flipdish-orderbatchingconfiguration-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Orders API
  slug: postman-flipdish-orders-api
- collection_type: postman
  name: Flipdish API - Apps Accounts PaymentIntents API
  slug: postman-flipdish-paymentintents-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Payments API
  slug: postman-flipdish-payments-api
- collection_type: postman
  name: Flipdish API - Apps Accounts PayoutReports API
  slug: postman-flipdish-payoutreports-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Payouts API
  slug: postman-flipdish-payouts-api
- collection_type: postman
  name: Flipdish API - Apps Accounts PayoutsExport API
  slug: postman-flipdish-payoutsexport-api
- collection_type: postman
  name: Flipdish API - Apps Accounts ProcessingFeeConfigs API
  slug: postman-flipdish-processingfeeconfigs-api
- collection_type: postman
  name: Flipdish API - Apps Accounts PushNotifications API
  slug: postman-flipdish-pushnotifications-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Receipts API
  slug: postman-flipdish-receipts-api
- collection_type: postman
  name: Flipdish API - Apps Accounts RestaurantVouchersPayGreen API
  slug: postman-flipdish-restaurantvoucherspaygreen-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Search API
  slug: postman-flipdish-search-api
- collection_type: postman
  name: Flipdish API - Apps Accounts SmsProviderCredentials API
  slug: postman-flipdish-smsprovidercredentials-api
- collection_type: postman
  name: Flipdish API - Apps Accounts StoreGroups API
  slug: postman-flipdish-storegroups-api
- collection_type: postman
  name: Flipdish API - Apps Accounts StoreOrderCapacity API
  slug: postman-flipdish-storeordercapacity-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Stores API
  slug: postman-flipdish-stores-api
- collection_type: postman
  name: Flipdish API - Apps Accounts StripeCustomConnect API
  slug: postman-flipdish-stripecustomconnect-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Stuart API
  slug: postman-flipdish-stuart-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Subscriptions API
  slug: postman-flipdish-subscriptions-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Teammates API
  slug: postman-flipdish-teammates-api
- collection_type: postman
  name: Flipdish API - Apps Accounts TerminalIot API
  slug: postman-flipdish-terminaliot-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Tips API
  slug: postman-flipdish-tips-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Users API
  slug: postman-flipdish-users-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Vouchers API
  slug: postman-flipdish-vouchers-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Webhooks API
  slug: postman-flipdish-webhooks-api
- collection_type: postman
  name: Flipdish API - Apps Accounts Website API
  slug: postman-flipdish-website-api
- collection_type: postman
  name: Flipdish API - Apps Accounts WhiteLabelBuilds API
  slug: postman-flipdish-whitelabelbuilds-api
- collection_type: postman
  name: Flipdish API - Apps Accounts WhiteLabelConfig API
  slug: postman-flipdish-whitelabelconfig-api
- collection_type: open
  name: Flipdish API - Apps Accounts API
  slug: open-flipdish-accounts-api
- collection_type: open
  name: Flipdish API - Apps Accounts Address API
  slug: open-flipdish-address-api
- collection_type: open
  name: Flipdish API - Apps Accounts Apm API
  slug: open-flipdish-apm-api
- collection_type: open
  name: Flipdish API - Accounts Apps API
  slug: open-flipdish-apps-api
- collection_type: open
  name: Flipdish API - Apps
  slug: open-flipdish-apps
- collection_type: open
  name: Flipdish API - Apps Accounts AppStore API
  slug: open-flipdish-appstore-api
- collection_type: open
  name: Flipdish API - Apps Accounts AppStoreConfigurations API
  slug: open-flipdish-appstoreconfigurations-api
- collection_type: open
  name: Flipdish API - Apps Accounts AppStoreDeveloper API
  slug: open-flipdish-appstoredeveloper-api
- collection_type: open
  name: Flipdish API - Apps Accounts AppStoreEntitlements API
  slug: open-flipdish-appstoreentitlements-api
- collection_type: open
  name: Flipdish API - Apps Accounts AuditLogs API
  slug: open-flipdish-auditlogs-api
- collection_type: open
  name: Flipdish API - Apps Accounts AuthorizationTokens API
  slug: open-flipdish-authorizationtokens-api
- collection_type: open
  name: Flipdish API - Apps Accounts BankAccount API
  slug: open-flipdish-bankaccount-api
- collection_type: open
  name: Flipdish API - Apps Accounts Campaigns API
  slug: open-flipdish-campaigns-api
- collection_type: open
  name: Flipdish API - Apps Accounts CardReaders API
  slug: open-flipdish-cardreaders-api
- collection_type: open
  name: Flipdish API - Catalog
  slug: open-flipdish-catalog
- collection_type: open
  name: Flipdish API - Apps Accounts CatalogChanges API
  slug: open-flipdish-catalogchanges-api
- collection_type: open
  name: Flipdish API - Apps Accounts CatalogGroups API
  slug: open-flipdish-cataloggroups-api
- collection_type: open
  name: Flipdish API - Apps Accounts CatalogImages API
  slug: open-flipdish-catalogimages-api
- collection_type: open
  name: Flipdish API - Apps Accounts CatalogItems API
  slug: open-flipdish-catalogitems-api
- collection_type: open
  name: Flipdish API - Apps Accounts CatalogProducts API
  slug: open-flipdish-catalogproducts-api
- collection_type: open
  name: Flipdish API - Apps Accounts Channels API
  slug: open-flipdish-channels-api
- collection_type: open
  name: Flipdish API - Apps Accounts Clients API
  slug: open-flipdish-clients-api
- collection_type: open
  name: Flipdish API - Apps Accounts ContentSecurityPolicy API
  slug: open-flipdish-contentsecuritypolicy-api
- collection_type: open
  name: Flipdish API - Apps Accounts CrossSell API
  slug: open-flipdish-crosssell-api
- collection_type: open
  name: Flipdish API - Apps Accounts Customers API
  slug: open-flipdish-customers-api
- collection_type: open
  name: Flipdish API - Customers
  slug: open-flipdish-customers
- collection_type: open
  name: Flipdish API - Apps Accounts DeliveryZone API
  slug: open-flipdish-deliveryzone-api
- collection_type: open
  name: Flipdish API - Apps Accounts Device API
  slug: open-flipdish-device-api
- collection_type: open
  name: Flipdish API - Devices
  slug: open-flipdish-devices
- collection_type: open
  name: Flipdish API - Apps Accounts Drivers API
  slug: open-flipdish-drivers-api
- collection_type: open
  name: Flipdish API - Apps Accounts Events API
  slug: open-flipdish-events-api
- collection_type: open
  name: Flipdish API - Apps Accounts Features API
  slug: open-flipdish-features-api
- collection_type: open
  name: Flipdish API - Apps Accounts Files API
  slug: open-flipdish-files-api
- collection_type: open
  name: Flipdish API - Apps Accounts FirebaseApps API
  slug: open-flipdish-firebaseapps-api
- collection_type: open
  name: Flipdish API - Apps Accounts Fpm API
  slug: open-flipdish-fpm-api
- collection_type: open
  name: Flipdish API - Apps Accounts FulfillmentStateConfiguration API
  slug: open-flipdish-fulfillmentstateconfiguration-api
- collection_type: open
  name: Flipdish API - Apps Accounts Heartbeat API
  slug: open-flipdish-heartbeat-api
- collection_type: open
  name: Flipdish API - Apps Accounts Home API
  slug: open-flipdish-home-api
- collection_type: open
  name: Flipdish API - Apps Accounts Hydra API
  slug: open-flipdish-hydra-api
- collection_type: open
  name: Flipdish API - Apps Accounts Intercom API
  slug: open-flipdish-intercom-api
- collection_type: open
  name: Flipdish API - Apps Accounts Invoices API
  slug: open-flipdish-invoices-api
- collection_type: open
  name: Flipdish API - Apps Accounts KioskEntitlements API
  slug: open-flipdish-kioskentitlements-api
- collection_type: open
  name: Flipdish API - Apps Accounts KioskIot API
  slug: open-flipdish-kioskiot-api
- collection_type: open
  name: Flipdish API - Apps Accounts Lightspeed API
  slug: open-flipdish-lightspeed-api
- collection_type: open
  name: Flipdish API - Apps Accounts Location API
  slug: open-flipdish-location-api
- collection_type: open
  name: Flipdish API - Apps Accounts LocationAreas API
  slug: open-flipdish-locationareas-api
- collection_type: open
  name: Flipdish API - Apps Accounts LookerDashboard API
  slug: open-flipdish-lookerdashboard-api
- collection_type: open
  name: Flipdish API - Apps Accounts LookerSingleSignOn API
  slug: open-flipdish-lookersinglesignon-api
- collection_type: open
  name: Flipdish API - Marketing
  slug: open-flipdish-marketing
- collection_type: open
  name: Flipdish API - Apps Accounts MenuOptionSetItems API
  slug: open-flipdish-menuoptionsetitems-api
- collection_type: open
  name: Flipdish API - Apps Accounts MenuOptionSets API
  slug: open-flipdish-menuoptionsets-api
- collection_type: open
  name: Flipdish API - Apps Accounts Menus API
  slug: open-flipdish-menus-api
- collection_type: open
  name: Flipdish API - Menus
  slug: open-flipdish-menus
- collection_type: open
  name: Flipdish API - Apps Accounts MenuSectionItems API
  slug: open-flipdish-menusectionitems-api
- collection_type: open
  name: Flipdish API - Apps Accounts MenuSections API
  slug: open-flipdish-menusections-api
- collection_type: open
  name: Flipdish API - Apps Accounts MenusNutritionInfo API
  slug: open-flipdish-menusnutritioninfo-api
- collection_type: open
  name: Flipdish API - Apps Accounts MenusNutritionInfoV2 API
  slug: open-flipdish-menusnutritioninfov2-api
- collection_type: open
  name: Flipdish API - Apps Accounts MenuZones API
  slug: open-flipdish-menuzones-api
- collection_type: open
  name: Flipdish API - Apps Accounts MetafieldDefinitions API
  slug: open-flipdish-metafielddefinitions-api
- collection_type: open
  name: Flipdish API - Apps Accounts MobileApps API
  slug: open-flipdish-mobileapps-api
- collection_type: open
  name: Flipdish API - Apps Accounts OAuthClients API
  slug: open-flipdish-oauthclients-api
- collection_type: open
  name: Flipdish API - Apps Accounts Onboarding API
  slug: open-flipdish-onboarding-api
- collection_type: open
  name: Flipdish API - Apps Accounts OrderBatches API
  slug: open-flipdish-orderbatches-api
- collection_type: open
  name: Flipdish API - Apps Accounts OrderBatchingConfiguration API
  slug: open-flipdish-orderbatchingconfiguration-api
- collection_type: open
  name: Flipdish API - Apps Accounts Orders API
  slug: open-flipdish-orders-api
- collection_type: open
  name: Flipdish API - Orders
  slug: open-flipdish-orders
- collection_type: open
  name: Flipdish API - Apps Accounts PaymentIntents API
  slug: open-flipdish-paymentintents-api
- collection_type: open
  name: Flipdish API - Apps Accounts Payments API
  slug: open-flipdish-payments-api
- collection_type: open
  name: Flipdish API - Payments
  slug: open-flipdish-payments
- collection_type: open
  name: Flipdish API - Apps Accounts PayoutReports API
  slug: open-flipdish-payoutreports-api
- collection_type: open
  name: Flipdish API - Apps Accounts Payouts API
  slug: open-flipdish-payouts-api
- collection_type: open
  name: Flipdish API - Apps Accounts PayoutsExport API
  slug: open-flipdish-payoutsexport-api
- collection_type: open
  name: Flipdish API - Platform
  slug: open-flipdish-platform
- collection_type: open
  name: Flipdish API - Apps Accounts ProcessingFeeConfigs API
  slug: open-flipdish-processingfeeconfigs-api
- collection_type: open
  name: Flipdish API - Apps Accounts PushNotifications API
  slug: open-flipdish-pushnotifications-api
- collection_type: open
  name: Flipdish API - Apps Accounts Receipts API
  slug: open-flipdish-receipts-api
- collection_type: open
  name: Flipdish API - Apps Accounts RestaurantVouchersPayGreen API
  slug: open-flipdish-restaurantvoucherspaygreen-api
- collection_type: open
  name: Flipdish API - Apps Accounts Search API
  slug: open-flipdish-search-api
- collection_type: open
  name: Flipdish API - Apps Accounts SmsProviderCredentials API
  slug: open-flipdish-smsprovidercredentials-api
- collection_type: open
  name: Flipdish API - Apps Accounts StoreGroups API
  slug: open-flipdish-storegroups-api
- collection_type: open
  name: Flipdish API - Apps Accounts StoreOrderCapacity API
  slug: open-flipdish-storeordercapacity-api
- collection_type: open
  name: Flipdish API - Apps Accounts Stores API
  slug: open-flipdish-stores-api
- collection_type: open
  name: Flipdish API - Stores
  slug: open-flipdish-stores
- collection_type: open
  name: Flipdish API - Apps Accounts StripeCustomConnect API
  slug: open-flipdish-stripecustomconnect-api
- collection_type: open
  name: Flipdish API - Apps Accounts Stuart API
  slug: open-flipdish-stuart-api
- collection_type: open
  name: Flipdish API - Apps Accounts Subscriptions API
  slug: open-flipdish-subscriptions-api
- collection_type: open
  name: Flipdish API - Apps Accounts Teammates API
  slug: open-flipdish-teammates-api
- collection_type: open
  name: Flipdish API - Apps Accounts TerminalIot API
  slug: open-flipdish-terminaliot-api
- collection_type: open
  name: Flipdish API - Apps Accounts Tips API
  slug: open-flipdish-tips-api
- collection_type: open
  name: Flipdish API - Apps Accounts Users API
  slug: open-flipdish-users-api
- collection_type: open
  name: Flipdish API - Apps Accounts Vouchers API
  slug: open-flipdish-vouchers-api
- collection_type: open
  name: Flipdish API - Apps Accounts Webhooks API
  slug: open-flipdish-webhooks-api
- collection_type: open
  name: Flipdish API - Apps Accounts Website API
  slug: open-flipdish-website-api
- collection_type: open
  name: Flipdish API - Apps Accounts WhiteLabelBuilds API
  slug: open-flipdish-whitelabelbuilds-api
- collection_type: open
  name: Flipdish API - Apps Accounts WhiteLabelConfig API
  slug: open-flipdish-whitelabelconfig-api
common:
- group: auth
  href: https://artifacts.apis.io/flipdish/well-known/flipdish-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flipdish-www-security.txt
- group: design
  href: https://artifacts.apis.io/flipdish/rules/flipdish-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/flipdish-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flipdish/rules/flipdish-spectral-rules-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/flipdish-spectral-rules-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flipdish/rules/flipdish-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/flipdish-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-stores-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-stores-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-platform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-platform-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-payments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-payments-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-orders-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-orders-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-menus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-menus-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-marketing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-marketing-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-devices-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-devices-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-customers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-customers-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-catalog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-catalog-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipdish/json-ld/flipdish-apps-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipdish-apps-context.jsonld
- group: agent
  href: https://artifacts.apis.io/flipdish/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flipdish/data-model/flipdish-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flipdish-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://flipdish.com/security
- group: design
  href: https://artifacts.apis.io/flipdish/errors/flipdish-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flipdish-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flipdish/conformance/flipdish-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flipdish-conformance.yml
- group: other
  href: https://artifacts.apis.io/flipdish/overlays/flipdish-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flipdish-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/flipdish/llms/flipdish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flipdish-llms.txt
- group: agent
  href: https://artifacts.apis.io/flipdish/mcp/flipdish-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flipdish-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flipdish/well-known/flipdish-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flipdish-support-security.txt
- group: auth
  href: https://artifacts.apis.io/flipdish/well-known/flipdish-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flipdish-security.txt
- group: auth
  href: https://artifacts.apis.io/flipdish/well-known/flipdish-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flipdish-help-security.txt
- group: agent
  href: https://artifacts.apis.io/flipdish/well-known/flipdish-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flipdish-well-known.yml
- group: other
  href: https://artifacts.apis.io/flipdish/hosts/flipdish-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flipdish-hosts.yml
- group: build
  href: https://artifacts.apis.io/flipdish/integrations/flipdish-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flipdish-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flipdish/vendors/flipdish-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flipdish-vendors.yml
- group: build
  href: https://artifacts.apis.io/flipdish/packages/flipdish-packages.yml
  title: ''
  type: Packages
  url: packages/flipdish-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flipdish.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flipdish.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.flipdish.com/newsroom
- group: auth
  href: https://artifacts.apis.io/flipdish/security/flipdish-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flipdish-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/flipdish/capabilities/flipdish-capability-edges.yml
  title: Flipdish Business Capability Map
  type: CapabilityMap
  url: capabilities/flipdish-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/flipdish/overview
- group: agent
  href: https://artifacts.apis.io/flipdish/agentic-access/flipdish-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flipdish-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flipdish/security/flipdish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipdish-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flipdish/authentication/flipdish-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flipdish-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flipdish/scopes/flipdish-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flipdish-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.flipdish.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.flipdish.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.flipdish.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.flipdish.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.flipdish.com/docs/getting-started
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.flipdish.co/swagger/docs/v1.0
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flipdish.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://portal.flipdish.com/signup
- group: start
  title: ''
  type: Login
  url: https://portal.flipdish.com
- group: operate
  title: ''
  type: Support
  url: https://help.flipdish.com
- group: company
  title: ''
  type: Blog
  url: https://www.flipdish.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flipdish
- group: build
  title: SDK Organization
  type: GitHubOrganization
  url: https://github.com/flipdishbytes
- group: build
  title: .NET SDK
  type: SDKs
  url: https://www.nuget.org/packages/Flipdish/
- group: build
  title: .NET Core SDK
  type: SDKs
  url: https://www.nuget.org/packages/Flipdish.Core/
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/flipdishbytes/api-client-java
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/flipdishbytes/api-client-php
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/@flipdish/api-client-javascript
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/@flipdish/api-client-typescript
- group: build
  title: TypeScript SignalR Realtime Client
  type: SDKs
  url: https://www.npmjs.com/package/@flipdish/api-client-typescript-signalr
- group: build
  title: Integration Examples
  type: CodeExamples
  url: https://github.com/flipdishbytes/integration-examples
- group: build
  title: Flipdish Spectral Ruleset (API Design Guide)
  type: Tools
  url: https://github.com/flipdishbytes/spectral-rules
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.flipdish.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://ie.linkedin.com/company/flipdish
- group: other
  title: ''
  type: X
  url: https://twitter.com/flipdish
- group: commercial
  href: https://artifacts.apis.io/flipdish/plans/flipdish-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flipdish-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flipdish/rate-limits/flipdish-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flipdish-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flipdish/finops/flipdish-finops.yml
  title: ''
  type: FinOps
  url: finops/flipdish-finops.yml
- group: design
  href: https://artifacts.apis.io/flipdish/rules/flipdish-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/flipdish-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flipdish/vocabulary/flipdish-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flipdish-vocabulary.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/flipdishbytes/spectral-rules/blob/a7004f6615c93c9017c310e8e20543b1100cb602/.spectral.yaml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.flipdish.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flipdish.com/.well-known/agent-skills/index.json
created: '2026-06-02'
description: Flipdish is an online ordering and branded-app platform that gives restaurants and takeaways their own websites, mobile apps, kiosks, and order-management tools to take direct, commission-friendly orders. For developers and integration partners, Flipdish exposes a REST API (Flipdish Open API v1.0, base URL https://api.flipdish.co) documented in its Developer Hub, covering stores, orders, menus, catalog, customers, vouchers and campaigns, payouts and payments, apps and channels, devices, and platform resources, plus webhook/event subscriptions. Authentication uses OAuth 2.0 (implicit grant for first-party portal apps; client-credentials for server-to-server App Store apps). A Swagger specification at https://api.flipdish.co/swagger/docs/v1.0 and pre-generated SDKs (C#, Java, PHP, JavaScript, TypeScript, plus a SignalR realtime client) are published from the flipdishbytes GitHub org.
examples:
- key_count: 4
  name: Apps App Config Sales Channel Example
  slug: apps-app-config-sales-channel-example
- key_count: 10
  name: Apps App Config Update Model Example
  slug: apps-app-config-update-model-example
- key_count: 28
  name: Apps App Example
  slug: apps-app-example
- key_count: 15
  name: Apps App General Config Model Example
  slug: apps-app-general-config-model-example
- key_count: 27
  name: Apps App Store App Configuration Example
  slug: apps-app-store-app-configuration-example
- key_count: 12
  name: Apps App Store App Configuration Summary Example
  slug: apps-app-store-app-configuration-summary-example
- key_count: 23
  name: Apps App Store App Example
  slug: apps-app-store-app-example
- key_count: 10
  name: Apps App Store App Summary Example
  slug: apps-app-store-app-summary-example
- key_count: 6
  name: Apps App Store App Support Info Example
  slug: apps-app-store-app-support-info-example
- key_count: 15
  name: Apps App Store Config Model Example
  slug: apps-app-store-config-model-example
- key_count: 6
  name: Apps Channel Example
  slug: apps-channel-example
- key_count: 18
  name: Apps Create App Store App Example
  slug: apps-create-app-store-app-example
- key_count: 4
  name: Apps Execute Configuration Action Result Example
  slug: apps-execute-configuration-action-result-example
- key_count: 10
  name: Apps Field Example
  slug: apps-field-example
- key_count: 5
  name: Apps Field Group Example
  slug: apps-field-group-example
- key_count: 4
  name: Apps Firebase App Example
  slug: apps-firebase-app-example
- key_count: 14
  name: Apps Index Page Base Example
  slug: apps-index-page-base-example
- key_count: 16
  name: Apps Index Page Example
  slug: apps-index-page-example
- key_count: 9
  name: Apps Mobile Apps Statistics Example
  slug: apps-mobile-apps-statistics-example
- key_count: 8
  name: Apps Mobile Apps Submission Details Example
  slug: apps-mobile-apps-submission-details-example
- key_count: 6
  name: Apps Mobile Apps Submission Example
  slug: apps-mobile-apps-submission-example
- key_count: 9
  name: Apps Mobile Apps Submission Status Example
  slug: apps-mobile-apps-submission-status-example
- key_count: 13
  name: Apps Play Store Config Model Example
  slug: apps-play-store-config-model-example
- key_count: 8
  name: Apps Stream Example
  slug: apps-stream-example
- key_count: 10
  name: Apps Supported Country Example
  slug: apps-supported-country-example
- key_count: 18
  name: Apps Update App Store App Example
  slug: apps-update-app-store-app-example
- key_count: 6
  name: Apps Update Mobile Apps Submission Status Example
  slug: apps-update-mobile-apps-submission-status-example
- key_count: 5
  name: Apps White Label Asset Model Example
  slug: apps-white-label-asset-model-example
- key_count: 14
  name: Apps White Label Color Scheme Model Example
  slug: apps-white-label-color-scheme-model-example
- key_count: 108
  name: Apps White Label Config Model Example
  slug: apps-white-label-config-model-example
- key_count: 4
  name: Catalog Catalog Group Reference Example
  slug: catalog-catalog-group-reference-example
- key_count: 11
  name: Catalog Catalog Item Example
  slug: catalog-catalog-item-example
- key_count: 3
  name: Catalog Create Catalog Group Reference Example
  slug: catalog-create-catalog-group-reference-example
- key_count: 9
  name: Catalog Create Catalog Item Example
  slug: catalog-create-catalog-item-example
- key_count: 9
  name: Catalog Create Group Example
  slug: catalog-create-group-example
- key_count: 2
  name: Catalog Create Group Reference Example
  slug: catalog-create-group-reference-example
- key_count: 8
  name: Catalog Create Metafield Definition Example
  slug: catalog-create-metafield-definition-example
- key_count: 9
  name: Catalog Create Product Example
  slug: catalog-create-product-example
- key_count: 3
  name: Catalog Create Product Reference Example
  slug: catalog-create-product-reference-example
- key_count: 12
  name: Catalog Group Example
  slug: catalog-group-example
- key_count: 3
  name: Catalog Group Reference Example
  slug: catalog-group-reference-example
- key_count: 8
  name: Catalog Metafield Definition Example
  slug: catalog-metafield-definition-example
- key_count: 7
  name: Catalog Metafield Definition Recommendation Example
  slug: catalog-metafield-definition-recommendation-example
- key_count: 2
  name: Catalog Metafield Example
  slug: catalog-metafield-example
- key_count: 2
  name: Catalog Owner Entity Configuration Example
  slug: catalog-owner-entity-configuration-example
- key_count: 2
  name: Catalog Pending Menu Changes Example
  slug: catalog-pending-menu-changes-example
- key_count: 2
  name: Catalog Pending Menu Changes Summaries Example
  slug: catalog-pending-menu-changes-summaries-example
- key_count: 11
  name: Catalog Product Example
  slug: catalog-product-example
- key_count: 5
  name: Catalog Product Reference Example
  slug: catalog-product-reference-example
- key_count: 2
  name: Catalog Publish Menu Changes Example
  slug: catalog-publish-menu-changes-example
- key_count: 3
  name: Catalog Update Catalog Group Reference Example
  slug: catalog-update-catalog-group-reference-example
- key_count: 8
  name: Catalog Update Catalog Item Example
  slug: catalog-update-catalog-item-example
- key_count: 8
  name: Catalog Update Group Example
  slug: catalog-update-group-example
- key_count: 2
  name: Catalog Update Group Reference Example
  slug: catalog-update-group-reference-example
- key_count: 3
  name: Catalog Update Metafield Definition Example
  slug: catalog-update-metafield-definition-example
- key_count: 8
  name: Catalog Update Product Example
  slug: catalog-update-product-example
- key_count: 3
  name: Catalog Update Product Reference Example
  slug: catalog-update-product-reference-example
- key_count: 6
  name: Customers Account Detail Base Example
  slug: customers-account-detail-base-example
- key_count: 11
  name: Customers Account Detail Example
  slug: customers-account-detail-example
- key_count: 10
  name: Customers App Install Example
  slug: customers-app-install-example
- key_count: 6
  name: Customers Channel Example
  slug: customers-channel-example
- key_count: 6
  name: Customers Create Account Model Example
  slug: customers-create-account-model-example
- key_count: 8
  name: Customers Create User Delivery Location Request Example
  slug: customers-create-user-delivery-location-request-example
- key_count: 7
  name: Customers Customer Example
  slug: customers-customer-example
- key_count: 6
  name: Customers Customer Summary Example
  slug: customers-customer-summary-example
- key_count: 7
  name: Customers Delivery Location Example
  slug: customers-delivery-location-example
- key_count: 4
  name: Customers Language Example
  slug: customers-language-example
- key_count: 4
  name: Customers Order Batch Summary Example
  slug: customers-order-batch-summary-example
- key_count: 6
  name: Customers Order Drop Off Location Example
  slug: customers-order-drop-off-location-example
- key_count: 53
  name: Customers Order Example
  slug: customers-order-example
- key_count: 14
  name: Customers Order Item Example
  slug: customers-order-item-example
- key_count: 10
  name: Customers Order Item Option Example
  slug: customers-order-item-option-example
- key_count: 7
  name: Customers Order Voucher Summary Example
  slug: customers-order-voucher-summary-example
- key_count: 5
  name: Customers Password Reset Model Example
  slug: customers-password-reset-model-example
- key_count: 9
  name: Customers Payment Account Example
  slug: customers-payment-account-example
- key_count: 4
  name: Customers Pending Invitation Example
  slug: customers-pending-invitation-example
- key_count: 14
  name: Customers Store Summary Example
  slug: customers-store-summary-example
- key_count: 4
  name: Customers Teammate Base Example
  slug: customers-teammate-base-example
- key_count: 11
  name: Customers Teammate Example
  slug: customers-teammate-example
- key_count: 10
  name: Customers User Delivery Location Admin Example
  slug: customers-user-delivery-location-admin-example
- key_count: 27
  name: Customers User Info Example
  slug: customers-user-info-example
- key_count: 5
  name: Customers User Monthly Commission Example
  slug: customers-user-monthly-commission-example
- key_count: 7
  name: Customers User Note Example
  slug: customers-user-note-example
- key_count: 11
  name: Customers User Order Summary Example
  slug: customers-user-order-summary-example
- key_count: 9
  name: Customers User Search Example
  slug: customers-user-search-example
- key_count: 5
  name: Customers User Sms Chat Item Example
  slug: customers-user-sms-chat-item-example
- key_count: 5
  name: Customers User White Label Config Example
  slug: customers-user-white-label-config-example
- key_count: 7
  name: Devices Bluetooth Terminal Status Example
  slug: devices-bluetooth-terminal-status-example
- key_count: 8
  name: Devices Card Reader Example
  slug: devices-card-reader-example
- key_count: 2
  name: Devices Card Reader Registration Request Example
  slug: devices-card-reader-registration-request-example
- key_count: 2
  name: Devices Client Device Assign Enrolled Device Example
  slug: devices-client-device-assign-enrolled-device-example
- key_count: 3
  name: Devices Client Device Enroll Example
  slug: devices-client-device-enroll-example
- key_count: 3
  name: Devices Client Device Example
  slug: devices-client-device-example
- key_count: 3
  name: Devices Client Device Summary Example
  slug: devices-client-device-summary-example
- key_count: 2
  name: Devices Geo Point Request Example
  slug: devices-geo-point-request-example
- key_count: 2
  name: Devices Kiosk Entitlements Result Example
  slug: devices-kiosk-entitlements-result-example
- key_count: 4
  name: Devices Reader Action State Info Example
  slug: devices-reader-action-state-info-example
- key_count: 5
  name: Devices Telemetry Series Property Example
  slug: devices-telemetry-series-property-example
- key_count: 4
  name: Devices Telemetry Series Query Parameters Example
  slug: devices-telemetry-series-query-parameters-example
- key_count: 2
  name: Devices Telemetry Series Result Example
  slug: devices-telemetry-series-result-example
- key_count: 2
  name: Devices Un Register Card Reader Request Example
  slug: devices-un-register-card-reader-request-example
- key_count: 5
  name: Marketing Campaign Statistics Example
  slug: marketing-campaign-statistics-example
- key_count: 4
  name: Marketing Create Pay Green Configuration Request Example
  slug: marketing-create-pay-green-configuration-request-example
- key_count: 2
  name: Marketing Create Promotion Example
  slug: marketing-create-promotion-example
- key_count: 29
  name: Marketing Create Voucher Example
  slug: marketing-create-voucher-example
- key_count: 17
  name: Marketing Loyalty Campaign Example
  slug: marketing-loyalty-campaign-example
- key_count: 2
  name: Marketing Percent Discount Details Example
  slug: marketing-percent-discount-details-example
- key_count: 2
  name: Marketing Promotion Award Example
  slug: marketing-promotion-award-example
- key_count: 3
  name: Marketing Promotion Details Example
  slug: marketing-promotion-details-example
- key_count: 5
  name: Marketing Push Notification Response Example
  slug: marketing-push-notification-response-example
- key_count: 3
  name: Marketing Restaurant Voucher Assigned Store Example
  slug: marketing-restaurant-voucher-assigned-store-example
- key_count: 2
  name: Marketing Restaurant Voucher Eligible Store Example
  slug: marketing-restaurant-voucher-eligible-store-example
- key_count: 4
  name: Marketing Restaurant Voucher Pay Green Configuration Example
  slug: marketing-restaurant-voucher-pay-green-configuration-example
- key_count: 2
  name: Marketing Restaurant Voucher Pay Green Configuration Summary Example
  slug: marketing-restaurant-voucher-pay-green-configuration-summary-example
- key_count: 4
  name: Marketing Restaurant Voucher Pay Green Store Configuration Example
  slug: marketing-restaurant-voucher-pay-green-store-configuration-example
- key_count: 16
  name: Marketing Retention Campaign Example
  slug: marketing-retention-campaign-example
- key_count: 3
  name: Marketing Set Voucher Validity Periods Simplified Request Example
  slug: marketing-set-voucher-validity-periods-simplified-request-example
- key_count: 2
  name: Marketing Store Campaign Start Time Example
  slug: marketing-store-campaign-start-time-example
- key_count: 7
  name: Marketing Store List Item Example
  slug: marketing-store-list-item-example
- key_count: 2
  name: Marketing Update Pay Green Configuration Request Example
  slug: marketing-update-pay-green-configuration-request-example
- key_count: 2
  name: Marketing Update Store Pay Green Configuration Request Example
  slug: marketing-update-store-pay-green-configuration-request-example
- key_count: 27
  name: Marketing Update Voucher Example
  slug: marketing-update-voucher-example
- key_count: 3
  name: Marketing Update Voucher Usage Example
  slug: marketing-update-voucher-usage-example
- key_count: 3
  name: Marketing Validity Period Example
  slug: marketing-validity-period-example
- key_count: 3
  name: Marketing Voucher Data Point Example
  slug: marketing-voucher-data-point-example
- key_count: 33
  name: Marketing Voucher Example
  slug: marketing-voucher-example
- key_count: 9
  name: Marketing Voucher Summary Example
  slug: marketing-voucher-summary-example
- key_count: 38
  name: Marketing Voucher With Stats Example
  slug: marketing-voucher-with-stats-example
- key_count: 3
  name: Menus Allergen Example
  slug: menus-allergen-example
- key_count: 5
  name: Menus Business Hours Period Base Example
  slug: menus-business-hours-period-base-example
- key_count: 8
  name: Menus Business Hours Period Example
  slug: menus-business-hours-period-example
- key_count: 8
  name: Menus Create Full Menu Example
  slug: menus-create-full-menu-example
- key_count: 9
  name: Menus Create Full Menu Item Option Set Example
  slug: menus-create-full-menu-item-option-set-example
- key_count: 12
  name: Menus Create Full Menu Item Option Set Item Example
  slug: menus-create-full-menu-item-option-set-item-example
- key_count: 10
  name: Menus Create Full Menu Section Example
  slug: menus-create-full-menu-section-example
- key_count: 18
  name: Menus Create Full Menu Section Item Example
  slug: menus-create-full-menu-section-item-example
- key_count: 3
  name: Menus Create Metadata Example
  slug: menus-create-metadata-example
- key_count: 4
  name: Menus Http Posted File Base Example
  slug: menus-http-posted-file-base-example
- key_count: 4
  name: Menus Menu Base Example
  slug: menus-menu-base-example
- key_count: 4
  name: Menus Menu Checkpoint Example
  slug: menus-menu-checkpoint-example
- key_count: 7
  name: Menus Menu Element Edit Response Example
  slug: menus-menu-element-edit-response-example
- key_count: 5
  name: Menus Menu Element List Response Example
  slug: menus-menu-element-list-response-example
- key_count: 14
  name: Menus Menu Example
  slug: menus-menu-example
- key_count: 7
  name: Menus Menu Item Option Set Base Example
  slug: menus-menu-item-option-set-base-example
- key_count: 12
  name: Menus Menu Item Option Set Example
  slug: menus-menu-item-option-set-example
- key_count: 8
  name: Menus Menu Item Option Set Item Base Example
  slug: menus-menu-item-option-set-item-base-example
- key_count: 15
  name: Menus Menu Item Option Set Item Example
  slug: menus-menu-item-option-set-item-example
- key_count: 3
  name: Menus Menu Nutrition Info Header Example
  slug: menus-menu-nutrition-info-header-example
- key_count: 8
  name: Menus Menu Section Base Example
  slug: menus-menu-section-base-example
- key_count: 11
  name: Menus Menu Section Example
  slug: menus-menu-section-example
- key_count: 15
  name: Menus Menu Section Item Base Example
  slug: menus-menu-section-item-base-example
- key_count: 23
  name: Menus Menu Section Item Example
  slug: menus-menu-section-item-example
- key_count: 8
  name: Menus Menu Summary Example
  slug: menus-menu-summary-example
- key_count: 5
  name: Menus Menu Tax Details Example
  slug: menus-menu-tax-details-example
- key_count: 3
  name: Menus Menu Tax Rate Example
  slug: menus-menu-tax-rate-example
- key_count: 7
  name: Menus Menu Zone Example
  slug: menus-menu-zone-example
- key_count: 3
  name: Menus Metadata Example
  slug: menus-metadata-example
- key_count: 8
  name: Menus Stream Example
  slug: menus-stream-example
- key_count: 6
  name: Orders Channel Example
  slug: orders-channel-example
- key_count: 2
  name: Orders Coordinates Example
  slug: orders-coordinates-example
- key_count: 5
  name: Orders Create Fulfillment States Configuration Example
  slug: orders-create-fulfillment-states-configuration-example
- key_count: 6
  name: Orders Customer Summary Example
  slug: orders-customer-summary-example
- key_count: 7
  name: Orders Delivery Location Example
  slug: orders-delivery-location-example
- key_count: 3
  name: Orders Fee Summary Example
  slug: orders-fee-summary-example
- key_count: 2
  name: Orders Fulfillent Status Action Item Example
  slug: orders-fulfillent-status-action-item-example
- key_count: 7
  name: Orders Fulfillment States Configuration Example
  slug: orders-fulfillment-states-configuration-example
- key_count: 5
  name: Orders Fulfillment States Configuration Summary Example
  slug: orders-fulfillment-states-configuration-summary-example
- key_count: 15
  name: Orders Fulfillment Status Configuration Item Example
  slug: orders-fulfillment-status-configuration-item-example
- key_count: 3
  name: Orders Masked Phone Number Example
  slug: orders-masked-phone-number-example
- key_count: 5
  name: Orders Order Batch Example
  slug: orders-order-batch-example
- key_count: 4
  name: Orders Order Batch Summary Example
  slug: orders-order-batch-summary-example
- key_count: 7
  name: Orders Order Delivery Information Base Example
  slug: orders-order-delivery-information-base-example
- key_count: 8
  name: Orders Order Delivery Information Example
  slug: orders-order-delivery-information-example
- key_count: 6
  name: Orders Order Drop Off Location Example
  slug: orders-order-drop-off-location-example
- key_count: 53
  name: Orders Order Example
  slug: orders-order-example
- key_count: 3
  name: Orders Order Fulfillment Status Base Example
  slug: orders-order-fulfillment-status-base-example
- key_count: 4
  name: Orders Order Fulfillment Status Example
  slug: orders-order-fulfillment-status-example
- key_count: 6
  name: Orders Order Fulfillment Status With Configuration Actions Example
  slug: orders-order-fulfillment-status-with-configuration-actions-example
- key_count: 14
  name: Orders Order Item Example
  slug: orders-order-item-example
- key_count: 10
  name: Orders Order Item Option Example
  slug: orders-order-item-option-example
- key_count: 28
  name: Orders Order Summary Example
  slug: orders-order-summary-example
- key_count: 7
  name: Orders Order Voucher Summary Example
  slug: orders-order-voucher-summary-example
- key_count: 3
  name: Orders Refund Example
  slug: orders-refund-example
- key_count: 14
  name: Orders Store Summary Example
  slug: orders-store-summary-example
- key_count: 3
  name: Orders Tax Item Example
  slug: orders-tax-item-example
- key_count: 7
  name: Orders Tip Configuration Example
  slug: orders-tip-configuration-example
- key_count: 6
  name: Orders Update Fulfillment States Configuration Example
  slug: orders-update-fulfillment-states-configuration-example
- key_count: 6
  name: Orders Update Tip Configuration Example
  slug: orders-update-tip-configuration-example
- key_count: 7
  name: Payments Account Field Definition Example
  slug: payments-account-field-definition-example
- key_count: 19
  name: Payments Bank Account Detail Example
  slug: payments-bank-account-detail-example
- key_count: 12
  name: Payments Bank Account Details Update Request Example
  slug: payments-bank-account-details-update-request-example
- key_count: 16
  name: Payments Bank Account Summary Example
  slug: payments-bank-account-summary-example
- key_count: 9
  name: Payments Flipdish Fees Details Example
  slug: payments-flipdish-fees-details-example
- key_count: 10
  name: Payments Get Receipt By Order Id Query Response Example
  slug: payments-get-receipt-by-order-id-query-response-example
- key_count: 9
  name: Payments Payout Chargeback Example
  slug: payments-payout-chargeback-example
- key_count: 14
  name: Payments Payout Detail Example
  slug: payments-payout-detail-example
- key_count: 45
  name: Payments Payout Example
  slug: payments-payout-example
- key_count: 22
  name: Payments Payout Order Example
  slug: payments-payout-order-example
- key_count: 8
  name: Payments Payout Other Charge Example
  slug: payments-payout-other-charge-example
- key_count: 11
  name: Payments Payout Refund Example
  slug: payments-payout-refund-example
- key_count: 21
  name: Payments Payout Report3 Details Adjustments Example
  slug: payments-payout-report3-details-adjustments-example
- key_count: 31
  name: Payments Payout Report3 Details Flipdish Fees Example
  slug: payments-payout-report3-details-flipdish-fees-example
- key_count: 8
  name: Payments Payout Report3 Details Revenue Example
  slug: payments-payout-report3-details-revenue-example
- key_count: 8
  name: Payments Payout Report3 Details Summary Example
  slug: payments-payout-report3-details-summary-example
- key_count: 13
  name: Payments Payout Report3 Overview Header Example
  slug: payments-payout-report3-overview-header-example
- key_count: 9
  name: Payments Payout Report3 Refunded Order Example
  slug: payments-payout-report3-refunded-order-example
- key_count: 8
  name: Payments Payout Report3 Store Payout Example
  slug: payments-payout-report3-store-payout-example
- key_count: 12
  name: Payments Payout Store Example
  slug: payments-payout-store-example
- key_count: 24
  name: Payments Previous Order Example
  slug: payments-previous-order-example
- key_count: 7
  name: Payments Previous Order Item Example
  slug: payments-previous-order-item-example
- key_count: 8
  name: Payments Revenue Adjustments Details Example
  slug: payments-revenue-adjustments-details-example
- key_count: 13
  name: Payments Revenue Detail Example
  slug: payments-revenue-detail-example
- key_count: 8
  name: Payments Stripe Connected Account Example
  slug: payments-stripe-connected-account-example
- key_count: 7
  name: Payments Stripe Connected Account Info Example
  slug: payments-stripe-connected-account-info-example
- key_count: 14
  name: Payments Subscription Example
  slug: payments-subscription-example
- key_count: 11
  name: Payments Subscription Invoice Example
  slug: payments-subscription-invoice-example
- key_count: 10
  name: Payments Subscription Summary Example
  slug: payments-subscription-summary-example
- key_count: 8
  name: Payments Upcoming Invoice Example
  slug: payments-upcoming-invoice-example
- key_count: 15
  name: Platform Analytics Client Event Example
  slug: platform-analytics-client-event-example
- key_count: 14
  name: Platform App Created Event Example
  slug: platform-app-created-event-example
- key_count: 28
  name: Platform App Example
  slug: platform-app-example
- key_count: 15
  name: Platform App Updated Event Example
  slug: platform-app-updated-event-example
- key_count: 14
  name: Platform Bank Account Example
  slug: platform-bank-account-example
- key_count: 19
  name: Platform Customer Delivery Tracking Order Example
  slug: platform-customer-delivery-tracking-order-example
- key_count: 14
  name: Platform Delivery Zone Created Event Example
  slug: platform-delivery-zone-created-event-example
- key_count: 14
  name: Platform Delivery Zone Deleted Event Example
  slug: platform-delivery-zone-deleted-event-example
- key_count: 14
  name: Platform Delivery Zone Updated Event Example
  slug: platform-delivery-zone-updated-event-example
- key_count: 19
  name: Platform Emv Notification Event Example
  slug: platform-emv-notification-event-example
- key_count: 141
  name: Platform Event Search Result Example
  slug: platform-event-search-result-example
- key_count: 22
  name: Platform External Store Event Example
  slug: platform-external-store-event-example
- key_count: 14
  name: Platform Job Response Example
  slug: platform-job-response-example
- key_count: 16
  name: Platform Kiosk Bluetooth Terminal Firmware Version Status Event Example
  slug: platform-kiosk-bluetooth-terminal-firmware-version-status-event-example
- key_count: 14
  name: Platform Kiosk Bluetooth Terminal Installation Status Event Example
  slug: platform-kiosk-bluetooth-terminal-installation-status-event-example
- key_count: 14
  name: Platform Kiosk Bluetooth Terminal Updated Event Example
  slug: platform-kiosk-bluetooth-terminal-updated-event-example
- key_count: 23
  name: Platform Lightspeed Settings Example
  slug: platform-lightspeed-settings-example
- key_count: 14
  name: Platform Location Created Event Example
  slug: platform-location-created-event-example
- key_count: 17
  name: Platform Loyalty Campaign Example
  slug: platform-loyalty-campaign-example
- key_count: 16
  name: Platform Menu Bulk Edit Event Example
  slug: platform-menu-bulk-edit-event-example
- key_count: 15
  name: Platform Menu Item Option Set Item Example
  slug: platform-menu-item-option-set-item-example
- key_count: 23
  name: Platform Menu Section Item Example
  slug: platform-menu-section-item-example
- key_count: 53
  name: Platform Order Example
  slug: platform-order-example
- key_count: 16
  name: Platform Retention Campaign Example
  slug: platform-retention-campaign-example
- key_count: 52
  name: Platform Store Example
  slug: platform-store-example
- key_count: 53
  name: Platform Store Fee Config Example
  slug: platform-store-fee-config-example
- key_count: 15
  name: Platform Store Fee Config Updated Event Example
  slug: platform-store-fee-config-updated-event-example
- key_count: 17
  name: Platform Store Opening Hours Updated Event Example
  slug: platform-store-opening-hours-updated-event-example
- key_count: 33
  name: Platform Voucher Example
  slug: platform-voucher-example
- key_count: 15
  name: Platform Webhook Log Example
  slug: platform-webhook-log-example
- key_count: 4
  name: Stores Address Form Response Example
  slug: stores-address-form-response-example
- key_count: 4
  name: Stores Business Hours Override Base Example
  slug: stores-business-hours-override-base-example
- key_count: 5
  name: Stores Business Hours Override Example
  slug: stores-business-hours-override-example
- key_count: 5
  name: Stores Business Hours Period Base Example
  slug: stores-business-hours-period-base-example
- key_count: 8
  name: Stores Business Hours Period Example
  slug: stores-business-hours-period-example
- key_count: 4
  name: Stores Create Location Example
  slug: stores-create-location-example
- key_count: 6
  name: Stores Delivery Zone Example
  slug: stores-delivery-zone-example
- key_count: 8
  name: Stores Dynamic Form Field Example
  slug: stores-dynamic-form-field-example
- key_count: 3
  name: Stores Dynamic Form Rule Example
  slug: stores-dynamic-form-rule-example
- key_count: 5
  name: Stores Dynamic Form Rules Example
  slug: stores-dynamic-form-rules-example
- key_count: 3
  name: Stores Google Address Example
  slug: stores-google-address-example
- key_count: 5
  name: Stores Google Address Result Example
  slug: stores-google-address-result-example
- key_count: 5
  name: Stores Location Area Location Example
  slug: stores-location-area-location-example
- key_count: 5
  name: Stores Location Area With Locations Example
  slug: stores-location-area-with-locations-example
- key_count: 10
  name: Stores Pre Order Config Example
  slug: stores-pre-order-config-example
- key_count: 4
  name: Stores Processing Fee Config Example
  slug: stores-processing-fee-config-example
- key_count: 6
  name: Stores Service Charge Example
  slug: stores-service-charge-example
- key_count: 8
  name: Stores Store Address Base Example
  slug: stores-store-address-base-example
- key_count: 10
  name: Stores Store Address Example
  slug: stores-store-address-example
- key_count: 31
  name: Stores Store Base Example
  slug: stores-store-base-example
- key_count: 6
  name: Stores Store Collection Settings Example
  slug: stores-store-collection-settings-example
- key_count: 6
  name: Stores Store Config Example
  slug: stores-store-config-example
- key_count: 26
  name: Stores Store End Of Day Report Example
  slug: stores-store-end-of-day-report-example
- key_count: 52
  name: Stores Store Example
  slug: stores-store-example
- key_count: 53
  name: Stores Store Fee Config Example
  slug: stores-store-fee-config-example
- key_count: 8
  name: Stores Store Group Example
  slug: stores-store-group-example
- key_count: 11
  name: Stores Store Group Extended Example
  slug: stores-store-group-extended-example
- key_count: 4
  name: Stores Store Order Capacity Config Example
  slug: stores-store-order-capacity-config-example
- key_count: 6
  name: Stores Store Order Capacity Period Example
  slug: stores-store-order-capacity-period-example
- key_count: 5
  name: Stores Store Validation Config Example
  slug: stores-store-validation-config-example
finops:
- has_sources: true
  method: derived
  name: Flipdish Finops
  primary_unit: site
  service_category: ''
  slug: flipdish-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flipdish.png
json_schemas:
- name: AppConfigSalesChannel
  property_count: 4
  slug: apps-app-config-sales-channel
- name: AppConfigUpdateModel
  property_count: 10
  slug: apps-app-config-update-model
- name: AppGeneralConfigModel
  property_count: 15
  slug: apps-app-general-config-model
- name: App
  property_count: 28
  slug: apps-app
- name: AppStoreAppConfiguration
  property_count: 27
  slug: apps-app-store-app-configuration
- name: AppStoreAppConfigurationSummary
  property_count: 12
  slug: apps-app-store-app-configuration-summary
- name: AppStoreApp
  property_count: 23
  slug: apps-app-store-app
- name: AppStoreAppSummary
  property_count: 10
  slug: apps-app-store-app-summary
- name: AppStoreAppSupportInfo
  property_count: 6
  slug: apps-app-store-app-support-info
- name: AppStoreConfigModel
  property_count: 15
  slug: apps-app-store-config-model
- name: Channel
  property_count: 6
  slug: apps-channel
- name: CreateAppStoreApp
  property_count: 18
  slug: apps-create-app-store-app
- name: ExecuteConfigurationActionResult
  property_count: 4
  slug: apps-execute-configuration-action-result
- name: FieldGroup
  property_count: 5
  slug: apps-field-group
- name: Field
  property_count: 10
  slug: apps-field
- name: FirebaseApp
  property_count: 4
  slug: apps-firebase-app
- name: IndexPageBase
  property_count: 14
  slug: apps-index-page-base
- name: IndexPage
  property_count: 16
  slug: apps-index-page
- name: MobileAppsStatistics
  property_count: 9
  slug: apps-mobile-apps-statistics
- name: MobileAppsSubmissionDetails
  property_count: 8
  slug: apps-mobile-apps-submission-details
- name: MobileAppsSubmission
  property_count: 6
  slug: apps-mobile-apps-submission
- name: MobileAppsSubmissionStatus
  property_count: 9
  slug: apps-mobile-apps-submission-status
- name: PlayStoreConfigModel
  property_count: 13
  slug: apps-play-store-config-model
- name: Stream
  property_count: 8
  slug: apps-stream
- name: SupportedCountry
  property_count: 10
  slug: apps-supported-country
- name: UpdateAppStoreApp
  property_count: 18
  slug: apps-update-app-store-app
- name: UpdateMobileAppsSubmissionStatus
  property_count: 6
  slug: apps-update-mobile-apps-submission-status
- name: WhiteLabelAssetModel
  property_count: 5
  slug: apps-white-label-asset-model
- name: WhiteLabelColorSchemeModel
  property_count: 14
  slug: apps-white-label-color-scheme-model
- name: WhiteLabelConfigModel
  property_count: 108
  slug: apps-white-label-config-model
- name: CatalogGroupReference
  property_count: 4
  slug: catalog-catalog-group-reference
- name: CatalogItem
  property_count: 11
  slug: catalog-catalog-item
- name: CreateCatalogGroupReference
  property_count: 3
  slug: catalog-create-catalog-group-reference
- name: CreateCatalogItem
  property_count: 9
  slug: catalog-create-catalog-item
- name: CreateGroupReference
  property_count: 2
  slug: catalog-create-group-reference
- name: CreateGroup
  property_count: 9
  slug: catalog-create-group
- name: CreateMetafieldDefinition
  property_count: 8
  slug: catalog-create-metafield-definition
- name: CreateProductReference
  property_count: 3
  slug: catalog-create-product-reference
- name: CreateProduct
  property_count: 9
  slug: catalog-create-product
- name: GroupReference
  property_count: 3
  slug: catalog-group-reference
- name: Group
  property_count: 12
  slug: catalog-group
- name: MetafieldDefinitionRecommendation
  property_count: 7
  slug: catalog-metafield-definition-recommendation
- name: MetafieldDefinition
  property_count: 8
  slug: catalog-metafield-definition
- name: Metafield
  property_count: 2
  slug: catalog-metafield
- name: OwnerEntityConfiguration
  property_count: 2
  slug: catalog-owner-entity-configuration
- name: PendingMenuChanges
  property_count: 2
  slug: catalog-pending-menu-changes
- name: PendingMenuChangesSummaries
  property_count: 2
  slug: catalog-pending-menu-changes-summaries
- name: ProductReference
  property_count: 5
  slug: catalog-product-reference
- name: Product
  property_count: 11
  slug: catalog-product
- name: PublishMenuChanges
  property_count: 2
  slug: catalog-publish-menu-changes
- name: UpdateCatalogGroupReference
  property_count: 3
  slug: catalog-update-catalog-group-reference
- name: UpdateCatalogItem
  property_count: 8
  slug: catalog-update-catalog-item
- name: UpdateGroupReference
  property_count: 2
  slug: catalog-update-group-reference
- name: UpdateGroup
  property_count: 8
  slug: catalog-update-group
- name: UpdateMetafieldDefinition
  property_count: 3
  slug: catalog-update-metafield-definition
- name: UpdateProductReference
  property_count: 3
  slug: catalog-update-product-reference
- name: UpdateProduct
  property_count: 8
  slug: catalog-update-product
- name: AccountDetailBase
  property_count: 6
  slug: customers-account-detail-base
- name: AccountDetail
  property_count: 11
  slug: customers-account-detail
- name: AppInstall
  property_count: 10
  slug: customers-app-install
- name: Channel
  property_count: 6
  slug: customers-channel
- name: CreateAccountModel
  property_count: 6
  slug: customers-create-account-model
- name: CreateUserDeliveryLocationRequest
  property_count: 8
  slug: customers-create-user-delivery-location-request
- name: Customer
  property_count: 7
  slug: customers-customer
- name: CustomerSummary
  property_count: 6
  slug: customers-customer-summary
- name: DeliveryLocation
  property_count: 7
  slug: customers-delivery-location
- name: Language
  property_count: 4
  slug: customers-language
- name: OrderBatchSummary
  property_count: 4
  slug: customers-order-batch-summary
- name: OrderDropOffLocation
  property_count: 6
  slug: customers-order-drop-off-location
- name: OrderItemOption
  property_count: 10
  slug: customers-order-item-option
- name: OrderItem
  property_count: 14
  slug: customers-order-item
- name: Order
  property_count: 53
  slug: customers-order
- name: OrderVoucherSummary
  property_count: 7
  slug: customers-order-voucher-summary
- name: PasswordResetModel
  property_count: 5
  slug: customers-password-reset-model
- name: PaymentAccount
  property_count: 9
  slug: customers-payment-account
- name: PendingInvitation
  property_count: 4
  slug: customers-pending-invitation
- name: StoreSummary
  property_count: 14
  slug: customers-store-summary
- name: TeammateBase
  property_count: 4
  slug: customers-teammate-base
- name: Teammate
  property_count: 11
  slug: customers-teammate
- name: UserDeliveryLocationAdmin
  property_count: 10
  slug: customers-user-delivery-location-admin
- name: UserInfo
  property_count: 27
  slug: customers-user-info
- name: UserMonthlyCommission
  property_count: 5
  slug: customers-user-monthly-commission
- name: UserNote
  property_count: 7
  slug: customers-user-note
- name: UserOrderSummary
  property_count: 11
  slug: customers-user-order-summary
- name: UserSearch
  property_count: 9
  slug: customers-user-search
- name: UserSmsChatItem
  property_count: 5
  slug: customers-user-sms-chat-item
- name: UserWhiteLabelConfig
  property_count: 5
  slug: customers-user-white-label-config
- name: BluetoothTerminalStatus
  property_count: 7
  slug: devices-bluetooth-terminal-status
- name: CardReaderRegistrationRequest
  property_count: 2
  slug: devices-card-reader-registration-request
- name: CardReader
  property_count: 8
  slug: devices-card-reader
- name: ClientDeviceAssignEnrolledDevice
  property_count: 2
  slug: devices-client-device-assign-enrolled-device
- name: ClientDeviceEnroll
  property_count: 3
  slug: devices-client-device-enroll
- name: ClientDevice
  property_count: 3
  slug: devices-client-device
- name: ClientDeviceSummary
  property_count: 3
  slug: devices-client-device-summary
- name: GeoPointRequest
  property_count: 2
  slug: devices-geo-point-request
- name: KioskEntitlementsResult
  property_count: 2
  slug: devices-kiosk-entitlements-result
- name: ReaderActionStateInfo
  property_count: 4
  slug: devices-reader-action-state-info
- name: TelemetrySeriesProperty
  property_count: 5
  slug: devices-telemetry-series-property
- name: TelemetrySeriesQueryParameters
  property_count: 4
  slug: devices-telemetry-series-query-parameters
- name: TelemetrySeriesResult
  property_count: 2
  slug: devices-telemetry-series-result
- name: UnRegisterCardReaderRequest
  property_count: 2
  slug: devices-un-register-card-reader-request
- name: Accept
  property_count: 1
  slug: flipdish-accept
- name: AccountDetailBase
  property_count: 6
  slug: flipdish-account-detail-base
- name: AppConfigUpdateModel
  property_count: 10
  slug: flipdish-app-config-update-model
- name: AppGeneralConfigModel
  property_count: 15
  slug: flipdish-app-general-config-model
- name: AppStoreConfigModel
  property_count: 15
  slug: flipdish-app-store-config-model
- name: BankAccountCreate
  property_count: 15
  slug: flipdish-bank-account-create
- name: BankAccountDetailsUpdateRequest
  property_count: 12
  slug: flipdish-bank-account-details-update-request
- name: BusinessHoursPeriodBase
  property_count: 5
  slug: flipdish-business-hours-period-base
- name: CardReaderRegistrationRequest
  property_count: 2
  slug: flipdish-card-reader-registration-request
- name: CatalogImage
  property_count: 1
  slug: flipdish-catalog-image
- name: ChangePasswordModel
  property_count: 2
  slug: flipdish-change-password-model
- name: ClientDeviceAssignEnrolledDevice
  property_count: 2
  slug: flipdish-client-device-assign-enrolled-device
- name: ClientDeviceEnroll
  property_count: 3
  slug: flipdish-client-device-enroll
- name: CreateAccountModel
  property_count: 6
  slug: flipdish-create-account-model
- name: CreateAppParameters
  property_count: 1
  slug: flipdish-create-app-parameters
- name: CreateAppStoreApp
  property_count: 18
  slug: flipdish-create-app-store-app
- name: CreateBasicAccountModel
  property_count: 2
  slug: flipdish-create-basic-account-model
- name: CreateFulfillmentStatesConfiguration
  property_count: 5
  slug: flipdish-create-fulfillment-states-configuration
- name: CreateFullMenu
  property_count: 8
  slug: flipdish-create-full-menu
- name: CreateLocation
  property_count: 4
  slug: flipdish-create-location
- name: CreateMetafieldDefinition
  property_count: 8
  slug: flipdish-create-metafield-definition
- name: CreatePayGreenConfigurationRequest
  property_count: 4
  slug: flipdish-create-pay-green-configuration-request
- name: CreateTeammate
  property_count: 5
  slug: flipdish-create-teammate
- name: CreateUserDeliveryLocationRequest
  property_count: 8
  slug: flipdish-create-user-delivery-location-request
- name: CreateVoucher
  property_count: 30
  slug: flipdish-create-voucher
- name: CspReportRequest
  property_count: 1
  slug: flipdish-csp-report-request
- name: CustomerCreateModel
  property_count: 4
  slug: flipdish-customer-create-model
- name: CustomerUpdateModel
  property_count: 3
  slug: flipdish-customer-update-model
- name: DashboardEmbed
  property_count: 1
  slug: flipdish-dashboard-embed
- name: DeliveryZoneBase
  property_count: 4
  slug: flipdish-delivery-zone-base
- name: DriverLoginModel
  property_count: 2
  slug: flipdish-driver-login-model
- name: DriverRequestLoginPinModel
  property_count: 1
  slug: flipdish-driver-request-login-pin-model
- name: EmvTerminal
  property_count: 6
  slug: flipdish-emv-terminal
- name: EventSearchResult
  property_count: 142
  slug: flipdish-event-search-result
- name: FirebaseApp
  property_count: 4
  slug: flipdish-firebase-app
- name: FulfillmentStatesConfiguration
  property_count: 7
  slug: flipdish-fulfillment-states-configuration
- name: GeoPointRequest
  property_count: 2
  slug: flipdish-geo-point-request
- name: GetReceiptByOrderIdQueryResponse
  property_count: 10
  slug: flipdish-get-receipt-by-order-id-query-response
- name: GoogleAddress
  property_count: 3
  slug: flipdish-google-address
- name: HttpPostedFileBase
  property_count: 4
  slug: flipdish-http-posted-file-base
- name: HydraRegistrationRequest
  property_count: 3
  slug: flipdish-hydra-registration-request
- name: IndexPageBase
  property_count: 14
  slug: flipdish-index-page-base
- name: ItemNutritionInfoAddUpdateModel
  property_count: 1
  slug: flipdish-item-nutrition-info-add-update-model
- name: ItemNutritionInfoV2AddUpdateModel
  property_count: 1
  slug: flipdish-item-nutrition-info-v2-add-update-model
- name: KioskSettings
  property_count: 2
  slug: flipdish-kiosk-settings
- name: Language
  property_count: 4
  slug: flipdish-language
- name: LightspeedSettings
  property_count: 23
  slug: flipdish-lightspeed-settings
- name: LoyaltyCampaignBase
  property_count: 13
  slug: flipdish-loyalty-campaign-base
- name: MenuBase
  property_count: 4
  slug: flipdish-menu-base
- name: MenuElementHide
  property_count: 2
  slug: flipdish-menu-element-hide
- name: MenuItemOptionSetBase
  property_count: 7
  slug: flipdish-menu-item-option-set-base
- name: MenuItemOptionSetItemBase
  property_count: 8
  slug: flipdish-menu-item-option-set-item-base
- name: MenuObjectDisplayOrders
  property_count: 1
  slug: flipdish-menu-object-display-orders
- name: MenuSectionAvailabilityBase
  property_count: 1
  slug: flipdish-menu-section-availability-base
- name: MenuSectionBase
  property_count: 8
  slug: flipdish-menu-section-base
- name: MenuSectionItemBase
  property_count: 15
  slug: flipdish-menu-section-item-base
- name: MenuTaxRate
  property_count: 3
  slug: flipdish-menu-tax-rate
- name: MenuZone
  property_count: 7
  slug: flipdish-menu-zone
- name: Metadata
  property_count: 3
  slug: flipdish-metadata
- name: OnboardingConfigUpdate
  property_count: 3
  slug: flipdish-onboarding-config-update
- name: OnboardingItemUpdate
  property_count: 1
  slug: flipdish-onboarding-item-update
- name: OrderDeliveryInformationBase
  property_count: 7
  slug: flipdish-order-delivery-information-base
- name: OwnerEntityConfigurations
  property_count: 1
  slug: flipdish-owner-entity-configurations
- name: PasswordResetModel
  property_count: 5
  slug: flipdish-password-reset-model
- name: PayoutDetail
  property_count: 14
  slug: flipdish-payout-detail
- name: PlayStoreConfigModel
  property_count: 13
  slug: flipdish-play-store-config-model
- name: PreOrderConfig
  property_count: 10
  slug: flipdish-pre-order-config
- name: ProcessPaymentIntentRequest
  property_count: 1
  slug: flipdish-process-payment-intent-request
- name: PublishMenuChanges
  property_count: 2
  slug: flipdish-publish-menu-changes
- name: Refund
  property_count: 3
  slug: flipdish-refund
- name: Reject
  property_count: 2
  slug: flipdish-reject
- name: Response
  property_count: 1
  slug: flipdish-response
- name: RestApiArrayResult_Allergen
  property_count: 1
  slug: flipdish-rest-api-array-result-allergen
- name: RestApiArrayResult_ApmCurrencyDataPoint
  property_count: 1
  slug: flipdish-rest-api-array-result-apm-currency-data-point
- name: RestApiArrayResult_ApmDataPoint
  property_count: 1
  slug: flipdish-rest-api-array-result-apm-data-point
- name: RestApiArrayResult_ApmHourlyDataPoint
  property_count: 1
  slug: flipdish-rest-api-array-result-apm-hourly-data-point
- name: RestApiArrayResult_AppStoreAppConfigurationSummary
  property_count: 1
  slug: flipdish-rest-api-array-result-app-store-app-configuration-summary
- name: RestApiArrayResult_AppStoreAppSummary
  property_count: 1
  slug: flipdish-rest-api-array-result-app-store-app-summary
- name: RestApiArrayResult_Channel
  property_count: 1
  slug: flipdish-rest-api-array-result-channel
- name: RestApiArrayResult_ClientDeviceSummary
  property_count: 1
  slug: flipdish-rest-api-array-result-client-device-summary
- name: RestApiArrayResult_DeliveryZone
  property_count: 1
  slug: flipdish-rest-api-array-result-delivery-zone
- name: RestApiArrayResult_EmvTerminalWithAssignments
  property_count: 1
  slug: flipdish-rest-api-array-result-emv-terminal-with-assignments
- name: RestApiArrayResult_FulfillmentStatesConfigurationSummary
  property_count: 1
  slug: flipdish-rest-api-array-result-fulfillment-states-configuration-summary
- name: RestApiArrayResult_HomeAction
  property_count: 1
  slug: flipdish-rest-api-array-result-home-action
- name: RestApiArrayResult_KioskCashPaymentSettings
  property_count: 1
  slug: flipdish-rest-api-array-result-kiosk-cash-payment-settings
- name: RestApiArrayResult_LocalisedTimeZone
  property_count: 1
  slug: flipdish-rest-api-array-result-localised-time-zone
- name: RestApiArrayResult_LocationArea_Location
  property_count: 1
  slug: flipdish-rest-api-array-result-location-area-location
- name: RestApiArrayResult_LoyaltyCampaign
  property_count: 1
  slug: flipdish-rest-api-array-result-loyalty-campaign
- name: RestApiArrayResult_MenuItemOptionSetItem
  property_count: 1
  slug: flipdish-rest-api-array-result-menu-item-option-set-item
- name: RestApiArrayResult_MenuItemOptionSet
  property_count: 1
  slug: flipdish-rest-api-array-result-menu-item-option-set
- name: RestApiArrayResult_MenuSection
  property_count: 1
  slug: flipdish-rest-api-array-result-menu-section
- name: RestApiArrayResult_MenuZone
  property_count: 1
  slug: flipdish-rest-api-array-result-menu-zone
- name: RestApiArrayResult_PendingInvitation
  property_count: 1
  slug: flipdish-rest-api-array-result-pending-invitation
- name: RestApiArrayResult_PendingMenuChangesSummaries
  property_count: 1
  slug: flipdish-rest-api-array-result-pending-menu-changes-summaries
- name: RestApiArrayResult_ProcessingFeeConfig
  property_count: 1
  slug: flipdish-rest-api-array-result-processing-fee-config
- name: RestApiArrayResult_RedeemInvitationResult
  property_count: 1
  slug: flipdish-rest-api-array-result-redeem-invitation-result
- name: RestApiArrayResult_RestaurantVoucherEligibleStore
  property_count: 1
  slug: flipdish-rest-api-array-result-restaurant-voucher-eligible-store
- name: RestApiArrayResult_RestaurantVoucherPayGreenConfiguration
  property_count: 1
  slug: flipdish-rest-api-array-result-restaurant-voucher-pay-green-configuration
- name: RestApiArrayResult_RestaurantVoucherPayGreenConfigurationSummary
  property_count: 1
  slug: flipdish-rest-api-array-result-restaurant-voucher-pay-green-configuration-summary
- name: RestApiArrayResult_RetentionCampaign
  property_count: 1
  slug: flipdish-rest-api-array-result-retention-campaign
- name: RestApiArrayResult_SmsProviderCredential
  property_count: 1
  slug: flipdish-rest-api-array-result-sms-provider-credential
- name: RestApiArrayResult_StoreChannelAssignment
  property_count: 1
  slug: flipdish-rest-api-array-result-store-channel-assignment
- name: RestApiArrayResult_StoreListItem
  property_count: 1
  slug: flipdish-rest-api-array-result-store-list-item
- name: RestApiArrayResult_StripeCustomConnectedAccount
  property_count: 1
  slug: flipdish-rest-api-array-result-stripe-custom-connected-account
- name: RestApiArrayResult_SubscriptionSummary
  property_count: 1
  slug: flipdish-rest-api-array-result-subscription-summary
- name: RestApiArrayResult_SupportedCountry
  property_count: 1
  slug: flipdish-rest-api-array-result-supported-country
- name: RestApiArrayResult_Teammate
  property_count: 1
  slug: flipdish-rest-api-array-result-teammate
- name: RestApiArrayResult_VoucherDataPoint
  property_count: 1
  slug: flipdish-rest-api-array-result-voucher-data-point
- name: RestApiErrorResult
  property_count: 4
  slug: flipdish-rest-api-error-result
- name: RestApiEventSearchPaginationResult
  property_count: 4
  slug: flipdish-rest-api-event-search-pagination-result
- name: RestApiFinanceSearchPaginationResult_Invoice
  property_count: 4
  slug: flipdish-rest-api-finance-search-pagination-result-invoice
- name: RestApiFinanceSearchPaginationResult_SubscriptionInvoice
  property_count: 4
  slug: flipdish-rest-api-finance-search-pagination-result-subscription-invoice
- name: RestApiIntegerResult
  property_count: 1
  slug: flipdish-rest-api-integer-result
- name: RestApiPaginationResult_App
  property_count: 4
  slug: flipdish-rest-api-pagination-result-app
- name: RestApiPaginationResult_HydraDeviceDetails
  property_count: 4
  slug: flipdish-rest-api-pagination-result-hydra-device-details
- name: RestApiPaginationResult_MetafieldDefinitionRecommendation
  property_count: 4
  slug: flipdish-rest-api-pagination-result-metafield-definition-recommendation
- name: RestApiPaginationResult_MetafieldDefinition
  property_count: 4
  slug: flipdish-rest-api-pagination-result-metafield-definition
- name: RestApiPaginationResult_Order
  property_count: 4
  slug: flipdish-rest-api-pagination-result-order
- name: RestApiPaginationResult_OrderSummary
  property_count: 4
  slug: flipdish-rest-api-pagination-result-order-summary
- name: RestApiPaginationResult_PayoutChargeback
  property_count: 4
  slug: flipdish-rest-api-pagination-result-payout-chargeback
- name: RestApiPaginationResult_PayoutOrder
  property_count: 4
  slug: flipdish-rest-api-pagination-result-payout-order
- name: RestApiPaginationResult_PayoutOtherCharge
  property_count: 4
  slug: flipdish-rest-api-pagination-result-payout-other-charge
- name: RestApiPaginationResult_PayoutRefund
  property_count: 4
  slug: flipdish-rest-api-pagination-result-payout-refund
- name: RestApiPaginationResult_PayoutReport3RefundedOrder
  property_count: 4
  slug: flipdish-rest-api-pagination-result-payout-report3-refunded-order
- name: RestApiPaginationResult_Payout
  property_count: 4
  slug: flipdish-rest-api-pagination-result-payout
- name: RestApiPaginationResult_PendingMenuChanges
  property_count: 4
  slug: flipdish-rest-api-pagination-result-pending-menu-changes
- name: RestApiPaginationResult_PhoneCall
  property_count: 4
  slug: flipdish-rest-api-pagination-result-phone-call
- name: RestApiPaginationResult_Restaurant
  property_count: 4
  slug: flipdish-rest-api-pagination-result-restaurant
- name: RestApiPaginationResult_StoreGroupExtended
  property_count: 4
  slug: flipdish-rest-api-pagination-result-store-group-extended
- name: RestApiPaginationResult_StoreGroup
  property_count: 4
  slug: flipdish-rest-api-pagination-result-store-group
- name: RestApiPaginationResult_UserSearch
  property_count: 4
  slug: flipdish-rest-api-pagination-result-user-search
- name: RestApiPaginationResult_VoucherSummary
  property_count: 4
  slug: flipdish-rest-api-pagination-result-voucher-summary
- name: RestApiPaginationResult_WebhookLog
  property_count: 4
  slug: flipdish-rest-api-pagination-result-webhook-log
- name: RestApiPaginationResult_WebhookSubscription
  property_count: 4
  slug: flipdish-rest-api-pagination-result-webhook-subscription
- name: RestApiResult_AcceptInvitationResult
  property_count: 1
  slug: flipdish-rest-api-result-accept-invitation-result
- name: RestApiResult_AddressFormResponse
  property_count: 1
  slug: flipdish-rest-api-result-address-form-response
- name: RestApiResult_ApmStatistics
  property_count: 1
  slug: flipdish-rest-api-result-apm-statistics
- name: RestApiResult_ApmStatus
  property_count: 1
  slug: flipdish-rest-api-result-apm-status
- name: RestApiResult_AppChannelAssignment
  property_count: 1
  slug: flipdish-rest-api-result-app-channel-assignment
- name: RestApiResult_AppGeneralConfigModel
  property_count: 1
  slug: flipdish-rest-api-result-app-general-config-model
- name: RestApiResult_AppStoreAppConfiguration
  property_count: 1
  slug: flipdish-rest-api-result-app-store-app-configuration
- name: RestApiResult_AppStoreAppEntitlements
  property_count: 1
  slug: flipdish-rest-api-result-app-store-app-entitlements
- name: RestApiResult_AppStoreApp
  property_count: 1
  slug: flipdish-rest-api-result-app-store-app
- name: RestApiResult_BankAccountDetail
  property_count: 1
  slug: flipdish-rest-api-result-bank-account-detail
- name: RestApiResult_BluetoothTerminalStatus
  property_count: 1
  slug: flipdish-rest-api-result-bluetooth-terminal-status
- name: RestApiResult_BuildResultModel
  property_count: 1
  slug: flipdish-rest-api-result-build-result-model
- name: RestApiResult_Channel
  property_count: 1
  slug: flipdish-rest-api-result-channel
- name: RestApiResult_ClientDeviceEnrollmentResult
  property_count: 1
  slug: flipdish-rest-api-result-client-device-enrollment-result
- name: RestApiResult_ClientDevice
  property_count: 1
  slug: flipdish-rest-api-result-client-device
- name: RestApiResult_CountryFormResponse
  property_count: 1
  slug: flipdish-rest-api-result-country-form-response
- name: RestApiResult_CrossSellMenuItems
  property_count: 1
  slug: flipdish-rest-api-result-cross-sell-menu-items
- name: RestApiResult_Customers
  property_count: 1
  slug: flipdish-rest-api-result-customers
- name: RestApiResult_DeliveryZone
  property_count: 1
  slug: flipdish-rest-api-result-delivery-zone
- name: RestApiResult_DnsRecordInformation
  property_count: 1
  slug: flipdish-rest-api-result-dns-record-information
- name: RestApiResult_ExecuteConfigurationActionResult
  property_count: 1
  slug: flipdish-rest-api-result-execute-configuration-action-result
- name: RestApiResult_FulfillmentStatesConfiguration
  property_count: 1
  slug: flipdish-rest-api-result-fulfillment-states-configuration
- name: RestApiResult_HasPaymentMethodResponse
  property_count: 1
  slug: flipdish-rest-api-result-has-payment-method-response
- name: RestApiResult_HomeStatistics
  property_count: 1
  slug: flipdish-rest-api-result-home-statistics
- name: RestApiResult_IndexPageBase
  property_count: 1
  slug: flipdish-rest-api-result-index-page-base
- name: RestApiResult_IndexPage
  property_count: 1
  slug: flipdish-rest-api-result-index-page
- name: RestApiResult_IntercomUserHash
  property_count: 1
  slug: flipdish-rest-api-result-intercom-user-hash
- name: RestApiResult_JobResponse
  property_count: 1
  slug: flipdish-rest-api-result-job-response
- name: RestApiResult_KioskEntitlementsResult
  property_count: 1
  slug: flipdish-rest-api-result-kiosk-entitlements-result
- name: RestApiResult_KioskIotConnectionParameters
  property_count: 1
  slug: flipdish-rest-api-result-kiosk-iot-connection-parameters
- name: RestApiResult_LightspeedSettings
  property_count: 1
  slug: flipdish-rest-api-result-lightspeed-settings
- name: RestApiResult_LocationArea_Location
  property_count: 1
  slug: flipdish-rest-api-result-location-area-location
- name: RestApiResult_MappedLocation
  property_count: 1
  slug: flipdish-rest-api-result-mapped-location
- name: RestApiResult_MenuItemOptionSetItem
  property_count: 1
  slug: flipdish-rest-api-result-menu-item-option-set-item
- name: RestApiResult_MenuItemOptionSet
  property_count: 1
  slug: flipdish-rest-api-result-menu-item-option-set
- name: RestApiResult_MenuNutritionInfoHeader
  property_count: 1
  slug: flipdish-rest-api-result-menu-nutrition-info-header
- name: RestApiResult_MenuSectionAvailability
  property_count: 1
  slug: flipdish-rest-api-result-menu-section-availability
- name: RestApiResult_MenuZone
  property_count: 1
  slug: flipdish-rest-api-result-menu-zone
- name: RestApiResult_MetafieldDefinition
  property_count: 1
  slug: flipdish-rest-api-result-metafield-definition
- name: RestApiResult_NutritionInfo
  property_count: 1
  slug: flipdish-rest-api-result-nutrition-info
- name: RestApiResult_NutritionInfoV2
  property_count: 1
  slug: flipdish-rest-api-result-nutrition-info-v2
- name: RestApiResult_OktaPortalFeatureFlag
  property_count: 1
  slug: flipdish-rest-api-result-okta-portal-feature-flag
- name: RestApiResult_OrderBatchingConfiguration
  property_count: 1
  slug: flipdish-rest-api-result-order-batching-configuration
- name: RestApiResult_OrderPaymentInformation
  property_count: 1
  slug: flipdish-rest-api-result-order-payment-information
- name: RestApiResult_PayoutReport3Details
  property_count: 1
  slug: flipdish-rest-api-result-payout-report3-details
- name: RestApiResult_PayoutReport3Overview
  property_count: 1
  slug: flipdish-rest-api-result-payout-report3-overview
- name: RestApiResult_PayoutReport3PropertyDetails
  property_count: 1
  slug: flipdish-rest-api-result-payout-report3-property-details
- name: RestApiResult_PayoutReport3StorePayouts
  property_count: 1
  slug: flipdish-rest-api-result-payout-report3-store-payouts
- name: RestApiResult_RetentionCampaign
  property_count: 1
  slug: flipdish-rest-api-result-retention-campaign
- name: RestApiResult_SmsProviderCredential
  property_count: 1
  slug: flipdish-rest-api-result-sms-provider-credential
- name: RestApiResult_StoreChannelAssignment
  property_count: 1
  slug: flipdish-rest-api-result-store-channel-assignment
- name: RestApiResult_StoreOrderCapacityConfig
  property_count: 1
  slug: flipdish-rest-api-result-store-order-capacity-config
- name: RestApiResult_StripeConnectedAccount
  property_count: 1
  slug: flipdish-rest-api-result-stripe-connected-account
- name: RestApiResult_StripeTerminalConnectionToken
  property_count: 1
  slug: flipdish-rest-api-result-stripe-terminal-connection-token
- name: RestApiResult_StuartSettings
  property_count: 1
  slug: flipdish-rest-api-result-stuart-settings
- name: RestApiResult_Subscription
  property_count: 1
  slug: flipdish-rest-api-result-subscription
- name: RestApiResult_TelemetrySeriesResult
  property_count: 1
  slug: flipdish-rest-api-result-telemetry-series-result
- name: RestApiResult_TipConfiguration
  property_count: 1
  slug: flipdish-rest-api-result-tip-configuration
- name: RestApiResult_WebsiteImage
  property_count: 1
  slug: flipdish-rest-api-result-website-image
- name: RestApiResult_WebsiteTestimonial
  property_count: 1
  slug: flipdish-rest-api-result-website-testimonial
- name: RestApiResult_WhiteLabelConfigModel
  property_count: 1
  slug: flipdish-rest-api-result-white-label-config-model
- name: RestApiStringArrayResult
  property_count: 1
  slug: flipdish-rest-api-string-array-result
- name: RestApiStringResult
  property_count: 1
  slug: flipdish-rest-api-string-result
- name: RetentionCampaignBase
  property_count: 12
  slug: flipdish-retention-campaign-base
- name: SendUserPushNotificationRequest
  property_count: 2
  slug: flipdish-send-user-push-notification-request
- name: SendUserSmsRequest
  property_count: 3
  slug: flipdish-send-user-sms-request
- name: ServiceCharge
  property_count: 6
  slug: flipdish-service-charge
- name: SetOrderBatchingConfiguration
  property_count: 2
  slug: flipdish-set-order-batching-configuration
- name: SetUserDeliveryLocationCoordinatesRequest
  property_count: 2
  slug: flipdish-set-user-delivery-location-coordinates-request
- name: SetUserDeliveryLocationFieldRequest
  property_count: 2
  slug: flipdish-set-user-delivery-location-field-request
- name: SetVoucherValidityPeriodsSimplifiedRequest
  property_count: 3
  slug: flipdish-set-voucher-validity-periods-simplified-request
- name: SmsProviderCredential
  property_count: 6
  slug: flipdish-sms-provider-credential
- name: SmsProviderCredentialUpdateRequest
  property_count: 3
  slug: flipdish-sms-provider-credential-update-request
- name: StoreAddressBase
  property_count: 8
  slug: flipdish-store-address-base
- name: StoreAddressForm
  property_count: 2
  slug: flipdish-store-address-form
- name: StoreBase
  property_count: 31
  slug: flipdish-store-base
- name: StoreCollectionSettings
  property_count: 6
  slug: flipdish-store-collection-settings
- name: StoreFeeConfig
  property_count: 53
  slug: flipdish-store-fee-config
- name: StoreGroupBase
  property_count: 2
  slug: flipdish-store-group-base
- name: StoreOrderCapacityConfigEditModel
  property_count: 1
  slug: flipdish-store-order-capacity-config-edit-model
- name: StripeAccountLinkRequest
  property_count: 4
  slug: flipdish-stripe-account-link-request
- name: StuartSettings
  property_count: 10
  slug: flipdish-stuart-settings
- name: TeammateBase
  property_count: 4
  slug: flipdish-teammate-base
- name: TelemetrySeriesQueryParameters
  property_count: 4
  slug: flipdish-telemetry-series-query-parameters
- name: TelephonyConfig
  property_count: 10
  slug: flipdish-telephony-config
- name: UnRegisterCardReaderRequest
  property_count: 2
  slug: flipdish-un-register-card-reader-request
- name: UpdateAppStoreAppConfiguration
  property_count: 3
  slug: flipdish-update-app-store-app-configuration
- name: UpdateAppStoreAppExternalProduct
  property_count: 1
  slug: flipdish-update-app-store-app-external-product
- name: UpdateAppStoreApp
  property_count: 18
  slug: flipdish-update-app-store-app
- name: UpdateDriverNotificationToken
  property_count: 1
  slug: flipdish-update-driver-notification-token
- name: UpdateDriverProfileModel
  property_count: 1
  slug: flipdish-update-driver-profile-model
- name: UpdateFulfillmentStatesConfiguration
  property_count: 6
  slug: flipdish-update-fulfillment-states-configuration
- name: UpdateMetafieldDefinition
  property_count: 3
  slug: flipdish-update-metafield-definition
- name: UpdatePayGreenConfigurationRequest
  property_count: 2
  slug: flipdish-update-pay-green-configuration-request
- name: UpdateStorePayGreenConfigurationRequest
  property_count: 2
  slug: flipdish-update-store-pay-green-configuration-request
- name: UpdateTipConfiguration
  property_count: 6
  slug: flipdish-update-tip-configuration
- name: UpdateVoucher
  property_count: 28
  slug: flipdish-update-voucher
- name: UpdateVoucherUsage
  property_count: 3
  slug: flipdish-update-voucher-usage
- name: WebhookEventSample
  property_count: 3
  slug: flipdish-webhook-event-sample
- name: WebhookSubscription
  property_count: 7
  slug: flipdish-webhook-subscription
- name: WebsiteTestimonialBase
  property_count: 2
  slug: flipdish-website-testimonial-base
- name: CampaignStatistics
  property_count: 5
  slug: marketing-campaign-statistics
- name: CreatePayGreenConfigurationRequest
  property_count: 4
  slug: marketing-create-pay-green-configuration-request
- name: CreatePromotion
  property_count: 2
  slug: marketing-create-promotion
- name: CreateVoucher
  property_count: 29
  slug: marketing-create-voucher
- name: LoyaltyCampaign
  property_count: 17
  slug: marketing-loyalty-campaign
- name: PercentDiscountDetails
  property_count: 2
  slug: marketing-percent-discount-details
- name: PromotionAward
  property_count: 2
  slug: marketing-promotion-award
- name: PromotionDetails
  property_count: 3
  slug: marketing-promotion-details
- name: PushNotificationResponse
  property_count: 5
  slug: marketing-push-notification-response
- name: RestaurantVoucherAssignedStore
  property_count: 3
  slug: marketing-restaurant-voucher-assigned-store
- name: RestaurantVoucherEligibleStore
  property_count: 2
  slug: marketing-restaurant-voucher-eligible-store
- name: RestaurantVoucherPayGreenConfiguration
  property_count: 4
  slug: marketing-restaurant-voucher-pay-green-configuration
- name: RestaurantVoucherPayGreenConfigurationSummary
  property_count: 2
  slug: marketing-restaurant-voucher-pay-green-configuration-summary
- name: RestaurantVoucherPayGreenStoreConfiguration
  property_count: 4
  slug: marketing-restaurant-voucher-pay-green-store-configuration
- name: RetentionCampaign
  property_count: 16
  slug: marketing-retention-campaign
- name: SetVoucherValidityPeriodsSimplifiedRequest
  property_count: 3
  slug: marketing-set-voucher-validity-periods-simplified-request
- name: StoreCampaignStartTime
  property_count: 2
  slug: marketing-store-campaign-start-time
- name: StoreListItem
  property_count: 7
  slug: marketing-store-list-item
- name: UpdatePayGreenConfigurationRequest
  property_count: 2
  slug: marketing-update-pay-green-configuration-request
- name: UpdateStorePayGreenConfigurationRequest
  property_count: 2
  slug: marketing-update-store-pay-green-configuration-request
- name: UpdateVoucher
  property_count: 27
  slug: marketing-update-voucher
- name: UpdateVoucherUsage
  property_count: 3
  slug: marketing-update-voucher-usage
- name: ValidityPeriod
  property_count: 3
  slug: marketing-validity-period
- name: VoucherDataPoint
  property_count: 3
  slug: marketing-voucher-data-point
- name: Voucher
  property_count: 33
  slug: marketing-voucher
- name: VoucherSummary
  property_count: 9
  slug: marketing-voucher-summary
- name: VoucherWithStats
  property_count: 38
  slug: marketing-voucher-with-stats
- name: Allergen
  property_count: 3
  slug: menus-allergen
- name: BusinessHoursPeriodBase
  property_count: 5
  slug: menus-business-hours-period-base
- name: BusinessHoursPeriod
  property_count: 8
  slug: menus-business-hours-period
- name: CreateFullMenuItemOptionSetItem
  property_count: 12
  slug: menus-create-full-menu-item-option-set-item
- name: CreateFullMenuItemOptionSet
  property_count: 9
  slug: menus-create-full-menu-item-option-set
- name: CreateFullMenu
  property_count: 8
  slug: menus-create-full-menu
- name: CreateFullMenuSectionItem
  property_count: 18
  slug: menus-create-full-menu-section-item
- name: CreateFullMenuSection
  property_count: 10
  slug: menus-create-full-menu-section
- name: CreateMetadata
  property_count: 3
  slug: menus-create-metadata
- name: HttpPostedFileBase
  property_count: 4
  slug: menus-http-posted-file-base
- name: MenuBase
  property_count: 4
  slug: menus-menu-base
- name: MenuCheckpoint
  property_count: 4
  slug: menus-menu-checkpoint
- name: MenuElementEditResponse
  property_count: 7
  slug: menus-menu-element-edit-response
- name: MenuElementListResponse
  property_count: 5
  slug: menus-menu-element-list-response
- name: MenuItemOptionSetBase
  property_count: 7
  slug: menus-menu-item-option-set-base
- name: MenuItemOptionSetItemBase
  property_count: 8
  slug: menus-menu-item-option-set-item-base
- name: MenuItemOptionSetItem
  property_count: 15
  slug: menus-menu-item-option-set-item
- name: MenuItemOptionSet
  property_count: 12
  slug: menus-menu-item-option-set
- name: MenuNutritionInfoHeader
  property_count: 3
  slug: menus-menu-nutrition-info-header
- name: Menu
  property_count: 14
  slug: menus-menu
- name: MenuSectionBase
  property_count: 8
  slug: menus-menu-section-base
- name: MenuSectionItemBase
  property_count: 15
  slug: menus-menu-section-item-base
- name: MenuSectionItem
  property_count: 23
  slug: menus-menu-section-item
- name: MenuSection
  property_count: 11
  slug: menus-menu-section
- name: MenuSummary
  property_count: 8
  slug: menus-menu-summary
- name: MenuTaxDetails
  property_count: 5
  slug: menus-menu-tax-details
- name: MenuTaxRate
  property_count: 3
  slug: menus-menu-tax-rate
- name: MenuZone
  property_count: 7
  slug: menus-menu-zone
- name: Metadata
  property_count: 3
  slug: menus-metadata
- name: Stream
  property_count: 8
  slug: menus-stream
- name: Channel
  property_count: 6
  slug: orders-channel
- name: Coordinates
  property_count: 2
  slug: orders-coordinates
- name: CreateFulfillmentStatesConfiguration
  property_count: 5
  slug: orders-create-fulfillment-states-configuration
- name: CustomerSummary
  property_count: 6
  slug: orders-customer-summary
- name: DeliveryLocation
  property_count: 7
  slug: orders-delivery-location
- name: FeeSummary
  property_count: 3
  slug: orders-fee-summary
- name: FulfillentStatusActionItem
  property_count: 2
  slug: orders-fulfillent-status-action-item
- name: FulfillmentStatesConfiguration
  property_count: 7
  slug: orders-fulfillment-states-configuration
- name: FulfillmentStatesConfigurationSummary
  property_count: 5
  slug: orders-fulfillment-states-configuration-summary
- name: FulfillmentStatusConfigurationItem
  property_count: 15
  slug: orders-fulfillment-status-configuration-item
- name: MaskedPhoneNumber
  property_count: 3
  slug: orders-masked-phone-number
- name: OrderBatch
  property_count: 5
  slug: orders-order-batch
- name: OrderBatchSummary
  property_count: 4
  slug: orders-order-batch-summary
- name: OrderDeliveryInformationBase
  property_count: 7
  slug: orders-order-delivery-information-base
- name: OrderDeliveryInformation
  property_count: 8
  slug: orders-order-delivery-information
- name: OrderDropOffLocation
  property_count: 6
  slug: orders-order-drop-off-location
- name: OrderFulfillmentStatusBase
  property_count: 3
  slug: orders-order-fulfillment-status-base
- name: OrderFulfillmentStatus
  property_count: 4
  slug: orders-order-fulfillment-status
- name: OrderFulfillmentStatusWithConfigurationActions
  property_count: 6
  slug: orders-order-fulfillment-status-with-configuration-actions
- name: OrderItemOption
  property_count: 10
  slug: orders-order-item-option
- name: OrderItem
  property_count: 14
  slug: orders-order-item
- name: Order
  property_count: 53
  slug: orders-order
- name: OrderSummary
  property_count: 28
  slug: orders-order-summary
- name: OrderVoucherSummary
  property_count: 7
  slug: orders-order-voucher-summary
- name: Refund
  property_count: 3
  slug: orders-refund
- name: StoreSummary
  property_count: 14
  slug: orders-store-summary
- name: TaxItem
  property_count: 3
  slug: orders-tax-item
- name: TipConfiguration
  property_count: 7
  slug: orders-tip-configuration
- name: UpdateFulfillmentStatesConfiguration
  property_count: 6
  slug: orders-update-fulfillment-states-configuration
- name: UpdateTipConfiguration
  property_count: 6
  slug: orders-update-tip-configuration
- name: AccountFieldDefinition
  property_count: 7
  slug: payments-account-field-definition
- name: BankAccountDetail
  property_count: 19
  slug: payments-bank-account-detail
- name: BankAccountDetailsUpdateRequest
  property_count: 12
  slug: payments-bank-account-details-update-request
- name: BankAccountSummary
  property_count: 16
  slug: payments-bank-account-summary
- name: FlipdishFeesDetails
  property_count: 9
  slug: payments-flipdish-fees-details
- name: GetReceiptByOrderIdQueryResponse
  property_count: 10
  slug: payments-get-receipt-by-order-id-query-response
- name: PayoutChargeback
  property_count: 9
  slug: payments-payout-chargeback
- name: PayoutDetail
  property_count: 14
  slug: payments-payout-detail
- name: PayoutOrder
  property_count: 22
  slug: payments-payout-order
- name: PayoutOtherCharge
  property_count: 8
  slug: payments-payout-other-charge
- name: PayoutRefund
  property_count: 11
  slug: payments-payout-refund
- name: PayoutReport3DetailsAdjustments
  property_count: 21
  slug: payments-payout-report3-details-adjustments
- name: PayoutReport3DetailsFlipdishFees
  property_count: 31
  slug: payments-payout-report3-details-flipdish-fees
- name: PayoutReport3DetailsRevenue
  property_count: 8
  slug: payments-payout-report3-details-revenue
- name: PayoutReport3DetailsSummary
  property_count: 8
  slug: payments-payout-report3-details-summary
- name: PayoutReport3OverviewHeader
  property_count: 13
  slug: payments-payout-report3-overview-header
- name: PayoutReport3RefundedOrder
  property_count: 9
  slug: payments-payout-report3-refunded-order
- name: PayoutReport3StorePayout
  property_count: 8
  slug: payments-payout-report3-store-payout
- name: Payout
  property_count: 45
  slug: payments-payout
- name: PayoutStore
  property_count: 12
  slug: payments-payout-store
- name: PreviousOrderItem
  property_count: 7
  slug: payments-previous-order-item
- name: PreviousOrder
  property_count: 24
  slug: payments-previous-order
- name: RevenueAdjustmentsDetails
  property_count: 8
  slug: payments-revenue-adjustments-details
- name: RevenueDetail
  property_count: 13
  slug: payments-revenue-detail
- name: StripeConnectedAccountInfo
  property_count: 7
  slug: payments-stripe-connected-account-info
- name: StripeConnectedAccount
  property_count: 8
  slug: payments-stripe-connected-account
- name: SubscriptionInvoice
  property_count: 11
  slug: payments-subscription-invoice
- name: Subscription
  property_count: 14
  slug: payments-subscription
- name: SubscriptionSummary
  property_count: 10
  slug: payments-subscription-summary
- name: UpcomingInvoice
  property_count: 8
  slug: payments-upcoming-invoice
- name: AnalyticsClientEvent
  property_count: 15
  slug: platform-analytics-client-event
- name: AppCreatedEvent
  property_count: 14
  slug: platform-app-created-event
- name: App
  property_count: 28
  slug: platform-app
- name: AppUpdatedEvent
  property_count: 15
  slug: platform-app-updated-event
- name: BankAccount
  property_count: 14
  slug: platform-bank-account
- name: CustomerDeliveryTrackingOrder
  property_count: 19
  slug: platform-customer-delivery-tracking-order
- name: DeliveryZoneCreatedEvent
  property_count: 14
  slug: platform-delivery-zone-created-event
- name: DeliveryZoneDeletedEvent
  property_count: 14
  slug: platform-delivery-zone-deleted-event
- name: DeliveryZoneUpdatedEvent
  property_count: 14
  slug: platform-delivery-zone-updated-event
- name: EmvNotificationEvent
  property_count: 19
  slug: platform-emv-notification-event
- name: EventSearchResult
  property_count: 141
  slug: platform-event-search-result
- name: ExternalStoreEvent
  property_count: 22
  slug: platform-external-store-event
- name: JobResponse
  property_count: 14
  slug: platform-job-response
- name: KioskBluetoothTerminalFirmwareVersionStatusEvent
  property_count: 16
  slug: platform-kiosk-bluetooth-terminal-firmware-version-status-event
- name: KioskBluetoothTerminalInstallationStatusEvent
  property_count: 14
  slug: platform-kiosk-bluetooth-terminal-installation-status-event
- name: KioskBluetoothTerminalUpdatedEvent
  property_count: 14
  slug: platform-kiosk-bluetooth-terminal-updated-event
- name: LightspeedSettings
  property_count: 23
  slug: platform-lightspeed-settings
- name: LocationCreatedEvent
  property_count: 14
  slug: platform-location-created-event
- name: LoyaltyCampaign
  property_count: 17
  slug: platform-loyalty-campaign
- name: MenuBulkEditEvent
  property_count: 16
  slug: platform-menu-bulk-edit-event
- name: MenuItemOptionSetItem
  property_count: 15
  slug: platform-menu-item-option-set-item
- name: MenuSectionItem
  property_count: 23
  slug: platform-menu-section-item
- name: Order
  property_count: 53
  slug: platform-order
- name: RetentionCampaign
  property_count: 16
  slug: platform-retention-campaign
- name: StoreFeeConfig
  property_count: 53
  slug: platform-store-fee-config
- name: StoreFeeConfigUpdatedEvent
  property_count: 15
  slug: platform-store-fee-config-updated-event
- name: StoreOpeningHoursUpdatedEvent
  property_count: 17
  slug: platform-store-opening-hours-updated-event
- name: Store
  property_count: 52
  slug: platform-store
- name: Voucher
  property_count: 33
  slug: platform-voucher
- name: WebhookLog
  property_count: 15
  slug: platform-webhook-log
- name: AddressFormResponse
  property_count: 4
  slug: stores-address-form-response
- name: BusinessHoursOverrideBase
  property_count: 4
  slug: stores-business-hours-override-base
- name: BusinessHoursOverride
  property_count: 5
  slug: stores-business-hours-override
- name: BusinessHoursPeriodBase
  property_count: 5
  slug: stores-business-hours-period-base
- name: BusinessHoursPeriod
  property_count: 8
  slug: stores-business-hours-period
- name: CreateLocation
  property_count: 4
  slug: stores-create-location
- name: DeliveryZone
  property_count: 6
  slug: stores-delivery-zone
- name: DynamicFormField
  property_count: 8
  slug: stores-dynamic-form-field
- name: DynamicFormRule
  property_count: 3
  slug: stores-dynamic-form-rule
- name: DynamicFormRules
  property_count: 5
  slug: stores-dynamic-form-rules
- name: GoogleAddressResult
  property_count: 5
  slug: stores-google-address-result
- name: GoogleAddress
  property_count: 3
  slug: stores-google-address
- name: LocationArea_Location
  property_count: 5
  slug: stores-location-area-location
- name: LocationAreaWithLocations
  property_count: 5
  slug: stores-location-area-with-locations
- name: PreOrderConfig
  property_count: 10
  slug: stores-pre-order-config
- name: ProcessingFeeConfig
  property_count: 4
  slug: stores-processing-fee-config
- name: ServiceCharge
  property_count: 6
  slug: stores-service-charge
- name: StoreAddressBase
  property_count: 8
  slug: stores-store-address-base
- name: StoreAddress
  property_count: 10
  slug: stores-store-address
- name: StoreBase
  property_count: 31
  slug: stores-store-base
- name: StoreCollectionSettings
  property_count: 6
  slug: stores-store-collection-settings
- name: StoreConfig
  property_count: 6
  slug: stores-store-config
- name: StoreEndOfDayReport
  property_count: 26
  slug: stores-store-end-of-day-report
- name: StoreFeeConfig
  property_count: 53
  slug: stores-store-fee-config
- name: StoreGroupExtended
  property_count: 11
  slug: stores-store-group-extended
- name: StoreGroup
  property_count: 8
  slug: stores-store-group
- name: StoreOrderCapacityConfig
  property_count: 4
  slug: stores-store-order-capacity-config
- name: StoreOrderCapacityPeriod
  property_count: 6
  slug: stores-store-order-capacity-period
- name: Store
  property_count: 52
  slug: stores-store
- name: StoreValidationConfig
  property_count: 5
  slug: stores-store-validation-config
json_structures:
- name: Apps App Config Sales Channel Structure
  property_count: 4
  slug: apps-app-config-sales-channel-structure
- name: Apps App Config Update Model Structure
  property_count: 10
  slug: apps-app-config-update-model-structure
- name: Apps App General Config Model Structure
  property_count: 15
  slug: apps-app-general-config-model-structure
- name: Apps App Store App Configuration Structure
  property_count: 27
  slug: apps-app-store-app-configuration-structure
- name: Apps App Store App Configuration Summary Structure
  property_count: 12
  slug: apps-app-store-app-configuration-summary-structure
- name: Apps App Store App Structure
  property_count: 23
  slug: apps-app-store-app-structure
- name: Apps App Store App Summary Structure
  property_count: 10
  slug: apps-app-store-app-summary-structure
- name: Apps App Store App Support Info Structure
  property_count: 6
  slug: apps-app-store-app-support-info-structure
- name: Apps App Store Config Model Structure
  property_count: 15
  slug: apps-app-store-config-model-structure
- name: Apps App Structure
  property_count: 28
  slug: apps-app-structure
- name: Apps Channel Structure
  property_count: 6
  slug: apps-channel-structure
- name: Apps Create App Store App Structure
  property_count: 18
  slug: apps-create-app-store-app-structure
- name: Apps Execute Configuration Action Result Structure
  property_count: 4
  slug: apps-execute-configuration-action-result-structure
- name: Apps Field Group Structure
  property_count: 5
  slug: apps-field-group-structure
- name: Apps Field Structure
  property_count: 10
  slug: apps-field-structure
- name: Apps Firebase App Structure
  property_count: 4
  slug: apps-firebase-app-structure
- name: Apps Index Page Base Structure
  property_count: 14
  slug: apps-index-page-base-structure
- name: Apps Index Page Structure
  property_count: 16
  slug: apps-index-page-structure
- name: Apps Mobile Apps Statistics Structure
  property_count: 9
  slug: apps-mobile-apps-statistics-structure
- name: Apps Mobile Apps Submission Details Structure
  property_count: 8
  slug: apps-mobile-apps-submission-details-structure
- name: Apps Mobile Apps Submission Status Structure
  property_count: 9
  slug: apps-mobile-apps-submission-status-structure
- name: Apps Mobile Apps Submission Structure
  property_count: 6
  slug: apps-mobile-apps-submission-structure
- name: Apps Play Store Config Model Structure
  property_count: 13
  slug: apps-play-store-config-model-structure
- name: Apps Stream Structure
  property_count: 8
  slug: apps-stream-structure
- name: Apps Supported Country Structure
  property_count: 10
  slug: apps-supported-country-structure
- name: Apps Update App Store App Structure
  property_count: 18
  slug: apps-update-app-store-app-structure
- name: Apps Update Mobile Apps Submission Status Structure
  property_count: 6
  slug: apps-update-mobile-apps-submission-status-structure
- name: Apps White Label Asset Model Structure
  property_count: 5
  slug: apps-white-label-asset-model-structure
- name: Apps White Label Color Scheme Model Structure
  property_count: 14
  slug: apps-white-label-color-scheme-model-structure
- name: Apps White Label Config Model Structure
  property_count: 108
  slug: apps-white-label-config-model-structure
- name: Catalog Catalog Group Reference Structure
  property_count: 4
  slug: catalog-catalog-group-reference-structure
- name: Catalog Catalog Item Structure
  property_count: 11
  slug: catalog-catalog-item-structure
- name: Catalog Create Catalog Group Reference Structure
  property_count: 3
  slug: catalog-create-catalog-group-reference-structure
- name: Catalog Create Catalog Item Structure
  property_count: 9
  slug: catalog-create-catalog-item-structure
- name: Catalog Create Group Reference Structure
  property_count: 2
  slug: catalog-create-group-reference-structure
- name: Catalog Create Group Structure
  property_count: 9
  slug: catalog-create-group-structure
- name: Catalog Create Metafield Definition Structure
  property_count: 8
  slug: catalog-create-metafield-definition-structure
- name: Catalog Create Product Reference Structure
  property_count: 3
  slug: catalog-create-product-reference-structure
- name: Catalog Create Product Structure
  property_count: 9
  slug: catalog-create-product-structure
- name: Catalog Group Reference Structure
  property_count: 3
  slug: catalog-group-reference-structure
- name: Catalog Group Structure
  property_count: 12
  slug: catalog-group-structure
- name: Catalog Metafield Definition Recommendation Structure
  property_count: 7
  slug: catalog-metafield-definition-recommendation-structure
- name: Catalog Metafield Definition Structure
  property_count: 8
  slug: catalog-metafield-definition-structure
- name: Catalog Metafield Structure
  property_count: 2
  slug: catalog-metafield-structure
- name: Catalog Owner Entity Configuration Structure
  property_count: 2
  slug: catalog-owner-entity-configuration-structure
- name: Catalog Pending Menu Changes Structure
  property_count: 2
  slug: catalog-pending-menu-changes-structure
- name: Catalog Pending Menu Changes Summaries Structure
  property_count: 2
  slug: catalog-pending-menu-changes-summaries-structure
- name: Catalog Product Reference Structure
  property_count: 5
  slug: catalog-product-reference-structure
- name: Catalog Product Structure
  property_count: 11
  slug: catalog-product-structure
- name: Catalog Publish Menu Changes Structure
  property_count: 2
  slug: catalog-publish-menu-changes-structure
- name: Catalog Update Catalog Group Reference Structure
  property_count: 3
  slug: catalog-update-catalog-group-reference-structure
- name: Catalog Update Catalog Item Structure
  property_count: 8
  slug: catalog-update-catalog-item-structure
- name: Catalog Update Group Reference Structure
  property_count: 2
  slug: catalog-update-group-reference-structure
- name: Catalog Update Group Structure
  property_count: 8
  slug: catalog-update-group-structure
- name: Catalog Update Metafield Definition Structure
  property_count: 3
  slug: catalog-update-metafield-definition-structure
- name: Catalog Update Product Reference Structure
  property_count: 3
  slug: catalog-update-product-reference-structure
- name: Catalog Update Product Structure
  property_count: 8
  slug: catalog-update-product-structure
- name: Customers Account Detail Base Structure
  property_count: 6
  slug: customers-account-detail-base-structure
- name: Customers Account Detail Structure
  property_count: 11
  slug: customers-account-detail-structure
- name: Customers App Install Structure
  property_count: 10
  slug: customers-app-install-structure
- name: Customers Channel Structure
  property_count: 6
  slug: customers-channel-structure
- name: Customers Create Account Model Structure
  property_count: 6
  slug: customers-create-account-model-structure
- name: Customers Create User Delivery Location Request Structure
  property_count: 8
  slug: customers-create-user-delivery-location-request-structure
- name: Customers Customer Structure
  property_count: 7
  slug: customers-customer-structure
- name: Customers Customer Summary Structure
  property_count: 6
  slug: customers-customer-summary-structure
- name: Customers Delivery Location Structure
  property_count: 7
  slug: customers-delivery-location-structure
- name: Customers Language Structure
  property_count: 4
  slug: customers-language-structure
- name: Customers Order Batch Summary Structure
  property_count: 4
  slug: customers-order-batch-summary-structure
- name: Customers Order Drop Off Location Structure
  property_count: 6
  slug: customers-order-drop-off-location-structure
- name: Customers Order Item Option Structure
  property_count: 10
  slug: customers-order-item-option-structure
- name: Customers Order Item Structure
  property_count: 14
  slug: customers-order-item-structure
- name: Customers Order Structure
  property_count: 53
  slug: customers-order-structure
- name: Customers Order Voucher Summary Structure
  property_count: 7
  slug: customers-order-voucher-summary-structure
- name: Customers Password Reset Model Structure
  property_count: 5
  slug: customers-password-reset-model-structure
- name: Customers Payment Account Structure
  property_count: 9
  slug: customers-payment-account-structure
- name: Customers Pending Invitation Structure
  property_count: 4
  slug: customers-pending-invitation-structure
- name: Customers Store Summary Structure
  property_count: 14
  slug: customers-store-summary-structure
- name: Customers Teammate Base Structure
  property_count: 4
  slug: customers-teammate-base-structure
- name: Customers Teammate Structure
  property_count: 11
  slug: customers-teammate-structure
- name: Customers User Delivery Location Admin Structure
  property_count: 10
  slug: customers-user-delivery-location-admin-structure
- name: Customers User Info Structure
  property_count: 27
  slug: customers-user-info-structure
- name: Customers User Monthly Commission Structure
  property_count: 5
  slug: customers-user-monthly-commission-structure
- name: Customers User Note Structure
  property_count: 7
  slug: customers-user-note-structure
- name: Customers User Order Summary Structure
  property_count: 11
  slug: customers-user-order-summary-structure
- name: Customers User Search Structure
  property_count: 9
  slug: customers-user-search-structure
- name: Customers User Sms Chat Item Structure
  property_count: 5
  slug: customers-user-sms-chat-item-structure
- name: Customers User White Label Config Structure
  property_count: 5
  slug: customers-user-white-label-config-structure
- name: Devices Bluetooth Terminal Status Structure
  property_count: 7
  slug: devices-bluetooth-terminal-status-structure
- name: Devices Card Reader Registration Request Structure
  property_count: 2
  slug: devices-card-reader-registration-request-structure
- name: Devices Card Reader Structure
  property_count: 8
  slug: devices-card-reader-structure
- name: Devices Client Device Assign Enrolled Device Structure
  property_count: 2
  slug: devices-client-device-assign-enrolled-device-structure
- name: Devices Client Device Enroll Structure
  property_count: 3
  slug: devices-client-device-enroll-structure
- name: Devices Client Device Structure
  property_count: 3
  slug: devices-client-device-structure
- name: Devices Client Device Summary Structure
  property_count: 3
  slug: devices-client-device-summary-structure
- name: Devices Geo Point Request Structure
  property_count: 2
  slug: devices-geo-point-request-structure
- name: Devices Kiosk Entitlements Result Structure
  property_count: 2
  slug: devices-kiosk-entitlements-result-structure
- name: Devices Reader Action State Info Structure
  property_count: 4
  slug: devices-reader-action-state-info-structure
- name: Devices Telemetry Series Property Structure
  property_count: 5
  slug: devices-telemetry-series-property-structure
- name: Devices Telemetry Series Query Parameters Structure
  property_count: 4
  slug: devices-telemetry-series-query-parameters-structure
- name: Devices Telemetry Series Result Structure
  property_count: 2
  slug: devices-telemetry-series-result-structure
- name: Devices Un Register Card Reader Request Structure
  property_count: 2
  slug: devices-un-register-card-reader-request-structure
- name: Marketing Campaign Statistics Structure
  property_count: 5
  slug: marketing-campaign-statistics-structure
- name: Marketing Create Pay Green Configuration Request Structure
  property_count: 4
  slug: marketing-create-pay-green-configuration-request-structure
- name: Marketing Create Promotion Structure
  property_count: 2
  slug: marketing-create-promotion-structure
- name: Marketing Create Voucher Structure
  property_count: 29
  slug: marketing-create-voucher-structure
- name: Marketing Loyalty Campaign Structure
  property_count: 17
  slug: marketing-loyalty-campaign-structure
- name: Marketing Percent Discount Details Structure
  property_count: 2
  slug: marketing-percent-discount-details-structure
- name: Marketing Promotion Award Structure
  property_count: 2
  slug: marketing-promotion-award-structure
- name: Marketing Promotion Details Structure
  property_count: 3
  slug: marketing-promotion-details-structure
- name: Marketing Push Notification Response Structure
  property_count: 5
  slug: marketing-push-notification-response-structure
- name: Marketing Restaurant Voucher Assigned Store Structure
  property_count: 3
  slug: marketing-restaurant-voucher-assigned-store-structure
- name: Marketing Restaurant Voucher Eligible Store Structure
  property_count: 2
  slug: marketing-restaurant-voucher-eligible-store-structure
- name: Marketing Restaurant Voucher Pay Green Configuration Structure
  property_count: 4
  slug: marketing-restaurant-voucher-pay-green-configuration-structure
- name: Marketing Restaurant Voucher Pay Green Configuration Summary Structure
  property_count: 2
  slug: marketing-restaurant-voucher-pay-green-configuration-summary-structure
- name: Marketing Restaurant Voucher Pay Green Store Configuration Structure
  property_count: 4
  slug: marketing-restaurant-voucher-pay-green-store-configuration-structure
- name: Marketing Retention Campaign Structure
  property_count: 16
  slug: marketing-retention-campaign-structure
- name: Marketing Set Voucher Validity Periods Simplified Request Structure
  property_count: 3
  slug: marketing-set-voucher-validity-periods-simplified-request-structure
- name: Marketing Store Campaign Start Time Structure
  property_count: 2
  slug: marketing-store-campaign-start-time-structure
- name: Marketing Store List Item Structure
  property_count: 7
  slug: marketing-store-list-item-structure
- name: Marketing Update Pay Green Configuration Request Structure
  property_count: 2
  slug: marketing-update-pay-green-configuration-request-structure
- name: Marketing Update Store Pay Green Configuration Request Structure
  property_count: 2
  slug: marketing-update-store-pay-green-configuration-request-structure
- name: Marketing Update Voucher Structure
  property_count: 27
  slug: marketing-update-voucher-structure
- name: Marketing Update Voucher Usage Structure
  property_count: 3
  slug: marketing-update-voucher-usage-structure
- name: Marketing Validity Period Structure
  property_count: 3
  slug: marketing-validity-period-structure
- name: Marketing Voucher Data Point Structure
  property_count: 3
  slug: marketing-voucher-data-point-structure
- name: Marketing Voucher Structure
  property_count: 33
  slug: marketing-voucher-structure
- name: Marketing Voucher Summary Structure
  property_count: 9
  slug: marketing-voucher-summary-structure
- name: Marketing Voucher With Stats Structure
  property_count: 38
  slug: marketing-voucher-with-stats-structure
- name: Menus Allergen Structure
  property_count: 3
  slug: menus-allergen-structure
- name: Menus Business Hours Period Base Structure
  property_count: 5
  slug: menus-business-hours-period-base-structure
- name: Menus Business Hours Period Structure
  property_count: 8
  slug: menus-business-hours-period-structure
- name: Menus Create Full Menu Item Option Set Item Structure
  property_count: 12
  slug: menus-create-full-menu-item-option-set-item-structure
- name: Menus Create Full Menu Item Option Set Structure
  property_count: 9
  slug: menus-create-full-menu-item-option-set-structure
- name: Menus Create Full Menu Section Item Structure
  property_count: 18
  slug: menus-create-full-menu-section-item-structure
- name: Menus Create Full Menu Section Structure
  property_count: 10
  slug: menus-create-full-menu-section-structure
- name: Menus Create Full Menu Structure
  property_count: 8
  slug: menus-create-full-menu-structure
- name: Menus Create Metadata Structure
  property_count: 3
  slug: menus-create-metadata-structure
- name: Menus Http Posted File Base Structure
  property_count: 4
  slug: menus-http-posted-file-base-structure
- name: Menus Menu Base Structure
  property_count: 4
  slug: menus-menu-base-structure
- name: Menus Menu Checkpoint Structure
  property_count: 4
  slug: menus-menu-checkpoint-structure
- name: Menus Menu Element Edit Response Structure
  property_count: 7
  slug: menus-menu-element-edit-response-structure
- name: Menus Menu Element List Response Structure
  property_count: 5
  slug: menus-menu-element-list-response-structure
- name: Menus Menu Item Option Set Base Structure
  property_count: 7
  slug: menus-menu-item-option-set-base-structure
- name: Menus Menu Item Option Set Item Base Structure
  property_count: 8
  slug: menus-menu-item-option-set-item-base-structure
- name: Menus Menu Item Option Set Item Structure
  property_count: 15
  slug: menus-menu-item-option-set-item-structure
- name: Menus Menu Item Option Set Structure
  property_count: 12
  slug: menus-menu-item-option-set-structure
- name: Menus Menu Nutrition Info Header Structure
  property_count: 3
  slug: menus-menu-nutrition-info-header-structure
- name: Menus Menu Section Base Structure
  property_count: 8
  slug: menus-menu-section-base-structure
- name: Menus Menu Section Item Base Structure
  property_count: 15
  slug: menus-menu-section-item-base-structure
- name: Menus Menu Section Item Structure
  property_count: 23
  slug: menus-menu-section-item-structure
- name: Menus Menu Section Structure
  property_count: 11
  slug: menus-menu-section-structure
- name: Menus Menu Structure
  property_count: 14
  slug: menus-menu-structure
- name: Menus Menu Summary Structure
  property_count: 8
  slug: menus-menu-summary-structure
- name: Menus Menu Tax Details Structure
  property_count: 5
  slug: menus-menu-tax-details-structure
- name: Menus Menu Tax Rate Structure
  property_count: 3
  slug: menus-menu-tax-rate-structure
- name: Menus Menu Zone Structure
  property_count: 7
  slug: menus-menu-zone-structure
- name: Menus Metadata Structure
  property_count: 3
  slug: menus-metadata-structure
- name: Menus Stream Structure
  property_count: 8
  slug: menus-stream-structure
- name: Orders Channel Structure
  property_count: 6
  slug: orders-channel-structure
- name: Orders Coordinates Structure
  property_count: 2
  slug: orders-coordinates-structure
- name: Orders Create Fulfillment States Configuration Structure
  property_count: 5
  slug: orders-create-fulfillment-states-configuration-structure
- name: Orders Customer Summary Structure
  property_count: 6
  slug: orders-customer-summary-structure
- name: Orders Delivery Location Structure
  property_count: 7
  slug: orders-delivery-location-structure
- name: Orders Fee Summary Structure
  property_count: 3
  slug: orders-fee-summary-structure
- name: Orders Fulfillent Status Action Item Structure
  property_count: 2
  slug: orders-fulfillent-status-action-item-structure
- name: Orders Fulfillment States Configuration Structure
  property_count: 7
  slug: orders-fulfillment-states-configuration-structure
- name: Orders Fulfillment States Configuration Summary Structure
  property_count: 5
  slug: orders-fulfillment-states-configuration-summary-structure
- name: Orders Fulfillment Status Configuration Item Structure
  property_count: 15
  slug: orders-fulfillment-status-configuration-item-structure
- name: Orders Masked Phone Number Structure
  property_count: 3
  slug: orders-masked-phone-number-structure
- name: Orders Order Batch Structure
  property_count: 5
  slug: orders-order-batch-structure
- name: Orders Order Batch Summary Structure
  property_count: 4
  slug: orders-order-batch-summary-structure
- name: Orders Order Delivery Information Base Structure
  property_count: 7
  slug: orders-order-delivery-information-base-structure
- name: Orders Order Delivery Information Structure
  property_count: 8
  slug: orders-order-delivery-information-structure
- name: Orders Order Drop Off Location Structure
  property_count: 6
  slug: orders-order-drop-off-location-structure
- name: Orders Order Fulfillment Status Base Structure
  property_count: 3
  slug: orders-order-fulfillment-status-base-structure
- name: Orders Order Fulfillment Status Structure
  property_count: 4
  slug: orders-order-fulfillment-status-structure
- name: Orders Order Fulfillment Status With Configuration Actions Structure
  property_count: 6
  slug: orders-order-fulfillment-status-with-configuration-actions-structure
- name: Orders Order Item Option Structure
  property_count: 10
  slug: orders-order-item-option-structure
- name: Orders Order Item Structure
  property_count: 14
  slug: orders-order-item-structure
- name: Orders Order Structure
  property_count: 53
  slug: orders-order-structure
- name: Orders Order Summary Structure
  property_count: 28
  slug: orders-order-summary-structure
- name: Orders Order Voucher Summary Structure
  property_count: 7
  slug: orders-order-voucher-summary-structure
- name: Orders Refund Structure
  property_count: 3
  slug: orders-refund-structure
- name: Orders Store Summary Structure
  property_count: 14
  slug: orders-store-summary-structure
- name: Orders Tax Item Structure
  property_count: 3
  slug: orders-tax-item-structure
- name: Orders Tip Configuration Structure
  property_count: 7
  slug: orders-tip-configuration-structure
- name: Orders Update Fulfillment States Configuration Structure
  property_count: 6
  slug: orders-update-fulfillment-states-configuration-structure
- name: Orders Update Tip Configuration Structure
  property_count: 6
  slug: orders-update-tip-configuration-structure
- name: Payments Account Field Definition Structure
  property_count: 7
  slug: payments-account-field-definition-structure
- name: Payments Bank Account Detail Structure
  property_count: 19
  slug: payments-bank-account-detail-structure
- name: Payments Bank Account Details Update Request Structure
  property_count: 12
  slug: payments-bank-account-details-update-request-structure
- name: Payments Bank Account Summary Structure
  property_count: 16
  slug: payments-bank-account-summary-structure
- name: Payments Flipdish Fees Details Structure
  property_count: 9
  slug: payments-flipdish-fees-details-structure
- name: Payments Get Receipt By Order Id Query Response Structure
  property_count: 10
  slug: payments-get-receipt-by-order-id-query-response-structure
- name: Payments Payout Chargeback Structure
  property_count: 9
  slug: payments-payout-chargeback-structure
- name: Payments Payout Detail Structure
  property_count: 14
  slug: payments-payout-detail-structure
- name: Payments Payout Order Structure
  property_count: 22
  slug: payments-payout-order-structure
- name: Payments Payout Other Charge Structure
  property_count: 8
  slug: payments-payout-other-charge-structure
- name: Payments Payout Refund Structure
  property_count: 11
  slug: payments-payout-refund-structure
- name: Payments Payout Report3 Details Adjustments Structure
  property_count: 21
  slug: payments-payout-report3-details-adjustments-structure
- name: Payments Payout Report3 Details Flipdish Fees Structure
  property_count: 31
  slug: payments-payout-report3-details-flipdish-fees-structure
- name: Payments Payout Report3 Details Revenue Structure
  property_count: 8
  slug: payments-payout-report3-details-revenue-structure
- name: Payments Payout Report3 Details Summary Structure
  property_count: 8
  slug: payments-payout-report3-details-summary-structure
- name: Payments Payout Report3 Overview Header Structure
  property_count: 13
  slug: payments-payout-report3-overview-header-structure
- name: Payments Payout Report3 Refunded Order Structure
  property_count: 9
  slug: payments-payout-report3-refunded-order-structure
- name: Payments Payout Report3 Store Payout Structure
  property_count: 8
  slug: payments-payout-report3-store-payout-structure
- name: Payments Payout Store Structure
  property_count: 12
  slug: payments-payout-store-structure
- name: Payments Payout Structure
  property_count: 45
  slug: payments-payout-structure
- name: Payments Previous Order Item Structure
  property_count: 7
  slug: payments-previous-order-item-structure
- name: Payments Previous Order Structure
  property_count: 24
  slug: payments-previous-order-structure
- name: Payments Revenue Adjustments Details Structure
  property_count: 8
  slug: payments-revenue-adjustments-details-structure
- name: Payments Revenue Detail Structure
  property_count: 13
  slug: payments-revenue-detail-structure
- name: Payments Stripe Connected Account Info Structure
  property_count: 7
  slug: payments-stripe-connected-account-info-structure
- name: Payments Stripe Connected Account Structure
  property_count: 8
  slug: payments-stripe-connected-account-structure
- name: Payments Subscription Invoice Structure
  property_count: 11
  slug: payments-subscription-invoice-structure
- name: Payments Subscription Structure
  property_count: 14
  slug: payments-subscription-structure
- name: Payments Subscription Summary Structure
  property_count: 10
  slug: payments-subscription-summary-structure
- name: Payments Upcoming Invoice Structure
  property_count: 8
  slug: payments-upcoming-invoice-structure
- name: Platform Analytics Client Event Structure
  property_count: 15
  slug: platform-analytics-client-event-structure
- name: Platform App Created Event Structure
  property_count: 14
  slug: platform-app-created-event-structure
- name: Platform App Structure
  property_count: 28
  slug: platform-app-structure
- name: Platform App Updated Event Structure
  property_count: 15
  slug: platform-app-updated-event-structure
- name: Platform Bank Account Structure
  property_count: 14
  slug: platform-bank-account-structure
- name: Platform Customer Delivery Tracking Order Structure
  property_count: 19
  slug: platform-customer-delivery-tracking-order-structure
- name: Platform Delivery Zone Created Event Structure
  property_count: 14
  slug: platform-delivery-zone-created-event-structure
- name: Platform Delivery Zone Deleted Event Structure
  property_count: 14
  slug: platform-delivery-zone-deleted-event-structure
- name: Platform Delivery Zone Updated Event Structure
  property_count: 14
  slug: platform-delivery-zone-updated-event-structure
- name: Platform Emv Notification Event Structure
  property_count: 19
  slug: platform-emv-notification-event-structure
- name: Platform Event Search Result Structure
  property_count: 141
  slug: platform-event-search-result-structure
- name: Platform External Store Event Structure
  property_count: 22
  slug: platform-external-store-event-structure
- name: Platform Job Response Structure
  property_count: 14
  slug: platform-job-response-structure
- name: Platform Kiosk Bluetooth Terminal Firmware Version Status Event Structure
  property_count: 16
  slug: platform-kiosk-bluetooth-terminal-firmware-version-status-event-structure
- name: Platform Kiosk Bluetooth Terminal Installation Status Event Structure
  property_count: 14
  slug: platform-kiosk-bluetooth-terminal-installation-status-event-structure
- name: Platform Kiosk Bluetooth Terminal Updated Event Structure
  property_count: 14
  slug: platform-kiosk-bluetooth-terminal-updated-event-structure
- name: Platform Lightspeed Settings Structure
  property_count: 23
  slug: platform-lightspeed-settings-structure
- name: Platform Location Created Event Structure
  property_count: 14
  slug: platform-location-created-event-structure
- name: Platform Loyalty Campaign Structure
  property_count: 17
  slug: platform-loyalty-campaign-structure
- name: Platform Menu Bulk Edit Event Structure
  property_count: 16
  slug: platform-menu-bulk-edit-event-structure
- name: Platform Menu Item Option Set Item Structure
  property_count: 15
  slug: platform-menu-item-option-set-item-structure
- name: Platform Menu Section Item Structure
  property_count: 23
  slug: platform-menu-section-item-structure
- name: Platform Order Structure
  property_count: 53
  slug: platform-order-structure
- name: Platform Retention Campaign Structure
  property_count: 16
  slug: platform-retention-campaign-structure
- name: Platform Store Fee Config Structure
  property_count: 53
  slug: platform-store-fee-config-structure
- name: Platform Store Fee Config Updated Event Structure
  property_count: 15
  slug: platform-store-fee-config-updated-event-structure
- name: Platform Store Opening Hours Updated Event Structure
  property_count: 17
  slug: platform-store-opening-hours-updated-event-structure
- name: Platform Store Structure
  property_count: 52
  slug: platform-store-structure
- name: Platform Voucher Structure
  property_count: 33
  slug: platform-voucher-structure
- name: Platform Webhook Log Structure
  property_count: 15
  slug: platform-webhook-log-structure
- name: Stores Address Form Response Structure
  property_count: 4
  slug: stores-address-form-response-structure
- name: Stores Business Hours Override Base Structure
  property_count: 4
  slug: stores-business-hours-override-base-structure
- name: Stores Business Hours Override Structure
  property_count: 5
  slug: stores-business-hours-override-structure
- name: Stores Business Hours Period Base Structure
  property_count: 5
  slug: stores-business-hours-period-base-structure
- name: Stores Business Hours Period Structure
  property_count: 8
  slug: stores-business-hours-period-structure
- name: Stores Create Location Structure
  property_count: 4
  slug: stores-create-location-structure
- name: Stores Delivery Zone Structure
  property_count: 6
  slug: stores-delivery-zone-structure
- name: Stores Dynamic Form Field Structure
  property_count: 8
  slug: stores-dynamic-form-field-structure
- name: Stores Dynamic Form Rule Structure
  property_count: 3
  slug: stores-dynamic-form-rule-structure
- name: Stores Dynamic Form Rules Structure
  property_count: 5
  slug: stores-dynamic-form-rules-structure
- name: Stores Google Address Result Structure
  property_count: 5
  slug: stores-google-address-result-structure
- name: Stores Google Address Structure
  property_count: 3
  slug: stores-google-address-structure
- name: Stores Location Area Location Structure
  property_count: 5
  slug: stores-location-area-location-structure
- name: Stores Location Area With Locations Structure
  property_count: 5
  slug: stores-location-area-with-locations-structure
- name: Stores Pre Order Config Structure
  property_count: 10
  slug: stores-pre-order-config-structure
- name: Stores Processing Fee Config Structure
  property_count: 4
  slug: stores-processing-fee-config-structure
- name: Stores Service Charge Structure
  property_count: 6
  slug: stores-service-charge-structure
- name: Stores Store Address Base Structure
  property_count: 8
  slug: stores-store-address-base-structure
- name: Stores Store Address Structure
  property_count: 10
  slug: stores-store-address-structure
- name: Stores Store Base Structure
  property_count: 31
  slug: stores-store-base-structure
- name: Stores Store Collection Settings Structure
  property_count: 6
  slug: stores-store-collection-settings-structure
- name: Stores Store Config Structure
  property_count: 6
  slug: stores-store-config-structure
- name: Stores Store End Of Day Report Structure
  property_count: 26
  slug: stores-store-end-of-day-report-structure
- name: Stores Store Fee Config Structure
  property_count: 53
  slug: stores-store-fee-config-structure
- name: Stores Store Group Extended Structure
  property_count: 11
  slug: stores-store-group-extended-structure
- name: Stores Store Group Structure
  property_count: 8
  slug: stores-store-group-structure
- name: Stores Store Order Capacity Config Structure
  property_count: 4
  slug: stores-store-order-capacity-config-structure
- name: Stores Store Order Capacity Period Structure
  property_count: 6
  slug: stores-store-order-capacity-period-structure
- name: Stores Store Structure
  property_count: 52
  slug: stores-store-structure
- name: Stores Store Validation Config Structure
  property_count: 5
  slug: stores-store-validation-config-structure
jsonld:
- class_count: 30
  name: Flipdish Apps Context
  property_count: 273
  slug: flipdish-apps-context
- class_count: 27
  name: Flipdish Catalog Context
  property_count: 33
  slug: flipdish-catalog-context
- class_count: 120
  name: Flipdish Context
  property_count: 266
  slug: flipdish-context
- class_count: 30
  name: Flipdish Customers Context
  property_count: 214
  slug: flipdish-customers-context
- class_count: 14
  name: Flipdish Devices Context
  property_count: 35
  slug: flipdish-devices-context
- class_count: 27
  name: Flipdish Marketing Context
  property_count: 98
  slug: flipdish-marketing-context
- class_count: 30
  name: Flipdish Menus Context
  property_count: 95
  slug: flipdish-menus-context
- class_count: 30
  name: Flipdish Orders Context
  property_count: 163
  slug: flipdish-orders-context
- class_count: 30
  name: Flipdish Payments Context
  property_count: 259
  slug: flipdish-payments-context
- class_count: 30
  name: Flipdish Platform Context
  property_count: 520
  slug: flipdish-platform-context
- class_count: 30
  name: Flipdish Stores Context
  property_count: 224
  slug: flipdish-stores-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flipdish.com over HTTP.
  name: Flipdish MCP Server
  slug: flipdish
modified: '2026-06-02'
name: Flipdish
nav: Providers
network: true
overview: 'Flipdish publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 87 APIs, including Accounts API, Address API, Apm API, and 84 more. Tagged areas include Restaurant, Online Ordering, Mobile App, Point-of-Sale, and Order.


  The Flipdish catalog on APIs.io includes 11 JSON-LD contexts and 3 Spectral governance rulesets.


  Flipdish''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 67 more developer resources.'
plans:
- name: Flipdish Plans Pricing
  plan_count: 1
  slug: flipdish-plans-pricing
- name: Flipdish Price Estimates
  plan_count: 0
  slug: flipdish-price-estimates
random_paper: 11
rate_limits:
- limit_count: 2
  name: Flipdish Rate Limits
  slug: flipdish-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Flipdish — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: flipdish-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 100
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: Flipdish — spectral rules rules
  rule_count: 32
  severity_counts:
    error: 16
    hint: 0
    info: 0
    warn: 16
  slug: flipdish-spectral-rules-spectral-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Flipdish API Rules
  rule_count: 37
  severity_counts:
    error: 10
    hint: 0
    info: 7
    warn: 20
  slug: flipdish-spectral-rules
scopes:
- name: Flipdish Scopes
  scope_count: 1
  slug: flipdish-scopes
  summary_line: 1 scope · implicit/clientCredentials
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 19.5
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.75
  coverage:
    artifact_dirs: 42
    catalog_earned: 79.0
    catalog_earned_first_party: 8.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 45.5
    contract_quality: 68.8
    developer_ergonomics: 50.6
    discoverability: 86.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.6
      total: 87
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/flipdish/flipdish-2026-06-20T181315.png
security:
- kind: authentication
  name: Flipdish Authentication
  slug: flipdish-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Flipdish Domain Security
  slug: flipdish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flipdish Vulnerability Disclosure
  slug: flipdish-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: flipdish-accept-and-dispatch-order
  slug: flipdish-accept-and-dispatch-order
  url: https://artifacts.apis.io/flipdish/skills/flipdish-accept-and-dispatch-order.md
- name: flipdish-manage-webhook-subscription
  slug: flipdish-manage-webhook-subscription
  url: https://artifacts.apis.io/flipdish/skills/flipdish-manage-webhook-subscription.md
slug: flipdish
tags:
- Restaurant
- Online Ordering
- Mobile App
- Point-of-Sale
- Order
- Menus
- Payments
- Webhook
website: https://www.flipdish.com
---
