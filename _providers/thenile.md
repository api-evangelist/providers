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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 3
  name: Nile Agentic Access
  operation_count: 156
  slug: thenile-agentic-access
  summary_line: 156 operations · 78 acting · 3 human-in-the-loop
api_count: 4
apis:
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The auth API from Nile — 10 operation(s) for auth.
  name: Nile Auth API
  phrasing_intents:
  - id: postV2DatabasesByDatabaseAuthSignin
    intent: Sign a user in to a database
    question: How do I authenticate a user and create a session on a database?
  - id: postV2DatabasesByDatabaseAuthSignout
    intent: Sign a user out of a database
    question: How do I end a user's session on a database?
  - id: getV2DatabasesByDatabaseAuthSession
    intent: Get the current session on a database
    question: Is the user still signed in to a database?
  - id: getV2DatabasesByDatabaseAuthCsrf
    intent: Get a CSRF token for a database
    question: Where do I get a CSRF token for a database?
  - id: getV2DatabasesByDatabaseAuthProviders
    intent: List authentication providers for a database
    question: Which sign-in providers does a database support?
  - id: postV2DatabasesByDatabaseAuthCallbackByProvider
    intent: Handle a provider callback after sign-in
    question: How do I finish the sign-in flow after an OAuth callback?
  - id: postV2DatabasesByDatabaseAuthSessionToken
    intent: Refresh a database session token
    question: Can I extend the duration of a user's session on a database?
  - id: verifyMfaChallenge
    intent: Complete an MFA challenge
    question: How do I confirm a second-factor code during login?
  phrasing_ops: 15
  slug: thenile-auth-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The authentication API from Nile — 18 operation(s) for authentication.
  name: Nile Authentication API
  phrasing_intents:
  - id: globalListTenantSSOLocations
    intent: List SSO login URLs across all tenants
    question: Where do users across all tenants in a database log in for SSO?
  - id: globalListTenantSSOProviders
    intent: List SSO providers registered across tenants
    question: Which SSO identity providers are registered for tenants in a database?
  - id: globalGetTenantSSORegistration
    intent: Get a tenant's SSO provider configuration
    question: What are the configuration details of an SSO provider registered for one tenant?
  - id: globalUpdateTenantSSOProvider
    intent: Update a tenant's SSO provider configuration
    question: How do I change the client ID or config URL of an SSO provider for a tenant?
  - id: globalRegisterTenantSSOProvider
    intent: Register an SSO provider for a tenant
    question: How do I add a new identity provider for a tenant's single sign-on?
  - id: globalListTenantSSORegistrations
    intent: List OIDC providers registered for a tenant
    question: Which OIDC identity providers are configured for a specific tenant?
  - id: globalLoginTenantProvider
    intent: Start the OIDC login flow for a tenant
    question: How do I send a tenant user to their identity provider's login page?
  - id: listOIDCProviders
    intent: List OIDC providers in a database
    question: What OIDC identity providers are registered in a database?
  phrasing_ops: 27
  slug: thenile-authentication-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The compute API from Nile — 2 operation(s) for compute.
  name: Nile Compute API
  phrasing_intents:
  - id: listComputeForDatabase
    intent: List dedicated compute instances for a database
    question: Which dedicated compute instances are running on my database?
  - id: createComputeInstance
    intent: Create a dedicated compute instance
    question: How do I add a dedicated compute instance to a database?
  - id: describeComputeInstance
    intent: Describe a dedicated compute instance
    question: What size and status is a specific compute instance?
  - id: updateComputeInstance
    intent: Rename or resize a dedicated compute instance
    question: Can I resize an existing compute instance?
  - id: deleteComputeInstance
    intent: Delete a dedicated compute instance
    question: How do I remove a dedicated compute instance?
  phrasing_ops: 5
  slug: thenile-compute-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The credentials API from Nile — 3 operation(s) for credentials.
  name: Nile Credentials API
  phrasing_intents:
  - id: listCredentials
    intent: List a database's credentials
    question: Which credentials exist for my database?
  - id: createCredential
    intent: Generate a new database credential
    question: How do I create a new credential for a database?
  - id: deleteCredential
    intent: Delete a database credential
    question: How do I remove a credential from a database?
  - id: rotateCredential
    intent: Rotate a database credential
    question: How do I rotate a database credential?
  phrasing_ops: 4
  slug: thenile-credentials-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Databases API from Nile — 18 operation(s) for databases.
  name: Nile Databases API
  phrasing_intents:
  - id: listTenants
    intent: List tenants in a database
    question: Which tenants exist in my database?
  - id: internalGetLogicalDatabase
    intent: Get a logical database
    question: What are the details of a logical database in the data plane?
  - id: internalDeleteLogicalDatabase
    intent: Delete a logical database
    question: How do I delete a logical database and its credentials?
  - id: internalGetDatabaseStatus
    intent: Check a database's creation status
    question: Has my database finished being created yet?
  - id: identifyPrincipal
    intent: Identify the principal behind a token
    question: Who is the user or principal behind my current token?
  - id: listComputeForDatabase
    intent: List dedicated compute instances for a database
    question: Which dedicated compute instances run my database?
  - id: createComputeInstance
    intent: Create a dedicated compute instance
    question: How do I add a dedicated compute instance to my database?
  - id: describeComputeInstance
    intent: Describe a dedicated compute instance
    question: What size and name does a specific compute instance have?
  phrasing_ops: 26
  slug: thenile-databases-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The developers API from Nile — 6 operation(s) for developers.
  name: Nile Developers API
  phrasing_intents:
  - id: listDeveloperInvites
    intent: List developer invites in a workspace
    question: Who has been invited to my workspace as a developer?
  - id: createDeveloperInvite
    intent: Invite a developer to a workspace
    question: How do I invite another developer to join my workspace?
  - id: deleteDeveloperInvite
    intent: Revoke a developer invite
    question: Can I cancel an invitation I sent to a developer?
  - id: resendDeveloperInvite
    intent: Resend a developer invitation
    question: Can I resend an invitation to a developer who didn't get it?
  - id: identifyDeveloper
    intent: Get my developer identity
    question: Which developer am I authenticated as?
  - id: listWorkspaceDevelopers
    intent: List developers in a workspace
    question: Who has access to this workspace?
  - id: removeDeveloper
    intent: Remove a developer from a workspace
    question: How do I take a developer out of a workspace?
  phrasing_ops: 7
  slug: thenile-developers-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The Internal API from Nile — 2 operation(s) for internal.
  name: Nile Internal API
  phrasing_intents:
  - id: listComputeClaims
    intent: List compute claims
    question: Which compute claims were reconciled recently?
  - id: listDatabases
    intent: List databases
    question: Which databases were reconciled recently?
  phrasing_ops: 2
  slug: thenile-internal-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The tenants API from Nile — 7 operation(s) for tenants.
  name: Nile Tenants API
  phrasing_intents:
  - id: globalGetTenant
    intent: Get a tenant in a workspace database
    question: How do I look up a tenant in a workspace database by its slug and database name?
  - id: globalUpdateTenant
    intent: Rename a tenant in a workspace database
    question: Can I rename a tenant in a workspace database?
  - id: globalDeleteTenant
    intent: Delete a tenant from a workspace database
    question: How do I delete a tenant from a workspace database?
  - id: getTenant
    intent: Get a tenant in a database
    question: How do I fetch a tenant from a database by its id?
  - id: updateTenant
    intent: Rename a tenant in a database
    question: Can I change a tenant's name in a database?
  - id: deleteTenant
    intent: Delete a database tenant
    question: How do I remove a tenant from a shared database?
  - id: deleteMe
    intent: Delete the current user from a database
    question: How do I delete the user account I'm signed in as from a database?
  - id: inviteUserToTenant
    intent: Invite a user to a tenant
    question: How do I invite someone to join a tenant?
  phrasing_ops: 14
  slug: thenile-tenants-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The users API from Nile — 27 operation(s) for users.
  name: Nile Users API
  phrasing_intents:
  - id: globalHandleTenantOIDCCallback
    intent: Complete an OIDC login callback for a tenant
    question: How does a tenant user finish the OIDC login flow with the code and state from the provider?
  - id: globalListTenantUsers
    intent: List users in a tenant
    question: Who are the users that belong to a particular tenant?
  - id: globalCreateTenantUser
    intent: Create a user in a tenant
    question: How do I add a new user to a tenant?
  - id: globalGetTenantUser
    intent: Get a user in a tenant
    question: How do I look up one user's details within a tenant?
  - id: globalLoginTenantUser
    intent: Log in a user to a tenant
    question: How does a user authenticate against a tenant?
  - id: globalGetUser
    intent: Get a user by id
    question: How do I fetch a single user's profile from a database?
  - id: globalUpdateUser
    intent: Update a user's profile
    question: How do I change a user's email or name?
  - id: globalDeleteUser
    intent: Delete a user
    question: How do I remove a user from the database?
  phrasing_ops: 37
  slug: thenile-users-api
- baseURL: https://global.thenile.dev
  baseurl_source: declared
  description: The Workspaces API from Nile — 17 operation(s) for workspaces.
  name: Nile Workspaces API
  phrasing_intents:
  - id: globalListTenants
    intent: List tenants in a database
    question: Which tenants exist in a database?
  - id: listDeveloperInvites
    intent: List developer invites in a workspace
    question: Who has been invited to my workspace?
  - id: createDeveloperInvite
    intent: Invite a developer to a workspace
    question: How do I invite a teammate to my workspace?
  - id: deleteDeveloperInvite
    intent: Revoke a developer invite
    question: How do I cancel a developer invitation?
  - id: resendDeveloperInvite
    intent: Resend a developer invitation
    question: How do I resend an invitation to a teammate?
  - id: listWorkspaceComputeMetrics
    intent: Get compute usage metrics for a workspace
    question: How much compute has my workspace used?
  - id: listWorkspaces
    intent: List workspaces I can access
    question: Which workspaces can I use?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace?
  phrasing_ops: 19
  slug: thenile-workspaces-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/thenile/capabilities/thenile-capability-edges.yml
  title: Nile Business Capability Map
  type: CapabilityMap
  url: capabilities/thenile-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thenile/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/thenile/llms/thenile-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thenile-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/thenile/agentic-access/thenile-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thenile-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/thenile/plans/thenile-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thenile-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thenile/rules/thenile-rules.yml
  title: ''
  type: Spectral
  url: rules/thenile-rules.yml
- group: design
  href: https://artifacts.apis.io/thenile/json-ld/thenile-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thenile-context.jsonld
- group: design
  href: https://artifacts.apis.io/thenile/vocabulary/thenile-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thenile-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thenile/data-model/thenile-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thenile-data-model.yml
- group: build
  href: https://artifacts.apis.io/thenile/cli/thenile-cli.yml
  title: ''
  type: CLI
  url: cli/thenile-cli.yml
- group: design
  href: https://artifacts.apis.io/thenile/errors/thenile-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thenile-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thenile/conformance/thenile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thenile-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thenile/llms/thenile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thenile-llms.txt
- group: build
  href: https://artifacts.apis.io/thenile/mcp/thenile-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/thenile-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thenile/mcp/thenile-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thenile-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thenile/well-known/thenile-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thenile-well-known.yml
- group: other
  href: https://artifacts.apis.io/thenile/hosts/thenile-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thenile-hosts.yml
- group: other
  href: https://artifacts.apis.io/thenile/vendors/thenile-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thenile-vendors.yml
- group: build
  href: https://artifacts.apis.io/thenile/packages/thenile-packages.yml
  title: ''
  type: SDKs
  url: packages/thenile-packages.yml
- group: build
  href: https://artifacts.apis.io/thenile/packages/thenile-packages.yml
  title: ''
  type: Packages
  url: packages/thenile-packages.yml
- group: auth
  href: https://artifacts.apis.io/thenile/authentication/thenile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thenile-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thenile/security/thenile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thenile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thenile.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.thenile.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.thenile.dev/docs/api-reference/post-oauth2token
- group: start
  title: ''
  type: GettingStarted
  url: https://www.thenile.dev/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.thenile.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/niledatabase
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thenile.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.thenile.dev/
- group: start
  title: ''
  type: SignUp
  url: https://console.thenile.dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thenile.dev/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thenile.dev/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/thenile/terms/thenile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thenile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thenile/privacy/thenile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thenile-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thenile/eligibility/thenile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thenile-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thenile/ai-preferences/thenile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thenile-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thenile/data-license/thenile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thenile-data-license.yml
created: '2026-10-13'
description: Nile is a serverless PostgreSQL platform re-engineered for multi-tenant B2B applications, offering virtual tenant databases, tenant isolation, vector embeddings, and built-in user and tenant authentication (Nile Auth). Its control-plane REST API manages workspaces, databases, credentials, regions and billing, a database API manages tenants, users and OIDC providers, and a regional auth API powers sign-in, sessions and tenant membership.
finops:
- has_sources: true
  method: derived
  name: Nile Finops
  primary_unit: subscription
  service_category: ''
  slug: thenile-finops
  template: false
image: https://www.thenile.dev/favicon.ico
json_schemas:
- name: APIError
  property_count: 3
  slug: thenile-apierror
- name: CreateBasicUserRequest
  property_count: 7
  slug: thenile-create-basic-user-request
- name: CreateDatabaseRequest
  property_count: 2
  slug: thenile-create-database-request
- name: DedicatedComputeInstance
  property_count: 11
  slug: thenile-dedicated-compute-instance
- name: GetDatabaseResponse
  property_count: 11
  slug: thenile-get-database-response
- name: InternalService
  property_count: 1
  slug: thenile-internal-service
- name: LogicalDatabase
  property_count: 5
  slug: thenile-logical-database
- name: MfaDisableRequest
  property_count: 5
  slug: thenile-mfa-disable-request
- name: MfaSetupResponse
  property_count: 8
  slug: thenile-mfa-setup-response
- name: MfaVerifyRequest
  property_count: 2
  slug: thenile-mfa-verify-request
- name: MfaVerifyResponse
  property_count: 2
  slug: thenile-mfa-verify-response
- name: OIDCProvider
  property_count: 7
  slug: thenile-oidcprovider
- name: OIDCRelyingParty
  property_count: 7
  slug: thenile-oidcrelying-party
- name: TenantSSORegistration
  property_count: 7
  slug: thenile-tenant-ssoregistration
- name: TenantUser
  property_count: 9
  slug: thenile-tenant-user
- name: UnauthenticatedProvisionDatabaseResponse
  property_count: 10
  slug: thenile-unauthenticated-provision-database-response
- name: User
  property_count: 9
  slug: thenile-user
- name: WorkspaceUsageResponse
  property_count: 9
  slug: thenile-workspace-usage-response
jsonld:
- class_count: 86
  name: Thenile Context
  property_count: 167
  slug: thenile-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 13 tools listed.
  name: Nile MCP Server
  slug: nile-mcp-server
modified: '2026-10-13'
name: Nile
nav: Providers
network: true
overview: 'Nile publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, Authentication API, Compute API, and 7 more. Tagged areas include Company, Database, PostgreSQL, Serverless, and Multi-Tenant.


  The Nile catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nile''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Nile Plans Pricing
  plan_count: 4
  slug: thenile-plans-pricing
- name: Nile Price Estimates
  plan_count: 0
  slug: thenile-price-estimates
random_paper: 25
rate_limits:
- limit_count: 0
  name: Nile Rate Limits
  slug: thenile-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Nile API Rules
  rule_count: 14
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 7
  slug: thenile-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.93
  coverage:
    artifact_dirs: 38
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 59.9
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 40.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thenile/thenile-2026-11-03T144624.png
security:
- kind: authentication
  name: Nile Authentication
  slug: thenile-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Nile Domain Security
  slug: thenile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: thenile-manage-tenant-users
  slug: thenile-manage-tenant-users
  url: https://artifacts.apis.io/thenile/skills/thenile-manage-tenant-users.md
- name: thenile-provision-database
  slug: thenile-provision-database
  url: https://artifacts.apis.io/thenile/skills/thenile-provision-database.md
slug: thenile
tags:
- Company
- Database
- PostgreSQL
- Serverless
- Multi-Tenant
- Authentication
- B2B SaaS
website: https://www.thenile.dev
---
