---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fluent Bit Agentic Access
  operation_count: 12
  slug: fluent-bit-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: http://127.0.0.1:2020
  baseurl_source: declared
  description: The Build API from Fluent Bit — 1 operation(s) for build.
  name: Fluent Bit Build API
  slug: fluent-bit-build-api
- baseURL: http://127.0.0.1:2020
  baseurl_source: declared
  description: The Health API from Fluent Bit — 2 operation(s) for health.
  name: Fluent Bit Health API
  slug: fluent-bit-health-api
- baseURL: http://127.0.0.1:2020
  baseurl_source: declared
  description: The Metrics API from Fluent Bit — 4 operation(s) for metrics.
  name: Fluent Bit Metrics API
  slug: fluent-bit-metrics-api
- baseURL: http://127.0.0.1:2020
  baseurl_source: declared
  description: The Reload API from Fluent Bit — 1 operation(s) for reload.
  name: Fluent Bit Reload API
  slug: fluent-bit-reload-api
- baseURL: http://127.0.0.1:2020
  baseurl_source: declared
  description: The Storage API from Fluent Bit — 1 operation(s) for storage.
  name: Fluent Bit Storage API
  slug: fluent-bit-storage-api
- baseURL: http://127.0.0.1:2020
  baseurl_source: declared
  description: The Uptime API from Fluent Bit — 1 operation(s) for uptime.
  name: Fluent Bit Uptime API
  slug: fluent-bit-uptime-api
artifact_total: 19
collections:
- collection_type: open
  name: Fluent Bit Monitoring HTTP Build API
  slug: open-fluent-bit-build-api
- collection_type: open
  name: Fluent Bit Monitoring HTTP Build Health API
  slug: open-fluent-bit-health-api
- collection_type: open
  name: Fluent Bit Monitoring HTTP Build Metrics API
  slug: open-fluent-bit-metrics-api
- collection_type: open
  name: Fluent Bit Monitoring HTTP API
  slug: open-fluent-bit-monitoring
- collection_type: open
  name: Fluent Bit Monitoring HTTP Build Reload API
  slug: open-fluent-bit-reload-api
- collection_type: open
  name: Fluent Bit Monitoring HTTP Build Storage API
  slug: open-fluent-bit-storage-api
- collection_type: open
  name: Fluent Bit Monitoring HTTP Build Uptime API
  slug: open-fluent-bit-uptime-api
common:
- group: commercial
  href: https://artifacts.apis.io/fluent-bit/plans/fluent-bit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluent-bit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fluent-bit/rate-limits/fluent-bit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluent-bit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fluent-bit/finops/fluent-bit-finops.yml
  title: ''
  type: FinOps
  url: finops/fluent-bit-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/fluent/fluent-bit/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/fluent/fluent-bit/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/fluent/fluent-bit/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/fluent/fluent-bit/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/fluent/fluent-bit/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/fluent/fluent-bit/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/fluent-bit/agentic-access/fluent-bit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluent-bit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fluent-bit/security/fluent-bit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluent-bit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluentbit.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluentbit.io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/fluent/fluent-bit
- group: operate
  title: ''
  type: Slack
  url: https://launchpass.com/fluent-all
- group: operate
  title: ''
  type: Community
  url: https://fluentbit.io/community/
- group: build
  title: ''
  type: Integrations
  url: https://fluentbit.io/integrations
- group: company
  title: ''
  type: Blog
  url: https://fluentbit.io/blog/index.xml
- group: commercial
  href: https://artifacts.apis.io/fluent-bit/terms/fluent-bit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fluent-bit-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/fluent-bit/data-license/fluent-bit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fluent-bit-data-license.yml
created: '2026-03-25'
description: Fluent Bit is an open source lightweight log processor and forwarder for collecting, parsing, and routing logs and metrics at scale. It exposes an embedded HTTP monitoring server with v1 and v2 endpoints for build info, uptime, internal metrics (JSON, Prometheus, cmetrics), storage stats, health checks, and hot reload.
finops:
- has_sources: false
  method: generated
  name: Fluent Bit Finops
  primary_unit: request
  service_category: API
  slug: fluent-bit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fluent-bit.png
layout: provider
modified: '2026-05-19'
name: Fluent Bit
nav: Providers
network: true
overview: 'Fluent Bit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Build API, Health API, Metrics API, and 3 more. Tagged areas include Logging, Observability, Metrics, and Open Source.


  The Fluent Bit catalog on APIs.io includes 1 Spectral governance ruleset.


  Fluent Bit''s developer surface includes documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Fluent Bit Plans Pricing
  plan_count: 3
  slug: fluent-bit-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Fluent Bit Rate Limits
  slug: fluent-bit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Fluent Bit API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: fluent-bit-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: base
      contribution: 7.18
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 41.6
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fluent-bit/fluent-bit-2026-06-20T181333.png
security:
- kind: domain-security
  name: Fluent Bit Domain Security
  slug: fluent-bit-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fluent-bit
tags:
- Logging
- Observability
- Metrics
- Open Source
website: https://fluentbit.io
---
