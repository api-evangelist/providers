---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 6.6
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Managed subgraph hosting compatible with The Graph - deploy subgraph definitions and get a hosted GraphQL endpoint per subgraph for querying indexed onchain data. Includes sync acceleration and direct
  name: Goldsky Subgraphs
  slug: subgraphs
- description: Change-data-capture pipelines that stream decoded onchain data from Goldsky's indexers into customer-managed sinks - PostgreSQL, ClickHouse, Kafka, MySQL, Webhook, S3, AWS SQS, Elasticsearch, S2, Parq
  name: Goldsky Mirror
  slug: mirror
- description: Vectorized real-time data pipelines with SQL transforms over decoded onchain data, with the same multi-sink delivery model as Mirror. Designed for high-throughput analytics and ML feature pipelines.
  name: Goldsky Turbo
  slug: turbo
- description: Execution layer for orchestrating onchain-x-offchain workflows - compose smart-contract calls, external APIs, and managed tasks into reliable pipelines triggered by onchain events.
  name: Goldsky Compose
  slug: compose
- description: High-performance JSON-RPC service for EVM networks with advanced debugging and tracing methods. Used as a drop-in replacement for vanilla RPC providers when apps need debug_traceTransaction-class meth
  name: Goldsky Edge RPC
  slug: edge-rpc
- description: REST API for managing Mirror and Turbo pipelines - create, delete, list, pause, resume, restart - plus pipeline logs (with cursor pagination) and pipeline status endpoints. Same API used by the CLI.
  name: Goldsky Pipeline REST API
  slug: pipeline-api
- description: Command-line tool for deploying and managing subgraphs, Mirror pipelines, Turbo pipelines, and Compose applications. Authenticates with a Goldsky API key and wraps the public REST API.
  name: Goldsky CLI
  slug: cli
- description: Web dashboard for managing Goldsky projects - subgraph deployments, pipeline status, logs, billing, and API keys.
  name: Goldsky Dashboard
  slug: dashboard
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/goldsky/plans/goldsky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goldsky-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/goldsky/rate-limits/goldsky-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goldsky-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goldsky/finops/goldsky-finops.yml
  title: ''
  type: FinOps
  url: finops/goldsky-finops.yml
- group: auth
  href: https://artifacts.apis.io/goldsky/security/goldsky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goldsky-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goldsky.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.goldsky.com/
- group: other
  title: ''
  type: Dashboard
  url: https://app.goldsky.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/goldsky-io
- group: company
  title: ''
  type: Blog
  url: https://goldsky.com/blog
- group: other
  title: ''
  type: X
  url: https://x.com/goldskyio
- group: other
  href: https://artifacts.apis.io/goldsky/support@goldsky.com
  title: ''
  type: Email
  url: support@goldsky.com
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.goldsky.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/goldsky-io/goldsky-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/goldsky-io/goldsky-compose-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/goldsky-io/streamling
created: '2026-05-23'
description: Goldsky is a blockchain data platform that provides managed indexing, streaming, and RPC infrastructure for EVM and non-EVM chains. Core products are Subgraphs (hosted GraphQL indexers compatible with The Graph), Mirror (change-data-capture streaming of onchain data into customer databases and data warehouses), Turbo (vectorized real-time data pipelines with SQL transforms), Compose (orchestration of onchain-x-offchain workflows), and Edge RPC (high-performance EVM RPC with debug and trace). Developers interact via a CLI, a web dashboard, and REST + GraphQL APIs. Sinks supported include PostgreSQL, ClickHouse, Kafka, MySQL, Webhooks, S3, AWS SQS, Elasticsearch, S2, and Parquet.
finops:
- has_sources: false
  method: generated
  name: Goldsky Finops
  primary_unit: ''
  service_category: API
  slug: goldsky-finops
  template: true
graphqls:
- description: Managed subgraph hosting compatible with The Graph - deploy subgraph definitions and get a hosted GraphQL endpoint per subgraph for querying indexed onchain data. Includes sync acceleration and direct
  name: Goldsky GraphQL API
  slug: goldsky-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goldsky.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.goldsky.com over HTTP; 3 tools listed.
  name: Goldsky MCP Server
  slug: goldsky
modified: '2026-05-23'
name: Goldsky
nav: Providers
network: true
overview: 'Goldsky is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain Data, Indexer, Subgraph, Change Data Capture, and Streaming.


  Goldsky''s developer surface includes documentation, GitHub presence, engineering blog, and 12 more developer resources.'
plans:
- name: Goldsky Plans Pricing
  plan_count: 1
  slug: goldsky-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Goldsky Rate Limits
  slug: goldsky-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 80.0
    operational_transparency: 9.5
  previous_composite: 11.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goldsky/goldsky-2026-06-20T181952.png
security:
- kind: domain-security
  name: Goldsky Domain Security
  slug: goldsky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goldsky
tags:
- Blockchain Data
- Indexer
- Subgraph
- Change Data Capture
- Streaming
- RPC
- Cryptocurrency
- Web3
website: https://goldsky.com/
---
