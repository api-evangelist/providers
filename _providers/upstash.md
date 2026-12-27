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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Upstash Agentic Access
  operation_count: 10
  slug: upstash-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- description: Management API for creating and administering Upstash Redis, Kafka, and Vector databases, teams, and account resources. Uses HTTP Basic authentication with email and API key credentials.
  name: Upstash Developer API
  slug: developer-api
- description: Per-database REST API for executing Redis commands over HTTPS from edge and serverless runtimes. Uses Bearer token authentication scoped to individual Redis databases.
  name: Upstash Redis REST API
  slug: redis-rest-api
- baseURL: https://api.upstash.com/v2
  baseurl_source: declared
  description: Kafka cluster and topic management
  name: Upstash Kafka API
  phrasing_intents:
  - id: listKafkaClusters
    intent: List Kafka clusters
    question: Which Kafka clusters exist in my account?
  phrasing_ops: 1
  slug: upstash-kafka-api
- baseURL: https://api.upstash.com/v2
  baseurl_source: declared
  description: Redis database management
  name: Upstash Redis API
  phrasing_intents:
  - id: listRedisDatabases
    intent: List Redis databases
    question: Which Redis databases exist in my account?
  - id: createRedisDatabase
    intent: Create a Redis database
    question: How do I create a new Redis database?
  - id: getRedisDatabase
    intent: Get a Redis database
    question: What region and TLS settings does one Redis database have?
  - id: deleteRedisDatabase
    intent: Delete a Redis database
    question: How do I delete a Redis database?
  phrasing_ops: 4
  slug: upstash-redis-api
- baseURL: https://api.upstash.com/v2
  baseurl_source: declared
  description: Per-database Redis command execution
  name: Upstash RedisCommand API
  phrasing_intents:
  - id: redisPipeline
    intent: Run a Redis pipeline of commands
    question: How do I send several Redis commands in one round trip?
  - id: redisMultiExec
    intent: Run Redis commands in an atomic transaction
    question: How do I run Redis commands as an atomic transaction?
  - id: redisPublish
    intent: Publish a message to a Redis channel
    question: How do I publish a message to a Redis pub/sub channel?
  phrasing_ops: 3
  slug: upstash-rediscommand-api
- baseURL: https://api.upstash.com/v2
  baseurl_source: declared
  description: Team and member management
  name: Upstash Teams API
  phrasing_intents:
  - id: listTeams
    intent: List my teams
    question: Which teams do I belong to?
  phrasing_ops: 1
  slug: upstash-teams-api
- baseURL: https://api.upstash.com/v2
  baseurl_source: declared
  description: Vector index management
  name: Upstash Vector API
  phrasing_intents:
  - id: listVectorIndexes
    intent: List vector indexes
    question: Which vector indexes exist in my Upstash Vector database?
  phrasing_ops: 1
  slug: upstash-vector-api
artifact_total: 20
collections:
- collection_type: open
  name: Upstash APIs Kafka API
  slug: open-upstash-kafka-api
- collection_type: open
  name: Upstash APIs Kafka Redis API
  slug: open-upstash-redis-api
- collection_type: open
  name: Upstash APIs Kafka RedisCommand API
  slug: open-upstash-rediscommand-api
- collection_type: open
  name: Upstash APIs Kafka Teams API
  slug: open-upstash-teams-api
- collection_type: open
  name: Upstash APIs Kafka Vector API
  slug: open-upstash-vector-api
- collection_type: open
  name: Upstash APIs
  slug: open-upstash
common:
- group: commercial
  href: https://artifacts.apis.io/upstash/plans/upstash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upstash-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/upstash/capabilities/upstash-capability-edges.yml
  title: Upstash Business Capability Map
  type: CapabilityMap
  url: capabilities/upstash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/upstash/agentic-access/upstash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upstash-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/upstash/security/upstash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upstash-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/upstash/authentication/upstash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upstash-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upstash
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upstash
- group: company
  title: ''
  type: Website
  url: https://upstash.com
- group: docs
  title: ''
  type: Documentation
  url: https://upstash.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://upstash.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://console.upstash.com
- group: agent
  title: ''
  type: LlmsText
  url: https://upstash.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://upstash.com/blog/feed.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/box
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/agents-worldcup
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/context7
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/botstreet
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/search-js
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/upsy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/ahi
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upstash/artifact7
created: '2026-05-11'
description: Upstash provides serverless data platforms including managed Redis, Kafka, QStash messaging, and Vector databases optimized for serverless and edge applications with per-request pricing. The platform offers low-latency global replication, REST APIs for stateless access from edge runtimes, and SDKs for popular serverless frameworks. The Upstash Developer API enables programmatic management of databases, teams, and account resources using HTTP Basic authentication (email + API key).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upstash.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.upstash.com over HTTP.
  name: Upstash MCP Server
  slug: upstash
modified: '2026-05-11'
name: Upstash
nav: Providers
network: true
overview: 'Upstash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Kafka API, Redis API, RedisCommand API, and 4 more. Tagged areas include Serverless, Redis, Kafka, Messaging, and Vector Search.


  The Upstash catalog on APIs.io includes 1 Spectral governance ruleset.


  Upstash''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 17 more developer resources.'
plans:
- name: Upstash Plans Pricing
  plan_count: 11
  slug: upstash-plans-pricing
- name: Upstash Price Estimates
  plan_count: 0
  slug: upstash-price-estimates
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Upstash API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: upstash-rules
score:
  band: thin
  composite: 38.1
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
    base: 39.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.11
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 51.9
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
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
screenshot: https://apis.io/screenshots/upstash/upstash-2026-06-20T200514.png
security:
- kind: authentication
  name: Upstash Authentication
  slug: upstash-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Upstash Domain Security
  slug: upstash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upstash
tags:
- Serverless
- Redis
- Kafka
- Messaging
- Vector Search
- Edge Computing
- Database
website: https://upstash.com
---
