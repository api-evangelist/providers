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
  - '{''url'': ''https://resurface.io'', ''status'': 301, ''note'': ''declared website redirects to https://graylog.org/ — a different registrable domain (resurface.io -> graylog.org), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Resurface captures complete API request and response data in real time, providing full-payload API call logging with no sampling. Security teams use it to detect threats, identify data leaks, and ensu
  name: Resurface Platform
  slug: resurface-platform
- description: Open-source Go library for logging API requests and responses to the Resurface database. Integrates with gorilla/mux and other Go HTTP frameworks.
  name: Resurface Logger for Go
  slug: resurface-logger-go
- description: eBPF-based kernel-level API call logger that captures HTTP traffic without application code changes for zero-instrumentation observability.
  name: Resurface Logger for eBPF
  slug: resurface-logger-ebpf
- description: Official Helm charts and container images for deploying the Resurface API security database on Kubernetes.
  name: Resurface Containers
  slug: resurface-containers
- description: Connector for querying Resurface API call data via Trino distributed SQL query engine.
  name: Resurface Trino Connector
  slug: resurface-trino-connector
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/resurface/plans/resurface-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resurface-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/resurface/rate-limits/resurface-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resurface-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/resurface/finops/resurface-finops.yml
  title: ''
  type: FinOps
  url: finops/resurface-finops.yml
- group: auth
  href: https://artifacts.apis.io/resurface/security/resurface-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resurface-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resurface.io
- group: docs
  title: ''
  type: Documentation
  url: https://resurface.io/docs
- group: company
  title: ''
  type: Blog
  url: https://resurface.io/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/resurfaceio
- group: commercial
  title: ''
  type: Pricing
  url: https://resurface.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://resurface.io/support
- group: start
  title: ''
  type: Login
  url: https://resurface.io/login
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/resabordeio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/resurfacelabs
- group: other
  title: ''
  type: HelmChart
  url: https://artifacthub.io/packages/helm/resurfaceio/resurface
- group: other
  title: ''
  type: AcquiredBy
  url: https://graylog.org
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/resurface/refs/heads/main/vocabulary/resurface-vocabulary.yml
created: '2026-03-26'
description: Resurface (now Graylog API Security) is an API runtime security and observability platform that captures and analyzes complete API request and response payloads in real time. It provides full API call logging, threat detection, data leak prevention, and compliance auditing for API traffic without sampling or aggregation. Acquired by Graylog and integrated into the Graylog SIEM platform.
finops:
- has_sources: false
  method: generated
  name: Resurface Finops
  primary_unit: request
  service_category: API
  slug: resurface-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resurface.png
json_schemas:
- name: Resurface API Call Log
  property_count: 12
  slug: resurface-api-call-log
json_structures:
- name: Resurface Api Call Log Structure
  property_count: 0
  slug: resurface-api-call-log-structure
jsonld:
- class_count: 5
  name: Resurface Context
  property_count: 10
  slug: resurface-context
layout: provider
modified: '2026-05-02'
name: Resurface
nav: Providers
network: true
overview: 'Resurface is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Analytics, API Compliance, API Logging, API Observability, and API Security.


  The Resurface catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Resurface''s developer surface includes documentation, engineering blog, GitHub presence, pricing, support, and 11 more developer resources.'
plans:
- name: Resurface Plans Pricing
  plan_count: 3
  slug: resurface-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Resurface Rate Limits
  slug: resurface-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Resurface — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: resurface-jsonschema-spectral-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 20.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 60.7
    catalog_earned_first_party: 0.0
    catalog_gap: 54.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 26.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resurface/resurface-2026-06-20T193038.png
security:
- kind: domain-security
  name: Resurface Domain Security
  slug: resurface-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: resurface
tags:
- API Analytics
- API Compliance
- API Logging
- API Observability
- API Security
- Data Leak Prevention
- Runtime Security
- SIEM
- Threat Detection
website: https://resurface.io
---
