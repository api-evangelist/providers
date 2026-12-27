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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Encore Agentic Access
  operation_count: 10
  slug: encore-dev-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 2
apis:
- description: Encore's Infrastructure from Code API lets developers declare cloud infrastructure resources — PostgreSQL databases, Pub/Sub topics and subscriptions, object storage buckets, cron jobs, caches, and se
  name: Encore Infrastructure API
  slug: encore-infrastructure-api
- description: Encore captures distributed traces, structured logs, and runtime metrics automatically from every api(), database query, Pub/Sub publish, cron tick, and outbound HTTP call. The local Development Dashb
  name: Encore Observability API
  slug: encore-observability-api
- description: Encore ships a built-in Model Context Protocol server (`encore mcp start` for SSE, `encore mcp run` for stdio) that exposes the live Encore application — services, middleware, auth handlers, databases
  name: Encore MCP Server
  slug: encore-mcp-server
- baseURL: https://api.encore.cloud/v1
  baseurl_source: spec
  description: The Apps API from Encore — 5 operation(s) for apps.
  name: Encore Apps API
  phrasing_intents:
  - id: listApps
    intent: List my Encore applications
    question: Which Encore applications do I have access to?
  - id: listEnvironments
    intent: List an application's environments
    question: What development, preview, staging and production environments exist for an app?
  - id: listDeployments
    intent: List deployments of an environment
    question: Which deployments have been made to an environment?
  - id: createDeployment
    intent: Deploy a commit to an environment
    question: How do I deploy a Git commit to preview or production?
  - id: listSecrets
    intent: List secret names of an app
    question: Which secret names are declared in my Encore app?
  - id: setSecret
    intent: Set a secret value for an environment
    question: How do I set a secret value for a specific environment?
  - id: queryTraces
    intent: Query distributed traces
    question: Can I query distributed traces captured by Encore Cloud?
  phrasing_ops: 7
  slug: encore-dev-apps-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Encore API from Encore — 2 operation(s) for encore.
  name: Encore API
  phrasing_intents:
  - id: healthCheck
    intent: Check the application's liveness
    question: Is my Encore application alive and responding?
  - id: getAppMetadata
    intent: List the application's services and endpoints
    question: Which services, endpoints, databases and cron jobs does my Encore app expose?
  phrasing_ops: 2
  slug: encore-dev-encore-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Encore Framework API API from Encore — 1 operation(s) for encore framework api.
  name: Encore Framework API
  phrasing_intents:
  - id: invokeEndpointGet
    intent: Invoke an Encore endpoint
    question: How do I call an Encore API endpoint from a browser or another service?
  phrasing_ops: 1
  slug: encore-dev-encore-framework-api-api
artifact_total: 49
collections:
- collection_type: postman
  name: Encore Framework Apps API
  slug: postman-encore-dev-apps-api
- collection_type: postman
  name: Framework Apps Encore API
  slug: postman-encore-dev-encore-api
- collection_type: postman
  name: Encore Framework Apps Encore Framework API API
  slug: postman-encore-dev-encore-framework-api-api
- collection_type: open
  name: Encore Framework Apps API
  slug: open-encore-dev-apps-api
- collection_type: open
  name: Framework Apps Encore API
  slug: open-encore-dev-encore-api
- collection_type: open
  name: Encore Framework Apps Encore Framework API API
  slug: open-encore-dev-encore-framework-api-api
- collection_type: open
  name: Encore Framework API
  slug: open-encore-framework
- collection_type: open
  name: Encore Cloud Platform API
  slug: open-encore-platform
common:
- group: other
  href: https://artifacts.apis.io/encore-dev/capabilities/encore-dev-capability-edges.yml
  title: Encore Business Capability Map
  type: CapabilityMap
  url: capabilities/encore-dev-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.encore.dev/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/encore/overview
- group: agent
  href: https://artifacts.apis.io/encore-dev/agentic-access/encore-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/encore-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/encore-dev/security/encore-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/encore-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/encore-dev/security/encore-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encore-dev-domain-security.yml
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/encoredev
- group: build
  title: Encore Framework Repository
  type: SourceCode
  url: https://github.com/encoredev/encore
- group: build
  title: Encore Examples Repository
  type: SourceCode
  url: https://github.com/encoredev/examples
- group: build
  title: Encore Runtime API Contract
  type: SourceCode
  url: https://github.com/encoredev/encore.dev
- group: docs
  title: ''
  type: Documentation
  url: https://encore.dev/docs
- group: docs
  title: Encore.ts Documentation
  type: Documentation
  url: https://encore.dev/docs/ts
- group: docs
  title: Encore.go Documentation
  type: Documentation
  url: https://encore.dev/docs/go
- group: start
  title: TypeScript Quick Start
  type: GettingStarted
  url: https://encore.dev/docs/ts/quick-start
- group: start
  title: Go Quick Start
  type: GettingStarted
  url: https://encore.dev/docs/go/quick-start
- group: start
  title: Encore Cloud Portal
  type: Portal
  url: https://encore.cloud
- group: commercial
  title: Encore Cloud Pricing
  type: Pricing
  url: https://encore.cloud/pricing
- group: company
  title: Encore Engineering Blog
  type: Blog
  url: https://encore.dev/blog
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://encore.dev/changelog
- group: operate
  title: Encore Cloud Status
  type: StatusPage
  url: https://status.encore.cloud
- group: operate
  title: Encore Discord Community
  type: Community
  url: https://encore.dev/discord
- group: docs
  title: MCP Server
  type: Documentation
  url: https://encore.dev/docs/ts/cli/mcp
- group: docs
  title: AI Integration Guide
  type: Documentation
  url: https://encore.dev/docs/ts/ai-integration
- group: docs
  title: Distributed Tracing
  type: Documentation
  url: https://encore.dev/docs/ts/observability/tracing
- group: docs
  title: Local Development Dashboard
  type: Documentation
  url: https://encore.dev/docs/ts/observability/dev-dash
- group: docs
  title: Databases (PostgreSQL)
  type: Documentation
  url: https://encore.dev/docs/ts/primitives/databases
- group: docs
  title: Pub/Sub
  type: Documentation
  url: https://encore.dev/docs/ts/primitives/pubsub
- group: docs
  title: Cron Jobs
  type: Documentation
  url: https://encore.dev/docs/ts/primitives/cron-jobs
- group: docs
  title: Object Storage
  type: Documentation
  url: https://encore.dev/docs/ts/primitives/object-storage
- group: docs
  title: Secrets
  type: Documentation
  url: https://encore.dev/docs/ts/primitives/secrets
- group: docs
  title: Authentication
  type: Documentation
  url: https://encore.dev/docs/ts/develop/auth
- group: docs
  title: Middleware
  type: Documentation
  url: https://encore.dev/docs/ts/develop/middleware
- group: docs
  title: Streaming APIs (WebSockets)
  type: Documentation
  url: https://encore.dev/docs/ts/develop/streaming-apis
- group: build
  title: Encore CLI Reference
  type: SDKs
  url: https://encore.dev/docs/ts/cli/cli-reference
- group: build
  title: Generated Client SDKs (TypeScript, Go, JavaScript)
  type: SDKs
  url: https://encore.dev/docs/ts/develop/client-generation
- group: docs
  title: Auto-Generated API Documentation
  type: Documentation
  url: https://encore.dev/docs/ts/develop/api-docs
- group: build
  title: Homebrew Tap
  type: SDKs
  url: https://github.com/encoredev/homebrew-tap
- group: docs
  title: Use Cases
  type: Documentation
  url: https://encore.dev/use-cases
- group: commercial
  href: https://artifacts.apis.io/encore-dev/plans/encore-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/encore-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/encore-dev/rate-limits/encore-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/encore-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/encore-dev/finops/encore-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/encore-dev-finops.yml
- group: design
  href: https://artifacts.apis.io/encore-dev/vocabulary/encore-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/encore-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/encore-dev/rules/encore-dev-rules.yml
  title: ''
  type: SpectralRules
  url: rules/encore-dev-rules.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/encoredev/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/encoredev/skills-v1
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/encoredev/skills-beta
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/encoredev/cursor-plugin
created: '2026-05-24T00:00:00.000Z'
description: Encore is a backend application framework and developer cloud that lets engineering teams build type-safe distributed systems in TypeScript (Encore.ts) and Go (Encore.go) using declarative Infrastructure from Code. Developers describe APIs, databases, Pub/Sub, object storage, caches, cron jobs, and secrets as typed code primitives; the framework provisions matching infrastructure locally with no Docker Compose, and Encore Cloud provisions equivalent managed resources in the customer's own AWS or GCP account. The platform ships built-in distributed tracing, a local development dashboard, auto-generated API docs and client SDKs, a Model Context Protocol server for AI agents, preview environments per pull request, and CI/CD — positioning Encore as an opinionated alternative to PaaS and a productivity layer on top of hyperscaler infrastructure.
features:
- Encore.ts — TypeScript backend framework with zero npm dependencies, claimed 9x faster than Express.js and 3x faster than ElysiaJS and Hono via a Rust runtime
- Encore.go — Go backend framework with type-safe APIs declared via //encore:api annotations
- Infrastructure from Code (IfC) — declare PostgreSQL, Pub/Sub, object storage, caches, cron jobs, and secrets as typed code primitives
- Automatic local development environment with Docker-free database, Pub/Sub, and bucket provisioning
- Local Development Dashboard with distributed tracing, API explorer, service catalog, database explorer, and architecture flow diagrams
- Type-safe service-to-service calls with automatic service discovery and network plumbing
- Auto-generated client SDKs in TypeScript, Go, and JavaScript from the backend source
- Auto-generated API documentation and service catalog kept in sync with source
- Raw endpoints (api.raw) for webhooks and low-level HTTP, plus streaming endpoints for WebSockets
- Built-in authentication primitives and pluggable auth handlers (Clerk, Auth0, Firebase, Ory)
- Built-in middleware, request validation, and response shaping derived from TypeScript interfaces / Go structs
- Encore MCP Server exposing services, traces, metrics, source, and docs to AI agents
- '`encore run`, `encore build docker`, and `git push encore` for local, container, and managed deployments'
- Write-once / deploy-anywhere — same code runs locally, on AWS, on GCP, or self-hosted via Docker export
- Encore Cloud preview environments per pull request, automatic infra provisioning, and CI/CD
- Multi-cloud production deployments on AWS (RDS, SQS, SNS, S3) and GCP (Cloud SQL, Pub/Sub, GCS)
- Distributed tracing with 1M events/month free, 20M/month on Pro, forwarding to Datadog, Grafana, and Sentry
- SOC 2 compliance assistance and custom RBAC on Enterprise
- Open-source MPL-2.0 framework with ~12,000 GitHub stars and active v1.57.x release cadence
- Python support on the roadmap
finops:
- has_sources: true
  method: derived
  name: Encore Finops
  primary_unit: member
  service_category: ''
  slug: encore-dev-finops
  template: false
image: https://encore.dev/assets/branding/icon.svg
json_schemas:
- name: Encore API Endpoint
  property_count: 11
  slug: encore-api-endpoint
- name: Encore Infrastructure Resource
  property_count: 5
  slug: encore-infrastructure-resource
- name: Encore Service
  property_count: 8
  slug: encore-service
- name: Encore Trace Event
  property_count: 11
  slug: encore-trace-event
jsonld:
- class_count: 31
  name: Encore Dev Context
  property_count: 5
  slug: encore-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.encore.dev over HTTP.
  name: Encore MCP Server
  slug: encore-dev
modified: '2026-09-16'
name: Encore
nav: Providers
network: true
overview: 'Encore publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Apps API, Framework API, and 4 more. Tagged areas include Backend, Framework, Cloud, TypeScript, and Go.


  The Encore catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Encore''s developer surface includes documentation, getting-started guide, developer portal, pricing, engineering blog, changelog, and 41 more developer resources.'
plans:
- name: Encore Plans Pricing
  plan_count: 3
  slug: encore-dev-plans-pricing
- name: Encore Price Estimates
  plan_count: 0
  slug: encore-dev-price-estimates
random_paper: 0
rate_limits:
- limit_count: 9
  name: Encore Rate Limits
  slug: encore-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Encore — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: encore-dev-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Encore API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 2
  slug: encore-dev-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.9
  coverage:
    artifact_dirs: 26
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 27.3
    contract_quality: 61.9
    developer_ergonomics: 60.9
    discoverability: 66.7
    operational_transparency: 50.0
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/encore-dev/encore-dev-2026-06-20T180721.png
security:
- kind: domain-security
  name: Encore Domain Security
  slug: encore-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Encore Vulnerability Disclosure
  slug: encore-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: encore-dev
tags:
- Backend
- Framework
- Cloud
- TypeScript
- Go
- Developer Tools
- Infrastructure from Code
- Microservices
- Observability
- Multi-Cloud
website: https://www.encore.dev/
---
