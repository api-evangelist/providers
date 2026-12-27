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
    error_semantics: documented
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
    pagination_ratio: partial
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
  score: 23.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://openapi.willog.io
  baseurl_source: declared
  description: 'Willog Box shipment API: create box shipments, retrieve shipment information, mark arrival and set manual arrival times, served under /ext/* at https://openapi.willog.io (the base named in the Willog '
  name: Willog box API
  slug: box-api
- baseURL: https://openapi.willog.io
  baseurl_source: declared
  description: 'Willog Device and Measurement API: retrieve registered device serials, recently registered devices across customer companies, and per-device location and measurement data, served under /ext/* at https'
  name: Willog core API
  slug: core-api
- baseURL: https://openapi.willog.io
  baseurl_source: declared
  description: 'Willog Ocean (international shipping) API: create ocean delivery data and container/carrier codes, record real-time arrival and update departure times, served under /ext/* at https://openapi.willog.io'
  name: Willog ocean API
  slug: ocean-api
- baseURL: https://openapi.willog.io
  baseurl_source: declared
  description: 'Willog Vehicle API: get registered vehicles with mapped devices, their latest measurements, and save delivery trucks, served under /hub/* at https://openapi.willog.io. Contract generated from the docu'
  name: Willog vehicle API
  slug: vehicle-api
artifact_total: 34
common:
- group: operate
  href: https://artifacts.apis.io/willog/rate-limits/willog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/willog-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/willog/rules/willog-rules.yml
  title: ''
  type: Spectral
  url: rules/willog-rules.yml
- group: design
  href: https://artifacts.apis.io/willog/json-ld/willog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/willog-context.jsonld
- group: design
  href: https://artifacts.apis.io/willog/vocabulary/willog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/willog-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/willog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/willog/data-model/willog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/willog-data-model.yml
- group: design
  href: https://artifacts.apis.io/willog/conventions/willog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/willog-conventions.yml
- group: auth
  href: https://artifacts.apis.io/willog/authentication/willog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/willog-authentication.yml
- group: design
  href: https://artifacts.apis.io/willog/lifecycle/willog-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/willog-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/willog/errors/willog-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/willog-error-codes.yml
- group: design
  href: https://artifacts.apis.io/willog/conformance/willog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/willog-conformance.yml
- group: other
  href: https://artifacts.apis.io/willog/overlays/willog-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/willog-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/willog/llms/willog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/willog-llms.txt
- group: other
  href: https://artifacts.apis.io/willog/hosts/willog-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/willog-hosts.yml
- group: other
  href: https://artifacts.apis.io/willog/vendors/willog-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/willog-vendors.yml
- group: auth
  href: https://artifacts.apis.io/willog/security/willog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/willog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.willog.io/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.willog.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.willog.io/docs/intro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/willog-platform
- group: company
  title: ''
  type: Blog
  url: https://blog.willog.io/
- group: operate
  title: ''
  type: Support
  url: https://www.willog.io/en/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.willog.io/en/privacy
- group: company
  title: ''
  type: About
  url: https://www.willog.io/en/company/about
- group: company
  title: ''
  type: Careers
  url: https://willog.career.greetinghr.com/ko/home
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/willog-official
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/willog
created: '2026-12-25'
description: Willog is a Seoul-headquartered AIoT logistics risk-management company (Business Registration No. 286-88-02459, with offices in the USA, Singapore and Japan). Its Willog Vision platform combines IoT condition-monitoring devices (Safe T1, V2 and S2), a Control Tower for warehouse, inland trucking and multi-modal shipping visibility, AI-driven Intelligence diagnostics for cargo damage, route and environment risk, and logistics-specialized insurance compensation, serving bio and pharma, fresh food, semiconductor, display and chemical supply chains. Willog publishes an Open API guide for partner integration at docs.willog.io.
image: https://www.willog.io/images/og/home-en-1120x630.jpg
json_schemas:
- name: GetExtV1CustomersSerialsRecentResponse
  property_count: 3
  slug: willog-get-ext-v1-customers-serials-recent-response
- name: GetExtV1SerialsResponse
  property_count: 2
  slug: willog-get-ext-v1-serials-response
- name: GetExtV2DevicesSerialLocationsResponse
  property_count: 7
  slug: willog-get-ext-v2-devices-serial-locations-response
- name: GetExtV2DevicesSerialMeasurementsResponse
  property_count: 14
  slug: willog-get-ext-v2-devices-serial-measurements-response
- name: GetHubV1VehiclesLatestMeasurementsResponse
  property_count: 17
  slug: willog-get-hub-v1-vehicles-latest-measurements-response
- name: GetHubV1VehiclesResponse
  property_count: 12
  slug: willog-get-hub-v1-vehicles-response
- name: PatchExtV1BoxTransportsFetchedManualArrivalTimeRequest
  property_count: 3
  slug: willog-patch-ext-v1-box-transports-fetched-manual-arrival-time-request
- name: PatchExtV1BoxTransportsFetchedManualArrivalTimeResponse
  property_count: 3
  slug: willog-patch-ext-v1-box-transports-fetched-manual-arrival-time-response
- name: PatchExtV1OceanReferenceNumbersReferencenumberDepartureTimeR
  property_count: 1
  slug: willog-patch-ext-v1-ocean-reference-numbers-referencenumber-departure-time-r
- name: PatchExtV1OceanReferenceNumbersReferencenumberDepartureTimeR2
  property_count: 2
  slug: willog-patch-ext-v1-ocean-reference-numbers-referencenumber-departure-time-r2
- name: PostExtV1BoxTransportsInfoResponse
  property_count: 6
  slug: willog-post-ext-v1-box-transports-info-response
- name: PostExtV1BoxTransportsRequest
  property_count: 16
  slug: willog-post-ext-v1-box-transports-request
- name: PostExtV1BoxTransportsResponse
  property_count: 9
  slug: willog-post-ext-v1-box-transports-response
- name: PostExtV1BoxTransportsTransportcodeArriveResponse
  property_count: 5
  slug: willog-post-ext-v1-box-transports-transportcode-arrive-response
- name: PostExtV1OceanReferenceNumbersReferencenumberArrivalResponse
  property_count: 7
  slug: willog-post-ext-v1-ocean-reference-numbers-referencenumber-arrival-response
- name: PostExtV1OceanReferenceNumbersReferencenumberCarrierRequest
  property_count: 3
  slug: willog-post-ext-v1-ocean-reference-numbers-referencenumber-carrier-request
- name: PostExtV1OceanReferenceNumbersRequest
  property_count: 20
  slug: willog-post-ext-v1-ocean-reference-numbers-request
- name: PostExtV1OceanReferenceNumbersResponse
  property_count: 10
  slug: willog-post-ext-v1-ocean-reference-numbers-response
- name: PutHubV1DeliveryTrucksRequest
  property_count: 7
  slug: willog-put-hub-v1-delivery-trucks-request
- name: PutHubV1DeliveryTrucksResponse
  property_count: 5
  slug: willog-put-hub-v1-delivery-trucks-response
jsonld:
- class_count: 23
  name: Willog Context
  property_count: 73
  slug: willog-context
layout: provider
modified: '2026-12-25'
name: Willog
nav: Providers
network: true
overview: 'Willog is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including box API, core API, ocean API, and 1 more. Tagged areas include Company, Logistics, Supply Chain, IoT, and Cold Chain.


  The Willog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Willog''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 22 more developer resources.'
plans:
- name: Willog Plans Pricing
  plan_count: 0
  slug: willog-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Willog Rate Limits
  slug: willog-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Willog API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: willog-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 16.6
      score: 14.5
      weight: 0.15
    base: 30.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 27.3
    developer_ergonomics: 41.3
    discoverability: 78.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Willog Authentication
  slug: willog-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Willog Domain Security
  slug: willog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: willog-box-shipment-tracking
  slug: willog-box-shipment-tracking
  url: https://artifacts.apis.io/willog/skills/willog-box-shipment-tracking.md
- name: willog-device-condition-monitoring
  slug: willog-device-condition-monitoring
  url: https://artifacts.apis.io/willog/skills/willog-device-condition-monitoring.md
- name: willog-ocean-shipment-tracking
  slug: willog-ocean-shipment-tracking
  url: https://artifacts.apis.io/willog/skills/willog-ocean-shipment-tracking.md
- name: willog-vehicle-fleet-monitoring
  slug: willog-vehicle-fleet-monitoring
  url: https://artifacts.apis.io/willog/skills/willog-vehicle-fleet-monitoring.md
slug: willog
tags:
- Company
- Logistics
- Supply Chain
- IoT
- Cold Chain
- Insurance
- Monitoring
- South Korea
website: https://www.willog.io/en
---
