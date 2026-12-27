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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/streamfold/rotel/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/streamfold/rotel/releases
- group: auth
  href: https://artifacts.apis.io/streamfold/security/streamfold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamfold-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rotel.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rotel.dev
- group: docs
  title: ''
  type: Documentation
  url: https://rotel.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://rotel.dev/docs/setup/getting-started
- group: company
  title: ''
  type: Blog
  url: https://rotel.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://rotel.dev/changelog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/reUqNWTSGC
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/streamfold
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/streamfold/rotel
- group: commercial
  title: ''
  type: License
  url: https://github.com/streamfold/rotel/blob/main/LICENSE
- group: build
  href: https://artifacts.apis.io/streamfold/packages/streamfold-packages.yml
  title: ''
  type: Packages
  url: packages/streamfold-packages.yml
- group: build
  href: https://artifacts.apis.io/streamfold/packages/streamfold-packages.yml
  title: ''
  type: SDKs
  url: packages/streamfold-packages.yml
- group: operate
  href: https://artifacts.apis.io/streamfold/changelog/streamfold-changelog.yml
  title: Rotel changelog (structured)
  type: ChangeLog
  url: changelog/streamfold-changelog.yml
- group: agent
  href: https://artifacts.apis.io/streamfold/llms/streamfold-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamfold-llms.txt
created: '2026-07-17'
description: Streamfold is the company behind Rotel, a high-performance, resource-efficient OpenTelemetry collector written in Rust. Rotel focuses on minimal overhead and fast cold-starts for resource-constrained environments such as AWS Lambda, serverless functions, and embedded systems, supporting OTLP/gRPC, OTLP/HTTP, and Kafka receivers with exporters for ClickHouse, Datadog, AWS X-Ray, Kafka, and OTLP. It ships Python (pyrotel) and Node.js (@streamfold/rotel) embeddings, an AWS Lambda extension layer, a CloudWatch Lambda forwarder, and a Rust processor SDK. Rotel is open source under Apache-2.0. In March 2026 Streamfold announced it is joining Cursor to bring observability to agentic, AI-driven software systems. Streamfold was a portfolio company of Uncork Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/streamfold.png
layout: provider
modified: '2026-07-21'
name: Streamfold
nav: Providers
network: true
overview: 'Streamfold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, OpenTelemetry, Observability, Telemetry, and Collectors.


  Streamfold''s developer surface includes documentation, getting-started guide, engineering blog, changelog, support, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 16.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/streamfold/streamfold-2026-09-02T161001.png
security:
- kind: domain-security
  name: Streamfold Domain Security
  slug: streamfold-domain-security
  summary_line: TLSv1.3 · HSTS
slug: streamfold
tags:
- Company
- OpenTelemetry
- Observability
- Telemetry
- Collectors
- Rust
- Serverless
- AWS Lambda
- Monitoring
- Open Source
website: https://rotel.dev
---
