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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Strava Agentic Access
  operation_count: 22
  slug: strava-agentic-access
  summary_line: 22 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.strava.com/api/v3
  baseurl_source: declared
  description: Create, read, update, and delete workout activities. Activities represent recorded workouts including runs, rides, swims, and 200+ other sport types.
  name: Strava Activities API
  phrasing_intents:
  - id: createActivity
    intent: Create a manual activity
    question: How do I log a workout I did without a GPS watch?
  - id: getActivityById
    intent: Get an activity
    question: How do I see the details of one workout?
  - id: updateActivityById
    intent: Update an activity
    question: Can I change the name or description of a workout I already logged?
  - id: getLoggedInAthleteActivities
    intent: List my activities
    question: What activities has my athlete account done recently?
  - id: getLapsByActivityId
    intent: List an activity's laps
    question: How do I see the lap splits of a workout?
  - id: getCommentsByActivityId
    intent: List comments on an activity
    question: Who commented on a particular workout?
  - id: getKudoersByActivityId
    intent: List who gave kudos on an activity
    question: Who gave kudos on a workout I posted?
  phrasing_ops: 7
  slug: strava-activities-api
- baseURL: https://www.strava.com/api/v3
  baseurl_source: declared
  description: Access athlete profiles and statistics. Retrieve the authenticated athlete's profile and update their preferences.
  name: Strava Athletes API
  phrasing_intents:
  - id: getLoggedInAthlete
    intent: Get my own profile and stats
    question: What are my own Strava profile details and fitness stats?
  - id: updateLoggedInAthlete
    intent: Update my own weight and city
    question: How do I change my own weight on Strava?
  - id: getLoggedInAthleteZones
    intent: Get my own heart rate and power zones
    question: What are my own heart rate and power zones?
  - id: getAthleteStats
    intent: Get an athlete's year-to-date stats
    question: What are the year-to-date totals for a given athlete?
  phrasing_ops: 4
  slug: strava-athletes-api
- baseURL: https://www.strava.com/api/v3
  baseurl_source: declared
  description: Access Strava clubs — groups of athletes. View club details, members, and recent club activities.
  name: Strava Clubs API
  phrasing_intents:
  - id: getClubById
    intent: Get a club
    question: What are the details of a Strava club?
  - id: getClubActivitiesById
    intent: List a club's recent activities
    question: What have club members been doing recently?
  - id: getLoggedInAthleteClubs
    intent: List clubs I belong to
    question: Which clubs am I a member of?
  phrasing_ops: 3
  slug: strava-clubs-api
- baseURL: https://www.strava.com/api/v3
  baseurl_source: declared
  description: Access athlete gear (bikes and shoes) used during activities.
  name: Strava Gear API
  phrasing_intents:
  - id: getGearById
    intent: Get a piece of equipment
    question: How do I look up a bike or shoe I own by its gear ID?
  phrasing_ops: 1
  slug: strava-gear-api
- baseURL: https://www.strava.com/api/v3
  baseurl_source: declared
  description: Access and manage athlete-created routes. Routes are planned courses for rides or runs.
  name: Strava Routes API
  phrasing_intents:
  - id: getRoutesByAthleteId
    intent: List routes I created
    question: Which routes have I saved on Strava?
  - id: getRouteById
    intent: Get one saved route
    question: How do I look up a route by its ID?
  phrasing_ops: 2
  slug: strava-routes-api
- baseURL: https://www.strava.com/api/v3
  baseurl_source: declared
  description: Access segment efforts — an athlete's attempt at a specific segment. Includes time, pace, and power data for each effort.
  name: Strava Segment Efforts API
  phrasing_intents:
  - id: getSegmentEffortById
    intent: Get one of my segment efforts
    question: How do I see the time and pace of a segment effort I posted?
  phrasing_ops: 1
  slug: strava-segment-efforts-api
- baseURL: https://www.strava.com/api/v3
  baseurl_source: declared
  description: Access segments — specific sections of road or trail that athletes compete on. View segment details, starred segments, and leaderboards.
  name: Strava Segments API
  phrasing_intents:
  - id: getSegmentById
    intent: Get a segment
    question: What are the details of a Strava segment?
  - id: getLoggedInAthleteStarredSegments
    intent: List my starred segments
    question: Which segments have I starred?
  - id: getLeaderboardBySegmentId
    intent: Get a segment's leaderboard
    question: Who has the fastest time on a segment?
  phrasing_ops: 3
  slug: strava-segments-api
- baseURL: https://www.strava.com/api/v3
  baseurl_source: declared
  description: Access time-series data streams for activities and segments, including GPS coordinates, heart rate, power, cadence, speed, and altitude.
  name: Strava Streams API
  phrasing_intents:
  - id: getActivityStreams
    intent: Get an activity's streams
    question: Can I get heart rate and cadence data for a ride as separate streams?
  phrasing_ops: 1
  slug: strava-streams-api
artifact_total: 56
asyncapis:
- description: 'AsyncAPI definition for Strava''s Webhook Events API. Strava uses a push subscription model: an application creates a single push subscription with a callback URL and an application-defined verify_toke'
  name: Strava Webhooks API
  slug: strava-webhooks-asyncapi
- description: ''
  name: Strava Webhooks
  slug: strava-webhooks
collections:
- collection_type: open
  name: Strava Activities API
  slug: open-strava-activities-api
- collection_type: open
  name: Strava Activities Athletes API
  slug: open-strava-athletes-api
- collection_type: open
  name: Strava Activities Clubs API
  slug: open-strava-clubs-api
- collection_type: open
  name: Strava Activities Gear API
  slug: open-strava-gear-api
- collection_type: open
  name: Strava Activities Routes API
  slug: open-strava-routes-api
- collection_type: open
  name: Strava Activities Segment Efforts API
  slug: open-strava-segment-efforts-api
- collection_type: open
  name: Strava Activities Segments API
  slug: open-strava-segments-api
- collection_type: open
  name: Strava Activities Streams API
  slug: open-strava-streams-api
- collection_type: open
  name: Strava API
  slug: open-strava
common:
- group: design
  href: https://artifacts.apis.io/strava/asyncapi/strava-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/strava-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/strava/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/strava/rules/strava-rules.yml
  title: ''
  type: Spectral
  url: rules/strava-rules.yml
- group: design
  href: https://artifacts.apis.io/strava/rules/strava-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/strava-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/strava/rules/strava-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/strava-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/strava/json-ld/strava-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/strava-context.jsonld
- group: design
  href: https://artifacts.apis.io/strava/vocabulary/strava-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/strava-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/strava/asyncapi/strava-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/strava-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/strava/asyncapi/strava-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/strava-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/strava/data-model/strava-data-model.yml
  title: ''
  type: DataModel
  url: data-model/strava-data-model.yml
- group: operate
  href: https://artifacts.apis.io/strava/changelog/strava-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/strava-changelog.yml
- group: auth
  href: https://artifacts.apis.io/strava/security/strava-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/strava-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/strava/errors/strava-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/strava-problem-types.yml
- group: design
  href: https://artifacts.apis.io/strava/conformance/strava-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strava-conformance.yml
- group: other
  href: https://artifacts.apis.io/strava/overlays/strava-activities-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/strava-activities-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/strava/llms/strava-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strava-llms.txt
- group: agent
  href: https://artifacts.apis.io/strava/mcp/strava-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/strava-mcp.yml
- group: agent
  href: https://artifacts.apis.io/strava/well-known/strava-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strava-well-known.yml
- group: other
  href: https://artifacts.apis.io/strava/hosts/strava-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strava-hosts.yml
- group: build
  href: https://artifacts.apis.io/strava/integrations/strava-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/strava-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/strava/vendors/strava-vendors.yml
  title: ''
  type: Vendors
  url: vendors/strava-vendors.yml
- group: build
  href: https://artifacts.apis.io/strava/packages/strava-packages.yml
  title: ''
  type: SDKs
  url: packages/strava-packages.yml
- group: build
  href: https://artifacts.apis.io/strava/packages/strava-packages.yml
  title: ''
  type: Packages
  url: packages/strava-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.strava.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.strava.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://stories.strava.com/topics/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.strava.com/docs/getting-started
- group: other
  href: https://artifacts.apis.io/strava/capabilities/strava-capability-edges.yml
  title: Strava Business Capability Map
  type: CapabilityMap
  url: capabilities/strava-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/strava/overview
- group: commercial
  href: https://artifacts.apis.io/strava/plans/strava-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strava-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/strava/rate-limits/strava-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/strava-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/strava/finops/strava-finops.yml
  title: ''
  type: FinOps
  url: finops/strava-finops.yml
- group: agent
  href: https://artifacts.apis.io/strava/agentic-access/strava-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/strava-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/strava/security/strava-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strava-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strava/security/strava-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strava-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/strava/authentication/strava-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strava-authentication.yml
- group: auth
  href: https://artifacts.apis.io/strava/scopes/strava-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/strava-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strava
- group: company
  title: ''
  type: Website
  url: https://www.strava.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.strava.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.strava.com/docs/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.strava.com/docs/authentication/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strava.com/legal/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strava.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.strava.com
- group: company
  title: ''
  type: Blog
  url: https://blog.strava.com
- group: start
  title: ''
  type: Signup
  url: https://www.strava.com/register
- group: start
  title: ''
  type: Login
  url: https://www.strava.com/login
- group: other
  title: ''
  type: App Registration
  url: https://www.strava.com/settings/api
- group: build
  title: ''
  type: Integrations
  url: https://www.strava.com/apps
- group: commercial
  href: https://artifacts.apis.io/strava/terms/strava-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/strava-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/strava/privacy/strava-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/strava-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/strava/eligibility/strava-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/strava-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/strava/data-license/strava-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/strava-data-license.yml
created: '2025-03-01'
description: 'Strava is a popular fitness tracking app and social network that allows athletes to track and analyze workouts including running, cycling, swimming, and 200+ other sport types. The Strava API enables developers to access athlete profiles, activities, segments, routes, clubs, gear, and time-series data streams. OAuth 2.0 is used for authentication with granular scope control. Rate limits apply: 100 requests per 15 minutes, 1000 per day.'
examples:
- key_count: 2
  name: Strava Get Athlete Example
  slug: strava-get-athlete-example
- key_count: 2
  name: Strava Get Segment Leaderboard Example
  slug: strava-get-segment-leaderboard-example
- key_count: 2
  name: Strava List Activities Example
  slug: strava-list-activities-example
finops:
- has_sources: false
  method: generated
  name: Strava Finops
  primary_unit: request
  service_category: API
  slug: strava-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strava.png
json_schemas:
- name: Strava Activity
  property_count: 30
  slug: strava-activity
- name: ActivityStats
  property_count: 11
  slug: strava-activity-stats
- name: Comment
  property_count: 5
  slug: strava-comment
- name: DetailedActivity
  property_count: 35
  slug: strava-detailed-activity
- name: DetailedAthlete
  property_count: 20
  slug: strava-detailed-athlete
- name: DetailedClub
  property_count: 14
  slug: strava-detailed-club
- name: DetailedGear
  property_count: 9
  slug: strava-detailed-gear
- name: DetailedSegmentEffort
  property_count: 20
  slug: strava-detailed-segment-effort
- name: DetailedSegment
  property_count: 20
  slug: strava-detailed-segment
- name: Lap
  property_count: 18
  slug: strava-lap
- name: Route
  property_count: 13
  slug: strava-route
- name: SegmentLeaderboard
  property_count: 4
  slug: strava-segment-leaderboard
- name: StreamSet
  property_count: 9
  slug: strava-stream-set
- name: SummaryActivity
  property_count: 22
  slug: strava-summary-activity
- name: SummaryAthlete
  property_count: 9
  slug: strava-summary-athlete
- name: SummaryClub
  property_count: 9
  slug: strava-summary-club
- name: SummarySegment
  property_count: 10
  slug: strava-summary-segment
- name: UpdatableActivity
  property_count: 8
  slug: strava-updatable-activity
- name: Zones
  property_count: 2
  slug: strava-zones
json_structures:
- name: Strava Activity Structure
  property_count: 0
  slug: strava-activity-structure
jsonld:
- class_count: 0
  name: Strava Context
  property_count: 5
  slug: strava-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.strava.com over HTTP.
  name: Strava MCP Server
  slug: strava
modified: '2026-05-30'
name: Strava
nav: Providers
network: true
overview: 'Strava publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activities API, Athletes API, Clubs API, and 5 more. Tagged areas include Cycling, Fitness, Fitness Tracking, Running, and Sports.


  The Strava catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Strava''s developer surface includes changelog, support, pricing, getting-started guide, authentication, documentation, engineering blog, and 47 more developer resources.'
plans:
- name: Strava Plans Pricing
  plan_count: 3
  slug: strava-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Strava Rate Limits
  slug: strava-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Strava — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: strava-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Strava — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: strava-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Strava API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 5
    warn: 4
  slug: strava-rules
scopes:
- name: Strava Scopes
  scope_count: 7
  slug: strava-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 15.1
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.78
  coverage:
    artifact_dirs: 44
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 71.1
    developer_ergonomics: 58.7
    discoverability: 68.3
    operational_transparency: 57.1
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/strava/strava-2026-06-20T194613.png
security:
- kind: authentication
  name: Strava Authentication
  slug: strava-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Strava Domain Security
  slug: strava-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Strava Vulnerability Disclosure
  slug: strava-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: strava-activities-fetch-with-laps
  slug: strava-activities-fetch-with-laps
  url: https://artifacts.apis.io/strava/skills/strava-activities-fetch-with-laps.md
slug: strava
tags:
- Cycling
- Fitness
- Fitness Tracking
- Running
- Sports
website: https://www.strava.com
---
