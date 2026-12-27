---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 33.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: API key management endpoints
  name: Solo.io API Keys API
  phrasing_intents:
  - id: ListAppApiKeys
    intent: List an application's API keys
    question: Which API keys have been issued for my application?
  - id: CreateAppApiKey
    intent: Create an API key for an application
    question: How do I issue a new API key for my application?
  - id: DeleteAppApiKey
    intent: Delete an API key from an application
    question: How do I revoke an API key from one application?
  - id: DeleteApiKey
    intent: Delete an API key by ID
    question: Can I delete an API key without knowing which application owns it?
  phrasing_ops: 4
  slug: solo-io-api-keys-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: API product catalog endpoints
  name: Solo.io API Products API
  phrasing_intents:
  - id: ListApiProducts
    intent: List API products
    question: Which API products am I allowed to access?
  - id: GetApiProduct
    intent: Get an API product
    question: What are the details of a specific API product?
  - id: ListApiProductVersions
    intent: List versions of an API product
    question: Which versions exist for an API product?
  - id: GetApiProductById
    intent: Retrieve an API product by its ID
    question: Can I pull up the record for a single API product if I know its productId?
  - id: ListProductVersions
    intent: List versions of an API product
    question: What versions have been released for an API product?
  phrasing_ops: 5
  slug: solo-io-api-products-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: The Applications API from Solo.io — 8 operation(s) for applications.
  name: Solo.io Applications API
  phrasing_intents:
  - id: CreateOAuthApplication
    intent: Create an OAuth2 client for an app
    question: How do I create an OAuth2 client for my application so it can call protected APIs?
  - id: DeleteOAuthApplication
    intent: Delete an OAuth2 client
    question: How do I remove an OAuth2 client from my OIDC provider?
  - id: DeleteAPIKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: DeleteApplication
    intent: Delete an application
    question: How do I delete an application?
  - id: GetApplicationById
    intent: Get an application
    question: What are the details of a specific application?
  - id: UpdateApplication
    intent: Update an application
    question: How do I rename an application or change its description?
  - id: ListApplicationAPIKeys
    intent: List an application's API keys
    question: What API keys have been issued for my application?
  - id: CreateApplicationAPIKey
    intent: Create an API key for an application
    question: How do I generate a new API key for my application?
  phrasing_ops: 13
  slug: solo-io-applications-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: Application management endpoints
  name: Solo.io Apps API
  phrasing_intents:
  - id: ListTeamApps
    intent: List an organization's applications
    question: Which applications belong to my team?
  - id: CreateTeamApp
    intent: Create an application for a team
    question: How do I create a new app for my organization?
  - id: GetApp
    intent: Get an application's details
    question: What are the details of a specific application?
  - id: UpdateApp
    intent: Update an application's name and description
    question: How do I rename an existing application?
  - id: DeleteApp
    intent: Delete an application and its resources
    question: How do I delete an application and everything tied to it?
  - id: SetAppMetadata
    intent: Set rate limits and metadata on an app
    question: Can I cap how many requests an application can make?
  - id: ListAppSubscriptions
    intent: List an application's subscriptions
    question: Which API products has an application subscribed to?
  - id: CreateAppSubscription
    intent: Subscribe an application to an API product
    question: How do I give an application access to a new API product?
  phrasing_ops: 14
  slug: solo-io-apps-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: Authentication redirect endpoints
  name: Solo.io Auth API
  phrasing_intents:
  - id: LoginRedirect
    intent: Redirect to the app root after OIDC login
    question: After I log in through OIDC, where does the app send me?
  - id: LogoutRedirect
    intent: Redirect to the app root after logout
    question: Where does the app send me after I log out?
  phrasing_ops: 2
  slug: solo-io-auth-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: Health check endpoints
  name: Solo.io Health API
  phrasing_intents:
  - id: HealthCheck
    intent: Check the server health
    question: Is the server up and responding?
  - id: ReadinessCheck
    intent: Check readiness to accept requests
    question: Is the server ready to start accepting traffic?
  phrasing_ops: 2
  slug: solo-io-health-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: The Me API from Solo.io — 1 operation(s) for me.
  name: Solo.io Me API
  phrasing_intents:
  - id: GetCurrentUser
    intent: Get the current user
    question: Who am I logged in as on the developer portal?
  - id: UpsertCurrentUser
    intent: Update the current user's profile
    question: How do I refresh my user profile after logging in?
  phrasing_ops: 2
  slug: solo-io-me-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: Internal credential metadata endpoints
  name: Solo.io Metadata API
  phrasing_intents:
  - id: GetCredentialMetadata
    intent: Check an API key or token against a product
    question: Is a given API key allowed to call a particular product?
  phrasing_ops: 1
  slug: solo-io-metadata-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: OAuth credential management endpoints
  name: Solo.io OAUTH Credentials API
  phrasing_intents:
  - id: GetAppOAuthCredential
    intent: Get an app's OAuth credential
    question: What client ID and secret does an application have for OAuth?
  - id: CreateAppOAuthCredential
    intent: Create an app's OAuth credential
    question: How do I generate a new OAuth credential for an application?
  - id: DeleteOAuthCredential
    intent: Delete an OAuth credential
    question: How do I revoke an OAuth credential?
  phrasing_ops: 3
  slug: solo-io-oauth-credentials-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: Subscription management endpoints
  name: Solo.io Subscriptions API
  phrasing_intents:
  - id: ListAppSubscriptions
    intent: List a single application's subscriptions
    question: Which API products has a particular application subscribed to?
  - id: CreateAppSubscription
    intent: Subscribe an application to an API product
    question: How do I give an application access to a new API product?
  - id: DeleteAppSubscription
    intent: Remove an application's subscription to a product
    question: Can I revoke an application's access to one API product by deleting its subscription?
  - id: ListSubscriptions
    intent: List all subscriptions across apps
    question: Which subscriptions across all applications are still pending?
  - id: DeleteSubscription
    intent: Delete a subscription by ID
    question: Can I delete a subscription by its ID without knowing which app it belongs to?
  - id: SetSubscriptionMetadata
    intent: Set rate limits and metadata on a subscription
    question: Can I cap how many requests a subscription is allowed?
  - id: SubscriptionAction
    intent: Approve or reject a pending subscription
    question: How do I approve a pending subscription so the app can start using the API?
  - id: DeleteApplicationProductSubscription
    intent: Revoke an application's access to an API product
    question: How do I cut off an application's access to an API product in the portal?
  phrasing_ops: 8
  slug: solo-io-subscriptions-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: Team management endpoints
  name: Solo.io Teams API
  phrasing_intents:
  - id: ListTeams
    intent: List all teams
    question: Which teams exist in my organization?
  - id: CreateTeam
    intent: Create a team
    question: How do I create a new team?
  - id: GetTeam
    intent: Get a team's details
    question: Who are the members of a particular team?
  - id: UpdateTeam
    intent: Update a team's name and description
    question: Can I rename a team or change its description?
  - id: DeleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: ListTeamApps
    intent: List a team's applications
    question: Which applications belong to a team?
  - id: CreateTeamApp
    intent: Create an application for a team
    question: How do I add a new application to a team?
  - id: ListTeamMembers
    intent: List a team's members with user details
    question: Can I see each team member's user details in one call?
  phrasing_ops: 18
  slug: solo-io-teams-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: The User API from Solo.io — 1 operation(s) for user.
  name: Solo.io User API
  phrasing_intents:
  - id: GetCurrentUser
    intent: Get the current user
    question: Who am I logged in as on the Gloo Platform portal?
  phrasing_ops: 1
  slug: solo-io-user-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: User management endpoints
  name: Solo.io Users API
  phrasing_intents:
  - id: GetCurrentUser
    intent: Get the current user
    question: Who am I logged in as?
  - id: UpdateCurrentUser
    intent: Update the current user
    question: How do I change my own user profile?
  - id: ListUsers
    intent: List all registered users
    question: Who are all the users registered in the portal?
  phrasing_ops: 3
  slug: solo-io-users-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: The Webhooks API from Solo.io — 2 operation(s) for webhooks.
  name: Solo.io Webhooks API
  phrasing_intents:
  - id: process_prompts_request_post
    intent: Screen a prompt before it reaches the LLM
    question: How do I block or mask sensitive content in prompts before an LLM sees them?
  - id: process_responses_response_post
    intent: Screen an LLM response before the user sees it
    question: Can I scrub sensitive content out of LLM responses before users get them?
  phrasing_ops: 2
  slug: solo-io-webhooks-api
- baseURL: https://portal.example.com/v1
  baseurl_source: declared
  description: The APIs API from Solo.io — 5 operation(s) for apis.
  name: Solo.io APIs API
  phrasing_intents:
  - id: ListAPIs
    intent: List the APIs exposed in the developer portal
    question: Which APIs does the developer portal expose to me?
  - id: GetApiSchema
    intent: Get an API's schema
    question: How do I get the schema details for one API?
  - id: GetUsagePlans
    intent: List usage plans in the developer portal
    question: What usage plans are available in the developer portal?
  - id: ListAPIKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: CreateAPIKey
    intent: Create an API key for an API and usage plan
    question: How do I generate an API key for a specific API and usage plan?
  - id: DeleteAPIKey
    intent: Delete my API key
    question: How do I revoke an API key I no longer need?
  phrasing_ops: 6
  slug: solo-io-apis-api
artifact_total: 77
asyncapis:
- description: ''
  name: Solo Io Webhooks
  slug: solo-io-webhooks
collections:
- collection_type: open
  name: Portal Backend API Keys API
  slug: open-solo-io-api-keys-api
- collection_type: open
  name: Solo Io API Products API
  slug: open-solo-io-api-products-api
- collection_type: open
  name: Gloo Platform Portal AP Is API
  slug: open-solo-io-apis-api
- collection_type: open
  name: Solo Io Applications API
  slug: open-solo-io-applications-api
- collection_type: open
  name: Portal Backend Apps API
  slug: open-solo-io-apps-api
- collection_type: open
  name: Portal Backend Auth API
  slug: open-solo-io-auth-api
- collection_type: open
  name: Portal Backend Health API
  slug: open-solo-io-health-api
- collection_type: open
  name: Gloo Portal Server Me API
  slug: open-solo-io-me-api
- collection_type: open
  name: Portal Backend Metadata API
  slug: open-solo-io-metadata-api
- collection_type: open
  name: Portal Backend OAUTH Credentials API
  slug: open-solo-io-oauth-credentials-api
- collection_type: open
  name: Solo Io Subscriptions API
  slug: open-solo-io-subscriptions-api
- collection_type: open
  name: Solo Io Teams API
  slug: open-solo-io-teams-api
- collection_type: open
  name: Gloo Platform Portal User API
  slug: open-solo-io-user-api
- collection_type: open
  name: Portal Backend Users API
  slug: open-solo-io-users-api
- collection_type: open
  name: GuardRail Webhook Webhooks API
  slug: open-solo-io-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/solo-io/plans/solo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solo-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/solo-io/rate-limits/solo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solo-io/finops/solo-io-finops.yml
  title: ''
  type: FinOps
  url: finops/solo-io-finops.yml
- group: other
  href: https://artifacts.apis.io/solo-io/capabilities/solo-io-capability-edges.yml
  title: Solo.io Business Capability Map
  type: CapabilityMap
  url: capabilities/solo-io-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/solo-io/gloo-portal-idp-connect/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/solo-io/gloo-portal-idp-connect/releases
- group: other
  href: https://artifacts.apis.io/solo-io/overlays/solo-io-ai-gateway-guardrail-webhook-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solo-io-ai-gateway-guardrail-webhook-overlay.yaml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/solo-io/gloo-portal-idp-connect/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.solo.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.solo.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.solo.io/gateway/latest/portal/openapi/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.solo.io/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.solo.io/company/get-support
- group: company
  title: ''
  type: Blog
  url: https://www.solo.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.solo.io/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solo-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solo.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.solo.io/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.solo.io/#website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.solo.io/#privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://legal.solo.io/
- group: auth
  title: ''
  type: Security
  url: https://www.solo.io/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.solo.io/
- group: operate
  title: ''
  type: Community
  url: https://www.solo.io/community
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.solo.io/gateway/latest/reference/changelog/
- group: agent
  href: https://artifacts.apis.io/solo-io/llms/solo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/solo-io/packages/solo-io-packages.yml
  title: ''
  type: Packages
  url: packages/solo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/solo-io/packages/solo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/solo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/solo-io/cli/solo-io-cli.yml
  title: ''
  type: CLI
  url: cli/solo-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/solo-io/authentication/solo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solo-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/solo-io/conventions/solo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/solo-io/errors/solo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solo-io/lifecycle/solo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solo-io-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.solo.io/gloo-mesh-enterprise/main/reference/version/versions/
- group: design
  href: https://artifacts.apis.io/solo-io/conformance/solo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solo-io-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.solo.io/topics/security-and-compliance/fips
- group: design
  href: https://artifacts.apis.io/solo-io/data-model/solo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solo-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/solo-io/security/solo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solo-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/solo-io/security/solo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/solo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/solo-io/security/solo-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solo-io-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/solo-io/well-known/solo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/solo-io/grpc/solo-io-gloo-v1-proxy.proto
  title: Gloo v1 resource protos (Proxy, Upstream, Endpoint, Secret, Artifact)
  type: Protobuf
  url: grpc/solo-io-gloo-v1-proxy.proto
- group: design
  href: https://artifacts.apis.io/solo-io/asyncapi/solo-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/solo-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/solo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/solo-io/mcp/solo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/solo-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/solo-io/mcp/solo-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/solo-io-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/solo-io/changelog/solo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solo-io-changelog.yml
- group: start
  title: ''
  type: Portal
  url: https://www.solo.io/get-started
- group: learn
  title: ''
  type: Academy
  url: https://www.solo.io/academy
- group: learn
  title: ''
  type: Training
  url: https://www.solo.io/resources/lab
- group: learn
  title: ''
  type: Webinars
  url: https://www.solo.io/resources/webinar
- group: other
  title: ''
  type: Customers
  url: https://www.solo.io/customers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solo.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/soloio_inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/soloio
- group: build
  title: Solo-Kit Operator Framework
  type: GitHubRepository
  url: https://github.com/solo-io/solo-kit
- group: build
  title: MCP Flow Examples
  type: CodeExamples
  url: https://github.com/solo-io/enterprise-mcp-flow
- group: design
  href: https://artifacts.apis.io/solo-io/json-ld/solo-io-context.jsonld
  title: Solo.io JSON-LD Context
  type: JSONLD
  url: json-ld/solo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/solo-io/vocabulary/solo-io-vocabulary.yml
  title: Solo.io Enterprise Platform Vocabulary
  type: Vocabulary
  url: vocabulary/solo-io-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/solo-io/terms/solo-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solo-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solo-io/privacy/solo-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solo-io-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/solo-io/deprecation/solo-io-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/solo-io-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/solo-io/compliance/solo-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solo-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/solo-io/eligibility/solo-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solo-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solo-io/ai-preferences/solo-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solo-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/solo-io/data-license/solo-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solo-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solo-io/fe-enterprise-agentgateway-workshop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solo-io/platform-portal-backstage-plugin-backend
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solo-io/fe-enterprise-standalone-agentgateway-workshop
crds:
- name: solo io agentgateway agentgatewaybackends
  url: https://artifacts.apis.io/solo-io/crd/solo-io-agentgateway-agentgatewaybackends.yaml
- name: solo io agentgateway agentgatewayparameters
  url: https://artifacts.apis.io/solo-io/crd/solo-io-agentgateway-agentgatewayparameters.yaml
- name: solo io agentgateway agentgatewaypolicies
  url: https://artifacts.apis.io/solo-io/crd/solo-io-agentgateway-agentgatewaypolicies.yaml
- name: solo io gloo enterprise gloo solo io v1 authconfig
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-enterprise-gloo-solo-io-v1-authconfig.yaml
- name: solo io gloo gateway gloo solo io directresponses
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-gloo-solo-io-directresponses.yaml
- name: solo io gloo gateway gloo solo io gatewayparameters
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-gloo-solo-io-gatewayparameters.yaml
- name: solo io gloo gateway solo io v1 gateway
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-gateway.yaml
- name: solo io gloo gateway solo io v1 httplisteneroption
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-httplisteneroption.yaml
- name: solo io gloo gateway solo io v1 listeneroption
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-listeneroption.yaml
- name: solo io gloo gateway solo io v1 matchablehttpgateway
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-matchablehttpgateway.yaml
- name: solo io gloo gateway solo io v1 matchabletcpgateway
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-matchabletcpgateway.yaml
- name: solo io gloo gateway solo io v1 routeoption
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-routeoption.yaml
- name: solo io gloo gateway solo io v1 routetable
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-routetable.yaml
- name: solo io gloo gateway solo io v1 virtualhostoption
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-virtualhostoption.yaml
- name: solo io gloo gateway solo io v1 virtualservice
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gateway-solo-io-v1-virtualservice.yaml
- name: solo io gloo gloo solo io v1 proxy
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gloo-solo-io-v1-proxy.yaml
- name: solo io gloo gloo solo io v1 settings
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gloo-solo-io-v1-settings.yaml
- name: solo io gloo gloo solo io v1 upstream
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gloo-solo-io-v1-upstream.yaml
- name: solo io gloo gloo solo io v1 upstreamgroup
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-gloo-solo-io-v1-upstreamgroup.yaml
- name: solo io gloo ratelimit config
  url: https://artifacts.apis.io/solo-io/crd/solo-io-gloo-ratelimit-config.yaml
- name: solo io kgateway tcproute crd
  url: https://artifacts.apis.io/solo-io/crd/solo-io-kgateway-tcproute-crd.yaml
created: '2026-08-02'
description: Solo.io is a cloud-native application-networking company founded in 2017 that builds enterprise and open-source API gateways, service mesh, and agentic-AI infrastructure. Its products include Kgateway Enterprise (formerly Gloo Gateway), an Envoy-powered Kubernetes Gateway API ingress and API gateway; Solo Enterprise for Istio (formerly Gloo Mesh), a hardened Istio service mesh with ambient mode; Agentgateway Enterprise, a Rust-based AI-native gateway for LLM, MCP, and A2A traffic; Kagent Enterprise, a Kubernetes-native agent runtime; and Agentregistry Enterprise, a registry for agents, MCP servers, and AI tools. Solo.io also ships Gloo Portal, a developer portal whose Portal Server REST API manages API products, teams, apps, subscriptions, API keys, and OAuth credentials, and contributes the kgateway, agentgateway, kagent, and Istio ambient-mesh open-source projects.
examples:
- key_count: 5
  name: Solo.io Agentgateway Backend Example
  slug: solo-io-agentgateway-backend-example
- key_count: 5
  name: Solo.io Gloo Upstream Kube Example
  slug: solo-io-gloo-upstream-kube-example
features:
- description: Native support for the Kubernetes Gateway API standard for traffic management.
  name: Kubernetes Gateway API
- description: Built on Envoy Proxy for high-performance traffic handling and extensibility.
  name: Envoy Proxy
- description: Sidecar-less service mesh using Istio Ambient mode for simplified operations.
  name: Istio Ambient Mesh
- description: Connect and secure services across multiple Kubernetes clusters and clouds.
  name: Multi-Cluster Networking
- description: End-to-end mTLS, JWT validation, OAuth, OPA, and external auth for zero-trust architectures.
  name: Zero Trust Security
- description: Route, load balance, and apply guardrails to LLM provider traffic.
  name: AI Gateway
- description: Connect AI agents to MCP servers and manage agent-to-agent communication.
  name: MCP Server Connectivity
- description: Advanced rate limiting for API and AI traffic.
  name: Rate Limiting
- description: Built-in tracing, metrics, and access logging via OpenTelemetry.
  name: OpenTelemetry Observability
- description: Request and response transformation, header manipulation, and content-based routing.
  name: Traffic Transformation
finops:
- has_sources: true
  method: derived
  name: Solo.io Finops
  primary_unit: ''
  service_category: ''
  slug: solo-io-finops
  template: true
image: https://cdn.prod.website-files.com/66dba20a96c0aa281999f399/6704540db9215a5c14c38c6c_Webclip.png
integrations:
- description: Core proxy engine powering kgateway and agentgateway.
  name: Envoy Proxy
- description: Service mesh foundation for multi-cluster networking and security.
  name: Istio
- description: Native integration with Kubernetes for deployment and configuration.
  name: Kubernetes
- description: LLM provider integration for AI gateway routing.
  name: OpenAI
- description: Claude LLM provider integration for AI gateway routing.
  name: Anthropic
- description: AWS Bedrock LLM provider integration.
  name: Amazon Bedrock
- description: Azure-hosted OpenAI LLM provider integration.
  name: Azure OpenAI
- description: Google Cloud Vertex AI LLM provider integration.
  name: Google Vertex AI
- description: Observability integration for tracing, metrics, and logging.
  name: OpenTelemetry
- description: GitOps deployment support for Solo products.
  name: ArgoCD
json_schemas:
- name: AgentgatewayBackend
  property_count: 5
  slug: solo-io-agentgateway-backend
- name: Upstream
  property_count: 5
  slug: solo-io-gloo-upstream
- name: VirtualService
  property_count: 5
  slug: solo-io-gloo-virtual-service
json_structures:
- name: Solo.io Agentgateway Structure
  property_count: 0
  slug: solo-io-agentgateway-structure
- name: Solo.io Kgateway Structure
  property_count: 0
  slug: solo-io-kgateway-structure
jsonld:
- class_count: 0
  name: Solo Io Context
  property_count: 9
  slug: solo-io-context
layout: provider
mcp_servers:
- description: First-party Solo.io MCP server that analyzes `istioctl bug-report` archives, identifies common Istio problems, and suggests remediation steps. It ships with a packaged agent skill (`/istio-report-asse
  name: Solo.io MCP Server
  slug: istio-bug-report-analyzer-mcp
modified: '2026-08-08'
name: Solo.io
nav: Providers
network: true
overview: 'Solo.io publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including API Keys API, API Products API, Applications API, and 12 more. Tagged areas include Company, API Gateway, Service Mesh, Kubernetes, and Istio.


  The Solo.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Solo.io''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 63 more developer resources.'
plans:
- name: Solo.io Plans Pricing
  plan_count: 0
  slug: solo-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Solo.io Rate Limits
  slug: solo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Solo.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: solo-io-jsonschema-spectral-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: base
      contribution: -3.73
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.74
  coverage:
    artifact_dirs: 47
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 28.0
    contract_quality: 65.5
    developer_ergonomics: 79.1
    discoverability: 76.7
    operational_transparency: 54.8
  open_source:
    applies: true
    score: 25.0
  previous_composite: 62.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 13.3
      total: 15
    mcp: first-party
    skills: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/solo-io/solo-io-2026-06-20T194151.png
security:
- kind: authentication
  name: Solo.io Authentication
  slug: solo-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Solo.io Domain Security
  slug: solo-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Solo.io Vulnerability Disclosure
  slug: solo-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Solo.io Trust Center
  slug: solo-io-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: solo-io-implement-ai-guardrail-webhook
  slug: solo-io-implement-ai-guardrail-webhook
  url: https://artifacts.apis.io/solo-io/skills/solo-io-implement-ai-guardrail-webhook.md
- name: istio-report-assessment
  slug: solo-io-istio-report-assessment
  url: https://artifacts.apis.io/solo-io/skills/solo-io-istio-report-assessment.md
- name: solo-io-provision-oauth-credentials
  slug: solo-io-provision-oauth-credentials
  url: https://artifacts.apis.io/solo-io/skills/solo-io-provision-oauth-credentials.md
- name: solo-io-subscribe-app-to-api-product
  slug: solo-io-subscribe-app-to-api-product
  url: https://artifacts.apis.io/solo-io/skills/solo-io-subscribe-app-to-api-product.md
slug: solo-io
tags:
- Company
- API Gateway
- Service Mesh
- Kubernetes
- Istio
- Envoy
- AI Gateway
- AI Agents
- MCP
- Developer Portal
- Cloud-Native
- Open Source
use_cases:
- description: Replace legacy API gateways with a Kubernetes-native, Envoy-based gateway.
  name: API Gateway Modernization
- description: Adopt Istio service mesh for microservice security and observability.
  name: Service Mesh Adoption
- description: Connect services across AWS, GCP, Azure, and on-premises environments.
  name: Multi-Cloud Connectivity
- description: Build, deploy, and manage AI agents securely in Kubernetes.
  name: AI Agent Infrastructure
- description: Centralize LLM provider access with routing, failover, and cost controls.
  name: LLM Gateway
website: https://www.solo.io/
---
