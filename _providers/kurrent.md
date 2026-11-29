---
access_model:
  confidence: high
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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'The primary protocol for KurrentDB. The published protocol buffer definitions cover the v2 streams service (multi-stream appends, reads), the schema registry service, the secondary index service, and '
  name: KurrentDB gRPC API
  slug: kurrentdb-grpc-api
- baseURL: https://docs.kurrent.io/server/v26.1/http-api/api.html
  baseurl_source: declared
  description: Node administration operations
  name: Kurrent Admin API
  slug: kurrent-admin-api
- baseURL: https://docs.kurrent.io/server/v26.1/http-api/api.html
  baseurl_source: declared
  description: Cluster gossip
  name: Kurrent Gossip API
  slug: kurrent-gossip-api
- baseURL: https://docs.kurrent.io/server/v26.1/http-api/api.html
  baseurl_source: declared
  description: Node information and configuration
  name: Kurrent Info API
  slug: kurrent-info-api
- baseURL: https://docs.kurrent.io/server/v26.1/http-api/api.html
  baseurl_source: declared
  description: Create, manage and query projections
  name: Kurrent Projections API
  slug: kurrent-projections-api
- baseURL: https://docs.kurrent.io/server/v26.1/http-api/api.html
  baseurl_source: declared
  description: Node statistics
  name: Kurrent Statistics API
  slug: kurrent-statistics-api
- baseURL: https://docs.kurrent.io/server/v26.1/http-api/api.html
  baseurl_source: declared
  description: Append to, read from and manage event streams
  name: Kurrent Streams API
  slug: kurrent-streams-api
- baseURL: https://docs.kurrent.io/server/v26.1/http-api/api.html
  baseurl_source: declared
  description: Persistent (competing consumer) subscription management and consumption
  name: Kurrent Subscriptions API
  slug: kurrent-subscriptions-api
- baseURL: https://docs.kurrent.io/server/v26.1/http-api/api.html
  baseurl_source: declared
  description: User account management
  name: Kurrent Users API
  slug: kurrent-users-api
artifact_total: 44
asyncapis:
- description: ''
  name: Kurrent Connectors Webhooks
  slug: kurrent-connectors-webhooks
collections:
- collection_type: postman
  name: KurrentDB HTTP Admin API
  slug: postman-kurrent-admin-api
- collection_type: postman
  name: KurrentDB HTTP Admin Gossip API
  slug: postman-kurrent-gossip-api
- collection_type: postman
  name: KurrentDB HTTP Admin Info API
  slug: postman-kurrent-info-api
- collection_type: postman
  name: KurrentDB HTTP Admin Projections API
  slug: postman-kurrent-projections-api
- collection_type: postman
  name: KurrentDB HTTP Admin Statistics API
  slug: postman-kurrent-statistics-api
- collection_type: postman
  name: KurrentDB HTTP Admin Streams API
  slug: postman-kurrent-streams-api
- collection_type: postman
  name: KurrentDB HTTP Admin Subscriptions API
  slug: postman-kurrent-subscriptions-api
- collection_type: postman
  name: KurrentDB HTTP Admin Users API
  slug: postman-kurrent-users-api
- collection_type: open
  name: KurrentDB HTTP Admin API
  slug: open-kurrent-admin-api
- collection_type: open
  name: KurrentDB HTTP Admin Gossip API
  slug: open-kurrent-gossip-api
- collection_type: open
  name: KurrentDB HTTP Admin Info API
  slug: open-kurrent-info-api
- collection_type: open
  name: KurrentDB HTTP Admin Projections API
  slug: open-kurrent-projections-api
- collection_type: open
  name: KurrentDB HTTP Admin Statistics API
  slug: open-kurrent-statistics-api
- collection_type: open
  name: KurrentDB HTTP Admin Streams API
  slug: open-kurrent-streams-api
- collection_type: open
  name: KurrentDB HTTP Admin Subscriptions API
  slug: open-kurrent-subscriptions-api
- collection_type: open
  name: KurrentDB HTTP Admin Users API
  slug: open-kurrent-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/kurrent/plans/kurrent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kurrent-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://kurrentdb.kurrent.io/rss.xml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kurrent/overview
- group: company
  title: ''
  type: Website
  url: https://www.kurrent.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kurrent.io/dev-center/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kurrent.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kurrent.io/server/v26.1/http-api/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kurrent.io/getting-started/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://eventstore.freshdesk.com/support/login
- group: operate
  title: ''
  type: HelpCenter
  url: https://discuss.kurrent.io/
- group: company
  title: ''
  type: Blog
  url: https://www.kurrent.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kurrent.io/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kurrent-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kurrent.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://identity.eventstore.com/login
- group: start
  title: ''
  type: Login
  url: https://console.kurrent.cloud/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kurrent.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kurrent.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eventstore.cloud/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.kurrent.io/releases
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/Phn9pmCw3t
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Kurrent_io
- group: learn
  title: ''
  type: Training
  url: https://academy.kurrent.io
- group: build
  href: https://artifacts.apis.io/kurrent/packages/kurrent-packages.yml
  title: ''
  type: Packages
  url: packages/kurrent-packages.yml
- group: build
  href: https://artifacts.apis.io/kurrent/packages/kurrent-packages.yml
  title: ''
  type: SDKs
  url: packages/kurrent-packages.yml
- group: build
  href: https://artifacts.apis.io/kurrent/cli/kurrent-cli.yml
  title: ''
  type: CLI
  url: cli/kurrent-cli.yml
- group: agent
  href: https://artifacts.apis.io/kurrent/mcp/kurrent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kurrent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kurrent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kurrent/llms/kurrent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kurrent-llms.txt
- group: agent
  href: https://artifacts.apis.io/kurrent/well-known/kurrent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kurrent-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kurrent/authentication/kurrent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kurrent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kurrent/scopes/kurrent-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kurrent-scopes.yml
- group: design
  href: https://artifacts.apis.io/kurrent/conventions/kurrent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kurrent-conventions.yml
- group: design
  href: https://artifacts.apis.io/kurrent/conventions/kurrent-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kurrent-conventions.yml
- group: design
  href: https://artifacts.apis.io/kurrent/errors/kurrent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kurrent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kurrent/errors/kurrent-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kurrent-error-codes.yml
- group: start
  href: https://artifacts.apis.io/kurrent/sandbox/kurrent-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kurrent-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kurrent/conformance/kurrent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kurrent-conformance.yml
- group: design
  href: https://artifacts.apis.io/kurrent/lifecycle/kurrent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kurrent-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kurrent/lifecycle/kurrent-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kurrent-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kurrent/changelog/kurrent-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kurrent-changelog.yml
- group: design
  href: https://artifacts.apis.io/kurrent/data-model/kurrent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kurrent-data-model.yml
- group: design
  href: https://artifacts.apis.io/kurrent/asyncapi/kurrent-connectors-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kurrent-connectors-webhooks.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kurrent.io/
- group: auth
  href: https://artifacts.apis.io/kurrent/security/kurrent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kurrent-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kurrent/security/kurrent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kurrent-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kurrent/grpc/kurrent-streams.proto
  title: ''
  type: Protobuf
  url: grpc/kurrent-streams.proto
- group: other
  href: https://artifacts.apis.io/kurrent/overlays/kurrent-kurrentdb-http-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kurrent-kurrentdb-http-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/kurrent/openapi/_original/kurrent-kurrentdb-http-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/kurrent-kurrentdb-http-api-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/kurrent/terms/kurrent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kurrent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kurrent/privacy/kurrent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kurrent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kurrent/compliance/kurrent-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kurrent-compliance.yml
- group: other
  href: https://artifacts.apis.io/kurrent/eligibility/kurrent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kurrent-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kurrent/data-license/kurrent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kurrent-data-license.yml
created: '2026-07-17'
description: Kurrent — formerly Event Store Ltd — builds KurrentDB, an event-native database purpose-built to store, process and deliver application state changes as an immutable, append-only log of events. Where a traditional CRUD database overwrites rows and discards the history that produced them, KurrentDB retains every state change as a first-class event, giving applications a complete audit trail, temporal queries and the ability to replay history to rebuild state or seed new read models. The product line spans KurrentDB (open-source and commercial, self-hosted), Kurrent Cloud (managed clusters on AWS, Azure and Google Cloud), Kurrent Enterprise, and Capacitor, a shared memory layer for agentic coding. Developers integrate over a primary gRPC protocol with official client SDKs for .NET, Java, Node.js, Python, Go and Rust, or over the native AtomPub-style HTTP API. Connectors move events in and out of Kafka, MongoDB, Elasticsearch, RabbitMQ, Pulsar, SQL and HTTP endpoints. KurrentDB
  is widely used for event sourcing, CQRS, event-driven microservices, change data capture and, increasingly, as durable memory for AI agents.
finops:
- has_sources: true
  method: derived
  name: Kurrent Finops
  primary_unit: user
  service_category: ''
  slug: kurrent-finops
  template: false
image: https://www.kurrent.io/favicon.ico
layout: provider
mcp_servers:
- description: Official Kurrent MCP server that lets an agent explore data in KurrentDB by reading streams, writing events, and building, creating, updating and testing projections.
  name: KurrentDB
  slug: kurrentdb
modified: '2026-10-06'
name: Kurrent
nav: Providers
network: true
overview: 'Kurrent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Admin API, Gossip API, Info API, and 6 more. Tagged areas include Company, Database, Event Sourcing, Event Streaming, and Event-Driven Architecture.


  The Kurrent catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kurrent''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 47 more developer resources.'
plans:
- name: Kurrent Plans Pricing
  plan_count: 3
  slug: kurrent-plans-pricing
- name: Kurrent Price Estimates
  plan_count: 0
  slug: kurrent-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Kurrent API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 5
  slug: kurrent-rules
scopes:
- name: Kurrent Scopes
  scope_count: 14
  slug: kurrent-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.65
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 79.8
    contract_governance: 18.2
    contract_quality: 21.9
    developer_ergonomics: 86.9
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 55.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kurrent/kurrent-2026-07-25T224337.png
security:
- kind: authentication
  name: Kurrent Authentication
  slug: kurrent-authentication
  summary_line: http/mutualTLS/openIdConnect · 3 schemes
- kind: domain-security
  name: Kurrent Domain Security
  slug: kurrent-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Kurrent Trust Center
  slug: kurrent-trust-center
  summary_line: trust center published
skill_count: 9
skills:
- name: kurrent-append-and-read-stream
  slug: kurrent-append-and-read-stream
- name: kurrent-capacitor-cli
  slug: kurrent-capacitor-cli
- name: kurrent-docs
  slug: kurrent-docs
- name: kurrent-upgrade
  slug: kurrent-kurrent-upgrade
- name: kurrentdb-client-detection
  slug: kurrent-kurrentdb-client-detection
- name: kurrentdb
  slug: kurrent-kurrentdb-coding
- name: kurrentdb-connection
  slug: kurrent-kurrentdb-connection
- name: kurrentdb-server-detection
  slug: kurrent-kurrentdb-server-detection
- name: kurrent-persistent-subscriptions
  slug: kurrent-persistent-subscriptions
slug: kurrent
tags:
- Company
- Database
- Event Sourcing
- Event Streaming
- Event-Driven Architecture
- CQRS
- Data Infrastructure
- Developer Tools
- Cloud
- Open Source
- gRPC
- AI Agents
website: https://www.kurrent.io/
---
