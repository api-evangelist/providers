---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
- acting_count: 15
  human_in_the_loop: 0
  name: TrainingPeaks Agentic Access
  operation_count: 49
  slug: trainingpeaks-agentic-access
  summary_line: 49 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Authenticated athlete profile and (deprecated) training zones.
  name: TrainingPeaks Athlete API
  phrasing_intents:
  - id: getAthleteProfile
    intent: Get the authenticated athlete's profile
    question: What is the authenticated athlete's name, age and gender?
  - id: getAthleteZones
    intent: Get the athlete's training zones (deprecated)
    question: How do I get the athlete's training zones?
  - id: getAthleteZonesByType
    intent: Get the athlete's zones for one type (deprecated)
    question: Can I get the athlete's zones for just one zone type?
  phrasing_ops: 3
  slug: trainingpeaks-athlete-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Coach profile, athletes, and assistant management.
  name: TrainingPeaks Coach API
  phrasing_intents:
  - id: getCoachProfile
    intent: Get my coach profile
    question: What are my own coach profile details in TrainingPeaks?
  - id: getCoachAthletes
    intent: List my athletes
    question: Which athletes are attached to my coach account?
  - id: getCoachAthleteZones
    intent: Get athlete zones (deprecated)
    question: Can I still read athlete zones through the deprecated athlete zones endpoint?
  - id: getCoachAthleteZonesByType
    intent: Get athlete zones by type (deprecated)
    question: Can I read athlete zones filtered by type using the deprecated endpoint?
  - id: getCoachAssistants
    intent: List my assistant coaches
    question: Who are the assistant coaches on my account?
  - id: getCoachAssistant
    intent: Get one assistant coach
    question: What are the details of a specific assistant coach?
  - id: getCoachAssistantAthletes
    intent: List an assistant's athletes
    question: Which athletes does a particular assistant coach manage?
  phrasing_ops: 7
  slug: trainingpeaks-coach-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Athlete events.
  name: TrainingPeaks Events API
  phrasing_intents:
  - id: getNextEvent
    intent: Get the athlete's next upcoming event
    question: What is the athlete's next upcoming event?
  - id: getEventsByDate
    intent: Get the athlete's events for a date
    question: What events are scheduled for a given date?
  - id: createEvent
    intent: Create an event for the athlete
    question: How do I add a new event to the athlete's schedule?
  phrasing_ops: 3
  slug: trainingpeaks-events-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Asynchronous activity file uploads.
  name: TrainingPeaks File API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a completed activity file
    question: How do I upload a completed .FIT file from a cyclist's device?
  phrasing_ops: 1
  slug: trainingpeaks-file-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service information and version.
  name: TrainingPeaks Info API
  phrasing_intents:
  - id: getVersion
    intent: Get the API version
    question: Which build and version of the TrainingPeaks API am I connected to?
  phrasing_ops: 1
  slug: trainingpeaks-info-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Athlete wellness and body metrics.
  name: TrainingPeaks Metrics API
  phrasing_intents:
  - id: getMetric
    intent: Get one wellness metric
    question: How do I read a single wellness metric entry by its id?
  - id: getMetricsByDateRange
    intent: Get my wellness metrics for a date range
    question: How do I pull my own wellness metrics for a week?
  - id: getAthleteMetrics
    intent: Get an athlete's wellness metrics
    question: How do I pull wellness metrics for an athlete I coach?
  - id: createMetric
    intent: Record a wellness metric
    question: How do I record a resting heart rate or sleep metric?
  phrasing_ops: 4
  slug: trainingpeaks-metrics-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Athlete nutrition log entries.
  name: TrainingPeaks Nutrition API
  phrasing_intents:
  - id: getNutrition
    intent: Get an athlete's nutrition log
    question: How many calories did an athlete eat each day this week?
  - id: createNutrition
    intent: Log an athlete's nutrition
    question: How do I record what an athlete ate in their nutrition log?
  - id: updateNutrition
    intent: Edit an athlete's nutrition log
    question: Can I change an existing nutrition log entry?
  - id: deleteNutrition
    intent: Delete an athlete's nutrition log entry
    question: How do I remove a nutrition entry from an athlete's log?
  phrasing_ops: 4
  slug: trainingpeaks-nutrition-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Athlete GPS routes.
  name: TrainingPeaks Routes API
  phrasing_intents:
  - id: getRoutes
    intent: List an athlete's GPS routes
    question: Which GPS routes has an athlete saved?
  - id: createRoute
    intent: Create an athlete GPS route
    question: How do I save a new GPS route for an athlete?
  phrasing_ops: 2
  slug: trainingpeaks-routes-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Workout webhook subscriptions (Early Access).
  name: TrainingPeaks Webhooks API
  phrasing_intents:
  - id: getWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhooks are subscribed for my athlete?
  - id: createWebhookSubscription
    intent: Subscribe a webhook to an athlete
    question: How do I get a webhook posted to my URL when an athlete creates a workout?
  - id: updateWebhookSubscription
    intent: Update a webhook subscription
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook from posting to my URL?
  phrasing_ops: 4
  slug: trainingpeaks-webhooks-api
- baseURL: https://api.trainingpeaks.com
  baseurl_source: declared
  description: Planned and completed workouts, changes, details, and analytics.
  name: TrainingPeaks Workouts API
  phrasing_intents:
  - id: getWorkouts
    intent: List my planned and completed workouts for a date range
    question: How do I pull all my planned and completed workouts for a week?
  - id: getAthleteWorkouts
    intent: List an athlete's workouts for a date range
    question: How do I see a single athlete's workouts for a date range?
  - id: getChangedWorkouts
    intent: List workouts changed since a date
    question: How do I sync only the workouts that changed since a date?
  - id: getChangedWorkoutsForAthlete
    intent: List an athlete's changed workouts since a date
    question: How do I sync an athlete's workouts changed since a date?
  - id: getWorkoutOfTheDay
    intent: Get the planned workout of the day
    question: What workout is planned for today?
  - id: getWorkoutOfTheDayFile
    intent: Download the Workout of the Day file
    question: How do I download the planned workout file for a date?
  - id: createWorkout
    intent: Create a planned workout
    question: How do I plan a new workout for an athlete?
  - id: updateWorkout
    intent: Update a planned workout
    question: How do I edit a planned workout by id?
  phrasing_ops: 20
  slug: trainingpeaks-workouts-api
artifact_total: 47
collections:
- collection_type: open
  name: TrainingPeaks Partners Athlete API
  slug: open-trainingpeaks-athlete-api
- collection_type: open
  name: TrainingPeaks Partners Athlete Coach API
  slug: open-trainingpeaks-coach-api
- collection_type: open
  name: TrainingPeaks Partners Athlete Events API
  slug: open-trainingpeaks-events-api
- collection_type: open
  name: TrainingPeaks Partners Athlete File API
  slug: open-trainingpeaks-file-api
- collection_type: open
  name: TrainingPeaks Partners Athlete Info API
  slug: open-trainingpeaks-info-api
- collection_type: open
  name: TrainingPeaks Partners Athlete Metrics API
  slug: open-trainingpeaks-metrics-api
- collection_type: open
  name: TrainingPeaks Partners Athlete Nutrition API
  slug: open-trainingpeaks-nutrition-api
- collection_type: open
  name: TrainingPeaks Partners Athlete Routes API
  slug: open-trainingpeaks-routes-api
- collection_type: open
  name: TrainingPeaks Partners Athlete Webhooks API
  slug: open-trainingpeaks-webhooks-api
- collection_type: open
  name: TrainingPeaks Partners Athlete Workouts API
  slug: open-trainingpeaks-workouts-api
- collection_type: open
  name: TrainingPeaks Partners API
  slug: open-trainingpeaks
common:
- group: design
  href: https://artifacts.apis.io/trainingpeaks/rules/trainingpeaks-rules.yml
  title: ''
  type: Spectral
  url: rules/trainingpeaks-rules.yml
- group: design
  href: https://artifacts.apis.io/trainingpeaks/json-ld/trainingpeaks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trainingpeaks-context.jsonld
- group: design
  href: https://artifacts.apis.io/trainingpeaks/vocabulary/trainingpeaks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trainingpeaks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trainingpeaks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trainingpeaks/data-model/trainingpeaks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trainingpeaks-data-model.yml
- group: design
  href: https://artifacts.apis.io/trainingpeaks/errors/trainingpeaks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trainingpeaks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trainingpeaks/conformance/trainingpeaks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trainingpeaks-conformance.yml
- group: other
  href: https://artifacts.apis.io/trainingpeaks/overlays/trainingpeaks-athlete-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trainingpeaks-athlete-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/trainingpeaks/hosts/trainingpeaks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trainingpeaks-hosts.yml
- group: build
  href: https://artifacts.apis.io/trainingpeaks/integrations/trainingpeaks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/trainingpeaks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trainingpeaks/vendors/trainingpeaks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trainingpeaks-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trainingpeaks.com/
- group: start
  title: ''
  type: SignUp
  url: https://home.trainingpeaks.com/signup
- group: other
  href: https://artifacts.apis.io/trainingpeaks/capabilities/trainingpeaks-capability-edges.yml
  title: TrainingPeaks Business Capability Map
  type: CapabilityMap
  url: capabilities/trainingpeaks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trainingpeaks/agentic-access/trainingpeaks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trainingpeaks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trainingpeaks/security/trainingpeaks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainingpeaks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trainingpeaks/authentication/trainingpeaks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trainingpeaks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trainingpeaks/scopes/trainingpeaks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trainingpeaks-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TrainingPeaks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trainingpeaks
- group: company
  title: ''
  type: Website
  url: https://www.trainingpeaks.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.trainingpeaks.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trainingpeaks.com/static-files/trainingpeaks-privacy-policy/2026-07/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/TrainingPeaks/PartnersAPI/wiki
- group: commercial
  href: https://artifacts.apis.io/trainingpeaks/plans/trainingpeaks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trainingpeaks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trainingpeaks/rate-limits/trainingpeaks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trainingpeaks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trainingpeaks/finops/trainingpeaks-finops.yml
  title: ''
  type: FinOps
  url: finops/trainingpeaks-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.trainingpeaks.com/feed/
coverage:
  checked: '2026-12-11'
  detail: Developer portal at https://developers.trainingpeaks.com renders docs via JavaScript, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://developers.trainingpeaks.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-03'
description: TrainingPeaks is an endurance-athlete training platform for cyclists, runners, triathletes, and their coaches - used to plan structured workouts, track completed activities, analyze fitness with TSS/CTL/ATL and power/heart-rate/pace zones, log metrics, and manage coach-athlete relationships. The TrainingPeaks Partners API (Public API) is an OAuth 2.0, JSON/HTTPS REST API at api.trainingpeaks.com (sandbox at api.sandbox.trainingpeaks.com) that lets approved third parties read and write athlete profiles, planned and completed workouts, structured workout files, metrics, nutrition, events, routes, and coach data on behalf of a user. API access is partner-gated - developers must apply for credentials and are not accepting requests for personal use - but the API surface is publicly documented on the PartnersAPI GitHub wiki.
finops:
- has_sources: true
  method: generated
  name: TrainingPeaks Finops
  primary_unit: ''
  service_category: Fitness and Endurance Training
  slug: trainingpeaks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trainingpeaks.png
json_schemas:
- name: AthleteProfile
  property_count: 8
  slug: trainingpeaks-athlete-profile
- name: CoachProfile
  property_count: 5
  slug: trainingpeaks-coach-profile
- name: Event
  property_count: 6
  slug: trainingpeaks-event
- name: FileUpload
  property_count: 3
  slug: trainingpeaks-file-upload
- name: Metric
  property_count: 10
  slug: trainingpeaks-metric
- name: Nutrition
  property_count: 7
  slug: trainingpeaks-nutrition
- name: Route
  property_count: 6
  slug: trainingpeaks-route
- name: StrengthWorkout
  property_count: 5
  slug: trainingpeaks-strength-workout
- name: Version
  property_count: 2
  slug: trainingpeaks-version
- name: WebhookSubscriptionRequest
  property_count: 3
  slug: trainingpeaks-webhook-subscription-request
- name: WebhookSubscription
  property_count: 7
  slug: trainingpeaks-webhook-subscription
- name: Workout
  property_count: 19
  slug: trainingpeaks-workout
- name: Zone
  property_count: 4
  slug: trainingpeaks-zone
jsonld:
- class_count: 13
  name: Trainingpeaks Context
  property_count: 56
  slug: trainingpeaks-context
layout: provider
modified: '2026-07-03'
name: TrainingPeaks
nav: Providers
network: true
overview: 'TrainingPeaks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Athlete API, Coach API, Events API, and 7 more. Tagged areas include Fitness, Endurance Training, Workouts, Coaching, and Sports.


  The TrainingPeaks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TrainingPeaks'' developer surface includes signup flow, authentication, documentation, engineering blog, and 24 more developer resources.'
plans:
- name: TrainingPeaks Plans Pricing
  plan_count: 6
  slug: trainingpeaks-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: TrainingPeaks Rate Limits
  slug: trainingpeaks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: TrainingPeaks API Rules
  rule_count: 71
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 3
  slug: trainingpeaks-rules
scopes:
- name: TrainingPeaks Scopes
  scope_count: 17
  slug: trainingpeaks-scopes
  summary_line: 17 scopes · authorizationCode
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.97
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 17.1
    developer_ergonomics: 47.0
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trainingpeaks/trainingpeaks-2026-09-02T164108.png
security:
- kind: authentication
  name: TrainingPeaks Authentication
  slug: trainingpeaks-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: TrainingPeaks Domain Security
  slug: trainingpeaks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: trainingpeaks-create-workout
  slug: trainingpeaks-create-workout
  url: https://artifacts.apis.io/trainingpeaks/skills/trainingpeaks-create-workout.md
- name: trainingpeaks-metrics-fetch-and-create
  slug: trainingpeaks-metrics-fetch-and-create
  url: https://artifacts.apis.io/trainingpeaks/skills/trainingpeaks-metrics-fetch-and-create.md
- name: trainingpeaks-nutrition-manage
  slug: trainingpeaks-nutrition-manage
  url: https://artifacts.apis.io/trainingpeaks/skills/trainingpeaks-nutrition-manage.md
- name: trainingpeaks-routes-management
  slug: trainingpeaks-routes-management
  url: https://artifacts.apis.io/trainingpeaks/skills/trainingpeaks-routes-management.md
slug: trainingpeaks
tags:
- Fitness
- Endurance Training
- Workouts
- Coaching
- Sports
- Health
- Wearables
website: https://www.trainingpeaks.com
---
