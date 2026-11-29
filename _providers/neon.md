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
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: Neon Agentic Access
  operation_count: 46
  slug: neon-agentic-access
  summary_line: 46 operations · 26 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Neon Data API provides a secure, stateless HTTP interface to Neon Postgres databases, allowing developers to access and manage data directly from web browsers, serverless functions, and edge runti
  name: Neon Data API
  slug: data-api
- description: The Neon Serverless Driver is a low-latency JavaScript and TypeScript driver that enables querying Neon Postgres databases from serverless and edge environments over HTTP or WebSockets in place of TCP
  name: Neon Serverless Driver
  slug: serverless-driver
- description: Neon Auth is a managed authentication service built on Better Auth that connects directly to a Neon Postgres database. It stores authentication data including users, sessions, and OAuth configurations
  name: Neon Auth
  slug: auth
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage API keys for authentication. API keys are used to authenticate requests to the Neon API via Bearer token.
  name: Neon API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created for the Neon API?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my Neon account?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I stop an API key from working?
  phrasing_ops: 3
  slug: neon-api-keys-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage Neon Auth configuration for branches, including OAuth providers, webhooks, and authentication settings.
  name: Neon Auth API
  phrasing_intents:
  - id: getProjectBranchAuth
    intent: Get the auth configuration of a branch
    question: Is auth enabled on my Neon branch and what OAuth providers are configured?
  - id: updateProjectBranchAuth
    intent: Enable or disable auth on a branch
    question: How do I turn on Neon Auth for a branch?
  - id: listNeonAuthOAuthProviders
    intent: List OAuth providers on a branch
    question: Which OAuth providers are configured on my branch?
  - id: createNeonAuthOAuthProvider
    intent: Add an OAuth provider to a branch
    question: How do I add Google or GitHub login to a branch?
  - id: updateNeonAuthOAuthProvider
    intent: Update an OAuth provider on a branch
    question: How do I rotate the client secret of an OAuth provider on a branch?
  - id: deleteNeonAuthOAuthProvider
    intent: Remove an OAuth provider from a branch
    question: How do I remove a login method from a branch?
  phrasing_ops: 6
  slug: neon-auth-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage branches within a project. Branches are copies of your data created using copy-on-write technology for development, testing, and preview environments.
  name: Neon Branches API
  phrasing_intents:
  - id: listProjectBranches
    intent: List branches in a project
    question: What branches exist in my Neon project?
  - id: createProjectBranch
    intent: Create a branch
    question: How do I create a new branch from a parent branch?
  - id: getProjectBranch
    intent: Get a branch's details
    question: What is the parent branch of a given branch?
  - id: updateProjectBranch
    intent: Rename or update a branch
    question: Can I rename an existing branch?
  - id: deleteProjectBranch
    intent: Delete a branch
    question: How do I delete a branch and everything in it?
  - id: restoreProjectBranch
    intent: Restore a branch to a point in time
    question: How do I recover a branch to a point in time?
  phrasing_ops: 6
  slug: neon-branches-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Query consumption metrics for projects and accounts. Available for Scale, Business, and Enterprise plan accounts.
  name: Neon Consumption API
  phrasing_intents:
  - id: getConsumptionHistoryPerAccount
    intent: Get total account consumption
    question: How much has my whole account consumed across all projects?
  - id: getConsumptionHistoryPerProject
    intent: Get consumption per project
    question: How much did each project in my account consume?
  phrasing_ops: 2
  slug: neon-consumption-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage Data API configuration for branches, including enabling and disabling the PostgREST-compatible HTTP interface.
  name: Neon Data API
  phrasing_intents:
  - id: getProjectBranchDataApi
    intent: Get a branch's Data API settings
    question: Is the Data API enabled on my branch?
  - id: updateProjectBranchDataApi
    intent: Update a branch's Data API settings
    question: How do I turn the Data API on for a branch?
  phrasing_ops: 2
  slug: neon-data-api-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage databases within a branch. A branch can contain multiple databases.
  name: Neon Databases API
  phrasing_intents:
  - id: listProjectBranchDatabases
    intent: List databases in a branch
    question: Which databases exist on a Neon branch?
  - id: createProjectBranchDatabase
    intent: Create a database in a branch
    question: How do I create a new database on a branch?
  - id: getProjectBranchDatabase
    intent: Get a database's details
    question: Who owns a database and when was it created?
  - id: updateProjectBranchDatabase
    intent: Rename or reassign a database
    question: Can I rename a database on a branch?
  - id: deleteProjectBranchDatabase
    intent: Delete a database from a branch
    question: How do I drop a database from a branch?
  phrasing_ops: 5
  slug: neon-databases-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage compute endpoints for branches. Compute endpoints provide the processing resources for database queries. A branch can have one read-write and multiple read-only endpoints.
  name: Neon Endpoints API
  phrasing_intents:
  - id: listProjectEndpoints
    intent: List a project's compute endpoints
    question: Which read-write and read-only endpoints exist in my Neon project?
  - id: createProjectEndpoint
    intent: Create a compute endpoint on a branch
    question: How do I add a new compute endpoint to a Neon project?
  - id: getProjectEndpoint
    intent: Get a compute endpoint's details
    question: What host and autoscaling settings does a specific endpoint have?
  - id: updateProjectEndpoint
    intent: Update a compute endpoint's configuration
    question: Can I change the autoscaling settings of an endpoint?
  - id: deleteProjectEndpoint
    intent: Delete a compute endpoint
    question: How do I remove an endpoint I no longer need?
  - id: startProjectEndpoint
    intent: Start a suspended compute endpoint
    question: How do I resume a suspended endpoint?
  - id: suspendProjectEndpoint
    intent: Suspend a compute endpoint
    question: How do I stop an endpoint from consuming compute without deleting it?
  - id: restartProjectEndpoint
    intent: Restart a compute endpoint
    question: How do I restart an endpoint after a configuration change?
  phrasing_ops: 9
  slug: neon-endpoints-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: View and manage operations for a project. Operations track the progress and status of actions performed on project resources.
  name: Neon Operations API
  phrasing_intents:
  - id: listProjectOperations
    intent: List operations on a project
    question: What actions have been run on my Neon project recently?
  - id: getProjectOperation
    intent: Get a project operation's status
    question: Has a particular operation on my project finished?
  phrasing_ops: 2
  slug: neon-operations-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage Neon projects. A project is the top-level object in the Neon hierarchy containing branches, databases, roles, and compute endpoints.
  name: Neon Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my Neon projects
    question: Which Neon projects do I have access to?
  - id: createProject
    intent: Create a Neon project
    question: How do I create a new serverless Postgres project?
  - id: getProject
    intent: Get a Neon project's details
    question: What region and Postgres version is my project on?
  - id: updateProject
    intent: Update a Neon project
    question: Can I rename a project?
  - id: deleteProject
    intent: Delete a Neon project
    question: How do I delete a project and everything in it?
  - id: getConnectionUri
    intent: Get a connection URI for a project
    question: How do I get the connection URI for a project's database?
  phrasing_ops: 6
  slug: neon-projects-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage Postgres roles within a branch. Roles control database access and permissions.
  name: Neon Roles API
  phrasing_intents:
  - id: listProjectBranchRoles
    intent: List roles on a branch
    question: Which PostgreSQL roles exist on a Neon branch?
  - id: createProjectBranchRole
    intent: Create a role on a branch
    question: How do I create a new PostgreSQL role on a branch?
  - id: getProjectBranchRole
    intent: Get a role's details
    question: What are the details of a specific PostgreSQL role on a branch?
  - id: deleteProjectBranchRole
    intent: Delete a role from a branch
    question: How do I remove a PostgreSQL role from a branch?
  - id: resetProjectBranchRolePassword
    intent: Reset a role's password
    question: How do I reset a PostgreSQL role's password on a branch?
  phrasing_ops: 5
  slug: neon-roles-api
artifact_total: 103
asyncapis:
- description: 'Neon Auth webhooks deliver HTTP POST requests when authentication events occur, including OTP delivery, magic link delivery, and user creation. Webhooks can be used to replace built-in email delivery '
  name: Neon Auth Webhook Events
  slug: neon-auth-webhooks-asyncapi
collections:
- collection_type: postman
  name: Neon Management API Keys API
  slug: postman-neon-api-keys-api
- collection_type: postman
  name: Neon Management API Keys Auth API
  slug: postman-neon-auth-api
- collection_type: postman
  name: Neon Management API Keys Branches API
  slug: postman-neon-branches-api
- collection_type: postman
  name: Neon Management API Keys Consumption API
  slug: postman-neon-consumption-api
- collection_type: postman
  name: Neon Management API Keys Data API API
  slug: postman-neon-data-api-api
- collection_type: postman
  name: Neon Management API Keys Databases API
  slug: postman-neon-databases-api
- collection_type: postman
  name: Neon Management API Keys Endpoints API
  slug: postman-neon-endpoints-api
- collection_type: postman
  name: Neon Management API Keys Operations API
  slug: postman-neon-operations-api
- collection_type: postman
  name: Neon Management API Keys Projects API
  slug: postman-neon-projects-api
- collection_type: postman
  name: Neon Management API Keys Roles API
  slug: postman-neon-roles-api
- collection_type: open
  name: Neon Management API Keys API
  slug: open-neon-api-keys-api
- collection_type: open
  name: Neon Management API Keys Auth API
  slug: open-neon-auth-api
- collection_type: open
  name: Neon Management API Keys Branches API
  slug: open-neon-branches-api
- collection_type: open
  name: Neon Management API Keys Consumption API
  slug: open-neon-consumption-api
- collection_type: open
  name: Neon Management API Keys Data API API
  slug: open-neon-data-api-api
- collection_type: open
  name: Neon Management API Keys Databases API
  slug: open-neon-databases-api
- collection_type: open
  name: Neon Management API Keys Endpoints API
  slug: open-neon-endpoints-api
- collection_type: open
  name: Neon Management API
  slug: open-neon-management-api
- collection_type: open
  name: Neon Management API Keys Operations API
  slug: open-neon-operations-api
- collection_type: open
  name: Neon Management API Keys Projects API
  slug: open-neon-projects-api
- collection_type: open
  name: Neon Management API Keys Roles API
  slug: open-neon-roles-api
common:
- group: other
  href: https://artifacts.apis.io/neon/capabilities/neon-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/neon-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/neon/plans/neon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/neon/rate-limits/neon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neon/finops/neon-finops.yml
  title: ''
  type: FinOps
  url: finops/neon-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/neon/overview
- group: agent
  href: https://artifacts.apis.io/neon/agentic-access/neon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/neon/security/neon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/neon/security/neon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neon/security/neon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neon/authentication/neon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neon-authentication.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/neondatabase/agent-skills
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neondatabase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neondatabase
- group: start
  title: ''
  type: Portal
  url: https://neon.com/docs
- group: company
  title: ''
  type: Blog
  url: https://neon.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://neon.com/pricing
- group: start
  title: ''
  type: Login
  url: https://console.neon.tech
- group: start
  title: ''
  type: Signup
  url: https://console.neon.tech/signup
- group: operate
  title: ''
  type: Support
  url: https://neon.com/docs/introduction/support
- group: operate
  title: ''
  type: StatusPage
  url: https://neonstatus.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neon.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neon.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://neon.com
- group: agent
  title: ''
  type: LlmsText
  url: https://api-docs.neon.tech/llms.txt
- group: commercial
  href: https://artifacts.apis.io/neon/terms/neon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neon/eligibility/neon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neon-eligibility.yml
created: '2025-03-07'
description: Neon is a serverless Postgres platform that provides fully managed, scalable PostgreSQL databases optimized for modern cloud and edge application development. Their developer platform offers management APIs, data APIs, authentication services, and serverless drivers for building and automating database-driven workflows.
features:
- 'Free: 100 CU-hours/project, 0.5 GB storage, 60K MAU'
- 'Launch: $0.106/CU-hour, $0.35/GB-month, up to 16 CU autoscale'
- 'Scale: $0.222/CU-hour, up to 56 CU fixed, HIPAA/SOC 2'
- Postgres-compatible (latest versions supported)
- Branching for safe schema changes
- Bottomless storage (S3-backed)
- Compute autoscale to zero
- Read replicas
- pgvector for embeddings
- Neon Auth (Stack Auth integration)
- 'Management API: 700 req/hour/org'
- Connection pooling built-in (PgBouncer)
- Time travel (restore to any point in window)
- Private networking (VPC peering) on Scale
- IP allow rules on Scale
- Acquired by Databricks (Q4 2025)
finops:
- has_sources: true
  method: derived
  name: Neon Finops
  primary_unit: usage-based
  service_category: ''
  slug: neon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neon.png
json_schemas:
- name: ApiKey
  property_count: 5
  slug: neon-apikey
- name: ApiKeyCreateRequest
  property_count: 1
  slug: neon-apikeycreaterequest
- name: ApiKeyCreateResponse
  property_count: 2
  slug: neon-apikeycreateresponse
- name: AuthConfig
  property_count: 4
  slug: neon-authconfig
- name: AuthConfigUpdate
  property_count: 1
  slug: neon-authconfigupdate
- name: Neon Branch
  property_count: 11
  slug: neon-branch
- name: BranchCreateRequest
  property_count: 2
  slug: neon-branchcreaterequest
- name: BranchUpdateRequest
  property_count: 1
  slug: neon-branchupdaterequest
- name: ConnectionUri
  property_count: 2
  slug: neon-connectionuri
- name: ConsumptionHistoryPerAccount
  property_count: 1
  slug: neon-consumptionhistoryperaccount
- name: ConsumptionHistoryPerProject
  property_count: 2
  slug: neon-consumptionhistoryperproject
- name: ConsumptionMetric
  property_count: 6
  slug: neon-consumptionmetric
- name: DataApiConfig
  property_count: 5
  slug: neon-dataapiconfig
- name: DataApiConfigUpdate
  property_count: 5
  slug: neon-dataapiconfigupdate
- name: Database
  property_count: 6
  slug: neon-database
- name: DatabaseCreateRequest
  property_count: 1
  slug: neon-databasecreaterequest
- name: DatabaseUpdateRequest
  property_count: 1
  slug: neon-databaseupdaterequest
- name: Neon Compute Endpoint
  property_count: 14
  slug: neon-endpoint
- name: EndpointCreateRequest
  property_count: 1
  slug: neon-endpointcreaterequest
- name: EndpointUpdateRequest
  property_count: 1
  slug: neon-endpointupdaterequest
- name: OAuthProvider
  property_count: 6
  slug: neon-oauthprovider
- name: OAuthProviderCreateRequest
  property_count: 4
  slug: neon-oauthprovidercreaterequest
- name: OAuthProviderUpdateRequest
  property_count: 3
  slug: neon-oauthproviderupdaterequest
- name: Neon Operation
  property_count: 10
  slug: neon-operation
- name: Pagination
  property_count: 4
  slug: neon-pagination
- name: Neon Project
  property_count: 15
  slug: neon-project
- name: ProjectCreateRequest
  property_count: 1
  slug: neon-projectcreaterequest
- name: ProjectUpdateRequest
  property_count: 1
  slug: neon-projectupdaterequest
- name: Role
  property_count: 6
  slug: neon-role
- name: RoleCreateRequest
  property_count: 1
  slug: neon-rolecreaterequest
json_structures:
- name: Neon Structure
  property_count: 0
  slug: neon-structure
jsonld:
- class_count: 0
  name: Neon Context
  property_count: 7
  slug: neon-context
layout: provider
modified: '2026-09-16'
name: Neon
nav: Providers
network: true
overview: 'Neon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Auth, API Keys API, Auth API, and 10 more. Tagged areas include Database, Serverless, PostgreSQL, Infrastructure, and Authentication.


  The Neon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Neon''s developer surface includes authentication, developer portal, engineering blog, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: Neon Plans Pricing
  plan_count: 5
  slug: neon-plans-pricing
- name: Neon Price Estimates
  plan_count: 0
  slug: neon-price-estimates
random_paper: 16
rate_limits:
- limit_count: 3
  name: Neon Rate Limits
  slug: neon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Neon — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: neon-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Neon — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: neon-jsonschema-spectral-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.45
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 13.6
    contract_quality: 64.4
    developer_ergonomics: 45.7
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/neon/neon-2026-06-20T190138.png
security:
- kind: authentication
  name: Neon Authentication
  slug: neon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Neon Domain Security
  slug: neon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Neon Vulnerability Disclosure
  slug: neon-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Neon Trust Center
  slug: neon-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 9
skills:
- name: claimable-postgres
  slug: claimable-postgres
- name: neon-ai-gateway
  slug: neon-ai-gateway
- name: neon-functions
  slug: neon-functions
- name: neon-object-storage
  slug: neon-object-storage
- name: neon-postgres-branches
  slug: neon-postgres-branches
- name: neon-postgres-egress-optimizer
  slug: neon-postgres-egress-optimizer
- name: neon-postgres
  slug: neon-postgres
- name: neon
  slug: neon
- name: score-eval
  slug: score-eval
slug: neon
tags:
- Database
- Serverless
- PostgreSQL
- Infrastructure
- Authentication
- Edge
website: https://neon.com
---
