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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 42.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: Obtain and use access tokens for the HyperTrack API.
  name: HyperTrack Authentication API
  phrasing_intents:
  - id: postOauthToken
    intent: Get a bearer access token
    question: How do I get a short-lived bearer token to call the HyperTrack API?
  - id: postOauthEmbedToken
    intent: Get a secure embed URL for a view
    question: How do I get a secure URL to embed an order view in my own UI?
  phrasing_ops: 2
  slug: hypertrack-authentication-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The Export API from HyperTrack — 2 operation(s) for export.
  name: HyperTrack Export API
  phrasing_intents:
  - id: postOrdersExport
    intent: Export orders to CSV.gz
    question: How do I export completed orders to a CSV file?
  - id: getOrdersExportByJobId
    intent: Check an order export job
    question: Has my order export finished?
  phrasing_ops: 2
  slug: hypertrack-export-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The Geotags API from HyperTrack — 2 operation(s) for geotags.
  name: HyperTrack Geotags API
  phrasing_intents:
  - id: getGeotags
    intent: List geotags on orders
    question: Which geotags were generated on a particular order?
  - id: getGeotagsByGeotagId
    intent: Get a geotag's timeline
    question: What did a single geotag record show over time?
  phrasing_ops: 2
  slug: hypertrack-geotags-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The Nearby API from HyperTrack — 2 operation(s) for nearby.
  name: HyperTrack Nearby API
  phrasing_intents:
  - id: getNearbyV4
    intent: List nearby searches
    question: Which nearby searches were performed on an order or place?
  - id: postNearbyV4
    intent: Find nearby workers for an order
    question: How do I find workers near an order's destination?
  - id: postNearbyV3
    intent: Find nearby drivers
    question: How do I find drivers near an order's destination?
  phrasing_ops: 3
  slug: hypertrack-nearby-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The Orders API from HyperTrack — 32 operation(s) for orders.
  name: HyperTrack Orders API
  phrasing_intents:
  - id: getOrders
    intent: List delivery orders
    question: Which delivery orders were unplanned and why?
  - id: postOrders
    intent: Batch and sequence orders for planning
    question: How do I batch and sequence orders for automatic planning?
  - id: postOrdersTrack
    intent: Track orders or start a route
    question: How do I start tracking a batch of orders?
  - id: getOrdersPlans
    intent: List delivery plans
    question: What delivery plans are available for a fulfilment date?
  - id: getOrdersPlans
    intent: List delivery plans
    question: What plans exist for a given date?
  - id: postOrdersExport
    intent: Export orders to CSV
    question: How do I export orders to a CSV file?
  - id: getOrdersRoutes
    intent: List delivery routes
    question: Which routes were completed on a given date?
  - id: postOrdersRoutes
    intent: Plan unplanned orders into a route
    question: How do I turn unplanned orders into a route?
  phrasing_ops: 41
  slug: hypertrack-orders-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The Places API from HyperTrack — 7 operation(s) for places.
  name: HyperTrack Places API
  phrasing_intents:
  - id: getPlacesV1
    intent: List places
    question: Which places have a given name or handle?
  - id: postPlacesV1
    intent: Create a place
    question: How do I add a new place with a name and address?
  - id: getPlacesV1Segments
    intent: Get place metadata segments
    question: What values are stored in a place's metadata under a given segment?
  - id: getPlacesV1ByPlaceHandle
    intent: Get a place by handle
    question: What name and geofence does a place have?
  - id: patchPlacesV1ByPlaceHandle
    intent: Update a place
    question: How do I change a place's name or address?
  - id: deletePlacesV1ByPlaceHandle
    intent: Delete a place
    question: How do I delete a place I no longer use?
  - id: getPlacesV1ByPlaceHandleHistory
    intent: Get a place's change history
    question: Who changed a place and when?
  - id: getPlacesV1ByPlaceHandleSuggestions
    intent: List suggestions for a place
    question: What geofence suggestions exist for a place?
  phrasing_ops: 11
  slug: hypertrack-places-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The Tracking API from HyperTrack — 1 operation(s) for tracking.
  name: HyperTrack Tracking API
  phrasing_intents:
  - id: getTrackingByTrackingId
    intent: Get tracking data for a tracking id
    question: How do I fetch the location history for a tracking id?
  phrasing_ops: 1
  slug: hypertrack-tracking-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The Visits API from HyperTrack — 4 operation(s) for visits.
  name: HyperTrack Visits API
  phrasing_intents:
  - id: getVisits
    intent: List visits to orders
    question: Which visits have been made to a particular order?
  - id: getVisitsByVisitId
    intent: Get a visit
    question: What happened during one visit?
  - id: patchVisitsByVisitId
    intent: Update a visit
    question: Can I mark a visit as arrived or exited?
  - id: postVisitsByVisitIdAttachments
    intent: Add an attachment to a visit
    question: How do I attach a photo or note to a visit?
  - id: deleteVisitsByVisitIdAttachmentsByAttachmentId
    intent: Delete an attachment from a visit
    question: Can I remove an attachment from a visit?
  phrasing_ops: 5
  slug: hypertrack-visits-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The WorkerExport API from HyperTrack — 2 operation(s) for workerexport.
  name: HyperTrack Worker Export API
  phrasing_intents:
  - id: postWorkersExport
    intent: Export workers to CSV
    question: How do I export my workers' schedule and summary stats to a CSV file?
  - id: getWorkersExportByJobId
    intent: Check a worker export job
    question: Has my worker export finished and where is the download link?
  phrasing_ops: 2
  slug: hypertrack-workerexport-api
- baseURL: https://v3.api.hypertrack.com
  baseurl_source: declared
  description: The Workers API from HyperTrack — 14 operation(s) for workers.
  name: HyperTrack Workers API
  phrasing_intents:
  - id: getWorkers
    intent: List workers
    question: Which workers are on my team?
  - id: postWorkers
    intent: Create a worker
    question: How do I add a new delivery driver as a worker?
  - id: getWorkersLocate
    intent: Poll a worker locate request
    question: Has the locate request I started for a worker finished?
  - id: postWorkersExport
    intent: Export workers to CSV
    question: How do I export my workers to a CSV file?
  - id: getWorkersOpsGroups
    intent: List ops groups
    question: What ops groups exist in my account?
  - id: postWorkersOpsGroups
    intent: Create an ops group
    question: How do I create an ops group to manage my drivers?
  - id: getWorkersByWorkerHandle
    intent: Get a worker's details
    question: What are the details of a specific worker?
  - id: patchWorkersByWorkerHandle
    intent: Update a worker's details
    question: How do I change a worker's home location or schedule?
  phrasing_ops: 20
  slug: hypertrack-workers-api
artifact_total: 20
asyncapis:
- description: ''
  name: Hypertrack Events Webhooks
  slug: hypertrack-events-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hypertrack/capabilities/hypertrack-capability-edges.yml
  title: HyperTrack Business Capability Map
  type: CapabilityMap
  url: capabilities/hypertrack-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hypertrack/overlays/hypertrack-hypertrack-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hypertrack-hypertrack-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://hypertrack.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hypertrack.com/docs/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://hypertrack.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://hypertrack.com/reference/get-orders
- group: start
  title: ''
  type: GettingStarted
  url: https://hypertrack.com/docs/build-your-app
- group: operate
  title: ''
  type: Support
  url: https://hypertrack.com/contact
- group: company
  title: ''
  type: Blog
  url: https://stories.hypertrack.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://stories.hypertrack.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hypertrack
- group: commercial
  title: ''
  type: Pricing
  url: https://hypertrack.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.hypertrack.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.hypertrack.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hypertrack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypertrack.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hypertrack.com/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/hypertrack/hypertrack/documentation/krztgzd/hypertrack-api
- group: build
  href: https://artifacts.apis.io/hypertrack/packages/hypertrack-packages.yml
  title: ''
  type: Packages
  url: packages/hypertrack-packages.yml
- group: build
  href: https://artifacts.apis.io/hypertrack/packages/hypertrack-packages.yml
  title: ''
  type: SDKs
  url: packages/hypertrack-packages.yml
- group: agent
  href: https://artifacts.apis.io/hypertrack/llms/hypertrack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypertrack-llms.txt
- group: agent
  href: https://artifacts.apis.io/hypertrack/mcp/hypertrack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hypertrack-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hypertrack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hypertrack/lifecycle/hypertrack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hypertrack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hypertrack/conformance/hypertrack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypertrack-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hypertrack/security/hypertrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypertrack-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hypertrack/plans/hypertrack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypertrack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hypertrack/rate-limits/hypertrack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hypertrack-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/hypertrack/sandbox/hypertrack-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hypertrack-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/hypertrack/changelog/hypertrack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hypertrack-changelog.yml
- group: design
  href: https://artifacts.apis.io/hypertrack/components/hypertrack-components.yml
  title: ''
  type: Components
  url: components/hypertrack-components.yml
- group: commercial
  href: https://artifacts.apis.io/hypertrack/terms/hypertrack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hypertrack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hypertrack/privacy/hypertrack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hypertrack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hypertrack/eligibility/hypertrack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hypertrack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hypertrack/ai-preferences/hypertrack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hypertrack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hypertrack/data-license/hypertrack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hypertrack-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hypertrack/hypertrack-skills
created: '2026-08-22'
description: HyperTrack is a location-intelligence platform for shift work, field service and last-mile delivery. Its mobile SDKs (iOS, Android, React Native, Flutter, Expo, Ionic Capacitor and .NET MAUI) collect ground-truth location from a worker's device, and its REST API — the HyperTrack API at https://v3.api.hypertrack.com — turns that stream into Orders, Workers, Places, Routes, Visits, Geotags and Nearby search, plus webhooks for order, route, worker, geofence, outage and trip events. Companies use it to verify time and attendance, detect no-call-no-show risk, plan and optimise routes, and close out shifts for pay and billing. HyperTrack publishes a machine-readable OpenAPI 3.0.3 definition, an llms.txt index, an npm-distributed MCP server, and an open-source Agent Skill for coding agents.
finops:
- has_sources: true
  method: derived
  name: HyperTrack Finops
  primary_unit: user
  service_category: ''
  slug: hypertrack-finops
  template: false
image: https://hypertrack.com/images/og-home.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 21 tools listed.
  name: HyperTrack MCP Server
  slug: hypertrack-mcp-server
modified: '2026-08-22'
name: HyperTrack
nav: Providers
network: true
overview: 'HyperTrack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Export API, Geotags API, and 7 more. Tagged areas include Company, Location, Geolocation, Tracking, and Logistics.


  The HyperTrack catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HyperTrack''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: HyperTrack Plans Pricing
  plan_count: 8
  slug: hypertrack-plans-pricing
- name: HyperTrack Price Estimates
  plan_count: 0
  slug: hypertrack-price-estimates
random_paper: 5
rate_limits:
- limit_count: 0
  name: HyperTrack Rate Limits
  slug: hypertrack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: HyperTrack API Rules
  rule_count: 64
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 14
  slug: hypertrack-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.11
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 79.1
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 60.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hypertrack/hypertrack-2026-09-02T145808.png
security:
- kind: authentication
  name: HyperTrack Authentication
  slug: hypertrack-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: HyperTrack Domain Security
  slug: hypertrack-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: hypertrack-integration
  slug: hypertrack-SKILL
  url: https://artifacts.apis.io/hypertrack/skills/hypertrack-SKILL.md
slug: hypertrack
tags:
- Company
- Location
- Geolocation
- Tracking
- Logistics
- Last Mile Delivery
- Field Service Management
- Workforce
- Time and Attendance
- Mobile SDK
- Geofencing
- Routing
website: https://hypertrack.com/
---
