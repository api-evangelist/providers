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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Polar Agentic Access
  operation_count: 70
  slug: polar-agentic-access
  summary_line: 70 operations · 13 acting
api_count: 2
apis:
- description: The Polar BLE SDK enables iOS and Android applications to stream live data from Polar sensors over Bluetooth Low Energy. Supports H10, H9, Verity Sense, OH1, Ignite 3, Polar 360/Loop, Vantage V3, Vant
  name: Polar BLE SDK
  slug: polar-ble-sdk
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: Cardio load is based on training impulse calculation (TRIMP), a commonly accepted and scientifically proven method to quantify training load. Your Cardio load value tells you how much strain your trai
  name: Polar Cardio load API
  phrasing_intents:
  - id: getV3UsersCardioLoad
    intent: List cardio load for the last 28 days
    question: What is my cardio load for each of the last 28 days?
  - id: getV3UsersCardioLoadByDate
    intent: Get cardio load for one day
    question: What was my cardio load on a specific day?
  - id: getV3UsersCardioLoadDate
    intent: Get cardio load for a date range
    question: What was my cardio load over a range of days?
  - id: getV3UsersCardioLoadPeriodDaysByDays
    intent: Get cardio load for a number of days back
    question: What has my cardio load been over the last N days?
  - id: getV3UsersCardioLoadPeriodMonthsByMonths
    intent: Get cardio load history for a period
    question: How has my cardio load trended over the last 3 months?
  phrasing_ops: 5
  slug: polar-cardio-load-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: 'This resource allows partners to access their users'' continuous heart rate data. Continuous heart rate is recorded with supported devices when the heart rate tracking is turned on in device settings. '
  name: Polar Continuous Heart Rate API
  phrasing_intents:
  - id: getV3UsersContinuousHeartRateByDate
    intent: Get continuous heart rate for one day
    question: Can I pull continuous heart rate samples for a single day?
  - id: getV3UsersContinuousHeartRate
    intent: Get continuous heart rate for a date range
    question: Can I get continuous heart rate over a date range?
  phrasing_ops: 2
  slug: polar-continuous-heart-rate-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: This resource allows partners to access their users' daily activity data. Webhooks are used to notify partners when new data is available.
  name: Polar Daily activity API
  phrasing_intents:
  - id: listActivitiesWithoutTransaction
    intent: List daily activity summaries
    question: How many steps did I take each day this week?
  - id: getActivityWithoutTransaction
    intent: Get a day's activity summary
    question: What was my activity summary for a specific day?
  - id: listActivitySamplesWithoutTransaction
    intent: List activity samples
    question: Can I pull raw activity samples for a date range?
  - id: getActivitySamplesWithoutTransaction
    intent: Get activity samples for a day
    question: What activity samples were recorded on a given day?
  phrasing_ops: 4
  slug: polar-daily-activity-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: This resource allows partners to access their users' daily activity data. During the transfer, the activity data is copied also into the AccessLink database so the end-users cannot change the data tha
  name: Polar Daily activity (deprecated) API
  phrasing_intents:
  - id: createActivityTransaction
    intent: Start an activity data transaction
    question: How do I pull a user's latest activity summaries into my app?
  - id: listActivities
    intent: List activities in a transaction
    question: What activity summaries were included in a transaction?
  - id: commitActivityTransaction
    intent: Commit an activity transaction
    question: How do I confirm I've received all activity data from a transaction?
  - id: getActivitySummary
    intent: Get one activity summary
    question: How do I read a single activity summary from a transaction?
  - id: getStepSamples
    intent: Get step samples for an activity
    question: How do I get step-by-step step counts for an activity?
  - id: getZoneSamples
    intent: Get heart zone samples for an activity
    question: How do I get heart zone samples for an activity?
  phrasing_ops: 6
  slug: polar-daily-activity-deprecated-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: This resource allows partners to access their users' Elixir&trade; Biosensing data. All time values are UTC times. Elixir&trade; Biosensing data consists of body temperature data, sleep skin temperatu
  name: Polar Elixir&trade; Biosensing API
  phrasing_intents:
  - id: getV3UsersBiosensingBodytemperature
    intent: Get body temperature data
    question: What was my core body temperature over the last few days?
  - id: getV3UsersBiosensingSkintemperature
    intent: Get sleep skin temperature data
    question: What was my skin temperature while I was asleep?
  - id: getV3UsersBiosensingSkincontacts
    intent: Get skin contact data
    question: When did my watch make skin contact during the day?
  - id: getV3UsersBiosensingEcg
    intent: Get wrist ECG test results
    question: What did my wrist ECG test show?
  - id: getV3UsersBiosensingSpo2
    intent: Get SpO2 test results
    question: What was my blood oxygen saturation reading?
  phrasing_ops: 5
  slug: polar-elixir-trade-biosensing-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: Resources for getting information about exercise. These endpoints do not require an active transaction, but they use hashed id.
  name: Polar Exercises API
  phrasing_intents:
  - id: listExercisesWithoutTransaction
    intent: List exercises uploaded to Flow
    question: Which exercises have I uploaded to Flow in the last 30 days?
  - id: getExerciseWithoutTransaction
    intent: Get an exercise by ID
    question: How do I fetch one exercise by its hashed ID?
  - id: getExerciseFitWithoutTransaction
    intent: Download an exercise as a FIT file
    question: Can I download an exercise as a FIT file?
  - id: getExerciseTcxWithoutTransaction
    intent: Download an exercise as a TCX file
    question: Can I export an exercise as a TCX file?
  - id: getExerciseGpxWithoutTransaction
    intent: Download an exercise as a GPX file
    question: Can I get an exercise's route as a GPX file?
  phrasing_ops: 5
  slug: polar-exercises-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: 'This resource allows partners to access their users'' training data. All time values are UTC except start-time. Start-time is the time set on the training computer. Each transaction will consist of at '
  name: Polar Exercises (deprecated) API
  phrasing_intents:
  - id: createExerciseTransaction
    intent: Check for new training data and create a transaction
    question: How do I get new training data from a user's device into my app?
  - id: listExercises
    intent: List training sessions in a transaction
    question: Which training sessions are in a transaction I started?
  - id: commitExerciseTransaction
    intent: Commit an exercise transaction
    question: How do I confirm I've received all training session data from a transaction?
  - id: getExerciseSummary
    intent: Get a training session summary
    question: Can I get a summary of one training session in a transaction?
  - id: getFit
    intent: Get a training session in FIT format
    question: Can I download a single session as a FIT file?
  - id: getGpx
    intent: Get a training session as GPX
    question: Can I get a session's route as GPX with pause times included?
  - id: getHeartRateZones
    intent: Get heart rate zones for a session
    question: What heart rate zones did a user hit during a session?
  - id: getAvailableSamples
    intent: List sample data links for a session
    question: Which sample data types are available for a training session?
  phrasing_ops: 10
  slug: polar-exercises-deprecated-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: 'Nightly Recharge&trade; is a recovery measurement that shows how well your body recovers from daily training and stress. It is based on heart rate variability (HRV) and overnight heart rate data. The '
  name: Polar Nightly Recharge API
  phrasing_intents:
  - id: listNightlyRecharge
    intent: List nightly sleep recharge data
    question: How has my sleep recharge looked over the last 28 days?
  - id: getV3UsersNightlyRechargeByDate
    intent: Get a single night's recharge data
    question: What was my sleep recharge score on a specific night?
  phrasing_ops: 2
  slug: polar-nightly-recharge-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: This resource allows partners to access their users' physical information.
  name: Polar Physical info API
  phrasing_intents:
  - id: getUserPhysicalInformation
    intent: Get the user's physical information
    question: What is my user's height, weight and age?
  phrasing_ops: 1
  slug: polar-physical-info-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: This resource allows partners to access their users' physical information. Whenever some user's physical information changes, new entry containing full physical info is stored to AccessLink. Pull noti
  name: Polar Physical info (deprecated) API
  phrasing_intents:
  - id: createPhysicalInfoTransaction
    intent: Start a transaction to fetch physical info
    question: How do I fetch a user's physical information from their device?
  - id: listPhysicalInfos
    intent: List physical info entries in a transaction
    question: What physical information was returned in a transaction?
  - id: commitPhysicalInfoTransaction
    intent: Commit a physical info transaction
    question: How do I confirm I've received all physical information?
  - id: getPhysicalInfo
    intent: Get one physical info entry
    question: How do I read a single physical information entry?
  phrasing_ops: 4
  slug: polar-physical-info-deprecated-api
- baseURL: https://teampro.api.polar.com
  baseurl_source: contract
  description: Endpoints for getting players training session and details. <aside class='notice'> Only training sessions that are done during time the player has been linked to team roster will be visible here. </as
  name: Polar Player training sessions API
  phrasing_intents:
  - id: getV1PlayersByPlayerIdTrainingSessions
    intent: List a player's training sessions
    question: What training sessions has a player completed?
  - id: getV1TrainingSessionsByPlayerSessionId
    intent: Get a player training session
    question: How do I view the raw data of one training session?
  - id: getV1TrainingSessionsByPlayerSessionIdSessionSummary
    intent: Get trimmed values of a training session
    question: What are the trimmed summary values of a session?
  - id: getV1TrainingSessionsByPlayerSessionIdPhaseSummaries
    intent: Get phase summaries of a training session
    question: How do I see the phase-by-phase summary of a session?
  phrasing_ops: 4
  slug: polar-player-training-sessions-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: This resource allows partners to check if their users have available data for downloading. Use client credentials authentication. Returns object holding list of available data objects.
  name: Polar Pull notifications API
  phrasing_intents:
  - id: list
    intent: List available exercises and activities
    question: What exercises and activities are available for users?
  phrasing_ops: 1
  slug: polar-pull-notifications-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: Sleep endpoints support [Polar Sleep Plus&trade;](https://www.polar.com/en/smart-coaching/polar-sleep-plus) and [Sleep Plus Stages&trade;](https://www.polar.com/en/smart-coaching/sleep-plus-stages). A
  name: Polar Sleep API
  phrasing_intents:
  - id: listNights
    intent: List sleep data for the last 28 days
    question: How has my sleep looked over the last month?
  - id: getV3UsersSleepByDate
    intent: Get sleep data for one date
    question: What did my sleep look like on a specific day?
  - id: getV3UsersSleepAvailable
    intent: List dates with sleep data
    question: Which dates have sleep data available?
  phrasing_ops: 3
  slug: polar-sleep-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: This resource allows partners to access their users' SleepWise&trade; data. All time values are UTC times. SleepWise&trade; data is calculated for [SleepWise&trade;](https://support.polar.com/en/polar
  name: Polar SleepWise&trade; API
  phrasing_intents:
  - id: getV3UsersSleepwiseAlertness
    intent: Get Sleep Wise alertness periods for the last 28 days
    question: What is my Sleep Wise alertness period data for the past month?
  - id: getV3UsersSleepwiseAlertnessDate
    intent: Get Sleep Wise alertness periods for a date range
    question: Can I get Sleep Wise alertness data for a specific date range?
  - id: getV3UsersSleepwiseCircadianBedtime
    intent: Get circadian bedtime data
    question: What is my circadian bedtime pattern over the last 28 days?
  - id: getV3UsersSleepwiseCircadianBedtimeDate
    intent: Get Sleep Wise circadian bedtime periods for a date range
    question: Can I get Sleep Wise circadian bedtime data for a specific date range?
  phrasing_ops: 4
  slug: polar-sleepwise-trade-api
- baseURL: https://teampro.api.polar.com
  baseurl_source: contract
  description: Endpoints for getting teams and team details.
  name: Polar Team API
  phrasing_intents:
  - id: getV1Teams
    intent: List teams
    question: Which teams exist in my account?
  - id: getV1TeamsByTeamId
    intent: Get a team's details
    question: What are the details of one team?
  - id: getV1TeamsByTeamIdSportProfiles
    intent: Get a team's sport profiles
    question: Which sport profiles does a team have?
  phrasing_ops: 3
  slug: polar-team-api
- baseURL: https://teampro.api.polar.com
  baseurl_source: contract
  description: Endpoints for getting team training sessions and details.
  name: Polar Team training sessions API
  phrasing_intents:
  - id: getV1TeamsByTeamIdTrainingSessions
    intent: List a team's training sessions
    question: What training sessions has my team done?
  - id: getV1TeamsTrainingSessionsByTrainingSessionId
    intent: Get a team training session
    question: How long did a specific team training session last?
  phrasing_ops: 2
  slug: polar-team-training-sessions-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: This resource provides all the necessary functions to manage users.
  name: Polar Users API
  phrasing_intents:
  - id: registerUser
    intent: Register a user who authorized the partner
    question: How do I register a user after they've authorized my partner app?
  - id: getUserInformation
    intent: Get a user's basic information
    question: What basic information is available for a registered user?
  - id: deleteUser
    intent: De-register a user and revoke their access
    question: How do I stop receiving a user's data when they revoke access?
  phrasing_ops: 3
  slug: polar-users-api
- baseURL: https://www.polaraccesslink.com/
  baseurl_source: declared
  description: Webhook resources provides endpoints for creating, modifying and deleting webhooks.
  name: Polar Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook for AccessLink events
    question: How do I get AccessLink push notifications when events happen?
  - id: getWebhook
    intent: Check whether a webhook exists
    question: Is there already a webhook configured for my AccessLink?
  - id: postV3WebhooksActivate
    intent: Reactivate a deactivated webhook
    question: How do I turn a deactivated webhook back on?
  - id: postV3WebhooksDeactivate
    intent: Deactivate a webhook
    question: How do I stop a webhook from sending notifications?
  - id: updateWebhook
    intent: Change a webhook's URL or events
    question: How do I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  phrasing_ops: 6
  slug: polar-webhooks-api
artifact_total: 119
collections:
- collection_type: open
  name: Polar AccessLink API
  slug: open-polar-accesslink-api
- collection_type: open
  name: Polar AccessLink Webhooks
  slug: open-polar-accesslink-webhooks-asyncapi
- collection_type: open
  name: Polar AccessLink Cardio load API
  slug: open-polar-cardio-load-api
- collection_type: open
  name: Polar AccessLink Cardio load Continuous Heart Rate API
  slug: open-polar-continuous-heart-rate-api
- collection_type: open
  name: Polar AccessLink Cardio load Daily activity API
  slug: open-polar-daily-activity-api
- collection_type: open
  name: Polar AccessLink Cardio load Daily activity (deprecated) API
  slug: open-polar-daily-activity-deprecated-api
- collection_type: open
  name: Polar AccessLink Cardio load Elixir&trade; Biosensing API
  slug: open-polar-elixir-trade-biosensing-api
- collection_type: open
  name: Polar AccessLink Cardio load Exercises API
  slug: open-polar-exercises-api
- collection_type: open
  name: Polar AccessLink Cardio load Exercises (deprecated) API
  slug: open-polar-exercises-deprecated-api
- collection_type: open
  name: Polar AccessLink Cardio load Nightly Recharge API
  slug: open-polar-nightly-recharge-api
- collection_type: open
  name: Polar AccessLink Cardio load Physical info API
  slug: open-polar-physical-info-api
- collection_type: open
  name: Polar AccessLink Cardio load Physical info (deprecated) API
  slug: open-polar-physical-info-deprecated-api
- collection_type: open
  name: Polar AccessLink Cardio load Player training sessions API
  slug: open-polar-player-training-sessions-api
- collection_type: open
  name: Polar AccessLink Cardio load Pull notifications API
  slug: open-polar-pull-notifications-api
- collection_type: open
  name: Polar AccessLink Cardio load Sleep API
  slug: open-polar-sleep-api
- collection_type: open
  name: Polar AccessLink Cardio load SleepWise&trade; API
  slug: open-polar-sleepwise-trade-api
- collection_type: open
  name: Polar AccessLink Cardio load Team API
  slug: open-polar-team-api
- collection_type: open
  name: Polar AccessLink Cardio load Team training sessions API
  slug: open-polar-team-training-sessions-api
- collection_type: open
  name: TeamPro API
  slug: open-polar-teampro-api
- collection_type: open
  name: Polar AccessLink Cardio load Users API
  slug: open-polar-users-api
- collection_type: open
  name: Polar AccessLink Cardio load Webhooks API
  slug: open-polar-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/polar/rules/polar-rules.yml
  title: ''
  type: Spectral
  url: rules/polar-rules.yml
- group: design
  href: https://artifacts.apis.io/polar/json-ld/polar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/polar-context.jsonld
- group: design
  href: https://artifacts.apis.io/polar/vocabulary/polar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/polar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/polar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polar/data-model/polar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polar-data-model.yml
- group: auth
  href: https://artifacts.apis.io/polar/security/polar-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/polar-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/polar/errors/polar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polar/conformance/polar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polar-conformance.yml
- group: other
  href: https://artifacts.apis.io/polar/overlays/polar-cardio-load-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/polar-cardio-load-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/polar/well-known/polar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/polar-security.txt
- group: auth
  href: https://artifacts.apis.io/polar/well-known/polar-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/polar-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/polar/well-known/polar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polar-well-known.yml
- group: other
  href: https://artifacts.apis.io/polar/hosts/polar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polar-hosts.yml
- group: build
  href: https://artifacts.apis.io/polar/integrations/polar-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/polar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/polar/vendors/polar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polar-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.polar.com/
- group: company
  title: ''
  type: Website
  url: https://www.polar.com/
- group: other
  href: https://artifacts.apis.io/polar/capabilities/polar-capability-edges.yml
  title: Polar Business Capability Map
  type: CapabilityMap
  url: capabilities/polar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/polar/agentic-access/polar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/polar/security/polar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polar/security/polar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/polar/authentication/polar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/polar/scopes/polar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/polar-scopes.yml
- group: start
  title: Polar
  type: Portal
  url: https://www.polar.com/en
- group: start
  title: Polar Developers
  type: Portal
  url: https://www.polar.com/en/developers
- group: start
  title: Polar API for Business
  type: Portal
  url: https://www.polar.com/en/business/api
- group: docs
  title: AccessLink API Documentation
  type: Documentation
  url: https://www.polar.com/accesslink-api/
- group: docs
  title: TeamPro API Documentation
  type: Documentation
  url: https://www.polar.com/teampro-api/
- group: start
  title: AccessLink Partner Admin Console
  type: Signup
  url: https://admin.polaraccesslink.com/
- group: build
  title: Polar SDK
  type: SDKs
  url: https://www.polar.com/en/business/sdk
- group: build
  title: Polar Official GitHub
  type: GitHubOrganization
  url: https://github.com/polarofficial
- group: build
  title: Polar BLE SDK
  type: SDKs
  url: https://github.com/polarofficial/polar-ble-sdk
- group: build
  title: AccessLink Python Example
  type: CodeExamples
  url: https://github.com/polarofficial/accesslink-example-python
- group: build
  title: Mobile App Starter for Polar Sensors
  type: CodeExamples
  url: https://github.com/polarofficial/create-mobile-app-for-polar-sensors
- group: start
  title: Polar Flow
  type: Portal
  url: https://flow.polar.com/
- group: operate
  title: Polar Support
  type: Support
  url: https://support.polar.com/en
- group: docs
  title: Compatible Apps
  type: Documentation
  url: https://www.polar.com/en/compatible-apps
- group: company
  title: Research Collaboration
  type: Partners
  url: https://www.polar.com/en/science/collaborate-with-us
- group: commercial
  title: AccessLink Limited License Agreement
  type: TermsOfService
  url: https://www.polar.com/en/legal/polar-api-agreement
- group: commercial
  title: Privacy Notice
  type: PrivacyPolicy
  url: https://www.polar.com/en/legal/privacy-notice
- group: commercial
  title: Legal
  type: TermsOfService
  url: https://www.polar.com/en/legal
- group: company
  title: Polar on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/polar-electro
- group: company
  title: Polar on X
  type: Twitter
  url: https://twitter.com/PolarGlobal
- group: learn
  title: Polar on YouTube
  type: YouTube
  url: https://www.youtube.com/user/PolarGlobalOfficial
- group: company
  title: Polar on Facebook
  type: Facebook
  url: https://www.facebook.com/polarglobal
- group: company
  title: Polar on Instagram
  type: Instagram
  url: https://www.instagram.com/polarglobal/
- group: company
  title: Polar Blog
  type: Blog
  url: https://www.polar.com/blog/
- group: docs
  title: Polar Products
  type: Documentation
  url: https://www.polar.com/en/products
- group: commercial
  href: https://artifacts.apis.io/polar/terms/polar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polar/privacy/polar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polar/eligibility/polar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/polar/ai-preferences/polar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/polar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/polar/data-license/polar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polar-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Polar Electro Oy (operating as Polar Global) is a Finnish sports and fitness technology company founded in 1977 and headquartered in Kempele, Finland. Polar invented the first wireless wearable heart rate monitor — the Sport Tester PE 2000 in 1982 — and remains one of the longest-standing brands in consumer heart rate sensing, GPS sports watches, and fitness wearables. The Polar device portfolio includes the H10 and H9 chest straps, the Verity Sense and OH1 optical sensors, the Polar 360 and Loop fitness bands, and the Vantage, Grit X, Pacer, Ignite, and Unite watch lines, along with a dedicated equine sensor line. Developers access Polar data through the Polar AccessLink API for consumer Polar Flow data, the Polar TeamPro API for team and player training sessions, and the open-source Polar BLE SDK for iOS and Android applications that stream live sensor data over Bluetooth Low Energy.
features:
- Polar AccessLink API with OAuth2 access to Polar Flow user training, activity, sleep, and biosensing data
- Continuous heart rate (5-minute samples), Nightly Recharge, SleepWise alertness, and circadian bedtime endpoints
- Cardio Load training-impulse calculation across days and months
- Elixir biosensing endpoints — ECG, SpO2, body and skin temperature, skin contacts
- Exercise downloads in JSON, FIT, TCX, and GPX formats
- Webhook subscriptions for real-time delivery of new training, activity, and sleep data
- Transactional endpoints (data is discarded after commit) and non-transactional persistent endpoints
- Polar TeamPro API for coaches with team and player training session data
- OAuth2 authorization-code flow with team_read scope for TeamPro and accesslink.read_all for AccessLink
- Partner registration and OAuth credential management at admin.polaraccesslink.com
- Polar BLE SDK for iOS (Swift) and Android (Kotlin/Java) streaming live HR, ECG, ACC, PPG, gyro, magnetometer, PPI
- Supported sensors include H10, H9, Verity Sense, OH1, Polar 360/Loop, Vantage V3, Vantage M3, Grit X2 Pro, Pacer Pro
- Heart-rate monitoring pioneer — first wireless wearable HR monitor (Sport Tester PE 2000, 1982)
- Google Fit and Apple HealthKit integration paths for consumer data sharing
- Dynamic rate limiting on AccessLink based on registered user count (15-minute and 24-hour windows)
- TeamPro API rate limit of 1 request/second with 100-request burst
- Polar Flow ecosystem (web at flow.polar.com plus iOS, Android, and Huawei mobile apps)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polar.png
json_schemas:
- name: activity-day-with-samples
  property_count: 4
  slug: polar-activity-day-with-samples
- name: activity-log
  property_count: 1
  slug: polar-activity-log
- name: activity
  property_count: 9
  slug: polar-activity
- name: activity-step-samples
  property_count: 3
  slug: polar-activity-step-samples
- name: activity-summary-with-all-samples
  property_count: 11
  slug: polar-activity-summary-with-all-samples
- name: activity-zone-samples
  property_count: 3
  slug: polar-activity-zone-samples
- name: alertness
  property_count: 14
  slug: polar-alertness
- name: array-of-activity-day-with-samples
  property_count: 0
  slug: polar-array-of-activity-day-with-samples
- name: array-of-activity-summary-with-all-samples
  property_count: 0
  slug: polar-array-of-activity-summary-with-all-samples
- name: available-sleeps
  property_count: 1
  slug: polar-available-sleeps
- name: available-user-datas
  property_count: 1
  slug: polar-available-user-datas
- name: body-temperature-period
  property_count: 7
  slug: polar-body-temperature-period
- name: cardio-load-schema
  property_count: 0
  slug: polar-cardio-load-schema
- name: circadian-bedtime
  property_count: 10
  slug: polar-circadian-bedtime
- name: continuous-heartrate
  property_count: 3
  slug: polar-continuous-heartrate
- name: createdWebhook
  property_count: 1
  slug: polar-created-webhook
- name: ecg-test-result
  property_count: 12
  slug: polar-ecg-test-result
- name: exerciseHashId
  property_count: 25
  slug: polar-exercise-hash-id
- name: exercise
  property_count: 23
  slug: polar-exercise
- name: exercisesHashId
  property_count: 0
  slug: polar-exercises-hash-id
- name: exercises
  property_count: 1
  slug: polar-exercises
- name: nightly-recharge
  property_count: 11
  slug: polar-nightly-recharge
- name: nights
  property_count: 1
  slug: polar-nights
- name: paginationResponse
  property_count: 4
  slug: polar-pagination-response
- name: physical-info
  property_count: 15
  slug: polar-physical-info
- name: physical-information
  property_count: 12
  slug: polar-physical-information
- name: physical-informations
  property_count: 1
  slug: polar-physical-informations
- name: playerTeamTrainingSessionDetails
  property_count: 34
  slug: polar-player-team-training-session-details
- name: playerTeamTrainingSessionPhaseSummary
  property_count: 34
  slug: polar-player-team-training-session-phase-summary
- name: playerTrainingSessionDetails
  property_count: 34
  slug: polar-player-training-session-details
- name: playerTrainingSession
  property_count: 14
  slug: polar-player-training-session
- name: recharges
  property_count: 1
  slug: polar-recharges
- name: register
  property_count: 1
  slug: polar-register
- name: sample
  property_count: 3
  slug: polar-sample
- name: samples
  property_count: 1
  slug: polar-samples
- name: skin-contact-period
  property_count: 5
  slug: polar-skin-contact-period
- name: skin-temperature
  property_count: 3
  slug: polar-skin-temperature
- name: sleep
  property_count: 24
  slug: polar-sleep
- name: spo2-test-result
  property_count: 12
  slug: polar-spo2-test-result
- name: teamDetails
  property_count: 7
  slug: polar-team-details
- name: team
  property_count: 5
  slug: polar-team
- name: teamSportProfile
  property_count: 12
  slug: polar-team-sport-profile
- name: trainingSessionDetails
  property_count: 26
  slug: polar-training-session-details
- name: trainingSession
  property_count: 14
  slug: polar-training-session
- name: transaction-location
  property_count: 2
  slug: polar-transaction-location
- name: user
  property_count: 10
  slug: polar-user
- name: webhookInfo
  property_count: 1
  slug: polar-webhook-info
- name: webhookPatch
  property_count: 2
  slug: polar-webhook-patch
- name: webhookRequest
  property_count: 2
  slug: polar-webhook-request
- name: zones
  property_count: 1
  slug: polar-zones
jsonld:
- class_count: 85
  name: Polar Context
  property_count: 296
  slug: polar-context
layout: provider
modified: '2026-05-30'
name: Polar
nav: Providers
network: true
overview: 'Polar publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Cardio load API, Continuous Heart Rate API, Daily activity API, and 16 more. Tagged areas include Fitness, Health, Wearables, Heart Rate, and Sports.


  The Polar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Polar''s developer surface includes authentication, developer portal, documentation, signup flow, code examples, support, YouTube channel, and 46 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Polar API Rules
  rule_count: 71
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 11
  slug: polar-rules
scopes:
- name: Polar Scopes
  scope_count: 2
  slug: polar-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 12.1
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.48
  coverage:
    artifact_dirs: 37
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 73.7
    developer_ergonomics: 45.9
    discoverability: 67.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 78.9
      total: 19
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polar/polar-2026-06-20T191849.png
security:
- kind: authentication
  name: Polar Authentication
  slug: polar-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Polar Domain Security
  slug: polar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Polar Vulnerability Disclosure
  slug: polar-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: polar-create-exercise-transaction
  slug: polar-create-exercise-transaction
  url: https://artifacts.apis.io/polar/skills/polar-create-exercise-transaction.md
- name: polar-create-get-delete-user
  slug: polar-create-get-delete-user
  url: https://artifacts.apis.io/polar/skills/polar-create-get-delete-user.md
- name: polar-daily-activity-transaction
  slug: polar-daily-activity-transaction
  url: https://artifacts.apis.io/polar/skills/polar-daily-activity-transaction.md
- name: polar-physical-info-transaction
  slug: polar-physical-info-transaction
  url: https://artifacts.apis.io/polar/skills/polar-physical-info-transaction.md
- name: polar-webhook-setup
  slug: polar-webhook-setup
  url: https://artifacts.apis.io/polar/skills/polar-webhook-setup.md
slug: polar
tags:
- Fitness
- Health
- Wearables
- Heart Rate
- Sports
- Training
- Sleep
- Activity Tracking
- Sensors
- Bluetooth
- Wellness
website: https://www.polar.com/
---
