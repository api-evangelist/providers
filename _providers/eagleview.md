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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 7
  name: EagleView Agentic Access
  operation_count: 104
  slug: eagleview-agentic-access
  summary_line: 104 operations · 52 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sandbox.apicenter.eagleview.com
  baseurl_source: declared
  description: Occasionally, a report will need to be adjusted by the customer before it can continue processing. This could be due to a necessary upgrade/downgrade due to the image quality available.
  name: EagleView Order Adjustments API
  phrasing_intents:
  - id: POST/v2/Report/UpdateReportAddress
    intent: Update a report's address
    question: How do I fix the address on a report that's waiting on the customer?
  - id: POST/v2/Report/ApproveReportTypeChange
    intent: Approve a report type change
    question: How do I accept a change in report type because imagery is available?
  - id: POST/v2/Report/DenyReportTypeChange
    intent: Deny a report type change
    question: How do I reject a change in report type due to imagery?
  - id: POST/v2/Report/CloseReport
    intent: Close a report
    question: How do I stop processing on a report that's not done yet?
  phrasing_ops: 4
  slug: eagleview-order-adjustments-api
- baseURL: https://sandbox.apicenter.eagleview.com
  baseurl_source: declared
  description: Once the report has been created in the Ordering stage, it is possible to query the status of the order via Order Status API methods.
  name: EagleView Order Status API
  phrasing_intents:
  - id: GET/v3/Report/GetReport
    intent: Get one roof report's status and totals
    question: Has my roof report been processed yet?
  - id: POST/v3/Report/GetReports
    intent: Search my roof reports
    question: Which of my roof reports are still in progress?
  - id: GET/OrderStatusUpdate
    intent: Receive a roof order status update
    question: How do I get notified when a roof order changes status?
  - id: GET/NeedToId
    intent: Notify me when a report is NPA
    question: What happens if a roof report is not parcel accurate?
  - id: GET/v1/reports/{reportId}/structure-waste-measurements
    intent: Get suggested waste factors per structure
    question: What waste factor should I use for each structure on a report?
  phrasing_ops: 5
  slug: eagleview-order-status-api
- baseURL: https://sandbox.apicenter.eagleview.com
  baseurl_source: declared
  description: The EagleView ordering process offers many API methods which allow for varying degrees of customization. Ordering is the first step in the EagleView structure measurement process, as it kickstarts the
  name: EagleView Ordering API
  phrasing_intents:
  - id: GET/v2/Product/GetAvailableProducts
    intent: List products available to my account
    question: Which products can I order with my account?
  - id: POST/v2/Order/PriceOrder
    intent: Price an order before placing it
    question: How much will an order cost before I place it?
  - id: POST/v2/Order/PlaceOrder
    intent: Place an order
    question: How do I actually place an order for my reports?
  - id: GET/v3/Order/GetAccountDetails
    intent: Check my account billing
    question: Does my account have billing set up?
  - id: POST/v1/Product/SolarProductAvailability
    intent: Check imagery availability for solar products
    question: Can EagleView process a solar product for a given address?
  - id: GET/v2/Product/GetReportUpgradeProducts
    intent: List products a report can be upgraded to
    question: Which products can I upgrade a report to?
  - id: POST/v2/Order/PlaceUpgradeOrder
    intent: Upgrade a report to a premium product
    question: How do I upgrade a report to a premium product?
  phrasing_ops: 7
  slug: eagleview-ordering-api
- baseURL: https://sandbox.apicenter.eagleview.com
  baseurl_source: declared
  description: Once a report has completed processing, it is possible to retrieve it via Retrieving Files API methods.
  name: EagleView Retrieving Files API
  phrasing_intents:
  - id: GET/v1/File/GetReportFile
    intent: Get a generated report file
    question: How do I download a PDF report file we ordered?
  - id: GET/v1/File/GetReportFileAnyFormat
    intent: Get a report file in any format
    question: Can I fetch any format of a report file as long as it exists?
  - id: POST/FileDelivery
    intent: Receive delivered order files at a webhook
    question: How do I receive completed order files at my webhook endpoint?
  - id: GET/FileDeliveryConfirmation
    intent: Confirm files were delivered for an order
    question: How do I confirm all files were delivered for an order?
  - id: GET/v3/Report/{reportId}/file-links
    intent: Get download links for a report
    question: Where do I get download links for a completed report?
  phrasing_ops: 5
  slug: eagleview-retrieving-files-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: Find images and their corresponding metadata.
  name: EagleView Discovery API
  phrasing_intents:
  - id: SearchOrthomosaicImageryV3
    intent: Search orthomosaic images
    question: Which orthomosaic images cover a location?
  - id: GetLocationImageryV3
    intent: Rank oblique and ortho images for a location
    question: Which oblique and ortho images are available at a specific location, best first?
  phrasing_ops: 2
  slug: eagleview-discovery-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The EviwAPI API from EagleView — 2 operation(s) for eviwapi.
  name: EagleView Eviw API
  phrasing_intents:
  - id: GetImageAtLocationV3
    intent: Get a cropped image portion by center or area
    question: How do I pull a cropped section of an image from its center point?
  - id: GetTileV3
    intent: Get a 256x256 tile of an image
    question: How do I fetch a single 256x256 tile of an image?
  phrasing_ops: 2
  slug: eagleview-eviwapi-api
- baseURL: https://apicenter.eagleview.com
  baseurl_source: declared
  description: TrueDesign's Export APIs allow you to retrieve data, images, reports, and CAD files from your design.
  name: EagleView Exports API
  phrasing_intents:
  - id: GET/solar/v1/truedesign/systemOverview
    intent: Get a solar system's design overview
    question: What is the annual AC production and module count of a solar system?
  - id: GET/solar/v1/truedesign/systemProduction
    intent: Get solar system production over time
    question: How much AC power did a solar system produce each month last year?
  - id: GET/solar/v1/truedesign/systemExport
    intent: Download a solar design file
    question: Can I download the TrueDesign PDF for a solar system?
  - id: GET/solar/v1/truedesign/systemImage
    intent: Get solar design images with or without layout
    question: Can I get ortho imagery of a solar system with the design layout?
  - id: get_api_models_owner_project_model_exports_exportId
    intent: Get a model export's status and download URL
    question: Is my model export finished and where is the download link?
  - id: delete_api_models_owner_project_model_exports_exportId
    intent: Cancel or delete a model export
    question: Can I cancel a model export that is still running?
  - id: get_api_models_owner_project_model_exports
    intent: List a model's export jobs
    question: Which exports have been run for a model?
  - id: post_api_models_owner_project_model_exports
    intent: Export a trained model to another format
    question: How do I convert a trained model to TensorRT for deployment?
  phrasing_ops: 8
  slug: eagleview-exports-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The GetCapabilities request is the starting point for a client. It returns information about the WMTS service parameters. By default, a GetCapabilities request will return a “Latest” basemap layer, “L
  name: EagleView Get Capabilities API
  phrasing_intents:
  - id: GET/imagery/wmts/v1/visual/capabilities.xml
    intent: Get WMTS capabilities for orthomosaic imagery (v1)
    question: What orthomosaic layers are available for a given capture date range?
  - id: GetCapabilitiesV2
    intent: Get WMTS capabilities for orthomosaic imagery (v2)
    question: Which orthomosaic layers exist for a given bounding box?
  phrasing_ops: 2
  slug: eagleview-get-capabilities-api
- baseURL: https://apicenter.eagleview.com
  baseurl_source: declared
  description: When EagleView has pre-processed an address the customer will receive a full response in real time.
  name: EagleView Get Property Data API
  phrasing_intents:
  - id: GET/property/v1/attributes
    intent: Get property data for an address
    question: How do I get property data for a house by its address?
  phrasing_ops: 1
  slug: eagleview-get-property-data-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Get Property Data (Bulk) API from EagleView — 1 operation(s) for get property data (bulk).
  name: EagleView Get Property Data (Bulk) API
  phrasing_intents:
  - id: GET/property/v2/batch/result/{batchId}
    intent: Check a bulk property data request
    question: Has my batch request for property data finished?
  phrasing_ops: 1
  slug: eagleview-get-property-data-bulk-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Get Property Summary Data API from EagleView — 1 operation(s) for get property summary data.
  name: EagleView Get Property Summary Data API
  phrasing_intents:
  - id: GET/property-summary/v2/result/{requestId}
    intent: Check a property data request
    question: Has my property data request finished processing?
  phrasing_ops: 1
  slug: eagleview-get-property-summary-data-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Get Property Summary Data (Bulk) API from EagleView — 1 operation(s) for get property summary data (bulk).
  name: EagleView Get Property Summary Data (Bulk) API
  phrasing_intents:
  - id: GET/property-summary/v2/batch/result/{batchId}
    intent: Check a bulk property summary batch
    question: Has my bulk request for property summary data finished?
  phrasing_ops: 1
  slug: eagleview-get-property-summary-data-bulk-api
- baseURL: https://apicenter.eagleview.com
  baseurl_source: declared
  description: The GET /property/v1/attributes/request/{requestId} endpoint allows the customer to check the status of a property data request and retrieve the complete dataset once it's ready. This endpoint will be
  name: EagleView Get Request Status API
  phrasing_intents:
  - id: GET/v1/attributes/request/{requestId}
    intent: Check a property data request
    question: Has my property data request finished?
  phrasing_ops: 1
  slug: eagleview-get-request-status-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Get Results API from EagleView — 1 operation(s) for get results.
  name: EagleView Get Results API
  phrasing_intents:
  - id: GET/v2/attributes/request/{requestId}
    intent: Check a property data request
    question: Has my property data request finished processing?
  phrasing_ops: 1
  slug: eagleview-get-results-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: Using the service parameters returned by the GetCapabilities request, the client can utilise the GetTile request to retrieve a 256x256px slippy-map aligned tile.
  name: EagleView Get Tile API
  phrasing_intents:
  - id: GET/imagery/wmts/v1/visual/tile/*
    intent: Get a visual tile from the v1 imagery WMTS
    question: How do I fetch a 256x256 visual tile from the older imagery WMTS v1?
  - id: GetTileV2
    intent: Get a visual tile with a datum and epoch
    question: How do I get a visual tile aligned to a specific datum and epoch?
  phrasing_ops: 2
  slug: eagleview-gettile-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Image Retrieval API from EagleView — 1 operation(s) for image retrieval.
  name: EagleView Image Retrieval API
  phrasing_intents:
  - id: GET/property/v2/image/{imageToken}
    intent: Download a property image by ID
    question: How do I download a property image when I have its image token?
  phrasing_ops: 1
  slug: eagleview-image-retrieval-api
- baseURL: https://apicenter.eagleview.com
  baseurl_source: declared
  description: TrueDesign is an iFrame application and this API will allow you to initialize your session with varying degrees of customization.
  name: EagleView Launch API
  phrasing_intents:
  - id: POST/solar/v1/truedesign/init
    intent: Initialize a TrueDesign session
    question: How do I open the TrueDesign solar design session for an order?
  phrasing_ops: 1
  slug: eagleview-launch-api
- baseURL: https://api.opper.ai
  baseurl_source: declared
  description: Programmatic project and API-key management. Authenticates with an `op-mak-…` management token; available on the control_plane and enterprise plans.
  name: EagleView Management API
  phrasing_intents:
  - id: callManagementMCP
    intent: Call the Model Context Protocol endpoint
    question: How do I send an MCP request to the management API over Model Context Protocol?
  - id: listManagementControlRules
    intent: List control rules
    question: Which control rules apply to my project or function?
  - id: createManagementControlRule
    intent: Create a control rule
    question: How do I create a new control rule for a function or project?
  - id: deleteManagementControlRule
    intent: Delete a control rule
    question: How do I stop enforcing a control rule without deleting it?
  - id: updateManagementControlRule
    intent: Update a control rule
    question: Can I rename an existing control rule?
  - id: listManagementDynamicRoutes
    intent: List dynamic routing routes
    question: Which dynamic routes exist in my organization?
  - id: createManagementDynamicRoute
    intent: Create a dynamic route draft
    question: How do I create a new dynamic route without deploying it right away?
  - id: deleteManagementDynamicRoute
    intent: Delete a dynamic route
    question: How do I delete a dynamic route so it stops being invoked?
  phrasing_ops: 37
  slug: eagleview-management-api
- baseURL: https://apicenter.eagleview.com
  baseurl_source: declared
  description: The OAuth2 API from EagleView — 3 operation(s) for oauth2.
  name: EagleView O Auth2 API
  phrasing_intents:
  - id: GET/oauth2/v1/authorize
    intent: Start the OAuth authorization code flow
    question: How do I get an authorization code for my client app?
  - id: POST/oauth2/v1/token
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  - id: POST/oauth2/v1/revoke
    intent: Invalidate a refresh token
    question: How do I revoke a refresh token?
  phrasing_ops: 3
  slug: eagleview-oauth2-api
- baseURL: https://apicenter.eagleview.com
  baseurl_source: declared
  description: TrueDesign's Optimization APIs enables you to access current System Details based on the PV layout and make changes like adjusting to production (kWh) offsets, system size (kW), module count (#), or m
  name: EagleView Optimization API
  phrasing_intents:
  - id: PUT/solar/v1/truedesign/systemMaxLayout
    intent: Max out the module layout for a report version
    question: How do I fill the roof with modules for a single structure?
  - id: GET/solar/v1/truedesign/systemOptimize
    intent: Get system details for a report version
    question: What is the annual AC production of a system in a report?
  - id: PUT/solar/v1/truedesign/systemOptimize
    intent: Apply system filters to a report version
    question: How do I increase a system's module count or DC size?
  phrasing_ops: 3
  slug: eagleview-optimization-api
- baseURL: https://apicenter.eagleview.com
  baseurl_source: declared
  description: 'The Product Availability API allows you to check to see if Eagleview has the required imagery to process one or more Solar Products. This process only checks if imagery is available and only after an '
  name: EagleView Product Availability API
  phrasing_intents:
  - id: POST/solar/v1/truedesign/productAvailability/available
    intent: Check which solar products are available for an address
    question: Can I check whether EagleView has imagery for a specific solar product at an address?
  phrasing_ops: 1
  slug: eagleview-product-availability-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Request Property Data API from EagleView — 1 operation(s) for request property data.
  name: EagleView Request Property Data API
  phrasing_intents:
  - id: POST/property/v2/request
    intent: Request property data by address or coordinates
    question: How do I get property data for a house when I only have its address?
  phrasing_ops: 1
  slug: eagleview-request-property-data-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Request Property Data (Bulk) API from EagleView — 1 operation(s) for request property data (bulk).
  name: EagleView Request Property Data (Bulk) API
  phrasing_intents:
  - id: POST/property/v2/batch/request
    intent: Request property data for many addresses at once
    question: How do I request aerial data for a whole list of addresses in one batch?
  phrasing_ops: 1
  slug: eagleview-request-property-data-bulk-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Request Property Summary Data API from EagleView — 1 operation(s) for request property summary data.
  name: EagleView Request Property Summary Data API
  phrasing_intents:
  - id: POST/property-summary/v2/request
    intent: Request a property summary
    question: How do I get a summary of a property's condition from its address?
  phrasing_ops: 1
  slug: eagleview-request-property-summary-data-api
- baseURL: https://apis.eagleview.com
  baseurl_source: declared
  description: The Request Property Summary Data (Bulk) API from EagleView — 1 operation(s) for request property summary data (bulk).
  name: EagleView Request Property Summary Data (Bulk) API
  phrasing_intents:
  - id: POST/property-summary/v2/batch/request
    intent: Request property summary data for many properties
    question: How do I get property summary data for a whole list of addresses at once?
  phrasing_ops: 1
  slug: eagleview-request-property-summary-data-bulk-api
- baseURL: https://apicenter.eagleview.com
  baseurl_source: declared
  description: Truedesign's Roof API allows you to retrieve roof summary data and control facets (mounting planes) that can support design.
  name: EagleView Roof API
  phrasing_intents:
  - id: PUT/solar/v1/truedesign/systemRoof
    intent: Enable or disable facets on a TrueDesign roof
    question: How do I turn off a mounting plane on a TrueDesign roof?
  - id: GET/solar/v1/truedesign/systemRoof
    intent: Get roof measurement data for a TrueDesign order
    question: How do I get roof measurements for a TrueDesign solar order?
  phrasing_ops: 2
  slug: eagleview-roof-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Settings API from EagleView — 6 operation(s) for settings.
  name: EagleView Settings API
  phrasing_intents:
  - id: getUser
    intent: Get an agency client's settings
    question: How do I see the settings of one agency client?
  - id: updateUser
    intent: Update an agency client's settings
    question: How do I change an agency client's name or language?
  - id: sendTestMail_1
    intent: Activate an agency client
    question: How do I activate an agency client with a token and password?
  - id: updateUserCredentials
    intent: Change an agency client's password
    question: How do I reset an agency client's password?
  - id: findAllPayments
    intent: List all payments
    question: Which payments have been made across all users?
  - id: resendEmailVerificationCode
    intent: Resend an email verification code
    question: How do I resend the email verification code for a user?
  - id: GET/solar/v1/truedesign/systemPreset
    intent: Get a solar design preset
    question: What preset settings are applied to a solar design report?
  - id: POST/solar/v1/truedesign/systemPreset
    intent: Create or update a solar design preset
    question: How do I save custom preset settings for a solar design report?
  phrasing_ops: 9
  slug: eagleview-settings-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/eagleview/capabilities/eagleview-capability-edges.yml
  title: EagleView Business Capability Map
  type: CapabilityMap
  url: capabilities/eagleview-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eagleview/agentic-access/eagleview-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eagleview-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/eagleview/rate-limits/eagleview-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eagleview-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eagleview/plans/eagleview-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eagleview-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eagleview/rules/eagleview-rules.yml
  title: ''
  type: Spectral
  url: rules/eagleview-rules.yml
- group: design
  href: https://artifacts.apis.io/eagleview/vocabulary/eagleview-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eagleview-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eagleview/data-model/eagleview-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eagleview-data-model.yml
- group: design
  href: https://artifacts.apis.io/eagleview/conventions/eagleview-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eagleview-conventions.yml
- group: start
  href: https://artifacts.apis.io/eagleview/sandbox/eagleview-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eagleview-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/eagleview/authentication/eagleview-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eagleview-authentication.yml
- group: design
  href: https://artifacts.apis.io/eagleview/errors/eagleview-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eagleview-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eagleview/conformance/eagleview-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eagleview-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eagleview/llms/eagleview-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eagleview-llms.txt
- group: other
  href: https://artifacts.apis.io/eagleview/hosts/eagleview-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eagleview-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eagleview.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eagleview.com/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://www.eagleview.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.eagleview.com/leadership/
- group: auth
  href: https://artifacts.apis.io/eagleview/security/eagleview-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eagleview-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eagleview.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.eagleview.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.eagleview.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eagleview.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.eagleview.com/blogs/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.eagleview.com/help-center/
- group: commercial
  href: https://artifacts.apis.io/eagleview/terms/eagleview-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eagleview-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eagleview/privacy/eagleview-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eagleview-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eagleview/eligibility/eagleview-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eagleview-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eagleview/ai-preferences/eagleview-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eagleview-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eagleview/data-license/eagleview-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eagleview-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.eagleview.com/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: EagleView provides geospatial intelligence, aerial imagery, and data solutions for property intelligence. Their platform offers high‑resolution aerial imagery, 3D models, property reports, and AI‑driven analytics for residential, commercial, and government customers. EagleView serves industries such as roofing, solar, insurance, utilities, and emergency management, delivering actionable insights through cloud‑based applications and APIs.
finops:
- has_sources: true
  method: derived
  name: EagleView Finops
  primary_unit: subscription
  service_category: ''
  slug: eagleview-finops
  template: false
image: https://www.eagleview.com/wp-content/uploads/2025/06/EV-Opengraph-Thumbnail-Logo.png
layout: provider
modified: '2026-10-13'
name: EagleView
nav: Providers
network: true
overview: 'EagleView publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Order Adjustments API, Order Status API, Ordering API, and 24 more. Tagged areas include Geospatial, Aerial Imagery, Data Analytics, Real Estate, and Insurance.


  The EagleView catalog on APIs.io includes 1 Spectral governance ruleset.


  EagleView''s developer surface includes sandbox, authentication, API reference, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: EagleView Plans Pricing
  plan_count: 24
  slug: eagleview-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: EagleView Rate Limits
  slug: eagleview-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: EagleView API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: eagleview-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.71
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 54.6
    developer_ergonomics: 25.6
    discoverability: 76.8
    operational_transparency: 19.0
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/eagleview/eagleview-2026-11-03T131200.png
security:
- kind: authentication
  name: EagleView Authentication
  slug: eagleview-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EagleView Domain Security
  slug: eagleview-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eagleview
tags:
- Geospatial
- Aerial Imagery
- Data Analytics
- Real Estate
- Insurance
website: https://www.eagleview.com/
---
