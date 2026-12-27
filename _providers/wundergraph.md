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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: WunderGraph Agentic Access
  operation_count: 38
  slug: wundergraph-agentic-access
  summary_line: 38 operations · 24 acting
api_count: 11
apis:
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Access graph analytics, metrics, and performance data.
  name: WunderGraph Analytics API
  phrasing_intents:
  - id: getAnalytics
    intent: Get analytics for a federated graph
    question: How many requests and errors does my federated graph get?
  phrasing_ops: 1
  slug: wundergraph-analytics-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage API keys for platform authentication.
  name: WunderGraph API Keys API
  phrasing_intents:
  - id: listAPIKeys
    intent: List API keys
    question: Which API keys exist for my organization?
  - id: createAPIKey
    intent: Create an API key
    question: How do I create an API key for the Cosmo Platform API?
  - id: deleteAPIKey
    intent: Delete an API key
    question: How do I revoke an API key by name?
  phrasing_ops: 3
  slug: wundergraph-api-keys-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage feature flags for gradual rollout of graph changes.
  name: WunderGraph Feature Flags API
  phrasing_intents:
  - id: listFeatureFlags
    intent: List feature flags
    question: Which feature flags are enabled in my organization?
  - id: createFeatureFlag
    intent: Create a feature flag
    question: How do I enable a new subgraph for gradual rollout with a feature flag?
  phrasing_ops: 2
  slug: wundergraph-feature-flags-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage feature subgraphs for experimental feature development.
  name: WunderGraph Feature Subgraphs API
  phrasing_intents:
  - id: createFeatureSubgraph
    intent: Create a feature subgraph for gradual rollout
    question: How do I create a feature subgraph based on an existing subgraph?
  phrasing_ops: 1
  slug: wundergraph-feature-subgraphs-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage federated graphs composed from multiple subgraphs using label matchers.
  name: WunderGraph Federated Graphs API
  phrasing_intents:
  - id: listFederatedGraphs
    intent: List federated graphs
    question: Which federated graphs exist in my organization?
  - id: createFederatedGraph
    intent: Create a federated graph
    question: How do I compose a supergraph from labeled subgraphs?
  - id: getFederatedGraph
    intent: Get a federated graph
    question: What label matchers and routing URL does a federated graph use?
  - id: updateFederatedGraph
    intent: Update a federated graph
    question: Can I change the routing URL of an existing federated graph?
  - id: deleteFederatedGraph
    intent: Delete a federated graph
    question: How do I remove a federated graph from the control plane?
  - id: fetchFederatedGraphSDL
    intent: Download a federated graph's SDL
    question: Can I download the composed schema of a federated graph?
  - id: getFederatedGraphChangelog
    intent: View a federated graph's composition changelog
    question: What schema changes has a federated graph had over time?
  - id: moveFederatedGraph
    intent: Move a federated graph to another namespace
    question: How do I move a federated graph to a different namespace?
  phrasing_ops: 8
  slug: wundergraph-federated-graphs-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage monographs - non-federated graphs limited to a single subgraph.
  name: WunderGraph Monographs API
  phrasing_intents:
  - id: listMonographs
    intent: List monographs in a namespace
    question: Which monographs exist in my organization?
  - id: createMonograph
    intent: Create a monograph
    question: How do I add a new non-federated graph to Cosmo?
  - id: updateMonograph
    intent: Update a monograph
    question: How do I change the schema URL of an existing monograph?
  - id: deleteMonograph
    intent: Delete a monograph
    question: How do I remove a monograph from the platform?
  - id: publishMonograph
    intent: Publish a schema to a monograph
    question: How do I publish a new schema for a monograph?
  phrasing_ops: 5
  slug: wundergraph-monographs-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage namespaces for organizing graphs and subgraphs.
  name: WunderGraph Namespaces API
  phrasing_intents:
  - id: listNamespaces
    intent: List organization namespaces
    question: Which namespaces exist in my WunderGraph organization?
  - id: createNamespace
    intent: Create a namespace
    question: How do I create a new namespace to organize federated graphs?
  - id: deleteNamespace
    intent: Delete a namespace and its resources
    question: How do I delete a namespace and everything in it?
  - id: renameNamespace
    intent: Rename a namespace
    question: Can I rename an existing namespace?
  phrasing_ops: 4
  slug: wundergraph-namespaces-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage router configuration and authentication tokens.
  name: WunderGraph Router API
  phrasing_intents:
  - id: composeRouterConfig
    intent: Generate a router config for a federated graph
    question: How do I get the execution configuration a Cosmo Router needs for my federated graph?
  - id: listRouterTokens
    intent: List router tokens for a federated graph
    question: Which router tokens exist for my federated graph?
  - id: createRouterToken
    intent: Create a router token for a federated graph
    question: How do I authenticate a new Cosmo Router instance with the control plane?
  phrasing_ops: 3
  slug: wundergraph-router-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage schema contracts for providing filtered graph views to different consumers.
  name: WunderGraph Schema Contracts API
  phrasing_intents:
  - id: listSchemaContracts
    intent: List schema contracts
    question: Which schema contracts exist for my federated graph?
  - id: createSchemaContract
    intent: Create a schema contract
    question: How do I give a consumer a filtered view of my federated graph?
  phrasing_ops: 2
  slug: wundergraph-schema-contracts-api
- baseURL: https://cosmo-cp.wundergraph.com
  baseurl_source: spec
  description: Manage subgraphs - isolated GraphQL schemas that compose into federated graphs.
  name: WunderGraph Subgraphs API
  phrasing_intents:
  - id: listSubgraphs
    intent: List subgraphs in a namespace
    question: Which subgraphs exist in my organization?
  - id: createSubgraph
    intent: Create a subgraph
    question: How do I add a new subgraph to my federated graph?
  - id: getSubgraph
    intent: Get a subgraph
    question: What routing URL and labels does a subgraph have?
  - id: updateSubgraph
    intent: Update a subgraph's configuration
    question: How do I change a subgraph's routing URL?
  - id: deleteSubgraph
    intent: Delete a subgraph
    question: What happens to federated graphs when I delete a subgraph?
  - id: publishSubgraph
    intent: Publish a subgraph schema
    question: How do I publish a new subgraph schema so federated graphs pick it up?
  - id: checkSubgraph
    intent: Check a subgraph schema for breaking changes
    question: Can I validate a subgraph schema against federated graphs without publishing it?
  - id: fetchSubgraphSDL
    intent: Download a subgraph's latest SDL
    question: Where do I get the latest Schema Definition Language of a subgraph?
  phrasing_ops: 9
  slug: wundergraph-subgraphs-api
- description: The WunderGraph Cosmo GraphQL API provides full lifecycle management of federated GraphQL APIs, including schema registry operations, composition checks, analytics queries, subgraph management, and ro
  name: WunderGraph Cloud GraphQL API
  slug: graphql-api
artifact_total: 83
collections:
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics API
  slug: postman-wundergraph-analytics-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics API Keys API
  slug: postman-wundergraph-api-keys-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics Feature Flags API
  slug: postman-wundergraph-feature-flags-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics Feature Subgraphs API
  slug: postman-wundergraph-feature-subgraphs-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics Federated Graphs API
  slug: postman-wundergraph-federated-graphs-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics Monographs API
  slug: postman-wundergraph-monographs-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics Namespaces API
  slug: postman-wundergraph-namespaces-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics Router API
  slug: postman-wundergraph-router-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics Schema Contracts API
  slug: postman-wundergraph-schema-contracts-api
- collection_type: postman
  name: WunderGraph Cosmo Platform Analytics Subgraphs API
  slug: postman-wundergraph-subgraphs-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics API
  slug: open-wundergraph-analytics-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics API Keys API
  slug: open-wundergraph-api-keys-api
- collection_type: open
  name: WunderGraph Cosmo Platform API
  slug: open-wundergraph-cosmo-platform
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics Feature Flags API
  slug: open-wundergraph-feature-flags-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics Feature Subgraphs API
  slug: open-wundergraph-feature-subgraphs-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics Federated Graphs API
  slug: open-wundergraph-federated-graphs-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics Monographs API
  slug: open-wundergraph-monographs-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics Namespaces API
  slug: open-wundergraph-namespaces-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics Router API
  slug: open-wundergraph-router-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics Schema Contracts API
  slug: open-wundergraph-schema-contracts-api
- collection_type: open
  name: WunderGraph Cosmo Platform Analytics Subgraphs API
  slug: open-wundergraph-subgraphs-api
common:
- group: commercial
  href: https://artifacts.apis.io/wundergraph/plans/wundergraph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wundergraph-plans-pricing.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/wundergraph/cosmo/blob/main/LICENSE
- group: operate
  title: WunderGraph Status
  type: StatusPage
  url: https://status.wundergraph.com/
- group: operate
  title: WunderGraph Cosmo Changelog
  type: ChangeLog
  url: https://github.com/wundergraph/cosmo/releases
- group: design
  title: WunderGraph Cosmo Webhooks
  type: Webhooks
  url: https://cosmo-docs.wundergraph.com/control-plane/webhooks
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wundergraph/overview
- group: agent
  href: https://artifacts.apis.io/wundergraph/agentic-access/wundergraph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wundergraph-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wundergraph/security/wundergraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wundergraph-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wundergraph/authentication/wundergraph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wundergraph-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wundergraph
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/wundergraph
- group: company
  title: 'WunderGraph Cosmo: The Open-Source GraphQL Federation Solution - WunderGraph'
  type: Website
  url: https://wundergraph.com/
- group: commercial
  title: Pricing - WunderGraph
  type: Pricing
  url: https://wundergraph.com/pricing
- group: other
  title: Meet our Customers - WunderGraph
  type: Customers
  url: https://wundergraph.com/customers
- group: company
  title: Blog - WunderGraph
  type: Blog
  url: https://wundergraph.com/blog
- group: learn
  title: Learn GraphQL Federation - WunderGraph
  type: Learning
  url: https://wundergraph.com/learn
- group: other
  title: Architecture - WunderGraph
  type: Architecture
  url: https://cosmo-docs.wundergraph.com/architecture
- group: auth
  title: Security & Compliance - WunderGraph
  type: Security
  url: https://cosmo-docs.wundergraph.com/security-and-compliance
- group: auth
  title: Security & Compliance - WunderGraph
  type: Compliance
  url: https://cosmo-docs.wundergraph.com/security-and-compliance
- group: learn
  title: Tutorial - WunderGraph
  type: Tutorials
  url: https://cosmo-docs.wundergraph.com/tutorial
- group: build
  title: Cosmo CLI - WunderGraph
  type: CLI
  url: https://cosmo-docs.wundergraph.com/cli/intro
- group: start
  title: none
  type: Login
  url: https://cosmo.wundergraph.com/login
- group: commercial
  title: WunderGraph, Inc. Website Privacy Policy - WunderGraph
  type: PrivacyPolicy
  url: https://wundergraph.com/privacy-policy
- group: auth
  title: Trust Center
  type: Trust
  url: https://trust.wundergraph.com/
- group: operate
  title: Talk to GraphQL Federation Experts - WunderGraph
  type: Support
  url: https://wundergraph.com/contact/sales
- group: docs
  title: WunderGraph Cosmo Documentation
  type: Documentation
  url: https://cosmo-docs.wundergraph.com/overview
- group: start
  title: WunderGraph Cosmo Cloud Onboarding
  type: GettingStarted
  url: https://cosmo-docs.wundergraph.com/getting-started/cosmo-cloud-onboarding
- group: commercial
  title: WunderGraph Cosmo Managed Service Terms of Use
  type: TermsOfService
  url: https://wundergraph.com/cosmo-managed-service-terms
- group: build
  title: WunderGraph Cosmo
  type: GitHubRepository
  url: https://github.com/wundergraph/cosmo
- group: build
  title: WunderGraph Cosmo Federation Demos
  type: Examples
  url: https://github.com/wundergraph/cosmo-federation-demos
- group: agent
  href: https://artifacts.apis.io/wundergraph/mcp/wundergraph-mcp.yml
  title: MCP Server
  type: MCPServer
  url: mcp/wundergraph-mcp.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wundergraph/graphql-federation-skill
- group: agent
  title: ''
  type: LlmsText
  url: https://cosmo-docs.wundergraph.com/llms.txt
- group: other
  href: https://artifacts.apis.io/wundergraph/grpc/wundergraph-platform.proto
  title: ''
  type: Protobuf
  url: grpc/wundergraph-platform.proto
- group: other
  href: https://artifacts.apis.io/wundergraph/grpc/wundergraph-protobuf.yml
  title: ''
  type: gRPC
  url: grpc/wundergraph-protobuf.yml
- group: auth
  href: https://artifacts.apis.io/wundergraph/security/wundergraph-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wundergraph-cloud-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wundergraph/plans/wundergraph-cloud-plans.md
  title: ''
  type: Plans
  url: plans/wundergraph-cloud-plans.md
- group: operate
  href: https://artifacts.apis.io/wundergraph/rate-limits/wundergraph-cloud-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/wundergraph-cloud-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/wundergraph/finops/wundergraph-cloud-finops.md
  title: ''
  type: FinOps
  url: finops/wundergraph-cloud-finops.md
- group: build
  title: ''
  type: SDK
  url: https://cosmo-docs.wundergraph.com/connect-rpc/produce-generate-distribute-sdks
- group: commercial
  href: https://artifacts.apis.io/wundergraph/terms/wundergraph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wundergraph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wundergraph/privacy/wundergraph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wundergraph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wundergraph/compliance/wundergraph-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wundergraph-compliance.yml
- group: other
  href: https://artifacts.apis.io/wundergraph/eligibility/wundergraph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wundergraph-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wundergraph/data-license/wundergraph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wundergraph-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wundergraph/cosmo-connect-skill
created: '2025-06-05T00:00:00.000Z'
description: Full Lifecycle API Management for (Federated) GraphQL. Schema Registry, composition checks, analytics, metrics, tracing and routing. Deploy 100% on-prem or use our Managed Service. Apache 2.0 licensed, no vendor-lock.
features:
- name: Advanced Request Tracing
- name: Analytics, Metrics & Tracing
- name: API Gateway
- name: Audit Log
- name: Authentication & Authorization
- name: AWS Lambda Router
- name: Breaking Change Detection
- name: Cache Warmer
- name: Composition Checks
- name: Compositions
- name: Event Driven Federated Subscriptions (Edfs)
- name: Feature Flags
- name: Graph Access Control
- name: Graphql Federation V1 & V2
- name: Graphql Router / Gateway
- name: Graphql Subscriptions for Federation
- name: Managed Service
- name: Mcp Gateway
- name: Oidc
- name: Opentelemetry & Distributed Tracing
- name: Persisted Operations
- name: Pull-Request-Based Schema Workflows
- name: Rbac
- name: Schema Change Notifications
- name: Schema Contracts
- name: Schema Registry
- name: Schema Usage Reporting
finops:
- has_sources: true
  method: derived
  name: WunderGraph Finops
  primary_unit: subscription
  service_category: ''
  slug: wundergraph-finops
  template: false
graphqls:
- description: The WunderGraph Cosmo Platform API provides programmatic access to manage federated GraphQL architectures at scale. It powers the Cosmo CLI (wgc) and Cosmo Studio, enabling management of federated gra
  name: WunderGraph GraphQL API
  slug: wundergraph-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wundergraph.png
json_schemas:
- name: WunderGraph Cosmo API Key
  property_count: 5
  slug: api-key
- name: WunderGraph Cosmo Changelog Entry
  property_count: 6
  slug: changelog-entry
- name: WunderGraph Cosmo Feature Flag
  property_count: 8
  slug: feature-flag
- name: WunderGraph Cosmo Federated Graph
  property_count: 11
  slug: federated-graph
- name: WunderGraph Cosmo Monograph
  property_count: 9
  slug: monograph
- name: WunderGraph Cosmo Namespace
  property_count: 3
  slug: namespace
- name: WunderGraph Cosmo Operation Response
  property_count: 2
  slug: operation-response
- name: WunderGraph Cosmo Router Token
  property_count: 4
  slug: router-token
- name: WunderGraph Cosmo Schema Contract
  property_count: 9
  slug: schema-contract
- name: WunderGraph Cosmo Subgraph
  property_count: 11
  slug: subgraph
jsonld:
- class_count: 0
  name: Wundergraph Context
  property_count: 10
  slug: wundergraph-context
layout: provider
mcp_servers:
- description: 'WunderGraph ships MCP as a first-class product surface, in two distinct forms: a Cosmo MCP Server that puts the Cosmo control plane into an AI-enabled IDE, and an MCP Gateway built into the Cosmo Rout'
  name: MCP Server
  slug: mcp-server
modified: '2026-08-14'
name: WunderGraph
nav: Providers
network: true
overview: 'WunderGraph is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Analytics API, API Keys API, Feature Flags API, and 8 more. Tagged areas include Federation, GraphQL, Management, Schema Registry, and API Gateway.


  The WunderGraph catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WunderGraph''s developer surface includes changelog, authentication, pricing, engineering blog, CLI, support, documentation, and 39 more developer resources.'
plans:
- name: WunderGraph Plans Pricing
  plan_count: 4
  slug: wundergraph-plans-pricing
- name: WunderGraph Price Estimates
  plan_count: 0
  slug: wundergraph-price-estimates
random_paper: 31
rate_limits:
- limit_count: 5
  name: WunderGraph Rate Limits
  slug: wundergraph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WunderGraph — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wundergraph-jsonschema-spectral-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.85
  coverage:
    artifact_dirs: 34
    catalog_earned: 73.3
    catalog_earned_first_party: 12.0
    catalog_gap: 41.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 9.8
    contract_quality: 32.1
    developer_ergonomics: 63.3
    discoverability: 68.3
    operational_transparency: 61.9
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wundergraph/wundergraph-2026-06-20T201655.png
security:
- kind: authentication
  name: WunderGraph Authentication
  slug: wundergraph-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WunderGraph Cloud Domain Security
  slug: wundergraph-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: domain-security
  name: WunderGraph Domain Security
  slug: wundergraph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: graphql-federation
  slug: graphql-federation
slug: wundergraph
tags:
- Federation
- GraphQL
- Management
- Schema Registry
- API Gateway
- Observability
- Agents
- Developer Tools
use_cases:
- name: GraphQL Federation
website: https://wundergraph.com/
---
