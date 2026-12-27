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
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Terra Agentic Access
  operation_count: 16
  slug: terra-api-agentic-access
  summary_line: 16 operations · 4 acting
api_count: 1
apis:
- description: Terra's primary data-delivery mechanism. Rather than a polling or WebSocket transport, Terra streams normalized health data and lifecycle events - auth, deauth, connection errors, and activity/body/da
  name: Terra Webhooks
  slug: terra-api-webhooks
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Workout and exercise sessions.
  name: Terra Activity API
  slug: terra-api-activity-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Connected-user athlete profile and demographics.
  name: Terra Athlete API
  slug: terra-api-athlete-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Connect and disconnect end-user wearable and health accounts.
  name: Terra Authentication API
  slug: terra-api-authentication-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Body and biometric measurements.
  name: Terra Body API
  slug: terra-api-body-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Day-level aggregated summaries.
  name: Terra Daily API
  slug: terra-api-daily-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Catalog of supported wearables, trackers, and health apps.
  name: Terra Integrations API
  slug: terra-api-integrations-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Menstrual cycle and reproductive health data.
  name: Terra Menstruation API
  slug: terra-api-menstruation-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Logged nutrition and dietary intake.
  name: Terra Nutrition API
  slug: terra-api-nutrition-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Sleep sessions and stages.
  name: Terra Sleep API
  slug: terra-api-sleep-api
- baseURL: https://api.tryterra.co/v2
  baseurl_source: declared
  description: Look up and manage connected users and subscriptions.
  name: Terra Users API
  slug: terra-api-users-api
artifact_total: 29
collections:
- collection_type: open
  name: Terra Activity API
  slug: open-terra-api-activity-api
- collection_type: open
  name: Terra Activity Athlete API
  slug: open-terra-api-athlete-api
- collection_type: open
  name: Terra Activity Authentication API
  slug: open-terra-api-authentication-api
- collection_type: open
  name: Terra Activity Body API
  slug: open-terra-api-body-api
- collection_type: open
  name: Terra Activity Daily API
  slug: open-terra-api-daily-api
- collection_type: open
  name: Terra Activity Integrations API
  slug: open-terra-api-integrations-api
- collection_type: open
  name: Terra Activity Menstruation API
  slug: open-terra-api-menstruation-api
- collection_type: open
  name: Terra Activity Nutrition API
  slug: open-terra-api-nutrition-api
- collection_type: open
  name: Terra Activity Sleep API
  slug: open-terra-api-sleep-api
- collection_type: open
  name: Terra Activity Users API
  slug: open-terra-api-users-api
- collection_type: open
  name: Terra API
  slug: open-terra-api
common:
- group: agent
  href: https://artifacts.apis.io/terra-api/agentic-access/terra-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terra-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/terra-api/security/terra-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terra-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/terra-api/authentication/terra-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terra-api-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tryterra
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/terraapi
- group: company
  title: ''
  type: Website
  url: https://tryterra.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tryterra.co
- group: commercial
  href: https://artifacts.apis.io/terra-api/plans/terra-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terra-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/terra-api/rate-limits/terra-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terra-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/terra-api/finops/terra-api-finops.yml
  title: ''
  type: FinOps
  url: finops/terra-api-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tryterra.co/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tryterra/agent-skills
created: '2026-07-03'
description: Terra is a unified wearables and health-data API that aggregates data from 500+ wearables, fitness trackers, and health apps - Garmin, Fitbit, Oura, Apple Health, Whoop, Strava, Google Fit, Polar, Withings, and many more - behind a single normalized REST interface. Developers connect end users through the Terra Widget or a custom authentication flow, then receive normalized Activity, Body, Daily, Sleep, Nutrition, Menstruation, and Athlete data. Terra's primary delivery model is asynchronous - requested and newly available health data is streamed to a developer-configured webhook destination rather than returned inline, with REST read endpoints available for on-demand historical pulls.
finops:
- has_sources: true
  method: generated
  name: Terra Finops
  primary_unit: ''
  service_category: Health and Wearable Data
  slug: terra-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terra-api.png
layout: provider
modified: '2026-07-03'
name: Terra
nav: Providers
network: true
overview: 'Terra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activity API, Athlete API, Authentication API, and 8 more. Tagged areas include Wearables, Health Data, Fitness, Aggregator, and Webhook.


  The Terra catalog on APIs.io includes 1 Spectral governance ruleset.


  Terra''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Terra Plans Pricing
  plan_count: 4
  slug: terra-api-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Terra Rate Limits
  slug: terra-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Terra API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: terra-api-rules
score:
  band: thin
  composite: 31.2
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
    base: 32.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.18
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
screenshot: https://apis.io/screenshots/terra-api/terra-api-2026-09-02T163144.png
security:
- kind: authentication
  name: Terra Authentication
  slug: terra-api-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Terra Domain Security
  slug: terra-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terra-api
tags:
- Wearables
- Health Data
- Fitness
- Aggregator
- Webhook
- Digital Health
website: https://tryterra.co
---
