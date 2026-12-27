---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A first-party Model Context Protocol server running in-process inside the SparkyFitness API server, mounted at POST /mcp over a stateless streamable HTTP transport. 56 tools across food, exercise, che
  name: SparkyFitness MCP Server
  slug: sparkyfitness-mcp-server
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Admin API from SparkyFitness — 3 operation(s) for admin.
  name: SparkyFitness Admin API
  slug: sparkyfitness-admin-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The AI API from SparkyFitness — 1 operation(s) for ai.
  name: SparkyFitness AI API
  slug: sparkyfitness-ai-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: AI-powered chat assistance, reports, trends, and analytical insights.
  name: SparkyFitness AI & Insights API
  slug: sparkyfitness-ai-insights-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Allergen Preferences API from SparkyFitness — 2 operation(s) for allergen preferences.
  name: SparkyFitness Allergen Preferences API
  slug: sparkyfitness-allergen-preferences-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Authentication API from SparkyFitness — 4 operation(s) for authentication.
  name: SparkyFitness Authentication API
  slug: sparkyfitness-authentication-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Dashboard API from SparkyFitness — 3 operation(s) for dashboard.
  name: SparkyFitness Dashboard API
  slug: sparkyfitness-dashboard-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Dashboard Layouts API from SparkyFitness — 1 operation(s) for dashboard layouts.
  name: SparkyFitness Dashboard Layouts API
  slug: sparkyfitness-dashboard-layouts-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Exercise Entries API from SparkyFitness — 1 operation(s) for exercise entries.
  name: SparkyFitness Exercise Entries API
  slug: sparkyfitness-exercise-entries-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Exercise Stats API from SparkyFitness — 4 operation(s) for exercise stats.
  name: SparkyFitness Exercise Stats API
  slug: sparkyfitness-exercise-stats-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Exercise & Workouts API from SparkyFitness — 23 operation(s) for exercise & workouts.
  name: SparkyFitness Exercise & Workouts API
  slug: sparkyfitness-exercise-workouts-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: Third-party service connections (Garmin, Withings, OIDC, etc.).
  name: SparkyFitness External Integrations API
  slug: sparkyfitness-external-integrations-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: Exercise database, workout presets, plan templates, and activity logging.
  name: SparkyFitness Fitness & Workouts API
  slug: sparkyfitness-fitness-workouts-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: Personal goal setting, goal presets, and application preferences.
  name: SparkyFitness Goals & Personalization API
  slug: sparkyfitness-goals-personalization-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: User authentication, registration, profile management, MFA, and access control.
  name: SparkyFitness Identity & Security API
  slug: sparkyfitness-identity-security-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: Medication cabinet, schedules, GLP-1 injections, pen/vial inventory, titration, and modeled PK/site-rotation.
  name: SparkyFitness Medications & GLP-1 API
  slug: sparkyfitness-medications-glp-1-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: Food database, diary logging, meal planning, and nutritional preferences.
  name: SparkyFitness Nutrition & Meals API
  slug: sparkyfitness-nutrition-meals-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The SleepScience API from SparkyFitness — 7 operation(s) for sleepscience.
  name: SparkyFitness Sleep Science API
  slug: sparkyfitness-sleepscience-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Synced Data API from SparkyFitness — 2 operation(s) for synced data.
  name: SparkyFitness Synced Data API
  slug: sparkyfitness-synced-data-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: System configuration, administrative tasks, backups, reviews, and versioning.
  name: SparkyFitness System & Admin API
  slug: sparkyfitness-system-admin-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: The Utility API from SparkyFitness — 1 operation(s) for utility.
  name: SparkyFitness Utility API
  slug: sparkyfitness-utility-api
- baseURL: https://{host}/api
  baseurl_source: declared
  description: Health metrics tracking (weight, measurements, sleep, mood) and fasting.
  name: SparkyFitness Wellness & Metrics API
  slug: sparkyfitness-wellness-metrics-api
artifact_total: 33
common:
- group: operate
  href: https://artifacts.apis.io/sparkyfitness/rate-limits/sparkyfitness-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sparkyfitness-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/sparkyfitness/capabilities/sparkyfitness-capability-edges.yml
  title: SparkyFitness Business Capability Map
  type: CapabilityMap
  url: capabilities/sparkyfitness-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sparkyfitness/overlays/sparkyfitness-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sparkyfitness-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://codewithcj.github.io/SparkyFitness/
- group: docs
  title: ''
  type: Documentation
  url: https://codewithcj.github.io/SparkyFitness/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://codewithcj.github.io/SparkyFitness/developer/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://codewithcj.github.io/SparkyFitness/developer/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://codewithcj.github.io/SparkyFitness/install/docker-compose
- group: operate
  title: ''
  type: Support
  url: https://codewithcj.github.io/SparkyFitness/help-me
- group: operate
  title: ''
  type: HelpCenter
  url: https://discord.gg/vcnMT5cPEA
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CodeWithCJ
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/CodeWithCJ/SparkyFitness
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codewithcj.github.io/SparkyFitness/privacy_policy
- group: commercial
  title: ''
  type: License
  url: https://github.com/CodeWithCJ/SparkyFitness/blob/main/LICENSE
- group: operate
  title: ''
  type: FAQ
  url: https://codewithcj.github.io/SparkyFitness/faq
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/CodeWithCJ/SparkyFitness/releases
- group: operate
  href: https://artifacts.apis.io/sparkyfitness/changelog/sparkyfitness-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sparkyfitness-changelog.yml
- group: build
  href: https://artifacts.apis.io/sparkyfitness/packages/sparkyfitness-packages.yml
  title: ''
  type: Packages
  url: packages/sparkyfitness-packages.yml
- group: design
  href: https://artifacts.apis.io/sparkyfitness/conformance/sparkyfitness-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sparkyfitness-conformance.yml
- group: design
  href: https://artifacts.apis.io/sparkyfitness/lifecycle/sparkyfitness-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sparkyfitness-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/sparkyfitness/plans/sparkyfitness-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparkyfitness-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sparkyfitness/llms/sparkyfitness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparkyfitness-llms.txt
- group: agent
  href: https://artifacts.apis.io/sparkyfitness/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/sparkyfitness/security/sparkyfitness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkyfitness-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sparkyfitness/terms/sparkyfitness-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sparkyfitness-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sparkyfitness/privacy/sparkyfitness-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sparkyfitness-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/sparkyfitness/data-license/sparkyfitness-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sparkyfitness-data-license.yml
created: '2026-08-27'
description: 'SparkyFitness is a self-hosted, open-source health and fitness tracker for food, exercise, water, sleep, mood, body measurements and medications, built for families and designed around an AI assistant. It ships a full Express 5 + PostgreSQL REST API (423 operations across 328 paths, described by an OpenAPI 3.0 document the server generates and serves at /api/api-docs/json) and — unusually for a project this size — a first-party Model Context Protocol server running in-process at POST /mcp, exposing 56 tools for logging and reading a user''s own health data under PostgreSQL row-level security. It synchronises with Garmin, Fitbit, Withings, Strava, Polar, Oura, Hevy, Apple HealthKit and Google Health Connect, and looks food up against OpenFoodFacts, USDA, FatSecret and Nutritionix. Because it is self-hosted, there is no vendor API host, no pricing and no signup: you run the containers and the API is yours. Distributed under a source-available non-commercial licence.'
image: https://codewithcj.github.io/SparkyFitness/logo.png
layout: provider
mcp_servers:
- description: SparkyFitness ships a first-party Model Context Protocol server IN-PROCESS inside the main API server — there is no separate MCP service to run. It is a stateless StreamableHTTP transport mounted at P
  name: SparkyFitness MCP Server
  slug: sparkyfitness-mcp-server
modified: '2026-08-27'
name: SparkyFitness
nav: Providers
network: true
overview: 'SparkyFitness publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Admin API, AI API, AI & Insights API, and 19 more. Tagged areas include Company, Health, Fitness, Nutrition, and Self-Hosted.


  The SparkyFitness catalog on APIs.io includes 1 Spectral governance ruleset.


  SparkyFitness'' developer surface includes documentation, API reference, getting-started guide, support, FAQ, changelog, and 21 more developer resources.'
plans:
- name: SparkyFitness Plans Pricing
  plan_count: 0
  slug: sparkyfitness-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: SparkyFitness Rate Limits
  slug: sparkyfitness-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SparkyFitness API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 11
  slug: sparkyfitness-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 32.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.49
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 16.4
    developer_ergonomics: 55.2
    discoverability: 68.3
    operational_transparency: 38.1
  previous_composite: 35.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 21
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/sparkyfitness/sparkyfitness-2026-09-02T160339.png
security:
- kind: authentication
  name: SparkyFitness Authentication
  slug: sparkyfitness-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SparkyFitness Domain Security
  slug: sparkyfitness-domain-security
  summary_line: HSTS
- kind: vulnerability-disclosure
  name: SparkyFitness Vulnerability Disclosure
  slug: sparkyfitness-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: sparkyfitness-connect-mcp-agent
  slug: sparkyfitness-connect-mcp-agent
  url: https://artifacts.apis.io/sparkyfitness/skills/sparkyfitness-connect-mcp-agent.md
- name: sparkyfitness-daily-checkin
  slug: sparkyfitness-daily-checkin
  url: https://artifacts.apis.io/sparkyfitness/skills/sparkyfitness-daily-checkin.md
- name: sparkyfitness-ingest-wearable-workout
  slug: sparkyfitness-ingest-wearable-workout
  url: https://artifacts.apis.io/sparkyfitness/skills/sparkyfitness-ingest-wearable-workout.md
- name: sparkyfitness-log-daily-nutrition
  slug: sparkyfitness-log-daily-nutrition
  url: https://artifacts.apis.io/sparkyfitness/skills/sparkyfitness-log-daily-nutrition.md
slug: sparkyfitness
tags:
- Company
- Health
- Fitness
- Nutrition
- Self-Hosted
- Open Source
- Wearables
- MCP
- AI Assistant
- Quantified Self
website: https://codewithcj.github.io/SparkyFitness/
---
