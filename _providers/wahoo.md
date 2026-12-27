---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Wahoo Fitness Agentic Access
  operation_count: 28
  slug: wahoo-agentic-access
  summary_line: 28 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Native iOS SDK for interacting with Wahoo devices directly over BLE/ANT+ and integrating with the Wahoo Cloud. Documented at the Wahoo developer portal under the iOS product. Access is gated by the Wa
  name: Wahoo iOS API
  slug: wahoo-ios-api
- description: Native Android SDK for interacting with Wahoo devices over BLE/ANT+ and integrating with the Wahoo Cloud. Documented at the Wahoo developer portal under the Android product. Access is gated by the Wah
  name: Wahoo Android API
  slug: wahoo-android-api
- baseURL: https://api.wahooligan.com
  baseurl_source: declared
  description: Revoke OAuth app access.
  name: Wahoo Fitness Permissions API
  phrasing_intents:
  - id: revokeAppAccess
    intent: Revoke an app's access to a user's data
    question: How do I disconnect my app from a user's Wahoo Fitness account?
  phrasing_ops: 1
  slug: wahoo-permissions-api
- baseURL: https://api.wahooligan.com
  baseurl_source: declared
  description: Structured workout plans.
  name: Wahoo Fitness Plans API
  phrasing_intents:
  - id: listPlans
    intent: List workout plans
    question: Which workout plans are available to import into my app?
  - id: createPlan
    intent: Create a workout plan
    question: How do I upload a new workout plan from a file?
  - id: getPlan
    intent: Get a workout plan
    question: What does a specific workout plan contain?
  - id: updatePlan
    intent: Update a workout plan
    question: How do I change the name or file of an existing workout plan?
  - id: deletePlan
    intent: Delete a workout plan
    question: How do I delete a workout plan I no longer use?
  - id: listPlansForWorkout
    intent: List plans assigned to a workout
    question: Which plans are attached to a given workout?
  phrasing_ops: 6
  slug: wahoo-plans-api
- baseURL: https://api.wahooligan.com
  baseurl_source: declared
  description: Cycling power training zones.
  name: Wahoo Fitness Power Zones API
  phrasing_intents:
  - id: listPowerZones
    intent: List power zones
    question: What power zones have I saved?
  - id: createPowerZones
    intent: Create a new power zone set
    question: How do I define a new set of cycling power zones from my FTP?
  - id: getPowerZones
    intent: Get a power zone set
    question: What zones are in a specific power zone set?
  - id: updatePowerZones
    intent: Update an existing power zone set
    question: Can I change my existing power zones after my FTP goes up?
  - id: deletePowerZones
    intent: Delete a power zone set
    question: How do I remove a custom power zone set?
  phrasing_ops: 5
  slug: wahoo-power-zones-api
- baseURL: https://api.wahooligan.com
  baseurl_source: declared
  description: Navigation / course data backed by FIT files.
  name: Wahoo Fitness Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List my saved routes
    question: Which routes have I saved?
  - id: createRoute
    intent: Create a route from a FIT file
    question: How do I upload a cycling route from a FIT file?
  - id: getRoute
    intent: Get a route
    question: What are the details of one route?
  - id: updateRoute
    intent: Replace a route's FIT file
    question: How do I replace the route file on an existing route?
  - id: deleteRoute
    intent: Delete a route
    question: How do I delete a route I no longer use?
  phrasing_ops: 5
  slug: wahoo-routes-api
- baseURL: https://api.wahooligan.com
  baseurl_source: declared
  description: Authenticated user profile.
  name: Wahoo Fitness Users API
  phrasing_intents:
  - id: getUser
    intent: Get my user profile
    question: What personal details are stored on my Wahoo account?
  - id: updateUser
    intent: Update my user profile
    question: How do I change my weight or height?
  phrasing_ops: 2
  slug: wahoo-users-api
- baseURL: https://api.wahooligan.com
  baseurl_source: declared
  description: Asynchronous FIT-file ingestion.
  name: Wahoo Fitness Workout File Uploads API
  phrasing_intents:
  - id: createWorkoutFileUpload
    intent: Upload a workout FIT file
    question: How do I upload a cycling workout file so it shows up in my account?
  - id: getWorkoutFileUpload
    intent: Check a workout file upload status
    question: Has my uploaded workout file finished processing?
  phrasing_ops: 2
  slug: wahoo-workout-file-uploads-api
- baseURL: https://api.wahooligan.com
  baseurl_source: declared
  description: Aggregate results for a completed workout.
  name: Wahoo Fitness Workout Summaries API
  phrasing_intents:
  - id: getWorkoutSummary
    intent: Get a workout summary
    question: How do I read the summary of a completed workout?
  - id: createWorkoutSummary
    intent: Create a workout summary (deprecated)
    question: Can I still create a workout summary through the API?
  phrasing_ops: 2
  slug: wahoo-workout-summaries-api
- baseURL: https://api.wahooligan.com
  baseurl_source: declared
  description: Workout records (CRUD + listing).
  name: Wahoo Fitness Workouts API
  phrasing_intents:
  - id: listWorkouts
    intent: List my workouts
    question: What workouts have I saved in Wahoo Cloud?
  - id: createWorkout
    intent: Create a workout
    question: How do I save a new workout with a start time and duration?
  - id: getWorkout
    intent: Get a workout
    question: What are the details of one workout?
  - id: updateWorkout
    intent: Update a workout
    question: How do I change the start time or duration of a saved workout?
  - id: deleteWorkout
    intent: Delete a workout
    question: How do I delete a workout I no longer need?
  phrasing_ops: 5
  slug: wahoo-workouts-api
artifact_total: 38
asyncapis:
- description: Wahoo Cloud delivers `workout_summary` webhook events to a callback URL registered against a developer application. Webhooks require the `offline_data` OAuth scope. Failed deliveries (non-200) are ret
  name: Wahoo Cloud Webhooks
  slug: wahoo-webhooks-asyncapi
collections:
- collection_type: open
  name: Wahoo Cloud API
  slug: open-wahoo-cloud-api
- collection_type: open
  name: Wahoo Cloud Permissions API
  slug: open-wahoo-permissions-api
- collection_type: open
  name: Wahoo Cloud Permissions Plans API
  slug: open-wahoo-plans-api
- collection_type: open
  name: Wahoo Cloud Permissions Power Zones API
  slug: open-wahoo-power-zones-api
- collection_type: open
  name: Wahoo Cloud Permissions Routes API
  slug: open-wahoo-routes-api
- collection_type: open
  name: Wahoo Cloud Permissions Users API
  slug: open-wahoo-users-api
- collection_type: open
  name: Wahoo Cloud Permissions Workout File Uploads API
  slug: open-wahoo-workout-file-uploads-api
- collection_type: open
  name: Wahoo Cloud Permissions Workout Summaries API
  slug: open-wahoo-workout-summaries-api
- collection_type: open
  name: Wahoo Cloud Permissions Workouts API
  slug: open-wahoo-workouts-api
common:
- group: agent
  href: https://artifacts.apis.io/wahoo/llms/wahoo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wahoo-llms.txt
- group: design
  href: https://artifacts.apis.io/wahoo/rules/wahoo-rules.yml
  title: ''
  type: Spectral
  url: rules/wahoo-rules.yml
- group: design
  href: https://artifacts.apis.io/wahoo/rules/wahoo-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wahoo-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wahoo/rules/wahoo-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wahoo-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/wahoo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wahoo/asyncapi/wahoo-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/wahoo-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/wahoo/data-model/wahoo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wahoo-data-model.yml
- group: design
  href: https://artifacts.apis.io/wahoo/conformance/wahoo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wahoo-conformance.yml
- group: other
  href: https://artifacts.apis.io/wahoo/overlays/wahoo-permissions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wahoo-permissions-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/wahoo/well-known/wahoo-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wahoo-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/wahoo/well-known/wahoo-api-wahooligan-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wahoo-api-wahooligan-com-security.txt
- group: auth
  href: https://artifacts.apis.io/wahoo/well-known/wahoo-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wahoo-api-security.txt
- group: agent
  href: https://artifacts.apis.io/wahoo/well-known/wahoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wahoo-well-known.yml
- group: other
  href: https://artifacts.apis.io/wahoo/hosts/wahoo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wahoo-hosts.yml
- group: build
  href: https://artifacts.apis.io/wahoo/integrations/wahoo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wahoo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wahoo/vendors/wahoo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wahoo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wahoofitness.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wahoofitness.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.wahoofitness.com/customer/account/login
- group: other
  href: https://artifacts.apis.io/wahoo/capabilities/wahoo-capability-edges.yml
  title: Wahoo Fitness Business Capability Map
  type: CapabilityMap
  url: capabilities/wahoo-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wahoo/plans/wahoo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wahoo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wahoo/rate-limits/wahoo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wahoo-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/wahoo/agentic-access/wahoo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wahoo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wahoo/security/wahoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wahoo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wahoo/authentication/wahoo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wahoo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wahoo/scopes/wahoo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wahoo-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.wahoofitness.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.wahooligan.com/
- group: docs
  title: ''
  type: APIReference
  url: https://cloud-api.wahooligan.com/
- group: commercial
  title: ''
  type: APIAgreement
  url: https://www.wahoofitness.com/wahoo-api-agreement
- group: build
  title: ''
  type: GitHub
  url: https://github.com/wahoofitness
- group: operate
  title: ''
  type: Support
  url: https://support.wahoofitness.com/
- group: other
  title: ''
  type: WahooX
  url: https://wahooxsystm.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wahoofitness.com/blog
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wahoofitness
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wahoofitness/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/WahooFitness
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wahoo-fitness/
- group: commercial
  href: https://artifacts.apis.io/wahoo/terms/wahoo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wahoo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wahoo/eligibility/wahoo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wahoo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wahoo/ai-preferences/wahoo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wahoo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wahoo/data-license/wahoo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wahoo-data-license.yml
coverage:
  checked: '2026-12-13'
  detail: Developer portal pages are rendered via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://developers.wahooligan.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: 'Wahoo Fitness is an Atlanta, Georgia endurance-training hardware and software company building cycling and run-training products: the ELEMNT family of GPS bike computers (ACE, ROAM, BOLT), the KICKR family of smart trainers and bikes (KICKR BIKE PRO/SHIFT, KICKR MOVE, KICKR CORE, KICKR ROLLR, KICKR RUN treadmill), TICKR and TRACKR heart-rate monitors and sensors (including TRACKR RADAR rear-facing radar), and SPEEDPLAY road and power pedals. Wahoo publishes a public Cloud API at api.wahooligan.com that allows third-party applications to authenticate Wahoo users via OAuth 2.0 and read/write user profiles, workouts, workout summaries, FIT-file uploads, structured workout plans, GPS routes, and cycling power zones. The Cloud API delivers workout_summary webhook events when the offline_data scope is granted. Companion AppleHealth / native iOS and Android APIs round out the developer surface; access is gated by the Wahoo API Agreement and an app-approval workflow that promotes integrations
  from sandbox to production.'
examples:
- key_count: 13
  name: Wahoo Fitness Power Zones Example
  slug: wahoo-power-zones-example
- key_count: 4
  name: Wahoo Fitness Workout Summary Event Example
  slug: wahoo-workout-summary-event-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wahoo.png
json_schemas:
- name: Wahoo Workout
  property_count: 11
  slug: wahoo-workout
- name: Wahoo Workout Summary
  property_count: 13
  slug: wahoo-workout-summary
jsonld:
- class_count: 0
  name: Wahoo Context
  property_count: 6
  slug: wahoo-context
layout: provider
modified: '2026-05-25'
name: Wahoo Fitness
nav: Providers
network: true
overview: 'Wahoo Fitness publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Permissions API, Plans API, Power Zones API, and 7 more. Tagged areas include Fitness, Cycling, Endurance Training, Bike Computers, and Smart Trainers.


  The Wahoo Fitness catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Wahoo Fitness'' developer surface includes authentication, API reference, GitHub presence, support, engineering blog, YouTube channel, and 36 more developer resources.'
plans:
- name: Wahoo Fitness Plans Pricing
  plan_count: 2
  slug: wahoo-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 6
  name: Wahoo Fitness Rate Limits
  slug: wahoo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: Wahoo Fitness — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 2
  slug: wahoo-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wahoo Fitness — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wahoo-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Wahoo Fitness API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: wahoo-rules
scopes:
- name: Wahoo Fitness Scopes
  scope_count: 12
  slug: wahoo-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 13.2
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.7
  coverage:
    artifact_dirs: 42
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 67.6
    developer_ergonomics: 40.1
    discoverability: 75.0
    operational_transparency: 25.0
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wahoo/wahoo-2026-06-20T201201.png
security:
- kind: authentication
  name: Wahoo Fitness Authentication
  slug: wahoo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Wahoo Fitness Domain Security
  slug: wahoo-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 4
skills:
- name: wahoo-create-and-retrieve-plan
  slug: wahoo-create-and-retrieve-plan
  url: https://artifacts.apis.io/wahoo/skills/wahoo-create-and-retrieve-plan.md
- name: wahoo-manage-route
  slug: wahoo-manage-route
  url: https://artifacts.apis.io/wahoo/skills/wahoo-manage-route.md
- name: wahoo-workout-file-upload
  slug: wahoo-workout-file-upload
  url: https://artifacts.apis.io/wahoo/skills/wahoo-workout-file-upload.md
- name: wahoo-workout-management
  slug: wahoo-workout-management
  url: https://artifacts.apis.io/wahoo/skills/wahoo-workout-management.md
slug: wahoo
tags:
- Fitness
- Cycling
- Endurance Training
- Bike Computers
- Smart Trainers
- Indoor Cycling
- Heart Rate
- Power Meters
- GPS
- Wearables
- Hardware
- FIT Files
- Webhook
- OAuth
- Authentication
website: https://www.wahoofitness.com/
---
