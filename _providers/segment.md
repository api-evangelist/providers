---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://segment.com'', ''status'': 302, ''note'': ''declared website redirects to https://www.twilio.com/en-us/segment — a different registrable domain (segment.com -> twilio.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Twilio Segment Agentic Access
  operation_count: 66
  slug: segment-agentic-access
  summary_line: 66 operations · 34 acting
api_count: 4
apis:
- baseURL: https://api.segment.io/v1
  baseurl_source: contract
  description: Operations for merging two user identities together.
  name: segment Alias API
  phrasing_intents:
  - id: alias
    intent: Merge two user identities
    question: How do I link a signed-in user to the anonymous user they were before signing up?
  phrasing_ops: 1
  slug: segment-alias-api
- baseURL: https://api.segment.io/v1
  baseurl_source: contract
  description: Operations for sending multiple calls in a single request.
  name: segment Batch API
  phrasing_intents:
  - id: batch
    intent: Send a batch of events
    question: How do I send many identify, track or page calls in one request?
  phrasing_ops: 1
  slug: segment-batch-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for browsing the Segment catalog of available sources and destination integrations.
  name: segment Catalog API
  phrasing_intents:
  - id: listCatalogSources
    intent: List source integrations in the catalog
    question: Which source integrations are available in the Segment catalog?
  - id: getCatalogSource
    intent: Get a source integration from the catalog
    question: How do I look up one source integration by its metadata ID?
  - id: listCatalogDestinations
    intent: List destination integrations in the catalog
    question: Which destination integrations are available in the Segment catalog?
  - id: getCatalogDestination
    intent: Get a destination integration from the catalog
    question: How do I look up one destination integration by its metadata ID?
  phrasing_ops: 4
  slug: segment-catalog-api
- baseURL: https://platform.segmentapis.com/v1beta
  baseurl_source: contract
  description: Operations for managing destinations where collected data is sent.
  name: segment Destinations API
  phrasing_intents:
  - id: listDestinations
    intent: List destinations on a source
    question: Which destinations are connected to a source in my workspace?
  - id: createDestination
    intent: Connect a new destination to a source
    question: How do I send data from a source to a new destination?
  - id: getDestination
    intent: Get a destination on a source
    question: Is a particular destination on my source enabled?
  - id: updateDestination
    intent: Enable, disable or reconfigure a destination
    question: Can I turn a destination on or off without deleting it?
  - id: deleteDestination
    intent: Disconnect a destination from a source
    question: How do I stop a source sending data to a destination?
  - id: getDestinations
    intent: List all destinations in a workspace
    question: Which destinations exist across my whole workspace?
  - id: postDestinations
    intent: Create a destination connected to a source
    question: How do I create a destination and connect it to a source in one step?
  - id: getDestinationsByDestinationId
    intent: Get a destination by ID
    question: What settings does a destination have when I only know its ID?
  phrasing_ops: 10
  slug: segment-destinations-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for retrieving events associated with a user or account profile.
  name: segment Events API
  phrasing_intents:
  - id: getUserEvents
    intent: Get a user's events
    question: What actions has a particular user taken?
  phrasing_ops: 1
  slug: segment-events-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for retrieving external identifiers linked to a user or account profile.
  name: segment External IDs API
  phrasing_intents:
  - id: getUserExternalIds
    intent: Get the external IDs for a user
    question: Which external IDs are linked to a particular user profile?
  - id: getAccountExternalIds
    intent: Get the external IDs for an account
    question: What external IDs are associated with an account profile?
  phrasing_ops: 2
  slug: segment-external-ids-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for managing custom functions that transform or enrich data flowing through Segment.
  name: segment Functions API
  phrasing_intents:
  - id: listFunctions
    intent: List custom functions in the workspace
    question: Which custom functions have I written in my workspace?
  - id: createFunction
    intent: Create a custom function
    question: How do I write a custom function that runs on every event?
  - id: getFunction
    intent: Get a custom function
    question: What code does a particular function contain?
  - id: updateFunction
    intent: Update a custom function
    question: Can I change the code of an existing function?
  - id: deleteFunction
    intent: Delete a custom function
    question: How do I remove a custom function I no longer use?
  phrasing_ops: 5
  slug: segment-functions-api
- baseURL: https://api.segment.io/v1
  baseurl_source: contract
  description: Operations for associating users with groups or organizations.
  name: segment Group API
  phrasing_intents:
  - id: group
    intent: Record which company a user belongs to
    question: How do I record that a user is part of a company or organization?
  phrasing_ops: 1
  slug: segment-group-api
- baseURL: https://api.segment.io/v1
  baseurl_source: contract
  description: Operations for identifying users and associating traits with them.
  name: segment Identify API
  phrasing_intents:
  - id: identify
    intent: Record a user's traits
    question: How do I record a user's email and name in Segment?
  phrasing_ops: 1
  slug: segment-identify-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for managing labels used to organize and control access to workspace resources.
  name: segment Labels API
  phrasing_intents:
  - id: listLabels
    intent: List labels in the workspace
    question: What labels are defined in my Segment workspace?
  - id: createLabel
    intent: Create a label
    question: How do I create a new label to organize sources or destinations?
  - id: deleteLabel
    intent: Delete a label
    question: How do I remove a label from my workspace?
  phrasing_ops: 3
  slug: segment-labels-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for retrieving linked profiles and relationships.
  name: segment Links API
  phrasing_intents:
  - id: getUserLinks
    intent: List linked profiles for a user
    question: Which account-level profiles is a given user linked to?
  phrasing_ops: 1
  slug: segment-links-api
- baseURL: https://api.segment.io/v1
  baseurl_source: contract
  description: Operations for recording page views on websites.
  name: segment Page API
  phrasing_intents:
  - id: page
    intent: Record a page view
    question: How do I record that a user viewed a page on my website?
  phrasing_ops: 1
  slug: segment-page-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for retrieving user and account profile data from Segment Unify.
  name: segment Profiles API
  phrasing_intents:
  - id: getUserMetadata
    intent: Get metadata for a user profile
    question: When was a user profile created and last updated?
  phrasing_ops: 1
  slug: segment-profiles-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for managing data privacy regulations and suppression requests.
  name: segment Regulations API
  phrasing_intents:
  - id: listRegulations
    intent: List data privacy regulation requests
    question: Which suppression or deletion requests are open in my workspace?
  - id: createRegulation
    intent: Submit a suppression or deletion request
    question: How do I suppress a customer's data under a privacy regulation?
  phrasing_ops: 2
  slug: segment-regulations-api
- baseURL: https://api.segment.io/v1
  baseurl_source: contract
  description: Operations for recording screen views in mobile applications.
  name: segment Screen API
  phrasing_intents:
  - id: screen
    intent: Record a screen view in a mobile app
    question: How do I record that a user opened a screen in my mobile app?
  phrasing_ops: 1
  slug: segment-screen-api
- baseURL: https://platform.segmentapis.com/v1beta
  baseurl_source: contract
  description: Operations for managing data collection sources within a workspace.
  name: segment Sources API
  phrasing_intents:
  - id: listSources
    intent: List sources in a workspace
    question: Which sources exist in a workspace?
  - id: createSource
    intent: Create a source in a workspace
    question: How do I add a new source to a workspace?
  - id: getSource
    intent: Get a source by name in a workspace
    question: What are the settings of a source named in a workspace?
  - id: deleteSource
    intent: Delete a source from a workspace
    question: How do I remove a source from a workspace by name?
  - id: getSources
    intent: List all sources in the workspace
    question: Can I list every source in my workspace with its write key?
  - id: postSources
    intent: Create a source with a slug and metadata
    question: How do I create a source using a slug and metadata ID?
  - id: getSourcesBySourceId
    intent: Get a source by ID
    question: What are the settings of a source when I know its ID?
  - id: updateSource
    intent: Update a source's settings
    question: How do I change the settings of an existing source?
  phrasing_ops: 9
  slug: segment-sources-api
- baseURL: https://api.segment.io/v1
  baseurl_source: contract
  description: Operations for tracking events and actions performed by users.
  name: segment Track API
  phrasing_intents:
  - id: track
    intent: Record a user action
    question: How do I record a user clicking a button?
  phrasing_ops: 1
  slug: segment-track-api
- baseURL: https://platform.segmentapis.com/v1beta
  baseurl_source: contract
  description: Operations for managing tracking plans that enforce data schemas.
  name: segment Tracking Plans API
  phrasing_intents:
  - id: listTrackingPlans
    intent: List tracking plans in a workspace
    question: Which tracking plans exist in my workspace?
  - id: createTrackingPlan
    intent: Create a tracking plan in a workspace
    question: How do I create a new tracking plan in a workspace?
  - id: getTrackingPlans
    intent: List tracking plans across the workspace
    question: What tracking plans exist across my whole workspace?
  - id: postTrackingPlans
    intent: Create a tracking plan with rules
    question: How do I create a tracking plan with its own rules?
  - id: getTrackingPlan
    intent: Get a tracking plan by ID
    question: How do I look up one tracking plan by its ID?
  - id: updateTrackingPlan
    intent: Update a tracking plan's name or description
    question: Can I rename an existing tracking plan?
  - id: deleteTrackingPlan
    intent: Delete a tracking plan
    question: How do I delete a tracking plan from the workspace?
  phrasing_ops: 7
  slug: segment-tracking-plans-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for retrieving computed and custom traits for user and account profiles.
  name: segment Traits API
  phrasing_intents:
  - id: getUserTraits
    intent: Get a user's traits
    question: What traits are stored for a customer by their email address?
  - id: getAccountTraits
    intent: Get an account's traits
    question: What traits are stored for a company account?
  phrasing_ops: 2
  slug: segment-traits-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for managing transformations that modify event data before it reaches destinations.
  name: segment Transformations API
  phrasing_intents:
  - id: listTransformations
    intent: List source transformations
    question: Which transformations are applied to my sources?
  - id: createTransformation
    intent: Create a source transformation
    question: How do I rename events or properties as they flow from a source?
  - id: getTransformation
    intent: Get a transformation
    question: What condition and property renames does a transformation use?
  - id: updateTransformation
    intent: Update a transformation
    question: How do I rename an event after a transformation?
  - id: deleteTransformation
    intent: Delete a transformation
    question: How do I remove a transformation from a source?
  phrasing_ops: 5
  slug: segment-transformations-api
- baseURL: https://api.segmentapis.com
  baseurl_source: declared
  description: Operations for managing data warehouse connections, including creating and configuring warehouse destinations.
  name: segment Warehouses API
  phrasing_intents:
  - id: listWarehouses
    intent: List data warehouse connections
    question: Which data warehouses are connected to my workspace?
  - id: createWarehouse
    intent: Connect a new data warehouse
    question: How do I connect a new warehouse to my workspace?
  - id: getWarehouse
    intent: Get a warehouse connection
    question: How do I look up one warehouse connection by ID?
  - id: updateWarehouse
    intent: Update a warehouse connection
    question: How do I turn off a warehouse connection without deleting it?
  - id: deleteWarehouse
    intent: Delete a warehouse connection
    question: How do I disconnect a warehouse from my workspace?
  phrasing_ops: 5
  slug: segment-warehouses-api
- baseURL: https://platform.segmentapis.com/v1beta
  baseurl_source: contract
  description: Operations for retrieving workspace information and configuration.
  name: segment Workspaces API
  phrasing_intents:
  - id: getWorkspace
    intent: Look up a workspace by name
    question: How do I get the details of a workspace when I know its name?
  - id: getWorkspace
    intent: Get my workspace
    question: Which workspace does my access token belong to?
  phrasing_ops: 2
  slug: segment-workspaces-api
artifact_total: 106
asyncapis:
- description: 'Segment Webhooks submit real-time user data to HTTP endpoints as POST requests. When configured as a destination, Segment forwards identify, track, page, screen, group, and alias events to up to five '
  name: Segment Webhook Events
  slug: segment-webhooks-asyncapi
collections:
- collection_type: open
  name: Segment Config Alias API
  slug: open-segment-alias-api
- collection_type: open
  name: Segment Config Alias Batch API
  slug: open-segment-batch-api
- collection_type: open
  name: Segment Config Alias Catalog API
  slug: open-segment-catalog-api
- collection_type: open
  name: Segment Config API
  slug: open-segment-config-api
- collection_type: open
  name: Segment Config Alias Destinations API
  slug: open-segment-destinations-api
- collection_type: open
  name: Segment Config Alias Events API
  slug: open-segment-events-api
- collection_type: open
  name: Segment Config Alias External IDs API
  slug: open-segment-external-ids-api
- collection_type: open
  name: Segment Config Alias Functions API
  slug: open-segment-functions-api
- collection_type: open
  name: Segment Config Alias Group API
  slug: open-segment-group-api
- collection_type: open
  name: Segment HTTP Tracking API
  slug: open-segment-http-tracking-api
- collection_type: open
  name: Segment Config Alias Identify API
  slug: open-segment-identify-api
- collection_type: open
  name: Segment Config Alias Labels API
  slug: open-segment-labels-api
- collection_type: open
  name: Segment Config Alias Links API
  slug: open-segment-links-api
- collection_type: open
  name: Segment Config Alias Page API
  slug: open-segment-page-api
- collection_type: open
  name: Segment Config Alias Pixel Tracking API
  slug: open-segment-pixel-tracking-api
- collection_type: open
  name: Segment Profile API
  slug: open-segment-profile-api
- collection_type: open
  name: Segment Config Alias Profiles API
  slug: open-segment-profiles-api
- collection_type: open
  name: Segment Public API
  slug: open-segment-public-api
- collection_type: open
  name: Segment Config Alias Regulations API
  slug: open-segment-regulations-api
- collection_type: open
  name: Segment Config Alias Screen API
  slug: open-segment-screen-api
- collection_type: open
  name: Segment Config Alias Sources API
  slug: open-segment-sources-api
- collection_type: open
  name: Segment Config Alias Track API
  slug: open-segment-track-api
- collection_type: open
  name: Segment Config Alias Tracking Plans API
  slug: open-segment-tracking-plans-api
- collection_type: open
  name: Segment Config Alias Traits API
  slug: open-segment-traits-api
- collection_type: open
  name: Segment Config Alias Transformations API
  slug: open-segment-transformations-api
- collection_type: open
  name: Segment Config Alias Warehouses API
  slug: open-segment-warehouses-api
- collection_type: open
  name: Segment Config Alias Workspaces API
  slug: open-segment-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/segment/plans/segment-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/segment-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/segment/rate-limits/segment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/segment-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/segment/finops/segment-finops.yml
  title: ''
  type: FinOps
  url: finops/segment-finops.yml
- group: other
  href: https://artifacts.apis.io/segment/capabilities/segment-capability-edges.yml
  title: Twilio Segment Business Capability Map
  type: CapabilityMap
  url: capabilities/segment-capability-edges.yml
- group: other
  title: Twilio
  type: ParentCompany
  url: https://apis.io/providers/twilio/
- group: company
  title: ''
  type: Website
  url: https://segment.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.twilio.com/docs/segment
- group: docs
  title: ''
  type: Documentation
  url: https://www.twilio.com/docs/segment
- group: docs
  title: ''
  type: APIReference
  url: https://docs.segmentapis.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.twilio.com/docs/segment/api
- group: commercial
  title: ''
  type: Pricing
  url: https://segment.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.segment.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://segment.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://segment.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://segment.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.segment.com
- group: agent
  href: https://artifacts.apis.io/segment/agentic-access/segment-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/segment-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/segment/security/segment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segment-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/segment/authentication/segment-authentication.yml
  title: ''
  type: Authentication
  url: authentication/segment-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/segmentio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/segment-io
- group: design
  href: https://artifacts.apis.io/segment/json-ld/segment-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/segment-context.jsonld
- group: docs
  href: https://artifacts.apis.io/segment/json-schema/segment-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/segment-event-schema.json
- group: docs
  href: https://artifacts.apis.io/segment/json-schema/segment-source-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/segment-source-schema.json
- group: docs
  href: https://artifacts.apis.io/segment/json-schema/segment-destination-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/segment-destination-schema.json
created: '2026-05-19'
description: 'Twilio Segment is a customer data platform that collects, cleans, and routes customer data to hundreds of downstream tools for analytics, marketing, and data warehousing. Its surface spans event collection (the HTTP Tracking API with identify, track, page, screen, group and alias calls, plus a pixel endpoint for environments where JavaScript cannot run), a Public API for programmatic management of workspaces, sources, destinations, warehouses, tracking plans, functions and transformations, Unify for identity resolution, Engage for audiences, Protocols for tracking-plan governance, Reverse ETL for warehouse-to-tool syncs, and connections to 90+ warehouses including BigQuery, Snowflake and Databricks. Segment was acquired by Twilio in a $3.2B all-stock deal completed in 2020 and now sits inside Twilio''s platform; Twilio completed an operational review in March 2024 and retained the business despite activist-investor pressure to divest. The docs, pricing and legal pages have
  moved onto twilio.com, and the legacy Segment Analytics libraries for iOS and Android reached full sunset on 2026-03-31. The older Config API is deprecated — no new tokens have been issued since early 2024 — with the Public API as the recommended replacement. The Public API host is authenticated: api.segmentapis.com returns 401 anonymously, and no OpenAPI is publicly fetchable (see x-evidence).'
features:
- Free Developer plan up to ~1,000 visitors and 2 sources
- Customer Data Pipeline custom-quoted via sales
- Customer Data Platform (Unify + Engage) custom-quoted
- 700+ destinations including warehouses, advertising, analytics
- Tracking API up to 30,000 events/sec/source
- Public API at 600 req/min/workspace
- Functions for custom source/destination logic
- Reverse ETL for warehouse-to-tool syncs
- Identity resolution via Unify
- AI-powered audiences and predictions
- Generative audiences
- Protocols add-on for tracking plan governance
- OAuth 2.0 + workspace API tokens
- HIPAA-eligible regional CDP options
- Dedicated CSM on CDP plan
- Connections to 90+ warehouses including BigQuery, Snowflake, Databricks
finops:
- has_sources: true
  method: derived
  name: Twilio Segment Finops
  primary_unit: ''
  service_category: ''
  slug: segment-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/segment.png
json_schemas:
- name: AliasCall
  property_count: 6
  slug: segment-aliascall
- name: BatchCall
  property_count: 3
  slug: segment-batchcall
- name: CatalogDestination
  property_count: 7
  slug: segment-catalogdestination
- name: CatalogSource
  property_count: 6
  slug: segment-catalogsource
- name: Context
  property_count: 7
  slug: segment-context
- name: Cursor
  property_count: 4
  slug: segment-cursor
- name: Segment Destination
  property_count: 7
  slug: segment-destination
- name: DestinationConfig
  property_count: 4
  slug: segment-destinationconfig
- name: Error
  property_count: 2
  slug: segment-error
- name: ErrorResponse
  property_count: 2
  slug: segment-errorresponse
- name: Segment Event
  property_count: 16
  slug: segment-event
- name: ExternalId
  property_count: 6
  slug: segment-externalid
- name: Function
  property_count: 9
  slug: segment-function
- name: FunctionSetting
  property_count: 6
  slug: segment-functionsetting
- name: GroupCall
  property_count: 8
  slug: segment-groupcall
- name: IdentifyCall
  property_count: 7
  slug: segment-identifycall
- name: Integrations
  property_count: 0
  slug: segment-integrations
- name: Label
  property_count: 3
  slug: segment-label
- name: PageCall
  property_count: 8
  slug: segment-pagecall
- name: Pagination
  property_count: 3
  slug: segment-pagination
- name: Regulation
  property_count: 6
  slug: segment-regulation
- name: ScreenCall
  property_count: 8
  slug: segment-screencall
- name: Segment Source
  property_count: 9
  slug: segment-source
- name: SuccessResponse
  property_count: 1
  slug: segment-successresponse
- name: TrackCall
  property_count: 8
  slug: segment-trackcall
- name: TrackingPlan
  property_count: 5
  slug: segment-trackingplan
- name: TrackingPlanRule
  property_count: 4
  slug: segment-trackingplanrule
- name: Transformation
  property_count: 9
  slug: segment-transformation
- name: Warehouse
  property_count: 4
  slug: segment-warehouse
- name: Workspace
  property_count: 4
  slug: segment-workspace
json_structures:
- name: Twilio Segment Structure
  property_count: 0
  slug: segment-structure
jsonld:
- class_count: 0
  name: Segment Context
  property_count: 9
  slug: segment-context
layout: provider
modified: '2026-05-19'
name: Twilio Segment
nav: Providers
network: true
overview: 'Twilio Segment publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including segment Alias API, segment Batch API, segment Catalog API, and 19 more. Tagged areas include Company, Customer Data Platform, CDP, Identity Resolution, and Event Streaming.


  The Twilio Segment catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Twilio Segment''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, authentication, and 19 more developer resources.'
plans:
- name: Twilio Segment Plans Pricing
  plan_count: 2
  slug: segment-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Twilio Segment Rate Limits
  slug: segment-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Twilio Segment — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: segment-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Twilio Segment — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: segment-jsonschema-spectral-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.37
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.5
    catalog_earned_first_party: 8.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 68.0
    developer_ergonomics: 48.8
    discoverability: 71.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/segment/segment-2026-06-20T193639.png
security:
- kind: authentication
  name: Twilio Segment Authentication
  slug: segment-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Twilio Segment Domain Security
  slug: segment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: segment
tags:
- Company
- Customer Data Platform
- CDP
- Identity Resolution
- Event Streaming
- Reverse ETL
- Data Pipeline
- Customer Data
- Analytics
- Acquired
website: https://segment.com
---
