---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developer.onerail.io/hc/en-us/articles/50724541394971-Getting-Started-with-Delivery-API
  - https://developer.onerail.io/hc/en-us/articles/53169025821339-CapacityConnect-API-Quickstart-Guide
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 275
  human_in_the_loop: 24
  name: OneRail Agentic Access
  operation_count: 476
  slug: onerail-agentic-access
  summary_line: 476 operations · 275 acting · 24 human-in-the-loop
api_count: 2
apis:
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The OmniPoint Delivery API lets authorized shippers request, price, update, and track deliveries through the OneRail carrier network. It covers rate shopping across qualified carriers, order and deliv
  name: OneRail Delivery API
  phrasing_intents:
  - id: createDelivery
    intent: Create a delivery order
    question: How do I create a new delivery order from a shipment?
  - id: getDeliveryRates
    intent: Get rates for a delivery
    question: What will a delivery cost before I create it?
  - id: checkDeliveryAvailability
    intent: Check delivery availability
    question: Is a delivery available to a given pickup and drop-off location?
  - id: getDetails
    intent: Get a delivery's details
    question: What are the details of a delivery I created?
  - id: getHistoricalDeliveryRates
    intent: Get historical delivery rates
    question: What did a past delivery actually cost?
  - id: rescheduleDelivery
    intent: Reschedule a delivery
    question: How do I change the dispatch date of an existing delivery?
  - id: cancelDelivery
    intent: Cancel a delivery
    question: How do I cancel a delivery that hasn't shipped yet?
  - id: updateShipmentId
    intent: Update a delivery's shipment ID
    question: How do I set the shipment ID on a delivery after creation?
  phrasing_ops: 62
  slug: onerail-delivery-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Api Auth API from OneRail — 3 operation(s) for api auth.
  name: OneRail Api Auth API
  phrasing_intents:
  - id: getAllApiAuths
    intent: List API authentication records
    question: Which API keys and secrets are registered for my organization?
  - id: createApiAuth
    intent: Create an API authentication record
    question: How do I register a new API key for my organization?
  - id: getApiAuth
    intent: Get an API authentication record
    question: What type and settings does one API auth record have?
  - id: removeApiAuth
    intent: Delete an API authentication record
    question: How do I revoke an API key?
  phrasing_ops: 4
  slug: onerail-api-auth-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Assets API from OneRail — 1 operation(s) for assets.
  name: OneRail Assets API
  phrasing_intents:
  - id: viewImage
    intent: Display an image stored in Azure
    question: How do I view an image stored in the Azure storage account?
  phrasing_ops: 1
  slug: onerail-assets-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The AssociatedLocation API from OneRail — 1 operation(s) for associatedlocation.
  name: OneRail Associated Location API
  phrasing_intents:
  - id: getAssociatedLocations
    intent: List locations associated with an organization
    question: Which locations are associated with an organization?
  phrasing_ops: 1
  slug: onerail-associatedlocation-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Authentication API from OneRail — 13 operation(s) for authentication.
  name: OneRail Authentication API
  phrasing_intents:
  - id: ordSsoAssertAndLogin
    intent: SAML login and get an Access Token
    question: How do I log in to OneRail with a SAML assertion and get a token?
  - id: login
    intent: Log in with email and password
    question: How do I log in a user with their email and password?
  - id: loginWithSsoToken
    intent: Log in with a single sign-on token
    question: Can I log in a user with a single sign-on token instead of a password?
  - id: verifyEmail
    intent: Verify a merchant email address
    question: How do I verify a FedEx SSO merchant email address?
  - id: refreshToken
    intent: Refresh an expired JWT access token
    question: How do I get a new access token when the old one expires?
  - id: resetPassword
    intent: Start a user password reset
    question: How do I start a password reset for a user?
  - id: validateResetToken
    intent: Check a password reset token is valid
    question: Is this password reset token still valid?
  - id: updatePassword
    intent: Set a new password with a reset token
    question: How do I set a new password after a reset token is validated?
  phrasing_ops: 13
  slug: onerail-authentication-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Blob Storage API API from OneRail — 3 operation(s) for blob storage api.
  name: OneRail Blob Storage API
  phrasing_intents:
  - id: getAllBlobs
    intent: List blob names in an organization
    question: Which blob files exist in my organization's blob storage?
  - id: getBlob
    intent: Download a blob file
    question: How do I download a file stored in my organization's blob storage?
  - id: put
    intent: Upload or update a blob file
    question: How do I upload a file to blob storage?
  - id: organizations
    intent: List organizations using blob storage
    question: Which organizations are using blob storage?
  phrasing_ops: 4
  slug: onerail-blob-storage-api-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Box API from OneRail — 4 operation(s) for box.
  name: OneRail Box API
  phrasing_intents:
  - id: createBox
    intent: Create a shipping box
    question: How do I define a new box for shipping items?
  - id: createBoxApi
    intent: Create a box through the API
    question: Is there an API endpoint for creating a box without an organization?
  - id: getBox
    intent: Get a box
    question: What are the dimensions and max weight of a box?
  - id: updateBox
    intent: Update a box's dimensions or max weight
    question: How do I change a box's length or width?
  - id: removeBox
    intent: Remove a box
    question: How do I delete a box I no longer ship in?
  - id: updateBoxApi
    intent: Update a box through the API
    question: Can I update a box using the API endpoint?
  - id: removeApi
    intent: Remove a box through the API
    question: Is there an API endpoint for deleting a box?
  phrasing_ops: 7
  slug: onerail-box-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Bulk Approve SLA Template API from OneRail — 1 operation(s) for bulk approve sla template.
  name: OneRail Bulk Approve SLA Template API
  phrasing_intents:
  - id: bulkApproveShipperContractSlaTemplates
    intent: Approve several SLA templates at once
    question: How do I approve multiple shipper contract SLA templates in one request?
  phrasing_ops: 1
  slug: onerail-bulk-approve-sla-template-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Bulk Send SLA Template API from OneRail — 1 operation(s) for bulk send sla template.
  name: OneRail Bulk Send SLA Template API
  phrasing_intents:
  - id: bulkSendTemplates
    intent: Send SLA templates to shippers
    question: How do I send SLA templates to several shippers at once?
  phrasing_ops: 1
  slug: onerail-bulk-send-sla-template-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Bulk Uploads API from OneRail — 2 operation(s) for bulk uploads.
  name: OneRail Bulk Uploads API
  phrasing_intents:
  - id: getAllFileUploadsForOrganization
    intent: List file uploads for an organization
    question: Which file uploads has my organization processed?
  - id: getFileUpload
    intent: Get a file upload
    question: What is the status of a specific file upload?
  phrasing_ops: 2
  slug: onerail-bulk-uploads-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Cancellation Reason API from OneRail — 1 operation(s) for cancellation reason.
  name: OneRail Cancellation Reason API
  phrasing_intents:
  - id: getAllCancellationReasons
    intent: List cancellation reasons
    question: What cancellation reasons are available for booking cancellations?
  phrasing_ops: 1
  slug: onerail-cancellation-reason-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Carrier API from OneRail — 10 operation(s) for carrier.
  name: OneRail Carrier API
  phrasing_intents:
  - id: getCarrierDeliveries
    intent: List a carrier's deliveries
    question: How do I see all deliveries for a carrier?
  - id: failDelivery
    intent: Mark a delivery as failed
    question: How do I mark a delivery as failed so it gets canceled by the logistics platform?
  - id: createRoute
    intent: Create a route and assign a driver
    question: How do I create a new route for a delivery and assign a driver?
  - id: assignDriverToRoute
    intent: Assign a driver to an existing route
    question: How do I assign a driver to a route that already exists?
  - id: getDeliverySelectively
    intent: Get selected attributes of a delivery
    question: How do I fetch only certain attributes of a delivery?
  - id: getDeliveryFiles
    intent: Get a delivery's files
    question: Where do I get the files attached to a delivery?
  - id: getCarrierDeliveryAttempts
    intent: List a delivery's delivery attempts
    question: How do I see the delivery attempts made for a shipment?
  - id: downloadCarrierDeliveryImages
    intent: Download POP and POD images for a delivery
    question: How do I download the proof-of-pickup and proof-of-delivery images for a delivery?
  phrasing_ops: 10
  slug: onerail-carrier-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Client Users API from OneRail — 1 operation(s) for client users.
  name: OneRail Client Users API
  phrasing_intents:
  - id: getClientUsers
    intent: Look up a client user by employee ID
    question: How do I find the client user record for a given employee ID?
  phrasing_ops: 1
  slug: onerail-client-users-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The ControlTower API from OneRail — 2 operation(s) for controltower.
  name: OneRail Control Tower API
  phrasing_intents:
  - id: bulkRejection
    intent: Reject a batch of routes or deliveries
    question: Can I reject several deliveries at once?
  - id: bulkCancelation
    intent: Delete a batch of routes or deliveries
    question: Can I delete a whole route and its deliveries in one call?
  phrasing_ops: 2
  slug: onerail-controltower-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Cost API from OneRail — 1 operation(s) for cost.
  name: OneRail Cost API
  phrasing_intents:
  - id: createDeliveryAttemptAdjustmentCost
    intent: Record an adjustment cost on a delivery attempt
    question: How do I record a cost adjustment on a delivery attempt from an external system?
  phrasing_ops: 1
  slug: onerail-cost-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Decision Weight API from OneRail — 4 operation(s) for decision weight.
  name: OneRail Decision Weight API
  phrasing_intents:
  - id: getAllDecisionWeights
    intent: List decision weights
    question: What decision weights are configured for a market modifier?
  - id: bulkCreateDecisionWeights
    intent: Create decision weights in bulk
    question: How do I bulk load new decision weights for my operations?
  - id: bulkDeleteDecisionWeights
    intent: Delete decision weights in bulk
    question: How do I remove many decision weights at once?
  - id: bulkUpdateDecisionWeights
    intent: Update decision weights in bulk
    question: How do I bulk adjust weights for many decisions?
  phrasing_ops: 4
  slug: onerail-decision-weight-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Decision Weight Default API from OneRail — 3 operation(s) for decision weight default.
  name: OneRail Decision Weight Default API
  phrasing_intents:
  - id: getAllDecisionWeightDefaults
    intent: List decision weight defaults
    question: What default weights are set for decision factors?
  - id: updateDecisionWeightDefault
    intent: Update a decision weight default
    question: How do I change the default weight for one factor?
  - id: bulkUpdateDecisionWeightDefaults
    intent: Bulk update decision weight defaults
    question: Can I update many decision weight defaults in one request?
  phrasing_ops: 3
  slug: onerail-decision-weight-default-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Delivery Attempt API from OneRail — 5 operation(s) for delivery attempt.
  name: OneRail Delivery Attempt API
  phrasing_intents:
  - id: createAttempt
    intent: Record a delivery attempt
    question: How do I log that a delivery attempt was made?
  - id: createAttemptApi
    intent: Record a delivery attempt (API version)
    question: Is there an API-only endpoint for logging a delivery attempt?
  - id: updateDeliveryAttempt
    intent: Update a delivery attempt
    question: How do I update the cost or rating of a delivery attempt?
  - id: createDeliveryStateChange
    intent: Record a delivery state change
    question: How do I record that a delivery attempt moved to a new state?
  - id: setActiveAttempt
    intent: Make a delivery attempt the active one
    question: How do I mark a delivery attempt as the active one?
  phrasing_ops: 5
  slug: onerail-delivery-attempt-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Delivery Exception API from OneRail — 4 operation(s) for delivery exception.
  name: OneRail Delivery Exception API
  phrasing_intents:
  - id: createDeliveryException
    intent: Record a delivery exception
    question: How do I log that a delivery failed?
  - id: createWithApiKey
    intent: Record a delivery exception with an API key
    question: Can I create a delivery exception using only an API key?
  - id: getDeliveryException
    intent: Get a delivery exception
    question: What reason and severity are recorded on a delivery exception?
  - id: updateDeliveryException
    intent: Update a delivery exception
    question: Can I change the reason on an existing delivery exception?
  - id: removeDeliveryException
    intent: Remove a delivery exception
    question: Can I delete a delivery exception?
  - id: getDefinitions
    intent: List delivery exception reasons
    question: What reasons can I record for a delivery exception?
  phrasing_ops: 6
  slug: onerail-delivery-exception-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Delivery Rating API from OneRail — 1 operation(s) for delivery rating.
  name: OneRail Delivery Rating API
  phrasing_intents:
  - id: getRating
    intent: Get a delivery's rating
    question: What rating has a delivery received?
  - id: createRating
    intent: Rate a delivery
    question: How do I give a delivery a rating?
  phrasing_ops: 2
  slug: onerail-delivery-rating-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The DeliveryNotificationStatuses API from OneRail — 6 operation(s) for deliverynotificationstatuses.
  name: OneRail Delivery Notification Statuses API
  phrasing_intents:
  - id: getAllDeliveryNotificationStatuses
    intent: List delivery notification statuses
    question: Which deliveries failed to send a webhook notification?
  - id: createDeliveryNotificationStatus
    intent: Record a failed delivery notification
    question: How do I log a failed webhook delivery for a delivery?
  - id: createApi
    intent: Record a failed delivery notification (legacy)
    question: Is there an older create endpoint for failed delivery notifications?
  - id: updateDeliveryNotificationStatus
    intent: Record a webhook attempt for a delivery
    question: How do I record the HTTP response code of a delivery webhook attempt?
  - id: updateApi
    intent: Record a webhook attempt for a delivery (legacy)
    question: Is there an older update endpoint for delivery webhook attempts?
  - id: retryPendingDeliveryEvents
    intent: Retry pending delivery notifications
    question: How do I retry delivery notifications that are still pending?
  phrasing_ops: 6
  slug: onerail-deliverynotificationstatuses-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The DeliveryViewing API from OneRail — 2 operation(s) for deliveryviewing.
  name: OneRail Delivery Viewing API
  phrasing_intents:
  - id: getActiveViewers
    intent: List users currently viewing a delivery
    question: Who is currently viewing a particular delivery page?
  - id: removeActiveViewer
    intent: Stop viewing a delivery
    question: How do I stop viewing a delivery I'm currently watching?
  - id: getActiveViewersByDeliveries
    intent: List active viewers across many deliveries
    question: Can I see who is viewing several deliveries at once?
  phrasing_ops: 3
  slug: onerail-deliveryviewing-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Dispatch Platform API from OneRail — 6 operation(s) for dispatch platform.
  name: OneRail Dispatch Platform API
  phrasing_intents:
  - id: getAllDispatchPlatforms
    intent: List dispatch platforms
    question: Which dispatch platforms are configured in my operation dashboard?
  - id: createDispatchPlatform
    intent: Create a dispatch platform
    question: How do I add a new dispatch platform?
  - id: getDispatchPlatform
    intent: Get a dispatch platform
    question: What are the details of one dispatch platform?
  - id: updateDispatchPlatform
    intent: Rename a dispatch platform
    question: How do I rename an existing dispatch platform?
  - id: getLPsForDispatchPlatform
    intent: List LPs using a dispatch platform
    question: Which lane providers use a given dispatch platform?
  - id: getSettings
    intent: List settings for a dispatch platform
    question: What settings are configured for a dispatch platform?
  - id: createSetting
    intent: Create a setting for a dispatch platform
    question: How do I create a setting that ties a shipper location to a dispatch platform?
  phrasing_ops: 7
  slug: onerail-dispatch-platform-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Dispatch Platform Setting API from OneRail — 1 operation(s) for dispatch platform setting.
  name: OneRail Dispatch Platform Setting API
  phrasing_intents:
  - id: getDispatchPlatformSetting
    intent: Get a dispatch platform setting
    question: How do I read one dispatch platform setting?
  - id: updateDispatchPlatformSetting
    intent: Update a dispatch platform setting
    question: How do I change a dispatch platform setting?
  - id: removeDispatchPlatformSetting
    intent: Remove a dispatch platform setting
    question: How do I delete a dispatch platform setting?
  phrasing_ops: 3
  slug: onerail-dispatch-platform-setting-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The DOBO API from OneRail — 1 operation(s) for dobo.
  name: OneRail DOBO API
  phrasing_intents:
  - id: getAssociatedLocations
    intent: List locations associated with an organization
    question: Which locations are associated with an organization?
  phrasing_ops: 1
  slug: onerail-dobo-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Documents API from OneRail — 1 operation(s) for documents.
  name: OneRail Documents API
  phrasing_intents:
  - id: getDocuments
    intent: Get documents for a delivery
    question: What documents are attached to a delivery or order?
  phrasing_ops: 1
  slug: onerail-documents-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Drivers API from OneRail — 1 operation(s) for drivers.
  name: OneRail Drivers API
  phrasing_intents:
  - id: getAllDrivers
    intent: List drivers
    question: Which drivers are available in a given location?
  phrasing_ops: 1
  slug: onerail-drivers-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The DynamicRoutingConfig API from OneRail — 1 operation(s) for dynamicroutingconfig.
  name: OneRail Dynamic Routing Config API
  phrasing_intents:
  - id: getAll
    intent: List dynamic routing configurations
    question: What dynamic routing configurations are set up for my organization?
  - id: updateAllDynamicRoutingConfigs
    intent: Update all dynamic routing configurations
    question: How do I change the dynamic routing rules for every location at once?
  phrasing_ops: 2
  slug: onerail-dynamicroutingconfig-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Exception Alert API from OneRail — 4 operation(s) for exception alert.
  name: OneRail Exception Alert API
  phrasing_intents:
  - id: getByServiceLevel
    intent: List exception alerts for a service level
    question: Which exception alerts are set up for a given service level?
  - id: createExceptionAlert
    intent: Create an exception alert
    question: How do I create a new exception alert?
  - id: getExceptionAlert
    intent: Get an exception alert
    question: What conditions and threshold does a specific exception alert have?
  - id: updateExceptionAlert
    intent: Update an exception alert
    question: How do I change the threshold or condition of an existing exception alert?
  - id: removeExceptionAlert
    intent: Delete an exception alert
    question: How do I remove an exception alert I no longer need?
  - id: applyServiceLevelExceptionAlertsOnDelivery
    intent: Apply exception alerts to a delivery
    question: How do I attach existing exception alerts to a delivery?
  phrasing_ops: 6
  slug: onerail-exception-alert-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The File Type API from OneRail — 1 operation(s) for file type.
  name: OneRail File Type API
  phrasing_intents:
  - id: getAllFileTypes
    intent: List file types for delivery files
    question: Which file types can I upload for delivery files?
  phrasing_ops: 1
  slug: onerail-file-type-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Fleet Assets API from OneRail — 1 operation(s) for fleet assets.
  name: OneRail Fleet Assets API
  phrasing_intents:
  - id: getAllFleetAssets
    intent: List fleet assets available for contracts
    question: Which fleet assets can I require to complete a contract?
  phrasing_ops: 1
  slug: onerail-fleet-assets-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Freight Audit & Pay API from OneRail — 2 operation(s) for freight audit & pay.
  name: OneRail Freight Audit & Pay API
  phrasing_intents:
  - id: getFapOrganizationSummaries
    intent: Summarize freight audit pay organizations
    question: What does each freight audit pay organization look like at a glance?
  - id: getOrganizationDeliveryAttempts
    intent: List freight audit pay delivery attempts
    question: Which freight audit pay attempts were made for a shipper or logistics provider?
  phrasing_ops: 2
  slug: onerail-freight-audit-pay-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Holiday API from OneRail — 1 operation(s) for holiday.
  name: OneRail Holiday API
  phrasing_intents:
  - id: getHolidayDate
    intent: Get a holiday's date for a year
    question: When does a given holiday fall in a specific year?
  phrasing_ops: 1
  slug: onerail-holiday-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Home API from OneRail — 1 operation(s) for home.
  name: OneRail Home API
  phrasing_intents:
  - id: index
    intent: Get the app name and version
    question: What app and version does this API serve?
  phrasing_ops: 1
  slug: onerail-home-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Location API from OneRail — 12 operation(s) for location.
  name: OneRail Location API
  phrasing_intents:
  - id: createLocation
    intent: Create a new location
    question: How do I add a new store location with its address and phone number?
  - id: getAllLocationsGeoPoint
    intent: List locations I can access
    question: Which stores and locations do I have access to in OneRail?
  - id: getLocation
    intent: Get a location
    question: What address and store number does a given location have?
  - id: updateLocation
    intent: Update a location
    question: How do I change the phone number or shipping instructions of an existing location?
  - id: removeLocation
    intent: Delete a location
    question: How do I delete a store location I no longer operate?
  - id: getLocationUsers
    intent: List users assigned to a location
    question: Which users are assigned to a particular location?
  - id: addUsersToLocation
    intent: Assign users to a location
    question: How do I add new users to a location?
  - id: getUsersApi
    intent: List a location's users (API endpoint)
    question: Is there an API endpoint that returns a location's users with search and sort?
  phrasing_ops: 19
  slug: onerail-location-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Locations API from OneRail — 1 operation(s) for locations.
  name: OneRail Locations API
  phrasing_intents:
  - id: getFilterLocationsByGet
    intent: List locations for filtering
    question: Which store locations can I filter by name, store number or address?
  - id: getFilterLocationsByPost
    intent: Filter locations by name, store number or address
    question: How do I filter locations by name, store number or address?
  phrasing_ops: 2
  slug: onerail-locations-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The LP Contract SLA API from OneRail — 12 operation(s) for lp contract sla.
  name: OneRail LP Contract SLA API
  phrasing_intents:
  - id: getLpContractSla
    intent: Get a logistics provider contract SLA
    question: What delivery tiers and market modifiers are in a logistics provider contract SLA?
  - id: updateLpContractSla
    intent: Update a logistics provider contract SLA
    question: How do I change the delivery premium or mileage tiers in an LP contract SLA?
  - id: approveNotifyLpContractSla
    intent: Notify the approver to review an LP contract SLA
    question: How do I notify the approver that a logistics provider contract SLA is ready?
  - id: approveLpContractSla
    intent: Approve a logistics provider contract SLA
    question: How do I approve a logistics provider contract SLA?
  - id: createLpSignature
    intent: Sign a logistics provider contract SLA as the LP
    question: How does the logistics provider sign a contract SLA?
  - id: signLpContractSla
    intent: Sign a logistics provider contract SLA as OneRail
    question: How does OneRail sign a logistics provider contract SLA?
  - id: setLpContractSlaActiveState
    intent: Activate or deactivate a logistics provider contract SLA
    question: How do I activate a logistics provider contract SLA?
  - id: setLSPBias
    intent: Set the LSP bias for a market modifier
    question: How do I change which logistics service providers a market modifier favors?
  phrasing_ops: 13
  slug: onerail-lp-contract-sla-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The LP Market API from OneRail — 6 operation(s) for lp market.
  name: OneRail LP Market API
  phrasing_intents:
  - id: createLpMarket
    intent: Create a logistics provider market
    question: How do I create a new LP market for a shipping mode and organization?
  - id: getLpMarket
    intent: Get an LP market
    question: What shipping mode and service hours does a particular LP market use?
  - id: updateLpMarket
    intent: Update an LP market
    question: Can I change the service hours of an existing LP market?
  - id: removeLpMarket
    intent: Remove an LP market
    question: How do I delete an LP market?
  - id: getShippingModes
    intent: List shipping modes
    question: Which shipping modes can I create LP markets on?
  - id: getLPMarketsByIds
    intent: Look up LP markets by ID
    question: Can I fetch several LP markets at once by their IDs?
  - id: syncLpMarketAssociations
    intent: Sync LP market associations
    question: How do I sync LP market associations for an organization?
  - id: updateRadius
    intent: Update a market's radius
    question: Can I change the radius of a market?
  phrasing_ops: 8
  slug: onerail-lp-market-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The LP Self Onboarding API from OneRail — 2 operation(s) for lp self onboarding.
  name: OneRail LP Self Onboarding API
  phrasing_intents:
  - id: createLpSelfOnboarding
    intent: Create a self-onboarding user
    question: How do I create a new user for self onboarding?
  - id: updateRolePermissionsApi
    intent: Update a role's self-onboarding permissions
    question: How do I change which permissions a self-onboarding role has?
  phrasing_ops: 2
  slug: onerail-lp-self-onboarding-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The LpConfiguration API from OneRail — 3 operation(s) for lpconfiguration.
  name: OneRail Lp Configuration API
  phrasing_intents:
  - id: createLpConfiguration
    intent: Create a delivery LP configuration
    question: How do I create a configuration that limits which delivery couriers can be assigned?
  - id: updateLpConfiguration
    intent: Update an LP configuration
    question: Can I change the LPs allowed in an existing LP configuration?
  - id: find
    intent: Get one LP configuration
    question: What LPs are included in a particular LP configuration?
  - id: destroy
    intent: Delete an LP configuration
    question: How do I delete a delivery LP configuration?
  - id: getOrganizationLpConfigurations
    intent: List an organization's LP configurations
    question: Which LP configurations exist for my organization?
  phrasing_ops: 5
  slug: onerail-lpconfiguration-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Manifest API from OneRail — 2 operation(s) for manifest.
  name: OneRail Manifest API
  phrasing_intents:
  - id: closeManifest
    intent: Close a carrier manifest (legacy)
    question: How do I close a carrier manifest with the older endpoint?
  - id: postV1CloseManifest
    intent: Close a carrier manifest (v1)
    question: How do I close a carrier manifest with the v1 API?
  phrasing_ops: 2
  slug: onerail-manifest-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Market Modifier API from OneRail — 2 operation(s) for market modifier.
  name: OneRail Market Modifier API
  phrasing_intents:
  - id: setLSPBias
    intent: Set the LSP bias of a market modifier
    question: How do I change the LSP bias of a market modifier?
  - id: setMarketModifierActive
    intent: Enable or disable a market modifier
    question: How do I turn a market modifier on or off?
  phrasing_ops: 2
  slug: onerail-market-modifier-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The MemWatch API from OneRail — 1 operation(s) for memwatch.
  name: OneRail Mem Watch API
  phrasing_intents:
  - id: startHeapDiff
    intent: Capture a heap snapshot for memory debugging
    question: How do I capture a heap snapshot to debug memory usage?
  phrasing_ops: 1
  slug: onerail-memwatch-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Order API from OneRail — 22 operation(s) for order.
  name: OneRail Order API
  phrasing_intents:
  - id: createV2
    intent: Create an order with deliveries and returns
    question: How do I create an order that includes both deliveries and returns?
  - id: patchPartialUpdate
    intent: Append items and containers to an order
    question: Can I add more items and containers to an order without removing the ones already on it?
  - id: putPartialUpdate
    intent: Replace an order's items and containers
    question: Can I overwrite the items and containers on an existing order instead of appending to them?
  - id: create
    intent: Create an order and its deliveries
    question: How do I create an order with a single delivery?
  - id: addReturn
    intent: Add a return delivery to an order
    question: How do I add a return delivery to an existing order?
  - id: addDelivery
    intent: Add a delivery to an order
    question: How do I add a new delivery to an existing order?
  - id: optimize
    intent: Optimize an organization's orders
    question: How do I optimize all the orders in my organization?
  - id: optimizeOrdersWithMultipleLocations
    intent: Optimize orders with multiple delivery locations
    question: How do I optimize orders that start from different locations?
  phrasing_ops: 24
  slug: onerail-order-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Organization API from OneRail — 80 operation(s) for organization.
  name: OneRail Organization API
  phrasing_intents:
  - id: getAllOrganizations
    intent: List organizations (v1)
    question: Which organizations can I see in the v1 list?
  - id: getAllV2
    intent: List organizations with reduced payload
    question: Which organizations can I see with the v2 list?
  - id: listOrganizationsV3
    intent: Search organizations (v3)
    question: Can I search organizations by name or parent using the v3 endpoint?
  - id: searchUsers
    intent: Search users across organizations
    question: How do I find a user across different organizations?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization with its contacts and dispatch platform?
  - id: getPreferenceViaApi
    intent: Get organization preferences by API key
    question: How do I read an organization's preferences using its API key?
  - id: getOrganization
    intent: Get an organization
    question: Can I fetch one organization's details by its ID?
  - id: updateOrganization
    intent: Update an organization
    question: How do I change an organization's name, contacts and dispatch platform?
  phrasing_ops: 100
  slug: onerail-organization-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Organizations API from OneRail — 1 operation(s) for organizations.
  name: OneRail Organizations API
  phrasing_intents:
  - id: getAllFilterLocations
    intent: List locations of organizations for filtering
    question: Which locations belong to my organization or other organizations?
  phrasing_ops: 1
  slug: onerail-organizations-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The OriginPickupAssociations API from OneRail — 1 operation(s) for originpickupassociations.
  name: OneRail Origin Pickup Associations API
  phrasing_intents:
  - id: getAllOriginPickupAssociations
    intent: List origin pickup associations
    question: Which origin pickup associations are configured for my organization?
  phrasing_ops: 1
  slug: onerail-originpickupassociations-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Own Fleet Vehicle API from OneRail — 4 operation(s) for own fleet vehicle.
  name: OneRail Own Fleet Vehicle API
  phrasing_intents:
  - id: getOwnFleetVehiclesByMarket
    intent: List own fleet vehicles in a market
    question: Which own fleet vehicles does my organization have in a given market?
  - id: removeOwnFleetVehicle
    intent: Remove an own fleet vehicle
    question: How do I take a vehicle off my own fleet?
  - id: getOwnFleetVehicle
    intent: Get one own fleet vehicle
    question: What are the details of a specific own fleet vehicle?
  - id: createOwnFleetVehicle
    intent: Add an own fleet vehicle
    question: How do I add a new truck to my own fleet?
  - id: updateOwnFleetVehicle
    intent: Update an own fleet vehicle
    question: Can I change the max weight or cost per mile of a vehicle?
  - id: getOwnFleetVehicles
    intent: List a freelancer's own fleet vehicles
    question: Which own fleet vehicles does a freelancer have?
  phrasing_ops: 6
  slug: onerail-own-fleet-vehicle-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Pod Rating API from OneRail — 1 operation(s) for pod rating.
  name: OneRail Pod Rating API
  phrasing_intents:
  - id: getNextPod
    intent: Get the next POD to rate
    question: What is the next POD I need to rate?
  - id: ratePod
    intent: Rate a POD
    question: How do I rate a POD as good or bad?
  phrasing_ops: 2
  slug: onerail-pod-rating-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The PowerBi API from OneRail — 1 operation(s) for powerbi.
  name: OneRail Power Bi API
  phrasing_intents:
  - id: getEmbedableReport
    intent: Get an embeddable Power BI report
    question: How do I get a Power BI report I can embed in my app?
  phrasing_ops: 1
  slug: onerail-powerbi-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Preference API from OneRail — 6 operation(s) for preference.
  name: OneRail Preference API
  phrasing_intents:
  - id: getDefault
    intent: Get the default preference object
    question: What default preference values apply to any context?
  - id: getByContextId
    intent: Get a preference record by context id
    question: How do I read a preference record for a user or location?
  - id: getDateFormat
    intent: Get a context's date format preference
    question: What date format is set for a user or location?
  - id: setDateFormat
    intent: Set a context's date format preference
    question: How do I change the date format a user sees?
  - id: getTimeFormat
    intent: Get a context's time format preference
    question: What time format is used for a user or location?
  - id: setTimeFormat
    intent: Set a context's time format preference
    question: How do I change the time format a user sees?
  - id: listTimezones
    intent: List allowed timezones
    question: Which timezones can I set a preference to?
  - id: getTimezone
    intent: Get a context's timezone preference
    question: What timezone is set for a user or location?
  phrasing_ops: 9
  slug: onerail-preference-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Product API from OneRail — 2 operation(s) for product.
  name: OneRail Product API
  phrasing_intents:
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my organization's catalog?
  - id: bulk
    intent: Bulk import products from a CSV
    question: Can I import many products at once from a CSV file?
  phrasing_ops: 2
  slug: onerail-product-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Profiler API from OneRail — 1 operation(s) for profiler.
  name: OneRail Profiler API
  phrasing_intents:
  - id: start
    intent: Start profiling a collection
    question: How do I start profiling a collection for a set number of seconds?
  phrasing_ops: 1
  slug: onerail-profiler-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Ratecards Market API from OneRail — 2 operation(s) for ratecards market.
  name: OneRail Ratecards Market API
  phrasing_intents:
  - id: createMarket
    intent: Create a new rate card market
    question: How do I create a new market for rate cards?
  - id: deleteMarket
    intent: Delete a rate card market
    question: How do I delete a market from the rate cards service?
  phrasing_ops: 2
  slug: onerail-ratecards-market-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Readiness Check API from OneRail — 1 operation(s) for readiness check.
  name: OneRail Readiness Check API
  phrasing_intents:
  - id: getReadinessCheck
    intent: Check the readiness check endpoint
    question: Is the readiness check endpoint up?
  phrasing_ops: 1
  slug: onerail-readiness-check-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Role API from OneRail — 2 operation(s) for role.
  name: OneRail Role API
  phrasing_intents:
  - id: createRole
    intent: Create a role with permissions
    question: How do I create a role for a new team in Operations Dashboard?
  - id: getRole
    intent: Get a role's record
    question: What permissions does a particular role have?
  - id: updateRole
    intent: Update a role's permissions
    question: How do I change the permissions on an existing role?
  - id: removeRole
    intent: Delete a role
    question: How do I delete a role from the role data model?
  phrasing_ops: 4
  slug: onerail-role-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Route API from OneRail — 9 operation(s) for route.
  name: OneRail Route API
  phrasing_intents:
  - id: cancelExpiredDeliveries
    intent: Revoke routes for expired deliveries
    question: How do I cancel routes for deliveries that have expired?
  - id: getRoute
    intent: Get a route by id
    question: What are the details of a specific route?
  - id: getInfoForRiskyRoute
    intent: Get risk information for a route
    question: What risks are flagged for a particular route?
  - id: getRatesWithDriversForRoute
    intent: Get external rates and drivers for a route
    question: Which carriers can handle a route and what are their rates?
  - id: getRatesWithDriversForMultipleRoutes
    intent: Get carriers and rates for several routes
    question: Can I find carriers that can handle all of several routes at once?
  - id: revokeRoute
    intent: Remove a route and its deliveries
    question: How do I delete a route and all of its deliveries?
  - id: getAllRoutes
    intent: List routes
    question: What routes exist for my organization?
  - id: createRoutes
    intent: Create new routes
    question: How do I create new routes with orders?
  phrasing_ops: 11
  slug: onerail-route-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Routes API from OneRail — 1 operation(s) for routes.
  name: OneRail Routes API
  phrasing_intents:
  - id: createRoutes
    intent: Create new orders within delivery routes
    question: How do I add new deliveries to one or more existing delivery routes?
  phrasing_ops: 1
  slug: onerail-routes-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The RouteStopNote API from OneRail — 1 operation(s) for routestopnote.
  name: OneRail Route Stop Note API
  phrasing_intents:
  - id: getAllRouteStopNotes
    intent: List notes on a route's stops
    question: What notes have been added to stops on a route?
  - id: createRouteStopNote
    intent: Add a note to a stop on a route
    question: How do I add a note to a stop on a route?
  phrasing_ops: 2
  slug: onerail-routestopnote-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Service Level Exception Conditions API from OneRail — 2 operation(s) for service level exception conditions.
  name: OneRail Service Level Exception Conditions API
  phrasing_intents:
  - id: getAllServiceLevelExceptionConditions
    intent: List service level exception conditions
    question: What conditions trigger a service level exception?
  - id: getById
    intent: Get one service level exception condition
    question: How do I look up a single service level exception condition?
  phrasing_ops: 2
  slug: onerail-service-level-exception-conditions-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Service Level Triggers API from OneRail — 3 operation(s) for service level triggers.
  name: OneRail Service Level Triggers API
  phrasing_intents:
  - id: getTriggers
    intent: List a service level's triggers
    question: What triggers are set up for a service level?
  - id: createTrigger
    intent: Add a trigger to a service level
    question: How do I add a trigger to a service level?
  - id: getTrigger
    intent: Get one trigger on a service level
    question: What time does a specific trigger on a service level fire?
  - id: updateTrigger
    intent: Update a trigger on a service level
    question: Can I change the time of a trigger on a service level?
  - id: removeTrigger
    intent: Remove a trigger from a service level
    question: How do I delete a trigger from a service level?
  phrasing_ops: 5
  slug: onerail-service-level-triggers-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Set Redis Key API from OneRail — 1 operation(s) for set redis key.
  name: OneRail Set Redis Key API
  phrasing_intents:
  - id: setPayload
    intent: Set a value in the delivery Redis cache
    question: How do I store a delivery payload in the Redis cache?
  phrasing_ops: 1
  slug: onerail-set-redis-key-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The shipmentId API from OneRail — 1 operation(s) for shipmentid.
  name: OneRail Shipment ID API
  phrasing_intents:
  - id: updateShipmentIdFromApi
    intent: Update a delivery's shipment ID
    question: How do I set the shipment ID on a delivery?
  phrasing_ops: 1
  slug: onerail-shipmentid-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Shipper Contract API from OneRail — 9 operation(s) for shipper contract.
  name: OneRail Shipper Contract API
  phrasing_intents:
  - id: createShipperContract
    intent: Create a shipper contract
    question: How do I create a contract for a shipper organization?
  - id: getShipperContract
    intent: Get a shipper contract
    question: What are the details of a shipper contract?
  - id: updateShipperContract
    intent: Update a shipper contract
    question: Can I change the description or average deliveries of a shipper contract?
  - id: removeShipperContract
    intent: Delete a shipper contract
    question: Can I delete a shipper contract?
  - id: createSla
    intent: Create an SLA for a shipper contract
    question: How do I add a service-level agreement to a shipper contract?
  - id: getSlas
    intent: List SLAs for a shipper contract
    question: Which SLAs are set on a shipper contract?
  - id: getSlaInfos
    intent: Get basic SLA info for a shipper contract
    question: Can I get just the names and IDs of a shipper contract's SLAs?
  - id: approveNotifyShipperContract
    intent: Notify approver to approve a shipper contract's SLAs
    question: How do I send a shipper contract's SLAs to an approver?
  phrasing_ops: 13
  slug: onerail-shipper-contract-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Shipper Contract SLA API from OneRail — 11 operation(s) for shipper contract sla.
  name: OneRail Shipper Contract SLA API
  phrasing_intents:
  - id: getShipperContractSla
    intent: Get a shipper contract SLA
    question: What are the pickup and delivery SLAs for a shipper contract?
  - id: updateShipperContractSla
    intent: Update a shipper contract SLA
    question: How do I change the late pickup penalty on a shipper contract SLA?
  - id: approve
    intent: Approve a shipper contract SLA
    question: How do I approve a shipper contract SLA so it can be signed?
  - id: createShipperSignature
    intent: Sign a shipper contract SLA as the shipper
    question: How does the shipper sign a contract SLA?
  - id: createOneRailSignature
    intent: Sign a shipper contract SLA as OneRail
    question: How does OneRail sign a contract SLA?
  - id: getTemplate
    intent: Get the template behind a shipper contract SLA
    question: What does the contract SLA template look like for a shipper contract?
  - id: duplicate
    intent: Duplicate a shipper contract SLA
    question: How do I copy a shipper contract SLA to create a new one?
  - id: setActiveState
    intent: Activate or deactivate a shipper contract SLA
    question: How do I activate a shipper contract SLA?
  phrasing_ops: 12
  slug: onerail-shipper-contract-sla-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Shipper Contract SLA Template API from OneRail — 6 operation(s) for shipper contract sla template.
  name: OneRail Shipper Contract SLA Template API
  phrasing_intents:
  - id: getShipperContractSlaTemplate
    intent: Get a shipper contract SLA template
    question: What delivery premium and mileage tiers are set on a shipper contract SLA template?
  - id: updateShipperContractSlaTemplate
    intent: Update a shipper contract SLA template
    question: Can I change the delivery premium on a shipper contract SLA template?
  - id: approveNotifyShipperContractSlaTemplate
    intent: Notify an approver to review a shipper SLA template
    question: How do I send a shipper contract SLA template to an approver for review?
  - id: approveShipperContractSlaTemplate
    intent: Approve a shipper contract SLA template
    question: Can an approver approve a shipper contract SLA template?
  - id: generateLPContractSla
    intent: Match LPs and generate SLA contracts
    question: How do I match eligible logistics providers to a shipper SLA template and generate contracts?
  - id: bulkApproveShipperContractSlaTemplates
    intent: Bulk approve shipper contract SLA templates
    question: Can I approve several shipper contract SLA templates at once?
  - id: bulkSendTemplates
    intent: Send shipper contract SLA templates to LPs
    question: Can I send a batch of shipper contract SLA templates to logistics providers?
  phrasing_ops: 7
  slug: onerail-shipper-contract-sla-template-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Shipping Label API from OneRail — 3 operation(s) for shipping label.
  name: OneRail Shipping Label API
  phrasing_intents:
  - id: labelInfo
    intent: Get labels for all containers of a delivery
    question: Where do I get the shipping labels for every container of a delivery?
  - id: containerLabelInfo
    intent: Get the label for one container
    question: How do I print just one container's label from a delivery?
  - id: getLabelCached
    intent: Generate labels for a delivery
    question: How do I generate shipping labels for a delivery that is already in progress?
  phrasing_ops: 3
  slug: onerail-shipping-label-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Team API from OneRail — 2 operation(s) for team.
  name: OneRail Team API
  phrasing_intents:
  - id: getAllTeams
    intent: List teams in an organization
    question: Which teams are set up in my organization?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for my organization?
  - id: getTeam
    intent: Get a team
    question: What are the details of one team?
  - id: updateTeam
    intent: Update a team
    question: How do I change a team's address or phone number?
  - id: removeTeam
    intent: Remove a team
    question: How do I delete a team?
  phrasing_ops: 5
  slug: onerail-team-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Uploads API from OneRail — 2 operation(s) for uploads.
  name: OneRail Uploads API
  phrasing_intents:
  - id: createFile
    intent: Upload an image file
    question: How do I upload an image file to the operation dashboard?
  - id: viewImage
    intent: Display an image from Azure storage
    question: How do I display an image stored in the Azure storage account?
  phrasing_ops: 2
  slug: onerail-uploads-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The User API from OneRail — 17 operation(s) for user.
  name: OneRail User API
  phrasing_intents:
  - id: authenticate
    intent: Log in and get an authentication token
    question: How do I get a bearer token to call the Onerail API?
  - id: getUserStatus
    intent: Check a driver's status
    question: Is a driver currently on duty?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to an organization?
  - id: getUser
    intent: Get a user's record
    question: What are the details of a user?
  - id: updateUser
    intent: Update a user's record
    question: How do I change a user's email or phone number?
  - id: removeUser
    intent: Delete a user
    question: How do I remove a user from the system?
  - id: welcomeEmail
    intent: Resend a user's welcome email
    question: How do I send a new welcome email to a user?
  - id: updateRoles
    intent: Update a user's roles
    question: How do I change a user's roles?
  phrasing_ops: 24
  slug: onerail-user-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Vehicle Status API from OneRail — 1 operation(s) for vehicle status.
  name: OneRail Vehicle Status API
  phrasing_intents:
  - id: getAllVehicleStatuses
    intent: Get vehicle status for a LP market
    question: Which vehicles are running on a LP market right now?
  - id: updateAll
    intent: Set vehicle status for a LP market
    question: How do I set the status of all vehicles on a LP market at once?
  phrasing_ops: 2
  slug: onerail-vehicle-status-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Visibility API from OneRail — 4 operation(s) for visibility.
  name: OneRail Visibility API
  phrasing_intents:
  - id: createVisibility
    intent: Create visibility for deliveries
    question: How do I create visibility for a batch of deliveries?
  - id: addVisibility
    intent: Add deliveries to an order's visibility
    question: How do I add deliveries to an order that already has visibility?
  - id: createVisibilityOrderFromApi
    intent: Create visibility via the v1 endpoint
    question: Can I create visibility through the v1 visibility endpoint?
  - id: addVisibilityDeliveriesToOrder
    intent: Add deliveries to an order's visibility via v1
    question: How do I add deliveries to an order's visibility with the v1 endpoint?
  phrasing_ops: 4
  slug: onerail-visibility-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The OAuth2 API from OneRail — 1 operation(s) for oauth2.
  name: OneRail O Auth2 API
  phrasing_intents:
  - id: issueToken
    intent: Request an OAuth2 access token
    question: How do I get an access token for the OneRail Delivery Cloud?
  phrasing_ops: 1
  slug: onerail-oauth2-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Delivery Note API from OneRail — 3 operation(s) for delivery note.
  name: OneRail Delivery Note API
  phrasing_intents:
  - id: createDeliveryNote
    intent: Add a note to a delivery
    question: How do I leave a note on a delivery?
  - id: updateDeliveryNote
    intent: Edit a delivery note
    question: Can I change the text of a note on a delivery?
  - id: removeDeliveryNote
    intent: Delete a delivery note
    question: How do I delete a note from a delivery?
  - id: getAllDeliveryNotes
    intent: List notes on a delivery
    question: What notes have been left on a delivery?
  phrasing_ops: 4
  slug: onerail-delivery-note-api
- baseURL: https://onerail-delivery-api-prod.azurewebsites.net
  baseurl_source: declared
  description: The Health Check API from OneRail — 1 operation(s) for health check.
  name: OneRail Health Check API
  phrasing_intents:
  - id: healthCheck
    intent: Check the service is up
    question: Is the Onerail service up right now?
  phrasing_ops: 1
  slug: onerail-health-check-api
artifact_total: 162
asyncapis:
- description: ''
  name: Onerail Delivery Events Webhooks
  slug: onerail-delivery-events-webhooks
collections:
- collection_type: open
  name: OneRail Operation Dashboard Api Auth API
  slug: open-onerail-api-auth-api
- collection_type: open
  name: OneRail Delivery Cloud - Delivery Assets API
  slug: open-onerail-assets-api
- collection_type: open
  name: OneRail Operation Dashboard Associated Location API
  slug: open-onerail-associatedlocation-api
- collection_type: open
  name: OneRail Operation Dashboard Authentication API
  slug: open-onerail-authentication-api
- collection_type: open
  name: OneRail Operation Dashboard Blob Storage API API
  slug: open-onerail-blob-storage-api-api
- collection_type: open
  name: OneRail Operation Dashboard Box API
  slug: open-onerail-box-api
- collection_type: open
  name: OneRail Operation Dashboard Bulk Approve SLA Template API
  slug: open-onerail-bulk-approve-sla-template-api
- collection_type: open
  name: OneRail Operation Dashboard Bulk Send SLA Template API
  slug: open-onerail-bulk-send-sla-template-api
- collection_type: open
  name: OneRail Operation Dashboard Bulk Uploads API
  slug: open-onerail-bulk-uploads-api
- collection_type: open
  name: OneRail Operation Dashboard Cancellation Reason API
  slug: open-onerail-cancellation-reason-api
- collection_type: open
  name: OneRail Operation Dashboard Carrier API
  slug: open-onerail-carrier-api
- collection_type: open
  name: OneRail Operation Dashboard Client Users API
  slug: open-onerail-client-users-api
- collection_type: open
  name: OneRail Operation Dashboard Control Tower API
  slug: open-onerail-controltower-api
- collection_type: open
  name: OneRail Operation Dashboard Cost API
  slug: open-onerail-cost-api
- collection_type: open
  name: OneRail Operation Dashboard Decision Weight API
  slug: open-onerail-decision-weight-api
- collection_type: open
  name: OneRail Operation Dashboard Decision Weight Default API
  slug: open-onerail-decision-weight-default-api
- collection_type: open
  name: OneRail Delivery Cloud - Delivery API
  slug: open-onerail-delivery-api
- collection_type: open
  name: OneRail Operation Dashboard Delivery Attempt API
  slug: open-onerail-delivery-attempt-api
- collection_type: open
  name: OneRail Operation Dashboard Delivery Exception API
  slug: open-onerail-delivery-exception-api
- collection_type: open
  name: OneRail Operation Dashboard Delivery Rating API
  slug: open-onerail-delivery-rating-api
- collection_type: open
  name: OneRail Operation Dashboard Delivery Note API
  slug: open-onerail-deliverynote-api
- collection_type: open
  name: OneRail Operation Dashboard Delivery Notification Statuses API
  slug: open-onerail-deliverynotificationstatuses-api
- collection_type: open
  name: OneRail Operation Dashboard Delivery Viewing API
  slug: open-onerail-deliveryviewing-api
- collection_type: open
  name: OneRail Operation Dashboard Dispatch Platform API
  slug: open-onerail-dispatch-platform-api
- collection_type: open
  name: OneRail Operation Dashboard Dispatch Platform Setting API
  slug: open-onerail-dispatch-platform-setting-api
- collection_type: open
  name: OneRail Operation Dashboard DOBO API
  slug: open-onerail-dobo-api
- collection_type: open
  name: OneRail Delivery Cloud - Delivery Documents API
  slug: open-onerail-documents-api
- collection_type: open
  name: OneRail Operation Dashboard Drivers API
  slug: open-onerail-drivers-api
- collection_type: open
  name: OneRail Operation Dashboard Dynamic Routing Config API
  slug: open-onerail-dynamicroutingconfig-api
- collection_type: open
  name: OneRail Operation Dashboard Exception Alert API
  slug: open-onerail-exception-alert-api
- collection_type: open
  name: OneRail Operation Dashboard File Type API
  slug: open-onerail-file-type-api
- collection_type: open
  name: OneRail Operation Dashboard Fleet Assets API
  slug: open-onerail-fleet-assets-api
- collection_type: open
  name: OneRail Operation Dashboard Freight Audit & Pay API
  slug: open-onerail-freight-audit-pay-api
- collection_type: open
  name: Onerail Health Check API
  slug: open-onerail-healthcheck-api
- collection_type: open
  name: OneRail Operation Dashboard Holiday API
  slug: open-onerail-holiday-api
- collection_type: open
  name: Onerail Home API
  slug: open-onerail-home-api
- collection_type: open
  name: OneRail Operation Dashboard Location API
  slug: open-onerail-location-api
- collection_type: open
  name: OneRail Operation Dashboard Locations API
  slug: open-onerail-locations-api
- collection_type: open
  name: OneRail Operation Dashboard LP Contract SLA API
  slug: open-onerail-lp-contract-sla-api
- collection_type: open
  name: OneRail Operation Dashboard LP Market API
  slug: open-onerail-lp-market-api
- collection_type: open
  name: OneRail Operation Dashboard LP Self Onboarding API
  slug: open-onerail-lp-self-onboarding-api
- collection_type: open
  name: OneRail Operation Dashboard Lp Configuration API
  slug: open-onerail-lpconfiguration-api
- collection_type: open
  name: Onerail Manifest API
  slug: open-onerail-manifest-api
- collection_type: open
  name: OneRail Operation Dashboard Market Modifier API
  slug: open-onerail-market-modifier-api
- collection_type: open
  name: OneRail Operation Dashboard Mem Watch API
  slug: open-onerail-memwatch-api
- collection_type: open
  name: OneRail Delivery Cloud - Delivery O Auth2 API
  slug: open-onerail-oauth2-api
- collection_type: open
  name: OneRail Operation Dashboard
  slug: open-onerail-operations-api
- collection_type: open
  name: Onerail Order API
  slug: open-onerail-order-api
- collection_type: open
  name: OneRail Operation Dashboard Organization API
  slug: open-onerail-organization-api
- collection_type: open
  name: OneRail Operation Dashboard Organizations API
  slug: open-onerail-organizations-api
- collection_type: open
  name: OneRail Operation Dashboard Origin Pickup Associations API
  slug: open-onerail-originpickupassociations-api
- collection_type: open
  name: OneRail Operation Dashboard Own Fleet Vehicle API
  slug: open-onerail-own-fleet-vehicle-api
- collection_type: open
  name: OneRail Operation Dashboard Pod Rating API
  slug: open-onerail-pod-rating-api
- collection_type: open
  name: OneRail Operation Dashboard Power Bi API
  slug: open-onerail-powerbi-api
- collection_type: open
  name: OneRail Operation Dashboard Preference API
  slug: open-onerail-preference-api
- collection_type: open
  name: OneRail Operation Dashboard Product API
  slug: open-onerail-product-api
- collection_type: open
  name: OneRail Operation Dashboard Profiler API
  slug: open-onerail-profiler-api
- collection_type: open
  name: OneRail Operation Dashboard Ratecards Market API
  slug: open-onerail-ratecards-market-api
- collection_type: open
  name: OneRail Operation Dashboard Readiness Check API
  slug: open-onerail-readiness-check-api
- collection_type: open
  name: OneRail Operation Dashboard Role API
  slug: open-onerail-role-api
- collection_type: open
  name: OneRail Operation Dashboard Route API
  slug: open-onerail-route-api
- collection_type: open
  name: OneRail Delivery Cloud - Delivery Routes API
  slug: open-onerail-routes-api
- collection_type: open
  name: OneRail Operation Dashboard Route Stop Note API
  slug: open-onerail-routestopnote-api
- collection_type: open
  name: OneRail Operation Dashboard Service Level Exception Conditions API
  slug: open-onerail-service-level-exception-conditions-api
- collection_type: open
  name: OneRail Operation Dashboard Service Level Triggers API
  slug: open-onerail-service-level-triggers-api
- collection_type: open
  name: OneRail Delivery Cloud - Delivery Set Redis Key API
  slug: open-onerail-set-redis-key-api
- collection_type: open
  name: OneRail Operation Dashboard Shipment ID API
  slug: open-onerail-shipmentid-api
- collection_type: open
  name: OneRail Operation Dashboard Shipper Contract API
  slug: open-onerail-shipper-contract-api
- collection_type: open
  name: OneRail Operation Dashboard Shipper Contract SLA API
  slug: open-onerail-shipper-contract-sla-api
- collection_type: open
  name: OneRail Operation Dashboard Shipper Contract SLA Template API
  slug: open-onerail-shipper-contract-sla-template-api
- collection_type: open
  name: OneRail Delivery Cloud - Delivery Shipping Label API
  slug: open-onerail-shipping-label-api
- collection_type: open
  name: OneRail Operation Dashboard Team API
  slug: open-onerail-team-api
- collection_type: open
  name: OneRail Operation Dashboard Uploads API
  slug: open-onerail-uploads-api
- collection_type: open
  name: Onerail User API
  slug: open-onerail-user-api
- collection_type: open
  name: OneRail Operation Dashboard Vehicle Status API
  slug: open-onerail-vehicle-status-api
- collection_type: open
  name: Onerail Visibility API
  slug: open-onerail-visibility-api
common:
- group: other
  href: https://artifacts.apis.io/onerail/capabilities/onerail-capability-edges.yml
  title: OneRail Business Capability Map
  type: CapabilityMap
  url: capabilities/onerail-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/onerail/agentic-access/onerail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onerail-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.onerail.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.onerail.io/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://developer.onerail.io/hc/en-us/categories/50712147847067-Developer-Hub
- group: docs
  title: ''
  type: APIReference
  url: https://developer.onerail.io/hc/en-us/articles/50724541394971-Getting-Started-with-Delivery-API
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.onerail.io/hc/en-us/articles/50724541394971-Getting-Started-with-Delivery-API
- group: operate
  title: ''
  type: Support
  url: https://knowledge.onerail.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.onerail.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.onerail.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onerail.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onerail.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.onerail.com/ai/data-privacy-security/
- group: auth
  href: https://artifacts.apis.io/onerail/security/onerail-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onerail-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://onerail.cronitorstatus.com
- group: auth
  href: https://artifacts.apis.io/onerail/authentication/onerail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onerail-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onerail/scopes/onerail-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onerail-scopes.yml
- group: auth
  href: https://artifacts.apis.io/onerail/security/onerail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onerail-domain-security.yml
- group: design
  href: https://artifacts.apis.io/onerail/conventions/onerail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onerail-conventions.yml
- group: design
  href: https://artifacts.apis.io/onerail/conventions/onerail-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/onerail-conventions.yml
- group: start
  href: https://artifacts.apis.io/onerail/sandbox/onerail-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/onerail-sandbox.yml
- group: design
  href: https://artifacts.apis.io/onerail/errors/onerail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onerail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onerail/lifecycle/onerail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onerail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onerail/conformance/onerail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onerail-conformance.yml
- group: design
  href: https://artifacts.apis.io/onerail/data-model/onerail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onerail-data-model.yml
- group: agent
  href: https://artifacts.apis.io/onerail/well-known/onerail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onerail-well-known.yml
- group: design
  href: https://artifacts.apis.io/onerail/asyncapi/onerail-delivery-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/onerail-delivery-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/onerail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/onerail/llms/onerail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onerail-llms.txt
- group: commercial
  href: https://artifacts.apis.io/onerail/terms/onerail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onerail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onerail/privacy/onerail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onerail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onerail/compliance/onerail-compliance.yml
  title: ''
  type: Attestations
  url: compliance/onerail-compliance.yml
- group: other
  href: https://artifacts.apis.io/onerail/eligibility/onerail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onerail-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onerail/ai-preferences/onerail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onerail-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onerail/data-license/onerail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onerail-data-license.yml
created: '2026-08-02'
description: OneRail is an Orlando, Florida based last-mile delivery orchestration company whose OmniPoint platform unifies fragmented delivery ecosystems into a single decisioning and execution layer for enterprise shippers. The platform rate-shops and dispatches orders across a courier marketplace of 1,000+ connected carriers and 12M+ drivers, optimizes multi-stop routes for internal fleets under vehicle-capacity, market-hours and appointment-window constraints, and streams delivery events back to the shipper for end-to-end visibility and proof of delivery. Developers integrate through two documented REST surfaces published from the OneRail Developer Hub - the Delivery API (order creation, rate shopping, partial updates, cancellation, shipping labels, routes, and visibility-only tracking for shipments fulfilled outside the OneRail network) and the Operations API (organizations, locations, users, markets, fleet assets, contracts, SLAs, and API credentials). Both are authenticated with an
  organization App ID / API Key header pair, and delivery status changes are pushed to shipper-configured webhook endpoints. OneRail is embedded in the IBM Sterling Order Management and Fulfillment Suite and in SAP environments, and serves wholesale, retail, automotive, pharma, industrial, grocery, furniture, and food and beverage shippers.
image: https://www.onerail.com/wp-content/themes/customtheme/images/logo.png
layout: provider
modified: '2026-09-16'
name: OneRail
nav: Providers
network: true
overview: 'OneRail publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 75 APIs, including Delivery API, Api Auth API, Assets API, and 72 more. Tagged areas include Last Mile Delivery, Delivery Orchestration, Logistics, Supply Chain, and Route Optimization.


  The OneRail catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OneRail''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 28 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: OneRail API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 15
  slug: onerail-rules
scopes:
- name: OneRail Scopes
  scope_count: 0
  slug: onerail-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.2
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 45.8
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 75
    mcp: derived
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
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/onerail/onerail-2026-08-07T190340.png
security:
- kind: authentication
  name: OneRail Authentication
  slug: onerail-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: OneRail Domain Security
  slug: onerail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OneRail Trust Center
  slug: onerail-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, GDPR
skill_count: 4
skills:
- name: Rate shop a delivery and dispatch it through the OneRail network
  slug: onerail-rate-shop-and-dispatch
  url: https://artifacts.apis.io/onerail/skills/onerail-rate-shop-and-dispatch.md
- name: Build and optimize a multi-stop route for an internal fleet
  slug: onerail-route-internal-fleet
  url: https://artifacts.apis.io/onerail/skills/onerail-route-internal-fleet.md
- name: Receive and interpret OneRail delivery events
  slug: onerail-track-delivery-events
  url: https://artifacts.apis.io/onerail/skills/onerail-track-delivery-events.md
- name: Track a shipment fulfilled outside the OneRail network
  slug: onerail-visibility-only-tracking
  url: https://artifacts.apis.io/onerail/skills/onerail-visibility-only-tracking.md
slug: onerail
tags:
- Last Mile Delivery
- Delivery Orchestration
- Logistics
- Supply Chain
- Route Optimization
- Courier Network
- Shipping
- Fleet Management
- Transportation
- Order Management
- Webhook
- Final Mile
- Delivery
website: https://www.onerail.com/
---
