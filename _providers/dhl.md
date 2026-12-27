---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - finops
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    mcp_server: false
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 224
  human_in_the_loop: 2
  name: DHL Agentic Access
  operation_count: 506
  slug: dhl-agentic-access
  summary_line: 506 operations · 224 acting · 2 human-in-the-loop
api_count: 63
apis:
- description: One-stop solution for shipping products including duty and tax calculations, shipping labels, manifests, and tracking for DHL eCommerce Americas customers.
  name: User Guide DHL eCommerce Americas
  slug: user-guide-dhl-ecommerce-americas
- description: Documents product updates, features, enhancements, and bug fixes for DHL eCommerce Americas APIs.
  name: Changelog DHL eCommerce Americas
  slug: changelog-dhl-ecommerce-americas
- description: Electronic order management for Deutsche Post commercial and logistics processes.
  name: Deutsche Post Order Management AM
  slug: deutsche-post-order-management-am-post-parcel-germany
- description: Carrier-agnostic duty and tax calculator that works with any global carrier; includes a 30-day free trial offering from DHL.
  name: Duty and Tax Calculator Unified
  slug: duty-and-tax-calculator
- description: Provides reference data for products, fields, and glossary information across DHL eCommerce Americas APIs.
  name: References DHL eCommerce Americas
  slug: references-dhl-ecommerce-americas
- baseURL: https://api.dhl.com/location-finder/v1
  baseurl_source: declared
  description: The Find By Address API from DHL — 1 operation(s) for find by address.
  name: DHL Find By Address API
  phrasing_intents:
  - id: findByAddress
    intent: Find DHL service points by address
    question: Which DHL service points are near a given postal code?
  phrasing_ops: 1
  slug: dhl-find-by-address-api
- baseURL: https://api.dhl.com/location-finder/v1
  baseurl_source: declared
  description: The Find By Geo API from DHL — 1 operation(s) for find by geo.
  name: DHL Find By Geo API
  phrasing_intents:
  - id: findByGeo
    intent: Find service points near a coordinate
    question: Which DHL service points are near a given latitude and longitude?
  phrasing_ops: 1
  slug: dhl-find-by-geo-api
- baseURL: https://api.dhl.com/location-finder/v1
  baseurl_source: declared
  description: The Find By Keyword Id API from DHL — 1 operation(s) for find by keyword id.
  name: DHL Find By Keyword Id API
  phrasing_intents:
  - id: findByKeywordId
    intent: Find service points by keyword ID
    question: How do I find DHL service points using a keyword ID?
  phrasing_ops: 1
  slug: dhl-find-by-keyword-id-api
- description: The Find By Location Id API from DHL — 1 operation(s) for find by location id.
  name: DHL Find By Location Id API
  slug: dhl-find-by-location-id-api
- description: DHL Express MyDHL SOAP web services (rate/book, tracking, pickup, ePOD, address validation, invoice upload); WSDLs fetched from the service endpoints documented on the API reference page.
  name: MyDHL API SOAP (DHL Express)
  slug: mydhl-api-soap-dhl-express
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The Access Token API from DHL — 1 operation(s) for access token.
  name: DHL Access Token API
  phrasing_intents:
  - id: postAuthV1Accesstoken
    intent: Generate a new access token
    question: How do I get a fresh access token for the DHL eCommerce API?
  phrasing_ops: 1
  slug: dhl-access-token-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Account API from DHL — 2 operation(s) for account.
  name: DHL Account API
  phrasing_intents:
  - id: postAccountV4Webhooks
    intent: Register a webhook for a pickup account
    question: How do I get tracking events pushed to my server when I have a pickup account?
  - id: getAccountV4Webhooks
    intent: List my account webhooks
    question: Which webhooks are registered to my DHL account?
  - id: getAccountV4WebhooksByHookId
    intent: Get a webhook
    question: What URL and status does a specific webhook have?
  - id: putAccountV4WebhooksByHookId
    intent: Update a webhook
    question: Can I deactivate a webhook without deleting it?
  - id: deleteAccountV4WebhooksByHookId
    intent: Delete a webhook
    question: How do I stop tracking events being sent to a webhook?
  phrasing_ops: 5
  slug: dhl-account-api
- baseURL: https://api.dhl.com/freight/info/additionalservice/v1
  baseurl_source: declared
  description: The ADDITIONALSERVICE API from DHL — 2 operation(s) for additionalservice.
  name: DHL ADDITIONALSERVICE API
  phrasing_intents:
  - id: additionalservicesProductsProductcodeAdditionalservices
    intent: List additional services available for a product
    question: Which additional services can I add to a freight product?
  - id: additionalservicesValidationResults
    intent: Validate additional services for a product
    question: Can I check whether a product's additional services are valid before shipping?
  phrasing_ops: 2
  slug: dhl-additionalservice-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The address API from DHL — 1 operation(s) for address.
  name: DHL Address API
  phrasing_intents:
  - id: exp-api-address-validate
    intent: Check DHL Express pickup and delivery at a location
    question: Can DHL Express pick up or deliver to a given postal code?
  phrasing_ops: 1
  slug: dhl-address-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Create, update or get addresses use in processings. You need an access token with ROLE_DIS_ACCESS to access this resource.
  name: DHL Addresses API
  phrasing_intents:
  - id: updateAddress
    intent: Update an existing address
    question: Can I change the name and street on a customer's contact address?
  - id: deleteAddress
    intent: Delete an address
    question: How do I remove an address from a customer?
  - id: getAddresses
    intent: Find addresses by customer
    question: Which addresses belong to a customer?
  - id: createAddress
    intent: Add a new address
    question: How do I add a new address for a customer?
  phrasing_ops: 4
  slug: dhl-addresses-api
- baseURL: https://api-eu.dhl.com/post/de/shipping/im/v1
  baseurl_source: declared
  description: The rest resource app is used to sell the INTERNETMARKE that are generated in DP DHL's INTERNETMARKE application. The internet stamp is generated via an individual cash account assigned to the end cus
  name: DHL App Resource API
  phrasing_intents:
  - id: chargeWallet
    intent: Charge a user's wallet
    question: How do I top up a customer's wallet with a given amount?
  - id: initShoppingCartApp
    intent: Start a shopping cart
    question: How do I create a new shopping cart for a user?
  - id: checkoutShoppingCartPNGApp
    intent: Checkout a shopping cart to PNG
    question: Can I check out a shopping cart and get a PNG preview of the stamp?
  - id: checkoutShoppingCartPDFApp
    intent: Checkout a shopping cart to PDF
    question: How do I check out a shopping cart and get a PDF preview of the stamp?
  - id: retrieveRetoureStateApp
    intent: Check return status for a shop order
    question: What is the return status for a shop order?
  - id: retoureVouchersApp
    intent: Request a return for a shopping cart
    question: How do I request a return for all items in a shopping cart?
  - id: retrieveShoppingCartApp
    intent: Get a shopping cart
    question: How do I fetch a shopping cart by its order ID?
  - id: retrieveCatalogApp
    intent: Get the app catalog
    question: What catalog types can I request for the app?
  phrasing_ops: 8
  slug: dhl-appresource-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The ATAddressData API from DHL — 6 operation(s) for ataddressdata.
  name: DHL AT Address Data API
  phrasing_intents:
  - id: getAtBuildings
    intent: Find Austrian buildings by postal code and street
    question: Which buildings in Austria match a postal code, city and street?
  - id: getAtCities
    intent: Find Austrian cities
    question: What Austrian cities match a city name?
  - id: getAtPostalCodes
    intent: Find Austrian postal codes
    question: What Austrian postal codes start with a given code?
  - id: getAtPostalCodeCities
    intent: Find Austrian postal code and city pairs
    question: Which Austrian postal codes go with a given city?
  - id: getAtPostalCodeCityStreets
    intent: Find Austrian streets for a postal code and city
    question: Which Austrian streets are in a given postal code and city?
  - id: getAtStreets
    intent: Find Austrian streets
    question: What Austrian streets match a street name?
  phrasing_ops: 6
  slug: dhl-ataddressdata-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Auth API from DHL — 1 operation(s) for auth.
  name: DHL Auth API
  phrasing_intents:
  - id: postAuthV4Accesstoken
    intent: Get an access token for the API
    question: How do I get an access token to call the DHL eCommerce API?
  phrasing_ops: 1
  slug: dhl-auth-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The Authentication and authorization API from DHL — 3 operation(s) for authentication and authorization.
  name: DHL Authentication and authorization API
  phrasing_intents:
  - id: refreshToken
    intent: Exchange a refresh token for a new access token
    question: How do I get a fresh access token when my old one expires?
  - id: apiKey
    intent: Get an access and refresh token from an API key
    question: How do I authenticate with my API key and get an access token?
  - id: accountNumbers
    intent: List account numbers an API key grants access to
    question: Which account numbers does my API key have access to?
  phrasing_ops: 3
  slug: dhl-authentication-and-authorization-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The AWBs API from DHL — 1 operation(s) for awbs.
  name: DHL AWBs API
  phrasing_intents:
  - id: createAwb
    intent: Create a single air waybill
    question: How do I create one air waybill for a parcel shipment?
  phrasing_ops: 1
  slug: dhl-awbs-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The Buildings API from DHL — 2 operation(s) for buildings.
  name: DHL Buildings API
  phrasing_intents:
  - id: getBuildings
    intent: Search buildings by address
    question: Which buildings match a postal code and city?
  - id: logSelectedBuildings
    intent: Log a selected building
    question: How do I record that a user picked a building?
  phrasing_ops: 2
  slug: dhl-buildings-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Bulk Orders API from DHL — 5 operation(s) for bulk orders.
  name: DHL Bulk Orders API
  phrasing_intents:
  - id: createBulkOrder
    intent: Create a bulk order for a customer
    question: How do I create a bulk order for a customer with many bags?
  - id: getBulkOrder
    intent: Get a bulk order
    question: What is the status of a bulk order I created?
  - id: downloadBulkPaperwork
    intent: Download the paperwork for a bulk order
    question: How do I download the paperwork for a bulk order?
  - id: getBagTagLabel
    intent: Get bag tag labels for bags
    question: How do I print bag tag labels for several bags?
  - id: createMixedOrder
    intent: Create a mixed order
    question: How do I create a mixed order with a specific product and service level?
  phrasing_ops: 5
  slug: dhl-bulk-orders-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The Bulk Recipients API from DHL — 2 operation(s) for bulk recipients.
  name: DHL Bulk Recipients API
  phrasing_intents:
  - id: getBulkRecipients
    intent: Find bulk recipients by name, postal code or city
    question: How do I find a bulk recipient by name and postal code?
  - id: logSelectedBulkRecipient
    intent: Log a selected bulk recipient
    question: How do I log a bulk recipient selection for a tracking ID?
  phrasing_ops: 2
  slug: dhl-bulk-recipients-api
- baseURL: https://api-eu.dhl.com/parcel/de/account/auth/ropc/v1
  baseurl_source: declared
  description: Regular business calls
  name: DHL Business Operations API
  phrasing_intents:
  - id: hello
    intent: Test the bearer token
    question: Can I check that my bearer token works before sending real requests?
  phrasing_ops: 1
  slug: dhl-businessoperations-api
- baseURL: https://api.epost.docuguide.com
  baseurl_source: declared
  description: 'Campaign-Bereich für DialogPost nationaler Versand. Authentifizierung erfolgt über Bearer-Token im Http-Header (Authorization: Bearer #token#)'
  name: DHL Campaign API
  phrasing_intents:
  - id: Campaign_CostEstimate
    intent: Preview the cost of a direct mail campaign
    question: How much will my direct mail campaign cost before I commit?
  - id: Campaign_SampleRequest
    intent: Generate sample documents for a campaign
    question: Can I generate sample mail pieces before finalizing a campaign?
  - id: Campaign_SampleData
    intent: Download generated sample documents
    question: Where do I download the sample documents I requested for my campaign?
  - id: Campaign_OpenCampaign
    intent: Open a new campaign
    question: How do I open a new direct mail campaign with my artwork and addresses?
  - id: Campaign_ConfirmRequest
    intent: Request test documents for a campaign
    question: How do I get five test mail pieces of my campaign for review?
  - id: Campaign_ConfirmData
    intent: Download a campaign's test documents
    question: Where do I download the test documents for my campaign?
  - id: Campaign_FinalizeInfo
    intent: Get a campaign's finalization details
    question: What are the contract terms and prices for my campaign before finalizing?
  - id: Campaign_Finalize
    intent: Finalize a campaign for production
    question: How do I send my campaign to production?
  phrasing_ops: 12
  slug: dhl-campaign-api
- baseURL: https://apigateway.bluedart.com/in/transportation/cancel-pickup/v1
  baseurl_source: declared
  description: The Cancel Pickup API from DHL — 1 operation(s) for cancel pickup.
  name: DHL Cancel Pickup API
  phrasing_intents:
  - id: postCancelPickup
    intent: Cancel a scheduled pickup
    question: How do I cancel a pickup I scheduled with DHL?
  phrasing_ops: 1
  slug: dhl-cancel-pickup-api
- baseURL: https://apigateway.bluedart.com/in/transportation/waybill/v1
  baseurl_source: declared
  description: The Cancel Waybill API from DHL — 1 operation(s) for cancel waybill.
  name: DHL Cancel Waybill API
  phrasing_intents:
  - id: postCancelWaybill
    intent: Cancel a waybill before the manifest
    question: Can I cancel a waybill before it is included in the shipment manifest?
  phrasing_ops: 1
  slug: dhl-cancel-waybill-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The Capabilities API from DHL — 1 operation(s) for capabilities.
  name: DHL Capabilities API
  phrasing_intents:
  - id: capabilities
    intent: Check what shipping capabilities a sender type has
    question: Which shipping services and products are available to a sender type?
  phrasing_ops: 1
  slug: dhl-capabilities-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The CHAddressData API from DHL — 12 operation(s) for chaddressdata.
  name: DHL CH Address Data API
  phrasing_intents:
  - id: getChBuildings
    intent: Find Swiss buildings by postal code and house number
    question: Which Swiss buildings match a postal code, city, street and house number?
  - id: getChCities
    intent: Find Swiss cities
    question: What Swiss cities match a city name part?
  - id: getChPostalCodes
    intent: Find Swiss postal codes
    question: What Swiss postal codes start with a given number?
  - id: getChPostalCodeCities
    intent: Find Swiss postal code and city combinations
    question: Which Swiss postal codes go with a given city?
  - id: getChPostalCodeCityStreets
    intent: Search matching Swiss postal code, city and street combos
    question: What Swiss postal codes match a city and street?
  - id: getChStreets
    intent: Find Swiss streets
    question: What Swiss streets match a street name part?
  - id: logSelectedChBuildings
    intent: Log a selected Swiss building
    question: How do I record that a user picked a Swiss building?
  - id: logSelectedChCity
    intent: Log a selected Swiss city
    question: How do I record that a user picked a Swiss city?
  phrasing_ops: 12
  slug: dhl-chaddressdata-api
- baseURL: https://api.epost.docuguide.com
  baseurl_source: declared
  description: 'Client-Bereich zum Anpassen von anmeldespezifischen Daten. Authentifizierung erfolgt über Bearer-Token im Http-Header (Authorization: Bearer #token#)'
  name: DHL Client API
  phrasing_intents:
  - id: Client_PostEMailRequest
    intent: Request a code to change my email
    question: How do I change the email address on my account?
  - id: Client_PostSetEMail
    intent: Confirm an email change with a code
    question: How do I confirm a new email address with the code I received?
  - id: Client_PostMobileRequest
    intent: Request a mobile code change code by email
    question: How do I get a security code to change my mobile number?
  - id: Client_PostSetMobile
    intent: Confirm a phone number change with a code
    question: How do I confirm a new phone number with the code I received?
  - id: Client_PostTestEMail
    intent: Send a test email to my account
    question: Can I send a test email to my account to confirm it works?
  - id: Client_PostTestMobile
    intent: Send a test SMS to my phone
    question: Can I send a test SMS to my phone to confirm it works?
  phrasing_ops: 6
  slug: dhl-client-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Containers API from DHL — 4 operation(s) for containers.
  name: DHL Containers API
  phrasing_intents:
  - id: createContainer
    intent: Create a container for packages
    question: How do I create a container ID for packages to be shipped?
  - id: managePackages
    intent: Add or remove packages from a container
    question: How do I add packages to an existing container?
  - id: closeContainer
    intent: Close a container
    question: How do I close a container so no more packages can be added?
  - id: getContainerId
    intent: Get a container's details
    question: What are the details of an existing container?
  phrasing_ops: 4
  slug: dhl-containers-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Cost calculation for DIALOGPOST, POSTWURFSPEZIAL and POSTAKTUELL.
  name: DHL cost calculation API
  phrasing_intents:
  - id: calculateCosts
    intent: Calculate costs for one mailing item
    question: How much does it cost to mail a single postcard of a given size and weight?
  - id: calculateCosts_1
    intent: Calculate costs for Post Aktuell mailings
    question: How do I get a cost estimate for a Post Aktuell mailing?
  - id: indicateCosts
    intent: Calculate costs for a mailing with a list of items
    question: Can I get cost estimates for each item in a mailing list?
  - id: indicateCosts_1
    intent: Calculate costs for a Dialogpost mailing
    question: How do I get a cost estimate for a Dialogpost mailing?
  phrasing_ops: 4
  slug: dhl-cost-calculation-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Courier Pickup in Italy and France API from DHL — 1 operation(s) for courier pickup in italy and france.
  name: DHL Courier Pickup in Italy and France API
  phrasing_intents:
  - id: postCccCourierPickup
    intent: Request a courier pickup for a shipment
    question: How do I book a courier pickup for a shipment in France or Italy?
  phrasing_ops: 1
  slug: dhl-courier-pickup-in-italy-and-france-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The Customer API V1 API from DHL — 1 operation(s) for customer api v1.
  name: DHL Customer API V1 API
  phrasing_intents:
  - id: getCustomerV1TradingLocations
    intent: List a customer's trading locations
    question: Which trading locations are set up for my customer account?
  phrasing_ops: 1
  slug: dhl-customer-api-v1-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Customers API from DHL — 6 operation(s) for customers.
  name: DHL Customers API
  phrasing_intents:
  - id: createItem
    intent: Create a single item
    question: How do I add a single package to a customer's account without an order?
  - id: getItems
    intent: List a customer's single items
    question: What single items have I created for a customer that aren't on an order yet?
  - id: getItemByBarcode
    intent: Get a single item by barcode
    question: How do I look up one item's details by its barcode?
  - id: updateCustomerItem
    intent: Update a single item
    question: Can I change the recipient or destination country on an item?
  - id: getCustomerItemLabel
    intent: Get a single item's label
    question: How do I print a label for one item?
  - id: getBagTag
    intent: Get a bag's label
    question: How do I print a label for a bag of items?
  - id: createCustomerOrder
    intent: Create an order from existing items
    question: How do I turn a batch of existing items into an order?
  - id: createClosedBag
    intent: Create and close a bag of items
    question: How do I pack several items into one bag and close it?
  phrasing_ops: 8
  slug: dhl-customers-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The CustomForms API from DHL — 3 operation(s) for customforms.
  name: DHL Custom Forms API
  phrasing_intents:
  - id: getAllCustomsFormsByShipment
    intent: List customs forms for a shipment
    question: Which customs forms have been filled out for a shipment?
  - id: getCustomsFormsForTypeByShipment
    intent: Get one customs form type for a shipment
    question: Can I fetch just the CN23 form for a shipment?
  - id: getAllCustomsFormsByLabel
    intent: List customs forms for a label
    question: Which customs forms are attached to a shipping label?
  phrasing_ops: 3
  slug: dhl-customforms-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The Customs Declaration API V1 API from DHL — 1 operation(s) for customs declaration api v1.
  name: DHL Customs Declaration API V1 API
  phrasing_intents:
  - id: getCustomsdeclarationV1Documents
    intent: Get customs documents for a shipment
    question: Where do I get the customs invoice for a shipment I already created?
  phrasing_ops: 1
  slug: dhl-customs-declaration-api-v1-api
- baseURL: https://api-eu.dhl.com/parcel/de/shipping/v2
  baseurl_source: declared
  description: Upload customs documents for paperless customs clearance
  name: DHL Customs Documents API
  phrasing_intents:
  - id: customsDocumentsPost
    intent: Upload customs documents for paperless clearance
    question: How do I upload a commercial invoice for a shipment going to a country that allows paperless customs clearance?
  phrasing_ops: 1
  slug: dhl-customs-documents-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: The Data API from DHL — 20 operation(s) for data.
  name: DHL Data API
  phrasing_intents:
  - id: searchZone
    intent: Find postal zones matching a shape
    question: Which postal zones cover a given set of coordinates?
  - id: searchRegion
    intent: Draw a region shape for mailing
    question: How large is a particular region for a direct-mail campaign?
  - id: searchPostalCode
    intent: Find postal codes matching a shape
    question: Which postal codes cover a given set of coordinates?
  - id: uploadFiles_1
    intent: Upload a shape file for postal codes
    question: How do I upload a shapefile to define postal code areas?
  - id: costs
    intent: Estimate postal code mail costs
    question: How many households and what is the cost of mailing to a postal code area?
  - id: searchNeighbourhood
    intent: Draw a neighbourhood shape for mailing
    question: How many households live in a set of postal codes?
  - id: searchNeighbourhoodSuggestion
    intent: Suggest postal neighbourhoods by prefix
    question: What postal neighbourhoods start with a given prefix?
  - id: searchNeighbourhoodData
    intent: Search postal neighbourhood data sets
    question: Can I search postal neighbourhood data by city or postal code?
  phrasing_ops: 20
  slug: dhl-data-api
- baseURL: https://api-eu.dhl.com/post/de/tracking/push/v2
  baseurl_source: declared
  description: The Data Request API from DHL — 1 operation(s) for data request.
  name: DHL Data Request API
  phrasing_intents:
  - id: replayEvents
    intent: Replay push events for a subscription
    question: Can I replay push events for a subscription that failed to deliver?
  phrasing_ops: 1
  slug: dhl-data-request-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Manage induction information for POSTWURFSPEZIAL and POSTAKTUELL processings.You need an access token with ROLE_DIS_ACCESS to access this resource.
  name: DHL Default induction API
  phrasing_intents:
  - id: getInduction
    intent: Get a customer's default induction setting
    question: What default induction does a customer have set up?
  - id: updatePayment_1
    intent: Update a customer's default induction setting
    question: How do I change a customer's default induction type?
  - id: createInduction
    intent: Set a customer's default induction
    question: How do I define a customer's default induction for the first time?
  - id: deletePayment_1
    intent: Remove a customer's default induction
    question: How do I clear a customer's default induction setting?
  phrasing_ops: 4
  slug: dhl-default-induction-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Manage payment information for POSTWURFSPEZIAL and POSTAKTUELL processings.You need an access token with ROLE_DIS_ACCESS to access this resource.
  name: DHL Default payment API
  phrasing_intents:
  - id: getPayment
    intent: Get a customer's default payment method
    question: Which default payment method is set for a customer?
  - id: updatePayment
    intent: Update a customer's default payment method
    question: How do I change the default payment method for a customer?
  - id: createPayment
    intent: Define a customer's default payment method
    question: How do I set a default payment method for a customer for the first time?
  - id: deletePayment
    intent: Remove a customer's default payment method
    question: How do I clear the default payment method for a customer?
  phrasing_ops: 4
  slug: dhl-default-payment-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Create, update or get your DIALOGPOST contracts.You need an access token with ROLE_DIS_ACCESS to access this resource.
  name: DHL DIALOGPOST contracts API
  phrasing_intents:
  - id: getContract
    intent: Get a Dialogpost contract
    question: What induction and payment details does a Dialogpost contract hold?
  - id: updateContract
    intent: Update a Dialogpost contract
    question: Can I change the originator or submitter on a Dialogpost contract?
  - id: deleteContract
    intent: Delete a Dialogpost contract
    question: How do I remove a Dialogpost contract I no longer use?
  - id: getContracts
    intent: List Dialogpost contracts
    question: Which Dialogpost contracts exist for my customer?
  - id: createContract
    intent: Create a Dialogpost contract
    question: How do I set up a new Dialogpost contract for franking?
  phrasing_ops: 5
  slug: dhl-dialogpost-contracts-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Collect results and access information logs.You need an access token with ROLE_DIS_ACCESS and ROLE_DIS_MANAGE_DIALOGPOST to access this resource.
  name: DHL DIALOGPOST processing results API
  phrasing_intents:
  - id: getProcessingResultDocuments_2
    intent: Download the result documents of a Dialogpost processing
    question: Where do I get the PDF or JPG files created for my Dialogpost mailing?
  - id: getProcessingResultPostageRemaining
    intent: Check postage remaining for remailed items
    question: How much postage is left for items I remailed?
  - id: getProcessingResultPostage_2
    intent: Get postage results for a Dialogpost processing
    question: What postage did DHL charge for my Dialogpost mailing?
  - id: getProcessingResultMailingItems_1
    intent: List the resulting mailing items of a Dialogpost processing
    question: Which items were created for my Dialogpost mailing?
  - id: getProcessingLog_2
    intent: Read the trace log of a Dialogpost processing
    question: Where can I see the error messages from a Dialogpost processing?
  phrasing_ops: 5
  slug: dhl-dialogpost-processing-results-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Create, update and release processings or track processing states.You need an access token with ROLE_DIS_ACCESS and ROLE_DIS_MANAGE_DIALOGPOST to access this resource.
  name: DHL DIALOGPOST processings API
  phrasing_intents:
  - id: getProcessings_1
    intent: List Dialogpost processings
    question: Which Dialogpost processings have I created?
  - id: createProcessing_2
    intent: Create a Dialogpost processing draft
    question: How do I start a new Dialogpost processing?
  - id: releaseProcessing_2
    intent: Release a Dialogpost processing
    question: How do I release a Dialogpost processing draft?
  - id: createMailingItems_1
    intent: Replace mailing items in a Dialogpost processing
    question: How do I add or replace the mailing items in a Dialogpost processing?
  - id: deleteMailingItems
    intent: Delete mailing items from a Dialogpost processing
    question: How do I remove the mailing items from a Dialogpost processing?
  - id: getMailing_2
    intent: Get mailing information for a Dialogpost processing
    question: What mailing information has been set on my Dialogpost processing?
  - id: createOrUpdateMailing_2
    intent: Set mailing details for a Dialogpost processing
    question: How do I set the induction date and production definition for a Dialogpost processing?
  - id: getProcessing_2
    intent: Get a Dialogpost processing
    question: What is the current state of my Dialogpost processing?
  phrasing_ops: 9
  slug: dhl-dialogpost-processings-api
- baseURL: https://api.dhl.com/dgff/document-management
  baseurl_source: declared
  description: The Document API from DHL — 1 operation(s) for document.
  name: DHL Document API
  phrasing_intents:
  - id: Document_GET
    intent: Download an electronic document
    question: How do I download an electronic document by its ID?
  phrasing_ops: 1
  slug: dhl-document-api
- baseURL: https://api.dhl.com/dgff/document-management
  baseurl_source: declared
  description: The DocumentList API from DHL — 1 operation(s) for documentlist.
  name: DHL Document List API
  phrasing_intents:
  - id: DocumentList_GET
    intent: List documents attached to a business object
    question: Which documents are attached to a given shipment or invoice?
  phrasing_ops: 1
  slug: dhl-documentlist-api
- baseURL: https://apigateway.bluedart.com/in/transportation/masterdownload/v1
  baseurl_source: declared
  description: The Download Pin-Code Master API from DHL — 1 operation(s) for download pin-code master.
  name: DHL Download Pin-Code Master API
  phrasing_intents:
  - id: postDownloadPinCodeMaster
    intent: Download the pin code master
    question: How do I get the latest pin code master for India?
  phrasing_ops: 1
  slug: dhl-download-pin-code-master-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Dtc API from DHL — 1 operation(s) for dtc.
  name: DHL Dtc API
  phrasing_intents:
  - id: getShippingQuote
    intent: Get a shipping quote for a DTC package
    question: How much will it cost to ship an ecommerce package to a US address?
  phrasing_ops: 1
  slug: dhl-dtc-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The early-shipment-screening API from DHL — 1 operation(s) for early-shipment-screening.
  name: DHL Early Shipment Screening API
  phrasing_intents:
  - id: exp-api-earlyshipmentscreening
    intent: Screen a breakbulk baby shipment for denied parties
    question: Can I screen a breakbulk baby shipment for sanctions and embargoes before shipping?
  phrasing_ops: 1
  slug: dhl-early-shipment-screening-api
- baseURL: https://apigateway.bluedart.com/in/transportation/waybill/v1
  baseurl_source: declared
  description: The Generate Waybill API from DHL — 1 operation(s) for generate waybill.
  name: DHL Generate Waybill API
  phrasing_intents:
  - id: postGenerateWayBill
    intent: Generate a shipping waybill
    question: How do I generate a waybill for a parcel to ship?
  phrasing_ops: 1
  slug: dhl-generate-waybill-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Get Access Token API from DHL — 1 operation(s) for get access token.
  name: DHL Get Access Token API
  phrasing_intents:
  - id: getCccV1AuthAccesstoken
    intent: Get an OAuth access token for eConnect
    question: How do I get an OAuth access token for the eConnect API?
  phrasing_ops: 1
  slug: dhl-get-access-token-api
- baseURL: https://apigateway.bluedart.com/in/transportation/allproduct/v1
  baseurl_source: declared
  description: The Get All Products And Sub-Products API from DHL — 1 operation(s) for get all products and sub-products.
  name: DHL Get All Products And Sub-Products API
  phrasing_intents:
  - id: postGetAllProductsAndSubProducts
    intent: Get all products and sub-products
    question: What product and sub-product options are available for shipping?
  phrasing_ops: 1
  slug: dhl-get-all-products-and-sub-products-api
- baseURL: https://apigateway.bluedart.com/in/transportation/transit/v1
  baseurl_source: declared
  description: The Get Domestic Transit-Time For Pin-Code and Product API from DHL — 1 operation(s) for get domestic transit-time for pin-code and product.
  name: DHL Get Domestic Transit-Time For Pin-Code and Product API
  phrasing_intents:
  - id: postGetDomesticTransitTimeForPinCodeandProduct
    intent: Get domestic transit time for a pin code
    question: How many days will a shipment take from a pickup pin code to a destination pin code?
  phrasing_ops: 1
  slug: dhl-get-domestic-transit-time-for-pin-code-and-product-api
- baseURL: https://apigateway.bluedart.com/in/transportation/finder/v1
  baseurl_source: declared
  description: The Get Services for Pincode And Product API from DHL — 1 operation(s) for get services for pincode and product.
  name: DHL Get Services for Pincode And Product API
  phrasing_intents:
  - id: postGetServicesforPincodeAndProduct
    intent: Check service availability for a pincode and product
    question: Which DHL services are available for a pincode and product code?
  phrasing_ops: 1
  slug: dhl-get-services-for-pincode-and-product-api
- baseURL: https://apigateway.bluedart.com/in/transportation/finder/v1
  baseurl_source: declared
  description: The Get Services for Pincode API from DHL — 1 operation(s) for get services for pincode.
  name: DHL Get Services for Pincode API
  phrasing_intents:
  - id: postGetServicesforPincode
    intent: Get Blue Dart services for a pin code
    question: Which Blue Dart services are available for a given pin code?
  phrasing_ops: 1
  slug: dhl-get-services-for-pincode-api
- baseURL: https://apigateway.bluedart.com/in/transportation/finder/v1
  baseurl_source: declared
  description: The Get Services for Product API from DHL — 1 operation(s) for get services for product.
  name: DHL Get Services for Product API
  phrasing_intents:
  - id: postGetServicesforProduct
    intent: Check service availability for a product
    question: Which DHL services are available for a product code in a given pincode?
  phrasing_ops: 1
  slug: dhl-get-services-for-product-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The Health API from DHL — 1 operation(s) for health.
  name: DHL Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check that the service is up
    question: Is the DHL Data Factory service up right now?
  phrasing_ops: 1
  slug: dhl-health-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The identifier API from DHL — 1 operation(s) for identifier.
  name: DHL Identifier API
  phrasing_intents:
  - id: exp-api-identifiers
    intent: Allocate identifiers for breakbulk shipments
    question: How do I get a batch of identifiers for my breakbulk shipments?
  phrasing_ops: 1
  slug: dhl-identifier-api
- baseURL: https://apigateway.bluedart.com/in/transportation/waybill/v1
  baseurl_source: declared
  description: The Import data API from DHL — 1 operation(s) for import data.
  name: DHL Import data API
  phrasing_intents:
  - id: postImportData
    intent: Generate waybills in bulk
    question: How do I generate several waybills from an import file?
  phrasing_ops: 1
  slug: dhl-import-data-api
- baseURL: https://dsc.api.dhl.com/wms/ (PROD)
  baseurl_source: declared
  description: Also known as Advance Shipping Notification (ASN), Purchase Order, Goods Receipt Notification or Shipment / Delivery advice. The Inbound Logistics Order notifies the warehouse that a stock replenishme
  name: DHL Inbound Logistics Order API
  phrasing_intents:
  - id: getAsnList
    intent: List inbound shipment lists
    question: What shipment lists have arrived at a facility for a customer?
  - id: getAsnReceipt
    intent: Get one inbound shipment receipt
    question: How do I look up a single inbound shipment receipt by its number?
  - id: postAsnReceipt
    intent: Create an inbound shipment receipt
    question: How do I record a new inbound shipment receipt in the WMS?
  - id: putAsnReceipt
    intent: Update an inbound shipment receipt
    question: How do I correct the lines on an inbound shipment receipt?
  - id: deleteAsnReceipt
    intent: Delete an inbound shipment receipt
    question: How do I cancel an inbound shipment receipt?
  phrasing_ops: 5
  slug: dhl-inbound-logistics-order-api
- baseURL: https://dsc.api.dhl.com/wms/ (PROD)
  baseurl_source: declared
  description: The Inventory Management API provides the customer with the current inventory levels, inventory details and its status to enable inventory reconciliation. Please note that this API relates to single i
  name: DHL Inventory Management API
  phrasing_intents:
  - id: getInventoryDetail
    intent: Get detailed inventory status for an item
    question: How many units of a specific item are in stock at a facility?
  - id: getInventorySummary
    intent: Summarize inventory by item
    question: What is the total quantity of an item across all facilities?
  - id: putInventoryBatchRelease
    intent: Release inventory from one status to another
    question: How do I move inventory from one status to another?
  phrasing_ops: 3
  slug: dhl-inventory-management-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The invoice API from DHL — 1 operation(s) for invoice.
  name: DHL Invoice API
  phrasing_intents:
  - id: exp-api-shipments-invoice-data
    intent: Upload commercial invoice data without a shipment number
    question: Can I send a commercial invoice to DHL before I have the shipment tracking number?
  phrasing_ops: 1
  slug: dhl-invoice-api
- baseURL: https://dsc.api.dhl.com/wms/ (PROD)
  baseurl_source: declared
  description: Also known as an Inventory Master. The Item Master sends product information from the customer to the warehouse to enable the warehouse to receive deliveries of the product.
  name: DHL Item Master API
  phrasing_intents:
  - id: getItem
    intent: Get an item's details from the WMS
    question: What are the details of an item in the warehouse management system?
  - id: postItem
    intent: Create an item
    question: How do I add a new item to the warehouse system?
  - id: putItem
    intent: Update an existing item
    question: How do I change an item's footprint or hazardous material details?
  phrasing_ops: 3
  slug: dhl-item-master-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Items API from DHL — 2 operation(s) for items.
  name: DHL Items API
  phrasing_intents:
  - id: getItemById
    intent: Get a shipping item
    question: What details are stored for a single shipping item?
  - id: updateItemInOrder
    intent: Update a shipping item
    question: Can I change the recipient address on an item in an open order?
  - id: deleteItem
    intent: Delete a shipping item
    question: Can I remove an item from an open order?
  - id: getItemLabel
    intent: Get a shipping item's label
    question: Can I download the label for a shipping item?
  phrasing_ops: 4
  slug: dhl-items-api
- baseURL: https://api-eu.dhl.com/parcel/de/shipping/of/v1/public
  baseurl_source: declared
  description: The Label Access API from DHL — 6 operation(s) for label access.
  name: DHL Label Access API
  phrasing_intents:
  - id: getLabelsByPakId
    intent: Get a label PDF or wallet file by PAKID
    question: Can I download the shipping label for a PAKID as a PDF?
  - id: getLabelsByShipmentNumber
    intent: Get a label PDF or wallet file by shipment number
    question: Can I fetch the label for a shipment by its number?
  - id: getLabelsByPakIdQrCode
    intent: Get the MOSEL QR code for mobile printing by PAKID
    question: How do I print a shipping label on my phone using the MOSEL QR code?
  - id: getLabelsByShipmentNumberQrCode
    intent: Get the MOSEL QR code for mobile printing by shipment number
    question: Can I get a mobile printing QR code for a shipment by its number?
  - id: getLabelsByPakIdByLabelFormat
    intent: Get a shopping cart label by Pak ID
    question: Can I get the label for a shopping cart using its Pak ID?
  - id: getLabelsByShipmentNumberByLabelFormat
    intent: Get a shipment label in a chosen format
    question: How do I get the label for a shipment number in a specific format like PDF?
  phrasing_ops: 6
  slug: dhl-label-access-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Label API from DHL — 2 operation(s) for label.
  name: DHL Label API
  phrasing_intents:
  - id: createLabel
    intent: Create a domestic or international shipping label
    question: How do I generate a new shipping label for a domestic US package?
  - id: getExistingLabel
    intent: Retrieve an existing shipping label
    question: How do I reprint a label that was generated recently?
  - id: voidLabel
    intent: Void an existing label
    question: How do I void a label I shipped by mistake?
  phrasing_ops: 3
  slug: dhl-label-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Label Reprint API from DHL — 1 operation(s) for label reprint.
  name: DHL Label Reprint API
  phrasing_intents:
  - id: getCccLabelReprint
    intent: Reprint a CCC label
    question: Can I reprint a label for a piece I already shipped?
  phrasing_ops: 1
  slug: dhl-label-reprint-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The Labels API from DHL — 4 operation(s) for labels.
  name: DHL Labels API
  phrasing_intents:
  - id: getLabel
    intent: Get a label's data
    question: Can I fetch the data for one label by its ID?
  - id: reprintLabel
    intent: Reprint a label by tracking number
    question: How do I reprint a label when I only have the tracking number?
  - id: findLabels
    intent: Find labels by tracking number or order reference
    question: Which labels match a tracking number?
  - id: createLabel
    intent: Create a shipping label (deprecated)
    question: Is the old create-label endpoint still supported for new development?
  - id: getLabels
    intent: Get several labels at once
    question: Can I fetch multiple labels in one request?
  phrasing_ops: 5
  slug: dhl-labels-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The Labels API V1 API from DHL — 2 operation(s) for labels api v1.
  name: DHL Labels API V1 API
  phrasing_intents:
  - id: getReprintlabelsV1Labels
    intent: Regenerate a shipment label
    question: Can I reprint a shipment label in a different format?
  - id: getReprintlabelsV1ServicepointDropoffUk
    intent: Regenerate a UK service point drop-off label
    question: Can I reprint the barcode for a UK service point drop-off?
  phrasing_ops: 2
  slug: dhl-labels-api-v1-api
- baseURL: https://api.epost.docuguide.com
  baseurl_source: declared
  description: 'Einliefern von Sendungen und Status-Abfragen. Authentifizierung erfolgt über Bearer-Token im Http-Header (Authorization: Bearer #token#)'
  name: DHL Letter API
  phrasing_intents:
  - id: Letter_Get
    intent: Check one letter's status by ID
    question: How do I check the status of a single letter by its ID?
  - id: Letter_GetTestResult
    intent: Get a test letter's PDF result
    question: Can I download the test result PDF for a test letter?
  - id: Letter_GetAll
    intent: Check all letters in a batch
    question: What is the status of every letter in a batch?
  - id: Letter_GetAll2
    intent: Check letters by custom ID
    question: Can I look up letters by a custom identifier?
  - id: Letter_GetAll3
    intent: Check letters within a date range
    question: Which letters were processed between two dates?
  - id: Letter_GetOpenLetters
    intent: List open live letters
    question: Which letters are still open and live?
  - id: Letter_GetRegisteredLetters
    intent: List registered letters over a date range
    question: Can I get the status of registered letters over a period?
  - id: Letter_GetPremiumAdressLetters
    intent: List PremiumAdress feedback over a date range
    question: Can I get the PremiumAdress feedback for a date range?
  phrasing_ops: 12
  slug: dhl-letter-api
- baseURL: https://api.epost.docuguide.com
  baseurl_source: declared
  description: Anfordern eines JWT (JSON Web Token) für Zugriff auf den Letter-Controller.
  name: DHL Login API
  phrasing_intents:
  - id: Login_Post
    intent: Request a JWT for e-post business access
    question: How do I get a JSON Web Token to access the e-post business API?
  - id: Login_Post2
    intent: Request an SMS code for password activation
    question: How do I get a one-time SMS code to activate a password?
  - id: Login_Post3
    intent: Set a customer password
    question: How do I set a new password for a customer?
  - id: Login_GetHealthCheck
    intent: Check the e-post business API status
    question: Is the e-post business API up and running?
  phrasing_ops: 4
  slug: dhl-login-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Manifest API from DHL — 2 operation(s) for manifest.
  name: DHL Manifest API
  phrasing_intents:
  - id: createManifest
    intent: Create a shipping manifest
    question: How do I create a manifest for specific packages?
  - id: getManifest
    intent: Download or retrieve a manifest
    question: How do I download a manifest I already submitted?
  phrasing_ops: 2
  slug: dhl-manifest-api
- baseURL: https://api-eu.dhl.com/parcel/de/shipping/v2
  baseurl_source: declared
  description: Manifest shipments and retrieve daily manifest lists
  name: DHL Manifests API
  phrasing_intents:
  - id: getManifests
    intent: Download a daily shipping manifest
    question: Can I download the shipping manifest for a past day?
  - id: manifestsPost
    intent: Mark shipments ready for shipping
    question: How do I force shipments to close out early for the manifest?
  phrasing_ops: 2
  slug: dhl-manifests-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The Names API from DHL — 2 operation(s) for names.
  name: DHL Names API
  phrasing_intents:
  - id: getPersons
    intent: Search German first names
    question: Which German first names start with a given part?
  - id: getLastNames
    intent: Search German last names
    question: Which German surnames start with a given part?
  phrasing_ops: 2
  slug: dhl-names-api
- baseURL: https://api-uat.dhl.com
  baseurl_source: declared
  description: The OAuth API from DHL — 1 operation(s) for oauth.
  name: DHL OAuth API
  phrasing_intents:
  - id: postDscMyscttOauthToken
    intent: Get an authentication token
    question: How do I get an access token for the DHL Track & Trace API?
  phrasing_ops: 1
  slug: dhl-oauth-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Manage order information (order records) which were sent to the Deutsche Post Auftragsmanagement.You need an access token with ROLE_DIS_ACCESS to access this resource.
  name: DHL order records API
  phrasing_intents:
  - id: getOrderRecords
    intent: List dispatch preparation order records
    question: Which dispatch preparation orders have been recorded for a customer?
  - id: updateOrder
    intent: Update a dispatch preparation order
    question: How do I update an order in dispatch preparation?
  - id: cancelOrder
    intent: Cancel an order in Auftragsmanagement
    question: How do I cancel an order I prepared for dispatch?
  phrasing_ops: 3
  slug: dhl-order-records-api
- baseURL: https://dsc.api.dhl.com/wms/ (PROD)
  baseurl_source: declared
  description: The Outbound Logistics Order is used as a request from the customer to the warehouse to pick/pack and dispatch goods. Also known as a Sales Order, Pick Ticket or Stock Transfer Order.
  name: DHL Outbound Logistics Order API
  phrasing_intents:
  - id: getOrderList
    intent: List orders for a customer at a facility
    question: Which orders does a customer have in a given facility?
  - id: getOrder
    intent: Get one order's details
    question: What are the details of a specific order?
  - id: postOrder
    intent: Create a new order
    question: How do I create a new order in the warehouse management system?
  - id: putOrder
    intent: Update an existing order
    question: Can I change the carrier or delivery date of an order that already exists?
  - id: deleteOrder
    intent: Cancel an order
    question: Can I cancel an order that was already placed?
  phrasing_ops: 5
  slug: dhl-outbound-logistics-order-api
- baseURL: https://dsc.api.dhl.com/wms/ (PROD)
  baseurl_source: declared
  description: The Outbound PUSH APIs API from DHL — 6 operation(s) for outbound push apis.
  name: DHL Outbound PUSH APIs API
  phrasing_intents:
  - id: postAsnConfirmation
    intent: Confirm an inbound shipment receipt
    question: How does a warehouse confirm an inbound shipment to a customer?
  - id: postAsnConfirmationReturn
    intent: Confirm a return shipment receipt
    question: How do I confirm a return shipment was received?
  - id: postInventoryAdjustment
    intent: Adjust inventory levels in a warehouse
    question: How do I record an inventory adjustment in a facility?
  - id: postOrderStatuschange
    intent: Report an order status change
    question: How do I tell a customer an order's status changed?
  - id: postOrderConfirmation
    intent: Confirm an order was shipped
    question: How does a warehouse confirm an order to a customer?
  - id: postInventorySnapshot
    intent: Send an inventory snapshot
    question: How do I send a warehouse inventory snapshot to a customer?
  phrasing_ops: 6
  slug: dhl-outbound-push-apis-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: The Permalink API from DHL — 2 operation(s) for permalink.
  name: DHL Permalink API
  phrasing_intents:
  - id: create_1
    intent: Save a targeting selection as a permalink
    question: How do I save a postal targeting selection so I can reuse it later?
  - id: get_1
    intent: Look up a saved permalink
    question: How do I retrieve a targeting selection I saved as a permalink?
  phrasing_ops: 2
  slug: dhl-permalink-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The Pickup API V1 API from DHL — 2 operation(s) for pickup api v1.
  name: DHL Pickup API V1 API
  phrasing_intents:
  - id: postPickupV1Pickup
    intent: Request a pickup
    question: How do I schedule a courier to collect my parcels?
  - id: getPickupV1Pickup
    intent: Look up a single pickup
    question: How do I find a pickup by its pickup identifier?
  - id: getPickupV1Pickups
    intent: List pickups over a date range
    question: Which pickups were scheduled between two dates?
  phrasing_ops: 3
  slug: dhl-pickup-api-v1-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The Pickup Availability API from DHL — 1 operation(s) for pickup availability.
  name: DHL Pickup Availability API
  phrasing_intents:
  - id: getAvailability
    intent: Check parcel pickup availability by postal code
    question: Is a parcel pickup available at my postal code?
  phrasing_ops: 1
  slug: dhl-pickup-availability-api
- baseURL: https://apigateway.bluedart.com/in/transportation/pickup/v1
  baseurl_source: declared
  description: The Pickup Registration API from DHL — 1 operation(s) for pickup registration.
  name: DHL Pickup Registration API
  phrasing_intents:
  - id: postRegisterPickup
    intent: Register a pickup
    question: How do I register a pickup for a customer?
  phrasing_ops: 1
  slug: dhl-pickup-registration-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The Pickup Requests API from DHL — 2 operation(s) for pickup requests.
  name: DHL Pickup Requests API
  phrasing_intents:
  - id: find
    intent: List pickup requests
    question: Which parcels have I requested to be picked up?
  - id: create
    intent: Request a pickup
    question: How do I request a DHL pickup for my parcels?
  - id: getById
    intent: Get a pickup request
    question: What are the details of one pickup request?
  phrasing_ops: 3
  slug: dhl-pickup-requests-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Placeholder, See WADL And Testsuite API from DHL — 1 operation(s) for placeholder, see wadl and testsuite.
  name: DHL Placeholder, See WADL And Testsuite API
  phrasing_intents:
  - id: getPlaceholder, see WADL and Testsuite
    intent: Get the placeholder WADL and testsuite
    question: Where is the WADL and testsuite for the placeholder operation?
  phrasing_ops: 1
  slug: dhl-placeholder-see-wadl-and-testsuite-api
- baseURL: https://api.epost.docuguide.com
  baseurl_source: declared
  description: Ausschließlicher Dokumentationsbereich für anwendbare PlugIns, ohne jegliche Funktion. Die im Letter-Model (PlugInList) angegeben dynamischen Plugins sind je PlugIn mit ihrer PlugInList-Signatur als M
  name: DHL Plug In API
  phrasing_intents:
  - id: PlugIn_PlugInExample
    intent: Get the Automover plugin documentation
    question: What does the Automover plugin return for a letter?
  - id: PlugIn_PlugInExample2
    intent: Get the UploadManagement plugin documentation
    question: What does the UploadManagement plugin return for a letter?
  - id: PlugIn_PlugInExample5
    intent: Get the PremiumAdress plugin documentation
    question: What does the PremiumAdress plugin return for a letter?
  phrasing_ops: 3
  slug: dhl-plugin-api
- baseURL: https://api-uat.dhl.com
  baseurl_source: declared
  description: The POD & Documents API from DHL — 3 operation(s) for pod & documents.
  name: DHL POD & Documents API
  phrasing_intents:
  - id: getOrdersMergeUsingGET
    intent: Search Document and POD documents
    question: How do I find documents and PODs for an order?
  - id: getResourceContentUsingGET
    intent: Download an order's other documents
    question: How do I download documents attached to an order?
  - id: getDocumentUsingGET
    intent: Download a POD document
    question: How do I download a POD document by its ID?
  phrasing_ops: 3
  slug: dhl-pod-documents-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The Post Office Boxes API from DHL — 2 operation(s) for post office boxes.
  name: DHL Post Office Boxes API
  phrasing_intents:
  - id: getPostOfficeBoxes
    intent: Find post office boxes for a postal code or city
    question: Which post office boxes are available for a given postal code?
  - id: logSelectedPostOfficeBox
    intent: Log a selected post office box
    question: How do I record that a customer picked a post office box?
  phrasing_ops: 2
  slug: dhl-post-office-boxes-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Collect results and access information logs.You need an access token with ROLE_DIS_ACCESS and ROLE_DIS_MANAGE_POSTAKTUELL to access this resource.
  name: DHL POSTAKTUELL processing results API
  phrasing_intents:
  - id: getProcessingResultDocuments_1
    intent: Get the result documents of a mailing
    question: What documents did MAILING prepare for my mailing?
  - id: getProcessingResultPostage_1
    intent: Get postage result information for a mailing processing
    question: What postage did the POSTAKTUELL preparation calculate for my mailing?
  - id: getProcessingResultBundles
    intent: Get bundle (Gebinde) result information
    question: Which bundles did the POSTAKTUELL preparation produce for my mailing?
  - id: getProcessingLog_1
    intent: Read the processing trace log
    question: What errors or info messages were logged during a mailing preparation?
  phrasing_ops: 4
  slug: dhl-postaktuell-processing-results-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Create, update and release processings. Track processing states and collect results.You need an access token with ROLE_DIS_ACCESS and ROLE_DIS_MANAGE_POSTAKTUELL to access this resource.
  name: DHL POSTAKTUELL processings API
  phrasing_intents:
  - id: getProcessing_1
    intent: Get a PostAktuell processing
    question: Has my PostAktuell processing been completed yet?
  - id: updateProcessing_1
    intent: Update a PostAktuell processing draft
    question: Can I change the description of a mailing preparation draft?
  - id: deleteProcessing_1
    intent: Delete a PostAktuell processing draft
    question: Can I delete a mailing preparation draft I no longer need?
  - id: createProcessing_1
    intent: Create a PostAktuell processing draft
    question: How do I start a new mailing preparation as a draft?
  - id: releaseProcessing_1
    intent: Release a PostAktuell processing
    question: How do I release a mailing preparation draft so it starts preparing addresses?
  - id: getMailing_1
    intent: Get mailing information for a processing
    question: What mailing parameters does a PostAktuell processing have?
  - id: createOrUpdateMailing_1
    intent: Add mailing information to a processing
    question: How do I set the induction date and production definition on a mailing preparation?
  phrasing_ops: 7
  slug: dhl-postaktuell-processings-api
- baseURL: https://api-eu.dhl.com/parcel/de/account/postnumber/v1
  baseurl_source: declared
  description: Verify valid address data due to given postnumber and customer name
  name: DHL Postnumbers API
  phrasing_intents:
  - id: findPostnumber
    intent: Verify a postnumber matches a name
    question: How do I check if a postnumber belongs to a specific person?
  phrasing_ops: 1
  slug: dhl-postnumbers-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Collect results and access information logs.You need an access token with ROLE_DIS_ACCESS and ROLE_DIS_MANAGE_POSTWURFSPEZIAL to access this resource.
  name: DHL POSTWURFSPEZIAL processing results API
  phrasing_intents:
  - id: getProcessingResultDocuments
    intent: Download POSTWURFSPEZIAL processing result documents
    question: How do I get the final pdf or jpg documents a POSTWURFSPEZIAL mail run produced?
  - id: getProcessingResultPostage
    intent: Get POSTWURFSPEZIAL postage results
    question: What was the postage cost and rates for a POSTWURFSPEZIAL run?
  - id: getProcessingResultMailingItems
    intent: List POSTWURFSPEZIAL result mailing items
    question: Which individual items were created from my POSTWURFSPEZIAL mailing setup?
  - id: getProcessingLog
    intent: Read the trace log of a POSTWURFSPEZIAL processing
    question: Did my POSTWURFSPEZIAL processing fail, and where do I see the error messages?
  phrasing_ops: 4
  slug: dhl-postwurfspezial-processing-results-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Create, update and release processings. Track processing states and collect results.You need an access token with ROLE_DIS_ACCESS and ROLE_DIS_MANAGE_POSTWURFSPEZIAL to access this resource.
  name: DHL POSTWURFSPEZIAL processings API
  phrasing_intents:
  - id: getProcessing
    intent: Get a Postwurfspezial processing
    question: Is a particular Postwurfspezial processing draft or completed?
  - id: updateProcessing
    intent: Edit a Postwurfspezial processing draft
    question: How do I change the description of a Postwurfspezial processing draft?
  - id: deleteProcessing
    intent: Delete a Postwurfspezial processing draft
    question: Can I delete a Postwurfspezial processing draft before releasing it?
  - id: getProcessings
    intent: List Postwurfspezial processings
    question: Which Postwurfspezial processings exist for my customer?
  - id: createProcessing
    intent: Create a Postwurfspezial processing draft
    question: How do I start a new Postwurfspezial mailing preparation?
  - id: releaseProcessing
    intent: Release a Postwurfspezial processing
    question: How do I release a Postwurfspezial processing draft so it starts preparing addresses?
  - id: createMailingItems
    intent: Replace the mailing items of a processing
    question: How do I replace the mailing items on a Postwurfspezial processing?
  - id: getMailing
    intent: Get the mailing information of a processing
    question: What mailing information has been prepared for a Postwurfspezial processing?
  phrasing_ops: 9
  slug: dhl-postwurfspezial-processings-api
- baseURL: https://api.dhl.com/freight/info/pricequote/v1
  baseurl_source: declared
  description: The PriceQuote API from DHL — 1 operation(s) for pricequote.
  name: DHL Price Quote API
  phrasing_intents:
  - id: postPricequoteQuoteforprice
    intent: Get a freight quote for a shipment
    question: How do I get a freight price quote for a shipment?
  phrasing_ops: 1
  slug: dhl-pricequote-api
- baseURL: https://api.dhl.com/freight/shipping/labels/v1
  baseurl_source: declared
  description: The print API from DHL — 3 operation(s) for print.
  name: DHL Print API
  phrasing_intents:
  - id: printPrintdocumentsbyid
    intent: Print documents for shipment IDs
    question: Can I print the documents for several shipments at once by their IDs?
  - id: printPrintdocuments
    intent: Print documents for one shipment
    question: How do I print the documents for a single shipment?
  - id: printPrintmultipledocuments
    intent: Print a batch of shipment documents in one call
    question: Can I send a whole batch of shipment objects in a single request to get their documents printed?
  phrasing_ops: 3
  slug: dhl-print-api
- baseURL: https://api-uat.dhl.com
  baseurl_source: declared
  description: The Private Order Detail API from DHL — 1 operation(s) for private order detail.
  name: DHL Private Order Detail API
  phrasing_intents:
  - id: orderDetail
    intent: Get private order details
    question: Can I pull private order details for a shipment?
  phrasing_ops: 1
  slug: dhl-private-order-detail-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The Product capabilities API V1 API from DHL — 1 operation(s) for product capabilities api v1.
  name: DHL Product capabilities API V1 API
  phrasing_intents:
  - id: productcapabilities_getproducts
    intent: List shipping products available for a shipment
    question: Which DHL products and services can I use to ship a parcel from London to Berlin?
  phrasing_ops: 1
  slug: dhl-product-capabilities-api-v1-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Product Finder API from DHL — 1 operation(s) for product finder.
  name: DHL Product Finder API
  phrasing_intents:
  - id: createShippingProduct
    intent: Find shipping products and rates for a package
    question: Which shipping products and rates are available for a package I'm about to ship?
  phrasing_ops: 1
  slug: dhl-product-finder-api
- baseURL: https://api-eu.dhl.com/parcel/de/shipping/of/v1/public
  baseurl_source: declared
  description: The ProductCatalog API from DHL — 2 operation(s) for productcatalog.
  name: DHL Product Catalog API
  phrasing_intents:
  - id: getCatalogByVersionProducts
    intent: List products available in a catalog version
    question: Which products are available in the current product catalog?
  - id: getCatalogByVersionCountries
    intent: List countries in a catalog version
    question: Which countries are available in the current product catalog?
  phrasing_ops: 2
  slug: dhl-productcatalog-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Create, update or get your production definitions. You need an access token with ROLE_DIS_ACCESS to access this resource.
  name: DHL Productiondefinitions API
  phrasing_intents:
  - id: getProductionDefinition
    intent: Get one production definition
    question: What are the dimensions and weight of a specific production definition?
  - id: updateProductionDefinition
    intent: Update a production definition
    question: How do I change the size or weight of a production definition?
  - id: deleteProductionDefinition
    intent: Delete a production definition
    question: How do I remove a production definition I no longer use?
  - id: getProductionDefinitions
    intent: List production definitions
    question: What production definitions exist for my customer?
  - id: createProductionDefinition
    intent: Create a production definition
    question: How do I define a new production definition for a mailing item?
  phrasing_ops: 5
  slug: dhl-productiondefinitions-api
- baseURL: https://api.dhl.com/freight/info/products/services/v1
  baseurl_source: declared
  description: The Products API from DHL — 5 operation(s) for products.
  name: DHL Products API
  phrasing_intents:
  - id: Products
    intent: List shipping products
    question: Which shipping products and rates does DHL offer?
  - id: productsProductsECIFromcountrycodeDETocountrycodeFR
    intent: Get a product's rates between countries
    question: What are the rates for a product from France to Germany?
  - id: productsProductmatches
    intent: Match a shipment to products
    question: Which product matches my shipment's weight and pieces?
  - id: productsChargeableweightCalculationresults
    intent: Calculate chargeable weight
    question: What is the chargeable weight of a shipment?
  - id: productsPackagetypesECITocountrycodeDEFromcountrycodeFR
    intent: List package types for a product
    question: What package types are available for a product?
  phrasing_ops: 5
  slug: dhl-products-api
- baseURL: https://api-eu.dhl.com/parcel/de/shipping/of/v1/public
  baseurl_source: declared
  description: The Purchases API from DHL — 2 operation(s) for purchases.
  name: DHL Purchases API
  phrasing_intents:
  - id: postShoppingCartsPrePaid
    intent: Create a prepaid shopping cart (Germany)
    question: Can I create a pre-paid shopping cart so customers can buy parcels through franking?
  - id: getShoppingCartsByShoppingCartId
    intent: Get a customer's shopping cart
    question: What items are in a customer's shopping cart?
  phrasing_ops: 2
  slug: dhl-purchases-api
- baseURL: https://api-uat.dhl.com
  baseurl_source: declared
  description: The Push API API from DHL — 2 operation(s) for push api.
  name: DHL Push API
  phrasing_intents:
  - id: eventPushNotificaitons
    intent: Receive shipment event push notifications
    question: How do I get push notifications of shipment events for a business partner?
  - id: getPodDocument
    intent: Get proof of delivery documents
    question: Can I pull a proof of delivery document for an order?
  phrasing_ops: 2
  slug: dhl-push-api-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The reference-data API from DHL — 1 operation(s) for reference-data.
  name: DHL Reference Data API
  phrasing_intents:
  - id: exp-api-reference-data
    intent: Get reference data for MyDHL services
    question: What reference data does MyDHL use for shipments and invoice uploads?
  phrasing_ops: 1
  slug: dhl-reference-data-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The ReferenceData API V1 API from DHL — 12 operation(s) for referencedata api v1.
  name: DHL ReferenceData API V1 API
  phrasing_intents:
  - id: get-referencedata-products
    intent: List shipping products
    question: What products can I ship to a given country?
  - id: getReferencedataV1Services
    intent: List shipping services
    question: Which services are available for a particular product?
  - id: getReferencedataV1Productcountryfeature
    intent: Get product country features
    question: What features apply to a product in a given country?
  - id: get-usstates
    intent: List US states
    question: What states are available in the US reference data?
  - id: countries_getcountries
    intent: List countries
    question: What country codes and post code details are available?
  - id: countries_getcountry
    intent: Look up a country
    question: What is the country code for a given country name?
  - id: currencies_getcurrencies
    intent: List currencies
    question: Which currencies are supported for shipping?
  - id: currencies_getcurrency
    intent: Look up a currency
    question: What is the currency code for a given currency name?
  phrasing_ops: 12
  slug: dhl-referencedata-api-v1-api
- baseURL: https://dsc.api.dhl.com/wms/ (PROD)
  baseurl_source: declared
  description: The Return Order deals with customer returns / an order that describes inventory that has been returned to the warehouse from a customer.
  name: DHL Return Order API
  phrasing_intents:
  - id: getAsnReturn
    intent: Get a return shipment's information
    question: What does the warehouse know about a return shipment?
  - id: postAsnReturn
    intent: Create a return shipment
    question: How do I record a returned shipment in the warehouse?
  - id: putAsnReturn
    intent: Update a return shipment
    question: Can I correct the lines on a return shipment?
  - id: deleteAsnReturn
    intent: Delete a return shipment
    question: Can I cancel a return shipment?
  phrasing_ops: 4
  slug: dhl-return-order-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Returns API from DHL — 2 operation(s) for returns.
  name: DHL Returns API
  phrasing_intents:
  - id: postReturnsV4Label
    intent: Create a return label
    question: How do I print a return label for a customer's returned package?
  - id: getReturnsV4LabelByPickup
    intent: Get an existing return label
    question: How do I look up a return label I already created?
  phrasing_ops: 2
  slug: dhl-returns-api
- baseURL: https://xmlpitest-ea.dhl.com/XMLShippingServlet
  baseurl_source: declared
  description: The Routing API from DHL — 1 operation(s) for routing.
  name: DHL Routing API
  phrasing_intents:
  - id: postRouting
    intent: Validate an origin or destination address
    question: Can I check whether a country code is valid for my origin address?
  phrasing_ops: 1
  slug: dhl-routing-api
- baseURL: https://api.dhl.com/dgff/push
  baseurl_source: declared
  description: The Sales Invoice Push API API from DHL — 1 operation(s) for sales invoice push api.
  name: DHL Sales Invoice Push API
  phrasing_intents:
  - id: invoiceSubscription_POST
    intent: Subscribe to sales invoice push notifications
    question: How do I get DHL to push sales invoice data to my callback URL?
  phrasing_ops: 1
  slug: dhl-sales-invoice-push-api-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: This authenticated and customer specific selection endpoints can be used to prepare a selection for further use (store, booking ...). All requests need authentication via JWT.
  name: DHL Selection API
  phrasing_intents:
  - id: list
    intent: List a customer's saved selections
    question: Which saved selections have I stored for a customer?
  - id: create_2
    intent: Save a new selection for a customer
    question: How do I save a new targeting selection for a customer?
  - id: get
    intent: Get a saved selection
    question: What filters and detail level does a saved selection have?
  - id: delete
    intent: Delete a saved selection
    question: How do I delete a selection I no longer need?
  - id: update
    intent: Update a saved selection
    question: Can I change the filters on an existing selection?
  - id: updateName
    intent: Rename a saved selection
    question: How do I rename a selection?
  - id: getPackagingInformation
    intent: Get packaging info for a selection
    question: What packaging do I need for a selection?
  - id: getDispatchInformation_1
    intent: Get dispatch information for a selection
    question: What do I need to dispatch a selection?
  phrasing_ops: 8
  slug: dhl-selection-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Send aggregate API from DHL — 1 operation(s) for send aggregate.
  name: DHL Send aggregate API
  phrasing_intents:
  - id: postEconnectAggregate
    intent: Aggregate shipping labels via eConnect
    question: How do I generate shipping labels from aggregated shipment data for DHL Connect Light?
  phrasing_ops: 1
  slug: dhl-send-aggregate-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Send cCustoms API from DHL — 1 operation(s) for send ccustoms.
  name: DHL Send cCustoms API
  phrasing_intents:
  - id: postCccSendCCustoms
    intent: Send customs data for a parcel
    question: How do I send customs data for a parcel I already created a cPAN for?
  phrasing_ops: 1
  slug: dhl-send-ccustoms-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Send cEvent API from DHL — 1 operation(s) for send cevent.
  name: DHL Send cEvent API
  phrasing_intents:
  - id: postCccSendCevent
    intent: Send a shipment event
    question: Can I send an event for a shipment that already has a cPAN?
  phrasing_ops: 1
  slug: dhl-send-cevent-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Send connectLight API from DHL — 1 operation(s) for send connectlight.
  name: DHL Send connectLight API
  phrasing_intents:
  - id: postEconnectLight
    intent: Send Connect Light data and get labels
    question: How do I send Connect Light shipment data and get labels back?
  phrasing_ops: 1
  slug: dhl-send-connectlight-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Send connectPlus API from DHL — 1 operation(s) for send connectplus.
  name: DHL Send connectPlus API
  phrasing_intents:
  - id: postCccCreateShipmentPlus
    intent: Create a Connect Plus shipment and get labels
    question: How do I create a Connect Plus shipment and get labels back?
  phrasing_ops: 1
  slug: dhl-send-connectplus-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Send cPAN API from DHL — 1 operation(s) for send cpan.
  name: DHL Send cPAN API
  phrasing_intents:
  - id: postCccSendCpan
    intent: Send cPAN shipment data and get labels
    question: How do I send a shipment's cPAN data and get labels back?
  phrasing_ops: 1
  slug: dhl-send-cpan-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The servicepoint API from DHL — 1 operation(s) for servicepoint.
  name: DHL Servicepoint API
  phrasing_intents:
  - id: exp-api-servicepoints
    intent: Find nearby DHL service points
    question: Which DHL service points are closest to my address?
  phrasing_ops: 1
  slug: dhl-servicepoint-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The ServicePoints API from DHL — 3 operation(s) for servicepoints.
  name: DHL Service Points API
  phrasing_intents:
  - id: getServicepointV1FindByAddress
    intent: Find the nearest DHL Service Points to an address
    question: Which DHL Service Points are closest to a customer's address?
  - id: getServicepointV1FindByGeo
    intent: Find DHL service points by coordinates
    question: Which DHL service points are closest to a given latitude and longitude?
  - id: getServicepointV1ServicepointsById
    intent: Get a service point by ID
    question: What are the details of one DHL Service Point location?
  phrasing_ops: 3
  slug: dhl-servicepoints-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Shipment Booking API from DHL — 4 operation(s) for shipment booking.
  name: DHL Shipment Booking API
  phrasing_intents:
  - id: shipmentbooking_POST
    intent: Book a freight shipment
    question: How do I book a container shipment with DHL Global Forwarding?
  - id: shipmentbooking_PATCH
    intent: Update a shipment booking
    question: Can I change the consignee on a shipment booking I made?
  - id: shipmentbookingstatus_GET
    intent: Check a shipment booking's status
    question: Has my shipment booking been accepted yet?
  - id: shipmentbookingcodelist_GET
    intent: Look up shipment booking codes
    question: What does the container mode code list contain for shipment booking?
  phrasing_ops: 4
  slug: dhl-shipment-booking-api
- baseURL: https://api.dhl.com/dgff/transportation
  baseurl_source: declared
  description: The Shipment Label API from DHL — 1 operation(s) for shipment label.
  name: DHL Shipment Label API
  phrasing_intents:
  - id: shipmentlabel_POST
    intent: Create a shipment label
    question: How do I print a label for a DHL Global Forwarding ocean shipment?
  phrasing_ops: 1
  slug: dhl-shipment-label-api
- baseURL: https://api.dhl.com/dgff/transportation/v2
  baseurl_source: declared
  description: The Shipment List API from DHL — 1 operation(s) for shipment list.
  name: DHL Shipment List API
  phrasing_intents:
  - id: ShipmentList_POST
    intent: Look up shipments by reference
    question: How do I find a shipment by its house bill number?
  phrasing_ops: 1
  slug: dhl-shipment-list-api
- baseURL: https://apigateway.bluedart.com/in/transportation/tracking/v1
  baseurl_source: declared
  description: The Shipment Status and Detail API from DHL — 1 operation(s) for shipment status and detail.
  name: DHL Shipment Status and Detail API
  phrasing_intents:
  - id: getShipment
    intent: Get a shipment's status and details
    question: What is the current status of a shipment I scanned?
  phrasing_ops: 1
  slug: dhl-shipment-status-and-detail-api
- baseURL: https://api.dhl.com/dgff/transportation
  baseurl_source: declared
  description: The Shipment Status API from DHL — 1 operation(s) for shipment status.
  name: DHL Shipment Status API
  phrasing_intents:
  - id: ShipmentStatus_GET
    intent: Track a shipment by house bill
    question: Where is my shipment with house bill 12345?
  phrasing_ops: 1
  slug: dhl-shipment-status-api
- baseURL: https://api.dhl.com/dgff/transportation
  baseurl_source: declared
  description: The Shipment Tracking API from DHL — 1 operation(s) for shipment tracking.
  name: DHL Shipment Tracking API
  phrasing_intents:
  - id: ShipmentTracking_GET
    intent: Track a shipment by housebill
    question: How do I get the tracking status of a shipment using its housebill number?
  phrasing_ops: 1
  slug: dhl-shipment-tracking-api
- baseURL: https://api.dhl.com/freight/shipping/orders/v1
  baseurl_source: declared
  description: The ShipmentBooking API from DHL — 1 operation(s) for shipmentbooking.
  name: DHL Shipment Booking API
  phrasing_intents:
  - id: TransportInstructionSendTransportInstructionPost
    intent: Book a freight shipment
    question: How do I book a freight shipment with DHL Road Freight?
  phrasing_ops: 1
  slug: dhl-shipmentbooking-api
- baseURL: https://api-eu.dhl.com/parcel/de/shipping/v2
  baseurl_source: declared
  description: Order and retrieve shipment labels
  name: DHL Shipments and Labels API
  phrasing_intents:
  - id: getLabel
    intent: Download a shipment label as PDF
    question: How do I get the PDF label for a shipment order?
  - id: getOrder
    intent: Get labels and customs documents for shipments
    question: Can I download return labels and customs documents for my shipments?
  - id: createOrders
    intent: Create shipments and return labels
    question: How do I create a new shipment and get its tracking number?
  - id: ordersAccountDelete
    intent: Delete shipments before they are manifested
    question: Can I cancel shipments that haven't been manifested yet?
  phrasing_ops: 4
  slug: dhl-shipments-and-labels-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The Shipping Label API V1 API from DHL — 3 operation(s) for shipping label api v1.
  name: DHL Shipping Label API V1 API
  phrasing_intents:
  - id: postShippingV1Label
    intent: Create a shipment and print a label
    question: How do I create a DHL eCommerce UK shipment and get its label?
  - id: postShippingV1Cancellation
    intent: Cancel a shipment
    question: Can I cancel a shipment that has already been handed over and scanned?
  - id: postShippingV1Amendment
    intent: Amend a shipment and optionally print a new label
    question: How do I change a recipient or address on an existing shipment?
  phrasing_ops: 3
  slug: dhl-shipping-label-api-v1-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The Streetcodes API from DHL — 16 operation(s) for streetcodes.
  name: DHL Streetcodes API
  phrasing_intents:
  - id: getCities
    intent: Find German cities matching a name
    question: Which German cities match the name Berlin?
  - id: getDistricts
    intent: Find German districts matching a name
    question: Which districts in Germany match the name Mitte?
  - id: getPostalCodes
    intent: Find German postal codes matching a number
    question: Which German postal codes start with 10?
  - id: getPostalCodeCities
    intent: Find German postal code and city combinations
    question: What city goes with postal code 10115 in Germany?
  - id: getPostalCodeCityDistricts
    intent: Search postal code and city by district
    question: Is there a way to find the city and district for a postal code in Germany?
  - id: getPostalCodeCityDistrictStreets
    intent: Search address parts for a full German address
    question: Can I get the street name for a postal code and city in Germany?
  - id: getPostalCodeCityStreets
    intent: Look up all streets in a city
    question: Which streets are in a German city for a given postal code?
  - id: getStreets
    intent: Find German streets matching a name
    question: Which streets in Germany match the name Unter den Linden?
  phrasing_ops: 16
  slug: dhl-streetcodes-api
- baseURL: https://api-eu.dhl.com/tracking/push/v1
  baseurl_source: declared
  description: The Subscriber API from DHL — 3 operation(s) for subscriber.
  name: DHL Subscriber API
  phrasing_intents:
  - id: userCreateSubscription
    intent: Subscribe to shipment tracking
    question: How do I get tracking updates pushed to my webhook?
  - id: userGetSubscription
    intent: Get a subscription
    question: What does a specific subscription contain?
  - id: userActivateSubscription
    intent: Activate a tracking subscription
    question: How do I confirm a tracking subscription I created?
  - id: userRemoveSubscription
    intent: Remove a tracking subscription
    question: How do I stop tracking updates for a subscription?
  - id: userGetSubscriptions
    intent: List tracking subscriptions
    question: Which tracking subscriptions have I created?
  phrasing_ops: 5
  slug: dhl-subscriber-api
- baseURL: https://api-eu.dhl.com/post/de/tracking/push/v2
  baseurl_source: declared
  description: The Subscription Creation API from DHL — 3 operation(s) for subscription creation.
  name: DHL Subscription Creation API
  phrasing_intents:
  - id: getCertificate
    intent: Get the push service certificate
    question: Where do I get the certificate chain to validate push notifications?
  - id: requestSubscriptionRegistration
    intent: Create a push subscription
    question: How do I register a callback URL for shipment update push notifications?
  - id: confirmSubscription
    intent: Confirm a push subscription
    question: How do I confirm a push subscription with a signature?
  phrasing_ops: 3
  slug: dhl-subscription-creation-api
- baseURL: https://api-eu.dhl.com/post/de/tracking/push/v2
  baseurl_source: declared
  description: The Subscription Management API from DHL — 2 operation(s) for subscription management.
  name: DHL Subscription Management API
  phrasing_intents:
  - id: getAllPushSubscriptions
    intent: List my push subscriptions
    question: Which push subscriptions have I set up for tracking parcels?
  - id: getPushSubscription
    intent: Get one push subscription
    question: How do I look up a single tracking push subscription by its ID?
  - id: updatePushSubscription
    intent: Change a push subscription's settings
    question: How do I change how many records come in each batch of tracking documents?
  - id: deleteSubscription
    intent: Delete a push subscription
    question: How do I stop tracking parcels by deleting a push subscription?
  phrasing_ops: 4
  slug: dhl-subscription-management-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: This temporary selection can be used to explore the data provided by this API, but not to directly proceed to order a print mailing. For these requests, it is necessary to preserve the set cookies bet
  name: DHL Temporary selection API
  phrasing_intents:
  - id: changeFilters
    intent: Update a selection's filters
    question: How do I change the filters on a targeting selection?
  - id: create
    intent: Create a targeting selection
    question: How do I create a new selection for a print mailing?
  - id: saveSelection
    intent: Save a selection to a permanent ID
    question: How do I save a selection so it doesn't expire?
  - id: uploadFiles
    intent: Upload a shape or KML file to a selection
    question: How do I add postal codes to a selection from a shapefile?
  - id: loadSelection
    intent: Load a permalink selection for editing
    question: How do I load a permalink selection so I can edit it?
  - id: changeProduct
    intent: Change a selection's product
    question: How do I change the product of an existing selection?
  - id: changeDetailLevel
    intent: Change a selection's detail level
    question: Can I change the detail level of a mailing target selection?
  - id: addOrRemoveCodes
    intent: Add or remove area codes from a selection
    question: How do I add postal codes to a selection?
  phrasing_ops: 12
  slug: dhl-temporary-selection-api
- baseURL: https://api-dev.dhl.com/gbs/itgf/human-resources/time-attendance/v1
  baseurl_source: declared
  description: The Time Attendance API from DHL — 1 operation(s) for time attendance.
  name: DHL Time Attendance API
  phrasing_intents:
  - id: postTimeAttendance
    intent: Send a worker's time and attendance records
    question: How do I send a worker's planned hours and absences into the time attendance pipeline?
  phrasing_ops: 1
  slug: dhl-time-attendance-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The Time windows API from DHL — 1 operation(s) for time windows.
  name: DHL Time windows API
  phrasing_intents:
  - id: retrieveTimeWindows
    intent: Get delivery and collection time windows
    question: When are my parcels available for delivery or collection?
  phrasing_ops: 1
  slug: dhl-time-windows-api
- baseURL: https://api.dhl.com/dgff/push
  baseurl_source: declared
  description: The Timestamp Push API v1 API from DHL — 1 operation(s) for timestamp push api v1.
  name: DHL Timestamp Push API v1 API
  phrasing_intents:
  - id: timestampNotificationSubscription_POST
    intent: Subscribe to shipment timestamp notifications
    question: How do I get shipment timestamp updates pushed to my server?
  phrasing_ops: 1
  slug: dhl-timestamp-push-api-v1-api
- baseURL: https://api.dhl.com/dgff/push
  baseurl_source: declared
  description: The Timestamp Push API v2 API from DHL — 3 operation(s) for timestamp push api v2.
  name: DHL Timestamp Push API v2 API
  phrasing_intents:
  - id: timestampNotificationSubscriptionv2_POST
    intent: Subscribe to timestamp push notifications
    question: How do I get push notifications when a shipment's timestamp changes?
  - id: timestampNotificationSubscriptionv2_PATCH
    intent: Enable or disable timestamp pushes
    question: Can I pause timestamp push notifications without deleting the subscription?
  - id: timestampNotificationSubscriptionv2_PUT
    intent: Update a timestamp subscription's filters
    question: Can I change which shipments a timestamp subscription covers?
  - id: timestampNotificationSubscriptionv2_GET
    intent: Get a timestamp subscription
    question: What filters does my timestamp subscription use?
  - id: timestampNotificationSubscriptionsv2_GET
    intent: List timestamp subscriptions
    question: Which timestamp subscriptions exist under my account?
  phrasing_ops: 5
  slug: dhl-timestamp-push-api-v2-api
- baseURL: https://api.dhl.com/freight/info/time-table/v1
  baseurl_source: declared
  description: Retrieve available DHL Freight products and delivery dates
  name: DHL TIMETABLE API
  phrasing_intents:
  - id: gettimetable
    intent: Get freight transit times for a product
    question: How long does a DHL freight shipment take for a given product code?
  phrasing_ops: 1
  slug: dhl-timetable-api
- baseURL: https://api-uat.dhl.com
  baseurl_source: declared
  description: The Track and Trace - All Orders Types API from DHL — 2 operation(s) for track and trace - all orders types.
  name: DHL Track and Trace - All Orders Types API
  phrasing_intents:
  - id: getOrderUsingGET
    intent: Track an order by tracking number
    question: How do I track a shipment by its tracking number?
  - id: getOrderDetailPublicUsingGET
    intent: Get public details of an order
    question: Can I get public details of an order by its order ID?
  phrasing_ops: 2
  slug: dhl-track-and-trace-all-orders-types-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The Track and Trace API from DHL — 1 operation(s) for track and trace.
  name: DHL Track and Trace API
  phrasing_intents:
  - id: getTrackAndTrace
    intent: Track a parcel
    question: Where is my parcel right now?
  phrasing_ops: 1
  slug: dhl-track-and-trace-api
- baseURL: https://api-uat.dhl.com/parceluk
  baseurl_source: declared
  description: The Tracking API V1 API from DHL — 3 operation(s) for tracking api v1.
  name: DHL Tracking API V1 API
  phrasing_intents:
  - id: get-shipments-trackingnumber-trackingnumber
    intent: Track a shipment
    question: How do I track a parcel by its tracking number?
  - id: get-shipments-piece
    intent: Track a parcel piece inside a shipment
    question: How do I track a specific piece of a shipment when I have both the tracking number and piece number?
  - id: getImage
    intent: Get a signature or photo from tracking
    question: How do I download a signature scan from a tracked shipment?
  phrasing_ops: 3
  slug: dhl-tracking-api-v1-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Trackings API from DHL — 5 operation(s) for trackings.
  name: DHL Trackings API
  phrasing_intents:
  - id: getTrackingsBasic
    intent: Track a single parcel by barcode (v1)
    question: How do I see the tracking history of one parcel using its barcode?
  - id: getTrackingsExtended
    intent: Track a single parcel by barcode (v3)
    question: Can I get more detailed parcel tracking events in a different language?
  - id: getBagAndEvents
    intent: Track a bag by customer bag ID
    question: How do I track a bag I packed and labeled with my own bag ID?
  - id: getTrackingForAwb
    intent: Track all parcels in a shipment by AWB (v1)
    question: How do I see every item inside a shipment using its AWB?
  - id: getTrackingForAirwayBill
    intent: Track all parcels in a shipment by AWB (v3)
    question: Can I get detailed parcel tracking for every item in a shipment?
  phrasing_ops: 5
  slug: dhl-trackings-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: Also known as Consignment Order. This is a request from a customer to ship goods from one place to another
  name: DHL Transportation Order API
  phrasing_intents:
  - id: createOrder
    intent: Create a new order
    question: How do I create a new freight order in Buejay TMS?
  - id: updateOrder
    intent: Update an existing order
    question: How do I change the delivery date on an order I already sent?
  - id: deleteOrder
    intent: Delete an order
    question: How do I cancel an order from Buejay TMS?
  phrasing_ops: 3
  slug: dhl-transportation-order-api
- baseURL: https://apigateway.bluedart.com/in/transportation/waybill/v1
  baseurl_source: declared
  description: The Update E-wayBill API from DHL — 1 operation(s) for update e-waybill.
  name: DHL Update E-wayBill API
  phrasing_intents:
  - id: postUpdateEwayBill
    intent: Update an e-waybill against a Blue Dart waybill
    question: How do I link my own e-waybill number to a Blue Dart waybill?
  phrasing_ops: 1
  slug: dhl-update-e-waybill-api
- baseURL: https://api-eu.dhl.com/post/de/shipping/im/v1
  baseurl_source: declared
  description: The rest resource user consists of two blocks of actions:<ul><li> Authorization of DPDHL external clients,</li><li>Retrieve for authorized user the user profile.</li></ul>
  name: DHL User Resource API
  phrasing_intents:
  - id: authorization
    intent: Get an authorization token for the Internetmarke API
    question: How do I get a bearer token to call the Internetmarke API?
  - id: retrieveUserData
    intent: Get my Internetmarke user profile
    question: What settings are saved on my Internetmarke user profile?
  phrasing_ops: 2
  slug: dhl-userresource-api
- baseURL: https://api-eu.dhl.com/track
  baseurl_source: declared
  description: The Validation API from DHL — 1 operation(s) for validation.
  name: DHL Validation API
  phrasing_intents:
  - id: validateOrderItem
    intent: Validate items before shipping
    question: Can I check that my order items are valid before sending them?
  phrasing_ops: 1
  slug: dhl-validation-api
- baseURL: https://api.epost.docuguide.com
  baseurl_source: declared
  description: 'Vendor-Bereich zum Abfragen von Sendungsauswertungen über den angemeldeten Partner. Authentifizierung erfolgt über Bearer-Token im Http-Header (Authorization: Bearer #token#)'
  name: DHL Vendor API
  phrasing_intents:
  - id: Vendor_LetterDetailsByDay
    intent: Count letters sent per day
    question: How many of my letters were sent each day over a period?
  - id: Vendor_CampaignDetails
    intent: Get campaign status over a period
    question: What is the status of my campaigns over a given period?
  - id: Vendor_LetterDetailsByDayAsCsv
    intent: Export daily letter counts to CSV
    question: Can I download my daily letter counts as a CSV file?
  - id: Vendor_LettersWithError
    intent: List letters that failed processing
    question: Which of my letters failed to process?
  - id: Vendor_PostContactInformations
    intent: Update vendor contact details
    question: How do I change the technical and business contacts for my vendor account?
  phrasing_ops: 5
  slug: dhl-vendor-api
- baseURL: https://api-eu.dhl.com/post/de/shipping/im/v1
  baseurl_source: declared
  description: The REST Api version resource (Healthcheck).
  name: DHL API Version Resource API
  phrasing_intents:
  - id: apiVersion
    intent: Check the current API version
    question: Which version of the DHL API am I connected to?
  phrasing_ops: 1
  slug: dhl-apiversionresource-api
- baseURL: https://sop-ws.deutschepost.de:10443/sbb/services/Invoke
  baseurl_source: declared
  description: Authentication related calls
  name: DHL Authentication API
  phrasing_intents:
  - id: getAccessToken
    intent: Get an OAuth access token for the shipping APIs
    question: How do I get a bearer token for the DHL shipping APIs with my consumer key and secret?
  - id: getAccessTokenInfo
    intent: Look up the details of an issued access token
    question: How do I check which scopes and expiry an access token has?
  - id: revokeAccessToken
    intent: Revoke an access token before it expires
    question: Can I invalidate an access token I issued before it expires?
  - id: DispenseToken
    intent: Get an access token from a username and password
    question: How do I get an access token using my Post Shop username and password?
  - id: loginPostShopUser
    intent: Get a dm access token from a Post Shop JWT
    question: How do I get a dm access token from a Post Shop login token?
  - id: loginGkpUser
    intent: Get a dm access token from a GKP token
    question: How do I get a dm access token from a GKP login token?
  - id: loginBusinessUser
    intent: Get a JWT for a business login
    question: How do I get a JWT for a business customer portal login?
  - id: reauth
    intent: Refresh the current session with a new JWT
    question: How do I get a new JWT with the maximum validity for my current session?
  phrasing_ops: 8
  slug: dhl-authentication-api
- baseURL: https://api-eu.dhl.com/parcel/de/transportation/pickup/v3
  baseurl_source: declared
  description: Common functionality
  name: DHL General API
  phrasing_intents:
  - id: getVersion
    intent: Get the API version
    question: Which version of the DHL Parcel DE Pickup API is currently live?
  phrasing_ops: 1
  slug: dhl-general-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: The global-error-controller API from DHL — 2 operation(s) for global-error-controller.
  name: DHL Global Error Controller API
  phrasing_intents:
  - id: handleError
    intent: Handle a dispatch preparation error
    question: How do I acknowledge an error in the dispatch preparation workflow?
  - id: handleError_2
    intent: Update a dispatch preparation error
    question: Can I update a dispatch preparation error record?
  - id: handleError_1
    intent: Create a dispatch preparation error
    question: How do I create a dispatch preparation error?
  - id: handleError_3
    intent: Delete a dispatch preparation error
    question: Can I delete a dispatch preparation error?
  - id: handleError_6
    intent: Describe dispatch preparation error options
    question: Which methods does the dispatch preparation error endpoint support?
  - id: handleError_5
    intent: Check a dispatch preparation error
    question: Can I check whether a dispatch preparation error exists?
  - id: handleError_4
    intent: Patch a dispatch preparation error
    question: Can I partially update a dispatch preparation error?
  - id: getTargetingV1Error
    intent: Handle a targeting error
    question: How do I acknowledge an error in the targeting workflow?
  phrasing_ops: 14
  slug: dhl-global-error-controller-api
- baseURL: https://api.dhl.com/dgff/transportation
  baseurl_source: declared
  description: The Housebill Numbers API from DHL — 1 operation(s) for housebill numbers.
  name: DHL Housebill Numbers API
  phrasing_intents:
  - id: HousebillNumber_GET
    intent: Find housebill numbers by reference
    question: How do I find the housebill number for a container or masterbill?
  phrasing_ops: 1
  slug: dhl-housebill-numbers-api
- baseURL: https://api.dhl.com
  baseurl_source: declared
  description: The Locations API from DHL — 5 operation(s) for locations.
  name: DHL Locations API
  phrasing_intents:
  - id: getLocation-finderV1Find-by-address
    intent: Find DHL service points near an address
    question: Which DHL pickup and drop-off locations are near a given address?
  - id: getLocation-finderV1Find-by-geo
    intent: Find DHL service points near coordinates
    question: What DHL service points are around a latitude and longitude?
  - id: getLocation-finderV1Find-by-keyword-id
    intent: Find a DHL service point by keyword ID
    question: How do I look up a service point using its keyword ID?
  - id: getLocation-finderV1LocationsLocationid
    intent: Get one DHL service point location
    question: What are the details of a single DHL service point location?
  - id: getPickupLocationIds
    intent: List pickup location IDs and addresses
    question: Which postal codes have DHL pickup locations?
  phrasing_ops: 5
  slug: dhl-locations-api
- baseURL: https://api-eu.dhl.com/post/advertising/print-mailing
  baseurl_source: declared
  description: Lists static request oder response values of other API resources
  name: DHL Lookups API
  phrasing_intents:
  - id: getAllCustomerErrorCodeLookups
    intent: List customer error code lookups
    question: What does each customer error code mean?
  - id: getAllLookups
    intent: List dispatch preparation lookups
    question: What values can I use for dispatch preparation fields?
  - id: getAllLookups_1
    intent: List dispatch preparation error codes
    question: Which error codes apply to dispatch preparation?
  - id: getAllDepotLookups
    intent: List Deutsche Post depot names
    question: Which Deutsche Post depots can I use for induction?
  - id: filters
    intent: List supported targeting filters
    question: Which filters can I use to target parcels?
  - id: getErrorMessages
    intent: List error message lookups
    question: What error messages does the targeting service return?
  phrasing_ops: 6
  slug: dhl-lookups-api
- baseURL: https://api-eu.dhl.com/parcel/de/transportation/pickup/v3
  baseurl_source: declared
  description: The Orders API from DHL — 6 operation(s) for orders.
  name: DHL Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a new shipping order
    question: How do I create a new shipping order for a customer?
  - id: addOrderItems
    intent: Add an item to an order
    question: How do I add an extra product to an order that is still open?
  - id: finalizeOrder
    intent: Finalize an open order
    question: How do I lock an open order so no more items can be added?
  - id: getOrder
    intent: Get an order
    question: What is the status of a particular order?
  - id: getShipments
    intent: List shipments attached to an order
    question: Which shipments were attached to a given order?
  - id: orderPickup
    intent: Place a parcel pickup order
    question: How do I schedule a pickup for my parcels?
  - id: deleteOrders
    intent: Cancel pickup orders
    question: How do I cancel a pickup order?
  - id: getOrders
    intent: Find pickup orders for a date
    question: Which pickup orders are scheduled for a specific date?
  phrasing_ops: 8
  slug: dhl-orders-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The pickup API from DHL — 5 operation(s) for pickup.
  name: DHL Pickup API
  phrasing_intents:
  - id: exp-api-pickups-cancel
    intent: Cancel a DHL Express pickup
    question: How do I cancel a scheduled DHL Express pickup?
  - id: exp-api-pickups-update
    intent: Update an existing DHL Express pickup
    question: Can I change the pickup date on a pickup I already booked?
  - id: exp-api-pickups
    intent: Book a DHL Express pickup
    question: How do I schedule a DHL Express pickup for my shipment?
  - id: postBookPickup
    intent: Book a DHL Express pickup (legacy endpoint)
    question: Is there an older XML endpoint for booking a DHL Express pickup?
  - id: postModifyPickup
    intent: Update an existing pickup (legacy endpoint)
    question: Can I change an existing pickup through the legacy modify-pickup endpoint?
  - id: postCancelPickup
    intent: Cancel a DHL Express pickup (legacy endpoint)
    question: Can I cancel a pickup through the legacy cancel-pickup endpoint?
  phrasing_ops: 6
  slug: dhl-pickup-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The Product API from DHL — 2 operation(s) for product.
  name: DHL Product API
  phrasing_intents:
  - id: exp-api-products
    intent: List DHL Express products for a shipment
    question: Which DHL Express products can I ship a parcel with, given its weight and dimensions?
  - id: getProductVersionsList
    intent: List postal product versions
    question: What postal products are currently valid and which ones are coming in the future?
  phrasing_ops: 2
  slug: dhl-product-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The Rating API from DHL — 3 operation(s) for rating.
  name: DHL Rating API
  phrasing_intents:
  - id: exp-api-rates
    intent: Get one-piece shipment rates
    question: How much will it cost to ship a single package from London to Berlin?
  - id: exp-api-rates-many
    intent: Get rates for multi-piece shipments
    question: How do I get rates for a shipment with several packages?
  - id: exp-api-landed-cost
    intent: Calculate landed cost with duty and tax
    question: What will my customer pay in duty and tax on a cross-border shipment?
  - id: postDCTRequest
    intent: Get capability and price for a prospected shipment
    question: Can I get transit time and price for every DHL product from anywhere to anywhere?
  phrasing_ops: 4
  slug: dhl-rating-api
- baseURL: https://express.api.dhl.com/mydhlapi/test
  baseurl_source: declared
  description: The Shipment API from DHL — 7 operation(s) for shipment.
  name: DHL Shipment API
  phrasing_intents:
  - id: exp-api-shipments-epod
    intent: Get the electronic proof of delivery
    question: Can I get an electronic proof of delivery for a delivered DHL Express shipment?
  - id: exp-api-shipments-img-upload
    intent: Upload paperless trade or PII images to a shipment
    question: How do I upload paperless trade documents to a shipment before pickup?
  - id: exp-api-shipments
    intent: Create a DHL Express shipment
    question: How do I create a DHL Express shipment and get its AWB number?
  - id: exp-api-shipments-invoice-data-awb
    intent: Upload commercial invoice data to a shipment
    question: How do I upload a commercial invoice to a shipment after it was created?
  - id: exp-api-shipments-documentimage
    intent: Download a shipment's commercial invoice or waybill
    question: Can I download the commercial invoice or waybill for a shipment?
  - id: exp-api-shipments-add-piece
    intent: Add a piece to a shipment
    question: How do I add an extra piece to a shipment that hasn't been picked up yet?
  - id: postShipmentValidation
    intent: Validate a shipment before creating it
    question: How do I validate a shipment before creating it and getting a waybill?
  phrasing_ops: 7
  slug: dhl-shipment-api
- baseURL: https://api-gw.dhlparcel.nl
  baseurl_source: declared
  description: The Shipments API from DHL — 4 operation(s) for shipments.
  name: DHL Shipments API
  phrasing_intents:
  - id: getShipment
    intent: Get a shipment's data from its AWB
    question: What does DHL know about a shipment once I give it the airwaybill?
  - id: getAwbLabel
    intent: Get a shipment's AWB label
    question: Can I download the waybill label for a shipment?
  - id: getItemLabels
    intent: Get item labels for a shipment
    question: Can I print individual item labels for a shipment?
  - id: createShipment
    intent: Create labels for a shipment's pieces
    question: How do I generate waybill labels for a shipment?
  - id: getTrackingShipment
    intent: Track a shipment by tracking number
    question: Where is my shipment right now?
  phrasing_ops: 5
  slug: dhl-shipments-api
- baseURL: https://autocomplete2.postdirekt.de/autocomplete2
  baseurl_source: declared
  description: The Token API from DHL — 2 operation(s) for token.
  name: DHL Token API
  phrasing_intents:
  - id: postAuthV1Token
    intent: Get an access token
    question: How do I get an access token for the DHL API?
  - id: getTokenResponse
    intent: Get my current access token
    question: How long does my current access token last?
  phrasing_ops: 2
  slug: dhl-token-api
- baseURL: https://api.dhlecs.com
  baseurl_source: declared
  description: The Tracking API from DHL — 5 operation(s) for tracking.
  name: DHL Tracking API
  phrasing_intents:
  - id: getTrackingV4PackageOpen
    intent: Track packages by ID or manifest
    question: How do I track a DHL eCommerce package by its tracking ID?
  - id: exp-api-shipments-tracking
    intent: Track one DHL Express shipment
    question: How do I track a single DHL Express shipment by waybill number?
  - id: exp-api-shipments-tracking-multi
    intent: Track multiple DHL Express shipments
    question: How do I track several DHL Express shipments by waybill number at once?
  - id: postTrackKnown
    intent: Track a shipment by waybill or license plate
    question: How do I track a shipment when I know its waybill number?
  - id: postTrackUnknown
    intent: Track a shipment by shipper reference
    question: How do I track a shipment when I only have the shipper's reference number?
  phrasing_ops: 5
  slug: dhl-tracking-api
- baseURL: https://dsc.api.dhl.com/wms/ (PROD)
  baseurl_source: declared
  description: Work Order facilitates the assembly of a finished good from stock components, or the disassembly of an item into component parts.
  name: DHL Workorder API
  phrasing_intents:
  - id: postWorkOrder
    intent: Create a work order in the warehouse
    question: How do I create a work order for a finished good in the WMS?
  phrasing_ops: 1
  slug: dhl-workorder-api
artifact_total: 302
asyncapis:
- description: ''
  name: Dhl Webhooks
  slug: dhl-webhooks
collections:
- collection_type: open
  name: DHL Location Finder Unified Find By Address API
  slug: open-dhl-find-by-address-api
- collection_type: open
  name: DHL Location Finder Unified Find By Address Find By Geo API
  slug: open-dhl-find-by-geo-api
- collection_type: open
  name: DHL Location Finder Unified Find By Address Find By Keyword Id API
  slug: open-dhl-find-by-keyword-id-api
- collection_type: open
  name: DHL Location Finder Unified Find By Address Find By Location Id API
  slug: open-dhl-find-by-location-id-api
- collection_type: open
  name: DHL Location Finder Unified API
  slug: open-dhl
common:
- group: other
  href: https://artifacts.apis.io/dhl/capabilities/dhl-capability-edges.yml
  title: DHL Business Capability Map
  type: CapabilityMap
  url: capabilities/dhl-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/dhl/rules/dhl-rules.yml
  title: ''
  type: Spectral
  url: rules/dhl-rules.yml
- group: design
  href: https://artifacts.apis.io/dhl/json-ld/dhl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dhl-context.jsonld
- group: design
  href: https://artifacts.apis.io/dhl/vocabulary/dhl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dhl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dhl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dhl/asyncapi/dhl-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dhl-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dhl/data-model/dhl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dhl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dhl/changelog/dhl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dhl-changelog.yml
- group: design
  href: https://artifacts.apis.io/dhl/conventions/dhl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dhl-conventions.yml
- group: start
  href: https://artifacts.apis.io/dhl/sandbox/dhl-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dhl-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dhl/lifecycle/dhl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dhl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dhl/errors/dhl-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dhl-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dhl/errors/dhl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dhl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dhl/conformance/dhl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dhl-conformance.yml
- group: other
  href: https://artifacts.apis.io/dhl/overlays/dhl-additional-services-dhl-freight-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dhl-additional-services-dhl-freight-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dhl/hosts/dhl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dhl-hosts.yml
- group: build
  href: https://artifacts.apis.io/dhl/integrations/dhl-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dhl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dhl/vendors/dhl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dhl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dhl/scopes/dhl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dhl-scopes.yml
- group: operate
  href: https://artifacts.apis.io/dhl/rate-limits/dhl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dhl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dhl/finops/dhl-finops.yml
  title: ''
  type: FinOps
  url: finops/dhl-finops.yml
- group: company
  title: ''
  type: Website
  url: https://dhl.com
- group: agent
  href: https://artifacts.apis.io/dhl/agentic-access/dhl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dhl-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dhl/security/dhl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dhl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dhl/authentication/dhl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dhl-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dhl
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dhl.com/
- group: other
  title: ''
  type: APICatalog
  url: https://developer.dhl.com/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.dhl.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support-developer.dhl.com/support/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.api.dhl.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.dhl.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.dhl.com/privacy-notice
- group: commercial
  title: ''
  type: LegalNotice
  url: https://developer.dhl.com/imprint
- group: start
  title: ''
  type: SignUp
  url: https://developer.dhl.com/user/register
created: '2025-03-01'
description: DHL is a global logistics company that provides a wide range of services, including express delivery, freight transportation, supply chain solutions, and e-commerce services. As one of the largest logistics companies in the world, DHL operates in over 220 countries and territories, connecting businesses and individuals with seamless and reliable shipping solutions. The DHL API Developer Portal exposes APIs across the company's business divisions including DHL eCommerce, DHL Express, DHL Global Forwarding, DHL Freight, DHL Supply Chain, and Post and Parcel Germany. The portal is operated by DHL AG (formerly Deutsche Post AG), headquartered at Charles-de-Gaulle-Str. 20, Bonn, Germany, per its legal notice.
finops:
- has_sources: false
  method: generated
  name: DHL Finops
  primary_unit: request
  service_category: API
  slug: dhl-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dhl.png
json_schemas:
- name: aggregateRequest
  property_count: 1
  slug: dhl-aggregate-request
- name: AppShoppingCartPDFRequest
  property_count: 8
  slug: dhl-app-shopping-cart-pdfrequest
- name: AppShoppingCartPNGRequest
  property_count: 8
  slug: dhl-app-shopping-cart-pngrequest
- name: AppShoppingCartPreviewPDFRequest
  property_count: 6
  slug: dhl-app-shopping-cart-preview-pdfrequest
- name: AppShoppingCartPreviewPNGRequest
  property_count: 6
  slug: dhl-app-shopping-cart-preview-pngrequest
- name: AtBuildingDataResponse
  property_count: 2
  slug: dhl-at-building-data-response
- name: AtStreetcodeDataResponse
  property_count: 2
  slug: dhl-at-streetcode-data-response
- name: Authentication200Response
  property_count: 8
  slug: dhl-authentication200-response
- name: BulkRecipientDataResponse
  property_count: 2
  slug: dhl-bulk-recipient-data-response
- name: cLightRequest
  property_count: 1
  slug: dhl-c-light-request
- name: CalculationResult
  property_count: 3
  slug: dhl-calculation-result
- name: CampaignFinalizeInfo
  property_count: 26
  slug: dhl-campaign-finalize-info
- name: Campaign
  property_count: 23
  slug: dhl-campaign
- name: CampaignStatus
  property_count: 32
  slug: dhl-campaign-status
- name: CancelPURequest
  property_count: 9
  slug: dhl-cancel-purequest
- name: CancelResult
  property_count: 2
  slug: dhl-cancel-result
- name: ChBuildingDataResponse
  property_count: 2
  slug: dhl-ch-building-data-response
- name: ChStreetcodeDataResponse
  property_count: 2
  slug: dhl-ch-streetcode-data-response
- name: closeContainerRequest
  property_count: 1
  slug: dhl-close-container-request
- name: closeContainerResponse
  property_count: 9
  slug: dhl-close-container-response
- name: commonResponse
  property_count: 6
  slug: dhl-common-response
- name: CostsRequest
  property_count: 3
  slug: dhl-costs-request
- name: CostsResponse
  property_count: 7
  slug: dhl-costs-response
- name: createContainerRequest
  property_count: 5
  slug: dhl-create-container-request
- name: createContainerResponse
  property_count: 9
  slug: dhl-create-container-response
- name: CreateOrUpdateDpContractRep
  property_count: 12
  slug: dhl-create-or-update-dp-contract-rep
- name: CreateOrUpdateProductionDefinitionRep
  property_count: 16
  slug: dhl-create-or-update-production-definition-rep
- name: CustomsDocumentBatchResponse
  property_count: 3
  slug: dhl-customs-document-batch-response
- name: CustomsDocumentUploadRequest
  property_count: 1
  slug: dhl-customs-document-upload-request
- name: DCTRequest
  property_count: 0
  slug: dhl-dctrequest
- name: DCTResponse
  property_count: 0
  slug: dhl-dctresponse
- name: DomesticLabel
  property_count: 8
  slug: dhl-domestic-label
- name: DomesticProduct
  property_count: 3
  slug: dhl-domestic-product
- name: DomesticRatingResponse
  property_count: 5
  slug: dhl-domestic-rating-response
- name: DomesticResponse
  property_count: 5
  slug: dhl-domestic-response
- name: DownloadPinCodeMaster_body
  property_count: 2
  slug: dhl-download-pin-code-master-body
- name: DpProcessingDetailRep
  property_count: 19
  slug: dhl-dp-processing-detail-rep
- name: Error
  property_count: 4
  slug: dhl-error
- name: FeatureSearchRep
  property_count: 8
  slug: dhl-feature-search-rep
- name: GetServicesforPincodeAndProduct_body
  property_count: 6
  slug: dhl-get-servicesfor-pincode-and-product-body
- name: GetServicesforPincode_body
  property_count: 2
  slug: dhl-get-servicesfor-pincode-body
- name: GetServicesforProduct_body
  property_count: 4
  slug: dhl-get-servicesfor-product-body
- name: InternationalLabel
  property_count: 12
  slug: dhl-international-label
- name: InternationalProduct
  property_count: 3
  slug: dhl-international-product
- name: InternationalRatingResponse
  property_count: 5
  slug: dhl-international-rating-response
- name: InternationalResponse
  property_count: 5
  slug: dhl-international-response
- name: invoiceSubscription_200_response
  property_count: 4
  slug: dhl-invoice-subscription-200-response
- name: invoiceSubscription
  property_count: 5
  slug: dhl-invoice-subscription
- name: JsonNode
  property_count: 24
  slug: dhl-json-node
- name: LabelDataResponse
  property_count: 2
  slug: dhl-label-data-response
- name: LabelDownload
  property_count: 2
  slug: dhl-label-download
- name: Letter
  property_count: 37
  slug: dhl-letter
- name: LetterStatus
  property_count: 36
  slug: dhl-letter-status
- name: Location
  property_count: 12
  slug: dhl-location
- name: Locations
  property_count: 1
  slug: dhl-locations
- name: managePackagesRequest
  property_count: 3
  slug: dhl-manage-packages-request
- name: managePackagesResponse
  property_count: 9
  slug: dhl-manage-packages-response
- name: NeighbourhoodDataRep
  property_count: 12
  slug: dhl-neighbourhood-data-rep
- name: OrderResponse
  property_count: 1
  slug: dhl-order-response
- name: PackageTypeResponse
  property_count: 2
  slug: dhl-package-type-response
- name: parcelsProductReferenceData
  property_count: 24
  slug: dhl-parcels-product-reference-data
- name: PickupLocationId
  property_count: 2
  slug: dhl-pickup-location-id
- name: PickupOrder
  property_count: 6
  slug: dhl-pickup-order
- name: PickupOrderStatus
  property_count: 8
  slug: dhl-pickup-order-status
- name: PostOfficeBoxDataResponse
  property_count: 2
  slug: dhl-post-office-box-data-response
- name: postRequestBody
  property_count: 3
  slug: dhl-post-request-body
- name: Post request format for DHL eCommerce UK eCommerce Shipping Label API
  property_count: 6
  slug: dhl-post-request-format
- name: PostnumberRequest
  property_count: 2
  slug: dhl-postnumber-request
- name: PriceQuoteResult
  property_count: 6
  slug: dhl-price-quote-result
- name: PrintOptionsById
  property_count: 2
  slug: dhl-print-options-by-id
- name: PrintResult
  property_count: 1
  slug: dhl-print-result
- name: ProductCatalogCountries
  property_count: 1
  slug: dhl-product-catalog-countries
- name: ProductCatalogProducts
  property_count: 4
  slug: dhl-product-catalog-products
- name: productCountryFeatureData
  property_count: 54
  slug: dhl-product-country-feature-data
- name: Product
  property_count: 17
  slug: dhl-product
- name: ProductionDefinitionRep
  property_count: 16
  slug: dhl-production-definition-rep
- name: products
  property_count: 4
  slug: dhl-products
- name: PwspProcessingResultsPostagesRep
  property_count: 15
  slug: dhl-pwsp-processing-results-postages-rep
- name: PwspProcessingResultsValuesMailingItemRep
  property_count: 21
  slug: dhl-pwsp-processing-results-values-mailing-item-rep
- name: QrDownloadResponse
  property_count: 1
  slug: dhl-qr-download-response
- name: QuoteModel
  property_count: 3
  slug: dhl-quote-model
- name: Receiver
  property_count: 13
  slug: dhl-receiver
- name: RegisterPickup_body
  property_count: 2
  slug: dhl-register-pickup-body
- name: Replay
  property_count: 1
  slug: dhl-replay
- name: ReportOptions
  property_count: 8
  slug: dhl-report-options
- name: RetrieveUserDataResponse
  property_count: 19
  slug: dhl-retrieve-user-data-response
- name: ReturnOrderConfirmation
  property_count: 7
  slug: dhl-return-order-confirmation
- name: ReturnOrder
  property_count: 9
  slug: dhl-return-order
- name: SelectionRequest
  property_count: 6
  slug: dhl-selection-request
- name: ServiceInformation
  property_count: 2
  slug: dhl-service-information
- name: ServicePointList
  property_count: 2
  slug: dhl-service-point-list
- name: shipmentLabel
  property_count: 5
  slug: dhl-shipment-label
- name: ShipmentList_POST_response
  property_count: 1
  slug: dhl-shipment-list-post-response
- name: shipmentList
  property_count: 12
  slug: dhl-shipment-list
- name: ShipmentOrderRequest
  property_count: 2
  slug: dhl-shipment-order-request
- name: ShipmentRequest
  property_count: 45
  slug: dhl-shipment-request
- name: ShipmentResponse
  property_count: 60
  slug: dhl-shipment-response
- name: Shipment
  property_count: 14
  slug: dhl-shipment
- name: ShipmentTracking_GET_response
  property_count: 1
  slug: dhl-shipment-tracking-get-response
- name: shipmentlabel_POST_JSON_response
  property_count: 1
  slug: dhl-shipmentlabel-post-json-response
- name: ShoppingCartPrePaidOutput
  property_count: 1
  slug: dhl-shopping-cart-pre-paid-output
- name: ShoppingCartPrePaid
  property_count: 1
  slug: dhl-shopping-cart-pre-paid
- name: SingleManifestResponse
  property_count: 5
  slug: dhl-single-manifest-response
- name: SubscriptionRequest
  property_count: 0
  slug: dhl-subscription-request
- name: SubscriptionRequestState
  property_count: 6
  slug: dhl-subscription-request-state
- name: Subscription
  property_count: 0
  slug: dhl-subscription
- name: SubscriptionUpdate
  property_count: 4
  slug: dhl-subscription-update
- name: Success-200-JWT
  property_count: 4
  slug: dhl-success-200-jwt
- name: Success-200-Opaque
  property_count: 3
  slug: dhl-success-200-opaque
- name: Shipments
  property_count: 7
  slug: dhl-supermodel-io-logistics-tracking-shipments
- name: TimeTableData
  property_count: 9
  slug: dhl-time-table-data
- name: timestampNotificationSubscription_200_response
  property_count: 4
  slug: dhl-timestamp-notification-subscription-200-response
- name: timestampNotificationSubscription
  property_count: 4
  slug: dhl-timestamp-notification-subscription
- name: timestampNotificationSubscriptionV2
  property_count: 7
  slug: dhl-timestamp-notification-subscription-v2
- name: timestampNotificationSubscriptionsV2get_200_response
  property_count: 1
  slug: dhl-timestamp-notification-subscriptions-v2get-200-response
- name: TokenResponse
  property_count: 3
  slug: dhl-token-response
- name: TrackingShipments
  property_count: 7
  slug: dhl-tracking-shipments
- name: TransportInstructionResponseSuccess
  property_count: 2
  slug: dhl-transport-instruction-response-success
- name: ukPostcodeDistrict
  property_count: 20
  slug: dhl-uk-postcode-district
jsonld:
- class_count: 120
  name: Dhl Context
  property_count: 377
  slug: dhl-context
layout: provider
modified: '2026-11-12'
name: DHL
nav: Providers
network: true
overview: 'DHL publishes 63 API contracts, indexed on the [APIs.io](https://apis.io/) network as 162 APIs, including Find By Address API, Find By Geo API, Find By Keyword Id API, and 159 more. Tagged areas include Freight, Logistics, Shipping, E-Commerce, and Tracking.


  The DHL catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DHL''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, support, signup flow, and 28 more developer resources.'
plans:
- name: DHL Plans Pricing
  plan_count: 0
  slug: dhl-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 6
  name: DHL Rate Limits
  slug: dhl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: DHL API Rules
  rule_count: 57
  severity_counts:
    error: 28
    hint: 0
    info: 11
    warn: 18
  slug: dhl-rules
scopes:
- name: DHL Scopes
  scope_count: 3
  slug: dhl-scopes
  summary_line: 3 scopes · clientCredentials/password
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.18
  coverage:
    artifact_dirs: 36
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 99.4
      derived: 0
      marker_coverage: 0.0
      total: 157
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/dhl/dhl-2026-06-20T180001.png
security:
- kind: authentication
  name: DHL Authentication
  slug: dhl-authentication
  summary_line: apiKey/http/oauth2 · 9 schemes
- kind: domain-security
  name: DHL Domain Security
  slug: dhl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: create-a-parcel-de-return
  slug: dhl-create-a-parcel-de-return
  url: https://artifacts.apis.io/dhl/skills/dhl-create-a-parcel-de-return.md
- name: find-a-service-point
  slug: dhl-find-a-service-point
  url: https://artifacts.apis.io/dhl/skills/dhl-find-a-service-point.md
- name: schedule-a-parcel-de-pickup
  slug: dhl-schedule-a-parcel-de-pickup
  url: https://artifacts.apis.io/dhl/skills/dhl-schedule-a-parcel-de-pickup.md
- name: ship-a-parcel-in-germany
  slug: dhl-ship-a-parcel-in-germany
  url: https://artifacts.apis.io/dhl/skills/dhl-ship-a-parcel-in-germany.md
- name: subscribe-to-tracking-push
  slug: dhl-subscribe-to-tracking-push
  url: https://artifacts.apis.io/dhl/skills/dhl-subscribe-to-tracking-push.md
- name: track-a-shipment
  slug: dhl-track-a-shipment
  url: https://artifacts.apis.io/dhl/skills/dhl-track-a-shipment.md
slug: dhl
tags:
- Freight
- Logistics
- Shipping
- E-Commerce
- Tracking
- Supply Chain
- Express Delivery
- Postal Services
- Parcel
website: https://dhl.com
---
