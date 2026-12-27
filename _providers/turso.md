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
    cli: quarter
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: Turso Agentic Access
  operation_count: 49
  slug: turso-agentic-access
  summary_line: 49 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'HTTP API for executing SQL statements directly against a Turso database instance at the edge. Supports query execution via the /v2/pipeline endpoint, health checks, server version retrieval, database '
  name: Turso SQL over HTTP API
  slug: http-database-api
- description: Model Context Protocol (MCP) server that exposes Turso databases, filesystem operations, and key-value storage to AI assistants such as Claude Desktop, Cursor, and Windsurf. Enables AI agents to disco
  name: Turso AgentFS MCP Server
  slug: agentfs-mcp
- baseURL: https://api.turso.tech
  baseurl_source: declared
  description: The Auth API from Turso — 3 operation(s) for auth.
  name: Turso Auth API
  phrasing_intents:
  - id: validateAPIToken
    intent: Check an API token is valid
    question: How can I verify that my Turso API token still works?
  - id: listAPITokens
    intent: List my API tokens
    question: Which API tokens have I created for my account?
  - id: createAPIToken
    intent: Create an API token
    question: How do I generate a new API token for my account?
  - id: revokeAPIToken
    intent: Revoke an API token
    question: How do I revoke an API token I no longer need?
  phrasing_ops: 4
  slug: turso-auth-api
- baseURL: https://api.turso.tech
  baseurl_source: declared
  description: The Locations API from Turso — 1 operation(s) for locations.
  name: Turso Locations API
  phrasing_intents:
  - id: listLocations
    intent: List Turso database locations
    question: Which regions can I create or replicate databases in?
  phrasing_ops: 1
  slug: turso-locations-api
- baseURL: https://api.turso.tech
  baseurl_source: declared
  description: The Organizations API from Turso — 31 operation(s) for organizations.
  name: Turso Organizations API
  phrasing_intents:
  - id: listDatabases
    intent: List databases in an organization
    question: Which databases belong to my Turso organization?
  - id: createDatabase
    intent: Create a database in a group
    question: How do I create a new database for my app?
  - id: getDatabase
    intent: Get a database
    question: What are the details of one database in my organization?
  - id: deleteDatabase
    intent: Delete a database
    question: How do I delete a database I no longer need?
  - id: getDatabaseConfiguration
    intent: Get a database's configuration
    question: What are the configuration settings of a database?
  - id: updateDatabaseConfiguration
    intent: Update a database's configuration
    question: How do I block writes to a database?
  - id: listDatabaseInstances
    intent: List a database's instances
    question: Where is my database deployed?
  - id: getDatabaseInstance
    intent: Get a database instance
    question: What is the connection URL for one instance of my database?
  phrasing_ops: 43
  slug: turso-organizations-api
- baseURL: https://api.turso.tech
  baseurl_source: declared
  description: The User API from Turso — 1 operation(s) for user.
  name: Turso User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user
    question: Which Turso user am I authenticated as?
  phrasing_ops: 1
  slug: turso-user-api
artifact_total: 28
collections:
- collection_type: open
  name: Turso Platform Auth API
  slug: open-turso-auth-api
- collection_type: open
  name: Turso Platform Auth Locations API
  slug: open-turso-locations-api
- collection_type: open
  name: Turso Platform Auth Organizations API
  slug: open-turso-organizations-api
- collection_type: open
  name: Turso Platform Auth User API
  slug: open-turso-user-api
common:
- group: other
  href: https://artifacts.apis.io/turso/capabilities/turso-capability-edges.yml
  title: Turso Business Capability Map
  type: CapabilityMap
  url: capabilities/turso-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tursodatabase/agentfs/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/tursodatabase/agentfs/releases
- group: agent
  href: https://artifacts.apis.io/turso/agentic-access/turso-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turso-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/turso/security/turso-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/turso-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/turso/security/turso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turso-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/turso/authentication/turso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turso-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://turso.tech
- group: docs
  title: ''
  type: Documentation
  url: https://docs.turso.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tursodatabase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/turso
- group: other
  title: ''
  type: X
  url: https://x.com/tursodatabase
- group: company
  title: ''
  type: Blog
  url: https://turso.tech/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://turso.tech/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.turso.tech
- group: build
  title: ''
  type: SDKs
  url: https://docs.turso.tech/sdk/introduction
- group: build
  title: ''
  type: CLI
  url: https://github.com/tursodatabase/turso-cli
- group: commercial
  href: https://artifacts.apis.io/turso/plans/turso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turso-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turso/rate-limits/turso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turso-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/turso/finops/turso-finops.yml
  title: ''
  type: FinOps
  url: finops/turso-finops.yml
- group: design
  href: https://artifacts.apis.io/turso/vocabulary/turso-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/turso-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/turso/json-schema/
  title: ''
  type: JSONSchema
  url: json-schema/
- group: design
  href: https://artifacts.apis.io/turso/json-ld/turso-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/turso-context.jsonld
- group: build
  href: https://artifacts.apis.io/turso/examples/
  title: ''
  type: Examples
  url: examples/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tursodatabase/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tursodatabase/turso-mcp
created: '2026-06-12'
description: Turso is an edge database platform built on libSQL, a fork of SQLite, offering both an embedded in-process database engine and a managed cloud service (Turso Cloud) for deploying millions of SQLite databases at the edge. Developers can programmatically manage databases, groups, organizations, and authentication tokens via the Turso Platform API, and execute SQL queries directly over HTTP using the libSQL HTTP API. Turso targets multi-tenant SaaS, AI agent architectures, and edge/serverless workloads where per-user or per-agent database isolation is required. The platform provides official SDKs for TypeScript, Go, Python, and mobile (iOS/Android), a CLI tool, and an MCP server integration for AI assistant access.
examples:
- key_count: 3
  name: Turso Create Database Example
  slug: turso-create-database-example
- key_count: 3
  name: Turso Create Database Token Example
  slug: turso-create-database-token-example
- key_count: 3
  name: Turso List Databases Example
  slug: turso-list-databases-example
finops:
- has_sources: true
  method: derived
  name: Turso Finops
  primary_unit: subscription
  service_category: ''
  slug: turso-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turso.png
json_schemas:
- name: APIToken
  property_count: 6
  slug: turso-api-token
- name: Database
  property_count: 10
  slug: turso-database
- name: Group
  property_count: 6
  slug: turso-group
- name: Organization
  property_count: 10
  slug: turso-organization
jsonld:
- class_count: 0
  name: Turso Context
  property_count: 30
  slug: turso-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.turso.tech over HTTP.
  name: Turso MCP Server
  slug: turso
modified: '2026-06-12'
name: Turso
nav: Providers
network: true
overview: 'Turso publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Locations API, Organizations API, and 3 more. Tagged areas include Database, Edge Computing, SQLite, Developer Tools, and Multi-Tenant.


  The Turso catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Turso''s developer surface includes authentication, documentation, engineering blog, pricing, CLI, code examples, and 20 more developer resources.'
plans:
- name: Turso Plans Pricing
  plan_count: 5
  slug: turso-plans-pricing
- name: Turso Price Estimates
  plan_count: 0
  slug: turso-price-estimates
random_paper: 13
rate_limits:
- limit_count: 11
  name: Turso Rate Limits
  slug: turso-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Turso — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: turso-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.61
  coverage:
    artifact_dirs: 29
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 23.5
    contract_quality: 60.1
    developer_ergonomics: 45.8
    discoverability: 66.7
    operational_transparency: 47.6
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/turso/turso-2026-06-20T195837.png
security:
- kind: authentication
  name: Turso Authentication
  slug: turso-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Turso Domain Security
  slug: turso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Turso Vulnerability Disclosure
  slug: turso-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: turso
tags:
- Database
- Edge Computing
- SQLite
- Developer Tools
- Multi-Tenant
- AI Agents
website: https://turso.tech
---
