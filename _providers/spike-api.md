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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Spike Agentic Access
  operation_count: 39
  slug: spike-api-agentic-access
  summary_line: 39 operations · 16 acting
api_count: 1
apis:
- description: Outbound webhook event delivery. After data updates, Spike POSTs a JSON array of events - record_change, provider_integration_created, and provider_integration_deleted - to a webhook URL configured in
  name: Spike Webhooks API
  slug: spike-api-webhooks-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Authenticate end users and mint JWT access tokens.
  name: Spike Auth API
  slug: spike-api-auth-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Upload and query structured lab report biomarkers.
  name: Spike Lab Reports API
  slug: spike-api-lab-reports-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Analyze and manage nutrition records.
  name: Spike Nutrition AI API
  slug: spike-api-nutrition-ai-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Connect and disconnect a user's health data providers.
  name: Spike Provider Integrations API
  slug: spike-api-provider-integrations-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Query normalized provider health data records.
  name: Spike Provider Records API
  slug: spike-api-provider-records-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Ingest on-device health data pushed from the mobile SDKs.
  name: Spike SDK Push API
  slug: spike-api-sdk-push-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Query normalized sleep sessions and stages.
  name: Spike Sleep API
  slug: spike-api-sleep-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Query aggregated statistics for metrics over time.
  name: Spike Statistics API
  slug: spike-api-statistics-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Query high-resolution metric time series.
  name: Spike Time Series API
  slug: spike-api-time-series-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Current user, user properties, and application info.
  name: Spike Users API
  slug: spike-api-users-api
- baseURL: https://app-api.spikeapi.com/v3
  baseurl_source: declared
  description: Query normalized workouts and physical activities.
  name: Spike Workouts API
  slug: spike-api-workouts-api
artifact_total: 31
collections:
- collection_type: open
  name: Spike Application User Auth API
  slug: open-spike-api-auth-api
- collection_type: open
  name: Spike Application User Auth Lab Reports API
  slug: open-spike-api-lab-reports-api
- collection_type: open
  name: Spike Application User Auth Nutrition AI API
  slug: open-spike-api-nutrition-ai-api
- collection_type: open
  name: Spike Application User Auth Provider Integrations API
  slug: open-spike-api-provider-integrations-api
- collection_type: open
  name: Spike Application User Auth Provider Records API
  slug: open-spike-api-provider-records-api
- collection_type: open
  name: Spike Application User Auth SDK Push API
  slug: open-spike-api-sdk-push-api
- collection_type: open
  name: Spike Application User Auth Sleep API
  slug: open-spike-api-sleep-api
- collection_type: open
  name: Spike Application User Auth Statistics API
  slug: open-spike-api-statistics-api
- collection_type: open
  name: Spike Application User Auth Time Series API
  slug: open-spike-api-time-series-api
- collection_type: open
  name: Spike Application User Auth Users API
  slug: open-spike-api-users-api
- collection_type: open
  name: Spike Application User Auth Workouts API
  slug: open-spike-api-workouts-api
- collection_type: open
  name: Spike Application User API
  slug: open-spike-api
common:
- group: agent
  href: https://artifacts.apis.io/spike-api/agentic-access/spike-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spike-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spike-api/security/spike-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spike-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spike-api/authentication/spike-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spike-api-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spike-API
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spike-api
- group: company
  title: ''
  type: Website
  url: https://www.spikeapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spikeapi.com
- group: commercial
  href: https://artifacts.apis.io/spike-api/plans/spike-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spike-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spike-api/rate-limits/spike-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spike-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spike-api/finops/spike-api-finops.yml
  title: ''
  type: FinOps
  url: finops/spike-api-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.spikeapi.com/blog
created: '2026-07-03'
description: Spike (Spike Technologies) provides a unified health and wearables data API that connects an application to 500+ wearables, IoT devices, CGMs, EMRs, labs, and nutrition sources through a single integration - aggregating Apple Health, Garmin, Fitbit, Oura, Whoop, Dexcom, Withings, Polar, Suunto, Strava, and more. Developers authenticate end users with HMAC signatures, connect providers via hosted OAuth-style integration flows, then query normalized health data - sleep, workouts, time series metrics (heart rate, HRV, glucose, weight, SpO2, steps), daily and interval statistics, nutrition, and lab reports - over a REST API at https://app-api.spikeapi.com/v3, with outbound webhooks pushing record-change events. Spike also ships mobile SDKs (iOS, Android, Flutter, React Native), a Nutrition AI scanner, and an MCP layer for AI-ready health data.
finops:
- has_sources: true
  method: generated
  name: Spike Finops
  primary_unit: ''
  service_category: Health Data and Wearables API
  slug: spike-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spike-api.png
layout: provider
modified: '2026-07-03'
name: Spike
nav: Providers
network: true
overview: 'Spike publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Auth API, Lab Reports API, Nutrition AI API, and 9 more. Tagged areas include Health Data, Wearables, Fitness, Digital Health, and Data Aggregation.


  The Spike catalog on APIs.io includes 1 Spectral governance ruleset.


  Spike''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Spike Plans Pricing
  plan_count: 4
  slug: spike-api-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Spike Rate Limits
  slug: spike-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Spike API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 5
  slug: spike-api-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.9
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spike-api/spike-api-2026-09-02T160432.png
security:
- kind: authentication
  name: Spike Authentication
  slug: spike-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spike Domain Security
  slug: spike-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spike-api
tags:
- Health Data
- Wearables
- Fitness
- Digital Health
- Data Aggregation
- HIPAA
website: https://www.spikeapi.com
---
