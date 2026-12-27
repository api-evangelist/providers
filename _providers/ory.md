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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 11
  name: Ory Agentic Access
  operation_count: 206
  slug: ory-agentic-access
  summary_line: 206 operations · 108 acting · 11 human-in-the-loop
api_count: 18
apis:
- baseURL_template: https://{project_slug}.projects.oryapis.com/
  baseurl_source: spec_template
  description: Endpoints used by frontend applications (e.g. Single-Page-App, Native Apps, Server Apps, ...) to manage a user's own profile.
  name: Ory Frontend API
  slug: ory-frontend-api
- description: APIs for managing identities.
  name: Ory Identity API
  slug: ory-identity-api
- description: JSON Web Keys
  name: Ory Jwk API
  slug: ory-jwk-api
- description: OpenID Connect
  name: Ory Oidc API
  slug: ory-oidc-api
- description: The permission API from Ory — 4 operation(s) for permission.
  name: Ory Permission API
  slug: ory-permission-api
- description: The relationship API from Ory — 4 operation(s) for relationship.
  name: Ory Relationship API
  slug: ory-relationship-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Ory Network workspace / project subscriptions.
  name: Ory Billing API
  slug: ory-billing-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Ory Network event stream configuration.
  name: Ory Event Streams API
  slug: ory-event-streams-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Privileged Kratos identity and session management.
  name: Ory Identity (Admin) API
  slug: ory-identity-admin-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Public Kratos flows for login, registration, recovery, verification, settings, logout, and sessions.
  name: Ory Identity (Self-Service) API
  slug: ory-identity-self-service-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Privileged Hydra client, token, consent, and key management.
  name: Ory OAuth2 (Admin) API
  slug: ory-oauth2-admin-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Public OAuth2 / OpenID Connect provider endpoints (Hydra).
  name: Ory OAuth2 (Public) API
  slug: ory-oauth2-public-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: B2B organization management for SSO.
  name: Ory Organizations API
  slug: ory-organizations-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Keto permission checks, expand, and namespace reads.
  name: Ory Permissions API
  slug: ory-permissions-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Ory Network project API token management.
  name: Ory Project Tokens API
  slug: ory-project-tokens-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Ory Network Console project management.
  name: Ory Projects API
  slug: ory-projects-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Keto relationship-tuple writes and OPL syntax checks.
  name: Ory Relationships API
  slug: ory-relationships-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: OAuth 2.0
  name: Ory O Auth2 API
  slug: ory-oauth2-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Well-Known Endpoints
  name: Ory .well Known API
  slug: ory-well-known-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The Decisions API from Ory — 1 operation(s) for decisions.
  name: Ory Decisions API
  slug: ory-decisions-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The Rules API from Ory — 2 operation(s) for rules.
  name: Ory Rules API
  slug: ory-rules-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The elements API from Ory, for elements.
  name: Ory Elements API
  slug: ory-elements-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The events API from Ory, for events.
  name: Ory Events API
  slug: ory-events-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The project API from Ory, for project.
  name: Ory Project API
  slug: ory-project-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The workspace API from Ory, for workspace.
  name: Ory Workspace API
  slug: ory-workspace-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: APIs for managing email and SMS message delivery.
  name: Ory Courier API
  slug: ory-courier-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Service Metadata
  name: Ory Metadata API
  slug: ory-metadata-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The API Keys API from Ory, for api keys.
  name: Ory API Keys API
  slug: ory-api-keys-api
artifact_total: 140
collections:
- collection_type: open
  name: Ory Hydra api API
  slug: open-ory-api-api
- collection_type: open
  name: Ory Hydra api courier API
  slug: open-ory-courier-api
- collection_type: open
  name: Ory Hydra api frontend API
  slug: open-ory-frontend-api
- collection_type: open
  name: Ory Hydra API
  slug: open-ory-hydra
- collection_type: open
  name: Ory Hydra api identity API
  slug: open-ory-identity-api
- collection_type: open
  name: Ory Hydra api jwk API
  slug: open-ory-jwk-api
- collection_type: open
  name: Ory Keto API
  slug: open-ory-keto
- collection_type: open
  name: Ory Identities API
  slug: open-ory-kratos
- collection_type: open
  name: Ory Hydra api metadata API
  slug: open-ory-metadata-api
- collection_type: open
  name: Ory Network Billing API
  slug: open-ory-network-billing-api
- collection_type: open
  name: Ory Network Billing Courier API
  slug: open-ory-network-courier-api
- collection_type: open
  name: Ory Network Billing Event Streams API
  slug: open-ory-network-event-streams-api
- collection_type: open
  name: Ory Network Billing Identity (Admin) API
  slug: open-ory-network-identity-admin-api
- collection_type: open
  name: Ory Network Billing Identity (Self-Service) API
  slug: open-ory-network-identity-self-service-api
- collection_type: open
  name: Ory Network Billing OAuth2 (Admin) API
  slug: open-ory-network-oauth2-admin-api
- collection_type: open
  name: Ory Network Billing OAuth2 (Public) API
  slug: open-ory-network-oauth2-public-api
- collection_type: open
  name: Ory Network Billing Organizations API
  slug: open-ory-network-organizations-api
- collection_type: open
  name: Ory Network Billing Permissions API
  slug: open-ory-network-permissions-api
- collection_type: open
  name: Ory Network Billing Project Tokens API
  slug: open-ory-network-project-tokens-api
- collection_type: open
  name: Ory Network Billing Projects API
  slug: open-ory-network-projects-api
- collection_type: open
  name: Ory Network Billing Relationships API
  slug: open-ory-network-relationships-api
- collection_type: open
  name: Ory Network API
  slug: open-ory-network
- collection_type: open
  name: Ory Oathkeeper API
  slug: open-ory-oathkeeper
- collection_type: open
  name: Ory Hydra api oAuth2 API
  slug: open-ory-oauth2-api
- collection_type: open
  name: Ory Hydra api oidc API
  slug: open-ory-oidc-api
- collection_type: open
  name: Ory Hydra api permission API
  slug: open-ory-permission-api
- collection_type: open
  name: Ory Hydra api relationship API
  slug: open-ory-relationship-api
- collection_type: open
  name: Ory Hydra api wellknown API
  slug: open-ory-wellknown-api
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ory/lumen
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ory/claude-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ory/codex-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ory/gemini-cli-extension
- group: design
  href: https://artifacts.apis.io/ory/rules/ory-rules.yml
  title: ''
  type: Spectral
  url: rules/ory-rules.yml
- group: design
  href: https://artifacts.apis.io/ory/json-ld/ory-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ory-context.jsonld
- group: design
  href: https://artifacts.apis.io/ory/vocabulary/ory-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ory-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ory/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ory/data-model/ory-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ory-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ory.com/security
- group: design
  href: https://artifacts.apis.io/ory/errors/ory-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ory-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ory/conformance/ory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ory-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ory/llms/ory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ory-llms.txt
- group: auth
  href: https://artifacts.apis.io/ory/well-known/ory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ory-security.txt
- group: agent
  href: https://artifacts.apis.io/ory/well-known/ory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ory-well-known.yml
- group: other
  href: https://artifacts.apis.io/ory/hosts/ory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ory-hosts.yml
- group: build
  href: https://artifacts.apis.io/ory/integrations/ory-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ory-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ory/vendors/ory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ory-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ory.com/legal/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ory.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ory.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ory.com/press
- group: start
  title: ''
  type: Login
  url: https://console.ory.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ory.com/docs/network/getting-started
- group: commercial
  href: https://artifacts.apis.io/ory/plans/ory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ory-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ory/rate-limits/ory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ory-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ory/finops/ory-finops.yml
  title: ''
  type: FinOps
  url: finops/ory-finops.yml
- group: other
  href: https://artifacts.apis.io/ory/capabilities/ory-capability-edges.yml
  title: Ory Business Capability Map
  type: CapabilityMap
  url: capabilities/ory-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ory/hydra/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ory/hydra/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/ory/hydra/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ory/hydra/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ory/hydra/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/ory/hydra/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/ory/agentic-access/ory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ory/security/ory-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ory-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ory/security/ory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ory/security/ory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ory-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ory/authentication/ory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ory-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ory/scopes/ory-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ory-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ory-corp
- group: company
  title: ''
  type: Website
  url: https://www.ory.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ory.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ory
- group: company
  title: ''
  type: Blog
  url: https://www.ory.com/blog/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/ory/mcp
- group: other
  href: https://artifacts.apis.io/ory/compliance/ory-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ory-compliance.yml
coverage:
  checked: '2026-12-11'
  detail: Documentation pages are HTML without downloadable OpenAPI/AsyncAPI specs; attempts to fetch spec URLs returned 401 or not found.
  evidence:
  - status: 200
    url: https://www.ory.com/docs/reference/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-25'
description: Ory is an open source identity infrastructure platform that provides a comprehensive suite of IAM solutions. It includes OAuth2 and OpenID Connect servers (Hydra), user management (Kratos), fine‑grained permissions and authorization (Keto), and a reverse‑proxy with policy enforcement (Oathkeeper). Ory offers both self‑hosted and cloud‑hosted deployments, serving millions of identities worldwide and supporting a vibrant global developer community with extensive documentation, SDKs, and integrations. The platform emphasizes security, scalability, and developer friendliness, enabling organizations to build authentication and authorization flows quickly and reliably.
finops:
- has_sources: true
  method: derived
  name: Ory Finops
  primary_unit: subscription
  service_category: ''
  slug: ory-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ory.png
json_schemas:
- name: HandledLoginRequest is the request payload used to accept a login request.
  property_count: 9
  slug: ory-accept-oauth2-login-request
- name: batchCheckPermissionBody
  property_count: 1
  slug: ory-batch-check-permission-body
- name: batchCheckPermissionResult
  property_count: 1
  slug: ory-batch-check-permission-result
- name: BatchCreateImportedApiKeysResponse
  property_count: 3
  slug: ory-batch-create-imported-api-keys-response
- name: CheckOPLSyntaxResponse represents the response for an OPL syntax check request.
  property_count: 1
  slug: ory-check-opl-syntax-result
- name: Check Permission Result
  property_count: 1
  slug: ory-check-permission-result
- name: createEventStreamBody
  property_count: 10
  slug: ory-create-event-stream-body
- name: createIdentityBody
  property_count: 10
  slug: ory-create-identity-body
- name: createJsonWebKeySet
  property_count: 3
  slug: ory-create-json-web-key-set
- name: createOrganizationOnboardingPortalLinkBody
  property_count: 19
  slug: ory-create-organization-onboarding-portal-link-body
- name: createRecoveryCodeForIdentityBody
  property_count: 3
  slug: ory-create-recovery-code-for-identity-body
- name: createRelationshipBody
  property_count: 5
  slug: ory-create-relationship-body
- name: CreateVerifiableCredentialRequestBody contains the request body to request a verifiable credential.
  property_count: 3
  slug: ory-create-verifiable-credential-request-body
- name: CreateWorkspaceApiKeyBody
  property_count: 2
  slug: ory-create-workspace-api-key-body
- name: Token derivation messages
  property_count: 6
  slug: ory-derive-token-request
- name: elementsConfiguration
  property_count: 19
  slug: ory-elements-configuration
- name: EventStream
  property_count: 5
  slug: ory-event-stream
- name: expandedPermissionTree
  property_count: 3
  slug: ory-expanded-permission-tree
- name: The health status of the service.
  property_count: 1
  slug: ory-health-status
- name: IdentityInput
  property_count: 4
  slug: ory-identity-input
- name: Identity represents an Ory Kratos identity
  property_count: 15
  slug: ory-identity
- name: ImportApiKeyRequest imports an external HMAC-based API key
  property_count: 10
  slug: ory-import-api-key-request
- name: ImportedApiKey
  property_count: 15
  slug: ory-imported-api-key
- name: introspectedOAuth2Token
  property_count: 14
  slug: ory-introspected-oauth2-token
- name: IssuedApiKey
  property_count: 15
  slug: ory-issued-api-key
- name: jsonWebKey
  property_count: 17
  slug: ory-json-web-key
- name: jsonWebKeySet
  property_count: 1
  slug: ory-json-web-key-set
- name: listEventStreams
  property_count: 1
  slug: ory-list-event-streams
- name: listWorkspaceProjects
  property_count: 3
  slug: ory-list-workspace-projects
- name: listWorkspaces
  property_count: 3
  slug: ory-list-workspaces
- name: Login Flow
  property_count: 19
  slug: ory-login-flow
- name: message
  property_count: 12
  slug: ory-message
- name: OAuth 2.0 Client
  property_count: 51
  slug: ory-o-auth2-client
- name: OAuth 2.0 Client Token Lifespans
  property_count: 13
  slug: ory-o-auth2-client-token-lifespans
- name: Contains information on an ongoing consent request.
  property_count: 14
  slug: ory-o-auth2-consent-request
- name: Contains information on an ongoing login request.
  property_count: 9
  slug: ory-o-auth2-login-request
- name: OAuth2Client
  property_count: 8
  slug: ory-oauth2-client
- name: OpenID Connect Discovery Metadata
  property_count: 32
  slug: ory-oidc-configuration
- name: oidcUserInfo
  property_count: 19
  slug: ory-oidc-user-info
- name: onboardingPortalLink
  property_count: 24
  slug: ory-onboarding-portal-link
- name: OrganizationBody
  property_count: 4
  slug: ory-organization-body
- name: organizationOnboardingPortalLinksResponse
  property_count: 1
  slug: ory-organization-onboarding-portal-links-response
- name: Organization
  property_count: 4
  slug: ory-organization
- name: postCheckPermissionBody
  property_count: 5
  slug: ory-post-check-permission-body
- name: postCheckPermissionOrErrorBody
  property_count: 5
  slug: ory-post-check-permission-or-error-body
- name: ProjectApiKey
  property_count: 4
  slug: ory-project-api-key
- name: Project
  property_count: 6
  slug: ory-project
- name: Recovery Code for Identity
  property_count: 3
  slug: ory-recovery-code-for-identity
- name: A Recovery Flow
  property_count: 11
  slug: ory-recovery-flow
- name: registrationFlow
  property_count: 15
  slug: ory-registration-flow
- name: RelationTuple
  property_count: 5
  slug: ory-relation-tuple
- name: relationshipNamespaces
  property_count: 1
  slug: ory-relationship-namespaces
- name: relationshipPatch
  property_count: 2
  slug: ory-relationship-patch
- name: relationship
  property_count: 5
  slug: ory-relationship
- name: relationships
  property_count: 2
  slug: ory-relationships
- name: session
  property_count: 10
  slug: ory-session
- name: Update Event Stream Body
  property_count: 10
  slug: ory-set-event-stream-body
- name: Flow represents a Settings Flow
  property_count: 12
  slug: ory-settings-flow
- name: Subscription
  property_count: 5
  slug: ory-subscription
- name: successfulProjectUpdate
  property_count: 2
  slug: ory-successful-project-update
- name: TokenResponse
  property_count: 6
  slug: ory-token-response
- name: updateIdentityBody
  property_count: 7
  slug: ory-update-identity-body
- name: updateWorkspaceBody
  property_count: 2
  slug: ory-update-workspace-body
- name: VerifiableCredentialResponse contains the verifiable credential.
  property_count: 2
  slug: ory-verifiable-credential-response
- name: A Verification Flow
  property_count: 10
  slug: ory-verification-flow
- name: VerifyApiKeyResponse
  property_count: 15
  slug: ory-verify-api-key-response
- name: workspaceApiKey
  property_count: 9
  slug: ory-workspace-api-key
- name: workspace
  property_count: 8
  slug: ory-workspace
jsonld:
- class_count: 120
  name: Ory Context
  property_count: 272
  slug: ory-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Ory
nav: Providers
network: true
overview: 'Ory publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Frontend API, Identity API, Jwk API, and 25 more. Tagged areas include Authentication, Authorization, Identity, OAuth, and OpenID Connect.


  The Ory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ory''s developer surface includes getting-started guide, authentication, documentation, engineering blog, and 43 more developer resources.'
plans:
- name: Ory Plans Pricing
  plan_count: 5
  slug: ory-plans-pricing
- name: Ory Price Estimates
  plan_count: 0
  slug: ory-price-estimates
random_paper: 26
rate_limits:
- limit_count: 8
  name: Ory Rate Limits
  slug: ory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Ory API Rules
  rule_count: 64
  severity_counts:
    error: 43
    hint: 0
    info: 7
    warn: 14
  slug: ory-rules
scopes:
- name: Ory Scopes
  scope_count: 3
  slug: ory-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: base
      contribution: 3.62
      facet: open_source
      score: 97.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.35
  coverage:
    artifact_dirs: 41
    catalog_earned: 78.8
    catalog_earned_first_party: 12.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 66.4
    developer_ergonomics: 49.3
    discoverability: 82.1
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 97.0
  previous_composite: 70.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 64.3
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/ory/ory-2026-06-20T191212.png
security:
- kind: authentication
  name: Ory Authentication
  slug: ory-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Ory Domain Security
  slug: ory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ory Vulnerability Disclosure
  slug: ory-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Ory Trust Center
  slug: ory-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 3
skills:
- name: ory-create-and-list-projects
  slug: ory-create-and-list-projects
  url: https://artifacts.apis.io/ory/skills/ory-create-and-list-projects.md
- name: ory-login-browser-flow
  slug: ory-login-browser-flow
  url: https://artifacts.apis.io/ory/skills/ory-login-browser-flow.md
- name: ory-oidc-client-lifecycle
  slug: ory-oidc-client-lifecycle
  url: https://artifacts.apis.io/ory/skills/ory-oidc-client-lifecycle.md
slug: ory
tags:
- Authentication
- Authorization
- Identity
- OAuth
- OpenID Connect
- Open Source
- Identity Federation
website: https://www.ory.com
---
