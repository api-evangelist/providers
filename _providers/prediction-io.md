---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/prediction-io/hosts/prediction-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prediction-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/prediction-io/vendors/prediction-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prediction-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/prediction-io/packages/prediction-io-packages.yml
  title: ''
  type: SDKs
  url: packages/prediction-io-packages.yml
- group: build
  href: https://artifacts.apis.io/prediction-io/packages/prediction-io-packages.yml
  title: ''
  type: Packages
  url: packages/prediction-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/prediction-io/security/prediction-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prediction-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://predictionio.apache.org/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/predictionio
- group: operate
  title: ''
  type: Support
  url: https://predictionio.apache.org/support/
coverage:
  checked: '2026-12-23'
  detail: 'PredictionIO no longer exists as a live product: https://prediction.io gives no TLS response and http answers a 19-byte 404, and the successor Apache PredictionIO site carries a "This project has retired" banner pointing at its Attic page (retired September 2020).'
  evidence:
  - status: 404
    url: http://prediction.io
  - status: 200
    url: https://predictionio.apache.org/
  - status: 200
    url: https://attic.apache.org/projects/predictionio.html
  reason: defunct
  state: none
created: '2026-12-23'
description: PredictionIO was an open-source machine learning server that let developers build and deploy predictive engines (recommendation, classification, similar-product) behind a REST Event API and engine query endpoints, with SDKs for Java, PHP, Python and Ruby. The codebase became Apache PredictionIO, a top-level Apache project in October 2017; it retired in September 2020 and moved to the Apache Attic in April 2021. The original prediction.io domain no longer serves a site.
layout: provider
modified: '2026-12-23'
name: PredictionIO
nav: Providers
network: true
overview: 'PredictionIO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Machine Learning, Open Source, and Recommendations.


  PredictionIO''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PredictionIO Domain Security
  slug: prediction-io-domain-security
  summary_line: DNSSEC · DMARC
slug: prediction-io
tags:
- Company
- Defunct
- Machine Learning
- Open Source
- Recommendations
- Predictive Analytics
---
