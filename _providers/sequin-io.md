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
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Sequin Agentic Access
  operation_count: 25
  slug: sequin-io-agentic-access
  summary_line: 25 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.sequinstream.com/api
  baseurl_source: declared
  description: Replay existing Postgres rows into a sink.
  name: Sequin Backfills API
  slug: sequin-io-backfills-api
- baseURL: https://api.sequinstream.com/api
  baseurl_source: declared
  description: Reusable HTTP endpoint destinations used by webhook sinks.
  name: Sequin HTTP Endpoints API
  slug: sequin-io-http-endpoints-api
- baseURL: https://api.sequinstream.com/api
  baseurl_source: declared
  description: Source Postgres database connections Sequin replicates from.
  name: Sequin Postgres Databases API
  slug: sequin-io-postgres-databases-api
- baseURL: https://api.sequinstream.com/api
  baseurl_source: declared
  description: Destinations that stream Postgres changes to external systems.
  name: Sequin Sink Consumers API
  slug: sequin-io-sink-consumers-api
- baseURL: https://api.sequinstream.com/api
  baseurl_source: declared
  description: HTTP pull consumption for the Sequin Stream sink.
  name: Sequin Stream Pull API
  slug: sequin-io-stream-pull-api
artifact_total: 18
collections:
- collection_type: open
  name: Sequin Management Backfills API
  slug: open-sequin-io-backfills-api
- collection_type: open
  name: Sequin Management Backfills HTTP Endpoints API
  slug: open-sequin-io-http-endpoints-api
- collection_type: open
  name: Sequin Management Backfills Postgres Databases API
  slug: open-sequin-io-postgres-databases-api
- collection_type: open
  name: Sequin Management Backfills Sink Consumers API
  slug: open-sequin-io-sink-consumers-api
- collection_type: open
  name: Sequin Management Backfills Stream Pull API
  slug: open-sequin-io-stream-pull-api
- collection_type: open
  name: Sequin Management API
  slug: open-sequin-io
common:
- group: agent
  href: https://artifacts.apis.io/sequin-io/agentic-access/sequin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sequin-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sequin-io/security/sequin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequin-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sequin-io/authentication/sequin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sequin-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sequinstream
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sequin-io
- group: company
  title: ''
  type: Website
  url: https://sequinstream.com
- group: docs
  title: ''
  type: Documentation
  url: https://sequinstream.com/docs
- group: commercial
  href: https://artifacts.apis.io/sequin-io/plans/sequin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sequin-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sequin-io/rate-limits/sequin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sequin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sequin-io/finops/sequin-io-finops.yml
  title: ''
  type: FinOps
  url: finops/sequin-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.sequinstream.com/feed
created: '2026-07-01'
description: Sequin is an open-source Postgres change data capture (CDC) engine that streams Postgres rows and changes to streams, queues, and search indexes - Kafka, SQS, SNS, Kinesis, Redis, NATS, RabbitMQ, Elasticsearch, Typesense, GCP Pub/Sub, Azure Event Hubs, and HTTP/webhook endpoints - with exactly-once processing, backfills, and low-latency delivery. Sequin is self-hostable and also available as Sequin Cloud. Resources are configured declaratively via a sequin.yaml file or programmatically through the Management API; consumers can pull changes over HTTP via the Sequin Stream sink.
finops:
- has_sources: true
  method: generated
  name: Sequin Finops
  primary_unit: ''
  service_category: Analytics and Data Streaming
  slug: sequin-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sequin-io.png
layout: provider
modified: '2026-07-01'
name: Sequin
nav: Providers
network: true
overview: 'Sequin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Backfills API, HTTP Endpoints API, Postgres Databases API, and 2 more. Tagged areas include Change Data Capture, PostgreSQL, Streaming, Open Source, and Data Pipeline.


  The Sequin catalog on APIs.io includes 1 Spectral governance ruleset.


  Sequin''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Sequin Plans Pricing
  plan_count: 4
  slug: sequin-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Sequin Rate Limits
  slug: sequin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Sequin API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: sequin-io-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.56
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sequin-io/sequin-io-2026-09-02T154939.png
security:
- kind: authentication
  name: Sequin Authentication
  slug: sequin-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sequin Domain Security
  slug: sequin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sequin-io
tags:
- Change Data Capture
- PostgreSQL
- Streaming
- Open Source
- Data Pipeline
website: https://sequinstream.com
---
