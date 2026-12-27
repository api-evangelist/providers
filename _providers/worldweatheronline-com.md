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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: WorldWeatherOnline provides weather data APIs (current, forecast, historical, marine, ski, etc.)
  name: Weather API
  slug: weather-api
- baseURL: https://api.worldweatheronline.com
  baseurl_source: declared
  description: 'worldweatheronline-com API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-10-31); not the provider''s own document.'
  name: worldweatheronline-com API
  slug: worldweatheronline-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/worldweatheronline-com/capabilities/worldweatheronline-com-capability-edges.yml
  title: worldweatheronline-com Business Capability Map
  type: CapabilityMap
  url: capabilities/worldweatheronline-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/worldweatheronline-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/worldweatheronline-com/rate-limits/worldweatheronline-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worldweatheronline-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worldweatheronline-com/plans/worldweatheronline-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worldweatheronline-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/worldweatheronline-com/rules/worldweatheronline-com-rules.yml
  title: ''
  type: Spectral
  url: rules/worldweatheronline-com-rules.yml
- group: design
  href: https://artifacts.apis.io/worldweatheronline-com/json-ld/worldweatheronline-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worldweatheronline-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/worldweatheronline-com/vocabulary/worldweatheronline-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worldweatheronline-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/worldweatheronline-com/data-model/worldweatheronline-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldweatheronline-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/worldweatheronline-com/authentication/worldweatheronline-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldweatheronline-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/worldweatheronline-com/conformance/worldweatheronline-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldweatheronline-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/worldweatheronline-com/hosts/worldweatheronline-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worldweatheronline-com-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.worldweatheronline.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WorldWeatherOnline
- group: auth
  href: https://artifacts.apis.io/worldweatheronline-com/security/worldweatheronline-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldweatheronline-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worldweatheronline.com/
coverage:
  checked: '2026-10-31'
  detail: API documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.worldweatheronline.com/weather-api/api/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: 'worldweatheronline-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetAstronomyAshxResponse
  property_count: 16
  slug: worldweatheronline-com-get-astronomy-ashx-response
- name: GetPremiumV1PastMarineAshxResponse
  property_count: 19
  slug: worldweatheronline-com-get-premium-v1-past-marine-ashx-response
- name: GetPremiumV1PastWeatherAshxResponse
  property_count: 32
  slug: worldweatheronline-com-get-premium-v1-past-weather-ashx-response
- name: GetPremiumV1SkiAshxResponse
  property_count: 34
  slug: worldweatheronline-com-get-premium-v1-ski-ashx-response
jsonld:
- class_count: 4
  name: Worldweatheronline Com Context
  property_count: 97
  slug: worldweatheronline-com-context
layout: provider
modified: '2026-10-31'
name: worldweatheronline-com
nav: Providers
network: true
overview: 'worldweatheronline-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The worldweatheronline-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  worldweatheronline-com''s developer surface includes authentication, documentation, and 13 more developer resources.'
plans:
- name: worldweatheronline-com Plans Pricing
  plan_count: 3
  slug: worldweatheronline-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: worldweatheronline-com Rate Limits
  slug: worldweatheronline-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: worldweatheronline-com API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: worldweatheronline-com-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 25.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 30
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 17.9
    discoverability: 44.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: worldweatheronline-com Authentication
  slug: worldweatheronline-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: worldweatheronline-com Domain Security
  slug: worldweatheronline-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: worldweatheronline-com
tags:
- Company
website: https://worldweatheronline.com/
---
