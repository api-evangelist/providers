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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Windy Agentic Access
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
artifact_total: 13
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
  type: LinkedIn
  url: https://www.linkedin.com/company/windy-com
- group: company
  title: ''
  type: Website
  url: https://www.windy.com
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
created: '2026-06-21'
description: Windy.com is a weather visualization platform serving high-resolution forecast models, animated weather maps, and a global webcam network. The Windy API exposes three developer products - a Point Forecast API for multi-model numerical weather data at a coordinate, an embeddable Map Forecast API based on Leaflet, and a Webcams API for the world's largest webcam repository.
finops:
- has_sources: true
  method: generated
  name: Windy Finops
  primary_unit: ''
  service_category: Analytics
  slug: windy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/windy.png
layout: provider
modified: '2026-10-06'
name: Windy
nav: Providers
network: true
overview: 'Windy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Point Forecast API and Webcams API. Tagged areas include Weather, Forecast, Maps, Webcams, and Visualization.


  The Windy catalog on APIs.io includes 1 Spectral governance ruleset.


  Windy''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Windy Plans Pricing
  plan_count: 6
  slug: windy-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 8
  name: Windy Rate Limits
  slug: windy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Windy API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: windy-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/windy/windy-2026-09-02T170810.png
security:
- kind: authentication
  name: Windy Authentication
  slug: windy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Windy Domain Security
  slug: windy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Windy Vulnerability Disclosure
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
