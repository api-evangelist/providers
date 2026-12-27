---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: WHOOP Agentic Access
  operation_count: 21
  slug: whoop-agentic-access
  summary_line: 21 operations · 6 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.prod.whoop.com
  baseurl_source: declared
  description: Utility endpoints for activity ID mapping
  name: WHOOP Activity ID Mapping API
  phrasing_intents:
  - id: getActivityMapping
    intent: Map a V1 activity ID to its V2 UUID
    question: How do I get the V2 UUID for a V1 activity ID?
  phrasing_ops: 1
  slug: whoop-activity-id-mapping-api
- baseURL: https://api.prod.whoop.com
  baseurl_source: declared
  description: The Cycle API from WHOOP — 3 operation(s) for cycle.
  name: WHOOP Cycle API
  phrasing_intents:
  - id: getCycleById
    intent: Get one physiological cycle
    question: How do I see the full physiological cycle for one day?
  - id: getCycleCollection
    intent: List a user's physiological cycles
    question: How do I see all my physiological cycles?
  - id: getSleepForCycle
    intent: Get sleep data for a cycle
    question: How do I see the sleep data for one physiological cycle?
  phrasing_ops: 3
  slug: whoop-cycle-api
- baseURL: https://api.prod.whoop.com
  baseurl_source: declared
  description: Endpoints for trusted WHOOP partner operations
  name: WHOOP Partner API
  phrasing_intents:
  - id: addTestData
    intent: Generate test lab requisition data
    question: How do I generate test user and lab requisition data for partner testing?
  - id: getLabRequisitionById
    intent: Get a lab requisition and its service requests
    question: How do I fetch a lab requisition with its service requests?
  - id: getServiceRequestById
    intent: Get a service request
    question: How do I look up a single service request by ID?
  - id: requestToken
    intent: Request a partner client access token
    question: How do I exchange my partner credentials for an access token?
  - id: updateLabRequisitionStatus
    intent: Update statuses of all service requests in a requisition
    question: How do I update the status of every service request in a lab requisition?
  - id: updateServiceRequestStatus
    intent: Update a service request's status
    question: How do I update the status of one service request?
  - id: uploadDiagnosticReportResults
    intent: Upload diagnostic report results for a service request
    question: How do I upload the results of a diagnostic test for a service request?
  phrasing_ops: 7
  slug: whoop-partner-api
- baseURL: https://api.prod.whoop.com
  baseurl_source: declared
  description: The Recovery API from WHOOP — 2 operation(s) for recovery.
  name: WHOOP Recovery API
  phrasing_intents:
  - id: getRecoveryCollection
    intent: List a user's recovery scores
    question: What recovery scores have I logged over the last week?
  - id: getRecoveryForCycle
    intent: Get recovery for a sleep cycle
    question: What was my recovery score for a particular sleep cycle?
  phrasing_ops: 2
  slug: whoop-recovery-api
- baseURL: https://api.prod.whoop.com
  baseurl_source: declared
  description: The Sleep API from WHOOP — 3 operation(s) for sleep.
  name: WHOOP Sleep API
  phrasing_intents:
  - id: getSleepById
    intent: Get one sleep record
    question: How do I pull the full sleep record for one night?
  - id: getSleepCollection
    intent: List a user's sleep records
    question: What sleep records do I have across all my nights?
  - id: getSleepStream
    intent: Get the raw signal stream for a sleep
    question: How do I get the raw signal data for a sleep night?
  phrasing_ops: 3
  slug: whoop-sleep-api
- baseURL: https://api.prod.whoop.com
  baseurl_source: declared
  description: Endpoints for retrieving user profile and measurement data.
  name: WHOOP User API
  phrasing_intents:
  - id: getBodyMeasurement
    intent: Get my body measurements
    question: What is my current weight and max heart rate?
  - id: getProfileBasic
    intent: Get my basic profile
    question: What name and email are on my account?
  - id: revokeUserOAuthAccess
    intent: Revoke my OAuth access
    question: How do I revoke the access token I granted to an app?
  phrasing_ops: 3
  slug: whoop-user-api
- baseURL: https://api.prod.whoop.com
  baseurl_source: declared
  description: The Workout API from WHOOP — 2 operation(s) for workout.
  name: WHOOP Workout API
  phrasing_intents:
  - id: getWorkoutById
    intent: Get one workout
    question: Can I fetch a single workout by its ID?
  - id: getWorkoutCollection
    intent: List a user's workouts
    question: Which workouts has a user done?
  phrasing_ops: 2
  slug: whoop-workout-api
artifact_total: 113
asyncapis:
- description: ''
  name: Whoop Webhooks
  slug: whoop-webhooks
collections:
- collection_type: postman
  name: WHOOP Activity ID Mapping API
  slug: postman-whoop-activity-id-mapping-api
- collection_type: postman
  name: WHOOP Activity ID Mapping Cycle API
  slug: postman-whoop-cycle-api
- collection_type: postman
  name: WHOOP Activity ID Mapping Partner API
  slug: postman-whoop-partner-api
- collection_type: postman
  name: WHOOP Activity ID Mapping Recovery API
  slug: postman-whoop-recovery-api
- collection_type: postman
  name: WHOOP Activity ID Mapping Sleep API
  slug: postman-whoop-sleep-api
- collection_type: postman
  name: WHOOP Activity ID Mapping User API
  slug: postman-whoop-user-api
- collection_type: postman
  name: WHOOP Activity ID Mapping Workout API
  slug: postman-whoop-workout-api
- collection_type: open
  name: WHOOP Activity ID Mapping API
  slug: open-whoop-activity-id-mapping-api
- collection_type: open
  name: WHOOP API
  slug: open-whoop-api
- collection_type: open
  name: WHOOP Activity ID Mapping Cycle API
  slug: open-whoop-cycle-api
- collection_type: open
  name: WHOOP Activity ID Mapping Partner API
  slug: open-whoop-partner-api
- collection_type: open
  name: WHOOP Activity ID Mapping Recovery API
  slug: open-whoop-recovery-api
- collection_type: open
  name: WHOOP Activity ID Mapping Sleep API
  slug: open-whoop-sleep-api
- collection_type: open
  name: WHOOP Activity ID Mapping User API
  slug: open-whoop-user-api
- collection_type: open
  name: WHOOP Activity ID Mapping Workout API
  slug: open-whoop-workout-api
common:
- group: design
  href: https://artifacts.apis.io/whoop/rules/whoop-rules.yml
  title: ''
  type: Spectral
  url: rules/whoop-rules.yml
- group: design
  href: https://artifacts.apis.io/whoop/rules/whoop-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/whoop-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/whoop/json-ld/whoop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whoop-context.jsonld
- group: agent
  href: https://artifacts.apis.io/whoop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whoop/asyncapi/whoop-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/whoop-webhooks.yml
- group: design
  href: https://artifacts.apis.io/whoop/data-model/whoop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whoop-data-model.yml
- group: operate
  href: https://artifacts.apis.io/whoop/changelog/whoop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/whoop-changelog.yml
- group: design
  href: https://artifacts.apis.io/whoop/conventions/whoop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whoop-conventions.yml
- group: operate
  href: https://artifacts.apis.io/whoop/lifecycle/whoop-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/whoop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whoop/lifecycle/whoop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whoop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whoop/errors/whoop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whoop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whoop/conformance/whoop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whoop-conformance.yml
- group: other
  href: https://artifacts.apis.io/whoop/overlays/whoop-activity-id-mapping-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whoop-activity-id-mapping-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/whoop/well-known/whoop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whoop-well-known.yml
- group: other
  href: https://artifacts.apis.io/whoop/hosts/whoop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whoop-hosts.yml
- group: build
  href: https://artifacts.apis.io/whoop/integrations/whoop-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/whoop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/whoop/vendors/whoop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whoop-vendors.yml
- group: build
  href: https://artifacts.apis.io/whoop/packages/whoop-packages.yml
  title: ''
  type: SDKs
  url: packages/whoop-packages.yml
- group: build
  href: https://artifacts.apis.io/whoop/packages/whoop-packages.yml
  title: ''
  type: Packages
  url: packages/whoop-packages.yml
- group: other
  href: https://artifacts.apis.io/whoop/capabilities/whoop-capability-edges.yml
  title: WHOOP Business Capability Map
  type: CapabilityMap
  url: capabilities/whoop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whoop/agentic-access/whoop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whoop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whoop/security/whoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whoop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whoop/authentication/whoop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whoop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whoop/scopes/whoop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/whoop-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.whoop.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.whoop.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/WhoopInc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whoop
- group: company
  title: ''
  type: Blog
  url: https://engineering.prod.whoop.com
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.whoop.com/docs/developing/getting-started/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.whoop.com
- group: other
  title: ''
  type: X
  url: https://x.com/whoop
- group: commercial
  href: https://artifacts.apis.io/whoop/plans/whoop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whoop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whoop/rate-limits/whoop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whoop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whoop/finops/whoop-finops.yml
  title: ''
  type: FinOps
  url: finops/whoop-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/whoop/overview
- group: agent
  href: https://artifacts.apis.io/whoop/agentic-access/whoop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whoop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whoop/security/whoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whoop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whoop/authentication/whoop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whoop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whoop/scopes/whoop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/whoop-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://www.whoop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.whoop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.whoop.com/docs/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.whoop.com/docs/developing/oauth/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.whoop.com/docs/developing/oauth/
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.whoop.com/docs/developing/rate-limiting/
- group: design
  title: ''
  type: Webhooks
  url: https://developer.whoop.com/docs/developing/webhooks/
- group: operate
  title: ''
  type: Support
  url: https://developer.whoop.com/docs/developing/support/
- group: operate
  title: ''
  type: Migration
  url: https://developer.whoop.com/docs/developing/v1-v2-migration/
- group: other
  title: ''
  type: DeveloperDashboard
  url: https://developer-dashboard.whoop.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.whoop.com/us/en/membership/
- group: operate
  title: ''
  type: Support
  url: https://support.whoop.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whoop/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/whoop
- group: operate
  title: ''
  type: ContactUs
  url: https://www.whoop.com/us/en/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whoop.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.whoop.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: APITerms
  url: https://www.whoop.com/legal/api-terms/
- group: commercial
  href: https://artifacts.apis.io/whoop/plans/whoop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whoop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whoop/rate-limits/whoop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whoop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whoop/finops/whoop-finops.yml
  title: ''
  type: FinOps
  url: finops/whoop-finops.yml
- group: design
  href: https://artifacts.apis.io/whoop/vocabulary/whoop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whoop-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://www.whoop.com/us/en/thelocker/
- group: agent
  href: https://artifacts.apis.io/whoop/agentic-access/whoop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whoop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whoop/security/whoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whoop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whoop/authentication/whoop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whoop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whoop/scopes/whoop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/whoop-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/whoop/plans/whoop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whoop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whoop/rate-limits/whoop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whoop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whoop/finops/whoop-finops.yml
  title: ''
  type: FinOps
  url: finops/whoop-finops.yml
- group: design
  href: https://artifacts.apis.io/whoop/vocabulary/whoop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whoop-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/whoop/terms/whoop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whoop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whoop/eligibility/whoop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whoop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/whoop/ai-preferences/whoop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/whoop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/whoop/data-license/whoop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whoop-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whoopinc/snowflake-semantic-tools
created: '2026-06-13'
description: WHOOP is a fitness and recovery wearable platform providing a REST API for accessing sleep, recovery, strain, and workout metrics from the WHOOP band. The API uses OAuth 2.0 authorization code flow with Bearer tokens to allow developers to build applications that access member health and performance data including physiological cycles, sleep stages, recovery scores, strain, heart rate, body measurements, and workout records.
examples:
- key_count: 4
  name: WHOOP Cycle Example
  slug: whoop-cycle-example
- key_count: 2
  name: WHOOP Get Recovery Example
  slug: whoop-get-recovery-example
- key_count: 2
  name: WHOOP List Sleep Example
  slug: whoop-list-sleep-example
- key_count: 2
  name: WHOOP List Workouts Example
  slug: whoop-list-workouts-example
- key_count: 4
  name: WHOOP Recovery Example
  slug: whoop-recovery-example
- key_count: 4
  name: WHOOP Sleep Example
  slug: whoop-sleep-example
- key_count: 4
  name: WHOOP User Profile Example
  slug: whoop-user-profile-example
- key_count: 4
  name: WHOOP Webhook Sleep Updated Example
  slug: whoop-webhook-sleep-updated-example
- key_count: 4
  name: WHOOP Workout Example
  slug: whoop-workout-example
features:
- WHOOP 5.0 — fifth-generation wrist-worn strap with 14-day battery life and on-skin sensor improvements
- WHOOP MG — medical-grade variant adding ECG and blood-pressure readings
- Continuous 24/7 monitoring of heart rate, HRV, respiratory rate, skin temperature, and SpO2
- Daily Recovery score based on HRV, resting heart rate, and sleep performance
- Daily Strain score capturing cardiovascular load across all activities
- Sleep coaching with stage-by-stage analysis (light, deep, REM) and Sleep Performance %
- Workout auto-detection with heart-rate zone breakdowns
- Stress Monitor and Daily Outlook AI coaching
- Health Monitor with vitals trends and abnormality alerts
- WHOOP Coach generative AI assistant for personalized insights
- Three subscription tiers — ONE ($199/yr), PEAK ($239/yr), LIFE ($359/yr)
- Developer Platform with OAuth 2.0 (authorization code) member-data API
- Trusted Partner program with client-credentials OAuth for lab and diagnostics integrations
- v2 REST API with UUID resource identifiers and pagination cursors
- Webhooks for recovery, sleep, and workout updated/deleted events with HMAC SHA-256 signing
- Six member-data scopes — read:recovery, read:cycles, read:workout, read:sleep, read:profile, read:body_measurement
- Rate limits — 100 requests/minute and 10,000 requests/day per client, with X-RateLimit-* headers
- v1-to-v2 activity-mapping endpoint for migration
- Mobile apps for iOS, Android, and Wear OS / Apple Watch companion experience
- Garmin, Strava, TrainingPeaks, Apple Health, and Google Health Connect integrations
- Community SDKs (Python `hedgertronic/whoop`, MCP server `shashankswe2020-ux/whoop-mcp`)
finops:
- has_sources: false
  method: generated
  name: WHOOP Finops
  primary_unit: ''
  service_category: ''
  slug: whoop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whoop.png
json_schemas:
- name: ActivityIdMappingResponse
  property_count: 1
  slug: whoop-activity-id-mapping-response
- name: ActivityIdMappingResponse
  property_count: 1
  slug: whoop-activityidmappingresponse
- name: Appointment
  property_count: 2
  slug: whoop-appointment
- name: CreateObservationRequest
  property_count: 5
  slug: whoop-createobservationrequest
- name: Cycle
  property_count: 9
  slug: whoop-cycle
- name: CycleScore
  property_count: 4
  slug: whoop-cyclescore
- name: DiagnosticReportCreateRequest
  property_count: 2
  slug: whoop-diagnostic-report-create-request
- name: DiagnosticReportCreateRequest
  property_count: 2
  slug: whoop-diagnosticreportcreaterequest
- name: LabRequisition
  property_count: 6
  slug: whoop-lab-requisition
- name: LabRequisition
  property_count: 6
  slug: whoop-labrequisition
- name: PaginatedCycleResponse
  property_count: 2
  slug: whoop-paginated-cycle-response
- name: PaginatedSleepResponse
  property_count: 2
  slug: whoop-paginated-sleep-response
- name: PaginatedCycleResponse
  property_count: 2
  slug: whoop-paginatedcycleresponse
- name: PaginatedSleepResponse
  property_count: 2
  slug: whoop-paginatedsleepresponse
- name: PartnerTokenRequest
  property_count: 4
  slug: whoop-partner-token-request
- name: PartnerTokenResponse
  property_count: 3
  slug: whoop-partner-token-response
- name: PartnerTokenRequest
  property_count: 4
  slug: whoop-partnertokenrequest
- name: PartnerTokenResponse
  property_count: 3
  slug: whoop-partnertokenresponse
- name: Patient
  property_count: 1
  slug: whoop-patient
- name: PatientCore
  property_count: 1
  slug: whoop-patientcore
- name: RecoveryCollection
  property_count: 2
  slug: whoop-recovery-collection
- name: Recovery
  property_count: 7
  slug: whoop-recovery
- name: RecoveryCollection
  property_count: 2
  slug: whoop-recoverycollection
- name: RecoveryScore
  property_count: 6
  slug: whoop-recoveryscore
- name: ServiceRequest
  property_count: 6
  slug: whoop-service-request
- name: ServiceRequestStatusRequest
  property_count: 2
  slug: whoop-service-request-status-request
- name: ServiceRequest
  property_count: 6
  slug: whoop-servicerequest
- name: ServiceRequestStatusRequest
  property_count: 2
  slug: whoop-servicerequeststatusrequest
- name: Sleep
  property_count: 12
  slug: whoop-sleep
- name: SleepStreamResponse
  property_count: 2
  slug: whoop-sleep-stream-response
- name: SleepNeeded
  property_count: 4
  slug: whoop-sleepneeded
- name: SleepScore
  property_count: 6
  slug: whoop-sleepscore
- name: SleepStageSummary
  property_count: 8
  slug: whoop-sleepstagesummary
- name: SleepStreamDataPoint
  property_count: 7
  slug: whoop-sleepstreamdatapoint
- name: SleepStreamResponse
  property_count: 2
  slug: whoop-sleepstreamresponse
- name: UnilabsAppointment
  property_count: 4
  slug: whoop-unilabsappointment
- name: UnilabsCollectionAddress
  property_count: 5
  slug: whoop-unilabscollectionaddress
- name: UnilabsPatient
  property_count: 10
  slug: whoop-unilabspatient
- name: UserBasicProfile
  property_count: 4
  slug: whoop-user-basic-profile
- name: UserBodyMeasurement
  property_count: 3
  slug: whoop-user-body-measurement
- name: UserBasicProfile
  property_count: 4
  slug: whoop-userbasicprofile
- name: UserBodyMeasurement
  property_count: 3
  slug: whoop-userbodymeasurement
- name: WorkoutCollection
  property_count: 2
  slug: whoop-workout-collection
- name: WHOOP Workout
  property_count: 11
  slug: whoop-workout
- name: WorkoutV2
  property_count: 12
  slug: whoop-workout-v2
- name: WorkoutCollection
  property_count: 2
  slug: whoop-workoutcollection
- name: WorkoutScore
  property_count: 9
  slug: whoop-workoutscore
- name: WorkoutV2
  property_count: 12
  slug: whoop-workoutv2
- name: ZoneDurations
  property_count: 6
  slug: whoop-zonedurations
jsonld:
- class_count: 2
  name: Whoop Context
  property_count: 16
  slug: whoop-context
layout: provider
modified: '2026-06-13'
name: WHOOP
nav: Providers
network: true
overview: 'WHOOP publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Activity ID Mapping API, Cycle API, Partner API, and 4 more. Tagged areas include Fitness, Wearables, Health, Recovery, and Sleep.


  The WHOOP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  WHOOP''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, developer portal, getting-started guide, and 69 more developer resources.'
plans:
- name: WHOOP Plans Pricing
  plan_count: 1
  slug: whoop-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: WHOOP Rate Limits
  slug: whoop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WHOOP — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: whoop-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: WHOOP API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: whoop-rules
scopes:
- name: WHOOP Scopes
  scope_count: 7
  slug: whoop-scopes
  summary_line: 7 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 12.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.23
  coverage:
    artifact_dirs: 47
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 73.6
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whoop/whoop-2026-06-20T201453.png
security:
- kind: authentication
  name: WHOOP Authentication
  slug: whoop-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: WHOOP Domain Security
  slug: whoop-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: whoop-submit-diagnostic-report
  slug: whoop-submit-diagnostic-report
  url: https://artifacts.apis.io/whoop/skills/whoop-submit-diagnostic-report.md
slug: whoop
tags:
- Fitness
- Wearables
- Health
- Recovery
- Sleep
- Workouts
- Strain
- Heart Rate
- Performance
- Wellness
website: https://www.whoop.com
---
