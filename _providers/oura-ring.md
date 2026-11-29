---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Oura Agentic Access
  operation_count: 154
  slug: oura-ring-agentic-access
  summary_line: 154 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Daily Activity Routes API from Oura — 2 operation(s) for daily activity routes.
  name: Oura Daily Activity Routes API
  phrasing_intents:
  - id: Multiple_daily_activity_Documents_v2_usercollection_daily_activity_get
    intent: List daily activity records
    question: How do I get my daily activity data for a date range?
  - id: Single_daily_activity_Document_v2_usercollection_daily_activity__document_id__get
    intent: Get one daily activity record
    question: How do I fetch a single day's activity record?
  phrasing_ops: 2
  slug: oura-ring-daily-activity-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Daily Cardiovascular Age Routes API from Oura — 2 operation(s) for daily cardiovascular age routes.
  name: Oura Daily Cardiovascular Age Routes API
  phrasing_intents:
  - id: Multiple_daily_cardiovascular_age_Documents_v2_usercollection_daily_cardiovascular_age_get
    intent: List daily cardiovascular age readings
    question: What is my cardiovascular age for each day?
  - id: Single_daily_cardiovascular_age_Document_v2_usercollection_daily_cardiovascular_age__document_id__get
    intent: Get one daily cardiovascular age reading
    question: What was my cardiovascular age on a specific day?
  phrasing_ops: 2
  slug: oura-ring-daily-cardiovascular-age-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Daily Readiness Routes API from Oura — 2 operation(s) for daily readiness routes.
  name: Oura Daily Readiness Routes API
  phrasing_intents:
  - id: Multiple_daily_readiness_Documents_v2_usercollection_daily_readiness_get
    intent: List daily readiness scores
    question: What is my daily readiness score for each day?
  - id: Single_daily_readiness_Document_v2_usercollection_daily_readiness__document_id__get
    intent: Get one daily readiness score
    question: What was my readiness score on a specific day?
  phrasing_ops: 2
  slug: oura-ring-daily-readiness-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Daily Resilience Routes API from Oura — 2 operation(s) for daily resilience routes.
  name: Oura Daily Resilience Routes API
  phrasing_intents:
  - id: Multiple_daily_resilience_Documents_v2_usercollection_daily_resilience_get
    intent: List daily resilience scores
    question: How has my daily resilience changed over time?
  - id: Single_daily_resilience_Document_v2_usercollection_daily_resilience__document_id__get
    intent: Get one daily resilience score
    question: What was my resilience score on a specific day?
  phrasing_ops: 2
  slug: oura-ring-daily-resilience-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Daily Sleep Routes API from Oura — 2 operation(s) for daily sleep routes.
  name: Oura Daily Sleep Routes API
  phrasing_intents:
  - id: Multiple_daily_sleep_Documents_v2_usercollection_daily_sleep_get
    intent: List daily sleep records
    question: How do I get my sleep data for a date range?
  - id: Single_daily_sleep_Document_v2_usercollection_daily_sleep__document_id__get
    intent: Get one daily sleep record
    question: What did my sleep look like on a specific day?
  phrasing_ops: 2
  slug: oura-ring-daily-sleep-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Daily Spo2 Routes API from Oura — 2 operation(s) for daily spo2 routes.
  name: Oura Daily Spo2 Routes API
  phrasing_intents:
  - id: Multiple_daily_spo2_Documents_v2_usercollection_daily_spo2_get
    intent: List daily SpO2 readings
    question: What is my average SpO2 each day over a date range?
  - id: Single_daily_spo2_Document_v2_usercollection_daily_spo2__document_id__get
    intent: Get one daily SpO2 document
    question: What were my SpO2 readings for a single day?
  phrasing_ops: 2
  slug: oura-ring-daily-spo2-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Daily Stress Routes API from Oura — 2 operation(s) for daily stress routes.
  name: Oura Daily Stress Routes API
  phrasing_intents:
  - id: Multiple_daily_stress_Documents_v2_usercollection_daily_stress_get
    intent: List daily stress documents
    question: How has my daily stress level trended over the last month?
  - id: Single_daily_stress_Document_v2_usercollection_daily_stress__document_id__get
    intent: Get one daily stress document
    question: What does a single day's stress document contain?
  phrasing_ops: 2
  slug: oura-ring-daily-stress-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Enhanced Tag Routes API from Oura — 2 operation(s) for enhanced tag routes.
  name: Oura Enhanced Tag Routes API
  phrasing_intents:
  - id: Multiple_enhanced_tag_Documents_v2_usercollection_enhanced_tag_get
    intent: List enhanced tag documents
    question: Can I pull all enhanced tag documents for a date range?
  - id: Single_enhanced_tag_Document_v2_usercollection_enhanced_tag__document_id__get
    intent: Get one enhanced tag document
    question: Can I fetch a single enhanced tag document by id?
  phrasing_ops: 2
  slug: oura-ring-enhanced-tag-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Heart Rate Routes API from Oura — 1 operation(s) for heart rate routes.
  name: Oura Heart Rate Routes API
  phrasing_intents:
  - id: Multiple_heartrate_Documents_v2_usercollection_heartrate_get
    intent: Get heart rate data
    question: What was my heart rate over a given time range?
  phrasing_ops: 1
  slug: oura-ring-heart-rate-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Interbeat Interval Routes API from Oura — 1 operation(s) for interbeat interval routes.
  name: Oura Interbeat Interval Routes API
  phrasing_intents:
  - id: Multiple_interbeat_interval_Documents_v2_usercollection_interbeat_interval_get
    intent: Get interbeat interval data
    question: What is my interbeat interval data over a date range?
  phrasing_ops: 1
  slug: oura-ring-interbeat-interval-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Personal Info Routes API from Oura — 1 operation(s) for personal info routes.
  name: Oura Personal Info Routes API
  phrasing_intents:
  - id: Single_Personal_Info_Document_v2_usercollection_personal_info_get
    intent: Get my personal info document
    question: Where is my personal information stored in the Oura API?
  phrasing_ops: 1
  slug: oura-ring-personal-info-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Rest Mode Period Routes API from Oura — 2 operation(s) for rest mode period routes.
  name: Oura Rest Mode Period Routes API
  phrasing_intents:
  - id: Multiple_rest_mode_period_Documents_v2_usercollection_rest_mode_period_get
    intent: List rest mode periods
    question: What rest mode periods did I record?
  - id: Single_rest_mode_period_Document_v2_usercollection_rest_mode_period__document_id__get
    intent: Get a rest mode period
    question: What did one rest mode period record?
  phrasing_ops: 2
  slug: oura-ring-rest-mode-period-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Ring Battery Level Routes API from Oura — 1 operation(s) for ring battery level routes.
  name: Oura Ring Battery Level Routes API
  phrasing_intents:
  - id: Multiple_ring_battery_level_Documents_v2_usercollection_ring_battery_level_get
    intent: Get ring battery level history
    question: How do I see my ring's battery level over time?
  phrasing_ops: 1
  slug: oura-ring-ring-battery-level-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Ring Configuration Routes API from Oura — 2 operation(s) for ring configuration routes.
  name: Oura Ring Configuration Routes API
  phrasing_intents:
  - id: Multiple_ring_configuration_Documents_v2_usercollection_ring_configuration_get
    intent: List ring configuration documents
    question: What ring settings are stored for my account?
  - id: Single_ring_configuration_Document_v2_usercollection_ring_configuration__document_id__get
    intent: Get a ring configuration document
    question: How do I read one ring configuration document?
  phrasing_ops: 2
  slug: oura-ring-ring-configuration-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Sandbox Routes API from Oura — 35 operation(s) for sandbox routes.
  name: Oura Sandbox Routes API
  slug: oura-ring-sandbox-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Session Routes API from Oura — 2 operation(s) for session routes.
  name: Oura Session Routes API
  phrasing_intents:
  - id: Multiple_session_Documents_v2_usercollection_session_get
    intent: List sleep and activity sessions
    question: What sleep and activity sessions did I have last week?
  - id: Single_session_Document_v2_usercollection_session__document_id__get
    intent: Get one sleep or activity session
    question: Can I look up a single sleep session by its ID?
  phrasing_ops: 2
  slug: oura-ring-session-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Sleep Routes API from Oura — 2 operation(s) for sleep routes.
  name: Oura Sleep Routes API
  phrasing_intents:
  - id: Multiple_sleep_Documents_v2_usercollection_sleep_get
    intent: List sleep data
    question: How do I get my sleep data for a date range?
  - id: Single_sleep_Document_v2_usercollection_sleep__document_id__get
    intent: Get one sleep record
    question: Can I fetch a single night's sleep record by its ID?
  phrasing_ops: 2
  slug: oura-ring-sleep-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Sleep Time Routes API from Oura — 2 operation(s) for sleep time routes.
  name: Oura Sleep Time Routes API
  phrasing_intents:
  - id: Multiple_sleep_time_Documents_v2_usercollection_sleep_time_get
    intent: List sleep time records
    question: How much sleep did I get each night over a date range?
  - id: Single_sleep_time_Document_v2_usercollection_sleep_time__document_id__get
    intent: Get one sleep time record
    question: What sleep time data is stored for one record?
  phrasing_ops: 2
  slug: oura-ring-sleep-time-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Tag Routes API from Oura — 2 operation(s) for tag routes.
  name: Oura Tag Routes API
  phrasing_intents:
  - id: Multiple_tag_Documents_v2_usercollection_tag_get
    intent: List tag documents
    question: How do I get all the tag documents I've collected?
  - id: Single_tag_Document_v2_usercollection_tag__document_id__get
    intent: Get a tag document
    question: How do I read one tag document?
  phrasing_ops: 2
  slug: oura-ring-tag-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The VO2 Max Routes API from Oura — 2 operation(s) for vo2 max routes.
  name: Oura VO2 Max Routes API
  phrasing_intents:
  - id: Multiple_vO2_max_Documents_v2_usercollection_vO2_max_get
    intent: List VO2 max readings
    question: What is my VO2 max over the last week?
  - id: Single_vO2_max_Document_v2_usercollection_vO2_max__document_id__get
    intent: Get one VO2 max reading
    question: What was my VO2 max on a specific day?
  phrasing_ops: 2
  slug: oura-ring-vo2-max-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Webhook Subscription Routes API from Oura — 3 operation(s) for webhook subscription routes.
  name: Oura Webhook Subscription Routes API
  phrasing_intents:
  - id: list_webhook_subscriptions_v2_webhook_subscription_get
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my account?
  - id: create_webhook_subscription_v2_webhook_subscription_post
    intent: Subscribe a callback URL to events
    question: How do I start receiving webhook events for a data type?
  - id: get_webhook_subscription_v2_webhook_subscription__id__get
    intent: Get a webhook subscription
    question: What URL and event type does a given webhook subscription use?
  - id: update_webhook_subscription_v2_webhook_subscription__id__put
    intent: Update a webhook subscription
    question: How do I change the callback URL of an existing webhook subscription?
  - id: delete_webhook_subscription_v2_webhook_subscription__id__delete
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription from receiving events?
  - id: renew_webhook_subscription_v2_webhook_subscription_renew__id__put
    intent: Renew a webhook subscription
    question: How do I extend the validity of an expiring webhook subscription?
  phrasing_ops: 6
  slug: oura-ring-webhook-subscription-routes-api
- baseURL: https://api.ouraring.com/v2
  baseurl_source: declared
  description: The Workout Routes API from Oura — 2 operation(s) for workout routes.
  name: Oura Workout Routes API
  phrasing_intents:
  - id: Multiple_workout_Documents_v2_usercollection_workout_get
    intent: List workout documents
    question: What workouts have I logged in a date range?
  - id: Single_workout_Document_v2_usercollection_workout__document_id__get
    intent: Get one workout document
    question: How do I read a single workout I logged?
  phrasing_ops: 2
  slug: oura-ring-workout-routes-api
artifact_total: 107
collections:
- collection_type: postman
  name: Oura Daily Activity Routes API
  slug: postman-oura-ring-daily-activity-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Daily Cardiovascular Age Routes API
  slug: postman-oura-ring-daily-cardiovascular-age-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Daily Readiness Routes API
  slug: postman-oura-ring-daily-readiness-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Daily Resilience Routes API
  slug: postman-oura-ring-daily-resilience-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Daily Sleep Routes API
  slug: postman-oura-ring-daily-sleep-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Daily Spo2 Routes API
  slug: postman-oura-ring-daily-spo2-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Daily Stress Routes API
  slug: postman-oura-ring-daily-stress-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Enhanced Tag Routes API
  slug: postman-oura-ring-enhanced-tag-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Heart Rate Routes API
  slug: postman-oura-ring-heart-rate-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Interbeat Interval Routes API
  slug: postman-oura-ring-interbeat-interval-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Personal Info Routes API
  slug: postman-oura-ring-personal-info-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Rest Mode Period Routes API
  slug: postman-oura-ring-rest-mode-period-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Ring Battery Level Routes API
  slug: postman-oura-ring-ring-battery-level-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Ring Configuration Routes API
  slug: postman-oura-ring-ring-configuration-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Sandbox Routes API
  slug: postman-oura-ring-sandbox-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Session Routes API
  slug: postman-oura-ring-session-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Sleep Routes API
  slug: postman-oura-ring-sleep-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Sleep Time Routes API
  slug: postman-oura-ring-sleep-time-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Tag Routes API
  slug: postman-oura-ring-tag-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes VO2 Max Routes API
  slug: postman-oura-ring-vo2-max-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Webhook Subscription Routes API
  slug: postman-oura-ring-webhook-subscription-routes-api
- collection_type: postman
  name: Oura Daily Activity Routes Workout Routes API
  slug: postman-oura-ring-workout-routes-api
- collection_type: open
  name: Oura API
  slug: open-oura-api
- collection_type: open
  name: Oura Daily Activity Routes API
  slug: open-oura-ring-daily-activity-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Daily Cardiovascular Age Routes API
  slug: open-oura-ring-daily-cardiovascular-age-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Daily Readiness Routes API
  slug: open-oura-ring-daily-readiness-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Daily Resilience Routes API
  slug: open-oura-ring-daily-resilience-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Daily Sleep Routes API
  slug: open-oura-ring-daily-sleep-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Daily Spo2 Routes API
  slug: open-oura-ring-daily-spo2-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Daily Stress Routes API
  slug: open-oura-ring-daily-stress-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Enhanced Tag Routes API
  slug: open-oura-ring-enhanced-tag-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Heart Rate Routes API
  slug: open-oura-ring-heart-rate-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Interbeat Interval Routes API
  slug: open-oura-ring-interbeat-interval-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Personal Info Routes API
  slug: open-oura-ring-personal-info-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Rest Mode Period Routes API
  slug: open-oura-ring-rest-mode-period-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Ring Battery Level Routes API
  slug: open-oura-ring-ring-battery-level-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Ring Configuration Routes API
  slug: open-oura-ring-ring-configuration-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Sandbox Routes API
  slug: open-oura-ring-sandbox-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Session Routes API
  slug: open-oura-ring-session-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Sleep Routes API
  slug: open-oura-ring-sleep-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Sleep Time Routes API
  slug: open-oura-ring-sleep-time-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Tag Routes API
  slug: open-oura-ring-tag-routes-api
- collection_type: open
  name: Oura Daily Activity Routes VO2 Max Routes API
  slug: open-oura-ring-vo2-max-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Webhook Subscription Routes API
  slug: open-oura-ring-webhook-subscription-routes-api
- collection_type: open
  name: Oura Daily Activity Routes Workout Routes API
  slug: open-oura-ring-workout-routes-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.ouraring.com/
- group: other
  href: https://artifacts.apis.io/oura-ring/capabilities/oura-ring-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/oura-ring-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oura/overview
- group: agent
  href: https://artifacts.apis.io/oura-ring/agentic-access/oura-ring-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oura-ring-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oura-ring/security/oura-ring-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oura-ring-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oura-ring/security/oura-ring-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oura-ring-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oura-ring/security/oura-ring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oura-ring-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://ouraring.com
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.ouraring.com/v2/docs
- group: start
  title: ''
  type: Portal
  url: https://cloud.ouraring.com
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.ouraring.com/docs
- group: start
  title: ''
  type: Signup
  url: https://cloud.ouraring.com/oauth/applications
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.ouraring.com/personal-access-tokens
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.ouraring.com/v2/docs#tag/oauth2
- group: design
  title: ''
  type: Webhooks
  url: https://cloud.ouraring.com/v2/docs#operation/Webhook_Subscription_Route
- group: company
  title: ''
  type: Blog
  url: https://ouraring.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ouraring.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ouraring.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://ouraring.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ouraring.com
- group: other
  title: ''
  type: Research
  url: https://ouraring.com/research
- group: other
  title: ''
  type: Enterprise
  url: https://ouraring.com/teams
- group: other
  title: ''
  type: Enterprise
  url: https://ouraring.com/lp/oura-health
- group: other
  title: ''
  type: Product
  url: https://ouraring.com/product/rings/oura-ring-4
- group: other
  title: ''
  type: Product
  url: https://ouraring.com/product/rings/oura-ring-4-ceramic
- group: other
  title: ''
  type: Product
  url: https://ouraring.com/oura-experience/app
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oura/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ouraring
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ouraring/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ouraring
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/ouraring/
- group: commercial
  href: https://artifacts.apis.io/oura-ring/plans/oura-ring-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oura-ring-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oura-ring/rate-limits/oura-ring-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oura-ring-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oura-ring/finops/oura-ring-finops.yml
  title: ''
  type: FinOps
  url: finops/oura-ring-finops.yml
- group: commercial
  href: https://artifacts.apis.io/oura-ring/terms/oura-ring-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oura-ring-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oura-ring/compliance/oura-ring-compliance.yml
  title: ''
  type: Attestations
  url: compliance/oura-ring-compliance.yml
- group: other
  href: https://artifacts.apis.io/oura-ring/eligibility/oura-ring-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oura-ring-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oura-ring/ai-preferences/oura-ring-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oura-ring-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oura-ring/data-license/oura-ring-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oura-ring-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Oura is a health-technology company that makes the Oura Ring — a titanium smart ring packed with PPG, body-temperature, SpO2, and motion sensors — and the Oura App and Oura Cloud platform that turn raw biometrics into daily Sleep, Activity, Readiness, Stress, and Resilience scores. The Oura Developer Cloud exposes a v2 REST API and webhook subscriptions over OAuth 2.0 and Personal Access Tokens, letting third-party applications read 50+ health metrics, raw heart-rate and interbeat-interval time series, sleep stages, workouts, sessions, user-authored tags, and ring telemetry. A parallel /v2/sandbox/usercollection/* surface provides deterministic sample data for integration testing.
examples:
- key_count: 2
  name: Oura Daily Activity Example
  slug: oura-daily-activity-example
- key_count: 2
  name: Oura Daily Sleep Example
  slug: oura-daily-sleep-example
- key_count: 2
  name: Oura Webhook Subscription Create Example
  slug: oura-webhook-subscription-create-example
features:
- Oura Ring 4 — titanium smart ring with continuous biometric sensing (PPG, body temperature, accelerometer, SpO2)
- 50+ tracked health metrics across sleep, activity, readiness, stress, resilience, heart, and women's health
- Daily Sleep score with sleep stages, latency, efficiency, HRV, respiratory rate, and lowest resting heart rate
- Daily Activity score with movement, inactivity, training frequency, and equivalent walking distance
- Daily Readiness score combining HRV balance, sleep balance, recovery index, and body temperature deviation
- Daily Resilience score capturing long-term stress load and recovery capacity
- Daily Stress with high/recovered/relaxed/restored minute-level classification
- SpO2 nighttime monitoring with average and breathing-disturbance index
- Cardiovascular Age and VO2 Max estimation from continuous heart-rate data
- Cycle Insights and Period Prediction (women's health)
- Symptom Radar early-illness detection based on temperature and respiratory deviation
- Workouts (auto-detected and manual) and Sessions (meditation, breathwork, reset)
- Tags and Enhanced Tags (typed user annotations — ailment, lifestyle, nutrition, etc.)
- Rest Mode for recovery from illness or injury
- Sleep Time recommendation window personalized to the user
- REST API v2 with OAuth 2.0 (8 scopes) and Personal Access Tokens
- Webhook subscriptions for sleep, activity, readiness, tag, workout, session, daily_*, heartrate (create/update/delete)
- Sandbox endpoint family (/v2/sandbox/usercollection/*) returning deterministic sample data for testing
- 5,000 requests / 5 minutes per access token rate limit
- Oura Membership ($5.99/month or $69.99/year) unlocks full insights in the Oura App
- Apple Health, Google Health Connect, Strava, Natural Cycles, and other native integrations
- FSA/HSA eligibility on ring purchases in the US
- Oura for Teams and Oura Health (enterprise wellness)
- HIPAA-aligned data handling and SOC 2 controls
finops:
- has_sources: true
  method: generated
  name: Oura Finops
  primary_unit: user
  service_category: Health and Wellness
  slug: oura-ring-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oura-ring.png
json_schemas:
- name: Oura Daily Activity
  property_count: 16
  slug: oura-daily-activity
- name: Oura Daily Sleep
  property_count: 5
  slug: oura-daily-sleep
- name: Oura Webhook Subscription
  property_count: 6
  slug: oura-webhook-subscription
jsonld:
- class_count: 0
  name: Oura Ring Context
  property_count: 14
  slug: oura-ring-context
layout: provider
modified: '2026-05-25'
name: Oura
nav: Providers
network: true
overview: 'Oura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Daily Activity Routes API, Daily Cardiovascular Age Routes API, Daily Readiness Routes API, and 19 more. Tagged areas include Activity, Biometrics, Cardiovascular, Fitness, and Health.


  The Oura catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Oura''s developer surface includes developer portal, documentation, getting-started guide, signup flow, authentication, engineering blog, support, and 32 more developer resources.'
plans:
- name: Oura Plans Pricing
  plan_count: 6
  slug: oura-ring-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Oura Rate Limits
  slug: oura-ring-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oura — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: oura-ring-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Oura API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: oura-ring-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 12.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 13.6
    contract_quality: 55.6
    developer_ergonomics: 51.2
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 22
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oura-ring/oura-ring-2026-06-20T191228.png
security:
- kind: domain-security
  name: Oura Domain Security
  slug: oura-ring-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oura Vulnerability Disclosure
  slug: oura-ring-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Oura Trust Center
  slug: oura-ring-trust-center
  summary_line: SOC 2, HIPAA
slug: oura-ring
tags:
- Activity
- Biometrics
- Cardiovascular
- Fitness
- Health
- HRV
- Quantified Self
- Readiness
- Resilience
- Ring
- Sleep
- SP O2
- Stress
- Wearables
- Wellness
- Women's Health
- Heart Rate
- Smart Ring
website: https://www.ouraring.com/
---
