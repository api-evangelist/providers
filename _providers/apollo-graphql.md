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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: Whether your team is new to GraphQL, or seasoned experts, learn why Apollo is the fastest and safest way to build and scale your APIs.
  name: Apollo GraphQL
  slug: apollo-graphql
- description: The GraphOS Platform API enables programmatic management of Apollo GraphOS, including publishing schemas, running schema checks, managing proposals, handling API keys, and accessing operation and fiel
  name: Apollo GraphOS Platform API
  slug: apollo-graphos-platform-api
- description: Apollo Server is an open-source, spec-compliant GraphQL server compatible with any GraphQL client. It is the recommended way to build a production-ready, self-documenting GraphQL API that can use data
  name: Apollo Server
  slug: apollo-server
- description: Apollo Client is a comprehensive state management library for JavaScript and TypeScript applications. It is the industry-leading GraphQL client for React, Vue, Angular, and more, with powerful caching
  name: Apollo Client (Web)
  slug: apollo-client-web
- description: Apollo iOS is a Swift-first, open-source GraphQL client for native iOS applications. It executes queries and mutations using a GraphQL server and returns results as operation-specific Swift types, wit
  name: Apollo Client (iOS)
  slug: apollo-client-ios
- description: 'Apollo Kotlin is a strongly-typed, caching GraphQL client for the JVM, Android, and Kotlin multiplatform. It generates Kotlin models for GraphQL operations and executes them against a GraphQL server, '
  name: Apollo Client (Kotlin)
  slug: apollo-client-kotlin
- description: Apollo Router is a high-performance graph router written in Rust for running federated supergraphs using Apollo Federation 2. It serves as the execution engine for graph-based API orchestration, sitti
  name: Apollo Router
  slug: apollo-router
- description: Apollo Connectors simplify REST API orchestration in graphs, replacing unmaintainable procedural code with scalable, declarative schema directives. They provide a declarative language for connecting R
  name: Apollo Connectors
  slug: apollo-connectors
- description: Rover is the command-line interface for managing and maintaining graphs with Apollo GraphOS. It supports publishing subgraph schemas, running a supergraph router locally, fetching schemas via introspe
  name: Rover CLI
  slug: rover-cli
- description: Apollo Federation enables declarative composition of multiple APIs into a single federated GraphQL API. It serves as an API orchestration layer where clients make a single GraphQL request and the rout
  name: Apollo Federation
  slug: apollo-federation
- description: Apollo MCP Server provides Model Context Protocol integration for Apollo GraphQL, enabling AI agents and large language models to interact with GraphQL APIs through the MCP standard.
  name: Apollo MCP Server
  slug: apollo-mcp-server
- baseURL: https://auth.apollographql.com
  baseurl_source: declared
  description: Apollo GraphQL API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Apollo GraphQL API
  slug: apollo-graphql-api
artifact_total: 68
common:
- group: design
  href: https://artifacts.apis.io/apollo-graphql/rules/apollo-graphql-rules.yml
  title: ''
  type: Spectral
  url: rules/apollo-graphql-rules.yml
- group: design
  href: https://artifacts.apis.io/apollo-graphql/rules/apollo-federation-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apollo-federation-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apollo-graphql/json-ld/apollo-graphql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apollo-graphql-context.jsonld
- group: design
  href: https://artifacts.apis.io/apollo-graphql/vocabulary/apollo-graphql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apollo-graphql-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apollo-graphql/data-model/apollo-graphql-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apollo-graphql-data-model.yml
- group: operate
  href: https://artifacts.apis.io/apollo-graphql/changelog/apollo-graphql-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apollo-graphql-changelog.yml
- group: auth
  href: https://artifacts.apis.io/apollo-graphql/authentication/apollo-graphql-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apollo-graphql-authentication.yml
- group: design
  href: https://artifacts.apis.io/apollo-graphql/conformance/apollo-graphql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apollo-graphql-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apollo-graphql/llms/apollo-graphql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apollo-graphql-llms.txt
- group: other
  href: https://artifacts.apis.io/apollo-graphql/hosts/apollo-graphql-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apollo-graphql-hosts.yml
- group: build
  href: https://artifacts.apis.io/apollo-graphql/integrations/apollo-graphql-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apollo-graphql-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apollo-graphql/vendors/apollo-graphql-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apollo-graphql-vendors.yml
- group: build
  href: https://artifacts.apis.io/apollo-graphql/packages/apollo-graphql-packages.yml
  title: ''
  type: SDKs
  url: packages/apollo-graphql-packages.yml
- group: build
  href: https://artifacts.apis.io/apollo-graphql/packages/apollo-graphql-packages.yml
  title: ''
  type: Packages
  url: packages/apollo-graphql-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.apollographql.com/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.apollographql.com/developers
- group: commercial
  href: https://artifacts.apis.io/apollo-graphql/plans/apollo-graphql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apollo-graphql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apollo-graphql/rate-limits/apollo-graphql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apollo-graphql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apollo-graphql/finops/apollo-graphql-finops.yml
  title: ''
  type: FinOps
  url: finops/apollo-graphql-finops.yml
- group: auth
  href: https://artifacts.apis.io/apollo-graphql/security/apollo-graphql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apollo-graphql-domain-security.yml
- group: company
  title: Streamlining APIs, Databases, & Microservices | Apollo GraphQL
  type: Website
  url: https://www.apollographql.com/
- group: commercial
  title: Apollo Pricing and Plans for GraphOS GraphQL Platform
  type: Pricing
  url: https://www.apollographql.com/pricing
- group: docs
  title: Documentation - Apollo GraphQL Docs
  type: Documentation
  url: https://www.apollographql.com/docs
- group: learn
  title: Learn with our GraphQL Tutorials, Examples, and Training - GraphQL Tutorials
  type: Tutorials
  url: https://www.apollographql.com/tutorials/
- group: auth
  title: Learn with our GraphQL Tutorials, Examples, and Training - GraphQL Tutorials
  type: Certifications
  url: https://www.apollographql.com/tutorials/#certifications
- group: company
  title: Apollo GraphQL Blog  latest insights and news on API and GraphQL solutions
  type: Blog
  url: https://www.apollographql.com/blog
- group: other
  title: Apollo Developer Hub
  type: Hub
  url: https://www.apollographql.com/developers
- group: operate
  title: Apollo Community - Apollo GraphQL community
  type: Forums
  url: https://community.apollographql.com/
- group: operate
  title: Enterprise Support
  type: Support
  url: https://www.apollographql.com/enterprise/support
- group: other
  title: Apollo GraphQL Professional Services
  type: ProfessionalServices
  url: https://www.apollographql.com/professional-services
- group: other
  title: Apollo GraphQL Events
  type: Events
  url: https://www.apollographql.com/events
- group: other
  title: Resources Hub | Apollo GraphQL
  type: Resources
  url: https://www.apollographql.com/resources
- group: other
  title: 'Customer Stories: Real Impact with Apollo GraphQL'
  type: Customers
  url: https://www.apollographql.com/customers
- group: auth
  title: 'Trust @ Apollo: Build & Scale GraphQL Safely: Tech Talks, Best Practices & More'
  type: Trust
  url: https://www.apollographql.com/trust
- group: company
  title: Apollo GraphQL Partners
  type: Partners
  url: https://www.apollographql.com/partners
- group: operate
  title: Apollo Support
  type: Support
  url: https://support.apollographql.com/
- group: start
  title: Studio
  type: Signup
  url: https://studio.apollographql.com/signup
- group: start
  title: Studio
  type: Login
  url: https://studio.apollographql.com/login?from=%2Fwelcome
- group: company
  title: Apollo GraphQL Leadership Team
  type: AboutPage
  url: https://www.apollographql.com/leadership
- group: company
  title: Careers at Apollo GraphQL
  type: Careers
  url: https://www.apollographql.com/careers
- group: company
  title: Apollo GraphQL Newsroom
  type: News
  url: https://www.apollographql.com/newsroom
- group: operate
  title: Contact Apollo GraphQL Sales
  type: Contact
  url: https://www.apollographql.com/contact-sales
- group: operate
  title: Apollo GraphQL Help Center
  type: HelpCenter
  url: https://www.apollographql.com/help-center
- group: commercial
  title: Apollo GraphQL Privacy Policy
  type: PrivacyPolicy
  url: https://www.apollographql.com/privacy-policy
- group: commercial
  title: Apollo GraphQL Website Terms of Service
  type: TermsOfService
  url: https://www.apollographql.com/Apollo-Website-Terms-of-Service.pdf
- group: commercial
  title: Apollo GraphQL Legal and Privacy Resources
  type: Legal
  url: https://www.apollographql.com/trust/legal-and-privacy
- group: auth
  title: Apollo GraphQL Security and Compliance
  type: Security
  url: https://www.apollographql.com/trust/compliance-and-security
- group: commercial
  title: GraphOS Data Privacy and Compliance
  type: DataPrivacy
  url: https://www.apollographql.com/trust/graphos-data-privacy-and-compliance
- group: operate
  title: Apollo GraphQL System Status
  type: StatusPage
  url: https://status.apollographql.com/
- group: operate
  title: Apollo Product Changelogs
  type: ChangeLog
  url: https://www.apollographql.com/docs/graphos/resources/changelog
- group: other
  title: Why Apollo GraphQL
  type: WhyChooseUs
  url: https://www.apollographql.com/why-apollo
- group: other
  title: Apollo GraphOS Platform
  type: Platform
  url: https://www.apollographql.com/graphos
- group: start
  title: Apollo GraphOS Quickstart
  type: GettingStarted
  url: https://www.apollographql.com/docs/quickstart
- group: operate
  title: Apollo IDE Support for VS Code and JetBrains
  type: IDESupport
  url: https://www.apollographql.com/docs/ide-support
- group: build
  title: Apollo GraphQL GitHub Organization
  type: GitHubOrganization
  url: https://github.com/apollographql
- group: company
  title: Apollo GraphQL on Twitter
  type: Twitter
  url: https://twitter.com/apollographql
- group: company
  title: Apollo GraphQL on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/apollo-graphql
- group: learn
  title: Apollo GraphQL on YouTube
  type: YouTube
  url: https://www.youtube.com/c/ApolloGraphQL
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/apollographql/apollo-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apollographql/skills
- group: docs
  href: https://artifacts.apis.io/apollo-graphql/graphql/apollo-graphql-graphos.graphql
  title: ''
  type: GraphQL
  url: graphql/apollo-graphql-graphos.graphql
- group: agent
  href: https://artifacts.apis.io/apollo-graphql/mcp/apollo-graphql-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apollo-graphql-mcp.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://www.apollographql.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/apollo-graphql/well-known/apollo-graphql-api-catalog.json
  title: ''
  type: WellKnown
  url: well-known/apollo-graphql-api-catalog.json
- group: other
  href: https://artifacts.apis.io/apollo-graphql/well-known/apollo-graphql-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/apollo-graphql-api-catalog.json
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/apollo-graph_stock/
- group: commercial
  href: https://artifacts.apis.io/apollo-graphql/terms/apollo-graphql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apollo-graphql-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apollo-graphql/privacy/apollo-graphql-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apollo-graphql-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apollo-graphql/compliance/apollo-graphql-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apollo-graphql-compliance.yml
- group: other
  href: https://artifacts.apis.io/apollo-graphql/eligibility/apollo-graphql-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apollo-graphql-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apollo-graphql/ai-preferences/apollo-graphql-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apollo-graphql-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apollo-graphql/data-license/apollo-graphql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apollo-graphql-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apollographql/connect-migrate
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apollographql/graphos-factory
coverage:
  checked: '2026-12-07'
  detail: Apollo GraphQL documentation pages are heavily JavaScript-rendered, preventing machine-readable contract extraction.
  evidence:
  - status: 200
    url: https://www.apollographql.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2025-06-10T00:00:00.000Z'
description: 'Apollo Graph, Inc. — trading publicly as Apollo and Apollo GraphQL — is the San Francisco company behind the Apollo GraphQL platform: Apollo GraphOS (a hosted supergraph platform with a schema registry, schema checks, proposals, launches, and operation/field insights), the Apollo Router and Apollo Federation for composing many subgraphs into one graph, Apollo Connectors for bringing REST endpoints into a graph without writing resolvers, Apollo Server for Node.js, and the Apollo Client families for Web/React, iOS, and Kotlin. More recently the company has pushed into agent infrastructure with the Apollo MCP Server and GraphOS MCP Server, positioning a governed GraphQL schema as the orchestration layer AI agents call instead of raw REST. The company has raised more than $180 million, including a $130 million Series D in 2021, and its shares trade on secondary marketplaces such as Forge Global, Hiive, and Nasdaq Private Market. "Apollo Graph" is the legal entity name that appears
  on those private-stock listings; the operating brand is Apollo GraphQL.'
features:
- name: Build GraphQL APIs
- name: Deploy GraphQL APIs
- name: Scale  GraphQL APIs
- name: GraphQL Clients
- name: GraphQL SDKs
- name: Schema Registry
- name: Connectors
- name: Studio
- name: CLI
- name: Router
- name: Federation
- name: Platform API
- name: MCP Server
- name: IDE Support
- name: Kubernetes Operator
finops:
- has_sources: true
  method: derived
  name: Apollo GraphQL Finops
  primary_unit: million
  service_category: ''
  slug: apollo-graphql-finops
  template: false
graphqls:
- description: Whether your team is new to GraphQL, or seasoned experts, learn why Apollo is the fastest and safest way to build and scale your APIs.
  name: Apollo GraphQL GraphQL API
  slug: apollo-graphql-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apollo-graphql.png
integrations:
- name: Anthropic
- name: OpenAI
- name: OData
- name: AWS DynamoDB
- name: Stripe
- name: AWS Lambda
- name: Strapi
json_schemas:
- name: PostOauth2TokenResponse
  property_count: 4
  slug: apollo-graphql-post-oauth2-token-response
- name: Apollo Router Configuration
  property_count: 8
  slug: router-configuration
- name: Apollo Federation Supergraph Configuration
  property_count: 2
  slug: supergraph-configuration
jsonld:
- class_count: 1
  name: Apollo Graphql Context
  property_count: 4
  slug: apollo-graphql-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Apollo's hosted GraphOS MCP Server. Anonymous JSON-RPC tools/list returns a real tool set with input schemas — no credentials required to enumerate it.
  name: Apollo GraphQL MCP Server
  slug: apollo-graphos
modified: '2026-05-19'
name: Apollo GraphQL
nav: Providers
network: true
overview: 'Apollo GraphQL is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Orchestration, Clients, Connectors, Federation, and Graph.


  The Apollo GraphQL catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apollo GraphQL''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, support, signup flow, and 67 more developer resources.'
plans:
- name: Apollo GraphQL Plans Pricing
  plan_count: 12
  slug: apollo-graphql-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Apollo GraphQL Rate Limits
  slug: apollo-graphql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apollo GraphQL — apollo federation jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: apollo-federation-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Apollo GraphQL API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: apollo-graphql-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 59.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.53
  coverage:
    artifact_dirs: 38
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 33.3
    developer_ergonomics: 69.1
    discoverability: 85.0
    operational_transparency: 54.8
  previous_composite: 61.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apollo-graphql/apollo-graphql-2026-06-20T172310.png
security:
- kind: authentication
  name: Apollo GraphQL Authentication
  slug: apollo-graphql-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Apollo GraphQL Domain Security
  slug: apollo-graphql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 15
skills:
- name: apollo-client
  slug: apollo-client
- name: apollo-connectors
  slug: apollo-connectors
- name: apollo-federation
  slug: apollo-federation
- name: apollo-ios
  slug: apollo-ios
- name: apollo-kotlin
  slug: apollo-kotlin
- name: apollo-mcp-server
  slug: apollo-mcp-server
- name: apollo-router-plugin-creator
  slug: apollo-router-plugin-creator
- name: apollo-router
  slug: apollo-router
- name: apollo-server
  slug: apollo-server
- name: graphql-operations
  slug: graphql-operations
- name: graphql-schema
  slug: graphql-schema
- name: rover
  slug: rover
- name: rust-best-practices
  slug: rust-best-practices
- name: skill-creator
  slug: skill-creator-2
- name: skill-creator
  slug: skill-creator
slug: apollo-graphql
tags:
- API Orchestration
- Clients
- Connectors
- Federation
- Graph
- GraphQL
- Router
- Schema Registry
- Supergraph
use_cases:
- name: AI-driven Experiences
- name: Developer Efficiency
- name: Enhanced Customer Experience
- name: Modernization
- name: Mergers and Acquisitions
website: https://www.apollographql.com/
---
