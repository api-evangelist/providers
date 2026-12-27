---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: HelixDB Agentic Access
  operation_count: 20
  slug: helixdb-agentic-access
  summary_line: 20 operations · 8 acting
api_count: 2
apis:
- description: Unified remote MCP endpoint for Helix Cloud and Helix Foundry, shared by WorkOS OAuth users, workspace service credentials, agent registrations and Foundry send tokens; tool access depends on the auth
  name: Helix MCP Server
  slug: helix-mcp
- baseURL: http://localhost:6969
  baseurl_source: declared
  description: Execute or explain the supported Cypher profile on a local HelixDB server or a Helix Cloud gateway.
  name: HelixDB Cypher API
  slug: helixdb-cypher-api
- baseURL: http://localhost:6969
  baseurl_source: declared
  description: Inspect a local server's liveness, readiness, and setup. A Helix Cloud gateway serves GET /health and GET /readyz instead.
  name: HelixDB Health API
  slug: helixdb-health-api
- baseURL: https://mcp.dev.helix-db.com
  baseurl_source: declared
  description: The Ontologies API from HelixDB, for ontologies.
  name: HelixDB Ontologies API
  slug: helixdb-ontologies-api
- baseURL: http://localhost:6969
  baseurl_source: declared
  description: Execute serialized HelixDB operation trees.
  name: HelixDB Queries API
  slug: helixdb-queries-api
- baseURL: https://mcp.dev.helix-db.com
  baseurl_source: declared
  description: The Sources API from HelixDB, for sources.
  name: HelixDB Sources API
  slug: helixdb-sources-api
- baseURL: http://localhost:6969
  baseurl_source: declared
  description: Execute or explain SQL statements on a local HelixDB server or a Helix Cloud gateway by translating them to the supported Cypher profile.
  name: HelixDB SQL API
  slug: helixdb-sql-api
artifact_total: 46
common:
- group: agent
  href: https://artifacts.apis.io/helixdb/agentic-access/helixdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helixdb-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/helixdb/rate-limits/helixdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helixdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/helixdb/plans/helixdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helixdb-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/helixdb/rules/helixdb-rules.yml
  title: ''
  type: Spectral
  url: rules/helixdb-rules.yml
- group: design
  href: https://artifacts.apis.io/helixdb/json-ld/helixdb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helixdb-context.jsonld
- group: design
  href: https://artifacts.apis.io/helixdb/vocabulary/helixdb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helixdb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/helixdb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helixdb/data-model/helixdb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helixdb-data-model.yml
- group: build
  href: https://artifacts.apis.io/helixdb/cli/helixdb-cli.yml
  title: ''
  type: CLI
  url: cli/helixdb-cli.yml
- group: operate
  href: https://artifacts.apis.io/helixdb/changelog/helixdb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/helixdb-changelog.yml
- group: design
  href: https://artifacts.apis.io/helixdb/conventions/helixdb-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/helixdb-conventions.yml
- group: design
  href: https://artifacts.apis.io/helixdb/conventions/helixdb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/helixdb-conventions.yml
- group: start
  href: https://artifacts.apis.io/helixdb/sandbox/helixdb-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/helixdb-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.helix-db.com/security
- group: operate
  href: https://artifacts.apis.io/helixdb/lifecycle/helixdb-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/helixdb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/helixdb/lifecycle/helixdb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/helixdb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/helixdb/errors/helixdb-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/helixdb-error-codes.yml
- group: design
  href: https://artifacts.apis.io/helixdb/errors/helixdb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/helixdb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/helixdb/conformance/helixdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helixdb-conformance.yml
- group: other
  href: https://artifacts.apis.io/helixdb/overlays/helixdb-helixdb-foundry-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/helixdb-helixdb-foundry-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/helixdb/llms/helixdb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helixdb-llms.txt
- group: other
  href: https://artifacts.apis.io/helixdb/a2a/helixdb-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/helixdb-a2a.yml
- group: build
  href: https://artifacts.apis.io/helixdb/mcp/helixdb-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/helixdb-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/helixdb/mcp/helixdb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helixdb-mcp.yml
- group: agent
  href: https://artifacts.apis.io/helixdb/well-known/helixdb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helixdb-well-known.yml
- group: other
  href: https://artifacts.apis.io/helixdb/hosts/helixdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helixdb-hosts.yml
- group: build
  href: https://artifacts.apis.io/helixdb/integrations/helixdb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/helixdb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/helixdb/vendors/helixdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helixdb-vendors.yml
- group: build
  href: https://artifacts.apis.io/helixdb/packages/helixdb-packages.yml
  title: ''
  type: SDKs
  url: packages/helixdb-packages.yml
- group: build
  href: https://artifacts.apis.io/helixdb/packages/helixdb-packages.yml
  title: ''
  type: Packages
  url: packages/helixdb-packages.yml
- group: auth
  href: https://artifacts.apis.io/helixdb/scopes/helixdb-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/helixdb-scopes.yml
- group: auth
  href: https://artifacts.apis.io/helixdb/authentication/helixdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helixdb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.helix-db.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.helix-db.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.helix-db.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.helix-db.com/foundry/start-here/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.helix-db.com/database/helix-db/start-here/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.helix-db.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HelixDB
- group: commercial
  title: ''
  type: Pricing
  url: https://www.helix-db.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.helix-db.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helix-db.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helix-db.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.helix-db.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.helix-db.com
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://trust.helix-db.com
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/2stgMPr5BD
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/helixdb
- group: other
  title: ''
  type: X
  url: https://x.com/helixdb
- group: auth
  href: https://artifacts.apis.io/helixdb/security/helixdb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/helixdb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/helixdb/security/helixdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helixdb-domain-security.yml
created: '2026-12-16'
description: HelixDB (Helix DB, Inc., a Y Combinator-backed company) builds Helix-DB, an open-source graph-vector database for AI memory, and Helix, a sovereign AI business intelligence platform that connects the systems a business runs on into one governed ontology with AI analysis, apps, dashboards, workflows and agents on top, deployable in the customer's cloud, on-prem or in a managed private VPC. Developer resources cover an HTTP API, OpenAPI specification, authentication, an MCP server and the Helix Foundry documentation.
image: https://www.helix-db.com/opengraph-image?7c63a0a08216c425
json_schemas:
- name: CypherExplanation
  property_count: 7
  slug: helixdb-cypher-explanation
- name: CypherRequest
  property_count: 3
  slug: helixdb-cypher-request
- name: CypherResponse
  property_count: 2
  slug: helixdb-cypher-response
- name: DiagnosticsReport
  property_count: 2
  slug: helixdb-diagnostics-report
- name: HealthResponse
  property_count: 5
  slug: helixdb-health-response
- name: OntologyDetail
  property_count: 8
  slug: helixdb-ontology-detail
- name: QuestionList
  property_count: 4
  slug: helixdb-question-list
- name: Question
  property_count: 16
  slug: helixdb-question
- name: ReadResult
  property_count: 4
  slug: helixdb-read-result
- name: Schema
  property_count: 6
  slug: helixdb-schema
- name: SendResult
  property_count: 10
  slug: helixdb-send-result
- name: SqlRequest
  property_count: 4
  slug: helixdb-sql-request
jsonld:
- class_count: 48
  name: Helixdb Context
  property_count: 130
  slug: helixdb-context
layout: provider
mcp_servers:
- description: 'Company context and memory for agents: typed ontology knowledge graph with cited answers, on HelixDB'
  name: Helix MCP Server
  slug: helix
modified: '2026-12-16'
name: HelixDB
nav: Providers
network: true
overview: 'HelixDB publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cypher API, Health API, Ontologies API, and 4 more. Tagged areas include Company, Database, Graph Database, Vector Search, and AI Memory.


  The HelixDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HelixDB''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, and 44 more developer resources.'
plans:
- name: HelixDB Plans Pricing
  plan_count: 3
  slug: helixdb-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 7
  name: HelixDB Rate Limits
  slug: helixdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: HelixDB API Rules
  rule_count: 66
  severity_counts:
    error: 52
    hint: 0
    info: 6
    warn: 8
  slug: helixdb-rules
scopes:
- name: HelixDB Scopes
  scope_count: 3
  slug: helixdb-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.7
      facet: regulatory
      mean: 15.1
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.93
  coverage:
    artifact_dirs: 33
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.2
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 76.2
    developer_ergonomics: 79.1
    discoverability: 66.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HelixDB Authentication
  slug: helixdb-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: HelixDB Domain Security
  slug: helixdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HelixDB Trust Center
  slug: helixdb-trust-center
  summary_line: SOC 2
skill_count: 17
skills:
- name: helix-admin-mcp
  slug: helix-admin-mcp
- name: helix-cli
  slug: helix-cli
- name: helix-foundry-actions-mcp
  slug: helix-foundry-actions-mcp
- name: helix-foundry-mcp
  slug: helix-foundry-mcp
- name: helix-foundry-onboarding
  slug: helix-foundry-onboarding
- name: helix-mcp
  slug: helix-mcp
- name: helix-memory-system
  slug: helix-memory-system
- name: helix-query-from-cypher
  slug: helix-query-from-cypher
- name: helix-query-from-gremlin
  slug: helix-query-from-gremlin
- name: helix-query-from-hql
  slug: helix-query-from-hql
- name: helix-query-go
  slug: helix-query-go
- name: helix-query-json-dynamic
  slug: helix-query-json-dynamic
- name: helix-query-mcp
  slug: helix-query-mcp
- name: helix-query-optimize
  slug: helix-query-optimize
- name: helix-query-python
  slug: helix-query-python
- name: helix-query-rust
  slug: helix-query-rust
- name: helix-query-typescript
  slug: helix-query-typescript
slug: helixdb
tags:
- Company
- Database
- Graph Database
- Vector Search
- AI Memory
- Business Intelligence
- Open Source
- AI Agents
website: https://www.helix-db.com/
---
