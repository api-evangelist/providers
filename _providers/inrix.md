---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Real-time, historical and predicted speed, travel time and reference speed for INRIX XD and TMC road segments, queried by bounding box, radius, point, segment set or corridor.
  name: INRIX Segment Speed API
  slug: inrix-segment-speed-api
- description: Roadway incident, construction, flow, event and hazard alerts within a bounding box, radius or along a route, with TMC and OpenLR location referencing and TPEG-style event codes.
  name: INRIX Safety Alerts (Incidents) API
  slug: inrix-safety-alerts-incidents-api
- description: Pre-rendered raster traffic tiles for map overlays, addressed by quadkey and rendered from live INRIX speed data.
  name: INRIX Traffic Tiles API
  slug: inrix-traffic-tiles-api
- description: Fuel station locations, brands, amenities and current fuel prices by grade, searchable by bounding box, radius or station identifier.
  name: INRIX Fuel Stations API
  slug: inrix-fuel-stations-api
- description: Detects and reports sudden, unexpected slowdowns on the road network so vehicles and drivers can be warned ahead of a hazard.
  name: INRIX Dangerous Slowdowns API
  slug: inrix-dangerous-slowdowns-api
- description: Ranked collision and safety risk scoring for road segments, used to identify the most dangerous roads and intersections in a geography.
  name: INRIX Dangerous Roads API
  slug: inrix-dangerous-roads-api
- description: Aggregated, anonymized trip origin-destination counts into and out of a defined trade area or location polygon, for retail site selection and location analytics.
  name: INRIX Trade Area Trips API
  slug: inrix-trade-area-trips-api
- description: Trip volume and travel-behaviour trend reports over time for a geography, including seasonal adjustment and data-quality metadata.
  name: INRIX Trip Trends Reports API
  slug: inrix-trip-trends-reports-api
- description: 'Asynchronous report and bulk speed-data downloader for INRIX Roadway Analytics: submit a report request, poll its status and retrieve the generated dataset.'
  name: INRIX Roadway Analytics Data Downloader API
  slug: inrix-roadway-analytics-data-downloader-api
- description: Queries and downloads static INRIX data deliverables organized by product, dataset and file - beginning with map releases (XD added/removed/replaced, TMC changes, OpenLR dictionaries, shapefiles and G
  name: INRIX Data Download Service
  slug: inrix-data-download-service
- description: 'Inbound data streams for partners contributing probe data to INRIX: batched JSON POSTs of GPS points, extended floating car data (XFCD) readings, and parking events, consumed asynchronously with sub-s'
  name: INRIX Data Upload Service (GPS, XFCD and Parking Event Streams)
  slug: inrix-data-upload-service-gps-xfcd-and-parking-event-streams
- description: Reports the current INRIX map and XD network version in use, so consumers can align segment identifiers with the correct map release.
  name: INRIX Gateway Map Version API
  slug: inrix-gateway-map-version-api
- description: The long-standing INRIX Connected Services gateway (Inrix.ashx), which serves routing, drive time polygons, traffic cameras, road speed at points, segment sets and speed buckets through Action-style r
  name: INRIX Connected Services Gateway API
  slug: inrix-connected-services-gateway-api
- description: Delivers INRIX traffic, incident, parking, weather and fuel content in TISA TPEG format over HTTP POST sessions, with incremental deltas, configurable content radii, compression and encryption for emb
  name: INRIX TPEG Connect
  slug: inrix-tpeg-connect
- description: Anonymized visit counts and dwell analytics for points of interest and custom polygons, derived from INRIX device and vehicle movement data.
  name: INRIX Visits Analytics API
  slug: inrix-visits-analytics-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: The accounts API from INRIX — 1 operation(s) for accounts.
  name: INRIX Accounts API
  phrasing_intents:
  - id: accounts_mobile_delete_delete
    intent: Delete a user account from the mobile app
    question: How do I delete a user's account from the mobile app?
  phrasing_ops: 1
  slug: inrix-accounts-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: The Application API from INRIX — 9 operation(s) for application.
  name: INRIX Application API
  phrasing_intents:
  - id: Application_Get
    intent: List applications
    question: What applications are registered in the system?
  - id: Application_Post
    intent: Create an application
    question: How do I register a new application with the system?
  - id: getV1ApplicationsByAppId
    intent: Get an application
    question: What are the details of one application?
  - id: Application_Put
    intent: Update an application
    question: How do I change an application's name or status?
  - id: Application_Delete
    intent: Delete an application
    question: How do I remove an application?
  - id: Application_GetByVendor
    intent: Find an application by vendor
    question: Which application is registered to a given vendor?
  - id: Application_GetAppToken
    intent: Get an application's token
    question: How do I get the token for an application?
  - id: Application_OAuth2Token
    intent: Get an OAuth2 token for an application
    question: How do I get an OAuth2 access token for an application?
  phrasing_ops: 17
  slug: inrix-application-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: The Auth API from INRIX — 6 operation(s) for auth.
  name: INRIX Auth API
  phrasing_intents:
  - id: Auth_CheckToken
    intent: Check whether a token is valid
    question: Is my current user token still valid?
  - id: Auth_Signin
    intent: Sign in with a hash token
    question: How do I sign in a user with a hash token?
  - id: Auth_OAuth2Token
    intent: Get an OAuth2 token for a user
    question: How do I exchange a username and password for an OAuth2 access token?
  - id: Auth_SocialSignin
    intent: Sign in a user with a social provider
    question: How do I sign in a user who logged in with a social account?
  - id: Auth_Signout
    intent: Sign out the current user
    question: How do I sign the current user out?
  - id: Auth_RenewToken
    intent: Renew an expired access token
    question: How do I get a new access token with a refresh token?
  phrasing_ops: 6
  slug: inrix-auth-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: The Developer API from INRIX — 2 operation(s) for developer.
  name: INRIX Developer API
  phrasing_intents:
  - id: Developer_Get
    intent: Get my developer account
    question: How do I look up my own developer account details?
  - id: Developer_Post
    intent: Create a developer account
    question: How do I create a new developer account?
  - id: getV1DevelopersByDevId
    intent: Get a developer account
    question: How do I look up a developer account by its ID?
  - id: Developer_Put
    intent: Update a developer account
    question: How do I change the details on an existing developer account?
  phrasing_ops: 4
  slug: inrix-developer-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: The Device API from INRIX — 3 operation(s) for device.
  name: INRIX Device API
  phrasing_intents:
  - id: Device_Put
    intent: Update or register a device
    question: How do I register a new mobile device with push notifications?
  - id: Device_GetUserDevices
    intent: List a user's connected devices
    question: Which devices are registered to a user?
  - id: Device_DeleteDevices
    intent: Remove a user's registered devices
    question: How do I unregister all devices for a user?
  - id: Device_ConnHeartbeat
    intent: Send a device connection heartbeat
    question: How do I keep a device connection alive?
  phrasing_ops: 4
  slug: inrix-device-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: The Metadata API from INRIX — 1 operation(s) for metadata.
  name: INRIX Metadata API
  phrasing_intents:
  - id: intersectionMetadata
    intent: Get intersection metadata
    question: How do I get metadata for a set of intersections?
  phrasing_ops: 1
  slug: inrix-metadata-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: The Metrics API from INRIX — 2 operation(s) for metrics.
  name: INRIX Metrics API
  phrasing_intents:
  - id: intersectionAvailability
    intent: Check availability of intersection metrics
    question: Are intersection metrics available for a given date range?
  - id: intersectionMetrics
    intent: Request intersection metrics
    question: How do I get traffic metrics for a set of intersections?
  phrasing_ops: 2
  slug: inrix-metrics-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: APIs for managing intersection namespace subscriptions
  name: INRIX Namespace Management API
  phrasing_intents:
  - id: deleteNamespace
    intent: Delete a namespace and its data
    question: How do I delete a namespace and all its intersection subscription data?
  - id: updateNamespace
    intent: Update a namespace's subscription status
    question: How do I change the subscription status of a namespace?
  - id: searchNamespaces
    intent: Check intersection subscription status across namespaces
    question: Which of my namespaces are provisioned and at which map version?
  phrasing_ops: 3
  slug: inrix-namespace-management-api
- baseURL: https://uas-api.inrix.com
  baseurl_source: declared
  description: The User API from INRIX — 18 operation(s) for user.
  name: INRIX User API
  phrasing_intents:
  - id: User_GetPrincipalsByResource
    intent: List users with a permission on a resource
    question: Which users have a given permission on a resource?
  - id: User_Post
    intent: Create a user account
    question: How do I create a new user account with an email and password?
  - id: User_GetPrincipalsByResource2
    intent: List users with a permission on a resource (legacy)
    question: Can I list users who hold a permission on a resource using the older endpoint?
  - id: User_GetMultipleUsers2
    intent: Look up several users by device status
    question: How do I fetch several users whose devices are offline?
  - id: User_getusersbydeveloper
    intent: List users created by a developer
    question: Which users were created by a particular developer?
  - id: User_Get
    intent: Get a user account
    question: How do I look up one user's account details?
  - id: User_Post1
    intent: Create a user account on the RDS1 endpoint
    question: How do I create a user account through the RDS1 endpoint?
  - id: User_Post2
    intent: Create a user account on the RDS2 endpoint
    question: How do I create a user account through the RDS2 endpoint?
  phrasing_ops: 24
  slug: inrix-user-api
- baseURL: https://segment-api.inrix.com
  baseurl_source: declared
  description: The Caniparkhere API from INRIX — 1 operation(s) for caniparkhere.
  name: INRIX Caniparkhere API
  phrasing_intents:
  - id: api_caniparkhere_list
    intent: Find the nearest parking segments and rates
    question: Which parking segments are nearest to a coordinate?
  phrasing_ops: 1
  slug: inrix-caniparkhere-api
- baseURL: https://segment-api.inrix.com
  baseurl_source: declared
  description: The Openspots API from INRIX — 2 operation(s) for openspots.
  name: INRIX Openspots API
  phrasing_intents:
  - id: api_openspots_events_list
    intent: Search open parking spots events
    question: Which open parking spots events match a keyword?
  - id: api_openspots_events_read
    intent: Get an open parking spots event
    question: What details are in one open parking spots event?
  phrasing_ops: 2
  slug: inrix-openspots-api
- baseURL: https://segment-api.inrix.com
  baseurl_source: declared
  description: The Application Management API from INRIX — 9 operation(s) for application management.
  name: INRIX Application Management API
  phrasing_intents:
  - id: ApplicationManagement_Ping
    intent: Ping the application management service
    question: Is the application management service up?
  - id: ApplicationManagement_GetApplicationContext
    intent: Get the application context
    question: What application context is the service running in?
  - id: ApplicationManagement_GetApplicationStatus
    intent: Get the application status
    question: Is the application running and healthy?
  - id: ApplicationManagement_GetCaches
    intent: List application caches
    question: Which caches does the application manage?
  - id: ApplicationManagement_ClearCache
    intent: Clear an application cache
    question: How do I clear a stale cache?
  - id: ApplicationManagement_RefreshCache
    intent: Refresh an application cache
    question: Can I force a cache to reload its data?
  - id: ApplicationManagement_GetCacheContent
    intent: Get an application cache's content
    question: What is stored in a particular cache?
  - id: ApplicationManagement_RecycleApplication
    intent: Recycle the application
    question: How do I restart the application process?
  phrasing_ops: 9
  slug: inrix-application-management-api
- baseURL: https://segment-api.inrix.com
  baseurl_source: declared
  description: The Email Template API from INRIX — 2 operation(s) for email template.
  name: INRIX Email Template API
  phrasing_intents:
  - id: EmailTemplate_Get
    intent: Get an email template
    question: How do I fetch a stored email template by id?
  - id: EmailTemplate_Put
    intent: Update an email template
    question: How do I change the subject or body of an existing email template?
  - id: EmailTemplate_Delete
    intent: Delete an email template
    question: How do I delete an email template I no longer use?
  - id: getV1Emailtemplates
    intent: List email templates
    question: Which email templates are saved in the system?
  - id: EmailTemplate_Post
    intent: Create an email template
    question: How do I save a new email template with a subject and body?
  phrasing_ops: 5
  slug: inrix-email-template-api
- baseURL: https://segment-api.inrix.com
  baseurl_source: declared
  description: The User Group API from INRIX — 8 operation(s) for user group.
  name: INRIX User Group API
  phrasing_intents:
  - id: UserGroup_Get
    intent: Get a user group
    question: How do I look up a user group by id?
  - id: UserGroup_GetByName
    intent: Find a user group by name
    question: How do I find a user group when I only know its name?
  - id: UserGroup_Post
    intent: Create a user group
    question: How do I create a new user group?
  - id: UserGroup_GetMembers
    intent: List the members of a user group
    question: Who belongs to a particular user group?
  - id: UserGroup_AddMembers
    intent: Add members to a user group
    question: How do I add users to an existing user group?
  - id: UserGroup_GetUserGroupsByAdmin
    intent: Find user groups a user administers
    question: Which user groups is a given user an admin of?
  - id: UserGroup_DeleteMembers
    intent: Remove a member from a user group
    question: How do I remove a user from a group?
  - id: UserGroup_Put
    intent: Update a user group
    question: How do I rename an existing user group?
  phrasing_ops: 14
  slug: inrix-user-group-api
artifact_total: 38
collections:
- collection_type: open
  name: INRIX Parkme API
  slug: open-inrix-parkme-openapi-original
- collection_type: open
  name: INRIX Analytics Webservice Template API
  slug: open-inrix-signals-analytics-openapi-original
- collection_type: open
  name: Inrix.UserAccounts.Web
  slug: open-inrix-user-accounts-openapi-original
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://inrix.com/feed/
- group: other
  href: https://artifacts.apis.io/inrix/capabilities/inrix-capability-edges.yml
  title: INRIX Business Capability Map
  type: CapabilityMap
  url: capabilities/inrix-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/inrix/overlays/inrix-user-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/inrix-user-accounts-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/inrix/skills/inrix-authenticate-and-call.md
  title: ''
  type: AgentSkill
  url: skills/inrix-authenticate-and-call.md
- group: agent
  href: https://artifacts.apis.io/inrix/skills/inrix-manage-applications-and-users.md
  title: ''
  type: AgentSkill
  url: skills/inrix-manage-applications-and-users.md
- group: other
  href: https://artifacts.apis.io/inrix/overlays/inrix-parkme-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/inrix-parkme-overlay.yaml
- group: other
  href: https://artifacts.apis.io/inrix/overlays/inrix-signals-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/inrix-signals-analytics-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/inrix/skills/inrix-query-signals-intersection-metrics.md
  title: ''
  type: AgentSkill
  url: skills/inrix-query-signals-intersection-metrics.md
- group: agent
  href: https://artifacts.apis.io/inrix/mcp/inrix-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/inrix-mcp.yml
- group: auth
  href: https://artifacts.apis.io/inrix/security/inrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inrix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inrix/authentication/inrix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inrix-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://inrix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://inrix.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inrix.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inrix.com/traffic/general_info/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.inrix.com/authentication/getting_authorized/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.inrix.com/authentication/getting_authorized/
- group: start
  title: ''
  type: Console
  url: https://iq.inrix.com/
- group: start
  title: ''
  type: SignUp
  url: https://iq.inrix.com/
- group: start
  title: ''
  type: Login
  url: https://iq.inrix.com/?l=1
- group: operate
  title: ''
  type: Support
  url: mailto:support@inrix.com
- group: company
  title: ''
  type: Blog
  url: https://inrix.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/INRIX
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inrix.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.inrix.com/parking/change_log/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inrix.com/site-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inrix.com/site-privacy-policy/
- group: other
  title: ''
  type: Glossary
  url: https://docs.inrix.com/reference/glossary/
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.inrix.com/reference/errorstatusids/
- group: build
  title: ''
  type: SDK
  url: https://docs.inrix.com/sdk/general/
- group: commercial
  title: ''
  type: Pricing
  url: https://inrix.com/contact/
- group: design
  href: https://artifacts.apis.io/inrix/errors/inrix-error-codes.yml
  title: INRIX statusId registry (360 codes)
  type: ErrorCatalog
  url: errors/inrix-error-codes.yml
- group: design
  href: https://artifacts.apis.io/inrix/errors/inrix-problem-types.yml
  title: Error responses derived from the INRIX contracts
  type: ErrorCatalog
  url: errors/inrix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inrix/conventions/inrix-conventions.yml
  title: INRIX API conventions
  type: Conventions
  url: conventions/inrix-conventions.yml
- group: design
  href: https://artifacts.apis.io/inrix/lifecycle/inrix-lifecycle.yml
  title: INRIX versioning, environments and status
  type: Lifecycle
  url: lifecycle/inrix-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/inrix/changelog/inrix-changelog.yml
  title: INRIX parking and SDK release notes
  type: ChangeLog
  url: changelog/inrix-changelog.yml
- group: start
  href: https://artifacts.apis.io/inrix/sandbox/inrix-sandbox.yml
  title: INRIX beta, sandbox and qa environments
  type: Sandbox
  url: sandbox/inrix-sandbox.yml
- group: build
  href: https://artifacts.apis.io/inrix/packages/inrix-packages.yml
  title: INRIX client libraries
  type: Packages
  url: packages/inrix-packages.yml
- group: build
  href: https://artifacts.apis.io/inrix/packages/inrix-packages.yml
  title: INRIX mobile client SDKs
  type: SDKs
  url: packages/inrix-packages.yml
- group: design
  href: https://artifacts.apis.io/inrix/conformance/inrix-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/inrix-conformance.yml
- group: auth
  href: https://artifacts.apis.io/inrix/conformance/inrix-conformance.yml
  title: EU-U.S. Data Privacy Framework certification
  type: Compliance
  url: conformance/inrix-conformance.yml
- group: design
  href: https://artifacts.apis.io/inrix/data-model/inrix-data-model.yml
  title: INRIX entity graph
  type: DataModel
  url: data-model/inrix-data-model.yml
- group: agent
  href: https://artifacts.apis.io/inrix/skills/_index.yml
  title: INRIX agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/inrix/llms/inrix-llms.txt
  title: llms.txt for INRIX
  type: LLMsTxt
  url: llms/inrix-llms.txt
- group: commercial
  href: https://artifacts.apis.io/inrix/terms/inrix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inrix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inrix/privacy/inrix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inrix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inrix/eligibility/inrix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inrix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inrix/ai-preferences/inrix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inrix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inrix/data-license/inrix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inrix-data-license.yml
created: '2026-08-01'
description: 'INRIX is a Kirkland, Washington-based transportation analytics company that turns anonymized GPS probe data from connected vehicles, mobile devices and fleets into real-time and historical road intelligence for automakers, cities, departments of transportation, retailers and app developers. Its developer surface is organized around the INRIX IQ platform and documented at docs.inrix.com, spanning Traffic APIs (segment speed, safety alerts/incidents, traffic tiles, routing, drive time polygons, traffic cameras, dangerous slowdowns, fuel stations and TPEG Connect), Parking APIs (INRIX Parking Services 3.0, formerly ParkMe: lots, blocks, occupancy and probability, destinations and reservations), Analytics APIs (trade area trips, trip trends, visits, dangerous roads and Roadway Analytics), Signals intersection analytics, a Data Download Service for map and XD network releases, and data-upload streams for GPS, XFCD and parking events. All access is brokered through the INRIX User
  Accounts System (UAS), which exchanges an appId and a SHA-1 hashToken for a bearer access token used across every product API.'
image: https://docs.inrix.com/images/inrix.png
layout: provider
modified: '2026-10-06'
name: INRIX
nav: Providers
network: true
overview: 'INRIX publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Accounts API, Application API, Auth API, and 26 more. Tagged areas include Transportation, Traffic, Mobility, Parking, and Geospatial.


  The INRIX catalog on APIs.io includes 1 Spectral governance ruleset.


  INRIX''s developer surface includes authentication, documentation, API reference, getting-started guide, developer console, signup flow, support, and 42 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: INRIX API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 8
  slug: inrix-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.11
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.1
  provenance:
    conformance: first-party
    contracts:
      callable: 78.6
      derived: 0
      marker_coverage: 78.6
      total: 14
    mcp: derived
    skills: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/inrix/inrix-2026-08-07T170714.png
security:
- kind: authentication
  name: INRIX Authentication
  slug: inrix-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: INRIX Domain Security
  slug: inrix-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Authenticate against INRIX and call a product API
  slug: inrix-authenticate-and-call
  url: https://artifacts.apis.io/inrix/skills/inrix-authenticate-and-call.md
- name: Provision INRIX applications, users and groups
  slug: inrix-manage-applications-and-users
  url: https://artifacts.apis.io/inrix/skills/inrix-manage-applications-and-users.md
- name: Query INRIX Signals intersection metrics
  slug: inrix-query-signals-intersection-metrics
  url: https://artifacts.apis.io/inrix/skills/inrix-query-signals-intersection-metrics.md
slug: inrix
tags:
- Transportation
- Traffic
- Mobility
- Parking
- Geospatial
- Location Data
- Analytics
- Automotive
- Smart Cities
- Routing
- Connected Vehicles
- Road Network
- Data
- Fleet Management
- Intelligent Transportation Systems
website: https://inrix.com/
---
