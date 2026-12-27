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
- group: auth
  href: https://artifacts.apis.io/algox2/security/algox2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algox2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.algox2.com/
- group: company
  title: ''
  type: Blog
  url: https://www.algox2.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.algox2.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.algox2.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.algox2.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/algox2
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AlgoX2HQ
- group: commercial
  href: https://artifacts.apis.io/algox2/terms/algox2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algox2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algox2/privacy/algox2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algox2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/algox2/eligibility/algox2-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/algox2-eligibility.yml
created: '2026-07-17'
description: AlgoX2 is a data streaming operating system that unifies ingestion, ordering, fan-out, transformation, and durable storage into a single fault-tolerant engine, positioned as an alternative to assembling Kafka, Flink, and Redis. Built by veterans of NYSE Pillar's matching engine, the platform offers a partition-free API, compute-storage separation, a zero-copy runtime, and native multicast fan-out, with native support for Kafka, NATS, MQTT, Redis, HTTP, and WebSocket protocols and protocol bridging between them. Streams automatically materialize as Apache Iceberg, Delta, or Hudi tables in S3-compatible Parquet storage for lakehouse integration. AlgoX2 raised a $3.5M seed round led by Bessemer Venture Partners and serves real-time use cases including exchange and matching-engine infrastructure, market-data distribution, risk and surveillance, backtesting, and AI feature streaming.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/algox2.png
layout: provider
modified: '2026-07-17'
name: AlgoX2
nav: Providers
network: true
overview: 'AlgoX2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Streaming, Infrastructure, and Real-Time.


  AlgoX2''s developer surface includes engineering blog, support, YouTube channel, and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/algox2/algox2-2026-07-25T195608.png
security:
- kind: domain-security
  name: AlgoX2 Domain Security
  slug: algox2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: algox2
tags:
- Company
- Data
- Streaming
- Infrastructure
- Real-Time
- Market Data
- Analytics
- Messaging
website: https://www.algox2.com/
---
