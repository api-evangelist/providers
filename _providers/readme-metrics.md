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
    pagination_ratio: paginated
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ReadMe Metrics Agentic Access
  operation_count: 5
  slug: readme-metrics-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: ReadMe Metrics captures and analyzes API request and response data to provide usage analytics, error tracking, and developer activity insights. It helps API providers understand how their APIs are bei
  name: ReadMe Metrics
  slug: readme-metrics
- baseURL: https://dash.readme.com/api/v1
  baseurl_source: spec
  description: The Api Registry API from ReadMe Metrics — 1 operation(s) for api registry.
  name: ReadMe Metrics Api Registry API
  slug: readme-metrics-api-registry-api
- baseURL: https://dash.readme.com/api/v1
  baseurl_source: spec
  description: The Api Specification API from ReadMe Metrics — 1 operation(s) for api specification.
  name: ReadMe Metrics Api Specification API
  slug: readme-metrics-api-specification-api
- baseURL: https://dash.readme.com/api/v1
  baseurl_source: spec
  description: The Changelogs API from ReadMe Metrics — 1 operation(s) for changelogs.
  name: ReadMe Metrics Changelogs API
  slug: readme-metrics-changelogs-api
- baseURL: https://dash.readme.com/api/v1
  baseurl_source: spec
  description: The Docs API from ReadMe Metrics — 1 operation(s) for docs.
  name: ReadMe Metrics Docs API
  slug: readme-metrics-docs-api
artifact_total: 17
collections:
- collection_type: open
  name: ReadMe Api Registry API
  slug: open-readme-metrics-api-registry-api
- collection_type: open
  name: ReadMe Api Registry Api Specification API
  slug: open-readme-metrics-api-specification-api
- collection_type: open
  name: ReadMe Api Registry Changelogs API
  slug: open-readme-metrics-changelogs-api
- collection_type: open
  name: ReadMe Api Registry Docs API
  slug: open-readme-metrics-docs-api
- collection_type: open
  name: ReadMe API
  slug: open-readme-metrics
common:
- group: commercial
  href: https://artifacts.apis.io/readme-metrics/plans/readme-metrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/readme-metrics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/readme-metrics/rate-limits/readme-metrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/readme-metrics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/readme-metrics/finops/readme-metrics-finops.yml
  title: ''
  type: FinOps
  url: finops/readme-metrics-finops.yml
- group: other
  href: https://artifacts.apis.io/readme-metrics/capabilities/readme-metrics-capability-edges.yml
  title: ReadMe Metrics Business Capability Map
  type: CapabilityMap
  url: capabilities/readme-metrics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/readme-metrics/agentic-access/readme-metrics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/readme-metrics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/readme-metrics/security/readme-metrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readme-metrics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/readme-metrics/authentication/readme-metrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/readme-metrics-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/readme
- group: company
  title: ''
  type: Website
  url: https://readme.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.readme.com
- group: company
  title: ''
  type: Blog
  url: https://readme.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://readme.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dash.readme.com/login
- group: start
  title: ''
  type: Signup
  url: https://dash.readme.com/signup
- group: operate
  title: ''
  type: Support
  url: https://docs.readme.com/main/docs/support
- group: build
  title: ''
  type: GitHub
  url: https://github.com/readmeio
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/readme
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.readme.com/main/changelog
- group: build
  title: ''
  type: SDKs
  url: https://docs.readme.com/main/docs/metrics-sdks
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.readme.com/llms.txt
created: '2026-03-26'
description: ReadMe is an API documentation and developer hub platform that helps companies build interactive API documentation, track API usage analytics, and improve developer experience. ReadMe Metrics captures and analyzes API request logs to provide insights into how developers are using your APIs.
finops:
- has_sources: false
  method: generated
  name: ReadMe Metrics Finops
  primary_unit: request
  service_category: API
  slug: readme-metrics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/readme-metrics.png
layout: provider
modified: '2026-04-28'
name: ReadMe Metrics
nav: Providers
network: true
overview: 'ReadMe Metrics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Api Registry API, Api Specification API, Changelogs API, and 2 more. Tagged areas include API Analytics, API Documentation, API Logs, API Metrics, and API Usage.


  The ReadMe Metrics catalog on APIs.io includes 1 Spectral governance ruleset.


  ReadMe Metrics'' developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, GitHub presence, and 13 more developer resources.'
plans:
- name: ReadMe Metrics Plans Pricing
  plan_count: 3
  slug: readme-metrics-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: ReadMe Metrics Rate Limits
  slug: readme-metrics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ReadMe Metrics API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 1
  slug: readme-metrics-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 36.0
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/readme-metrics/readme-metrics-2026-06-20T192740.png
security:
- kind: authentication
  name: ReadMe Metrics Authentication
  slug: readme-metrics-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ReadMe Metrics Domain Security
  slug: readme-metrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: readme-metrics
tags:
- API Analytics
- API Documentation
- API Logs
- API Metrics
- API Usage
- Developer Experience
- Developer Hubs
website: https://readme.com
---
