---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Cox Automotive Agentic Access
  operation_count: 100
  slug: cox-automotive-agentic-access
  summary_line: 100 operations · 24 acting
api_count: 5
apis:
- description: 'Manheim''s third-party integration surface — a suite of hypermedia (href-linked) JSON REST APIs over the wholesale vehicle remarketing lifecycle: auction locations, inventory units and consignments, ma'
  name: Manheim Hypermedia API Suite
  slug: manheim
- description: Publish/subscribe business-event notification service for the Manheim auction lifecycle. Consumers register a subscriber, create subscriptions with resource, type, text (VIN) or richFilter criteria, a
  name: Manheim Event Notifications
  slug: manheim-events
- description: The company-wide API storefront and integration platform fronting Cox Automotive's partner APIs — Dealertrack credit application, registration and titling, DealXG and Deal Push, Eventer publishing, MM
  name: Cox Automotive Integration Platform (API Storefront)
  slug: integration-platform
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The ApplyConfiguration API from Cox Automotive — 1 operation(s) for applyconfiguration.
  name: Cox Automotive Apply Configuration API
  phrasing_intents:
  - id: IdwsVehicleApplyconfigurationPost
    intent: Apply vehicle configuration changes
    question: How do I change the trim or options on a vehicle?
  phrasing_ops: 1
  slug: cox-automotive-applyconfiguration-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The BodyStyles API from Cox Automotive — 1 operation(s) for bodystyles.
  name: Cox Automotive Body Styles API
  phrasing_intents:
  - id: IdwsVehicleBodystylesGet
    intent: List vehicle body styles
    question: What body styles are available for a vehicle?
  phrasing_ops: 1
  slug: cox-automotive-bodystyles-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The ConsumerRatings API from Cox Automotive — 1 operation(s) for consumerratings.
  name: Cox Automotive Consumer Ratings API
  phrasing_intents:
  - id: IdwsEditorialConsumerratingsIdByVehicleIdGet
    intent: Get consumer ratings for a vehicle
    question: What consumer ratings exist for a given vehicle?
  phrasing_ops: 1
  slug: cox-automotive-consumerratings-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The ConsumerReviews API from Cox Automotive — 1 operation(s) for consumerreviews.
  name: Cox Automotive Consumer Reviews API
  phrasing_intents:
  - id: IdwsEditorialConsumerReviewsGet
    intent: List consumer reviews for a vehicle
    question: What do real owners say about a used car I'm looking at?
  phrasing_ops: 1
  slug: cox-automotive-consumerreviews-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The CostToOwn API from Cox Automotive — 1 operation(s) for costtoown.
  name: Cox Automotive Cost To Own API
  phrasing_intents:
  - id: IdwsVehicleCosttoownPost
    intent: Estimate a vehicle's 5-year cost to own
    question: How much will a car cost me over five years, including loan and insurance?
  phrasing_ops: 1
  slug: cox-automotive-costtoown-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The CpoPrograms API from Cox Automotive — 1 operation(s) for cpoprograms.
  name: Cox Automotive Cpo Programs API
  phrasing_intents:
  - id: IdwsVehicleCpoprogramsGet
    intent: Get CPO program details for a make
    question: What Certified Pre-Owned programs are available for a given make?
  phrasing_ops: 1
  slug: cox-automotive-cpoprograms-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The ErrorCodes API from Cox Automotive — 2 operation(s) for errorcodes.
  name: Cox Automotive Error Codes API
  phrasing_intents:
  - id: IdwsEditorialErrorcodesGet
    intent: List editorial error codes
    question: What error codes does the editorial IDWS use?
  - id: IdwsVehicleErrorcodesGet
    intent: List vehicle error codes
    question: Which error codes does the vehicle IDWS use?
  phrasing_ops: 2
  slug: cox-automotive-errorcodes-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The ExpertRatings API from Cox Automotive — 1 operation(s) for expertratings.
  name: Cox Automotive Expert Ratings API
  phrasing_intents:
  - id: IdwsEditorialExpertratingsIdByVehicleIdGet
    intent: Get a vehicle's Expert Ratings
    question: What does the Kelley Blue Book Expert Rating score look like for a car?
  phrasing_ops: 1
  slug: cox-automotive-expertratings-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The ExpertReviews API from Cox Automotive — 1 operation(s) for expertreviews.
  name: Cox Automotive Expert Reviews API
  phrasing_intents:
  - id: IdwsEditorialExpertreviewsIdByVehicleIdGet
    intent: Get expert reviews for a vehicle
    question: What expert reviews does Kelley Blue Book have for a vehicle?
  phrasing_ops: 1
  slug: cox-automotive-expertreviews-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Links API from Cox Automotive — 1 operation(s) for links.
  name: Cox Automotive Links API
  phrasing_intents:
  - id: IdwsVehicleLinksIdByVehicleIdGet
    intent: Get a KBB link for a vehicle
    question: How do I get a link to a vehicle's listing on KBB?
  phrasing_ops: 1
  slug: cox-automotive-links-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Makes API from Cox Automotive — 2 operation(s) for makes.
  name: Cox Automotive Makes API
  phrasing_intents:
  - id: IdwsVehicleMakesIdByMakeIdGet
    intent: Get one vehicle make
    question: How do I look up a single car make by its ID?
  - id: IdwsVehicleMakesGet
    intent: List vehicle makes
    question: Which car makes are available for a given vehicle class?
  phrasing_ops: 2
  slug: cox-automotive-makes-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The MarketingCategories API from Cox Automotive — 1 operation(s) for marketingcategories.
  name: Cox Automotive Marketing Categories API
  phrasing_intents:
  - id: IdwsVehicleMarketingcategoriesGet
    intent: List vehicle marketing categories
    question: What marketing categories can I use for vehicle ads?
  phrasing_ops: 1
  slug: cox-automotive-marketingcategories-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Models API from Cox Automotive — 2 operation(s) for models.
  name: Cox Automotive Models API
  phrasing_intents:
  - id: IdwsVehicleModelsGet
    intent: List vehicle models
    question: What models are available for a given year and make?
  - id: IdwsVehicleModelsIdByModelIdGet
    intent: Get a vehicle model
    question: What details are available for one model?
  phrasing_ops: 2
  slug: cox-automotive-models-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The ModelYears API from Cox Automotive — 2 operation(s) for modelyears.
  name: Cox Automotive Model Years API
  phrasing_intents:
  - id: IdwsVehicleModelyearsGet
    intent: List vehicle model years
    question: What model years are available for a given make and model?
  - id: IdwsVehicleModelyearsIdByIdGet
    intent: Get a model year by ID
    question: How do I look up a single model year when I already have its ID?
  phrasing_ops: 2
  slug: cox-automotive-modelyears-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: All methods related to an offer
  name: Cox Automotive Offer API
  phrasing_intents:
  - id: getOffersByOfferId
    intent: Get an Instant Cash offer
    question: What does a particular Instant Cash offer include?
  - id: optionsOffersByOfferId
    intent: Describe supported options for an offer
    question: Which HTTP methods and options does the Instant Cash offer endpoint support for a given offer?
  phrasing_ops: 2
  slug: cox-automotive-offer-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: All methods related to a prospect
  name: Cox Automotive Prospect API
  phrasing_intents:
  - id: postProspects
    intent: Create a vehicle prospect
    question: How do I start an instant cash offer for a car?
  - id: optionsProspects
    intent: Describe the prospects endpoint
    question: What does the prospects endpoint accept for a new vehicle offer?
  - id: getProspectsByProspectId
    intent: Get a vehicle prospect's state
    question: What is the current state of a vehicle prospect?
  - id: optionsProspectsByProspectId
    intent: Describe a vehicle prospect endpoint
    question: What does the vehicle prospect endpoint accept?
  - id: getProspectsByProspectIdHistory
    intent: Get a vehicle prospect's condition history
    question: What condition questions has a vehicle prospect answered?
  - id: patchProspectsByProspectIdHistory
    intent: Update a vehicle prospect's condition history
    question: Can I change the answers a vehicle prospect gave to condition questions?
  - id: optionsProspectsByProspectIdHistory
    intent: Describe a vehicle prospect's condition history endpoint
    question: What does the vehicle prospect condition history endpoint accept?
  - id: patchProspectsByProspectIdOptions
    intent: Update a vehicle prospect's option information
    question: Can I change the option information on a vehicle prospect?
  phrasing_ops: 17
  slug: cox-automotive-prospect-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Specifications API from Cox Automotive — 1 operation(s) for specifications.
  name: Cox Automotive Specifications API
  phrasing_intents:
  - id: IdwsVehicleSpecificationsGet
    intent: Get vehicle specifications
    question: What specifications can I pull for a vehicle?
  phrasing_ops: 1
  slug: cox-automotive-specifications-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Token API from Cox Automotive — 1 operation(s) for token.
  name: Cox Automotive Token API
  phrasing_intents:
  - id: Token_PostCredentials
    intent: Get an access token for the API
    question: How do I get an access token to call the COX Automotive API?
  phrasing_ops: 1
  slug: cox-automotive-token-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The TopTenLists API from Cox Automotive — 1 operation(s) for toptenlists.
  name: Cox Automotive Top Ten Lists API
  phrasing_intents:
  - id: IdwsEditorialToptenlistsGet
    intent: List the top ten lists
    question: What are the top ten lists on kbb.com?
  phrasing_ops: 1
  slug: cox-automotive-toptenlists-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Trims API from Cox Automotive — 2 operation(s) for trims.
  name: Cox Automotive Trims API
  phrasing_intents:
  - id: IdwsVehicleTrimsIdByTrimIdGet
    intent: Get one vehicle trim
    question: What are the details of a single trim?
  - id: IdwsVehicleTrimsGet
    intent: List vehicle trims
    question: Which trims are available for a given year and make?
  phrasing_ops: 2
  slug: cox-automotive-trims-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Typicals API from Cox Automotive — 1 operation(s) for typicals.
  name: Cox Automotive Typicals API
  phrasing_intents:
  - id: IdwsVehicleTypicalsGet
    intent: Get typical mileage for a vehicle
    question: What typical mileage does a vehicle usually have?
  phrasing_ops: 1
  slug: cox-automotive-typicals-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The ValidateConfiguration API from Cox Automotive — 1 operation(s) for validateconfiguration.
  name: Cox Automotive Validate Configuration API
  phrasing_intents:
  - id: IdwsVehicleValidateconfigurationPost
    intent: Validate a vehicle configuration
    question: Is this combination of vehicle options valid for a consumer?
  phrasing_ops: 1
  slug: cox-automotive-validateconfiguration-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Values API from Cox Automotive — 1 operation(s) for values.
  name: Cox Automotive Values API
  phrasing_intents:
  - id: IdwsVehicleValuesPost
    intent: Get a vehicle's wholesale value
    question: What wholesale value does IDWS give a car with a given mileage?
  phrasing_ops: 1
  slug: cox-automotive-values-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: All methods related to vehicles
  name: Cox Automotive Vehicle API
  phrasing_intents:
  - id: getByVersionCtoDefault
    intent: Get 5-year cost-to-own for vehicles
    question: What would my customers pay over five years for a set of vehicles in a given region?
  - id: getByVersionPricingDefaultByClass
    intent: Get KBB pricing for new or used cars
    question: What does KBB call the sticker price for a new car?
  - id: getByVersionRatingsExpert
    intent: Get KBB expert vehicle ratings
    question: What does Kelley Blue Book think of a car's safety and value?
  - id: getByVersionRatingsConsumer
    intent: Get user consumer ratings for a car
    question: Can I see what regular car owners think of a model's reliability and styling?
  - id: getByVersionReviewsExpert
    intent: Get KBB editor reviews for a car
    question: What does the Kelley Blue Book editor say about a car's driving and styling?
  - id: getByVersionReviewsConsumer
    intent: Get user reviews for a car
    question: What do real owners like or dislike about a car?
  - id: getByVersionVehiclelinks
    intent: Get KBB.COM links for a car
    question: Where can I find the KBB.COM page for a vehicle?
  - id: getByVersionVehicle
    intent: Get vehicle details
    question: What features do I know about a vehicle before showing it?
  phrasing_ops: 45
  slug: cox-automotive-vehicle-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The VehicleOptions API from Cox Automotive — 1 operation(s) for vehicleoptions.
  name: Cox Automotive Vehicle Options API
  phrasing_intents:
  - id: IdwsVehicleVehicleoptionsGet
    intent: List a vehicle's options
    question: What options are available for a vehicle?
  phrasing_ops: 1
  slug: cox-automotive-vehicleoptions-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The VehicleSpecs API from Cox Automotive — 1 operation(s) for vehiclespecs.
  name: Cox Automotive Vehicle Specs API
  phrasing_intents:
  - id: IdwsVehicleVehiclespecsGet
    intent: Get a vehicle's specifications
    question: How do I see the specs of a particular car?
  phrasing_ops: 1
  slug: cox-automotive-vehiclespecs-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Vin API from Cox Automotive — 1 operation(s) for vin.
  name: Cox Automotive Vin API
  phrasing_intents:
  - id: IdwsVehicleVinIdByVinGet
    intent: Look up vehicles by VIN
    question: Which vehicles match a VIN I entered?
  phrasing_ops: 1
  slug: cox-automotive-vin-api
- baseURL: https://idws.datasolutions.coxautoinc.com
  baseurl_source: declared
  description: The Years API from Cox Automotive — 1 operation(s) for years.
  name: Cox Automotive Years API
  phrasing_intents:
  - id: IdwsVehicleYearsGet
    intent: List vehicle model years
    question: What model years are available for a make and model?
  phrasing_ops: 1
  slug: cox-automotive-years-api
- baseURL: https://api.manheim.com
  baseurl_source: declared
  description: The Batch Jobs API from Cox Automotive — 5 operation(s) for batch jobs.
  name: Cox Automotive Batch Jobs API
  phrasing_intents:
  - id: BatchJobs_GetBatchJobs
    intent: List VIN batch jobs
    question: Which VIN batch jobs have run recently?
  - id: BatchJobs_PostBatchJob
    intent: Submit a VIN batch job
    question: How do I submit a batch of VINs for pricing?
  - id: BatchJobs_GetBatchJob
    intent: Get a VIN batch job
    question: What is the status of one VIN batch job?
  - id: BatchJobs_GetBatchJobOutputFile
    intent: Download a VIN batch job's output
    question: Where do I download the results of a VIN batch job?
  - id: BatchJobs_GetBatchJobInputFile
    intent: Download a VIN batch job's input
    question: Can I download the VIN file I submitted to a batch job?
  - id: BatchJobs_CancelBatchJob
    intent: Cancel a VIN batch job
    question: How do I stop a VIN batch job that is still running?
  phrasing_ops: 6
  slug: cox-automotive-batch-jobs-api
artifact_total: 46
asyncapis:
- description: ''
  name: Cox Automotive Manheim Events Webhooks
  slug: cox-automotive-manheim-events-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cox-automotive/capabilities/cox-automotive-capability-edges.yml
  title: Cox Automotive Business Capability Map
  type: CapabilityMap
  url: capabilities/cox-automotive-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cox-automotive/overlays/cox-automotive-kbb-idws-editorial-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cox-automotive-kbb-idws-editorial-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cox-automotive/overlays/cox-automotive-kbb-advertising-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cox-automotive-kbb-advertising-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cox-automotive/overlays/cox-automotive-kbb-instant-cash-offer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cox-automotive-kbb-instant-cash-offer-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cox-automotive/overlays/cox-automotive-kbb-batch-vin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cox-automotive-kbb-batch-vin-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.coxautoinc.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.coxautoinc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.manheim.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kbb.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.manheim.com/pages/accessAndEnvironments.html
- group: operate
  title: ''
  type: Support
  url: https://developer.manheim.com/support/help.html
- group: company
  title: ''
  type: Blog
  url: https://www.coxautoinc.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cox-Automotive
- group: start
  title: ''
  type: SignUp
  url: https://developer.coxautoinc.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer.coxautoinc.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coxautoinc.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coxautoinc.com/privacy-statement/
- group: operate
  title: ''
  type: StatusPage
  url: https://coxautoapi.statuspage.io/
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/1195870-3ff750f7-69e7-49e2-bbaa-e42fecb49939
- group: auth
  title: ''
  type: Security
  url: https://www.coxautoinc.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/cox-automotive/well-known/cox-automotive-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cox-automotive-security.txt
- group: agent
  href: https://artifacts.apis.io/cox-automotive/well-known/cox-automotive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cox-automotive-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cox-automotive/security/cox-automotive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cox-automotive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cox-automotive/security/cox-automotive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cox-automotive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cox-automotive/authentication/cox-automotive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cox-automotive-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cox-automotive/scopes/cox-automotive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cox-automotive-scopes.yml
- group: design
  href: https://artifacts.apis.io/cox-automotive/conventions/cox-automotive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cox-automotive-conventions.yml
- group: design
  href: https://artifacts.apis.io/cox-automotive/conformance/cox-automotive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cox-automotive-conformance.yml
- group: design
  href: https://artifacts.apis.io/cox-automotive/errors/cox-automotive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cox-automotive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cox-automotive/lifecycle/cox-automotive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cox-automotive-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cox-automotive/data-model/cox-automotive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cox-automotive-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cox-automotive/rate-limits/cox-automotive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cox-automotive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cox-automotive/plans/cox-automotive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cox-automotive-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cox-automotive/packages/cox-automotive-packages.yml
  title: ''
  type: Packages
  url: packages/cox-automotive-packages.yml
- group: agent
  href: https://artifacts.apis.io/cox-automotive/llms/cox-automotive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cox-automotive-llms.txt
- group: design
  href: https://artifacts.apis.io/cox-automotive/asyncapi/cox-automotive-manheim-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cox-automotive-manheim-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cox-automotive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cox-automotive/mcp/cox-automotive-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cox-automotive-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cox-automotive/agentic-access/cox-automotive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cox-automotive-agentic-access.yml
- group: start
  href: https://artifacts.apis.io/cox-automotive/sandbox/cox-automotive-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cox-automotive-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cox-automotive/errors/cox-automotive-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/cox-automotive-error-codes.yml
- group: other
  href: https://artifacts.apis.io/cox-automotive/overlays/cox-automotive-kbb-idws-vehicle-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cox-automotive-kbb-idws-vehicle-overlay.yaml
created: '2026-09-13'
description: 'Cox Automotive is one of the world''s largest providers of products and services spanning the automotive ecosystem, operating a portfolio of brands that includes Manheim (wholesale vehicle auctions and remarketing), Kelley Blue Book (vehicle valuations and editorial data), Autotrader, Dealertrack (DMS, registration and titling, credit applications), vAuto, VinSolutions, Xtime, Dealer.com, HomeNet and Esntial. Its public API surface is split across several developer properties: the Kelley Blue Book Developer Portal (developer.kbb.com) publishes Swagger 2.0 contracts for the IDWS 4.0 vehicle and editorial services, the Advertising Data API, the Instant Cash Offer API and the Batch VIN API; the Manheim Developer Portal (developer.manheim.com) documents a hypermedia REST suite covering auctions, inventory, marketplace offerings, valuations, condition reports, images, users and a publish/subscribe event notification service; and the Cox Automotive Integration Platform / API Storefront
  (developer.coxautoinc.com) fronts the partner-gated catalogue of more than seventy runtime services visible on the public Cox Automotive API status page. Access to every environment is granted after a review by a Cox Automotive account representative, with keys issued through the Boomi/Mashery gateway.'
finops:
- has_sources: true
  method: derived
  name: Cox Automotive Finops
  primary_unit: ''
  service_category: ''
  slug: cox-automotive-finops
  template: true
image: https://www.coxautoinc.com/wp-content/uploads/2025/09/CAI-1200x628-1.png
layout: provider
modified: '2026-09-13'
name: Cox Automotive
nav: Providers
network: true
overview: 'Cox Automotive publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Apply Configuration API, Body Styles API, Consumer Ratings API, and 29 more. Tagged areas include Cox Automotive, Automotive, Vehicle Data, Vehicle Valuations, and Auctions.


  The Cox Automotive catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cox Automotive''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 35 more developer resources.'
plans:
- name: Cox Automotive Plans Pricing
  plan_count: 0
  slug: cox-automotive-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Cox Automotive Rate Limits
  slug: cox-automotive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Cox Automotive API Rules
  rule_count: 51
  severity_counts:
    error: 33
    hint: 0
    info: 5
    warn: 13
  slug: cox-automotive-rules
scopes:
- name: Cox Automotive Scopes
  scope_count: 0
  slug: cox-automotive-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.33
  coverage:
    artifact_dirs: 34
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 47.8
    developer_ergonomics: 69.2
    discoverability: 71.4
    operational_transparency: 54.8
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cox-automotive/cox-automotive-2026-10-11T103422.png
security:
- kind: authentication
  name: Cox Automotive Authentication
  slug: cox-automotive-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Cox Automotive Domain Security
  slug: cox-automotive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cox Automotive Vulnerability Disclosure
  slug: cox-automotive-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Run a Kelley Blue Book Batch VIN job
  slug: cox-automotive-kbb-batch-vin-job
  url: https://artifacts.apis.io/cox-automotive/skills/cox-automotive-kbb-batch-vin-job.md
- name: Produce a Kelley Blue Book Instant Cash Offer
  slug: cox-automotive-kbb-instant-cash-offer
  url: https://artifacts.apis.io/cox-automotive/skills/cox-automotive-kbb-instant-cash-offer.md
- name: Value a vehicle with Kelley Blue Book IDWS 4.0
  slug: cox-automotive-kbb-value-a-vin
  url: https://artifacts.apis.io/cox-automotive/skills/cox-automotive-kbb-value-a-vin.md
- name: Subscribe to Manheim auction event notifications
  slug: cox-automotive-manheim-event-subscription
  url: https://artifacts.apis.io/cox-automotive/skills/cox-automotive-manheim-event-subscription.md
slug: cox-automotive
tags:
- Cox Automotive
- Automotive
- Vehicle Data
- Vehicle Valuations
- Auctions
- Dealer Software
- Automotive Retail
- VIN Decoding
- Inventory
- Remarketing
- Event
- Webhook
website: https://www.coxautoinc.com/
---
