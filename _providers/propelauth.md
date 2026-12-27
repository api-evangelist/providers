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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 3
  name: PropelAuth Agentic Access
  operation_count: 54
  slug: propelauth-agentic-access
  summary_line: 54 operations · 33 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Backend REST API for issuing, validating, listing, updating, and revoking end-user API keys that PropelAuth manages on behalf of your users and tenant organizations. Includes personal and org-scoped k
  name: PropelAuth End-User API Keys API
  phrasing_intents:
  - id: fetchActiveApiKeys
    intent: List a user's active API keys
    question: Which API keys are still active for a user?
  - id: createApiKey
    intent: Create an API key for a user or organization
    question: How do I issue a new API key for a user?
  - id: fetchApiKey
    intent: Get one API key's metadata
    question: Can I look up a single API key's metadata?
  - id: updateApiKey
    intent: Change an API key's expiry or metadata
    question: Can I extend the expiry of an existing API key?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I revoke an API key so it stops working?
  - id: fetchExpiredApiKeys
    intent: List a user's expired API keys
    question: Which API keys for a user have expired or been revoked?
  - id: importApiKey
    intent: Import a legacy API key
    question: How do I bring an existing API key from a legacy system into PropelAuth?
  phrasing_ops: 7
  slug: propelauth-api-keys-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Mint short-lived access tokens for impersonation and testing
  name: PropelAuth Access Tokens API
  phrasing_intents:
  - id: createAccessToken
    intent: Create a short-lived access token for a user
    question: How do I mint a temporary access token for a user to test my app?
  phrasing_ops: 1
  slug: propelauth-access-tokens-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: OpenID Connect discovery
  name: PropelAuth Discovery API
  phrasing_intents:
  - id: oidcDiscovery
    intent: Get the OpenID Connect discovery document
    question: Where do I find the OpenID Connect configuration for my PropelAuth tenant?
  phrasing_ops: 1
  slug: propelauth-discovery-api
- baseURL: https://auth.example.com
  baseurl_source: spec
  description: RFC 7591 dynamic client registration
  name: PropelAuth Dynamic Client Registration API
  phrasing_intents:
  - id: mcpRegister
    intent: Register an MCP client dynamically
    question: How do I register an MCP client for my AI agent?
  phrasing_ops: 1
  slug: propelauth-dynamic-client-registration-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Inspect PropelAuth dashboard employees (internal team)
  name: PropelAuth Employees API
  phrasing_intents:
  - id: fetchEmployeeById
    intent: Look up a dashboard employee by ID
    question: How do I look up a PropelAuth dashboard employee by their employee ID?
  phrasing_ops: 1
  slug: propelauth-employees-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Inspect and revoke pending organization invites
  name: PropelAuth Invites API
  phrasing_intents:
  - id: inviteUserToOrg
    intent: Invite a user to an organization
    question: How do I invite a new person to my organization by email?
  - id: inviteUserToOrgById
    intent: Invite an existing user to an organization
    question: How do I add a user who already has an account to an organization?
  - id: fetchPendingInvites
    intent: List pending organization invites
    question: Which invites are still waiting to be accepted in my organization?
  - id: revokePendingOrgInvite
    intent: Revoke a pending organization invite
    question: How do I cancel an invite someone never accepted?
  phrasing_ops: 4
  slug: propelauth-invites-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Issue one-time magic links for login flows
  name: PropelAuth Magic Links API
  phrasing_intents:
  - id: createMagicLink
    intent: Send a magic sign-in link
    question: How do I send a one-time magic link to a user?
  phrasing_ops: 1
  slug: propelauth-magic-links-api
- baseURL: https://auth.example.com
  baseurl_source: spec
  description: OAuth 2.1 flows for MCP clients
  name: PropelAuth MCP OAuth 2.1 API
  phrasing_intents:
  - id: mcpAuthorize
    intent: Start an MCP authorization code flow
    question: How does an MCP client start an OAuth 2.1 authorization code flow with PKCE?
  - id: mcpToken
    intent: Exchange an MCP authorization code for tokens
    question: How does an MCP client exchange an authorization code for access and refresh tokens?
  - id: mcpIntrospect
    intent: Introspect an MCP access token
    question: How can an MCP server validate an access token and see which user and organization it belongs to?
  phrasing_ops: 3
  slug: propelauth-mcp-oauth-2-1-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Add, remove, invite, and change roles for users within an organization
  name: PropelAuth Members API
  phrasing_intents:
  - id: fetchUsersInOrg
    intent: List users in an organization
    question: Which users belong to my organization?
  - id: addUserToOrg
    intent: Add a user to an organization
    question: How do I add an existing user to an organization?
  - id: changeRole
    intent: Change a user's role in an organization
    question: How do I promote a member to admin in my organization?
  - id: removeUserFromOrg
    intent: Remove a user from an organization
    question: How do I remove a member from my organization?
  phrasing_ops: 4
  slug: propelauth-members-api
- baseURL: https://auth.example.com
  baseurl_source: spec
  description: Authorization server metadata discovery
  name: PropelAuth Metadata API
  phrasing_intents:
  - id: mcpAuthServerMetadata
    intent: Get OAuth 2.1 authorization server metadata
    question: Which OAuth 2.1 scopes and grant types does the authorization server support?
  phrasing_ops: 1
  slug: propelauth-metadata-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Migrate users from external authentication providers
  name: PropelAuth Migration API
  phrasing_intents:
  - id: migrateUser
    intent: Import a user from another auth provider
    question: How do I bring a user from my old auth system into PropelAuth?
  - id: migrateUserPassword
    intent: Attach a legacy password hash to a user
    question: How do I add a hashed password to a user I already imported?
  phrasing_ops: 2
  slug: propelauth-migration-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Create, read, update, and delete tenant organizations
  name: PropelAuth Organizations API
  phrasing_intents:
  - id: createOrg
    intent: Create a tenant organization
    question: How do I create a new tenant organization in PropelAuth?
  - id: fetchOrg
    intent: Get a tenant organization
    question: What are the details of a specific organization?
  - id: updateOrg
    intent: Update a tenant organization
    question: How do I change the name or domain of an existing organization?
  - id: deleteOrg
    intent: Delete a tenant organization
    question: How do I permanently delete an organization?
  - id: fetchOrgs
    intent: List tenant organizations
    question: Which organizations exist in my PropelAuth instance?
  phrasing_ops: 5
  slug: propelauth-organizations-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Manage custom role mappings per organization
  name: PropelAuth Role Mappings API
  phrasing_intents:
  - id: fetchRoleMappings
    intent: List custom role mappings
    question: Which custom role mappings are configured in my project?
  phrasing_ops: 1
  slug: propelauth-role-mappings-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Manage user sessions and forced logout
  name: PropelAuth Sessions API
  phrasing_intents:
  - id: logoutAllUserSessions
    intent: Invalidate all sessions for a user
    question: How do I force a user out of every session at once?
  phrasing_ops: 1
  slug: propelauth-sessions-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Inspect API key usage statistics
  name: PropelAuth Usage API
  phrasing_intents:
  - id: fetchApiKeyUsage
    intent: Get usage stats for end-user API keys
    question: How many times has a given end-user API key been validated?
  phrasing_ops: 1
  slug: propelauth-usage-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Create, query, update, disable, delete, and inspect users
  name: PropelAuth Users API
  phrasing_intents:
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my PropelAuth instance?
  - id: fetchUserById
    intent: Get a user by ID
    question: How do I look up a user's profile from their user ID?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's name or picture URL?
  - id: deleteUser
    intent: Permanently delete a user
    question: How do I permanently remove a user?
  - id: fetchUserByEmail
    intent: Get a user by email
    question: How do I find a user by their email address?
  - id: fetchUserByUsername
    intent: Look up a user by username
    question: How can I find the user with a given username?
  - id: queryUsers
    intent: Search users
    question: How do I find users whose email contains a substring?
  - id: updateUserEmail
    intent: Change a user's email
    question: How do I change a user's email address?
  phrasing_ops: 14
  slug: propelauth-users-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Validate end-user, personal, organization, and imported API keys
  name: PropelAuth Validation API
  phrasing_intents:
  - id: validateApiKey
    intent: Validate an end-user API key
    question: How do I check whether an end-user API key is valid before letting a request through?
  - id: validateImportedApiKey
    intent: Validate an imported API key
    question: How do I validate an API key I imported from another auth system?
  phrasing_ops: 2
  slug: propelauth-validation-api
- baseURL_template: https://{authId}.propelauthtest.com
  baseurl_source: spec_template
  description: Authorize, token, refresh, and userinfo endpoints
  name: PropelAuth O Auth2 API
  phrasing_intents:
  - id: authorize
    intent: Start the OAuth login flow
    question: How do I send a user to the login page to get an authorization code?
  - id: token
    intent: Exchange a code or refresh token for tokens
    question: How do I turn an authorization code into an access token?
  - id: userInfo
    intent: Get the logged-in user's profile
    question: How do I get the current user's profile from a bearer token?
  - id: logout
    intent: Invalidate a refresh token
    question: How do I revoke a user's refresh token on the backend?
  phrasing_ops: 4
  slug: propelauth-oauth2-api
arazzos:
- description: Create a user, fetch it back, then enrich the profile with a follow-up update.
  name: PropelAuth Create And Update User
  slug: propelauth-create-and-update-user-workflow
- description: Resolve an existing user by email, create a new org, and invite that user in by ID.
  name: PropelAuth Invite Existing User By ID
  slug: propelauth-invite-existing-user-by-id-workflow
- description: Create an organization, email an invite to a user, and confirm the invite is pending.
  name: PropelAuth Invite User To Org
  slug: propelauth-invite-user-to-org-workflow
- description: Create a new user, then mint a one-time magic link to sign them in.
  name: PropelAuth Issue Magic Link For New User
  slug: propelauth-issue-magic-link-for-new-user-workflow
- description: Import a user from an external auth system, resolve their ID, then attach a legacy password hash.
  name: PropelAuth Migrate User With Password
  slug: propelauth-migrate-user-with-password-workflow
- description: Resolve a user by email, remove them from an org, and confirm the remaining membership.
  name: PropelAuth Offboard User From Org
  slug: propelauth-offboard-user-from-org-workflow
- description: Create a user, create an organization, and add the user to it with a role.
  name: PropelAuth Onboard User Into Org
  slug: propelauth-onboard-user-into-org-workflow
- description: Find a user by email, change their role within an org, and confirm the new role.
  name: PropelAuth Promote Org Member
  slug: propelauth-promote-org-member-workflow
- description: Create an organization, issue an API key bound to it, then read the key's metadata back.
  name: PropelAuth Provision Org API Key
  slug: propelauth-provision-org-api-key-workflow
- description: Stand up a new organization, create its first admin user, add them, and verify membership.
  name: PropelAuth Provision Org With Admin
  slug: propelauth-provision-org-with-admin-workflow
- description: Find a pending invite for an org and revoke it when one is outstanding.
  name: PropelAuth Revoke Pending Invite
  slug: propelauth-revoke-pending-invite-workflow
- description: Find a user's active API key, revoke it, and issue a fresh replacement.
  name: PropelAuth Rotate User API Key
  slug: propelauth-rotate-user-api-key-workflow
- description: Look a user up by email and update them if they exist, otherwise create them.
  name: PropelAuth Upsert User By Email
  slug: propelauth-upsert-user-by-email-workflow
artifact_total: 95
collections:
- collection_type: postman
  name: PropelAuth End-User API Keys API
  slug: postman-propelauth-api-keys-api
- collection_type: postman
  name: PropelAuth MCP Authentication API
  slug: postman-propelauth-mcp-api
- collection_type: postman
  name: PropelAuth OAuth2 API
  slug: postman-propelauth-oauth2-api
- collection_type: postman
  name: PropelAuth Organization API
  slug: postman-propelauth-org-api
- collection_type: postman
  name: PropelAuth User API
  slug: postman-propelauth-user-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens API
  slug: open-propelauth-access-tokens-api
- collection_type: open
  name: PropelAuth End-User Access Tokens API Keys API
  slug: open-propelauth-api-keys-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Discovery API
  slug: open-propelauth-discovery-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Dynamic Client Registration API
  slug: open-propelauth-dynamic-client-registration-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Employees API
  slug: open-propelauth-employees-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Invites API
  slug: open-propelauth-invites-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Magic Links API
  slug: open-propelauth-magic-links-api
- collection_type: open
  name: PropelAuth MCP Authentication API
  slug: open-propelauth-mcp-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens MCP OAuth 2.1 API
  slug: open-propelauth-mcp-oauth-2-1-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Members API
  slug: open-propelauth-members-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Metadata API
  slug: open-propelauth-metadata-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Migration API
  slug: open-propelauth-migration-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens OAuth2 API
  slug: open-propelauth-oauth2-api
- collection_type: open
  name: PropelAuth Organization API
  slug: open-propelauth-org-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Organizations API
  slug: open-propelauth-organizations-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Role Mappings API
  slug: open-propelauth-role-mappings-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Sessions API
  slug: open-propelauth-sessions-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Usage API
  slug: open-propelauth-usage-api
- collection_type: open
  name: PropelAuth User API
  slug: open-propelauth-user-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Users API
  slug: open-propelauth-users-api
- collection_type: open
  name: PropelAuth End-User API Keys Access Tokens Validation API
  slug: open-propelauth-validation-api
common:
- group: other
  href: https://artifacts.apis.io/propelauth/capabilities/propelauth-capability-edges.yml
  title: PropelAuth Business Capability Map
  type: CapabilityMap
  url: capabilities/propelauth-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.propelauth.com/
- group: agent
  href: https://artifacts.apis.io/propelauth/agentic-access/propelauth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propelauth-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/propelauth/security/propelauth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/propelauth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/propelauth/security/propelauth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propelauth-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/propelauth/authentication/propelauth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propelauth-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/propelauth/overview
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-create-and-update-user-workflow.yml
  title: PropelAuth Create And Update User
  type: Arazzo
  url: arazzo/propelauth-create-and-update-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-invite-existing-user-by-id-workflow.yml
  title: PropelAuth Invite Existing User By ID
  type: Arazzo
  url: arazzo/propelauth-invite-existing-user-by-id-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-invite-user-to-org-workflow.yml
  title: PropelAuth Invite User To Org
  type: Arazzo
  url: arazzo/propelauth-invite-user-to-org-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-issue-magic-link-for-new-user-workflow.yml
  title: PropelAuth Issue Magic Link For New User
  type: Arazzo
  url: arazzo/propelauth-issue-magic-link-for-new-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-migrate-user-with-password-workflow.yml
  title: PropelAuth Migrate User With Password
  type: Arazzo
  url: arazzo/propelauth-migrate-user-with-password-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-offboard-user-from-org-workflow.yml
  title: PropelAuth Offboard User From Org
  type: Arazzo
  url: arazzo/propelauth-offboard-user-from-org-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-onboard-user-into-org-workflow.yml
  title: PropelAuth Onboard User Into Org
  type: Arazzo
  url: arazzo/propelauth-onboard-user-into-org-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-promote-org-member-workflow.yml
  title: PropelAuth Promote Org Member
  type: Arazzo
  url: arazzo/propelauth-promote-org-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-provision-org-api-key-workflow.yml
  title: PropelAuth Provision Org API Key
  type: Arazzo
  url: arazzo/propelauth-provision-org-api-key-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-provision-org-with-admin-workflow.yml
  title: PropelAuth Provision Org With Admin
  type: Arazzo
  url: arazzo/propelauth-provision-org-with-admin-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-revoke-pending-invite-workflow.yml
  title: PropelAuth Revoke Pending Invite
  type: Arazzo
  url: arazzo/propelauth-revoke-pending-invite-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-rotate-user-api-key-workflow.yml
  title: PropelAuth Rotate User API Key
  type: Arazzo
  url: arazzo/propelauth-rotate-user-api-key-workflow.yml
- group: design
  href: https://artifacts.apis.io/propelauth/arazzo/propelauth-upsert-user-by-email-workflow.yml
  title: PropelAuth Upsert User By Email
  type: Arazzo
  url: arazzo/propelauth-upsert-user-by-email-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.propelauth.com
- group: docs
  title: PropelAuth Docs
  type: Documentation
  url: https://docs.propelauth.com
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.propelauth.com/getting-started
- group: docs
  title: Reference Documentation
  type: Documentation
  url: https://docs.propelauth.com/reference
- group: docs
  title: Backend API — Getting Started
  type: Documentation
  url: https://docs.propelauth.com/reference/api/getting-started
- group: docs
  title: User API Reference
  type: Documentation
  url: https://docs.propelauth.com/reference/api/user
- group: docs
  title: Organization API Reference
  type: Documentation
  url: https://docs.propelauth.com/reference/api/org
- group: docs
  title: API Keys Reference
  type: Documentation
  url: https://docs.propelauth.com/reference/api/apikey
- group: docs
  title: OAuth2 API Reference
  type: Documentation
  url: https://docs.propelauth.com/reference/api/oauth2
- group: docs
  title: MCP Authentication Overview
  type: Documentation
  url: https://docs.propelauth.com/mcp-authentication/overview
- group: commercial
  title: PropelAuth Pricing
  type: Pricing
  url: https://www.propelauth.com/pricing
- group: operate
  title: PropelAuth Status
  type: StatusPage
  url: https://status.propelauth.com/
- group: operate
  title: PropelAuth Status RSS
  type: StatusPage
  url: https://status.propelauth.com/default/history.rss
- group: company
  title: PropelAuth Blog
  type: Blog
  url: https://www.propelauth.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.propelauth.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propelauth.com/legal/privacy-policy
- group: start
  title: Sign Up
  type: Signup
  url: https://auth.propelauth.com/en/signup
- group: docs
  title: Bring Your Own Auth
  type: Documentation
  url: https://byo.propelauth.com
- group: docs
  title: Postman Collection
  type: Documentation
  url: https://docs.propelauth.com/files/PropelAuth.postman_collection.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PropelAuth
- group: build
  title: React SDK
  type: SDKs
  url: https://github.com/PropelAuth/react
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://github.com/PropelAuth/javascript
- group: build
  title: Next.js SDK (App + Pages Router)
  type: SDKs
  url: https://github.com/PropelAuth/nextjs
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/PropelAuth/node
- group: build
  title: Express Middleware
  type: SDKs
  url: https://github.com/PropelAuth/express
- group: build
  title: FastAPI SDK
  type: SDKs
  url: https://github.com/PropelAuth/propelauth-fastapi
- group: build
  title: Flask SDK
  type: SDKs
  url: https://github.com/PropelAuth/propelauth-flask
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/PropelAuth/propelauth-py
- group: build
  title: Django REST Framework SDK
  type: SDKs
  url: https://github.com/PropelAuth/propelauth-django-rest-framework
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/PropelAuth/propelauth-go
- group: build
  title: Rust Crate
  type: SDKs
  url: https://github.com/PropelAuth/rust
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/PropelAuth/dotnet
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/PropelAuth/propelauth-rb
- group: build
  title: Cloudflare Worker SDK
  type: SDKs
  url: https://github.com/PropelAuth/cloudflare-worker
- group: build
  title: Frontend APIs
  type: SDKs
  url: https://github.com/PropelAuth/frontend-apis
- group: build
  title: Node Backend APIs
  type: SDKs
  url: https://github.com/PropelAuth/node-apis
- group: build
  title: PropelAuth CLI
  type: Tools
  url: https://github.com/PropelAuth/cli
- group: build
  title: Terraform Provider
  type: Tools
  url: https://github.com/PropelAuth/terraform-provider-propelauth
- group: build
  title: BYO Auth (Go)
  type: Tools
  url: https://github.com/PropelAuth/byo-go
- group: build
  title: BYO Auth (Java)
  type: Tools
  url: https://github.com/PropelAuth/propelauth-byo-java
- group: build
  title: React Base Elements
  type: Tools
  url: https://github.com/PropelAuth/base-elements
- group: docs
  title: Documentation Source
  type: Documentation
  url: https://github.com/PropelAuth/documentation
- group: build
  title: React Frontend Starter
  type: CodeExamples
  url: https://github.com/PropelAuth/react-frontend-starter
- group: build
  title: Express Backend Starter
  type: CodeExamples
  url: https://github.com/PropelAuth/express-backend-starter
- group: build
  title: Flask Backend Starter
  type: CodeExamples
  url: https://github.com/PropelAuth/flask-backend-starter
- group: build
  title: FastAPI Backend Starter
  type: CodeExamples
  url: https://github.com/PropelAuth/fastapi-backend-starter
- group: build
  title: Python Chalice Backend Starter
  type: CodeExamples
  url: https://github.com/PropelAuth/python-chalice-backend-starter
- group: build
  title: Rust Axum Starter
  type: CodeExamples
  url: https://github.com/PropelAuth/rust-axum-starter
- group: build
  title: RedwoodJS Starter
  type: CodeExamples
  url: https://github.com/PropelAuth/redwood
- group: build
  title: PostGraphile Starter
  type: CodeExamples
  url: https://github.com/PropelAuth/postgraphile-propelauth-starter
- group: build
  title: Next.js Example App
  type: CodeExamples
  url: https://github.com/PropelAuth/nextjs-example-app
- group: build
  title: React + Express Comment Example
  type: CodeExamples
  url: https://github.com/PropelAuth/react-express-comment-example
- group: build
  title: GenAI API Keys Demo
  type: CodeExamples
  url: https://github.com/PropelAuth/demo-genai-api-keys
- group: build
  title: B2B Coupon Generator Demo
  type: CodeExamples
  url: https://github.com/PropelAuth/demo-b2b-coupon-generator
- group: build
  title: Windows Login Pages
  type: CodeExamples
  url: https://github.com/PropelAuth/windows-login-pages
- group: commercial
  href: https://artifacts.apis.io/propelauth/plans/propelauth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propelauth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/propelauth/rate-limits/propelauth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/propelauth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/propelauth/finops/propelauth-finops.yml
  title: ''
  type: FinOps
  url: finops/propelauth-finops.yml
- group: design
  href: https://artifacts.apis.io/propelauth/vocabulary/propelauth-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propelauth-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/propelauth/rules/propelauth-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/propelauth-rules.yml
- group: other
  href: https://artifacts.apis.io/propelauth/compliance/propelauth-compliance.yml
  title: ''
  type: Attestations
  url: compliance/propelauth-compliance.yml
created: '2026-05-25T00:00:00.000Z'
description: PropelAuth is a B2B SaaS authentication and multi-tenant user management platform purpose-built for organizations that sell to other organizations. It provides hosted login UIs, first-class organizations / tenants with custom roles and permissions, enterprise SSO via SAML and OIDC, SCIM directory sync, end-user API keys with validation and usage reporting, OAuth 2.0 / OpenID Connect identity-provider endpoints, and OAuth 2.1 MCP server authentication with dynamic client registration for AI agents. Backend SDKs span Node, Express, FastAPI, Flask, Django REST Framework, Python, Go, Rust, .NET, Ruby, and Cloudflare Workers; frontend SDKs cover React, JavaScript, and Next.js (App + Pages Router). A Terraform provider and official CLI back infrastructure-as-code workflows. Pricing starts free with 10,000 MAU and scales through Growth ($150/mo) and Growth Plus ($500/mo) to custom Enterprise contracts.
examples:
- key_count: 2
  name: PropelAuth Create Magic Link Example
  slug: propelauth-create-magic-link-example
- key_count: 2
  name: PropelAuth Create Org Example
  slug: propelauth-create-org-example
- key_count: 2
  name: PropelAuth Create User Example
  slug: propelauth-create-user-example
- key_count: 2
  name: PropelAuth Validate Api Key Example
  slug: propelauth-validate-api-key-example
features:
- Hosted, customizable login UIs for B2B SaaS
- First-class organizations / tenants with custom roles and granular permissions (RBAC)
- End-user API keys (personal and org-scoped) with validation, usage stats, and import of legacy keys
- Enterprise SSO via SAML and OIDC with self-service per-organization setup (Okta, Entra ID, etc.)
- SCIM directory sync for enterprise customers (Growth Plus and Enterprise tiers)
- MCP server authentication via OAuth 2.1, PKCE, dynamic client registration, and token introspection
- User impersonation with audit trail and alerting
- Multi-factor authentication (TOTP) enforceable per organization
- Magic links and password authentication with configurable password policies
- Per-organization 2FA enforcement and session controls
- OAuth 2.0 / OpenID Connect identity-provider endpoints including discovery
- User migration from external auth providers (bcrypt, argon2, scrypt, pbkdf2, firebase scrypt)
- Separate staging environment included on Growth tier and above
- Custom domain on the free tier
- Backend SDKs for Node, Express, FastAPI, Flask, Django REST Framework, Python, Go, Rust, .NET, Ruby, and Cloudflare Workers
- Frontend SDKs for React, JavaScript, and Next.js (App + Pages Router)
- Official PropelAuth CLI and Terraform provider for infrastructure-as-code
- Postman collection for the entire backend API
- 10,000 MAU included on every tier; overage $0.05/MAU on Growth and Growth Plus
- Advanced API Keys add-on for 5,000,000 monthly validations
- Bring-Your-Own-Auth deployment mode (`byo.propelauth.com`)
finops:
- has_sources: true
  method: derived
  name: PropelAuth Finops
  primary_unit: mau
  service_category: ''
  slug: propelauth-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/propelauth.png
json_schemas:
- name: PropelAuth End-User API Key
  property_count: 7
  slug: propelauth-api-key
- name: PropelAuth Organization
  property_count: 14
  slug: propelauth-org
- name: PropelAuth User
  property_count: 19
  slug: propelauth-user
jsonld:
- class_count: 0
  name: Propelauth Context
  property_count: 4
  slug: propelauth-context
layout: provider
modified: '2026-09-16'
name: PropelAuth
nav: Providers
network: true
overview: 'PropelAuth publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including End-User API Keys API, Access Tokens API, Discovery API, and 15 more. Tagged areas include Authentication, Identity, B2B, Multi-Tenancy, and Authorization.


  The PropelAuth catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  PropelAuth''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, signup flow, and 74 more developer resources.'
plans:
- name: PropelAuth Plans Pricing
  plan_count: 4
  slug: propelauth-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: PropelAuth Rate Limits
  slug: propelauth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PropelAuth — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: propelauth-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: PropelAuth API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: propelauth-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.55
  coverage:
    artifact_dirs: 29
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 27.3
    contract_quality: 69.4
    developer_ergonomics: 61.6
    discoverability: 69.6
    operational_transparency: 31.0
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 83.3
      derived: 0
      marker_coverage: 0.0
      total: 18
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/propelauth/propelauth-2026-06-20T192214.png
security:
- kind: authentication
  name: PropelAuth Authentication
  slug: propelauth-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PropelAuth Domain Security
  slug: propelauth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PropelAuth Trust Center
  slug: propelauth-trust-center
  summary_line: SOC 2, GDPR
slug: propelauth
tags:
- Authentication
- Identity
- B2B
- Multi-Tenancy
- Authorization
- RBAC
- SSO
- SCIM
- MCP
- APIKeys
- Identity Federation
website: https://www.propelauth.com/
---
