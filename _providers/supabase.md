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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Supabase Agentic Access
  operation_count: 78
  slug: supabase-agentic-access
  summary_line: 78 operations · 48 acting
api_count: 6
apis:
- description: 'The Supabase Realtime API provides WebSocket-based subscriptions for real-time data changes from PostgreSQL databases. It supports three channel types: database change events (INSERT/UPDATE/DELETE on '
  name: Supabase Realtime API
  slug: realtime-api
- baseURL_template: https://{project_ref}.supabase.co/auth/v1
  baseurl_source: spec_template
  description: Administrative endpoints for managing users. Requires service_role key.
  name: Supabase Admin API
  phrasing_intents:
  - id: adminListUsers
    intent: List all users in the project
    question: How do I see every user in my Supabase project?
  - id: adminCreateUser
    intent: Create a user without email confirmation
    question: How do I create a user without sending them an email confirmation?
  - id: adminGetUser
    intent: Get a user by ID
    question: How do I look up a single user's profile by UUID?
  - id: adminUpdateUser
    intent: Update a user's profile or role
    question: How do I change a user's email or password?
  - id: adminDeleteUser
    intent: Permanently delete a user
    question: How do I permanently remove a user and all their data?
  - id: inviteUser
    intent: Invite a user by email
    question: How do I invite someone to sign up with an email link?
  phrasing_ops: 6
  slug: supabase-admin-api
- baseURL_template: https://{project_ref}.supabase.co/auth/v1
  baseurl_source: spec_template
  description: User signup, signin, and token management endpoints.
  name: Supabase Authentication API
  phrasing_intents:
  - id: signUp
    intent: Sign up a new user
    question: How do I create a new user account with an email and password?
  - id: signIn
    intent: Sign in a user and get session tokens
    question: How do I authenticate a user and get an access and refresh token?
  - id: sendOtp
    intent: Send a one-time password
    question: How do I send a one-time password to a user's email or phone?
  - id: sendMagicLink
    intent: Send a magic link for passwordless login
    question: How do I send a magic link to a user's email for passwordless login?
  - id: recoverPassword
    intent: Send a password recovery email
    question: How do I send a password reset link to a user?
  - id: verifyOtp
    intent: Verify an OTP or token hash
    question: How do I verify a one-time password a user received by email or SMS?
  - id: verifyOtpRedirect
    intent: Verify an OTP from a magic link redirect
    question: How do I verify a magic link token hash from a redirect URL?
  - id: signOut
    intent: Sign out a user and invalidate their session
    question: How do I sign a user out and invalidate their refresh token?
  phrasing_ops: 8
  slug: supabase-authentication-api
- baseURL_template: https://{project_ref}.supabase.co/storage/v1
  baseurl_source: spec_template
  description: Manage storage buckets that organize files and folders. Buckets can be public or private and have configurable file size limits and allowed MIME types.
  name: Supabase Buckets API
  phrasing_intents:
  - id: listBuckets
    intent: List storage buckets
    question: Which storage buckets exist in my Supabase project?
  - id: createBucket
    intent: Create a storage bucket
    question: How do I create a new bucket to store images?
  - id: getBucket
    intent: Get a storage bucket's details
    question: What visibility and file size limit does a bucket have?
  - id: updateBucket
    intent: Update a storage bucket
    question: How do I make an existing bucket public?
  - id: deleteBucket
    intent: Delete an empty storage bucket
    question: How do I delete a bucket that has no files left?
  - id: emptyBucket
    intent: Empty a storage bucket
    question: How do I clear all files out of a bucket without deleting it?
  phrasing_ops: 6
  slug: supabase-buckets-api
- baseURL_template: https://{project_ref}.supabase.co/auth/v1
  baseurl_source: spec_template
  description: Server configuration and settings endpoints.
  name: Supabase Configuration API
  phrasing_intents:
  - id: getSettings
    intent: Get the auth server settings
    question: Which OAuth providers are enabled on my auth server?
  phrasing_ops: 1
  slug: supabase-configuration-api
- baseURL: https://api.supabase.com
  baseurl_source: spec
  description: Manage database configurations, migrations, and extensions.
  name: Supabase Database API
  phrasing_intents:
  - id: listDatabaseMigrations
    intent: List a project's database migrations
    question: Which migrations have been applied to my Supabase project's database?
  - id: createDatabaseMigration
    intent: Run a new database migration
    question: How do I run a new SQL migration on my Supabase project?
  phrasing_ops: 2
  slug: supabase-database-api
- baseURL: https://api.supabase.com
  baseurl_source: spec
  description: Configure custom domains and vanity subdomains for projects.
  name: Supabase Domains API
  phrasing_intents:
  - id: getCustomHostname
    intent: Get a project's custom domain status
    question: Is my custom domain verified yet?
  - id: activateCustomHostname
    intent: Activate a custom domain
    question: How do I point my own domain at a Supabase project?
  - id: removeCustomHostname
    intent: Remove a custom domain
    question: How do I stop using my custom domain and go back to the default subdomain?
  - id: getVanitySubdomain
    intent: Get a project's vanity subdomain
    question: What vanity subdomain is set on my project?
  - id: activateVanitySubdomain
    intent: Activate a vanity subdomain
    question: How do I get a project subdomain like myproject.supabase.co?
  - id: removeVanitySubdomain
    intent: Remove a vanity subdomain
    question: How do I stop using my vanity subdomain?
  phrasing_ops: 6
  slug: supabase-domains-api
- baseURL: https://api.supabase.com/v1
  baseurl_source: spec
  description: Deploy and manage Edge Functions for serverless compute at the edge.
  name: Supabase Functions API
  phrasing_intents:
  - id: listFunctions
    intent: List a project's Edge Functions
    question: Which Edge Functions are deployed to my project?
  - id: createFunction
    intent: Deploy a new Edge Function
    question: How do I deploy a new serverless function to my project?
  - id: getFunction
    intent: Get an Edge Function
    question: What is the status and version of one function?
  - id: updateFunction
    intent: Update an Edge Function
    question: Can I change the code of an existing function?
  - id: deleteFunction
    intent: Delete an Edge Function
    question: How do I permanently remove a function from my project?
  phrasing_ops: 5
  slug: supabase-functions-api
- baseURL_template: https://{project_ref}.supabase.co/functions/v1
  baseurl_source: spec_template
  description: Invoke deployed Edge Functions via HTTP requests. Each function is accessible at its own URL path based on its slug.
  name: Supabase Invocation API
  phrasing_intents:
  - id: invokeEdgeFunctionGet
    intent: Invoke an Edge Function with a GET request
    question: How do I call a deployed Edge Function with a GET request?
  - id: invokeEdgeFunctionPost
    intent: Invoke an Edge Function with a POST request
    question: How do I invoke an Edge Function that needs a request body?
  phrasing_ops: 2
  slug: supabase-invocation-api
- baseURL_template: https://{project_ref}.supabase.co/auth/v1
  baseurl_source: spec_template
  description: Multi-factor authentication enrollment and verification endpoints.
  name: Supabase MFA API
  phrasing_intents:
  - id: enrollMfaFactor
    intent: Enroll a multi-factor authentication factor
    question: How do I set up a TOTP authenticator app for my account?
  - id: challengeMfaFactor
    intent: Start a multi-factor authentication challenge
    question: How do I prompt my authenticator app for a code?
  - id: verifyMfaFactor
    intent: Verify an MFA code
    question: How do I confirm the code my authenticator app gave me?
  phrasing_ops: 3
  slug: supabase-mfa-api
- baseURL: https://api.supabase.com/v1
  baseurl_source: spec
  description: Manage network restrictions, bans, and SSL enforcement.
  name: Supabase Network API
  phrasing_intents:
  - id: listNetworkBans
    intent: List IP addresses banned from a project
    question: Which IP addresses are currently blocked from my project?
  - id: removeNetworkBans
    intent: Unban IP addresses from a project
    question: How do I let a banned IP address connect to my project again?
  - id: getNetworkRestrictions
    intent: Get a project's database network restrictions
    question: Which IP ranges are allowed to connect to my project's database?
  - id: updateNetworkRestrictions
    intent: Set allowed IP ranges for a project
    question: How do I restrict my database to only certain IP ranges?
  phrasing_ops: 4
  slug: supabase-network-api
- baseURL_template: https://{project_ref}.supabase.co/storage/v1
  baseurl_source: spec_template
  description: Upload, download, move, copy, and delete files within storage buckets.
  name: Supabase Objects API
  phrasing_intents:
  - id: uploadObject
    intent: Upload a file to storage
    question: How do I upload an image or document to a storage bucket?
  - id: updateObject
    intent: Replace a file in storage
    question: How do I overwrite an existing file in a Supabase storage bucket?
  - id: deleteObject
    intent: Delete a file from storage
    question: How do I permanently remove a file from a bucket?
  - id: downloadAuthenticatedObject
    intent: Download a private file
    question: How do I download a file from a private storage bucket?
  - id: downloadPublicObject
    intent: Download a public file
    question: How do I download a file from a public storage bucket?
  - id: createSignedUrl
    intent: Generate a time-limited link to a private file
    question: How do I share a private file temporarily without giving out my account?
  - id: listObjects
    intent: List files in a bucket
    question: Which files are in a storage bucket?
  - id: moveObject
    intent: Move or rename a file
    question: How do I move a file to a different folder or bucket?
  phrasing_ops: 9
  slug: supabase-objects-api
- baseURL: https://api.supabase.com
  baseurl_source: spec
  description: Manage organizations including membership, billing, and settings.
  name: Supabase Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I belong to
    question: Which Supabase organizations does my account belong to?
  - id: createOrganization
    intent: Create a new organization
    question: How do I create a new organization to group my projects?
  - id: listOrganizationMembers
    intent: List members of an organization
    question: Who are the members of an organization and what roles do they have?
  phrasing_ops: 3
  slug: supabase-organizations-api
- baseURL: https://api.supabase.com/v1
  baseurl_source: spec
  description: Manage Supabase projects including creation, configuration, pausing, restoring, and deletion.
  name: Supabase Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my Supabase projects
    question: Which Supabase projects do I have access to across all my organizations?
  - id: createProject
    intent: Create a new project
    question: How do I create a new Supabase project in an organization?
  - id: getProject
    intent: Get a project's details
    question: What region and status is a project in?
  - id: deleteProject
    intent: Delete a project
    question: How do I permanently delete a project and its data?
  - id: getProjectApiKeys
    intent: Get a project's API keys
    question: Where do I find the anon and service_role API keys for a project?
  - id: getProjectHealth
    intent: Check a project's health
    question: Is the database, Auth and Storage in my project up?
  - id: pauseProject
    intent: Pause a project to stop costs
    question: How do I pause a project so it stops incurring compute costs?
  - id: restoreProject
    intent: Restore a paused project
    question: How do I bring a paused project back online?
  phrasing_ops: 8
  slug: supabase-projects-api
- baseURL_template: https://{project_ref}.supabase.co/storage/v1
  baseurl_source: spec_template
  description: Serve and transform stored files including image resizing and format conversion.
  name: Supabase Rendering API
  phrasing_intents:
  - id: renderAuthenticatedImage
    intent: Render a private image with on-the-fly transforms
    question: How do I resize a private image stored in a private bucket?
  - id: renderPublicImage
    intent: Render a public image with on-the-fly transforms
    question: How do I serve a public image resized to a certain width?
  phrasing_ops: 2
  slug: supabase-rendering-api
- baseURL_template: https://{project_ref}.supabase.co/rest/v1
  baseurl_source: spec_template
  description: Invoke PostgreSQL functions via remote procedure calls.
  name: Supabase RPC API
  phrasing_intents:
  - id: invokeFunction
    intent: Call a PostgreSQL function
    question: How do I run a stored procedure in my Supabase database over REST?
  phrasing_ops: 1
  slug: supabase-rpc-api
- baseURL: https://api.supabase.com/v1
  baseurl_source: spec
  description: Manage project secrets used by Edge Functions and other services.
  name: Supabase Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List a project's secrets
    question: Which secrets are stored in my Supabase project?
  - id: createSecrets
    intent: Create project secrets
    question: How do I add new secrets to my project?
  - id: deleteSecrets
    intent: Delete project secrets
    question: How do I remove secrets from my project?
  phrasing_ops: 3
  slug: supabase-secrets-api
- baseURL_template: https://{project_ref}.supabase.co/auth/v1
  baseurl_source: spec_template
  description: SAML-based single sign-on endpoints.
  name: Supabase SSO API
  phrasing_intents:
  - id: samlAcs
    intent: Complete SAML single sign-on
    question: How does a user finish logging in after the identity provider sends a SAML assertion?
  phrasing_ops: 1
  slug: supabase-sso-api
- baseURL_template: https://{project_ref}.supabase.co/rest/v1
  baseurl_source: spec_template
  description: CRUD operations on database tables. Paths are auto-generated based on your database schema.
  name: Supabase Tables API
  phrasing_intents:
  - id: selectRows
    intent: Query rows from a table
    question: How do I fetch rows from a table with PostgREST?
  - id: insertRows
    intent: Insert rows into a table
    question: How do I insert new rows into a table?
  - id: updateRows
    intent: Update rows in a table
    question: How do I update rows in a table?
  - id: deleteRows
    intent: Delete rows from a table
    question: How do I delete rows from a table?
  phrasing_ops: 4
  slug: supabase-tables-api
- baseURL_template: https://{project_ref}.supabase.co/auth/v1
  baseurl_source: spec_template
  description: Endpoints for managing the currently authenticated user profile.
  name: Supabase User Management API
  phrasing_intents:
  - id: getUser
    intent: Get the current user
    question: Who am I signed in as right now?
  - id: updateUser
    intent: Update the current user
    question: How do I change my own email or phone number?
  phrasing_ops: 2
  slug: supabase-user-management-api
- baseURL_template: https://{project_ref}.supabase.co/auth/v1
  baseurl_source: spec_template
  description: OAuth social login provider endpoints.
  name: Supabase O Auth API
  phrasing_intents:
  - id: authorizeOAuth
    intent: Start OAuth login with a provider
    question: How do I send a user to an OAuth provider to sign in?
  - id: oauthCallback
    intent: Complete the OAuth login callback
    question: What happens after the user returns from the OAuth provider?
  phrasing_ops: 2
  slug: supabase-oauth-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: Advisors related endpoints
  name: Supabase Advisors API
  slug: supabase-advisors-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: Analytics related endpoints
  name: Supabase Analytics API
  slug: supabase-analytics-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: Auth related endpoints
  name: Supabase Auth API
  slug: supabase-auth-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: Billing related endpoints
  name: Supabase Billing API
  slug: supabase-billing-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: Edge related endpoints
  name: Supabase Edge Functions API
  slug: supabase-edge-functions-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: Environments related endpoints
  name: Supabase Environments API
  slug: supabase-environments-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: The Profile API from Supabase, for profile.
  name: Supabase Profile API
  slug: supabase-profile-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: The Realtime API from Supabase, for realtime.
  name: Supabase Realtime API
  slug: supabase-realtime-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: Rest related endpoints
  name: Supabase Rest API
  slug: supabase-rest-api
- baseURL: https://api.supabase.com
  baseurl_source: declared
  description: Visit [https://supabase.github.io/storage/](https://supabase.github.io/storage/) for complete documentation.
  name: Supabase Storage API
  slug: supabase-storage-api
artifact_total: 173
asyncapis:
- description: 'The Supabase Realtime API enables real-time communication over WebSocket connections using the Phoenix Channel protocol (v2). It supports three main features: Postgres Changes for subscribing to INSER'
  name: Supabase Realtime API
  slug: supabase-realtime-api-asyncapi
- description: ''
  name: Supabase Webhooks
  slug: supabase-webhooks
collections:
- collection_type: open
  name: Supabase Auth Admin API
  slug: open-supabase-admin-api
- collection_type: open
  name: Supabase Auth API
  slug: open-supabase-auth-api
- collection_type: open
  name: Supabase Auth Admin Authentication API
  slug: open-supabase-authentication-api
- collection_type: open
  name: Supabase Auth Admin Buckets API
  slug: open-supabase-buckets-api
- collection_type: open
  name: Supabase Auth Admin Configuration API
  slug: open-supabase-configuration-api
- collection_type: open
  name: Supabase Auth Admin Database API
  slug: open-supabase-database-api
- collection_type: open
  name: Supabase Database REST API
  slug: open-supabase-database-rest-api
- collection_type: open
  name: Supabase Auth Admin Domains API
  slug: open-supabase-domains-api
- collection_type: open
  name: Supabase Edge Functions API
  slug: open-supabase-edge-functions-api
- collection_type: open
  name: Supabase Auth Admin Functions API
  slug: open-supabase-functions-api
- collection_type: open
  name: Supabase Auth Admin Invocation API
  slug: open-supabase-invocation-api
- collection_type: open
  name: Supabase Management API
  slug: open-supabase-management-api
- collection_type: open
  name: Supabase Auth Admin MFA API
  slug: open-supabase-mfa-api
- collection_type: open
  name: Supabase Auth Admin Network API
  slug: open-supabase-network-api
- collection_type: open
  name: Supabase Auth Admin OAuth API
  slug: open-supabase-oauth-api
- collection_type: open
  name: Supabase Auth Admin Objects API
  slug: open-supabase-objects-api
- collection_type: open
  name: Supabase Auth Admin Organizations API
  slug: open-supabase-organizations-api
- collection_type: open
  name: Supabase Auth Admin Projects API
  slug: open-supabase-projects-api
- collection_type: open
  name: Supabase Auth Admin Rendering API
  slug: open-supabase-rendering-api
- collection_type: open
  name: Supabase Auth Admin RPC API
  slug: open-supabase-rpc-api
- collection_type: open
  name: Supabase Auth Admin Secrets API
  slug: open-supabase-secrets-api
- collection_type: open
  name: Supabase Auth Admin SSO API
  slug: open-supabase-sso-api
- collection_type: open
  name: Supabase Storage API
  slug: open-supabase-storage-api
- collection_type: open
  name: Supabase Auth Admin Tables API
  slug: open-supabase-tables-api
- collection_type: open
  name: Supabase Auth Admin User Management API
  slug: open-supabase-user-management-api
common:
- group: design
  href: https://artifacts.apis.io/supabase/rules/supabase-rules.yml
  title: ''
  type: Spectral
  url: rules/supabase-rules.yml
- group: design
  href: https://artifacts.apis.io/supabase/rules/supabase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/supabase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/supabase/rules/supabase-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/supabase-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/supabase/json-ld/supabase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supabase-context.jsonld
- group: design
  href: https://artifacts.apis.io/supabase/vocabulary/supabase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supabase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/supabase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/supabase/asyncapi/supabase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/supabase-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/supabase/asyncapi/supabase-realtime-api-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/supabase-realtime-api-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/supabase/data-model/supabase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supabase-data-model.yml
- group: build
  href: https://artifacts.apis.io/supabase/cli/supabase-cli.yml
  title: ''
  type: CLI
  url: cli/supabase-cli.yml
- group: design
  href: https://artifacts.apis.io/supabase/conventions/supabase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/supabase-conventions.yml
- group: design
  href: https://artifacts.apis.io/supabase/conventions/supabase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supabase-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://supabase.com/security
- group: design
  href: https://artifacts.apis.io/supabase/errors/supabase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supabase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/supabase/conformance/supabase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supabase-conformance.yml
- group: other
  href: https://artifacts.apis.io/supabase/overlays/supabase-admin-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/supabase-admin-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/supabase/llms/supabase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supabase-llms.txt
- group: agent
  href: https://artifacts.apis.io/supabase/well-known/supabase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supabase-well-known.yml
- group: other
  href: https://artifacts.apis.io/supabase/hosts/supabase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supabase-hosts.yml
- group: build
  href: https://artifacts.apis.io/supabase/integrations/supabase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/supabase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/supabase/vendors/supabase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supabase-vendors.yml
- group: build
  href: https://artifacts.apis.io/supabase/packages/supabase-packages.yml
  title: ''
  type: SDKs
  url: packages/supabase-packages.yml
- group: build
  href: https://artifacts.apis.io/supabase/packages/supabase-packages.yml
  title: ''
  type: Packages
  url: packages/supabase-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supabase.com/terms
- group: auth
  title: ''
  type: Security
  url: https://supabase.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supabase.com/privacy
- group: start
  title: ''
  type: Login
  url: https://supabase.com/dashboard/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://supabase.com/solutions/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://supabase.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://supabase.com/docs/guides/api/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://supabase.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/supabase/scopes/supabase-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/supabase-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/supabase/plans/supabase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supabase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/supabase/rate-limits/supabase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supabase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/supabase/finops/supabase-finops.yml
  title: ''
  type: FinOps
  url: finops/supabase-finops.yml
- group: other
  href: https://artifacts.apis.io/supabase/capabilities/supabase-capability-edges.yml
  title: Supabase Business Capability Map
  type: CapabilityMap
  url: capabilities/supabase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/supabase/agentic-access/supabase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/supabase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/supabase/security/supabase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/supabase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/supabase/security/supabase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supabase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supabase/security/supabase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supabase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/supabase/authentication/supabase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supabase-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/supabase
- group: company
  title: ''
  type: Website
  url: https://supabase.com
- group: docs
  title: ''
  type: Documentation
  url: https://supabase.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supabase
- group: operate
  title: ''
  type: StatusPage
  url: https://status.supabase.com
- group: commercial
  title: ''
  type: Pricing
  url: https://supabase.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://supabase.com/blog
- group: operate
  title: ''
  type: Community
  url: https://github.com/supabase/supabase/discussions
- group: other
  title: ''
  type: X
  url: https://twitter.com/supabase
- group: build
  title: ''
  type: Integrations
  url: https://supabase.com/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://supabase.com/blog/remote-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supabase/agent-skills
- group: other
  href: https://artifacts.apis.io/supabase/compliance/supabase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/supabase-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supabase/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supabase/evals
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://supabase.com/.well-known/agent-skills/index.json
created: '2026-05-02'
description: Supabase is an open-source Firebase alternative that provides a suite of backend services built on top of PostgreSQL. It offers a managed PostgreSQL database with auto-generated REST and GraphQL APIs via PostgREST, real-time data subscriptions via WebSockets, user authentication with JWT (GoTrue), file storage with S3-compatible object storage, edge compute via globally distributed TypeScript functions on the Deno runtime, and a management API for programmatic control of projects and organizations. Supabase is available as a fully managed cloud service (app.supabase.com) and as a self-hosted open-source deployment.
examples:
- key_count: 4
  name: Supabase List Projects Example
  slug: supabase-list-projects-example
- key_count: 4
  name: Supabase Select Rows Example
  slug: supabase-select-rows-example
- key_count: 4
  name: Supabase Sign Up Example
  slug: supabase-sign-up-example
features:
- Hosted Postgres (1 GB Free, 8 GB Pro included)
- PostgREST auto-generated REST API over your schema
- Realtime API for Postgres replication and presence
- Auth (email/password, OAuth, magic links, SAML SSO)
- Storage (S3-compatible object store with policies)
- Edge Functions (Deno-based, 500k free invocations)
- Vector embeddings via pgvector
- 'Free tier: 2 projects, auto-pause after 7 days'
- Pro at $25/mo + usage (8GB DB, 100GB storage, 100k MAU)
- Team at $599/mo with SOC 2, SSO, 14-day backups
- Enterprise with HIPAA, BAA, dedicated infra
- Storage overage $0.021/GB; egress $0.09/GB; MAU $0.00325 each
- Extra micro compute add-on at $10/month
- 'Auth signup rate limits: 30/hr Free, 150/hr Pro'
- 'Realtime: 200 concurrent (Free), 500 (Pro)'
- Read replicas, branching, and Vault add-ons
finops:
- has_sources: true
  method: derived
  name: Supabase Finops
  primary_unit: instance
  service_category: ''
  slug: supabase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supabase.png
json_schemas:
- name: ActionRunResponse_Output
  property_count: 8
  slug: supabase-action-run-response-output
- name: ActivateCustomHostnameRequest
  property_count: 1
  slug: supabase-activate-custom-hostname-request
- name: ActivateVanitySubdomainRequest
  property_count: 1
  slug: supabase-activate-vanity-subdomain-request
- name: AdminCreateUserRequest
  property_count: 9
  slug: supabase-admin-create-user-request
- name: AdminUpdateUserRequest
  property_count: 9
  slug: supabase-admin-update-user-request
- name: AnalyticsResponse_Output
  property_count: 2
  slug: supabase-analytics-response-output
- name: ApiKey
  property_count: 2
  slug: supabase-api-key
- name: ApplyProjectAddonBody
  property_count: 2
  slug: supabase-apply-project-addon-body
- name: AuthConfigResponse_Output
  property_count: 239
  slug: supabase-auth-config-response-output
- name: AuthResponse
  property_count: 6
  slug: supabase-auth-response
- name: AuthSettings
  property_count: 5
  slug: supabase-auth-settings
- name: BranchResponse_Output
  property_count: 17
  slug: supabase-branch-response-output
- name: Bucket
  property_count: 8
  slug: supabase-bucket
- name: BulkUpdateFunctionBody
  property_count: 0
  slug: supabase-bulk-update-function-body
- name: BulkUpdateFunctionResponse_Output
  property_count: 1
  slug: supabase-bulk-update-function-response-output
- name: CopyObjectRequest
  property_count: 4
  slug: supabase-copy-object-request
- name: CreateBranchBody
  property_count: 11
  slug: supabase-create-branch-body
- name: CreateBucketRequest
  property_count: 5
  slug: supabase-create-bucket-request
- name: CreateFunctionRequest
  property_count: 4
  slug: supabase-create-function-request
- name: CreateMigrationRequest
  property_count: 1
  slug: supabase-create-migration-request
- name: CreateOrganizationRequest
  property_count: 1
  slug: supabase-create-organization-request
- name: CreateProjectRequest
  property_count: 5
  slug: supabase-create-project-request
- name: CreateProviderBody
  property_count: 7
  slug: supabase-create-provider-body
- name: CreateSecretRequest
  property_count: 2
  slug: supabase-create-secret-request
- name: CreateSigningKeyBody
  property_count: 3
  slug: supabase-create-signing-key-body
- name: CustomHostname
  property_count: 2
  slug: supabase-custom-hostname
- name: DatabaseMigration
  property_count: 3
  slug: supabase-database-migration
- name: DeployFunctionResponse_Output
  property_count: 12
  slug: supabase-deploy-function-response-output
- name: EdgeFunction
  property_count: 8
  slug: supabase-edge-function
- name: EnrollMfaRequest
  property_count: 3
  slug: supabase-enroll-mfa-request
- name: FunctionResponse_Output
  property_count: 12
  slug: supabase-function-response-output
- name: FunctionSlugResponse_Output
  property_count: 12
  slug: supabase-function-slug-response-output
- name: IdTokenGrantRequest
  property_count: 3
  slug: supabase-id-token-grant-request
- name: ListActionRunResponse_Output
  property_count: 0
  slug: supabase-list-action-run-response-output
- name: ListProjectAddonsResponse_Output
  property_count: 2
  slug: supabase-list-project-addons-response-output
- name: ListProvidersResponse_Output
  property_count: 1
  slug: supabase-list-providers-response-output
- name: MfaChallenge
  property_count: 2
  slug: supabase-mfa-challenge
- name: MfaFactor
  property_count: 6
  slug: supabase-mfa-factor
- name: MoveObjectRequest
  property_count: 4
  slug: supabase-move-object-request
- name: NetworkRestrictions
  property_count: 1
  slug: supabase-network-restrictions
- name: OAuthRevokeTokenBody
  property_count: 3
  slug: supabase-oauth-revoke-token-body
- name: OAuthTokenBody
  property_count: 10
  slug: supabase-oauth-token-body
- name: OAuthTokenResponse_Output
  property_count: 6
  slug: supabase-oauth-token-response-output
- name: ObjectResponse
  property_count: 1
  slug: supabase-object-response
- name: OrganizationMember
  property_count: 4
  slug: supabase-organization-member
- name: Organization
  property_count: 5
  slug: supabase-organization
- name: OtpRequest
  property_count: 3
  slug: supabase-otp-request
- name: PasswordGrantRequest
  property_count: 3
  slug: supabase-password-grant-request
- name: PostgrestConfigWithJWTSecretResponse_Output
  property_count: 8
  slug: supabase-postgrest-config-with-jwtsecret-response-output
- name: Supabase Project
  property_count: 12
  slug: supabase-project
- name: RealtimeConfigResponse_Output
  property_count: 13
  slug: supabase-realtime-config-response-output
- name: Secret
  property_count: 1
  slug: supabase-secret
- name: ServiceHealth
  property_count: 3
  slug: supabase-service-health
- name: SignUpRequest
  property_count: 5
  slug: supabase-sign-up-request
- name: SigningKeysResponse_Output
  property_count: 1
  slug: supabase-signing-keys-response-output
- name: StorageConfigResponse_Output
  property_count: 5
  slug: supabase-storage-config-response-output
- name: StorageObject
  property_count: 8
  slug: supabase-storage-object
- name: UpdateAuthConfigBody
  property_count: 236
  slug: supabase-update-auth-config-body
- name: UpdateBranchBody
  property_count: 7
  slug: supabase-update-branch-body
- name: UpdateBucketRequest
  property_count: 3
  slug: supabase-update-bucket-request
- name: UpdateFunctionRequest
  property_count: 2
  slug: supabase-update-function-request
- name: UpdateRealtimeConfigBody
  property_count: 12
  slug: supabase-update-realtime-config-body
- name: UpdateRunStatusBody
  property_count: 8
  slug: supabase-update-run-status-body
- name: UpdateStorageConfigBody
  property_count: 3
  slug: supabase-update-storage-config-body
- name: UpdateUserRequest
  property_count: 5
  slug: supabase-update-user-request
- name: User
  property_count: 15
  slug: supabase-user
- name: V1GetUsageApiCountResponse_Output
  property_count: 2
  slug: supabase-v1-get-usage-api-count-response-output
- name: V1GetUsageApiRequestsCountResponse_Output
  property_count: 2
  slug: supabase-v1-get-usage-api-requests-count-response-output
- name: V1PostProjectLogsBody
  property_count: 4
  slug: supabase-v1-post-project-logs-body
- name: V1PostgrestConfigResponse_Output
  property_count: 7
  slug: supabase-v1-postgrest-config-response-output
- name: V1ProfileResponse_Output
  property_count: 3
  slug: supabase-v1-profile-response-output
- name: V1ProjectAdvisorsResponse_Output
  property_count: 1
  slug: supabase-v1-project-advisors-response-output
- name: V1StorageBucketResponse_Output
  property_count: 6
  slug: supabase-v1-storage-bucket-response-output
- name: V1UpdateFunctionBodyEszip
  property_count: 0
  slug: supabase-v1-update-function-body-eszip
- name: V1UpdatePostgrestConfigBody
  property_count: 7
  slug: supabase-v1-update-postgrest-config-body
- name: VanitySubdomain
  property_count: 2
  slug: supabase-vanity-subdomain
- name: VerifyOtpRequest
  property_count: 6
  slug: supabase-verify-otp-request
json_structures:
- name: Supabase Project Structure
  property_count: 0
  slug: supabase-project-structure
jsonld:
- class_count: 0
  name: Supabase Context
  property_count: 9
  slug: supabase-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.supabase.com over HTTP.
  name: Supabase MCP Server
  slug: supabase
modified: '2026-09-16'
name: Supabase
nav: Providers
network: true
overview: 'Supabase publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Realtime API, Admin API, Authentication API, and 28 more. Tagged areas include Backend-as-a-Service, PostgreSQL, Open Source, Authentication, and Real-Time.


  The Supabase catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Supabase''s developer surface includes CLI, changelog, getting-started guide, API reference, authentication, documentation, pricing, and 50 more developer resources.'
plans:
- name: Supabase Plans Pricing
  plan_count: 17
  slug: supabase-plans-pricing
- name: Supabase Price Estimates
  plan_count: 0
  slug: supabase-price-estimates
random_paper: 12
rate_limits:
- limit_count: 8
  name: Supabase Rate Limits
  slug: supabase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Supabase — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: supabase-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Supabase — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: supabase-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Supabase API Rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 8
  slug: supabase-rules
scopes:
- name: Supabase Scopes
  scope_count: 26
  slug: supabase-scopes
  summary_line: 26 scopes · authorizationCode
score:
  band: exemplar
  composite: 77.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 70.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.34
  coverage:
    artifact_dirs: 49
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 45.5
    contract_quality: 71.2
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 61.9
  previous_composite: 77.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/supabase/supabase-2026-06-20T194707.png
security:
- kind: authentication
  name: Supabase Authentication
  slug: supabase-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Supabase Domain Security
  slug: supabase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Supabase Vulnerability Disclosure
  slug: supabase-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Supabase Trust Center
  slug: supabase-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: supabase-postgres-best-practices
  slug: supabase-postgres-best-practices
- name: supabase
  slug: supabase
slug: supabase
tags:
- Backend-as-a-Service
- PostgreSQL
- Open Source
- Authentication
- Real-Time
- Storage
- Edge Functions
- Database
- Identity Federation
- Serverless
website: https://supabase.com
---
