---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ambee Inc. Agentic Access
  operation_count: 19
  slug: ambee-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Air Quality API from Ambee — 5 operation(s) for air quality.
  name: Ambee Air Quality API
  slug: ambee-air-quality-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Fire API from Ambee — 2 operation(s) for fire.
  name: Ambee Fire API
  slug: ambee-fire-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The NDVI API from Ambee — 2 operation(s) for ndvi.
  name: Ambee NDVI API
  slug: ambee-ndvi-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Pollen API from Ambee — 5 operation(s) for pollen.
  name: Ambee Pollen API
  slug: ambee-pollen-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Soil API from Ambee — 2 operation(s) for soil.
  name: Ambee Soil API
  slug: ambee-soil-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Weather API from Ambee — 3 operation(s) for weather.
  name: Ambee Weather API
  slug: ambee-weather-api
artifact_total: 27
collections:
- collection_type: open
  name: Ambee Air Quality API
  slug: open-ambee-air-quality-api
- collection_type: open
  name: Ambee Air Quality Fire API
  slug: open-ambee-fire-api
- collection_type: open
  name: Ambee Air Quality NDVI API
  slug: open-ambee-ndvi-api
- collection_type: open
  name: Ambee Air Quality Pollen API
  slug: open-ambee-pollen-api
- collection_type: open
  name: Ambee Air Quality Soil API
  slug: open-ambee-soil-api
- collection_type: open
  name: Ambee Air Quality Weather API
  slug: open-ambee-weather-api
- collection_type: open
  name: Ambee API
  slug: open-ambee
common:
- group: design
  href: https://artifacts.apis.io/ambee/rules/ambee-rules.yml
  title: ''
  type: Spectral
  url: rules/ambee-rules.yml
- group: design
  href: https://artifacts.apis.io/ambee/json-ld/ambee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ambee-context.jsonld
- group: design
  href: https://artifacts.apis.io/ambee/vocabulary/ambee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ambee-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ambee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ambee/data-model/ambee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ambee-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ambee/changelog/ambee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ambee-changelog.yml
- group: design
  href: https://artifacts.apis.io/ambee/errors/ambee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ambee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ambee/conformance/ambee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ambee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ambee/llms/ambee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ambee-llms.txt
- group: other
  href: https://artifacts.apis.io/ambee/hosts/ambee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ambee-hosts.yml
- group: build
  href: https://artifacts.apis.io/ambee/integrations/ambee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ambee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ambee/vendors/ambee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ambee-vendors.yml
- group: build
  href: https://artifacts.apis.io/ambee/packages/ambee-packages.yml
  title: ''
  type: SDKs
  url: packages/ambee-packages.yml
- group: build
  href: https://artifacts.apis.io/ambee/packages/ambee-packages.yml
  title: ''
  type: Packages
  url: packages/ambee-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.getambee.com/tags/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getambee.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.getambee.com/portal/en/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getambee.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getambee.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ambeedata.com/webhooks/setup-alert
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ambeedata.com
- group: agent
  href: https://artifacts.apis.io/ambee/agentic-access/ambee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ambee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ambee/security/ambee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ambee/authentication/ambee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ambee-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.getambee.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ambeedata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getambee
- group: company
  title: ''
  type: Website
  url: https://www.getambee.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ambeedata.com
- group: commercial
  href: https://artifacts.apis.io/ambee/plans/ambee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ambee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ambee/rate-limits/ambee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ambee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ambee/finops/ambee-finops.yml
  title: ''
  type: FinOps
  url: finops/ambee-finops.yml
coverage:
  checked: '2026-12-07'
  detail: OpenAPI spec endpoints return 401 Unauthorized, requiring API keys.
  evidence:
  - status: 401
    url: https://api.ambeexisting.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-21'
description: Ambee Inc. provides hyperlocal environmental intelligence data through a unified REST API. Leveraging satellite, sensor, and ground‑station sources, it offers air quality, pollen, weather, wildfire, soil, and NDVI/vegetation information worldwide via simple latitude/longitude, postal‑code, or place lookups. The platform helps businesses turn climate complexity into measurable ROI, supporting use cases across pharma, advertising, automotive, finance, and more.
finops:
- has_sources: true
  method: generated
  name: Ambee Inc. Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: ambee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ambee.png
json_schemas:
- name: AirQualityResponse
  property_count: 2
  slug: ambee-air-quality-response
- name: FireResponse
  property_count: 2
  slug: ambee-fire-response
- name: NdviResponse
  property_count: 4
  slug: ambee-ndvi-response
- name: PollenResponse
  property_count: 4
  slug: ambee-pollen-response
- name: SoilResponse
  property_count: 4
  slug: ambee-soil-response
- name: WeatherResponse
  property_count: 4
  slug: ambee-weather-response
jsonld:
- class_count: 15
  name: Ambee Context
  property_count: 48
  slug: ambee-context
layout: provider
modified: '2026-06-21'
name: Ambee Inc.
nav: Providers
network: true
overview: 'Ambee Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ambee Air Quality API, Ambee Fire API, Ambee NDVI API, and 3 more. Tagged areas include Environmental Intelligence, Air Quality, Weather, Pollen, and Geospatial.


  The Ambee Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ambee Inc.''s developer surface includes changelog, support, pricing, getting-started guide, authentication, engineering blog, documentation, and 25 more developer resources.'
plans:
- name: Ambee Inc. Plans Pricing
  plan_count: 2
  slug: ambee-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Ambee Inc. Rate Limits
  slug: ambee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Ambee Inc. API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: ambee-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 49.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.89
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 70.2
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ambee/ambee-2026-07-25T200014.png
security:
- kind: authentication
  name: Ambee Inc. Authentication
  slug: ambee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ambee Inc. Domain Security
  slug: ambee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ambee
tags:
- Environmental Intelligence
- Air Quality
- Weather
- Pollen
- Geospatial
website: https://www.getambee.com
---
