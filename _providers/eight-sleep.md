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
    error_semantics: derived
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
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Eight Sleep Agentic Access
  operation_count: 13
  slug: eight-sleep-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- baseURL: https://auth-api.8slp.net/v1
  baseurl_source: declared
  description: Alarm and routine reads and control (unofficial).
  name: Eight Sleep Alarms API
  slug: eight-sleep-alarms-api
- baseURL: https://auth-api.8slp.net/v1
  baseurl_source: declared
  description: OAuth2 password-grant token issuance (unofficial).
  name: Eight Sleep Authentication API
  slug: eight-sleep-authentication-api
- baseURL: https://auth-api.8slp.net/v1
  baseurl_source: declared
  description: Adjustable Base position control (unofficial).
  name: Eight Sleep Base API
  slug: eight-sleep-base-api
- baseURL: https://auth-api.8slp.net/v1
  baseurl_source: declared
  description: Pod device state and side assignment reads (unofficial).
  name: Eight Sleep Device API
  slug: eight-sleep-device-api
- baseURL: https://auth-api.8slp.net/v1
  baseurl_source: declared
  description: Heating level and away-mode control (unofficial).
  name: Eight Sleep Temperature API
  slug: eight-sleep-temperature-api
- baseURL: https://auth-api.8slp.net/v1
  baseurl_source: declared
  description: Per-night sleep and biometric trend reads (unofficial).
  name: Eight Sleep Trends API
  slug: eight-sleep-trends-api
- baseURL: https://auth-api.8slp.net/v1
  baseurl_source: declared
  description: Current and individual user profile reads (unofficial).
  name: Eight Sleep User API
  slug: eight-sleep-user-api
artifact_total: 36
collections:
- collection_type: open
  name: Eight Sleep Unofficial Community Alarms API
  slug: open-eight-sleep-alarms-api
- collection_type: open
  name: Eight Sleep Unofficial Community Alarms Authentication API
  slug: open-eight-sleep-authentication-api
- collection_type: open
  name: Eight Sleep Unofficial Community Alarms Base API
  slug: open-eight-sleep-base-api
- collection_type: open
  name: Eight Sleep Unofficial Community Alarms Device API
  slug: open-eight-sleep-device-api
- collection_type: open
  name: Eight Sleep Unofficial Community Alarms Temperature API
  slug: open-eight-sleep-temperature-api
- collection_type: open
  name: Eight Sleep Unofficial Community Alarms Trends API
  slug: open-eight-sleep-trends-api
- collection_type: open
  name: Eight Sleep Unofficial Community Alarms User API
  slug: open-eight-sleep-user-api
- collection_type: open
  name: Eight Sleep Unofficial Community API
  slug: open-eight-sleep
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://help.eightsleep.com/en_us/categories/getting-started-with-the-pod-ryCcMogLX
- group: design
  href: https://artifacts.apis.io/eight-sleep/rules/eight-sleep-rules.yml
  title: ''
  type: Spectral
  url: rules/eight-sleep-rules.yml
- group: design
  href: https://artifacts.apis.io/eight-sleep/json-ld/eight-sleep-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eight-sleep-context.jsonld
- group: design
  href: https://artifacts.apis.io/eight-sleep/vocabulary/eight-sleep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eight-sleep-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eight-sleep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eight-sleep/data-model/eight-sleep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eight-sleep-data-model.yml
- group: design
  href: https://artifacts.apis.io/eight-sleep/errors/eight-sleep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eight-sleep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eight-sleep/conformance/eight-sleep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eight-sleep-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eight-sleep/llms/eight-sleep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eight-sleep-llms.txt
- group: agent
  href: https://artifacts.apis.io/eight-sleep/well-known/eight-sleep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eight-sleep-well-known.yml
- group: other
  href: https://artifacts.apis.io/eight-sleep/hosts/eight-sleep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eight-sleep-hosts.yml
- group: build
  href: https://artifacts.apis.io/eight-sleep/integrations/eight-sleep-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eight-sleep-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eight-sleep/vendors/eight-sleep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eight-sleep-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eightsleep.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.eightsleep.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eightsleep.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.eightsleep.com/press/
- group: start
  title: ''
  type: Login
  url: https://www.eightsleep.com/login/
- group: agent
  href: https://artifacts.apis.io/eight-sleep/agentic-access/eight-sleep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eight-sleep-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eight-sleep/security/eight-sleep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eight-sleep-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eight-sleep/authentication/eight-sleep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eight-sleep-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.eightsleep.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/lukas-clarke/eight_sleep
- group: commercial
  href: https://artifacts.apis.io/eight-sleep/plans/eight-sleep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eight-sleep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eight-sleep/rate-limits/eight-sleep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eight-sleep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eight-sleep/finops/eight-sleep-finops.yml
  title: ''
  type: FinOps
  url: finops/eight-sleep-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://eightsleep.com/blog/
coverage:
  checked: '2026-12-08'
  detail: GraphQL endpoint https://app-api.8slp.net/graphql returns 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://app-api.8slp.net/graphql
  reason: auth-required
  state: gated
created: '2026-06-20'
description: Eight Sleep builds the Pod, a temperature-regulating smart mattress cover with Autopilot AI sleep optimization, sleep and biometric tracking, thermal alarms, and an adjustable Base. Eight Sleep does NOT publish an official public developer API. This catalog documents the UNOFFICIAL, community-reverse-engineered client API (auth-api.8slp.net, client-api.8slp.net, app-api.8slp.net) that powers the Eight Sleep mobile app and is used by open-source projects such as pyEight and the Home Assistant Eight Sleep integration. Endpoints can change without notice and are not supported by Eight Sleep.
finops:
- has_sources: true
  method: generated
  name: Eight Sleep Finops
  primary_unit: ''
  service_category: Internet of Things
  slug: eight-sleep-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eight-sleep.png
json_schemas:
- name: Alarm
  property_count: 7
  slug: eight-sleep-alarm
- name: AlarmsResponse
  property_count: 1
  slug: eight-sleep-alarms-response
- name: AwayModeUpdate
  property_count: 1
  slug: eight-sleep-away-mode-update
- name: BaseAngleUpdate
  property_count: 3
  slug: eight-sleep-base-angle-update
- name: BaseState
  property_count: 4
  slug: eight-sleep-base-state
- name: DeviceResponse
  property_count: 1
  slug: eight-sleep-device-response
- name: TemperatureState
  property_count: 3
  slug: eight-sleep-temperature-state
- name: TemperatureUpdate
  property_count: 2
  slug: eight-sleep-temperature-update
- name: TokenRequest
  property_count: 5
  slug: eight-sleep-token-request
- name: TokenResponse
  property_count: 5
  slug: eight-sleep-token-response
- name: TrendsResponse
  property_count: 1
  slug: eight-sleep-trends-response
- name: UserResponse
  property_count: 1
  slug: eight-sleep-user-response
jsonld:
- class_count: 12
  name: Eight Sleep Context
  property_count: 27
  slug: eight-sleep-context
layout: provider
modified: '2026-06-20'
name: Eight Sleep
nav: Providers
network: true
overview: 'Eight Sleep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Alarms API, Authentication API, Base API, and 4 more. Tagged areas include Sleep, IoT, Smart Home, Wearables, and Health.


  The Eight Sleep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eight Sleep''s developer surface includes getting-started guide, support, authentication, documentation, engineering blog, and 22 more developer resources.'
plans:
- name: Eight Sleep Plans Pricing
  plan_count: 3
  slug: eight-sleep-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: Eight Sleep Rate Limits
  slug: eight-sleep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Eight Sleep API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 2
  slug: eight-sleep-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.5
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eight-sleep/eight-sleep-2026-06-20T180520.png
security:
- kind: authentication
  name: Eight Sleep Authentication
  slug: eight-sleep-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eight Sleep Domain Security
  slug: eight-sleep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: eight-sleep-adjust-base
  slug: eight-sleep-adjust-base
  url: https://artifacts.apis.io/eight-sleep/skills/eight-sleep-adjust-base.md
slug: eight-sleep
tags:
- Sleep
- IoT
- Smart Home
- Wearables
- Health
- Unofficial
website: https://www.eightsleep.com
---
