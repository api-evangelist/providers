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
    error_semantics: derived
    event_surface_described: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Hasura Agentic Access
  operation_count: 10
  slug: hasura-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- description: The Hasura Data Delivery Network (DDN) is a metadata-driven API platform that generates instant GraphQL APIs on any data source. It provides queries, mutations, and subscriptions as root-level fields,
  name: Hasura DDN GraphQL API
  slug: hasura-ddn-graphql-api
- description: The Hasura Cloud API provides a GraphQL endpoint at https://data.pro.hasura.io/v1/graphql to programmatically create and manage Hasura Cloud projects, tenants, collaborators, and configurations. Authe
  name: Hasura Cloud API
  slug: hasura-cloud-api
- description: The PromptQL Natural Language API allows interaction with Hasura PromptQL to send natural language messages and receive AI-powered responses with streaming support. It enables accurate AI by continuou
  name: PromptQL Natural Language API
  slug: promptql-natural-language-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Healthz API from Hasura — 1 operation(s) for healthz.
  name: Hasura Healthz API
  phrasing_intents:
  - id: health
    intent: Check the server health
    question: Is the GraphQL server up and responding?
  phrasing_ops: 1
  slug: hasura-healthz-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Hasura Metadata API allows programmatic management of Hasura GraphQL Engine configuration. All requests are POST requests to the /v1/metadata endpoint, supporting operations for managing data sour
  name: Hasura Metadata API
  phrasing_intents:
  - id: metadata
    intent: Manage Hasura metadata
    question: How do I track a table in Hasura?
  phrasing_ops: 1
  slug: hasura-metadata-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Query API from Hasura — 1 operation(s) for query.
  name: Hasura Query API
  phrasing_intents:
  - id: schemaQuery
    intent: Run SQL or manage schema-level operations
    question: How do I run raw SQL against my Hasura database?
  phrasing_ops: 1
  slug: hasura-query-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Source Health API from Hasura — 1 operation(s) for source health.
  name: Hasura Source Health API
  phrasing_intents:
  - id: sourceHealth
    intent: Check health of configured data sources
    question: Are all my configured data sources healthy?
  phrasing_ops: 1
  slug: hasura-source-health-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The V1alpha1 API from Hasura — 2 operation(s) for v1alpha1.
  name: Hasura V1alpha1 API
  phrasing_intents:
  - id: pgDump
    intent: Dump a Postgres source
    question: How do I export the schema and data of a Postgres source?
  - id: getConfig
    intent: Get the server configuration
    question: What server configuration is Hasura running with?
  phrasing_ops: 2
  slug: hasura-v1alpha1-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The V1beta1 API from Hasura — 1 operation(s) for v1beta1.
  name: Hasura V1beta1 API
  phrasing_intents:
  - id: relayGraphql
    intent: Run a Relay-compatible GraphQL query
    question: How do I run a GraphQL query that a Relay client would accept?
  phrasing_ops: 1
  slug: hasura-v1beta1-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Version API from Hasura — 1 operation(s) for version.
  name: Hasura Version API
  phrasing_intents:
  - id: getVersion
    intent: Get the server version
    question: Which version of the Hasura server is running?
  phrasing_ops: 1
  slug: hasura-version-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Graph QL API from Hasura, for graph ql.
  name: Hasura Graph QL API
  phrasing_intents:
  - id: graphql
    intent: Run a GraphQL query or mutation
    question: How do I run a GraphQL query against Hasura?
  - id: explain
    intent: Explain the SQL behind a GraphQL query
    question: How can I see the SQL Hasura generates for a GraphQL query?
  phrasing_ops: 2
  slug: hasura-graph-ql-api
artifact_total: 113
asyncapis:
- description: AsyncAPI definition for Hasura GraphQL Engine real-time subscriptions delivered over WebSocket at the `/v1/graphql` endpoint. Hasura supports two WebSocket subprotocols, negotiated via the `Sec-WebSoc
  name: Hasura GraphQL Subscriptions over WebSocket
  slug: hasura-asyncapi
collections:
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql API
  slug: postman-hasura-graphql-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Healthz API
  slug: postman-hasura-healthz-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Metadata API
  slug: postman-hasura-metadata-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Query API
  slug: postman-hasura-query-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Source Health API
  slug: postman-hasura-source-health-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql V1alpha1 API
  slug: postman-hasura-v1alpha1-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql V1beta1 API
  slug: postman-hasura-v1beta1-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Version API
  slug: postman-hasura-version-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql API
  slug: open-hasura-graphql-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Healthz API
  slug: open-hasura-healthz-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Metadata API
  slug: open-hasura-metadata-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Query API
  slug: open-hasura-query-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Source Health API
  slug: open-hasura-source-health-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql V1alpha1 API
  slug: open-hasura-v1alpha1-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql V1beta1 API
  slug: open-hasura-v1beta1-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Version API
  slug: open-hasura-version-api
- collection_type: open
  name: Hasura GraphQL Engine HTTP APIs
  slug: open-hasura
common:
- group: agent
  href: https://artifacts.apis.io/hasura/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hasura/rules/hasura-rules.yml
  title: ''
  type: Spectral
  url: rules/hasura-rules.yml
- group: design
  href: https://artifacts.apis.io/hasura/rules/hasura-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hasura-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hasura/json-ld/hasura-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hasura-context.jsonld
- group: design
  href: https://artifacts.apis.io/hasura/vocabulary/hasura-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hasura-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/hasura/asyncapi/hasura-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/hasura-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/hasura/data-model/hasura-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hasura-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hasura.io/security
- group: design
  href: https://artifacts.apis.io/hasura/errors/hasura-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hasura-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hasura/conformance/hasura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hasura-conformance.yml
- group: other
  href: https://artifacts.apis.io/hasura/overlays/hasura-graph-ql-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hasura-graph-ql-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hasura/well-known/hasura-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hasura-well-known.yml
- group: other
  href: https://artifacts.apis.io/hasura/hosts/hasura-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hasura-hosts.yml
- group: build
  href: https://artifacts.apis.io/hasura/integrations/hasura-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hasura-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hasura/vendors/hasura-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hasura-vendors.yml
- group: build
  href: https://artifacts.apis.io/hasura/packages/hasura-packages.yml
  title: ''
  type: SDKs
  url: packages/hasura-packages.yml
- group: build
  href: https://artifacts.apis.io/hasura/packages/hasura-packages.yml
  title: ''
  type: Packages
  url: packages/hasura-packages.yml
- group: commercial
  href: https://artifacts.apis.io/hasura/plans/hasura-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hasura-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hasura/rate-limits/hasura-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hasura-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hasura/finops/hasura-finops.yml
  title: ''
  type: FinOps
  url: finops/hasura-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hasura/overview
- group: agent
  href: https://artifacts.apis.io/hasura/agentic-access/hasura-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hasura-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hasura/security/hasura-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hasura-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hasura/security/hasura-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hasura-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hasura/security/hasura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hasura-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hasura/authentication/hasura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hasura-authentication.yml
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/hasura
- group: company
  title: 'Hasura: Meet PromptQL - Reliable AI on your data'
  type: Website
  url: https://hasura.io/
- group: commercial
  title: Pricing that scales with your needs - Hasura
  type: Plans
  url: https://hasura.io/pricing
- group: other
  title: Hasura use cases overview | Hasura GraphQL Docs
  type: UseCases
  url: https://hasura.io/docs/2.0/getting-started/use-case/overview/
- group: auth
  title: Authentication and Authorization Overview | Hasura GraphQL Docs
  type: Authentication
  url: https://hasura.io/docs/2.0/auth/overview/
- group: start
  title: Get started with Hasura Overview | Hasura GraphQL Docs
  type: GettingStarted
  url: https://hasura.io/docs/2.0/getting-started/overview/
- group: start
  title: Get started with Hasura Overview | Hasura GraphQL Docs
  type: GettingStarted
  url: https://hasura.io/docs/2.0/getting-started/overview/
- group: auth
  title: 'Cloud & Enterprise Edition: API Security | Hasura GraphQL Docs'
  type: Security
  url: https://hasura.io/docs/2.0/security/overview/
- group: build
  title: Hasura CLI | Hasura GraphQL Docs
  type: CLI
  url: https://hasura.io/docs/2.0/hasura-cli/overview/
- group: other
  title: Continuous Integration and Continuous Deployment with Hasura Cloud | Hasura GraphQL Docs
  type: CI/CD
  url: https://hasura.io/docs/2.0/cloud-ci-cd/index/
- group: operate
  title: Troubleshooting Hasura GraphQL Engine errors | Hasura GraphQL Docs
  type: Support
  url: https://hasura.io/docs/2.0/get-support/
- group: operate
  title: FAQs | Hasura GraphQL Docs
  type: FAQ
  url: https://hasura.io/docs/2.0/faq/index/
- group: operate
  title: Discord
  type: Discord
  url: https://discord.com/invite/hasura
- group: other
  title: Glossary | Hasura GraphQL Docs
  type: Glossary
  url: https://hasura.io/docs/2.0/glossary/index/
- group: company
  title: 'The Hasura Blog: The latest best from Hasura! - Hasura GraphQL Engine Blog'
  type: Blog
  url: https://hasura.io/blog
- group: commercial
  title: Pricing that scales with your needs - Hasura
  type: Pricing
  url: https://hasura.io/pricing
- group: other
  title: 'Hasura Customers: Case Studies & Community Stories'
  type: Customers
  url: https://hasura.io/customers
- group: learn
  title: Hasura Events | Hasura GraphQL Engine
  type: Webinars
  url: https://hasura.io/events?category=Webinar#wall-section
- group: other
  title: A Comprehensive Guide to GraphQL with Hasura
  type: Hub
  url: https://hasura.io/graphql/
- group: other
  title: Hasura Events | Hasura GraphQL Engine
  type: Events
  url: https://hasura.io/events
- group: other
  title: Hasura Whitepapers
  type: WhitePapers
  url: https://hasura.io/resources
- group: start
  title: Login | Signup - Hasura Cloud
  type: Login
  url: https://cloud.hasura.io/signup
- group: start
  title: Hasura Cloud
  type: Signup
  url: https://cloud.hasura.io/signup/new_user
- group: commercial
  title: 'Hasura, Inc.: Hasura Cloud Terms of Service'
  type: TermsOfService
  url: https://hasura.io/legal/hasura-cloud-terms-of-service
- group: build
  title: Connector Hub | Explore Hasura Features & Integration
  type: Integrations
  url: https://hasura.io/connectors#connectors-list
- group: learn
  title: Fullstack GraphQL Tutorial Series | Learn GraphQL & Hasura
  type: Tutorials
  url: https://hasura.io/learn/
- group: operate
  title: Fullstack GraphQL Tutorial Series | Learn GraphQL & Hasura
  type: FAQ
  url: https://hasura.io/learn/#learn-faq
- group: company
  title: About Hasura
  type: AboutPage
  url: https://hasura.io/about/
- group: operate
  title: Hasura Status
  type: StatusPage
  url: https://status.hasura.io/
- group: operate
  title: Hasura Changelog
  type: ChangeLog
  url: https://hasura.io/changelog
- group: build
  title: Hasura GraphQL Engine GitHub Repository
  type: GitHubRepository
  url: https://github.com/hasura/graphql-engine
- group: build
  title: Hasura GitHub Discussions
  type: GitHubDiscussions
  url: https://github.com/hasura/graphql-engine/discussions
- group: build
  title: Hasura GraphQL Engine Releases
  type: GitHubReleases
  url: https://github.com/hasura/graphql-engine/releases
- group: company
  title: Hasura on Twitter
  type: Twitter
  url: https://twitter.com/hasurahq
- group: company
  title: Hasura on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/hasura/
- group: learn
  title: Hasura on YouTube
  type: YouTube
  url: https://www.youtube.com/channel/UCZo1ciR8pZvdD3Wxp9aSNhQ
- group: other
  title: Hasura on Reddit
  type: Reddit
  url: https://www.reddit.com/r/Hasura/
- group: operate
  title: Hasura on Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/hasura
- group: commercial
  title: Hasura Privacy Policy
  type: PrivacyPolicy
  url: https://hasura.io/legal/hasura-privacy-policy
- group: commercial
  title: Hasura Terms of Use
  type: TermsOfService
  url: https://hasura.io/legal/website-terms-of-use
- group: operate
  title: Contact Hasura
  type: Contact
  url: https://hasura.io/contact-us
- group: operate
  title: Get Help from the Hasura Team
  type: Help
  url: https://hasura.io/help/
- group: operate
  title: Hasura Community
  type: Community
  url: https://hasura.io/community
- group: other
  title: Hasura Data Delivery Network
  type: ProductPage
  url: https://hasura.io/ddn
- group: docs
  title: Hasura v2 API Reference Overview
  type: APIReference
  url: https://hasura.io/docs/2.0/api-reference/overview/
- group: docs
  title: Hasura DDN Documentation
  type: Documentation
  url: https://hasura.io/docs/3.0/index/
- group: other
  title: Hasura User Stories and Case Studies
  type: CaseStudies
  url: https://hasura.io/user-stories/
- group: commercial
  title: Hasura Legal
  type: Legal
  url: https://hasura.io/legal
- group: operate
  title: Hasura Enterprise Edition Release Notes
  type: ReleaseNotes
  url: https://hasura.io/docs/2.0/enterprise/release-notes/
- group: other
  title: Hasura Data API Platform Overview
  type: ProductPage
  url: https://hasura.io/learn-more
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/hasura/promptql-mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://hasura.io/docs/llms.txt
- group: commercial
  href: https://artifacts.apis.io/hasura/terms/hasura-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hasura-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hasura/privacy/hasura-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hasura-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hasura/compliance/hasura-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hasura-compliance.yml
- group: other
  href: https://artifacts.apis.io/hasura/eligibility/hasura-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hasura-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hasura/ai-preferences/hasura-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hasura-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hasura/data-license/hasura-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hasura-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hasura/founder-ops-pack
coverage:
  checked: '2026-12-09'
  detail: Hasura provides API documentation but no publicly accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://hasura.io/docs/2.0/api-reference/overview/
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-06-10T00:00:00.000Z'
description: We've spent years perfecting products that make it effortless to access and use data.PromptQL for AIAccurate AI by continuously learning the unique context of your business.
features:
- name: Build GraphQL APIs
- name: Deploy GraphQL APIs
- name: Run GraphQL APIs
- name: Govern GraphQL APIs
- name: Evolve GraphQL APIs
- name: Scale GraphQL APIs
- name: GraphQL API
- name: Relay API
- name: Nested filtering
- name: Nested aggregations
- name: Nested pagination
- name: Nested sorting
- name: API versioning
- name: Field & entity level
- name: authorization
- name: API requests/month
- name: Concurrent API users
- name: Autoscaling
- name: Zero cold-start
- name: Global Edge network
- name: Intelligent geo routing
- name: DDoS protection
- name: Database connectors
- name: Code connectors
- name: API connectors
- name: Supergraph Explorer
- name: Supergraph Registry
- name: Query Plan
- name: Trace Viewer
- name: Model Usage Statistics
- name: Field Usage Statistics
- name: CI/CD
- name: Breaking change detection
- name: Immutable builds & build URLs
- name: Local development
- name: Self-hosting with
- name: v3 graphql-engine
- name: Schema registry
- name: Schema changelog
- name: Independent subgraph development
- name: Number of supergraph developers
- name: Multi-repo CI/CD
- name: Traces Retention time
- name: API performance metrics
- name: Model Usage Statistics
- name: Field Usage Statistics
- name: Dedicated VPC
- name: Choice of cloud
- name: Choice of Regions
- name: VPC peering
- name: PrivateLink/Private
- name: Service Connect
- name: Private/Internal-only
- name: GraphQL API endpoints
- name: Custom firewall rules
- name: Audit logs
- name: Single sign-on (SSO)
- name: SOC2 Type 2
- name: GDPR Compliance
- name: Data processing agreement
- name: Business associate agreement
- name: HIPAA compliance
- name: Use Cases
- name: GraphQL backend
- name: Data Access Layer
- name: API gateway
finops:
- has_sources: true
  method: derived
  name: Hasura Finops
  primary_unit: active model
  service_category: ''
  slug: hasura-finops
  template: false
graphqls:
- description: The Hasura GraphQL Engine v2 provides instant realtime GraphQL APIs on your data with fine-grained access control. Supports GraphQL queries, mutations, and subscriptions at the /v1/graphql endpoint, a
  name: Hasura GraphQL API
  slug: hasura-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hasura.png
json_schemas:
- name: GraphQLRequest
  property_count: 3
  slug: hasura-graph-qlrequest
- name: GraphQLResponse
  property_count: 3
  slug: hasura-graph-qlresponse
- name: MetadataRequest
  property_count: 3
  slug: hasura-metadata-request
- name: SchemaRequest
  property_count: 2
  slug: hasura-schema-request
jsonld:
- class_count: 4
  name: Hasura Context
  property_count: 9
  slug: hasura-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-08-03'
name: Hasura
nav: Providers
network: true
overview: 'Hasura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Healthz API, Metadata API, Query API, and 8 more. Tagged areas include Data Access, GraphQL, Real-Time, and Artificial Intelligence.


  The Hasura catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Hasura''s developer surface includes authentication, getting-started guide, CLI, support, FAQ, engineering blog, pricing, and 78 more developer resources.'
plans:
- name: Hasura Plans Pricing
  plan_count: 4
  slug: hasura-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Hasura Rate Limits
  slug: hasura-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Hasura — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: hasura-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Hasura API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: hasura-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.7
  coverage:
    artifact_dirs: 45
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 63.1
    developer_ergonomics: 65.7
    discoverability: 57.1
    operational_transparency: 54.8
  previous_composite: 66.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hasura/hasura-2026-06-20T182534.png
security:
- kind: authentication
  name: Hasura Authentication
  slug: hasura-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hasura Domain Security
  slug: hasura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hasura Vulnerability Disclosure
  slug: hasura-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Hasura Trust Center
  slug: hasura-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 1
skills:
- name: graphql
  slug: hasura-graphql
  url: https://artifacts.apis.io/hasura/skills/hasura-graphql.md
slug: hasura
tags:
- Data Access
- GraphQL
- Real-Time
- Artificial Intelligence
website: https://hasura.io/
---
