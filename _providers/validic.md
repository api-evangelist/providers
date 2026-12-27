---
access_model:
  confidence: high
  label: Free developer tier · Enterprise contract for production
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://dashboard.validic.com/register
  - https://dashboard.validic.com/validic-developer-signup.txt
  - plans
  - authentication
  trial: true
  try_now: true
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Validic Agentic Access
  operation_count: 45
  slug: validic-agentic-access
  summary_line: 45 operations · 18 acting
api_count: 3
apis:
- baseURL: https://api.v2.validic.com
  baseurl_source: declared
  description: Cellular-enabled health device activation and suspension.
  name: Validic Devices API
  phrasing_intents:
  - id: activateCellularDevice
    intent: Activate a cellular-enabled device
    question: How do I turn on the cellular data plan for a health device?
  - id: suspendCellularDevice
    intent: Suspend a cellular-enabled health device
    question: How can I shut off the data plan on a patient's cellular health device?
  phrasing_ops: 2
  slug: validic-devices-api
- baseURL: https://api.v2.validic.com
  baseurl_source: declared
  description: Hosted Marketplace tokens and connection (connect/disconnect) event history.
  name: Validic Marketplace & Connections API
  phrasing_intents:
  - id: getConnectionEventsByOrgId
    intent: Get connection events for an organization
    question: What data sources has my organization connected or disconnected through the Marketplace?
  phrasing_ops: 1
  slug: validic-marketplace-connections-api
- baseURL: https://api.v2.validic.com
  baseurl_source: declared
  description: Standardized health observations recorded by connected apps and devices.
  name: Validic Observations & Data API
  phrasing_intents:
  - id: getCgm
    intent: Get a user's continuous glucose monitoring data
    question: Can I pull a patient's CGM readings for a date range?
  - id: getIntraday
    intent: Get a user's intraday activity data
    question: Can I get a patient's step count and heart rate by the hour?
  - id: getMeasurements
    intent: Get a user's point-in-time health measurements
    question: Can I pull a patient's weight, blood pressure and blood glucose readings?
  - id: getNutrition
    intent: Get a user's daily nutrition intake
    question: Can I see a patient's daily calorie and nutrient intake?
  - id: getSleep
    intent: Get a user's sleep session data
    question: Can I pull a patient's sleep sessions and duration?
  - id: getSummaries
    intent: Get a user's daily activity summaries
    question: Can I get a patient's daily step, calorie and heart rate totals?
  - id: getWorkouts
    intent: List a user's workout events
    question: Can I list the workouts a patient has recorded?
  phrasing_ops: 7
  slug: validic-observations-data-api
- baseURL: https://api.v2.validic.com
  baseurl_source: declared
  description: Event-based webhook delivery to a customer endpoint.
  name: Validic Push Service API
  phrasing_intents:
  - id: createPushSubscription
    intent: Register a webhook for event notifications
    question: How do I get Validic to POST new data to my endpoint as it arrives?
  phrasing_ops: 1
  slug: validic-push-service-api
- baseURL: https://api.v2.validic.com
  baseurl_source: contract
  description: Server-Sent Events stream of organization-wide health events.
  name: Validic Streaming API
  phrasing_intents:
  - id: createStream
    intent: Create a streaming health data feed
    question: How do I stream patient health data from devices into my EHR?
  - id: getStream
    intent: Get a streaming health data feed
    question: What are the details of a stream I created?
  - id: updateStream
    intent: Update a streaming health data feed
    question: Can I change the start date of an existing stream?
  - id: deleteStream
    intent: Delete a streaming health data feed
    question: How do I stop and delete a stream?
  - id: connectToStream
    intent: Open a stream to receive health events
    question: How do I open a stream to get health events in real time?
  - id: replayStream
    intent: Replay a stream's events
    question: Can I replay a stream's events from a certain date?
  phrasing_ops: 6
  slug: validic-streaming-api
- baseURL: https://api.v2.validic.com
  baseurl_source: declared
  description: Provision and manage users within an organization.
  name: Validic Users API
  phrasing_intents:
  - id: getAllUsers
    intent: List users in an organization
    question: Which users have been provisioned under my organization?
  - id: provisionUser
    intent: Provision a user for device connection
    question: How do I create a user record so a patient can connect a device?
  - id: getUser
    intent: Get a user's record and connected sources
    question: What sources and tokens are connected to a user?
  - id: deleteUser
    intent: Delete a user and their access
    question: How do I permanently remove a user and their platform access?
  phrasing_ops: 4
  slug: validic-users-api
- description: Self-serve registration, email verification, login and organization provisioning for the free Validic developer tier. Returns the organization_id and organization_token that every Inform API call requ
  name: Validic Developer Signup API
  slug: validic-developer-signup-api
- baseURL: https://api.v2.validic.com
  baseurl_source: declared
  description: The Measurements API from Validic — 1 operation(s) for measurements.
  name: Validic Measurements API
  phrasing_intents:
  - id: cgm-reports
    intent: Get continuous glucose monitor reports
    question: Can I pull continuous glucose monitor data for a patient?
  phrasing_ops: 1
  slug: validic-measurements-api
- baseURL: https://api.v2.validic.com
  baseurl_source: declared
  description: The Organizations API from Validic — 15 operation(s) for organizations.
  name: Validic Organizations API
  phrasing_intents:
  - id: provision-a-user
    intent: Create a user in an organization
    question: How do I add a new end user to my organization?
  - id: get-all-user-profiles
    intent: List all users in an organization
    question: Who are the end users set up in my organization?
  - id: get-user-profile
    intent: Get a user's profile and connected devices
    question: What is the profile and connected devices of one user in my organization?
  - id: update-user
    intent: Update a user's profile
    question: How do I change a user's time zone or country code?
  - id: delete-user
    intent: Delete a user from an organization
    question: What happens to a user's data when I delete them from an organization?
  - id: generate-new-marketplace-token
    intent: Generate a new marketplace token for a user
    question: How do I give a user a new marketplace token and URL?
  - id: summaries
    intent: Get summary data for a user
    question: Can I pull a user's summaries between two dates?
  - id: measurements
    intent: Get measurement data for a user
    question: Can I pull a user's measurement data over a date range?
  phrasing_ops: 18
  slug: validic-organizations-api
- baseURL: https://streams.v2.validic.com
  baseurl_source: contract
  description: The Streams API from Validic — 1 operation(s) for streams.
  name: Validic Streams API
  phrasing_intents:
  - id: create-a-stream
    intent: Create a stream
    question: How do I create a stream to receive data?
  - id: get-a-stream
    intent: List customer streams
    question: Which streams have I created for data streaming?
  - id: get-a-stream-by-id-1
    intent: Get a stream by ID
    question: Can I fetch a single stream by its ID?
  - id: update-a-stream-1
    intent: Rename a stream
    question: Can I rename an existing stream?
  - id: delete-a-stream-1
    intent: Delete a stream
    question: Can I delete a stream I no longer need?
  phrasing_ops: 5
  slug: validic-streams-api
artifact_total: 30
asyncapis:
- description: ''
  name: Validic Events Webhooks
  slug: validic-events-webhooks
collections:
- collection_type: open
  name: Validic Inform Devices API
  slug: open-validic-devices-api
- collection_type: open
  name: Validic Inform Devices Marketplace & Connections API
  slug: open-validic-marketplace-connections-api
- collection_type: open
  name: Validic Inform Devices Observations & Data API
  slug: open-validic-observations-data-api
- collection_type: open
  name: Validic Inform Devices Push Service API
  slug: open-validic-push-service-api
- collection_type: open
  name: Validic Inform Devices Streaming API
  slug: open-validic-streaming-api
- collection_type: open
  name: Validic Inform Devices Users API
  slug: open-validic-users-api
- collection_type: open
  name: Validic Inform API
  slug: open-validic
common:
- group: agent
  href: https://artifacts.apis.io/validic/agentic-access/validic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/validic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/validic/security/validic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/validic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/validic/authentication/validic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/validic-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/validic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/validic
- group: company
  title: ''
  type: Website
  url: https://validic.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.validic.com
- group: commercial
  href: https://artifacts.apis.io/validic/plans/validic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/validic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/validic/rate-limits/validic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/validic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/validic/finops/validic-finops.yml
  title: ''
  type: FinOps
  url: finops/validic-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://validic.com/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.validic.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.validic.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.validic.com/docs/using-this-guide
- group: operate
  title: ''
  type: Support
  url: https://help.validic.com/portal/2
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.validic.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://validic.com/online-service-agreement-inform/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://validic.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.validic.com
- group: operate
  href: https://artifacts.apis.io/validic/changelog/validic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/validic-changelog.yml
- group: design
  href: https://artifacts.apis.io/validic/lifecycle/validic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/validic-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/validic/llms/validic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/validic-llms.txt
- group: agent
  href: https://artifacts.apis.io/validic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/validic/packages/validic-packages.yml
  title: ''
  type: Packages
  url: packages/validic-packages.yml
- group: build
  href: https://artifacts.apis.io/validic/packages/validic-packages.yml
  title: ''
  type: SDKs
  url: packages/validic-packages.yml
- group: design
  href: https://artifacts.apis.io/validic/conventions/validic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/validic-conventions.yml
- group: design
  href: https://artifacts.apis.io/validic/errors/validic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/validic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/validic/data-model/validic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/validic-data-model.yml
- group: design
  href: https://artifacts.apis.io/validic/conformance/validic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/validic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/validic/conformance/validic-conformance.yml
  title: ''
  type: Compliance
  url: conformance/validic-conformance.yml
- group: start
  href: https://artifacts.apis.io/validic/sandbox/validic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/validic-sandbox.yml
- group: design
  href: https://artifacts.apis.io/validic/components/validic-components.yml
  title: ''
  type: Components
  url: components/validic-components.yml
- group: design
  href: https://artifacts.apis.io/validic/asyncapi/validic-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/validic-events-webhooks.yml
- group: other
  href: https://artifacts.apis.io/validic/overlays/validic-inform-data-resources-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/validic-inform-data-resources-overlay.yaml
- group: other
  href: https://artifacts.apis.io/validic/overlays/validic-streaming-resources-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/validic-streaming-resources-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/validic/terms/validic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/validic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/validic/privacy/validic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/validic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/validic/eligibility/validic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/validic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/validic/data-license/validic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/validic-data-license.yml
created: '2026-07-05'
description: Validic is an enterprise health-data platform that connects patient-recorded data from digital health applications, medical devices, and wearables to healthcare organizations. Its Inform API and Mobile SDK provision users against an organization, present a hosted Marketplace for connecting API/cloud and Bluetooth sources, and return standardized health observations - CGM, intraday activity, point-in-time measurements, nutrition, sleep, daily summaries, and workouts. Validic also manages cellular-enabled devices, exposes connection-event history, and delivers data in real time through a Server-Sent Events Streaming API and a webhook Push Service. The platform is HITRUST-certified and HIPAA-compliant. Requests authenticate with an organization access token passed as the token query parameter over HTTPS.
finops:
- has_sources: true
  method: derived
  name: Validic Finops
  primary_unit: ''
  service_category: ''
  slug: validic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/validic.png
layout: provider
modified: '2026-08-15'
name: Validic
nav: Providers
network: true
overview: 'Validic publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Devices API, Marketplace & Connections API, Observations & Data API, and 7 more. Tagged areas include Health Data, Digital Health, Wearables, Remote Patient Monitoring, and Health IoT.


  The Validic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Validic''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, signup flow, and 32 more developer resources.'
plans:
- name: Validic Plans Pricing
  plan_count: 4
  slug: validic-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Validic Rate Limits
  slug: validic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Validic API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 3
  slug: validic-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 12.1
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.24
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 13.6
    contract_quality: 38.4
    developer_ergonomics: 72.1
    discoverability: 78.6
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/validic/validic-2026-08-17T082707.png
security:
- kind: authentication
  name: Validic Authentication
  slug: validic-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Validic Domain Security
  slug: validic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Validic Vulnerability Disclosure
  slug: validic-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Validic Trust Center
  slug: validic-trust-center
  summary_line: HITRUST CSF, ISO/IEC 27001, HIPAA
skill_count: 3
skills:
- name: validic-connect-a-user-and-read-health-data
  slug: validic-connect-a-user-and-read-health-data
  url: https://artifacts.apis.io/validic/skills/validic-connect-a-user-and-read-health-data.md
- name: validic-get-developer-credentials
  slug: validic-get-developer-credentials
  url: https://artifacts.apis.io/validic/skills/validic-get-developer-credentials.md
- name: validic-stream-real-time-health-events
  slug: validic-stream-real-time-health-events
  url: https://artifacts.apis.io/validic/skills/validic-stream-real-time-health-events.md
slug: validic
tags:
- Health Data
- Digital Health
- Wearables
- Remote Patient Monitoring
- Health IoT
- Interoperability
- HIPAA
website: https://validic.com
---
