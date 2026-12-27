---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Planetscale Agentic Access
  operation_count: 60
  slug: planetscale-agentic-access
  summary_line: 60 operations · 30 acting
api_count: 1
apis:
- description: PlanetScale OAuth allows developers to create OAuth applications that can access users' PlanetScale accounts on their behalf. The implementation supports the Authorization Code grant type, enabling th
  name: PlanetScale OAuth
  slug: oauth
- description: The PlanetScale Serverless Driver for JavaScript is a Fetch API-compatible database driver designed for serverless and edge compute platforms such as Cloudflare Workers, Vercel Edge Functions, and Net
  name: PlanetScale Serverless Driver for JavaScript
  slug: serverless-driver
- description: The PlanetScale CLI (pscale) is a command-line tool that brings PlanetScale database management to the terminal. It allows developers to create, delete, and list databases and branches, open interacti
  name: PlanetScale CLI
  slug: cli
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage database branch backups, including listing, creating, and retrieving backup details.
  name: planetscale Backups API
  phrasing_intents:
  - id: listBackups
    intent: List backups of a branch
    question: What backups exist for a branch?
  - id: createBackup
    intent: Create a backup of a branch
    question: How do I back up a branch?
  - id: getBackup
    intent: Get a backup
    question: When was a specific backup created?
  - id: deleteBackup
    intent: Delete a backup
    question: How do I delete an old backup?
  phrasing_ops: 4
  slug: planetscale-backups-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Access organization billing data and invoices programmatically.
  name: planetscale Billing API
  phrasing_intents:
  - id: listInvoices
    intent: List an organization's invoices
    question: How do I see the invoices for my PlanetScale organization?
  phrasing_ops: 1
  slug: planetscale-billing-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage PgBouncer connection pooling instances for database branches, including creating, listing, resizing, and deleting bouncers.
  name: planetscale Bouncers API
  phrasing_intents:
  - id: listBouncers
    intent: List connection poolers on a branch
    question: Which PgBouncer connection poolers exist on my database branch?
  - id: createBouncer
    intent: Create a connection pooler on a branch
    question: How do I add a PgBouncer connection pooler to a database branch?
  - id: getBouncer
    intent: Get a connection pooler on a branch
    question: What are the details of one PgBouncer instance on a branch?
  - id: deleteBouncer
    intent: Delete a connection pooler on a branch
    question: How do I remove a PgBouncer connection pooler from a branch?
  phrasing_ops: 4
  slug: planetscale-bouncers-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage database branches for schema development and safe migrations, including creating, listing, updating, and deleting branches.
  name: planetscale Branches API
  phrasing_intents:
  - id: listBranches
    intent: List a database's branches
    question: What branches exist on my database?
  - id: createBranch
    intent: Create a database branch
    question: How do I create a new development branch from a parent?
  - id: getBranch
    intent: Get a database branch
    question: Is my branch ready to use, and what cluster size does it have?
  - id: updateBranch
    intent: Change a branch's cluster size
    question: How do I scale up a branch's cluster size?
  - id: deleteBranch
    intent: Delete a database branch
    question: Can I delete a branch that is still in use?
  - id: lintBranchSchema
    intent: Lint a branch's schema
    question: Does my branch's schema have any lint issues?
  phrasing_ops: 6
  slug: planetscale-branches-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Retrieve available cluster size SKUs for Vitess and Postgres database branches.
  name: planetscale Cluster Sizes API
  phrasing_intents:
  - id: listClusterSizes
    intent: List available cluster sizes
    question: What cluster sizes can I choose for my database branches?
  phrasing_ops: 1
  slug: planetscale-cluster-sizes-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage PlanetScale databases, including creating, listing, updating settings, and deleting databases.
  name: planetscale Databases API
  phrasing_intents:
  - id: listDatabases
    intent: List databases in an organization
    question: Which PlanetScale databases exist in my organization?
  - id: createDatabase
    intent: Create a database
    question: How do I create a new database in my organization?
  - id: getDatabase
    intent: Get a database's settings and state
    question: What is the production branch and state of a database?
  - id: updateDatabaseSettings
    intent: Update a database's settings
    question: How do I require approval for deploy requests on a database?
  - id: deleteDatabase
    intent: Delete a database and all its branches
    question: How do I delete a database and every branch it has?
  phrasing_ops: 5
  slug: planetscale-databases-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage deploy requests for applying schema changes from development branches to production, including creating, reviewing, queueing, and completing deployments.
  name: planetscale Deploy Requests API
  phrasing_intents:
  - id: listDeployRequests
    intent: List a database's deploy requests
    question: What schema changes are waiting to be deployed to my database?
  - id: createDeployRequest
    intent: Create a deploy request to merge schema changes
    question: How do I merge schema changes from a dev branch into production?
  - id: getDeployRequest
    intent: Get a deploy request's status and changes
    question: Has my deploy request been approved yet?
  - id: closeDeployRequest
    intent: Close a deploy request without deploying
    question: Can I cancel a deploy request that hasn't been deployed?
  - id: queueDeployRequest
    intent: Queue a deploy request for deployment
    question: How do I start applying schema changes to a branch?
  - id: listDeployRequestReviews
    intent: List reviews of a deploy request
    question: Who has reviewed a deploy request and what did they say?
  - id: reviewDeployRequest
    intent: Review a deploy request
    question: How do I approve or request changes on a schema change request?
  - id: skipDeployRequestRevert
    intent: Skip the revert period of a deploy request
    question: Can I skip the 24-hour revert period after a deploy request?
  phrasing_ops: 10
  slug: planetscale-deploy-requests-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage IP restriction entries for controlling database access by IP address.
  name: planetscale IP Restrictions API
  phrasing_intents:
  - id: listIpRestrictions
    intent: List IP restrictions on a database
    question: Which IP addresses are allowed to connect to my database?
  - id: createIpRestriction
    intent: Restrict database access to an IP range
    question: How do I allow only certain IP addresses to connect to my database?
  phrasing_ops: 2
  slug: planetscale-ip-restrictions-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage members within an organization, including listing, retrieving, updating roles, and removing members.
  name: planetscale Organization Members API
  phrasing_intents:
  - id: listOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my PlanetScale organization?
  - id: getOrganizationMember
    intent: Get one organization member
    question: What role does a specific member hold in my organization?
  - id: updateOrganizationMember
    intent: Change a member's role in an organization
    question: Can I promote a member to admin in my organization?
  - id: deleteOrganizationMember
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 4
  slug: planetscale-organization-members-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage PlanetScale organizations, including listing organizations and retrieving organization details.
  name: planetscale Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I can access
    question: Which PlanetScale organizations does my service token have access to?
  - id: getOrganization
    intent: Get an organization's details
    question: What are the details of a specific organization?
  phrasing_ops: 2
  slug: planetscale-organizations-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage branch passwords and connection credentials for connecting applications to database branches.
  name: planetscale Passwords API
  phrasing_intents:
  - id: listPasswords
    intent: List a branch's connection passwords
    question: Which connection passwords exist for a PlanetScale branch?
  - id: createPassword
    intent: Create a branch connection password
    question: How do I generate a new password for a branch?
  - id: getPassword
    intent: Get a branch password
    question: What role and expiry does a branch password have?
  - id: deletePassword
    intent: Revoke a branch password
    question: How do I revoke a leaked branch password?
  - id: renewPassword
    intent: Extend a branch password's expiry
    question: Can I extend a branch password's expiry without rotating it?
  phrasing_ops: 5
  slug: planetscale-passwords-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Analyze and report on query patterns for database branches.
  name: planetscale Query Patterns API
  phrasing_intents:
  - id: getQueryPatternsReportStatus
    intent: Check a query patterns report
    question: Has my branch's query patterns report finished?
  phrasing_ops: 1
  slug: planetscale-query-patterns-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage role-based credentials for database access.
  name: planetscale Roles API
  phrasing_intents:
  - id: createRole
    intent: Create role credentials for a branch
    question: How do I create a role with read-only access to a database branch?
  phrasing_ops: 1
  slug: planetscale-roles-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: View and manage schema recommendations for optimizing database performance and structure.
  name: planetscale Schema Recommendations API
  phrasing_intents:
  - id: listSchemaRecommendations
    intent: List schema recommendations for a database
    question: What schema changes does PlanetScale recommend for my database?
  phrasing_ops: 1
  slug: planetscale-schema-recommendations-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage service tokens for API authentication, including creating, listing, and deleting tokens and their access grants.
  name: planetscale Service Tokens API
  phrasing_intents:
  - id: listServiceTokens
    intent: List service tokens
    question: Which service tokens exist in my organization?
  - id: createServiceToken
    intent: Create a service token
    question: How do I generate a new API token for my organization?
  - id: getServiceToken
    intent: Get a service token
    question: What permissions does a particular service token have?
  - id: deleteServiceToken
    intent: Revoke a service token
    question: How do I revoke an API token that leaked?
  - id: listServiceTokenAccesses
    intent: List a service token's access grants
    question: Which databases can a service token access?
  - id: createServiceTokenAccess
    intent: Grant a service token access to a database
    question: How do I let an API token access a specific database?
  phrasing_ops: 6
  slug: planetscale-service-tokens-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage teams within an organization, including creating teams, adding members, and controlling database access.
  name: planetscale Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams in an organization
    question: Which teams exist in my PlanetScale organization?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for my organization?
  - id: getTeam
    intent: Get a team
    question: What are the details of a specific team?
  - id: updateTeam
    intent: Rename or redescribe a team
    question: Can I rename an existing team?
  - id: deleteTeam
    intent: Delete a team
    question: How do I remove a team from my organization?
  phrasing_ops: 5
  slug: planetscale-teams-api
- baseURL: https://api.planetscale.com/v1
  baseurl_source: declared
  description: Manage webhook configurations for database event notifications.
  name: planetscale Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List a database's webhooks
    question: Which webhook URLs are configured for my database?
  - id: createWebhook
    intent: Create a webhook for a database
    question: How do I get database events pushed to my server as HTTP POSTs?
  phrasing_ops: 2
  slug: planetscale-webhooks-api
artifact_total: 88
asyncapis:
- description: PlanetScale webhooks deliver HTTP POST callbacks to a configured URL when specific events occur within a PlanetScale organization. Webhooks enable real-time notifications for database branch lifecycle
  name: PlanetScale Webhook Events
  slug: planetscale-webhooks-asyncapi
collections:
- collection_type: open
  name: PlanetScale Platform Backups API
  slug: open-planetscale-backups-api
- collection_type: open
  name: PlanetScale Platform Backups Billing API
  slug: open-planetscale-billing-api
- collection_type: open
  name: PlanetScale Platform Backups Bouncers API
  slug: open-planetscale-bouncers-api
- collection_type: open
  name: PlanetScale Platform Backups Branches API
  slug: open-planetscale-branches-api
- collection_type: open
  name: PlanetScale Platform Backups Cluster Sizes API
  slug: open-planetscale-cluster-sizes-api
- collection_type: open
  name: PlanetScale Platform Backups Databases API
  slug: open-planetscale-databases-api
- collection_type: open
  name: PlanetScale Platform Backups Deploy Requests API
  slug: open-planetscale-deploy-requests-api
- collection_type: open
  name: PlanetScale Platform Backups IP Restrictions API
  slug: open-planetscale-ip-restrictions-api
- collection_type: open
  name: PlanetScale Platform Backups Organization Members API
  slug: open-planetscale-organization-members-api
- collection_type: open
  name: PlanetScale Platform Backups Organizations API
  slug: open-planetscale-organizations-api
- collection_type: open
  name: PlanetScale Platform Backups Passwords API
  slug: open-planetscale-passwords-api
- collection_type: open
  name: PlanetScale Platform API
  slug: open-planetscale-platform-api
- collection_type: open
  name: PlanetScale Platform Backups Query Patterns API
  slug: open-planetscale-query-patterns-api
- collection_type: open
  name: PlanetScale Platform Backups Roles API
  slug: open-planetscale-roles-api
- collection_type: open
  name: PlanetScale Platform Backups Schema Recommendations API
  slug: open-planetscale-schema-recommendations-api
- collection_type: open
  name: PlanetScale Platform Backups Service Tokens API
  slug: open-planetscale-service-tokens-api
- collection_type: open
  name: PlanetScale Platform Backups Teams API
  slug: open-planetscale-teams-api
- collection_type: open
  name: PlanetScale Platform Backups Webhooks API
  slug: open-planetscale-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/planetscale/plans/planetscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planetscale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/planetscale/rate-limits/planetscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planetscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/planetscale/finops/planetscale-finops.yml
  title: ''
  type: FinOps
  url: finops/planetscale-finops.yml
- group: other
  href: https://artifacts.apis.io/planetscale/capabilities/planetscale-capability-edges.yml
  title: Planetscale Business Capability Map
  type: CapabilityMap
  url: capabilities/planetscale-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://planetscale.com
- group: agent
  href: https://artifacts.apis.io/planetscale/agentic-access/planetscale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/planetscale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/planetscale/security/planetscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planetscale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/planetscale/authentication/planetscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planetscale-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://planetscale.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/planetscale
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/planetscale
- group: design
  href: https://artifacts.apis.io/planetscale/json-ld/planetscale-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/planetscale-context.jsonld
- group: docs
  href: https://artifacts.apis.io/planetscale/json-schema/planetscale-database-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/planetscale-database-schema.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/planetscale/database-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/planetscale/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/planetscale/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/planetscale/vscode-agent-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/planetscale/codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/planetscale/antigravity-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://planetscale.com/.well-known/skills/index.json
- group: docs
  title: ''
  type: Documentation
  url: https://planetscale.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://planetscale.com/docs/api/reference/getting-started-with-planetscale-api
description: PlanetScale is a serverless MySQL database platform powered by Vitess, providing horizontal scaling, branching workflows, non-blocking schema changes, and other developer-friendly database features.
features:
- Postgres EBS single-node from $5/mo
- Postgres EBS HA 3-node from $15/mo
- Postgres Metal 3-node from $50/mo
- Vitess Non-Metal 3-node from $39/mo
- Vitess Metal 3-node from $609/mo
- Cluster sizes from 1/16 vCPU to 96 vCPU
- arm64 and x86-64 architectures
- Multi-region deployment options
- Optional PgBouncer for Postgres
- Optional read replicas
- Branching for safe schema changes
- Deploy requests for review-and-merge schema flow
- Connection pooling built in
- Insights for query performance
- Boost for query result caching
- Management API at 240 req/min/org
finops:
- has_sources: true
  method: generated
  name: Planetscale Finops
  primary_unit: ''
  service_category: Distributed Database
  slug: planetscale-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/planetscale.png
json_schemas:
- name: Backup
  property_count: 8
  slug: planetscale-backup
- name: Bouncer
  property_count: 6
  slug: planetscale-bouncer
- name: Branch
  property_count: 13
  slug: planetscale-branch
- name: ClusterSize
  property_count: 6
  slug: planetscale-clustersize
- name: PlanetScale Database
  property_count: 16
  slug: planetscale-database
- name: DeployRequest
  property_count: 12
  slug: planetscale-deployrequest
- name: DeployRequestReview
  property_count: 5
  slug: planetscale-deployrequestreview
- name: Error
  property_count: 2
  slug: planetscale-error
- name: Invoice
  property_count: 7
  slug: planetscale-invoice
- name: IpRestriction
  property_count: 4
  slug: planetscale-iprestriction
- name: Organization
  property_count: 7
  slug: planetscale-organization
- name: OrganizationMember
  property_count: 5
  slug: planetscale-organizationmember
- name: Password
  property_count: 10
  slug: planetscale-password
- name: PasswordWithPlaintext
  property_count: 2
  slug: planetscale-passwordwithplaintext
- name: QueryPatternsReport
  property_count: 4
  slug: planetscale-querypatternsreport
- name: RoleCredentials
  property_count: 7
  slug: planetscale-rolecredentials
- name: SchemaLintError
  property_count: 6
  slug: planetscale-schemalinterror
- name: SchemaRecommendation
  property_count: 7
  slug: planetscale-schemarecommendation
- name: ServiceToken
  property_count: 3
  slug: planetscale-servicetoken
- name: ServiceTokenAccess
  property_count: 4
  slug: planetscale-servicetokenaccess
- name: ServiceTokenWithPlaintext
  property_count: 1
  slug: planetscale-servicetokenwithplaintext
- name: Team
  property_count: 7
  slug: planetscale-team
- name: Webhook
  property_count: 6
  slug: planetscale-webhook
json_structures:
- name: Planetscale Structure
  property_count: 0
  slug: planetscale-structure
jsonld:
- class_count: 0
  name: Planetscale Context
  property_count: 10
  slug: planetscale-context
layout: provider
modified: '2026-09-16'
name: Planetscale
nav: Providers
network: true
overview: 'Planetscale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Backups API, Billing API, Bouncers API, and 17 more. Tagged areas include Database, MySQL, PostgreSQL, Serverless, and Vitess.


  The Planetscale catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Planetscale''s developer surface includes authentication, engineering blog, documentation, API reference, and 18 more developer resources.'
plans:
- name: Planetscale Plans Pricing
  plan_count: 5
  slug: planetscale-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Planetscale Rate Limits
  slug: planetscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Planetscale — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: planetscale-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Planetscale — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: planetscale-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 66.0
    developer_ergonomics: 31.9
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/planetscale/planetscale-2026-06-20T191803.png
security:
- kind: authentication
  name: Planetscale Authentication
  slug: planetscale-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Planetscale Domain Security
  slug: planetscale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: planetscale
tags:
- Database
- MySQL
- PostgreSQL
- Serverless
- Vitess
- Cloud Hosting
- Developer Tools
- CLI
website: https://planetscale.com
---
