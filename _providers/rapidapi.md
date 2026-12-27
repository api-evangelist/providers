---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: RapidAPI Agentic Access
  operation_count: 93
  slug: rapidapi-agentic-access
  summary_line: 93 operations · 48 acting
api_count: 6
apis:
- baseURL: https://testing.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for configuring alert notifications when tests fail, including integrations with PagerDuty, Slack, and Twilio.
  name: RapidAPI Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List alert configurations
    question: Which tests are configured to send notifications when they fail?
  - id: createAlert
    intent: Create a test failure alert
    question: How do I get notified when a specific test fails?
  - id: deleteAlert
    intent: Delete a test failure alert
    question: How do I stop notifications for a test I no longer monitor?
  phrasing_ops: 3
  slug: rapidapi-alerts-api
- baseURL: https://gateway.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for retrieving gateway traffic analytics, including request counts, response times, error rates, and usage patterns.
  name: RapidAPI Analytics API
  phrasing_intents:
  - id: getGatewayAnalytics
    intent: Get traffic analytics for a gateway
    question: How many requests went through my gateway last month?
  phrasing_ops: 1
  slug: rapidapi-analytics-api
- baseURL: https://platform.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for creating, updating, and deleting applications and their associated authorizations within the Enterprise Hub.
  name: RapidAPI Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications registered in the hub
    question: Which applications are registered in my Enterprise Hub?
  - id: createApplication
    intent: Create an application in the hub
    question: How do I register a new application in the Enterprise Hub?
  - id: updateApplication
    intent: Update an application's configuration
    question: Can I rename an existing application?
  - id: deleteApplication
    intent: Delete an application and its keys
    question: How do I remove an application from the hub?
  phrasing_ops: 4
  slug: rapidapi-applications-api
- baseURL: https://gateway.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for configuring authentication schemes on gateways, including OAuth2, API key, header-based, and basic authentication.
  name: RapidAPI Authentication API
  phrasing_intents:
  - id: getAuthenticationConfig
    intent: Get a gateway's authentication settings
    question: What authentication scheme is configured on my gateway?
  - id: updateAuthenticationConfig
    intent: Update a gateway's authentication settings
    question: How do I require the X-RapidAPI-Key header on a gateway?
  phrasing_ops: 2
  slug: rapidapi-authentication-api
- baseURL: https://studio.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for importing, exporting, and managing API definitions such as OpenAPI specifications and Postman Collections.
  name: RapidAPI Definitions API
  phrasing_intents:
  - id: listDefinitions
    intent: List API definitions in a project
    question: Which OpenAPI specs and Postman collections are imported into my project?
  - id: importDefinition
    intent: Import an API definition into a project
    question: How do I bring an OpenAPI spec or Postman collection into a project?
  - id: getDefinition
    intent: Get an API definition
    question: What does a specific API definition in my project contain?
  - id: deleteDefinition
    intent: Delete an API definition from a project
    question: How do I remove an imported API definition from a project?
  - id: exportDefinition
    intent: Export an API definition
    question: Can I download an API definition as YAML or JSON?
  phrasing_ops: 5
  slug: rapidapi-definitions-api
- baseURL: https://studio.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for generating and managing API documentation from project definitions and endpoint configurations.
  name: RapidAPI Documentation API
  phrasing_intents:
  - id: publishProject
    intent: Publish an API project to the Hub
    question: How do I make my API project discoverable on the RapidAPI Hub?
  phrasing_ops: 1
  slug: rapidapi-documentation-api
- baseURL: https://studio.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for managing API endpoint configurations within a project, including creating, updating, and organizing endpoint groups.
  name: RapidAPI Endpoints API
  phrasing_intents:
  - id: listEndpoints
    intent: List endpoints in a Studio project
    question: What endpoints are configured in my Studio project?
  - id: createEndpoint
    intent: Create an endpoint in a Studio project
    question: How do I add a new endpoint to a Studio project?
  - id: updateEndpoint
    intent: Update an endpoint in a Studio project
    question: How do I change an existing endpoint's method or path?
  - id: deleteEndpoint
    intent: Delete an endpoint from a Studio project
    question: How do I remove an endpoint from a Studio project?
  phrasing_ops: 4
  slug: rapidapi-endpoints-api
- baseURL: https://testing.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for managing test environments with variable sets that can be used across tests for different deployment stages.
  name: RapidAPI Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List test environments
    question: Which test environments with their variable sets exist?
  - id: createEnvironment
    intent: Create a test environment
    question: How do I add a new environment with its own variables?
  - id: updateEnvironment
    intent: Update a test environment
    question: How do I rename an existing environment?
  - id: deleteEnvironment
    intent: Delete a test environment
    question: How do I delete an environment?
  phrasing_ops: 4
  slug: rapidapi-environments-api
- baseURL: https://testing.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for viewing test execution results, including pass/fail statuses, response times, and detailed assertion outcomes.
  name: RapidAPI Executions API
  phrasing_intents:
  - id: listExecutions
    intent: List test execution results
    question: Which test executions passed or failed?
  - id: getExecution
    intent: Get a test execution's results
    question: What did each step of a test execution return?
  phrasing_ops: 2
  slug: rapidapi-executions-api
- baseURL: https://gateway.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for managing gateway instances, including creating, configuring, and monitoring custom API gateways.
  name: RapidAPI Gateways API
  phrasing_intents:
  - id: listGateways
    intent: List API gateways
    question: Which API gateways are configured for my organization?
  - id: createGateway
    intent: Create an API gateway
    question: How do I create a new API gateway for my organization?
  - id: getGateway
    intent: Get an API gateway's configuration
    question: What is the current configuration and status of a specific gateway?
  - id: updateGateway
    intent: Update an API gateway's configuration
    question: How do I change the name or deployment model of an existing gateway?
  - id: deleteGateway
    intent: Delete an API gateway
    question: How do I delete an API gateway and its routing policies?
  phrasing_ops: 5
  slug: rapidapi-gateways-api
- baseURL: https://testing.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for listing available monitoring locations across global AWS regions where tests can be executed.
  name: RapidAPI Locations API
  phrasing_intents:
  - id: listLocations
    intent: List global monitoring locations
    question: Which AWS regions and custom locations can I run tests from?
  phrasing_ops: 1
  slug: rapidapi-locations-api
- baseURL: https://platform.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for managing organizations within the Enterprise Hub, including listing, creating, and updating organization configurations.
  name: RapidAPI Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List all organizations
    question: Which organizations exist in my Enterprise Hub?
  - id: getOrganization
    intent: Get an organization
    question: What are the settings of one organization?
  - id: updateOrganization
    intent: Update an organization's settings
    question: Can I rename an organization?
  phrasing_ops: 3
  slug: rapidapi-organizations-api
- baseURL: https://studio.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for managing API projects within Studio, including creating, listing, updating, and deleting projects.
  name: RapidAPI Projects API
  phrasing_intents:
  - id: listProjects
    intent: List API projects in Studio
    question: Which API projects exist in my RapidAPI Studio workspace?
  - id: createProject
    intent: Create an API project
    question: How do I create a new workspace for designing an API in Studio?
  - id: getProject
    intent: Get an API project's details
    question: What configuration and endpoints does a particular Studio project have?
  - id: updateProject
    intent: Update an API project
    question: Can I rename an existing Studio project or change its type?
  - id: deleteProject
    intent: Delete an API project
    question: Does deleting a Studio project also remove its endpoints and requests?
  phrasing_ops: 5
  slug: rapidapi-projects-api
- baseURL: https://gateway.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for configuring rate limiting policies to protect APIs from overuse, including request limits, quota management, and request size limits.
  name: RapidAPI Rate Limiting API
  phrasing_intents:
  - id: getRateLimitConfig
    intent: Get a gateway's rate limiting settings
    question: What request limits are set on my gateway?
  - id: updateRateLimitConfig
    intent: Update a gateway's rate limiting settings
    question: How do I raise the per-second request limit on a gateway?
  phrasing_ops: 2
  slug: rapidapi-rate-limiting-api
- baseURL: https://studio.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for managing saved API requests within a project, including importing from spec files and organizing into groups.
  name: RapidAPI Requests API
  phrasing_intents:
  - id: listRequests
    intent: List saved requests in a project
    question: Which saved requests are in my RapidAPI Studio project?
  phrasing_ops: 1
  slug: rapidapi-requests-api
- baseURL: https://gateway.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for configuring request routing rules that determine how incoming API requests are forwarded to backend services.
  name: RapidAPI Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List a gateway's routing rules
    question: Which path patterns and backends are configured on my gateway?
  - id: createRoute
    intent: Add a route to a gateway
    question: How do I forward requests matching a path pattern to a backend service?
  - id: updateRoute
    intent: Update a gateway route
    question: Can I change the backend a route forwards to?
  - id: deleteRoute
    intent: Delete a gateway route
    question: How do I stop a route from forwarding requests?
  phrasing_ops: 4
  slug: rapidapi-routes-api
- baseURL: https://testing.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for managing test schedules, including frequency, environment, and location settings for automated monitoring.
  name: RapidAPI Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List all test schedules
    question: Which tests are scheduled to run and how often?
  - id: createSchedule
    intent: Schedule a test to run regularly
    question: How do I run a test every 5 minutes from several locations?
  - id: updateSchedule
    intent: Change a test schedule
    question: How do I change how often a schedule runs?
  - id: deleteSchedule
    intent: Delete a test schedule
    question: How do I stop a scheduled test without deleting the test?
  phrasing_ops: 4
  slug: rapidapi-schedules-api
- baseURL: https://rapidapi.com
  baseurl_source: spec
  description: Endpoints for searching and discovering APIs by keyword, category, collection, or advanced filters across the RapidAPI marketplace.
  name: RapidAPI Search API
  phrasing_intents:
  - id: searchApis
    intent: Search the RapidAPI marketplace for APIs
    question: Which weather APIs are available on RapidAPI?
  phrasing_ops: 1
  slug: rapidapi-search-api
- baseURL: https://gateway.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for configuring security policies such as IP allow and deny lists, CORS settings, and proxy secret validation.
  name: RapidAPI Security API
  phrasing_intents:
  - id: getSecurityConfig
    intent: Get a gateway's security settings
    question: Which IP allow and deny lists are configured on my gateway?
  - id: updateSecurityConfig
    intent: Update a gateway's security settings
    question: How do I add an IP allow list to a gateway?
  phrasing_ops: 2
  slug: rapidapi-security-api
- baseURL: https://rapidapi.com
  baseurl_source: spec
  description: Endpoints for generating code snippets for API calls in multiple programming languages and libraries.
  name: RapidAPI Snippets API
  phrasing_intents:
  - id: getCodeSnippets
    intent: Generate code snippets for an API endpoint
    question: How do I get code samples for a specific endpoint in a language like Python or JavaScript?
  phrasing_ops: 1
  slug: rapidapi-snippets-api
- baseURL: https://platform.rapidapi.com/v1
  baseurl_source: spec
  description: The Tags API from RapidAPI — 2 operation(s) for tags.
  name: RapidAPI Tags API
  phrasing_intents:
  - id: listTags
    intent: List custom tags
    question: What custom tags have been created in my Enterprise Hub?
  - id: createTag
    intent: Create a custom tag
    question: How do I create a new tag to group APIs?
  - id: deleteTag
    intent: Delete a custom tag
    question: How do I remove a tag I no longer use?
  phrasing_ops: 3
  slug: rapidapi-tags-api
- baseURL: https://testing.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for creating, reading, updating, deleting, and executing API tests, including functional and performance test flows.
  name: RapidAPI Tests API
  phrasing_intents:
  - id: listTests
    intent: List API tests
    question: Which API tests are set up in my account?
  - id: createTest
    intent: Create an API test
    question: How do I create an API test that chains several endpoints together?
  - id: getTest
    intent: Get an API test
    question: What steps and assertions does a specific test contain?
  - id: updateTest
    intent: Update an API test
    question: Can I change the steps of a test I already created?
  - id: deleteTest
    intent: Delete an API test
    question: Does deleting a test also remove its execution history?
  - id: runTest
    intent: Run an API test immediately
    question: How do I trigger a test right now instead of waiting for its schedule?
  phrasing_ops: 6
  slug: rapidapi-tests-api
- baseURL: https://platform.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for viewing and managing API transaction records, including usage data and billing information.
  name: RapidAPI Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List API usage transactions
    question: How much have my APIs been used this month?
  phrasing_ops: 1
  slug: rapidapi-transactions-api
- baseURL: https://platform.rapidapi.com/v1
  baseurl_source: spec
  description: Endpoints for managing users within the Enterprise Hub, including user roles, permissions, and account configurations.
  name: RapidAPI Users API
  phrasing_intents:
  - id: listUsers
    intent: List all users in the Enterprise Hub
    question: Who are all the users in my Enterprise Hub?
  - id: getUser
    intent: Get a user's details
    question: What roles and subscription does a specific user have?
  phrasing_ops: 2
  slug: rapidapi-users-api
- description: Generates Brazilian invoice and receipt PDFs that carry CPF and CNPJ taxpayer identifiers.
  name: Brazilian Invoice & Receipt PDF by leosanchees2014
  provenance: marketplace-listing
  publisher: leosanchees2014
  slug: leosanchees2014-brazilian-invoice-receipt-pdf-api-cpf-cnpj
- description: Extracts the fields of a certificate of insurance (ACORD 25) from a file URL or base64 image or PDF and checks them against compliance requirements.
  name: COI / ACORD 25 Verification by Aervik Labs
  provenance: marketplace-listing
  publisher: Aervik Labs
  slug: aervik-labs-certificate-of-insurance-verification-compliance-check-api
- description: Compares live flight prices across online travel agencies including Expedia, Travelocity, Orbitz, Kayak and Priceline.
  name: Compare Flight Prices by O'Bryan Software
  provenance: marketplace-listing
  publisher: O'Bryan Software
  slug: o-bryan-software-compare-flight-prices
- description: 'Football data covering more than 315 competitions: fixtures, results, standings and live scores, updated continuously.'
  name: Football98 by GiulianoCrescimbeni
  provenance: marketplace-listing
  publisher: GiulianoCrescimbeni
  slug: giulianocrescimbeni-football98
- description: Standings, fixtures, results and live scores for sixteen competitions in Europe and the Americas.
  name: Football Leagues by Yuvron
  provenance: marketplace-listing
  publisher: Yuvron
  slug: yuvron-football-leagues1
- description: Normalized hardware specifications for more than 12,000 mobile devices, parsed from GSMArena. Not provided by GSMArena.
  name: GSMArena Parser by controller2042000
  provenance: marketplace-listing
  publisher: controller2042000
  slug: controller2042000-gsmarenaparser
- description: Job postings, job search and job listings collected directly from applicant tracking systems.
  name: HiringIndex by starnikovoleg
  provenance: marketplace-listing
  publisher: starnikovoleg
  slug: starnikovoleg-hiringindex
- description: Unofficial data on Humble Bundle bundles and their contents.
  name: Humble Bundle by Ziggoto
  provenance: marketplace-listing
  publisher: Ziggoto
  slug: ziggoto-humble-bundle
- description: Translates manga pages from one language to another, for example English to German.
  name: Mangapi by pierre.carcellermeunier
  provenance: marketplace-listing
  publisher: pierre.carcellermeunier
  slug: pierre-carcellermeunier-mangapi3
- description: Unofficial access to recipe, meal plan and ingredient data as shown on the Tasty site.
  name: Tasty by apidojo
  provenance: marketplace-listing
  publisher: apidojo
  slug: apidojo-tasty
- description: Reads public Telegram channels, groups and users through REST endpoints backed by MTProto. Not provided by Telegram.
  name: tgAtlas Telegram by tgAtlas
  provenance: marketplace-listing
  publisher: tgAtlas
  slug: tgatlas-telegram155
- description: Searches US trademark records by keyword, owner and attorney, and checks whether a trademark keyword is available. A third-party wrapper over USPTO data, not the USPTO.
  name: USPTO Trademark Search by pentium10
  provenance: marketplace-listing
  publisher: pentium10
  slug: pentium10-uspto-trademark
- description: Unofficial access to WhatsApp identity and profile information for a phone number. Not provided by WhatsApp or Meta.
  name: WhatsApp Data by ConvAPI
  provenance: marketplace-listing
  publisher: ConvAPI
  slug: convapi-whatsapp-data10
- description: 'Rwanda''s administrative divisions: provinces, Kigali city, districts, sectors, cells and villages.'
  name: Rwanda Locations by victorkarangwa4
  provenance: marketplace-listing
  publisher: victorkarangwa4
  slug: victorkarangwa4-rwanda
- description: Access File Extractor exports supported local scalar MDB/ACCDB tables to CSV ZIP or typed JSON.
  name: Access File Extractor by Flamingo APIs
  provenance: marketplace-listing
  publisher: Flamingo APIs
  slug: flamingo-apis-access-file-extractor
- description: PatternCopy PDF inspects supported PDFs and adds visible buyer-specific text while retaining supported original page geometry and PDF size layers.
  name: PatternCopy PDF by Flamingo APIs
  provenance: marketplace-listing
  publisher: Flamingo APIs
  slug: flamingo-apis-patterncopy-pdf
- description: ShelfRelay ONIX interprets authorized ONIX 3.0/3.1 feeds for physical-book WooCommerce catalog updates, including preview, selected price/availability and prior-state block updates.
  name: ShelfRelay ONIX by Flamingo APIs
  provenance: marketplace-listing
  publisher: Flamingo APIs
  slug: flamingo-apis-shelfrelay-onix
- description: CalcReceipt recalculates supported XLSX formula-cell caches with LibreOffice and returns a source-preserving workbook plus a typed calculation/preservation report.
  name: CalcReceipt by Flamingo APIs
  provenance: marketplace-listing
  publisher: Flamingo APIs
  slug: flamingo-apis-calcreceipt
- description: ArchiveProof validates authorized PDFs against an explicit PDF/A profile with veraPDF and compares rule-level findings before and after transformations.
  name: ArchiveProof by Flamingo APIs
  provenance: marketplace-listing
  publisher: Flamingo APIs
  slug: flamingo-apis-archiveproof
- baseURL: https://rapidapi.com
  baseurl_source: declared
  description: The APIs API from RapidAPI, for apis.
  name: RapidAPI APIs API
  phrasing_intents:
  - id: getApiDetails
    intent: Get an API's details
    question: What endpoints and pricing does a specific API on the marketplace have?
  - id: listApiEndpoints
    intent: List an API's endpoints
    question: Which HTTP methods and paths does a given API expose?
  - id: listApis
    intent: List all APIs in the Enterprise Hub
    question: Which APIs are available in the Enterprise Hub?
  - id: createApi
    intent: Create an API listing
    question: How do I publish a new API listing in the Enterprise Hub?
  - id: getApi
    intent: Get an API by ID
    question: How do I look up an API's configuration and metadata by its ID?
  - id: updateApi
    intent: Update an API's configuration
    question: Can I change the description or category of an existing API?
  - id: deleteApi
    intent: Delete an API listing
    question: How do I remove an API listing from the Enterprise Hub?
  - id: listApiVersions
    intent: List an API's versions
    question: Which versions of an API exist and what are their statuses?
  phrasing_ops: 9
  slug: rapidapi-apis-api
- baseURL: https://rapidapi.com
  baseurl_source: declared
  description: Endpoints for browsing API categories available on the marketplace, including Data, Sports, Finance, Travel, and Entertainment.
  name: RapidAPI Categories API
  phrasing_intents:
  - id: listHubCategories
    intent: List marketplace API categories
    question: What categories of APIs are available on the marketplace?
  - id: createCategory
    intent: Create an API category
    question: How do I create a new category to organize my APIs?
  - id: listApisByCategory
    intent: List APIs in a category
    question: Which APIs are in a given category?
  - id: updateCategory
    intent: Rename an API category
    question: How do I rename an existing API category?
  - id: deleteCategory
    intent: Delete an API category
    question: How do I delete a category from the Enterprise Hub?
  phrasing_ops: 5
  slug: rapidapi-categories-api
- baseURL: https://rapidapi.com
  baseurl_source: declared
  description: Endpoints for browsing curated API collections organized around themes such as Top Meme APIs, Top Geocoding APIs, and other groupings.
  name: RapidAPI Collections API
  phrasing_intents:
  - id: listHubCollections
    intent: List curated API collections
    question: Which curated collections of APIs are available on the marketplace?
  - id: createCollection
    intent: Create an API collection
    question: How do I group related APIs into a collection?
  - id: listApisInCollection
    intent: List APIs in a curated collection
    question: Which APIs are in a curated collection?
  - id: getCollection
    intent: Get a curated collection
    question: What are the details of a curated collection?
  - id: updateCollection
    intent: Update an API collection
    question: How do I rename or change the description of a collection?
  - id: deleteCollection
    intent: Delete a collection
    question: How do I delete a collection?
  phrasing_ops: 6
  slug: rapidapi-collections-api
- baseURL: https://platform.rapidapi.com
  baseurl_source: declared
  description: The single GraphQL endpoint that accepts all queries and mutations for managing the Enterprise Hub, including APIs, collections, organizations, users, and hub configuration.
  name: RapidAPI Graph QL API
  phrasing_intents:
  - id: executeGraphQL
    intent: Run a GraphQL query or mutation
    question: How do I list the APIs in my Enterprise Hub?
  phrasing_ops: 1
  slug: rapidapi-graph-ql-api
- description: Tennis API from Matchstat (tennis-api.com) providing ATP, WTA and ITF data including live scores, match statistics, upcoming matches, results, rankings and odds, with Socket.IO streaming. Keys and bil
  name: Tennis API by Matchstat
  provenance: marketplace-listing
  publisher: Matchstat
  slug: matchstat-tennis-api
- baseURL: https://rapidapi.com
  baseurl_source: declared
  description: Endpoints for managing API subscriptions, including subscribing to API plans, viewing active subscriptions, and usage analytics.
  name: RapidAPI Subscriptions API
  phrasing_intents:
  - id: listMySubscriptions
    intent: List my active API subscriptions
    question: Which APIs am I currently subscribed to?
  - id: subscribeToApi
    intent: Subscribe to an API plan
    question: How do I subscribe to a paid plan on the marketplace?
  phrasing_ops: 2
  slug: rapidapi-subscriptions-api
artifact_total: 185
collections:
- collection_type: open
  name: RapidAPI Gateway Alerts API
  slug: open-rapidapi-alerts-api
- collection_type: open
  name: RapidAPI Gateway Alerts Analytics API
  slug: open-rapidapi-analytics-api
- collection_type: open
  name: RapidAPI Gateway Alerts Apis API
  slug: open-rapidapi-apis-api
- collection_type: open
  name: RapidAPI Gateway Alerts Applications API
  slug: open-rapidapi-applications-api
- collection_type: open
  name: RapidAPI Gateway Alerts Authentication API
  slug: open-rapidapi-authentication-api
- collection_type: open
  name: RapidAPI Gateway Alerts Categories API
  slug: open-rapidapi-categories-api
- collection_type: open
  name: RapidAPI Gateway Alerts Collections API
  slug: open-rapidapi-collections-api
- collection_type: open
  name: RapidAPI Gateway Alerts Definitions API
  slug: open-rapidapi-definitions-api
- collection_type: open
  name: RapidAPI Gateway Alerts Documentation API
  slug: open-rapidapi-documentation-api
- collection_type: open
  name: RapidAPI Gateway Alerts Endpoints API
  slug: open-rapidapi-endpoints-api
- collection_type: open
  name: RapidAPI Gateway Alerts Environments API
  slug: open-rapidapi-environments-api
- collection_type: open
  name: RapidAPI Gateway Alerts Executions API
  slug: open-rapidapi-executions-api
- collection_type: open
  name: RapidAPI Gateway API
  slug: open-rapidapi-gateway-api
- collection_type: open
  name: RapidAPI Gateway Alerts Gateways API
  slug: open-rapidapi-gateways-api
- collection_type: open
  name: RapidAPI Gateway Alerts GraphQL API
  slug: open-rapidapi-graphql-api
- collection_type: open
  name: RapidAPI GraphQL Platform API
  slug: open-rapidapi-graphql-platform-api
- collection_type: open
  name: RapidAPI Hub API
  slug: open-rapidapi-hub-api
- collection_type: open
  name: RapidAPI Gateway Alerts Locations API
  slug: open-rapidapi-locations-api
- collection_type: open
  name: RapidAPI Gateway Alerts Organizations API
  slug: open-rapidapi-organizations-api
- collection_type: open
  name: RapidAPI Gateway Alerts Projects API
  slug: open-rapidapi-projects-api
- collection_type: open
  name: RapidAPI Gateway Alerts Rate Limiting API
  slug: open-rapidapi-rate-limiting-api
- collection_type: open
  name: RapidAPI Gateway Alerts Requests API
  slug: open-rapidapi-requests-api
- collection_type: open
  name: RapidAPI REST Platform API
  slug: open-rapidapi-rest-platform-api
- collection_type: open
  name: RapidAPI Gateway Alerts Routes API
  slug: open-rapidapi-routes-api
- collection_type: open
  name: RapidAPI Gateway Alerts Schedules API
  slug: open-rapidapi-schedules-api
- collection_type: open
  name: RapidAPI Gateway Alerts Search API
  slug: open-rapidapi-search-api
- collection_type: open
  name: RapidAPI Gateway Alerts Security API
  slug: open-rapidapi-security-api
- collection_type: open
  name: RapidAPI Gateway Alerts Snippets API
  slug: open-rapidapi-snippets-api
- collection_type: open
  name: RapidAPI Studio API
  slug: open-rapidapi-studio-api
- collection_type: open
  name: RapidAPI Gateway Alerts Subscriptions API
  slug: open-rapidapi-subscriptions-api
- collection_type: open
  name: RapidAPI Gateway Alerts Tags API
  slug: open-rapidapi-tags-api
- collection_type: open
  name: RapidAPI Testing API
  slug: open-rapidapi-testing-api
- collection_type: open
  name: RapidAPI Gateway Alerts Tests API
  slug: open-rapidapi-tests-api
- collection_type: open
  name: RapidAPI Gateway Alerts Transactions API
  slug: open-rapidapi-transactions-api
- collection_type: open
  name: RapidAPI Gateway Alerts Users API
  slug: open-rapidapi-users-api
common:
- group: other
  href: https://artifacts.apis.io/rapidapi/overlays/rapidapi-alerts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rapidapi-alerts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rapidapi/mcp/rapidapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rapidapi-mcp.yml
- group: build
  href: https://artifacts.apis.io/rapidapi/integrations/rapidapi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rapidapi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rapidapi/capabilities/rapidapi-capability-edges.yml
  title: RapidAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/rapidapi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/rapidapi/finops/rapidapi-finops.yml
  title: ''
  type: FinOps
  url: finops/rapidapi-finops.yml
- group: operate
  href: https://artifacts.apis.io/rapidapi/rate-limits/rapidapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rapidapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rapidapi/plans/rapidapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rapidapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rapidapi/rules/rapidapi-rules.yml
  title: ''
  type: Spectral
  url: rules/rapidapi-rules.yml
- group: design
  href: https://artifacts.apis.io/rapidapi/rules/rapidapi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rapidapi-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/rapidapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rapidapi/data-model/rapidapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rapidapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/rapidapi/errors/rapidapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rapidapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rapidapi/conformance/rapidapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rapidapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/rapidapi/hosts/rapidapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rapidapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/rapidapi/vendors/rapidapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rapidapi-vendors.yml
- group: other
  href: https://artifacts.apis.io/rapidapi/vendor-facets/rapidapi-vendor-facets.yml
  title: RapidAPI Business Capability Map
  type: VendorFacets
  url: vendor-facets/rapidapi-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/rapidapi/agentic-access/rapidapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rapidapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rapidapi/security/rapidapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rapidapi/authentication/rapidapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rapidapi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RapidAPI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rapidapi
- group: start
  title: ''
  type: Portal
  url: https://rapidapi.com/hub
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rapidapi.com/
- group: company
  title: ''
  type: Website
  url: https://rapidapi.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rapidapi.com/privacy/
- group: start
  title: ''
  type: Signup
  url: https://rapidapi.com/auth/sign-up
- group: design
  href: https://artifacts.apis.io/rapidapi/json-ld/rapidapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rapidapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/rapidapi/vocabulary/rapidapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rapidapi-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.rapidapi.com/llms.txt
- group: other
  title: WildCard APIs
  type: Publisher
  url: https://wildcardapis.com/
- group: other
  title: WildCard APIs
  type: Publisher
  url: https://wildcardapis.com/
created: '2026-03-20'
description: RapidAPI operates the world's largest API marketplace, connecting developers to thousands of APIs through a single platform. Their developer platform provides tools for API discovery, testing, management, design, and gateway configuration, enabling both individual developers and enterprises to build, consume, and manage APIs at scale.
examples:
- key_count: 2
  name: RapidAPI List Apis Example
  slug: rapidapi-list-apis-example
- key_count: 2
  name: RapidAPI List Subscriptions Example
  slug: rapidapi-list-subscriptions-example
- key_count: 2
  name: RapidAPI List Tests Example
  slug: rapidapi-list-tests-example
finops:
- has_sources: true
  method: generated
  name: RapidAPI Finops
  primary_unit: ''
  service_category: API Management
  slug: rapidapi-finops
  template: false
graphqls:
- description: The RapidAPI GraphQL Platform API exposes the same queries and mutations that RapidAPI uses internally, providing enterprise users with a powerful interface for managing their API hub. It supports cre
  name: RapidAPI GraphQL API
  slug: rapidapi-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rapidapi.png
json_schemas:
- name: Alert
  property_count: 6
  slug: rapidapi-alert
- name: AlertInput
  property_count: 4
  slug: rapidapi-alertinput
- name: ApiCreateInput
  property_count: 6
  slug: rapidapi-api-create-input
- name: ApiDetails
  property_count: 15
  slug: rapidapi-api-details
- name: ApiEndpoint
  property_count: 7
  slug: rapidapi-api-endpoint
- name: RapidAPI API Listing
  property_count: 19
  slug: rapidapi-api-listing
- name: Api
  property_count: 10
  slug: rapidapi-api
- name: ApiSummary
  property_count: 10
  slug: rapidapi-api-summary
- name: ApiUpdateInput
  property_count: 6
  slug: rapidapi-api-update-input
- name: ApiVersion
  property_count: 5
  slug: rapidapi-api-version
- name: ApiCreateInput
  property_count: 6
  slug: rapidapi-apicreateinput
- name: ApiDetails
  property_count: 15
  slug: rapidapi-apidetails
- name: ApiEndpoint
  property_count: 7
  slug: rapidapi-apiendpoint
- name: ApiSummary
  property_count: 10
  slug: rapidapi-apisummary
- name: ApiUpdateInput
  property_count: 6
  slug: rapidapi-apiupdateinput
- name: ApiVersion
  property_count: 5
  slug: rapidapi-apiversion
- name: ApiVersionUpdateInput
  property_count: 3
  slug: rapidapi-apiversionupdateinput
- name: Application
  property_count: 6
  slug: rapidapi-application
- name: ApplicationInput
  property_count: 2
  slug: rapidapi-applicationinput
- name: Assertion
  property_count: 4
  slug: rapidapi-assertion
- name: AssertionInput
  property_count: 3
  slug: rapidapi-assertioninput
- name: AuthenticationConfig
  property_count: 5
  slug: rapidapi-authenticationconfig
- name: AuthenticationConfigInput
  property_count: 4
  slug: rapidapi-authenticationconfiginput
- name: CategoryInput
  property_count: 1
  slug: rapidapi-category-input
- name: Category
  property_count: 3
  slug: rapidapi-category
- name: CategoryInput
  property_count: 1
  slug: rapidapi-categoryinput
- name: CodeSnippet
  property_count: 3
  slug: rapidapi-codesnippet
- name: CollectionInput
  property_count: 3
  slug: rapidapi-collection-input
- name: Collection
  property_count: 5
  slug: rapidapi-collection
- name: CollectionInput
  property_count: 3
  slug: rapidapi-collectioninput
- name: Definition
  property_count: 6
  slug: rapidapi-definition
- name: Endpoint
  property_count: 7
  slug: rapidapi-endpoint
- name: EndpointInput
  property_count: 5
  slug: rapidapi-endpointinput
- name: EndpointParameter
  property_count: 6
  slug: rapidapi-endpointparameter
- name: Environment
  property_count: 4
  slug: rapidapi-environment
- name: EnvironmentInput
  property_count: 2
  slug: rapidapi-environmentinput
- name: Execution
  property_count: 7
  slug: rapidapi-execution
- name: ExecutionDetail
  property_count: 9
  slug: rapidapi-executiondetail
- name: RapidAPI Gateway Configuration
  property_count: 13
  slug: rapidapi-gateway-config
- name: Gateway
  property_count: 9
  slug: rapidapi-gateway
- name: GatewayAnalytics
  property_count: 7
  slug: rapidapi-gatewayanalytics
- name: GatewayInput
  property_count: 4
  slug: rapidapi-gatewayinput
- name: GraphQLRequest
  property_count: 3
  slug: rapidapi-graph-qlrequest
- name: GraphQLResponse
  property_count: 2
  slug: rapidapi-graph-qlresponse
- name: GraphQLError
  property_count: 4
  slug: rapidapi-graphqlerror
- name: GraphQLRequest
  property_count: 3
  slug: rapidapi-graphqlrequest
- name: GraphQLResponse
  property_count: 2
  slug: rapidapi-graphqlresponse
- name: HubCategory
  property_count: 4
  slug: rapidapi-hub-category
- name: HubCollection
  property_count: 5
  slug: rapidapi-hub-collection
- name: HubSubscription
  property_count: 8
  slug: rapidapi-hub-subscription
- name: HubCategory
  property_count: 4
  slug: rapidapi-hubcategory
- name: HubCollection
  property_count: 5
  slug: rapidapi-hubcollection
- name: HubSubscription
  property_count: 8
  slug: rapidapi-hubsubscription
- name: Location
  property_count: 4
  slug: rapidapi-location
- name: Organization
  property_count: 5
  slug: rapidapi-organization
- name: OrganizationUpdateInput
  property_count: 2
  slug: rapidapi-organizationupdateinput
- name: PricingPlan
  property_count: 5
  slug: rapidapi-pricingplan
- name: Project
  property_count: 7
  slug: rapidapi-project
- name: ProjectInput
  property_count: 3
  slug: rapidapi-projectinput
- name: RateLimitConfig
  property_count: 6
  slug: rapidapi-ratelimitconfig
- name: RateLimitConfigInput
  property_count: 5
  slug: rapidapi-ratelimitconfiginput
- name: Route
  property_count: 8
  slug: rapidapi-route
- name: RouteInput
  property_count: 6
  slug: rapidapi-routeinput
- name: SavedRequest
  property_count: 7
  slug: rapidapi-savedrequest
- name: Schedule
  property_count: 7
  slug: rapidapi-schedule
- name: ScheduleInput
  property_count: 5
  slug: rapidapi-scheduleinput
- name: SecurityConfig
  property_count: 6
  slug: rapidapi-securityconfig
- name: SecurityConfigInput
  property_count: 5
  slug: rapidapi-securityconfiginput
- name: StepResult
  property_count: 6
  slug: rapidapi-stepresult
- name: Subscription
  property_count: 6
  slug: rapidapi-subscription
- name: Tag
  property_count: 3
  slug: rapidapi-tag
- name: TagInput
  property_count: 1
  slug: rapidapi-taginput
- name: RapidAPI Test
  property_count: 12
  slug: rapidapi-test
- name: TestCreateInput
  property_count: 5
  slug: rapidapi-testcreateinput
- name: TestStep
  property_count: 7
  slug: rapidapi-teststep
- name: TestStepInput
  property_count: 6
  slug: rapidapi-teststepinput
- name: TestUpdateInput
  property_count: 3
  slug: rapidapi-testupdateinput
- name: Transaction
  property_count: 7
  slug: rapidapi-transaction
- name: User
  property_count: 6
  slug: rapidapi-user
json_structures:
- name: RapidAPI Api Listing Structure
  property_count: 0
  slug: rapidapi-api-listing-structure
- name: RapidAPI Structure
  property_count: 0
  slug: rapidapi-structure
- name: RapidAPI Subscription Structure
  property_count: 0
  slug: rapidapi-subscription-structure
- name: RapidAPI Test Structure
  property_count: 0
  slug: rapidapi-test-structure
jsonld:
- class_count: 0
  name: Rapidapi Context
  property_count: 11
  slug: rapidapi-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rapidapi.com over HTTP.
  name: RapidAPI MCP Server
  slug: rapidapi
modified: '2026-05-19'
name: RapidAPI
nav: Providers
network: true
overview: 'RapidAPI publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Alerts API, Analytics API, Applications API, and 46 more. Tagged areas include API Marketplace, API Management, API Testing, API Gateway, and API Design.


  The RapidAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RapidAPI''s developer surface includes authentication, developer portal, documentation, signup flow, and 27 more developer resources.'
plans:
- name: RapidAPI Plans Pricing
  plan_count: 1
  slug: rapidapi-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: RapidAPI Rate Limits
  slug: rapidapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: RapidAPI — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: rapidapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: RapidAPI API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 6
  slug: rapidapi-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.44
  coverage:
    artifact_dirs: 41
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 75.4
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 9.5
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 20.7
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rapidapi/rapidapi-2026-06-20T192601.png
security:
- kind: authentication
  name: RapidAPI Authentication
  slug: rapidapi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: RapidAPI Domain Security
  slug: rapidapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 4
skills:
- name: rapidapi-collection-management
  slug: rapidapi-collection-management
  url: https://artifacts.apis.io/rapidapi/skills/rapidapi-collection-management.md
- name: rapidapi-definition-management
  slug: rapidapi-definition-management
  url: https://artifacts.apis.io/rapidapi/skills/rapidapi-definition-management.md
- name: rapidapi-endpoint-management
  slug: rapidapi-endpoint-management
  url: https://artifacts.apis.io/rapidapi/skills/rapidapi-endpoint-management.md
- name: rapidapi-manage-routes
  slug: rapidapi-manage-routes
  url: https://artifacts.apis.io/rapidapi/skills/rapidapi-manage-routes.md
slug: rapidapi
tags:
- API Marketplace
- API Management
- API Testing
- API Gateway
- API Design
- Enterprise
- Developer Tools
- RapidAPI
website: https://rapidapi.com/
---
