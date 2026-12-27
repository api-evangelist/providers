---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: documented
    operation_distinctiveness: distinct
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Fitbit Agentic Access
  operation_count: 55
  slug: fitbit-agentic-access
  summary_line: 55 operations · 18 acting · 1 human-in-the-loop
api_count: 11
apis:
- baseURL: https://api.fitbit.com
  baseurl_source: spec
  description: Read and update the authorized Fitbit user's profile including display name, gender, birthday, height, weight, locale, timezone, and unit preferences (distance, weight, water, glucose, temperature).
  name: Fitbit User API
  phrasing_intents:
  - id: getDailyActivitySummary
    intent: Get a day's activity summary
    question: How many active zone minutes did I get on a given day?
  - id: logActivity
    intent: Log a workout or manual activity
    question: How do I add a workout I did outside the Fitbit app?
  - id: deleteActivityLog
    intent: Delete an activity log entry
    question: Can I remove a workout I logged by mistake?
  - id: getActivityLogList
    intent: List a user's activity log entries
    question: Which workouts have I logged this week?
  - id: getActivityGoals
    intent: Get a user's daily or weekly activity goals
    question: What are my current daily step and active zone minute goals?
  - id: getAzmTimeSeriesByDate
    intent: Get Active Zone Minutes for a date
    question: How many active zone minutes did I get on a specific day?
  - id: getActivityTimeSeriesByDateRange
    intent: Get steps over a date range
    question: How many steps did I take between two dates?
  - id: getWeightLogsByDate
    intent: Get weight logs for a day
    question: What weight did I log on a particular day?
  phrasing_ops: 48
  slug: fitbit-user-api
- baseURL: https://api.fitbit.com
  baseurl_source: spec
  description: The Foods API from Fitbit — 1 operation(s) for foods.
  name: Fitbit Foods API
  phrasing_intents:
  - id: searchFoods
    intent: Search the Fitbit foods database
    question: What foods match a name I type into Fitbit?
  phrasing_ops: 1
  slug: fitbit-foods-api
- baseURL: https://www.fitbit.com
  baseurl_source: spec
  description: The Oauth2 API from Fitbit — 4 operation(s) for oauth2.
  name: Fitbit Oauth2 API
  phrasing_intents:
  - id: authorize
    intent: Start the Fitbit OAuth 2.0 authorization flow
    question: How do I send a user to the Fitbit consent screen?
  - id: getAccessToken
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  - id: introspectToken
    intent: Check whether an access token is active
    question: Is a given access token still valid?
  - id: revokeToken
    intent: Revoke a user's authorization and tokens
    question: How do I revoke a user's Fitbit authorization?
  phrasing_ops: 4
  slug: fitbit-oauth2-api
artifact_total: 60
asyncapis:
- description: Fitbit's Subscription API streams sync notifications to a registered Subscriber endpoint each time a user has new data available for a subscribed collection. Five collections are subscribable per user
  name: Fitbit Subscriptions Webhooks
  slug: fitbit-subscriptions-asyncapi
collections:
- collection_type: postman
  name: Fitbit Activity Foods API
  slug: postman-fitbit-foods-api
- collection_type: postman
  name: Fitbit Activity Foods Oauth2 API
  slug: postman-fitbit-oauth2-api
- collection_type: postman
  name: Fitbit Activity Foods User API
  slug: postman-fitbit-user-api
- collection_type: open
  name: Fitbit Activity API
  slug: open-fitbit-activity-api
- collection_type: open
  name: Fitbit Authorization API
  slug: open-fitbit-authorization-api
- collection_type: open
  name: Fitbit Body API
  slug: open-fitbit-body-api
- collection_type: open
  name: Fitbit Devices API
  slug: open-fitbit-devices-api
- collection_type: open
  name: Fitbit ECG and Irregular Rhythm Notifications API
  slug: open-fitbit-ecg-irn-api
- collection_type: open
  name: Fitbit Activity Foods API
  slug: open-fitbit-foods-api
- collection_type: open
  name: Fitbit Friends API
  slug: open-fitbit-friends-api
- collection_type: open
  name: Fitbit Heart Rate API
  slug: open-fitbit-heart-rate-api
- collection_type: open
  name: Fitbit Nutrition API
  slug: open-fitbit-nutrition-api
- collection_type: open
  name: Fitbit Activity Foods Oauth2 API
  slug: open-fitbit-oauth2-api
- collection_type: open
  name: Fitbit Sleep API
  slug: open-fitbit-sleep-api
- collection_type: open
  name: Fitbit SpO2 / Breathing Rate / Temperature / HRV / VO2 Max API
  slug: open-fitbit-spo2-breathing-temperature-api
- collection_type: open
  name: Fitbit Subscriptions API
  slug: open-fitbit-subscriptions-api
- collection_type: open
  name: Fitbit Activity Foods User API
  slug: open-fitbit-user-api
common:
- group: other
  href: https://artifacts.apis.io/fitbit/capabilities/fitbit-capability-edges.yml
  title: Fitbit Business Capability Map
  type: CapabilityMap
  url: capabilities/fitbit-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/fitbit/rules/fitbit-rules.yml
  title: ''
  type: Spectral
  url: rules/fitbit-rules.yml
- group: design
  href: https://artifacts.apis.io/fitbit/rules/fitbit-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fitbit-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fitbit/rules/fitbit-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fitbit-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fitbit/vocabulary/fitbit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fitbit-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fitbit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fitbit/data-model/fitbit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fitbit-data-model.yml
- group: build
  href: https://artifacts.apis.io/fitbit/cli/fitbit-cli.yml
  title: ''
  type: CLI
  url: cli/fitbit-cli.yml
- group: operate
  href: https://artifacts.apis.io/fitbit/changelog/fitbit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fitbit-changelog.yml
- group: design
  href: https://artifacts.apis.io/fitbit/conventions/fitbit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fitbit-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://dev.fitbit.com/build/reference/web-api/
- group: design
  href: https://artifacts.apis.io/fitbit/lifecycle/fitbit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fitbit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fitbit/errors/fitbit-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fitbit-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fitbit/conformance/fitbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fitbit-conformance.yml
- group: other
  href: https://artifacts.apis.io/fitbit/hosts/fitbit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fitbit-hosts.yml
- group: build
  href: https://artifacts.apis.io/fitbit/integrations/fitbit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fitbit-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/fitbit/packages/fitbit-packages.yml
  title: ''
  type: Packages
  url: packages/fitbit-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://dev.fitbit.com/build/reference/
- group: company
  title: ''
  type: Website
  url: https://fitbit.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fitbit/overview
- group: agent
  href: https://artifacts.apis.io/fitbit/agentic-access/fitbit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fitbit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fitbit/security/fitbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitbit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fitbit/authentication/fitbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fitbit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fitbit/scopes/fitbit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fitbit-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://www.fitbit.com
- group: start
  title: Fitbit Developer Portal
  type: Portal
  url: https://dev.fitbit.com/
- group: docs
  title: Web API Reference
  type: Documentation
  url: https://dev.fitbit.com/build/reference/web-api/
- group: docs
  title: Device API Reference (Fitbit OS SDK)
  type: Documentation
  url: https://dev.fitbit.com/build/reference/device-api/
- group: start
  title: Getting Started with the Fitbit Web API
  type: GettingStarted
  url: https://dev.fitbit.com/getting-started/
- group: docs
  title: OAuth 2.0 Authorization
  type: Documentation
  url: https://dev.fitbit.com/build/reference/web-api/authorization/
- group: operate
  title: Troubleshooting Guide
  type: Support
  url: https://dev.fitbit.com/build/reference/web-api/troubleshooting-guide/
- group: design
  title: Error Handling
  type: ErrorCodes
  url: https://dev.fitbit.com/build/reference/web-api/troubleshooting-guide/error-handling/
- group: design
  title: HTTP Status Codes
  type: ErrorCodes
  url: https://dev.fitbit.com/build/reference/web-api/troubleshooting-guide/error-messages/
- group: docs
  title: Intraday Access
  type: Documentation
  url: https://dev.fitbit.com/build/reference/web-api/intraday/
- group: docs
  title: Subscriptions (Webhooks)
  type: Documentation
  url: https://dev.fitbit.com/build/reference/web-api/subscription/
- group: start
  title: Application Management
  type: Signup
  url: https://dev.fitbit.com/apps/
- group: build
  title: Fitbit GitHub Organization
  type: GitHubOrganization
  url: https://github.com/Fitbit
- group: build
  title: Fitbit SDK Toolchain
  type: SDKs
  url: https://github.com/Fitbit/fitbit-sdk-toolchain
- group: build
  title: create-fitbit-app
  type: SDKs
  url: https://github.com/Fitbit/create-fitbit-app
- group: build
  title: Fitbit Developer Bridge
  type: Tools
  url: https://github.com/Fitbit/developer-bridge
- group: build
  title: Fitbit SDK OAuth Sample
  type: CodeExamples
  url: https://github.com/Fitbit/sdk-oauth
- group: build
  title: Fitbit SDK Heart Rate Meter Sample
  type: CodeExamples
  url: https://github.com/Fitbit/sdk-hr-meter
- group: build
  title: Open Source Fitbit Apps
  type: CodeExamples
  url: https://github.com/Fitbit/ossapps
- group: build
  title: Golden Gate (BLE IP stack)
  type: Tools
  url: https://github.com/Fitbit/golden-gate
- group: build
  title: BitGatt (Android BLE state machine)
  type: Tools
  url: https://github.com/Fitbit/bitgatt
- group: commercial
  title: Fitbit Premium
  type: Plans
  url: https://www.fitbit.com/global/us/products/premium
- group: commercial
  title: Fitbit Devices at Google Store
  type: Pricing
  url: https://store.google.com/category/watches_trackers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fitbit
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fitbit
- group: operate
  title: Fitbit Help Center
  type: Support
  url: https://help.fitbit.com/
- group: operate
  title: Fitbit Community
  type: Forums
  url: https://community.fitbit.com/
- group: operate
  title: Fitbit Web API Development Forum
  type: Forums
  url: https://community.fitbit.com/t5/Web-API-Development/bd-p/dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fitbit.com/global/us/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fitbit.com/global/us/legal/privacy-policy
- group: commercial
  title: Fitbit Platform Terms of Service
  type: TermsOfService
  url: https://dev.fitbit.com/legal/platform-terms-of-service/
- group: docs
  title: Google Health API (Successor Platform)
  type: Documentation
  url: https://developers.google.com/health
- group: docs
  title: Google Health API Migration Guide
  type: Documentation
  url: https://developers.google.com/health/migration
- group: operate
  title: Google Health API Release Notes
  type: ChangeLog
  url: https://developers.google.com/health/release-notes
- group: company
  title: Introducing the Next Phase of the Fitbit Web API
  type: Blog
  url: https://community.fitbit.com/t5/Web-API-Development/Introducing-the-next-phase-of-the-Fitbit-Web-API/td-p/5821061
- group: company
  title: The Keyword — Fitbit Blog
  type: Blog
  url: https://blog.google/products/fitbit/
- group: commercial
  href: https://artifacts.apis.io/fitbit/plans/fitbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fitbit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fitbit/rate-limits/fitbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fitbit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fitbit/finops/fitbit-finops.yml
  title: ''
  type: FinOps
  url: finops/fitbit-finops.yml
- group: commercial
  href: https://artifacts.apis.io/fitbit/terms/fitbit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fitbit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fitbit/privacy/fitbit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fitbit-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/fitbit/deprecation/fitbit-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/fitbit-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/fitbit/eligibility/fitbit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fitbit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fitbit/ai-preferences/fitbit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fitbit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fitbit/data-license/fitbit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fitbit-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Fitbit is a wearable health and fitness platform — devices (trackers, smartwatches, smart scales) plus a companion mobile app and cloud data services. Founded in 2007 and acquired by Google in January 2021, Fitbit is now operated as part of Google's hardware portfolio alongside the Pixel Watch. The Fitbit Web API exposes user activity, exercise, heart rate (including intraday and HRV), sleep with stage breakdowns, body and weight, nutrition and water, devices, friends and leaderboards, and advanced sensor metrics — SpO2, breathing rate, skin and core temperature, ECG, Irregular Rhythm Notifications, and Cardio Fitness Score (VO2 Max). Authentication is OAuth 2.0 Authorization Code Grant with PKCE; default quota is 150 requests per hour per authorized user per app. A webhook subscription system streams sync notifications for the activities, body, foods, sleep, and userRevokedAccess collections. The Fitbit OS SDK lets developers ship apps and clock faces directly to Versa, Sense,
  and other Fitbit devices using JavaScript/CSS/SVG. The legacy Fitbit Web API is scheduled for deprecation in September 2026; new and migrated integrations should target the successor Google Health API at developers.google.com/health, which uses Google OAuth 2.0 and Google's modern infrastructure.
features:
- Wearable-native API surface covering activity, exercise, heart rate, sleep, body, nutrition, devices, and social
- Advanced sensor data — SpO2, breathing rate, skin and core temperature, heart rate variability (RMSSD), VO2 Max
- Electrocardiogram (ECG) readings and Irregular Rhythm Notifications (IRN) on supported devices
- Active Zone Minutes (AZM) as Fitbit's modern engagement metric
- Time-series endpoints with day, week, month, quarter, half-year, and year periods
- Intraday endpoints (1-second / 1-minute / 5-minute / 15-minute resolution) on case-by-case approval
- Webhook subscriptions for activities, body, foods, sleep, and userRevokedAccess — eliminates polling
- OAuth 2.0 Authorization Code Grant with PKCE, plus Implicit Grant and Client Credentials (Commerce only)
- Fine-grained scopes — activity, heartrate, location, nutrition, profile, settings, sleep, social, weight, oxygen_saturation, respiratory_rate, temperature, electrocardiogram, irregular_rhythm_notifications, cardio_fitness
- Three application types — Personal (developer's own data), Client (mobile/single-page), Server (multi-user backend)
- Default 150 requests-per-hour-per-user quota; 429 + Retry-After on overage
- Fitbit OS SDK (JavaScript/CSS/SVG) for on-device apps and clock faces on Versa/Sense/Inspire/Charge devices
- Fitbit SDK toolchain (TypeScript) and create-fitbit-app scaffolder published on GitHub
- Fitbit Premium consumer tier ($9.99/month, $79.99/year) adds Daily Readiness, advanced sleep, mindfulness, workouts
- Cross-platform mobile apps (iOS, Android) and Fitbit web dashboard
- Acquired by Google in January 2021; now part of Google's hardware portfolio alongside Pixel Watch
- Successor platform — Google Health API — launched on Google's modern infrastructure with Google OAuth 2.0
- Legacy Fitbit Web API scheduled for turndown in September 2026; migration guides published on developers.google.com/health
finops:
- has_sources: true
  method: generated
  name: Fitbit Finops
  primary_unit: subscription
  service_category: Health and Wearables
  slug: fitbit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fitbit.png
json_schemas:
- name: ActivityDailySummary
  property_count: 3
  slug: fitbit-activity-daily-summary
- name: ActivityLog
  property_count: 13
  slug: fitbit-activity-log
- name: Fitbit Activity Daily Summary
  property_count: 3
  slug: fitbit-activity-summary
- name: Device
  property_count: 8
  slug: fitbit-device
- name: EcgReading
  property_count: 11
  slug: fitbit-ecg-reading
- name: HeartRateTimeSeries
  property_count: 1
  slug: fitbit-heart-rate-time-series
- name: Fitbit Sleep Log
  property_count: 2
  slug: fitbit-sleep-log
jsonld:
- class_count: 0
  name: Fitbit Context
  property_count: 10
  slug: fitbit-context
layout: provider
modified: '2026-09-16'
name: Fitbit
nav: Providers
network: true
overview: 'Fitbit publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: User API, Foods API, and Oauth2 API. Tagged areas include Wearables, Health, Fitness, Activity Tracking, and Heart Rate.


  The Fitbit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Fitbit''s developer surface includes CLI, changelog, API reference, authentication, developer portal, documentation, getting-started guide, and 62 more developer resources.'
plans:
- name: Fitbit Plans Pricing
  plan_count: 6
  slug: fitbit-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Fitbit Rate Limits
  slug: fitbit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Fitbit — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: fitbit-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fitbit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fitbit-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Fitbit API Rules
  rule_count: 53
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 8
  slug: fitbit-rules
scopes:
- name: Fitbit Scopes
  scope_count: 15
  slug: fitbit-scopes
  summary_line: 15 scopes · authorizationCode
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.07
  coverage:
    artifact_dirs: 48
    catalog_earned: 71.8
    catalog_earned_first_party: 8.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 75.0
    discoverability: 62.5
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fitbit/fitbit-2026-06-20T181253.png
security:
- kind: authentication
  name: Fitbit Authentication
  slug: fitbit-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Fitbit Domain Security
  slug: fitbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: fitbit-daily-activity-review
  slug: fitbit-daily-activity-review
  url: https://artifacts.apis.io/fitbit/skills/fitbit-daily-activity-review.md
- name: fitbit-sleep-and-heart
  slug: fitbit-sleep-and-heart
  url: https://artifacts.apis.io/fitbit/skills/fitbit-sleep-and-heart.md
- name: fitbit-subscriptions
  slug: fitbit-subscriptions
  url: https://artifacts.apis.io/fitbit/skills/fitbit-subscriptions.md
slug: fitbit
tags:
- Wearables
- Health
- Fitness
- Activity Tracking
- Heart Rate
- Sleep
- Google
- IoT
- Wellness
website: https://fitbit.com
---
