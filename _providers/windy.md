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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Windy.com Agentic Access
  operation_count: 3
  slug: windy-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.windy.com/api/point-forecast/v2
  baseurl_source: declared
  description: The Point Forecast API from Windy — 1 operation(s) for point forecast.
  name: Windy Point Forecast API
  slug: windy-point-forecast-api
- baseURL: https://api.windy.com/api/point-forecast/v2
  baseurl_source: declared
  description: The Webcams API from Windy — 2 operation(s) for webcams.
  name: Windy Webcams API
  slug: windy-webcams-api
artifact_total: 18
collections:
- collection_type: open
  name: Windy Point Forecast API
  slug: open-windy-point-forecast-api
- collection_type: open
  name: Windy Point Forecast Webcams API
  slug: open-windy-webcams-api
- collection_type: open
  name: Windy API
  slug: open-windy
common:
- group: design
  href: https://artifacts.apis.io/windy/rules/windy-rules.yml
  title: ''
  type: Spectral
  url: rules/windy-rules.yml
- group: design
  href: https://artifacts.apis.io/windy/json-ld/windy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/windy-context.jsonld
- group: design
  href: https://artifacts.apis.io/windy/vocabulary/windy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/windy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/windy/data-model/windy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/windy-data-model.yml
- group: auth
  href: https://artifacts.apis.io/windy/security/windy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/windy-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/windy/errors/windy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/windy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/windy/conformance/windy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/windy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/windy/well-known/windy-windy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/windy-windy-security.txt
- group: auth
  href: https://artifacts.apis.io/windy/well-known/windy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/windy-security.txt
- group: agent
  href: https://artifacts.apis.io/windy/well-known/windy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/windy-well-known.yml
- group: other
  href: https://artifacts.apis.io/windy/hosts/windy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/windy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.windy.com/webcams/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://api.windy.com/webcams/pricing
- group: start
  title: ''
  type: Login
  url: https://community.windy.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.windy.com/category/30/developers
- group: company
  title: ''
  type: Blog
  url: https://www.windy.com/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/windycom/API/issues
- group: agent
  href: https://artifacts.apis.io/windy/agentic-access/windy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/windy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/windy/security/windy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/windy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/windy/security/windy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/windy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/windy/authentication/windy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/windy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/windycom
- group: company
  title: ''
  type: Website
  url: https://www.windy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://account.windy.com/agreements/windy-privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://api.windy.com
- group: commercial
  href: https://artifacts.apis.io/windy/plans/windy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/windy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/windy/rate-limits/windy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/windy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/windy/finops/windy-finops.yml
  title: ''
  type: FinOps
  url: finops/windy-finops.yml
coverage:
  checked: '2026-12-12'
  detail: Documentation pages are served as JavaScript shells with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.windy.com/webcams/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-21'
description: Windy.com is a weather visualization platform offering high‑resolution forecast models, animated weather maps, and the world’s largest network of webcams. It provides developers with three APIs – a Point Forecast API delivering multi‑model numerical weather data for any coordinate, an embeddable Map Forecast API built on Leaflet for interactive maps, and a Webcams API giving access to live webcam imagery worldwide. The service supports freemium access, detailed documentation, and real‑time weather layers for aviation, marine, and outdoor activities.
finops:
- has_sources: true
  method: generated
  name: Windy.com Finops
  primary_unit: ''
  service_category: Analytics
  slug: windy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/windy.png
json_schemas:
- name: PointForecastRequest
  property_count: 6
  slug: windy-point-forecast-request
- name: PointForecastResponse
  property_count: 3
  slug: windy-point-forecast-response
- name: WebcamList
  property_count: 2
  slug: windy-webcam-list
- name: Webcam
  property_count: 10
  slug: windy-webcam
jsonld:
- class_count: 4
  name: Windy Context
  property_count: 21
  slug: windy-context
layout: provider
modified: '2026-10-06'
name: Windy.com
nav: Providers
network: true
overview: 'Windy.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Windy Point Forecast API and Windy Webcams API. Tagged areas include Weather, Forecast, Maps, Webcams, and Visualization.


  The Windy.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Windy.com''s developer surface includes pricing, engineering blog, authentication, documentation, and 24 more developer resources.'
plans:
- name: Windy.com Plans Pricing
  plan_count: 6
  slug: windy-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 8
  name: Windy.com Rate Limits
  slug: windy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Windy.com API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: windy-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.93
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 33.7
    discoverability: 76.8
    operational_transparency: 21.4
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/windy/windy-2026-09-02T170810.png
security:
- kind: authentication
  name: Windy.com Authentication
  slug: windy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Windy.com Domain Security
  slug: windy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Windy.com Vulnerability Disclosure
  slug: windy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: windy
tags:
- Weather
- Forecast
- Maps
- Webcams
- Visualization
website: https://www.windy.com
---
