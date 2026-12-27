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
    agent_skills: false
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
    mcp_server: verified
    mcp_tool_quality: full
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Convex Agentic Access
  operation_count: 55
  slug: convex-agentic-access
  summary_line: 55 operations · 32 acting
api_count: 3
apis:
- baseURL: wss://{deployment-name}.convex.cloud/api/{clientVersion}/sync
  baseurl_source: declared
  description: The Convex Sync Protocol is the bidirectional WebSocket protocol spoken between Convex client SDKs and the sync worker of a Convex deployment. Clients open a single WebSocket connection to wss://{depl
  name: Convex Sync Protocol
  slug: sync-protocol
- description: The Convex JavaScript SDK is a collection of TypeScript/JavaScript packages for building applications on the Convex backend platform. It includes convex/server for defining backend functions and datab
  name: Convex JavaScript SDK
  slug: javascript-sdk
- description: The Convex Server SDK (convex/server) is the TypeScript library for defining backend logic deployed on Convex. It provides primitives for writing query functions for read-only database access, mutatio
  name: Convex Server SDK
  slug: server-sdk
- baseURL: https://{deployment-name}.convex.cloud
  baseurl_source: declared
  description: Execute action functions for general-purpose server-side operations, including calling external services, performing non-transactional work, and orchestrating other functions.
  name: Convex Actions API
  phrasing_intents:
  - id: executeAction
    intent: Run a server-side action function
    question: How do I call an action function on my Convex backend?
  phrasing_ops: 1
  slug: convex-actions-api
- baseURL: https://{deployment-name}.convex.cloud
  baseurl_source: declared
  description: Create, list, retrieve, update, and delete Convex cloud and local deployments. Deployments are the runtime environments where Convex backend functions execute.
  name: Convex Deployments API
  phrasing_intents:
  - id: listDeployments
    intent: List deployments in a project
    question: Which deployments exist in my project?
  - id: getDeploymentInProjectByProjectId
    intent: Get a deployment in a project by reference
    question: How do I fetch a deployment by its reference within a project?
  - id: getDeploymentInProjectByProjectSlug
    intent: Get a deployment by slug
    question: How do I look up a deployment using the team and project slug?
  - id: createDeployment
    intent: Create a deployment for a project
    question: How do I create a new deployment for my project?
  - id: deleteDeployment
    intent: Delete a deployment
    question: How do I delete a deployment and its data?
  - id: platform_get_deployment
    intent: Get a cloud deployment
    question: What are the details of a cloud deployment?
  - id: updateDeployment
    intent: Update a deployment's properties
    question: How do I change a deployment's class or region?
  - id: transferDeployment
    intent: Transfer a deployment to another project
    question: How do I move a deployment to a different project?
  phrasing_ops: 13
  slug: convex-deployments-api
- baseURL: https://{deployment-name}.convex.cloud
  baseurl_source: declared
  description: Execute any deployed function by its identifier using the unified run endpoint, which accepts the function type implicitly based on the deployed function definition.
  name: Convex Functions API
  phrasing_intents:
  - id: runFunction
    intent: Run any deployed function
    question: How do I call a query, mutation or action function on my Convex backend?
  phrasing_ops: 1
  slug: convex-functions-api
- baseURL: https://{deployment-name}.convex.cloud
  baseurl_source: declared
  description: Execute mutation functions that perform transactional writes to the Convex database. Mutations are strongly consistent and run with ACID guarantees.
  name: Convex Mutations API
  phrasing_intents:
  - id: executeMutation
    intent: Run a database mutation
    question: How do I run a mutation that writes to the database?
  phrasing_ops: 1
  slug: convex-mutations-api
- baseURL: https://{deployment-name}.convex.cloud
  baseurl_source: declared
  description: Create, list, retrieve, and delete Convex projects within a team. Projects group deployments and serve as the top-level organizational unit for Convex applications.
  name: Convex Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a project and its deployments
    question: How do I create a new project on my team?
  - id: getProjectById
    intent: Get a project by ID
    question: How do I look up a project by its ID?
  - id: updateProject
    intent: Rename or relabel a project
    question: How do I rename a project?
  - id: listProjects
    intent: List a team's projects
    question: Which projects does my team have?
  - id: deleteProject
    intent: Delete a project and its deployments
    question: How do I delete a project?
  - id: getProjectBySlug
    intent: Get a project by slug
    question: How do I look up a project by its slug?
  phrasing_ops: 6
  slug: convex-projects-api
- baseURL: https://{deployment-name}.convex.cloud
  baseurl_source: declared
  description: Execute read-only query functions deployed on the Convex backend. Queries run in a transactional, reactive context and return data from the Convex database.
  name: Convex Queries API
  phrasing_intents:
  - id: executeQuery
    intent: Run a read-only query function
    question: How do I run a read-only query on my Convex backend?
  phrasing_ops: 1
  slug: convex-queries-api
- baseURL: https://{deployment-name}.convex.cloud
  baseurl_source: declared
  description: Manage Convex teams, team members, and team-level access tokens. Teams are the billing and administrative unit that owns projects.
  name: Convex Teams API
  phrasing_intents:
  - id: listTeamMembers
    intent: List the members of a team
    question: Who are the members of my team?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team?
  - id: listAuditLogEvents
    intent: List a team's audit log events
    question: Who changed what on my team and when?
  - id: inviteTeamMember
    intent: Invite a person to a team
    question: How do I add a new person to my team by email?
  - id: listPendingTeamInvites
    intent: List pending team invitations
    question: Which invitations to my team are still waiting?
  - id: cancelTeamMemberInvite
    intent: Cancel a pending team invitation
    question: How do I withdraw an invitation sent to the wrong email?
  - id: updateTeamMemberRole
    intent: Change a team member's role
    question: How do I promote a developer to admin?
  phrasing_ops: 7
  slug: convex-teams-api
- baseURL: wss://{deployment-name}.convex.cloud/api/{clientVersion}/sync
  baseurl_source: declared
  description: Create and manage Team Access Tokens used for authenticating Management API requests on behalf of a team.
  name: Convex Access Tokens API
  phrasing_intents:
  - id: listPersonalAccessTokens
    intent: List my personal access tokens
    question: Which personal access tokens have I created?
  - id: createPersonalAccessToken
    intent: Create a personal access token
    question: How do I generate a personal access token for my own account?
  - id: deletePersonalAccessToken
    intent: Delete a personal access token
    question: How do I revoke a personal access token I no longer use?
  - id: listTeamAccessTokens
    intent: List a team's access tokens
    question: Which access tokens has my team created?
  - id: deleteTeamAccessToken
    intent: Delete a team access token
    question: How do I delete a team access token?
  - id: getTokenDetails
    intent: Get the team behind a team token
    question: Which team does a team access token belong to?
  - id: createTeamAccessToken
    intent: Create a team access token
    question: How do I create an access token for my team?
  phrasing_ops: 7
  slug: convex-access-tokens-api
- baseURL: wss://{deployment-name}.convex.cloud/api/{clientVersion}/sync
  baseurl_source: declared
  description: Configure custom domain names for Convex deployments. Supports both convexCloud (function API) and convexSite (HTTP actions) request destinations.
  name: Convex Custom Domains API
  phrasing_intents:
  - id: createCustomDomain
    intent: Add a custom domain to a deployment
    question: How do I point a custom domain at my deployment?
  - id: deleteCustomDomain
    intent: Remove a custom domain from a deployment
    question: How do I stop a custom domain from pointing at my deployment?
  - id: listCustomDomains
    intent: List custom domains on a deployment
    question: Which custom domains are configured for my deployment?
  phrasing_ops: 3
  slug: convex-custom-domains-api
- baseURL: wss://{deployment-name}.convex.cloud/api/{clientVersion}/sync
  baseurl_source: declared
  description: Manage environment variables for a Convex deployment. Environment variables are key-value pairs accessible to backend functions at runtime via process.env. Changes to environment variables take effect
  name: Convex Environment Variables API
  phrasing_intents:
  - id: listDefaultEnvironmentVariables
    intent: List a project's default environment variables
    question: Which environment variables are set by default for my project?
  - id: updateDefaultEnvironmentVariables
    intent: Set default environment variables for a project
    question: How do I set default environment variables for a project?
  - id: listEnvironmentVariables
    intent: List a deployment's environment variables
    question: What environment variables are configured for my current deployment?
  - id: updateEnvironmentVariables
    intent: Set environment variables for a deployment
    question: How do I set environment variables on a deployment?
  - id: deleteEnvironmentVariables
    intent: Delete environment variables from a deployment
    question: How do I remove environment variables from a deployment?
  phrasing_ops: 5
  slug: convex-environment-variables-api
- baseURL: wss://{deployment-name}.convex.cloud/api/{clientVersion}/sync
  baseurl_source: declared
  description: The Custom Roles API from Convex — 4 operation(s) for custom roles.
  name: Convex Custom Roles API
  phrasing_intents:
  - id: createCustomRole
    intent: Create a custom role
    question: How do I create a custom role with its own permission statements?
  - id: listCustomRoles
    intent: List a team's custom roles
    question: Which custom roles exist on my team?
  - id: updateCustomRole
    intent: Update a custom role
    question: How do I rename or change the statements of an existing custom role?
  - id: deleteCustomRole
    intent: Delete a custom role
    question: How do I delete a custom role from a team?
  phrasing_ops: 4
  slug: convex-custom-roles-api
- baseURL: wss://{deployment-name}.convex.cloud/api/{clientVersion}/sync
  baseurl_source: declared
  description: Create, list, and delete deploy keys
  name: Convex Deploy Keys API
  phrasing_intents:
  - id: createDeployKey
    intent: Create a deploy key for a deployment
    question: How do I get a deploy key to push code to a deployment?
  - id: listDeployKeys
    intent: List deploy keys for a deployment
    question: Which deploy keys exist for my deployment?
  - id: deleteDeployKey
    intent: Delete a deploy key from a deployment
    question: How do I revoke a deploy key from a deployment?
  - id: createPreviewDeployKey
    intent: Create a preview deploy key for a project
    question: How do I create a preview deploy key for a project?
  - id: listPreviewDeployKeys
    intent: List preview deploy keys for a project
    question: Which preview deploy keys exist for my project?
  - id: deletePreviewDeployKey
    intent: Delete a preview deploy key from a project
    question: How do I delete a preview deploy key?
  phrasing_ops: 6
  slug: convex-deploy-keys-api
artifact_total: 76
asyncapis:
- description: AsyncAPI description of the Convex WebSocket sync protocol used between Convex client SDKs (browser/Node/React/React Native) and a Convex deployment's sync worker. The client opens a WebSocket to `wss
  name: Convex Sync Protocol
  slug: convex-asyncapi
collections:
- collection_type: postman
  name: Convex Deployment Platform AccessTokens API
  slug: postman-convex-accesstokens-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens Actions API
  slug: postman-convex-actions-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens CustomDomains API
  slug: postman-convex-customdomains-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens DeployKeys API
  slug: postman-convex-deploykeys-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens Deployments API
  slug: postman-convex-deployments-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens EnvironmentVariables API
  slug: postman-convex-environmentvariables-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens Functions API
  slug: postman-convex-functions-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens Mutations API
  slug: postman-convex-mutations-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens Projects API
  slug: postman-convex-projects-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens Queries API
  slug: postman-convex-queries-api
- collection_type: postman
  name: Convex Deployment Platform AccessTokens Teams API
  slug: postman-convex-teams-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens API
  slug: open-convex-accesstokens-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens Actions API
  slug: open-convex-actions-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens CustomDomains API
  slug: open-convex-customdomains-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens DeployKeys API
  slug: open-convex-deploykeys-api
- collection_type: open
  name: Convex Deployment Platform API
  slug: open-convex-deployment-platform-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens Deployments API
  slug: open-convex-deployments-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens EnvironmentVariables API
  slug: open-convex-environmentvariables-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens Functions API
  slug: open-convex-functions-api
- collection_type: open
  name: Convex HTTP API
  slug: open-convex-http-api
- collection_type: open
  name: Convex Management API
  slug: open-convex-management-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens Mutations API
  slug: open-convex-mutations-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens Projects API
  slug: open-convex-projects-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens Queries API
  slug: open-convex-queries-api
- collection_type: open
  name: Convex Deployment Platform AccessTokens Teams API
  slug: open-convex-teams-api
common:
- group: commercial
  href: https://artifacts.apis.io/convex/plans/convex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/convex/rate-limits/convex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convex/finops/convex-finops.yml
  title: ''
  type: FinOps
  url: finops/convex-finops.yml
- group: other
  href: https://artifacts.apis.io/convex/capabilities/convex-capability-edges.yml
  title: Convex Business Capability Map
  type: CapabilityMap
  url: capabilities/convex-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/convex/overview
- group: agent
  href: https://artifacts.apis.io/convex/agentic-access/convex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/convex/security/convex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/convex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/convex/security/convex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/convex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/convex/security/convex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/convex/authentication/convex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convex-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/convex-dev
- group: start
  title: ''
  type: Portal
  url: https://www.convex.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.convex.dev/
- group: company
  title: ''
  type: Website
  url: https://www.convex.dev
- group: start
  title: ''
  type: Login
  url: https://dashboard.convex.dev/
- group: company
  title: ''
  type: Blog
  url: https://stack.convex.dev/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/get-convex
- group: operate
  title: ''
  type: Discord
  url: https://convex.dev/community
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convex.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convex.dev/legal/privacy
- group: docs
  href: https://artifacts.apis.io/convex/json-schema/convex-function-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/convex-function-schema.json
- group: docs
  href: https://artifacts.apis.io/convex/json-schema/convex-deployment-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/convex-deployment-schema.json
- group: design
  href: https://artifacts.apis.io/convex/json-ld/convex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/convex-context.jsonld
- group: design
  href: https://artifacts.apis.io/convex/vocabulary/convex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/convex-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.convex.dev/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://stack.convex.dev/convex-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.convex.dev/llms.txt
- group: other
  href: https://artifacts.apis.io/convex/compliance/convex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/convex-compliance.yml
created: '2026-03-21'
description: Convex is a serverless backend platform that provides a real-time database, cloud functions, and infrastructure for building modern web and mobile applications. It offers a TypeScript-first developer experience with reactive queries, transactional mutations, and integrated file storage, all accessible through a suite of HTTP, management, and deployment APIs alongside JavaScript and server SDKs for full-stack application development. The platform is SOC 2 Type II, HIPAA, and GDPR compliant.
finops:
- has_sources: true
  method: derived
  name: Convex Finops
  primary_unit: developer
  service_category: ''
  slug: convex-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/convex.png
json_schemas:
- name: AccessToken
  property_count: 3
  slug: convex-accesstoken
- name: CreateAccessTokenRequest
  property_count: 1
  slug: convex-createaccesstokenrequest
- name: CreateCloudDeploymentRequest
  property_count: 3
  slug: convex-createclouddeploymentrequest
- name: CreateCustomDomainRequest
  property_count: 2
  slug: convex-createcustomdomainrequest
- name: CreateDeployKeyRequest
  property_count: 2
  slug: convex-createdeploykeyrequest
- name: CreateProjectRequest
  property_count: 4
  slug: convex-createprojectrequest
- name: CustomDomain
  property_count: 2
  slug: convex-customdomain
- name: DeployKey
  property_count: 4
  slug: convex-deploykey
- name: Convex Deployment
  property_count: 9
  slug: convex-deployment
- name: EnvironmentVariable
  property_count: 2
  slug: convex-environmentvariable
- name: Convex Function
  property_count: 4
  slug: convex-function
- name: FunctionErrorResponse
  property_count: 4
  slug: convex-functionerrorresponse
- name: FunctionRequest
  property_count: 3
  slug: convex-functionrequest
- name: FunctionSuccessResponse
  property_count: 3
  slug: convex-functionsuccessresponse
- name: Project
  property_count: 4
  slug: convex-project
- name: RunFunctionRequest
  property_count: 2
  slug: convex-runfunctionrequest
- name: TeamMember
  property_count: 3
  slug: convex-teammember
json_structures:
- name: Convex Structure
  property_count: 0
  slug: convex-structure
jsonld:
- class_count: 0
  name: Convex Context
  property_count: 10
  slug: convex-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.convex.dev over HTTP; 4 tools listed.
  name: Convex MCP Server
  slug: convex
modified: '2026-05-29'
name: Convex
nav: Providers
network: true
overview: 'Convex publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Sync Protocol, Actions API, Deployments API, and 12 more. Tagged areas include Backend, Database, Functions, Real-Time, and Reactive.


  The Convex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 5 Spectral governance rulesets.


  Convex''s developer surface includes authentication, developer portal, documentation, engineering blog, GitHub presence, and 23 more developer resources.'
plans:
- name: Convex Plans Pricing
  plan_count: 3
  slug: convex-plans-pricing
- name: Convex Price Estimates
  plan_count: 0
  slug: convex-price-estimates
random_paper: 19
rate_limits:
- limit_count: 28
  name: Convex Rate Limits
  slug: convex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: Convex — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: convex-asyncapi-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Convex — deployment platform api rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 2
  slug: convex-deployment-platform-api-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Convex — http api rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: convex-http-api-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Convex — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: convex-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Convex — management api rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: convex-management-api-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.65
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.0
    catalog_earned_first_party: 12.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 27.3
    contract_quality: 65.7
    developer_ergonomics: 38.4
    discoverability: 71.7
    operational_transparency: 21.4
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.3
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/convex/convex-2026-06-20T175006.png
security:
- kind: authentication
  name: Convex Authentication
  slug: convex-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Convex Domain Security
  slug: convex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Convex Vulnerability Disclosure
  slug: convex-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Convex Trust Center
  slug: convex-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP, GDPR
slug: convex
tags:
- Backend
- Database
- Functions
- Real-Time
- Reactive
- Serverless
- TypeScript
website: https://www.convex.dev
---
