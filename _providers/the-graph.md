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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Graph Agentic Access
  operation_count: 2
  slug: the-graph-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Per-subgraph GraphQL endpoints served by the decentralized network of Indexers. Each subgraph defines its own schema; queries are billed in GRT or via a hosted gateway in USD.
  name: The Graph Subgraphs (GraphQL)
  slug: subgraphs
- description: REST API for cross-chain token data (balances, holders, prices, transfers, metadata) with built-in MCP server for AI agents.
  name: The Graph Token API
  slug: token-api
- description: gRPC streaming protocol for parallelized blockchain dataflows backed by Firehose. Substreams power high-throughput indexing pipelines.
  name: The Graph Substreams
  slug: substreams
- description: JSON-RPC admin interface to a self-hosted Graph Node for deploying, listing, and managing subgraphs. Public hosted-service is deprecated; this surface applies to self-managed indexers.
  name: Graph Node Admin JSON-RPC (self-hosted)
  slug: graph-node-rpc
- description: Open-source flat-file extraction layer that powers Substreams. Provides chain-specific gRPC streams of blocks and transactions.
  name: Firehose
  slug: firehose
- baseURL: https://gateway.thegraph.com/api/{apiKey}/subgraphs/id/{subgraphId}
  baseurl_source: declared
  description: The Subgraphs API from The Graph — 2 operation(s) for subgraphs.
  name: The Graph Subgraphs API
  phrasing_intents:
  - id: querySubgraph
    intent: Query a subgraph with an API key in the path
    question: How do I run a GraphQL query against a subgraph when the API key is in the path?
  - id: querySubgraphHeaderAuth
    intent: Query a subgraph with an API key in the header
    question: Can I send the subgraph API key in the Authorization header instead of the path?
  phrasing_ops: 2
  slug: the-graph-subgraphs-api
artifact_total: 17
collections:
- collection_type: open
  name: The Graph Gateway ( GraphQL) Subgraphs API
  slug: open-the-graph-subgraphs-api
- collection_type: open
  name: The Graph Gateway (Subgraphs GraphQL)
  slug: open-the-graph
common:
- group: other
  href: https://artifacts.apis.io/the-graph/capabilities/the-graph-capability-edges.yml
  title: The Graph Business Capability Map
  type: CapabilityMap
  url: capabilities/the-graph-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/the-graph/agentic-access/the-graph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-graph-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/the-graph/security/the-graph-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/the-graph-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/the-graph/security/the-graph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-graph-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/the-graph/authentication/the-graph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-graph-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thegraph
- group: company
  title: ''
  type: Website
  url: https://thegraph.com/
- group: commercial
  href: https://artifacts.apis.io/the-graph/plans/the-graph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-graph-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-graph/rate-limits/the-graph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-graph-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-graph/finops/the-graph-finops.yml
  title: ''
  type: FinOps
  url: finops/the-graph-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://token-api.thegraph.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://thegraph.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/graphprotocol/totalreclaw
created: '2026-05-08'
description: The Graph is a decentralized blockchain data indexing protocol. It exposes Subgraphs (GraphQL APIs over indexed on-chain data), Substreams (parallel streaming dataflows), the Token API (REST/MCP for token data), and supports 80+ chains. Self-hosted Graph Node and Firehose are open-source.
finops:
- has_sources: true
  method: generated
  name: The Graph Finops
  primary_unit: ''
  service_category: Web3
  slug: the-graph-finops
  template: false
graphqls:
- description: Per-subgraph GraphQL endpoints served by the decentralized network of Indexers. Each subgraph defines its own schema; queries are billed in GRT or via a hosted gateway in USD.
  name: The Graph GraphQL API
  slug: the-graph-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-graph.png
layout: provider
modified: '2026-05-08'
name: The Graph
nav: Providers
network: true
overview: 'The Graph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Subgraphs API, and 5 more. Tagged areas include Web3, Indexing, GraphQL, Subgraph, and Multi-Chain.


  The The Graph catalog on APIs.io includes 1 Spectral governance ruleset.


  The Graph''s developer surface includes authentication, engineering blog, and 11 more developer resources.'
plans:
- name: The Graph Plans Pricing
  plan_count: 3
  slug: the-graph-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: The Graph Rate Limits
  slug: the-graph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: The Graph API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: the-graph-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/the-graph/the-graph-2026-06-20T195224.png
security:
- kind: authentication
  name: The Graph Authentication
  slug: the-graph-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: The Graph Domain Security
  slug: the-graph-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: The Graph Vulnerability Disclosure
  slug: the-graph-vulnerability-disclosure
  summary_line: no policy recorded
slug: the-graph
tags:
- Web3
- Indexing
- GraphQL
- Subgraph
- Multi-Chain
- Ethereum
website: https://thegraph.com/
---
