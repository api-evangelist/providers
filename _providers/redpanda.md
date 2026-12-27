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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Redpanda implements the Apache Kafka wire protocol natively, allowing existing Kafka clients (producers, consumers, AdminClient, Streams, Connect) to work unchanged against Redpanda brokers on TCP por
  name: Redpanda Kafka API
  slug: redpanda-kafka-api
- description: The Redpanda Admin API is a built-in HTTP REST API (default port 9644) exposing cluster operations not covered by the Kafka protocol — broker membership, decommissioning, rebalance, license, debug bun
  name: Redpanda Admin API
  slug: redpanda-admin-api
- description: The Redpanda Schema Registry API is a Confluent-Schema-Registry-compatible REST API for managing Avro, JSON Schema, and Protobuf schema versions and subjects bound to topic events.
  name: Redpanda Schema Registry API
  slug: redpanda-schema-registry-api
- description: The Redpanda HTTP Proxy (Pandaproxy) provides a REST API for producing and consuming topic data without a Kafka client library, useful for environments where embedding a Kafka driver is impractical.
  name: Redpanda HTTP Proxy (Pandaproxy) API
  slug: redpanda-http-proxy-api
- description: The Redpanda Cloud Control Plane API manages organization-wide resources — clusters, networks, resource groups, users, and serverless namespaces — across the Redpanda Cloud (Serverless, Dedicated, BYO
  name: Redpanda Cloud Control Plane API
  slug: redpanda-cloud-control-plane-api
- description: The Redpanda Cloud Data Plane API manages in-cluster resources — topics, ACLs, RBAC, users, schema registry, and connectors — for an individual Redpanda Cloud cluster.
  name: Redpanda Cloud Data Plane API
  slug: redpanda-cloud-data-plane-api
- description: The Redpanda Console API powers the Redpanda Console UI (open-source) — topics, consumer groups, broker view, schema registry browsing, and ACL management — and can be called directly to embed Console
  name: Redpanda Console API
  slug: redpanda-console-api
- description: Redpanda Connect (formerly Benthos) is a declarative stream-processor exposing an HTTP API for managing pipelines, inputs, outputs, processors, and metrics — bridging Kafka, S3, databases, and HTTP si
  name: Redpanda Connect (Benthos) API
  slug: redpanda-connect-api
- description: rpk is the Redpanda command-line tool, wrapping the Kafka, Admin, Schema Registry, and Cloud APIs into operator-friendly commands for deployment, configuration, topic management, ACLs, and benchmarkin
  name: Redpanda rpk CLI Surface
  slug: redpanda-rpk-api
- description: Redpanda Iceberg Topics expose topic data as Apache Iceberg tables in object storage, accessible from the Iceberg REST catalog and consumable by query engines like Spark, Trino, and Snowflake.
  name: Redpanda Iceberg Topic API
  slug: redpanda-iceberg-topic-api
artifact_total: 24
collections:
- collection_type: open
  name: API Collection
  slug: open-redpanda-admin-broker
- collection_type: open
  name: API Collection
  slug: open-redpanda-admin-cluster
- collection_type: open
  name: API Collection
  slug: open-redpanda-admin-debug
- collection_type: open
  name: API Collection
  slug: open-redpanda-admin-partition
- collection_type: open
  name: API Collection
  slug: open-redpanda-admin-transform
- collection_type: open
  name: API Collection
  slug: open-redpanda-admin-usage
common:
- group: auth
  href: https://artifacts.apis.io/redpanda/security/redpanda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/redpanda-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/redpanda/security/redpanda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redpanda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redpanda/security/redpanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redpanda-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/redpanda-data
- group: company
  title: ''
  type: Website
  url: https://redpanda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redpanda.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.redpanda.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.redpanda.com/current/get-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redpanda.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://cloud.redpanda.com/signup
- group: start
  title: ''
  type: Login
  url: https://cloud.redpanda.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redpanda-data
- group: other
  title: ''
  type: Source
  url: https://github.com/redpanda-data/redpanda
- group: commercial
  title: ''
  type: License
  url: https://github.com/redpanda-data/redpanda/blob/dev/licenses/bsl.md
- group: other
  title: ''
  type: Helm Charts
  url: https://github.com/redpanda-data/helm-charts
- group: start
  title: ''
  type: Console
  url: https://github.com/redpanda-data/console
- group: other
  title: ''
  type: Connect
  url: https://github.com/redpanda-data/connect
- group: other
  title: ''
  type: Operator
  url: https://github.com/redpanda-data/redpanda-operator
- group: build
  title: ''
  type: Examples
  url: https://github.com/redpanda-data/redpanda-examples
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redpanda.com/
- group: company
  title: ''
  type: Blog
  url: https://www.redpanda.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.redpanda.com/current/release-notes/
- group: other
  title: ''
  type: Governance
  url: https://www.redpanda.com/about
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/redpandadata
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@RedpandaData
- group: operate
  title: ''
  type: Slack Community
  url: https://redpandacommunity.slack.com/
- group: build
  title: ''
  type: rpk CLI
  url: https://docs.redpanda.com/current/reference/rpk/
- group: commercial
  href: https://artifacts.apis.io/redpanda/plans/redpanda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redpanda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/redpanda/rate-limits/redpanda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redpanda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redpanda/finops/redpanda-finops.yml
  title: ''
  type: FinOps
  url: finops/redpanda-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.redpanda.com/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://www.redpanda.com/blog/building-low-code-mcp-servers-in-redpanda-cloud
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.redpanda.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/redpanda/terms/redpanda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/redpanda-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/redpanda/data-license/redpanda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/redpanda-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redpanda-data/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redpanda-data/ai-sdk-go
created: '2026-05-08'
description: Redpanda is a Kafka API-compatible streaming data platform written in C++ with no JVM and no ZooKeeper, optimized for low latency and operational simplicity. The core broker (redpanda) is open source and available under the Business Source License 1.1, and a fully managed cloud service (Redpanda Cloud — Serverless, Dedicated, BYOC) is offered commercially. Redpanda Connect (formerly Benthos) provides stream processing. The platform exposes the Kafka wire protocol, an Admin API, a Schema Registry API, an HTTP Proxy (Pandaproxy), Kafka-compatible client APIs, and the Redpanda Cloud Control Plane and Data Plane APIs for managed deployments.
finops:
- has_sources: true
  method: generated
  name: Redpanda Finops
  primary_unit: ''
  service_category: Streaming
  slug: redpanda-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/redpanda.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at docs.redpanda.com over HTTP; 6 tools listed.
  name: Redpanda MCP Server
  slug: redpanda
modified: '2026-05-19'
name: Redpanda
nav: Providers
network: true
overview: 'Redpanda is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Admin API, and 9 more. Tagged areas include Streaming, Kafka, Event Streaming, Real-Time, and Data Platform.


  Redpanda''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, developer console, code examples, and 30 more developer resources.'
plans:
- name: Redpanda Plans Pricing
  plan_count: 5
  slug: redpanda-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 6
  name: Redpanda Rate Limits
  slug: redpanda-rate-limits
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 37.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.8
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 36.3
    developer_ergonomics: 43.5
    discoverability: 63.3
    operational_transparency: 40.5
  previous_composite: 37.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/redpanda/redpanda-2026-06-20T192835.png
security:
- kind: domain-security
  name: Redpanda Domain Security
  slug: redpanda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Redpanda Vulnerability Disclosure
  slug: redpanda-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Redpanda Trust Center
  slug: redpanda-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: redpanda
tags:
- Streaming
- Kafka
- Event Streaming
- Real-Time
- Data Platform
- Open Source
- C++
- Stream Processing
website: https://redpanda.com/
---
