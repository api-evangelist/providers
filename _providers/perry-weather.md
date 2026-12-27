---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://customer.api.perryweather.com
  baseurl_source: declared
  description: Perry Weather API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Perry Weather API
  slug: perry-weather-api
artifact_total: 9
asyncapis:
- description: ''
  name: Perry Weather Webhooks
  slug: perry-weather-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/perry-weather/rate-limits/perry-weather-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perry-weather-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/perry-weather/rules/perry-weather-rules.yml
  title: ''
  type: Spectral
  url: rules/perry-weather-rules.yml
- group: design
  href: https://artifacts.apis.io/perry-weather/json-ld/perry-weather-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perry-weather-context.jsonld
- group: design
  href: https://artifacts.apis.io/perry-weather/vocabulary/perry-weather-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perry-weather-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/perry-weather/asyncapi/perry-weather-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/perry-weather-webhooks.yml
- group: design
  href: https://artifacts.apis.io/perry-weather/data-model/perry-weather-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perry-weather-data-model.yml
- group: operate
  href: https://artifacts.apis.io/perry-weather/changelog/perry-weather-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/perry-weather-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.perryweather.com/
- group: auth
  href: https://artifacts.apis.io/perry-weather/authentication/perry-weather-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perry-weather-authentication.yml
- group: design
  href: https://artifacts.apis.io/perry-weather/conformance/perry-weather-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perry-weather-conformance.yml
- group: agent
  href: https://artifacts.apis.io/perry-weather/llms/perry-weather-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perry-weather-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://support.perryweather.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://perryweather.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://perryweather.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.perryweather.com/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://developers.perryweather.com/
- group: auth
  href: https://artifacts.apis.io/perry-weather/security/perry-weather-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/perry-weather-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/perry-weather/well-known/perry-weather-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perry-weather-well-known.yml
- group: other
  href: https://artifacts.apis.io/perry-weather/hosts/perry-weather-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perry-weather-hosts.yml
- group: other
  href: https://artifacts.apis.io/perry-weather/vendors/perry-weather-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perry-weather-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perry-weather/security/perry-weather-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perry-weather-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perryweather.com
coverage:
  checked: '2026-12-23'
  detail: API reference page returns HTML but the spec JSON download link is not publicly reachable.
  evidence:
  - status: 200
    url: https://developers.perryweather.com/apis/perry-weather-api-1/versions/3047a55b-c304-42f3-b6dc-7c3f59903b6e/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Perry Weather provides a comprehensive weather monitoring and alerting system for businesses and organizations. Their platform combines on‑site weather hardware with a connected software suite that delivers real‑time conditions, lightning detection, heat stress monitoring, and automated emergency communications. Users can access dashboards and mobile apps, request live meteorologist support, and integrate alerts into existing workflows, helping industries such as construction, education, manufacturing, and event management stay safe and compliant.
image: https://perryweather.com/wp-content/uploads/2025/03/OG-Image.png
json_schemas:
- name: GetV1HealthResponse
  property_count: 1
  slug: perry-weather-get-v1-health-response
jsonld:
- class_count: 1
  name: Perry Weather Context
  property_count: 1
  slug: perry-weather-context
layout: provider
modified: '2026-12-18'
name: Perry Weather
nav: Providers
network: true
overview: 'Perry Weather is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Monitoring, Alerting, and IoT.


  The Perry Weather catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Perry Weather''s developer surface includes changelog, authentication, support, pricing, engineering blog, API reference, documentation, and 15 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 4
  name: Perry Weather Rate Limits
  slug: perry-weather-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Perry Weather API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: perry-weather-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 34.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.98
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 33.2
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 27.3
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 1.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Perry Weather Authentication
  slug: perry-weather-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Perry Weather Domain Security
  slug: perry-weather-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Perry Weather Trust Center
  slug: perry-weather-trust-center
  summary_line: SOC 2
slug: perry-weather
tags:
- Company
- Weather
- Monitoring
- Alerting
- IoT
website: https://perryweather.com
---
