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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 3
  name: Unkey Agentic Access
  operation_count: 42
  slug: unkey-agentic-access
  summary_line: 42 operations · 28 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Analytics query operations
  name: Unkey Analytics API
  phrasing_intents:
  - id: analytics.getVerifications
    intent: Query key verification analytics with SQL
    question: Can I run a custom SQL query against my key verification analytics?
  phrasing_ops: 1
  slug: unkey-analytics-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Deployment operations
  name: Unkey Deploy API
  phrasing_intents:
  - id: deploy.createDeployment
    intent: Deploy a Docker image to a branch
    question: How do I deploy a Docker image to a Git branch?
  - id: deploy.getDeployment
    intent: Get a deployment's status and steps
    question: Has my deployment succeeded or failed?
  phrasing_ops: 2
  slug: unkey-deploy-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Identity management operations
  name: Unkey Identities API
  phrasing_intents:
  - id: identities.createIdentity
    intent: Create an identity to group API keys
    question: How do I group several API keys under one identity?
  - id: identities.deleteIdentity
    intent: Permanently delete an identity
    question: How do I permanently remove an identity?
  - id: identities.getIdentity
    intent: Get an identity by external ID
    question: How do I check if an identity exists?
  - id: identities.listIdentities
    intent: List all identities in the workspace
    question: Which identities exist in my workspace?
  - id: identities.updateIdentity
    intent: Update an identity's metadata and rate limits
    question: How do I change an identity's rate limits?
  phrasing_ops: 5
  slug: unkey-identities-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: API key management operations
  name: Unkey Keys API
  phrasing_intents:
  - id: keys.addPermissions
    intent: Add permissions to an API key
    question: How do I grant an existing key an extra permission without touching its roles?
  - id: keys.addRoles
    intent: Add roles to an API key
    question: How do I attach a role to an existing key?
  - id: keys.createKey
    intent: Create an API key
    question: How do I generate a new API key for a user?
  - id: keys.deleteKey
    intent: Delete an API key
    question: How do I permanently remove an API key?
  - id: keys.getKey
    intent: Get an API key's details
    question: What permissions and roles does a given key have?
  - id: keys.migrateKeys
    intent: Migrate keys into an API
    question: How do I move keys from my old system into an API?
  - id: keys.removePermissions
    intent: Remove permissions from an API key
    question: How do I take a permission away from a key?
  - id: keys.removeRoles
    intent: Remove roles from an API key
    question: How do I detach a role from a key?
  phrasing_ops: 15
  slug: unkey-keys-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  conformant_ops: 1
  description: Health check operations
  name: Unkey Liveness API
  phrasing_intents:
  - id: liveness
    intent: Check the Unkey API health
    question: Is the Unkey API up and ready to accept requests?
  phrasing_ops: 1
  slug: unkey-liveness-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Permission and role management operations
  name: Unkey Permissions API
  phrasing_intents:
  - id: permissions.createPermission
    intent: Create a permission
    question: How do I define a new action like documents.read in my RBAC system?
  - id: permissions.createRole
    intent: Create a role
    question: How do I group several permissions into a role?
  - id: permissions.deletePermission
    intent: Delete a permission
    question: How do I remove a permission from every API key and role at once?
  - id: permissions.deleteRole
    intent: Delete a role
    question: How do I delete a role so it stops applying to API keys?
  - id: permissions.getPermission
    intent: Get a permission
    question: What does a particular permission grant access to?
  - id: permissions.getRole
    intent: Get a role
    question: Which permissions are assigned to a given role?
  - id: permissions.listPermissions
    intent: List permissions
    question: Which permissions exist in my workspace?
  - id: permissions.listRoles
    intent: List roles
    question: What roles are defined in my workspace?
  phrasing_ops: 8
  slug: unkey-permissions-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: API management operations
  name: Unkey APIS API
  phrasing_intents:
  - id: apis.createApi
    intent: Create an API namespace
    question: How do I group keys by environment or product with a new API namespace?
  - id: apis.deleteApi
    intent: Delete an API namespace
    question: How do I permanently delete an API namespace and invalidate all its keys?
  - id: apis.getApi
    intent: Get an API namespace
    question: What does a given API namespace contain?
  - id: apis.listKeys
    intent: List API keys in an API namespace
    question: Which keys exist in one of my API namespaces?
  phrasing_ops: 4
  slug: unkey-apis-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: App management operations
  name: Unkey Apps API
  slug: unkey-apps-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: CLI device login
  name: Unkey Cli API
  slug: unkey-cli-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Operations on the connections of an environment to a resource
  name: Unkey Connections API
  slug: unkey-connections-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Database operations
  name: Unkey Databases API
  slug: unkey-databases-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Deployment operations
  name: Unkey Deployments API
  slug: unkey-deployments-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Custom domain operations
  name: Unkey Domains API
  slug: unkey-domains-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Environment management operations
  name: Unkey Environments API
  slug: unkey-environments-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Gateway policy operations
  name: Unkey Gateway API
  slug: unkey-gateway-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: GitHub App installation operations
  name: Unkey GitHub API
  slug: unkey-github-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Operations on the third-party accounts connected to a workspace, such as PlanetScale
  name: Unkey Integrations API
  slug: unkey-integrations-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Log listing operations
  name: Unkey Logs API
  slug: unkey-logs-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Customer Portal session management
  name: Unkey Portal API
  slug: unkey-portal-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: The projects API from Unkey, for projects.
  name: Unkey Projects API
  slug: unkey-projects-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: The rootKeys API from Unkey, for rootkeys.
  name: Unkey Root Keys API
  slug: unkey-rootkeys-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Workspace limits and usage operations
  name: Unkey Workspace API
  slug: unkey-workspace-api
- baseURL: https://api.unkey.com
  baseurl_source: declared
  description: Rate limiting operations
  name: Unkey Rate Limit API
  phrasing_intents:
  - id: ratelimit.deleteOverride
    intent: Delete a rate limit override
    question: How do I permanently remove a temporary rate limit override?
  - id: ratelimit.getOverride
    intent: Get a rate limit override
    question: What are the settings of a specific rate limit override?
  - id: ratelimit.limit
    intent: Check rate limits for an identifier
    question: How do I check whether a user ID or IP address has hit its rate limit?
  - id: ratelimit.listOverrides
    intent: List rate limit overrides
    question: Which rate limit overrides exist in a namespace?
  - id: ratelimit.multiLimit
    intent: Check multiple rate limits at once
    question: Can I check several rate limits in one request?
  - id: ratelimit.setOverride
    intent: Set a custom rate limit override
    question: How do I give a premium user a higher rate limit?
  phrasing_ops: 6
  slug: unkey-rate-limit-api
artifact_total: 244
collections:
- collection_type: postman
  name: Unkey analytics API
  slug: postman-unkey-analytics-api
- collection_type: postman
  name: Unkey analytics apis API
  slug: postman-unkey-apis-api
- collection_type: postman
  name: Unkey analytics deploy API
  slug: postman-unkey-deploy-api
- collection_type: postman
  name: Unkey analytics identities API
  slug: postman-unkey-identities-api
- collection_type: postman
  name: Unkey analytics keys API
  slug: postman-unkey-keys-api
- collection_type: postman
  name: Unkey analytics liveness API
  slug: postman-unkey-liveness-api
- collection_type: postman
  name: Unkey analytics permissions API
  slug: postman-unkey-permissions-api
- collection_type: postman
  name: Unkey analytics ratelimit API
  slug: postman-unkey-ratelimit-api
- collection_type: open
  name: Unkey analytics API
  slug: open-unkey-analytics-api
- collection_type: open
  name: Unkey analytics apis API
  slug: open-unkey-apis-api
- collection_type: open
  name: Unkey analytics deploy API
  slug: open-unkey-deploy-api
- collection_type: open
  name: Unkey API
  slug: open-unkey-dev
- collection_type: open
  name: Unkey analytics identities API
  slug: open-unkey-identities-api
- collection_type: open
  name: Unkey analytics keys API
  slug: open-unkey-keys-api
- collection_type: open
  name: Unkey analytics liveness API
  slug: open-unkey-liveness-api
- collection_type: open
  name: Unkey analytics permissions API
  slug: open-unkey-permissions-api
- collection_type: open
  name: Unkey analytics ratelimit API
  slug: open-unkey-ratelimit-api
- collection_type: open
  name: Unkey API
  slug: open-unkey
common:
- group: design
  href: https://artifacts.apis.io/unkey/rules/unkey-rules.yml
  title: ''
  type: Spectral
  url: rules/unkey-rules.yml
- group: design
  href: https://artifacts.apis.io/unkey/rules/unkey-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/unkey-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/unkey/json-ld/unkey-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unkey-context.jsonld
- group: design
  href: https://artifacts.apis.io/unkey/vocabulary/unkey-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unkey-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unkey/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unkey/data-model/unkey-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unkey-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.unkey.com/security
- group: design
  href: https://artifacts.apis.io/unkey/errors/unkey-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unkey-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unkey/conformance/unkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unkey-conformance.yml
- group: other
  href: https://artifacts.apis.io/unkey/overlays/unkey-analytics-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unkey-analytics-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unkey/llms/unkey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unkey-llms.txt
- group: auth
  href: https://artifacts.apis.io/unkey/well-known/unkey-unkey-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unkey-unkey-security.txt
- group: auth
  href: https://artifacts.apis.io/unkey/well-known/unkey-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unkey-security.txt
- group: agent
  href: https://artifacts.apis.io/unkey/well-known/unkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unkey-well-known.yml
- group: other
  href: https://artifacts.apis.io/unkey/hosts/unkey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unkey-hosts.yml
- group: build
  href: https://artifacts.apis.io/unkey/integrations/unkey-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/unkey-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unkey/vendors/unkey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unkey-vendors.yml
- group: build
  href: https://artifacts.apis.io/unkey/packages/unkey-packages.yml
  title: ''
  type: Packages
  url: packages/unkey-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.unkey.com/glossary/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unkey.com/policies/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unkey.com
- group: start
  title: ''
  type: SignUp
  url: https://login.unkey.com/sign-up?state=Fe26.2%2A1%2A8cc3fe3e499bda2979166833623de74eb9a0d7aa0f03efbef47e3711b6683461%2AHSTfQlqQv-pyc5rXZTT4xw%2Ayu7YsG6zaGv8kLvPWWD-ZCM8GcdK1IULrrb1S3T0VwDTaaneu-4pof2IKgGiz0jrfevohSbP4nsw4wPa_6GaixVAXtAvMNSug-yV0SzLl_r9wbgiqaCMsqMV4c4r7K2bp5zW-KoGwGPNsSkgCLV5KSkrv6JovMqc8pt8caWKiNsMveDdYLIEs2fZoREu0Z6t%2A1797029006208%2A47ee6bc5edb0c06c4fa7e25a47126703a2fd64f0d766ebcb42a9a7b0a87c815d%2A2eiXyTLfKBQL6I_fbnW_qzpFUJcHrDlV_-Khmi2gUnY~2&redirect_uri=https%3A%2F%2Fapp.unkey.com%2Fauth%2Fsso-callback&authorization_session_id=01M9KKTS1VQJK0X04P52BV0EF8
- group: auth
  title: ''
  type: Security
  url: https://www.unkey.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.unkey.com/blog/playground
- group: build
  title: ''
  type: SDKs
  url: https://www.unkey.com/glossary/sdk
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.unkey.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unkey.com/policies/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.unkey.com/docs/compute/get-started/deploy-an-image
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.unkey.com\u0026quot;,\n
- group: auth
  href: https://artifacts.apis.io/unkey/security/unkey-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unkey-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unkey/security/unkey-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unkey-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/unkey/capabilities/unkey-capability-edges.yml
  title: Unkey Business Capability Map
  type: CapabilityMap
  url: capabilities/unkey-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/unkey/overview
- group: agent
  href: https://artifacts.apis.io/unkey/agentic-access/unkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unkey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unkey/security/unkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unkey/authentication/unkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unkey-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unkeyed
- group: company
  title: ''
  type: Website
  url: https://www.unkey.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.unkey.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unkey.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.unkey.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.unkey.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unkeyed
- group: commercial
  href: https://artifacts.apis.io/unkey/plans/unkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unkey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unkey/rate-limits/unkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unkey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unkey/finops/unkey-finops.yml
  title: ''
  type: FinOps
  url: finops/unkey-finops.yml
coverage:
  checked: '2026-12-11'
  detail: Documentation is a Mintlify JS‑rendered site lacking a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.unkey.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-16'
description: Unkey is the developer platform for modern APIs, providing globally distributed API key management, rate limiting, identity management, analytics, and deployment capabilities. The platform enables API providers to issue, verify, and revoke keys with metadata, expiration, usage credits, permissions, and roles — without managing any infrastructure.
examples:
- key_count: 2
  name: Unkey Create Key Example
  slug: unkey-create-key-example
- key_count: 2
  name: Unkey Get Key Example
  slug: unkey-get-key-example
- key_count: 6
  name: Unkey Identitiescreateidentity Example
  slug: unkey-identitiescreateidentity-example
- key_count: 6
  name: Unkey Identitiesdeleteidentity Example
  slug: unkey-identitiesdeleteidentity-example
- key_count: 6
  name: Unkey Identitiesgetidentity Example
  slug: unkey-identitiesgetidentity-example
- key_count: 6
  name: Unkey Identitieslistidentities Example
  slug: unkey-identitieslistidentities-example
- key_count: 6
  name: Unkey Identitiesupdateidentity Example
  slug: unkey-identitiesupdateidentity-example
- key_count: 6
  name: Unkey Keysupdatekey Example
  slug: unkey-keysupdatekey-example
- key_count: 6
  name: Unkey Keysverifykey Example
  slug: unkey-keysverifykey-example
- key_count: 6
  name: Unkey Liveness Example
  slug: unkey-liveness-example
- key_count: 6
  name: Unkey Permissionscreaterole Example
  slug: unkey-permissionscreaterole-example
- key_count: 6
  name: Unkey Permissionsdeletepermission Example
  slug: unkey-permissionsdeletepermission-example
- key_count: 2
  name: Unkey Ratelimit Limit Example
  slug: unkey-ratelimit-limit-example
- key_count: 6
  name: Unkey Ratelimitdeleteoverride Example
  slug: unkey-ratelimitdeleteoverride-example
- key_count: 6
  name: Unkey Ratelimitgetoverride Example
  slug: unkey-ratelimitgetoverride-example
- key_count: 6
  name: Unkey Ratelimitlimit Example
  slug: unkey-ratelimitlimit-example
- key_count: 6
  name: Unkey Ratelimitlistoverrides Example
  slug: unkey-ratelimitlistoverrides-example
- key_count: 6
  name: Unkey Ratelimitmultilimit Example
  slug: unkey-ratelimitmultilimit-example
- key_count: 6
  name: Unkey Ratelimitsetoverride Example
  slug: unkey-ratelimitsetoverride-example
- key_count: 2
  name: Unkey Verify Key Example
  slug: unkey-verify-key-example
features:
- 'Free: 0.25 vCPU / 0.25 GB per instance, 1 concurrent build'
- 'Starter $5/mo: 2 vCPU/2 GB, $5 credits, custom domains'
- 'Pro $25/mo: 8 vCPU/8 GB, $25 credits'
- 'Business $50/mo: 32 vCPU/32 GB, $50 credits'
- Predictable usage-based billing on top of subscription
- 'API Keys: create, verify, list, update, delete'
- 'Rate Limiting: standalone evaluations without keys'
- REST API at api.unkey.com
- 'REST rate limit: 60 req/sec Free, 600 req/sec Pro+'
- Identities for tying multiple keys to a user/account
- Permissions and roles per key
- Multi-namespace ratelimit overrides
- OAuth 2.0 + root keys
- Audit log for key/identity events
- Webhooks for key/identity changes
- Open-source self-hostable
finops:
- has_sources: true
  method: derived
  name: Unkey Finops
  primary_unit: vcpu/sec
  service_category: ''
  slug: unkey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unkey.png
json_schemas:
- name: BadRequestErrorDetails
  property_count: 1
  slug: unkey-badrequesterrordetails
- name: BadRequestErrorResponse
  property_count: 2
  slug: unkey-badrequesterrorresponse
- name: BaseError
  property_count: 4
  slug: unkey-baseerror
- name: ConflictErrorResponse
  property_count: 2
  slug: unkey-conflicterrorresponse
- name: EmptyResponse
  property_count: 0
  slug: unkey-emptyresponse
- name: ForbiddenErrorResponse
  property_count: 2
  slug: unkey-forbiddenerrorresponse
- name: GoneErrorResponse
  property_count: 2
  slug: unkey-goneerrorresponse
- name: Unkey Identity
  property_count: 7
  slug: unkey-identity
- name: InternalServerErrorResponse
  property_count: 2
  slug: unkey-internalservererrorresponse
- name: Unkey API Key
  property_count: 20
  slug: unkey-key
- name: KeyCreditsData
  property_count: 2
  slug: unkey-keycreditsdata
- name: KeyCreditsRefill
  property_count: 3
  slug: unkey-keycreditsrefill
- name: KeyResponseData
  property_count: 15
  slug: unkey-keyresponsedata
- name: KeysVerifyKeyCredits
  property_count: 1
  slug: unkey-keysverifykeycredits
- name: KeysVerifyKeyRatelimit
  property_count: 4
  slug: unkey-keysverifykeyratelimit
- name: Meta
  property_count: 1
  slug: unkey-meta
- name: NotFoundErrorResponse
  property_count: 2
  slug: unkey-notfounderrorresponse
- name: Pagination
  property_count: 2
  slug: unkey-pagination
- name: Permission
  property_count: 4
  slug: unkey-permission
- name: PreconditionFailedErrorResponse
  property_count: 2
  slug: unkey-preconditionfailederrorresponse
- name: Unkey Rate Limit Result
  property_count: 4
  slug: unkey-ratelimit
- name: RatelimitOverride
  property_count: 4
  slug: unkey-ratelimitoverride
- name: RatelimitRequest
  property_count: 4
  slug: unkey-ratelimitrequest
- name: RatelimitResponse
  property_count: 5
  slug: unkey-ratelimitresponse
- name: Role
  property_count: 4
  slug: unkey-role
- name: ServiceUnavailableErrorResponse
  property_count: 2
  slug: unkey-serviceunavailableerrorresponse
- name: TooManyRequestsErrorResponse
  property_count: 2
  slug: unkey-toomanyrequestserrorresponse
- name: UnauthorizedErrorResponse
  property_count: 2
  slug: unkey-unauthorizederrorresponse
- name: UnprocessableEntityErrorResponse
  property_count: 2
  slug: unkey-unprocessableentityerrorresponse
- name: UpdateKeyCreditsData
  property_count: 2
  slug: unkey-updatekeycreditsdata
- name: UpdateKeyCreditsRefill
  property_count: 3
  slug: unkey-updatekeycreditsrefill
- name: V2AnalyticsGetVerificationsRequestBody
  property_count: 1
  slug: unkey-v2analyticsgetverificationsrequestbody
- name: V2AnalyticsGetVerificationsResponseBody
  property_count: 2
  slug: unkey-v2analyticsgetverificationsresponsebody
- name: V2AnalyticsGetVerificationsResponseData
  property_count: 0
  slug: unkey-v2analyticsgetverificationsresponsedata
- name: V2ApisCreateApiRequestBody
  property_count: 1
  slug: unkey-v2apiscreateapirequestbody
- name: V2ApisCreateApiResponseBody
  property_count: 2
  slug: unkey-v2apiscreateapiresponsebody
- name: V2ApisCreateApiResponseData
  property_count: 1
  slug: unkey-v2apiscreateapiresponsedata
- name: V2ApisDeleteApiRequestBody
  property_count: 1
  slug: unkey-v2apisdeleteapirequestbody
- name: V2ApisDeleteApiResponseBody
  property_count: 2
  slug: unkey-v2apisdeleteapiresponsebody
- name: V2ApisGetApiRequestBody
  property_count: 1
  slug: unkey-v2apisgetapirequestbody
- name: V2ApisGetApiResponseBody
  property_count: 2
  slug: unkey-v2apisgetapiresponsebody
- name: V2ApisGetApiResponseData
  property_count: 2
  slug: unkey-v2apisgetapiresponsedata
- name: V2ApisListKeysRequestBody
  property_count: 6
  slug: unkey-v2apislistkeysrequestbody
- name: V2ApisListKeysResponseBody
  property_count: 3
  slug: unkey-v2apislistkeysresponsebody
- name: V2ApisListKeysResponseData
  property_count: 0
  slug: unkey-v2apislistkeysresponsedata
- name: V2DeployCreateDeploymentRequestBody
  property_count: 7
  slug: unkey-v2deploycreatedeploymentrequestbody
- name: V2DeployCreateDeploymentResponseBody
  property_count: 2
  slug: unkey-v2deploycreatedeploymentresponsebody
- name: V2DeployCreateDeploymentResponseData
  property_count: 1
  slug: unkey-v2deploycreatedeploymentresponsedata
- name: V2DeployDeploymentStep
  property_count: 4
  slug: unkey-v2deploydeploymentstep
- name: V2DeployGetDeploymentRequestBody
  property_count: 1
  slug: unkey-v2deploygetdeploymentrequestbody
- name: V2DeployGetDeploymentResponseBody
  property_count: 2
  slug: unkey-v2deploygetdeploymentresponsebody
- name: V2DeployGetDeploymentResponseData
  property_count: 5
  slug: unkey-v2deploygetdeploymentresponsedata
- name: V2DeployGitCommit
  property_count: 5
  slug: unkey-v2deploygitcommit
- name: V2IdentitiesCreateIdentityRequestBody
  property_count: 3
  slug: unkey-v2identitiescreateidentityrequestbody
- name: V2IdentitiesCreateIdentityResponseBody
  property_count: 2
  slug: unkey-v2identitiescreateidentityresponsebody
- name: V2IdentitiesCreateIdentityResponseData
  property_count: 1
  slug: unkey-v2identitiescreateidentityresponsedata
- name: V2IdentitiesDeleteIdentityRequestBody
  property_count: 1
  slug: unkey-v2identitiesdeleteidentityrequestbody
- name: V2IdentitiesDeleteIdentityResponseBody
  property_count: 1
  slug: unkey-v2identitiesdeleteidentityresponsebody
- name: V2IdentitiesGetIdentityRequestBody
  property_count: 1
  slug: unkey-v2identitiesgetidentityrequestbody
- name: V2IdentitiesGetIdentityResponseBody
  property_count: 2
  slug: unkey-v2identitiesgetidentityresponsebody
- name: V2IdentitiesListIdentitiesRequestBody
  property_count: 2
  slug: unkey-v2identitieslistidentitiesrequestbody
- name: V2IdentitiesListIdentitiesResponseBody
  property_count: 3
  slug: unkey-v2identitieslistidentitiesresponsebody
- name: V2IdentitiesListIdentitiesResponseData
  property_count: 0
  slug: unkey-v2identitieslistidentitiesresponsedata
- name: V2IdentitiesUpdateIdentityRequestBody
  property_count: 3
  slug: unkey-v2identitiesupdateidentityrequestbody
- name: V2IdentitiesUpdateIdentityResponseBody
  property_count: 2
  slug: unkey-v2identitiesupdateidentityresponsebody
- name: V2KeysAddPermissionsRequestBody
  property_count: 2
  slug: unkey-v2keysaddpermissionsrequestbody
- name: V2KeysAddPermissionsResponseBody
  property_count: 2
  slug: unkey-v2keysaddpermissionsresponsebody
- name: V2KeysAddPermissionsResponseData
  property_count: 0
  slug: unkey-v2keysaddpermissionsresponsedata
- name: V2KeysAddRolesRequestBody
  property_count: 2
  slug: unkey-v2keysaddrolesrequestbody
- name: V2KeysAddRolesResponseBody
  property_count: 2
  slug: unkey-v2keysaddrolesresponsebody
- name: V2KeysAddRolesResponseData
  property_count: 0
  slug: unkey-v2keysaddrolesresponsedata
- name: V2KeysCreateKeyRequestBody
  property_count: 13
  slug: unkey-v2keyscreatekeyrequestbody
- name: V2KeysCreateKeyResponseBody
  property_count: 2
  slug: unkey-v2keyscreatekeyresponsebody
- name: V2KeysCreateKeyResponseData
  property_count: 2
  slug: unkey-v2keyscreatekeyresponsedata
- name: V2KeysDeleteKeyRequestBody
  property_count: 2
  slug: unkey-v2keysdeletekeyrequestbody
- name: V2KeysDeleteKeyResponseBody
  property_count: 2
  slug: unkey-v2keysdeletekeyresponsebody
- name: V2KeysGetKeyRequestBody
  property_count: 2
  slug: unkey-v2keysgetkeyrequestbody
- name: V2KeysGetKeyResponseBody
  property_count: 2
  slug: unkey-v2keysgetkeyresponsebody
- name: V2KeysMigrateKeyData
  property_count: 10
  slug: unkey-v2keysmigratekeydata
- name: V2KeysMigrateKeysMigration
  property_count: 2
  slug: unkey-v2keysmigratekeysmigration
- name: V2KeysMigrateKeysRequestBody
  property_count: 3
  slug: unkey-v2keysmigratekeysrequestbody
- name: V2KeysMigrateKeysResponseBody
  property_count: 2
  slug: unkey-v2keysmigratekeysresponsebody
- name: V2KeysMigrateKeysResponseData
  property_count: 2
  slug: unkey-v2keysmigratekeysresponsedata
- name: V2KeysRemovePermissionsRequestBody
  property_count: 2
  slug: unkey-v2keysremovepermissionsrequestbody
- name: V2KeysRemovePermissionsResponseBody
  property_count: 2
  slug: unkey-v2keysremovepermissionsresponsebody
- name: V2KeysRemovePermissionsResponseData
  property_count: 0
  slug: unkey-v2keysremovepermissionsresponsedata
- name: V2KeysRemoveRolesRequestBody
  property_count: 2
  slug: unkey-v2keysremoverolesrequestbody
- name: V2KeysRemoveRolesResponseBody
  property_count: 2
  slug: unkey-v2keysremoverolesresponsebody
- name: V2KeysRemoveRolesResponseData
  property_count: 0
  slug: unkey-v2keysremoverolesresponsedata
- name: V2KeysRerollKeyRequestBody
  property_count: 2
  slug: unkey-v2keysrerollkeyrequestbody
- name: V2KeysRerollKeyResponseBody
  property_count: 2
  slug: unkey-v2keysrerollkeyresponsebody
- name: V2KeysRerollKeyResponseData
  property_count: 2
  slug: unkey-v2keysrerollkeyresponsedata
- name: V2KeysSetPermissionsRequestBody
  property_count: 2
  slug: unkey-v2keyssetpermissionsrequestbody
- name: V2KeysSetPermissionsResponseBody
  property_count: 2
  slug: unkey-v2keyssetpermissionsresponsebody
- name: V2KeysSetPermissionsResponseData
  property_count: 0
  slug: unkey-v2keyssetpermissionsresponsedata
- name: V2KeysSetRolesRequestBody
  property_count: 2
  slug: unkey-v2keyssetrolesrequestbody
- name: V2KeysSetRolesResponseBody
  property_count: 2
  slug: unkey-v2keyssetrolesresponsebody
- name: V2KeysSetRolesResponseData
  property_count: 0
  slug: unkey-v2keyssetrolesresponsedata
- name: V2KeysUpdateCreditsRequestBody
  property_count: 3
  slug: unkey-v2keysupdatecreditsrequestbody
- name: V2KeysUpdateCreditsResponseBody
  property_count: 2
  slug: unkey-v2keysupdatecreditsresponsebody
- name: V2KeysUpdateKeyRequestBody
  property_count: 10
  slug: unkey-v2keysupdatekeyrequestbody
- name: V2KeysUpdateKeyResponseBody
  property_count: 2
  slug: unkey-v2keysupdatekeyresponsebody
- name: V2KeysVerifyKeyRequestBody
  property_count: 6
  slug: unkey-v2keysverifykeyrequestbody
- name: V2KeysVerifyKeyResponseBody
  property_count: 2
  slug: unkey-v2keysverifykeyresponsebody
- name: V2KeysVerifyKeyResponseData
  property_count: 12
  slug: unkey-v2keysverifykeyresponsedata
- name: V2KeysWhoamiRequestBody
  property_count: 1
  slug: unkey-v2keyswhoamirequestbody
- name: V2KeysWhoamiResponseBody
  property_count: 2
  slug: unkey-v2keyswhoamiresponsebody
- name: V2LivenessResponseBody
  property_count: 2
  slug: unkey-v2livenessresponsebody
- name: V2LivenessResponseData
  property_count: 1
  slug: unkey-v2livenessresponsedata
- name: V2PermissionsCreatePermissionRequestBody
  property_count: 3
  slug: unkey-v2permissionscreatepermissionrequestbody
- name: V2PermissionsCreatePermissionResponseBody
  property_count: 2
  slug: unkey-v2permissionscreatepermissionresponsebody
- name: V2PermissionsCreatePermissionResponseData
  property_count: 1
  slug: unkey-v2permissionscreatepermissionresponsedata
- name: V2PermissionsCreateRoleRequestBody
  property_count: 2
  slug: unkey-v2permissionscreaterolerequestbody
- name: V2PermissionsCreateRoleResponseBody
  property_count: 2
  slug: unkey-v2permissionscreateroleresponsebody
- name: V2PermissionsCreateRoleResponseData
  property_count: 1
  slug: unkey-v2permissionscreateroleresponsedata
- name: V2PermissionsDeletePermissionRequestBody
  property_count: 1
  slug: unkey-v2permissionsdeletepermissionrequestbody
- name: V2PermissionsDeletePermissionResponseBody
  property_count: 2
  slug: unkey-v2permissionsdeletepermissionresponsebody
- name: V2PermissionsDeleteRoleRequestBody
  property_count: 1
  slug: unkey-v2permissionsdeleterolerequestbody
- name: V2PermissionsDeleteRoleResponseBody
  property_count: 2
  slug: unkey-v2permissionsdeleteroleresponsebody
- name: V2PermissionsGetPermissionRequestBody
  property_count: 1
  slug: unkey-v2permissionsgetpermissionrequestbody
- name: V2PermissionsGetPermissionResponseBody
  property_count: 2
  slug: unkey-v2permissionsgetpermissionresponsebody
- name: V2PermissionsGetRoleRequestBody
  property_count: 1
  slug: unkey-v2permissionsgetrolerequestbody
- name: V2PermissionsGetRoleResponseBody
  property_count: 2
  slug: unkey-v2permissionsgetroleresponsebody
- name: V2PermissionsListPermissionsRequestBody
  property_count: 2
  slug: unkey-v2permissionslistpermissionsrequestbody
- name: V2PermissionsListPermissionsResponseBody
  property_count: 3
  slug: unkey-v2permissionslistpermissionsresponsebody
- name: V2PermissionsListPermissionsResponseData
  property_count: 0
  slug: unkey-v2permissionslistpermissionsresponsedata
- name: V2PermissionsListRolesRequestBody
  property_count: 2
  slug: unkey-v2permissionslistrolesrequestbody
- name: V2PermissionsListRolesResponseBody
  property_count: 3
  slug: unkey-v2permissionslistrolesresponsebody
- name: V2PermissionsListRolesResponseData
  property_count: 0
  slug: unkey-v2permissionslistrolesresponsedata
- name: V2RatelimitDeleteOverrideRequestBody
  property_count: 2
  slug: unkey-v2ratelimitdeleteoverriderequestbody
- name: V2RatelimitDeleteOverrideResponseBody
  property_count: 2
  slug: unkey-v2ratelimitdeleteoverrideresponsebody
- name: V2RatelimitDeleteOverrideResponseData
  property_count: 0
  slug: unkey-v2ratelimitdeleteoverrideresponsedata
- name: V2RatelimitGetOverrideRequestBody
  property_count: 2
  slug: unkey-v2ratelimitgetoverriderequestbody
- name: V2RatelimitGetOverrideResponseBody
  property_count: 2
  slug: unkey-v2ratelimitgetoverrideresponsebody
- name: V2RatelimitLimitRequestBody
  property_count: 5
  slug: unkey-v2ratelimitlimitrequestbody
- name: V2RatelimitLimitResponseBody
  property_count: 2
  slug: unkey-v2ratelimitlimitresponsebody
- name: V2RatelimitLimitResponseData
  property_count: 5
  slug: unkey-v2ratelimitlimitresponsedata
- name: V2RatelimitListOverridesRequestBody
  property_count: 3
  slug: unkey-v2ratelimitlistoverridesrequestbody
- name: V2RatelimitListOverridesResponseBody
  property_count: 3
  slug: unkey-v2ratelimitlistoverridesresponsebody
- name: V2RatelimitListOverridesResponseData
  property_count: 0
  slug: unkey-v2ratelimitlistoverridesresponsedata
- name: V2RatelimitMultiLimitCheck
  property_count: 7
  slug: unkey-v2ratelimitmultilimitcheck
- name: V2RatelimitMultiLimitRequestBody
  property_count: 0
  slug: unkey-v2ratelimitmultilimitrequestbody
- name: V2RatelimitMultiLimitResponseBody
  property_count: 2
  slug: unkey-v2ratelimitmultilimitresponsebody
- name: V2RatelimitMultiLimitResponseData
  property_count: 2
  slug: unkey-v2ratelimitmultilimitresponsedata
- name: V2RatelimitSetOverrideRequestBody
  property_count: 4
  slug: unkey-v2ratelimitsetoverriderequestbody
- name: V2RatelimitSetOverrideResponseBody
  property_count: 2
  slug: unkey-v2ratelimitsetoverrideresponsebody
- name: V2RatelimitSetOverrideResponseData
  property_count: 1
  slug: unkey-v2ratelimitsetoverrideresponsedata
- name: ValidationError
  property_count: 3
  slug: unkey-validationerror
- name: VerifyKeyRatelimitData
  property_count: 8
  slug: unkey-verifykeyratelimitdata
json_structures:
- name: Unkey Key Structure
  property_count: 0
  slug: unkey-key-structure
- name: Unkey Structure
  property_count: 0
  slug: unkey-structure
jsonld:
- class_count: 10
  name: Unkey Context
  property_count: 33
  slug: unkey-context
layout: provider
modified: '2026-08-08'
name: Unkey
nav: Providers
network: true
overview: 'Unkey publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Analytics API, Deploy API, Identities API, and 20 more. Tagged areas include APIKeys, Rate Limiting, Authentication, Developer Platform, and Access Control.


  The Unkey catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Unkey''s developer surface includes signup flow, sandbox, getting-started guide, authentication, documentation, pricing, engineering blog, and 39 more developer resources.'
plans:
- name: Unkey Plans Pricing
  plan_count: 12
  slug: unkey-plans-pricing
- name: Unkey Price Estimates
  plan_count: 0
  slug: unkey-price-estimates
random_paper: 36
rate_limits:
- limit_count: 3
  name: Unkey Rate Limits
  slug: unkey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unkey — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: unkey-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Unkey API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 7
  slug: unkey-rules
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.2
  coverage:
    artifact_dirs: 39
    catalog_earned: 79.5
    catalog_earned_first_party: 12.0
    catalog_gap: 35.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 67.7
    developer_ergonomics: 61.0
    discoverability: 83.9
    operational_transparency: 61.9
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/unkey/unkey-2026-06-20T200401.png
security:
- kind: authentication
  name: Unkey Authentication
  slug: unkey-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Unkey Domain Security
  slug: unkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unkey Vulnerability Disclosure
  slug: unkey-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Unkey Trust Center
  slug: unkey-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: unkey-create-key-with-permissions
  slug: unkey-create-key-with-permissions
  url: https://artifacts.apis.io/unkey/skills/unkey-create-key-with-permissions.md
- name: unkey-deploy
  slug: unkey-deploy
  url: https://artifacts.apis.io/unkey/skills/unkey-deploy.md
- name: unkey-permissions-create-and-view
  slug: unkey-permissions-create-and-view
  url: https://artifacts.apis.io/unkey/skills/unkey-permissions-create-and-view.md
- name: unkey-setup-api-namespace
  slug: unkey-setup-api-namespace
  url: https://artifacts.apis.io/unkey/skills/unkey-setup-api-namespace.md
slug: unkey
tags:
- APIKeys
- Rate Limiting
- Authentication
- Developer Platform
- Access Control
- Identity
- Analytics
website: https://www.unkey.com
---
