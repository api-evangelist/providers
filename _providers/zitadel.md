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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Zitadel Agentic Access
  operation_count: 32
  slug: zitadel-agentic-access
  summary_line: 32 operations · 18 acting
api_count: 2
apis:
- description: The Zitadel Auth API provides endpoints for authenticated users to perform operations on their own accounts, including profile management, session handling, MFA setup, and personal data management. Ac
  name: Zitadel Auth API
  slug: auth-api
- description: The Zitadel Admin API provides instance-level configuration for Zitadel administrators. Used to configure instance-wide settings, default policies, SMTP, SMS providers, and manage identity providers a
  name: Zitadel Admin API
  slug: admin-api
- description: Zitadel implements the OpenID Connect and OAuth 2.0 standards for authentication and authorization flows. Provides authorization code flow, client credentials, device code, token introspection, and us
  name: Zitadel OIDC / OAuth 2.0
  slug: oidc-oauth
- description: Zitadel provides SAML 2.0 single sign-on support, enabling enterprises to integrate with Zitadel using SAML identity federation. Accessible at /saml/v2/.
  name: Zitadel SAML API
  slug: saml-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage organizations and organizational domains
  name: Zitadel Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: Search organizations I can access
    question: Which organizations can I search for in Zitadel?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: getMyOrg
    intent: Get the organization I'm signed in to
    question: Which organization is my current context?
  - id: listOrgMembers
    intent: List members and roles in my organization
    question: Who are the members of my organization and what roles do they have?
  - id: addOrgMember
    intent: Add a user as an organization member
    question: How do I add a user to my organization?
  phrasing_ops: 5
  slug: zitadel-organizations-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage project roles and role grants
  name: Zitadel Roles API
  phrasing_intents:
  - id: createProjectRole
    intent: Create a role in a project
    question: How do I create a new role for a project?
  - id: listProjectRoles
    intent: List roles in a project
    question: What roles are defined in my project?
  phrasing_ops: 2
  slug: zitadel-roles-api
- baseURL: /api/v1
  baseurl_source: spec
  description: An authentication attempt is one sign-in round, and it expires 15 minutes after creation. These operations create an attempt, issue challenges, verify proofs and create the handoff token that the sess
  name: Zitadel Authentication Attempts API
  slug: zitadel-authentication-attempts-api
- baseURL: /api/v1
  baseurl_source: spec
  description: 'Branding sets how the login looks: its layout, asset URLs and Liquid template. Each publish creates an immutable revision. The login renders the revision the deployed release pins.'
  name: Zitadel Branding API
  slug: zitadel-branding-api
- baseURL: /api/v1
  baseurl_source: spec
  description: A delegation is one client's authority to act for one user, given by an identity assertion (ID-JAG) of an issuer a team of the project trusts. These operations query, get and revoke a project's delega
  name: Zitadel Delegations API
  slug: zitadel-delegations-api
- baseURL: /api/v1
  baseurl_source: spec
  description: A deployment makes one release live on one or more targets — the project's primary origins, or preview URLs — and freezes the variable values those targets use. Deployments form an append-only history
  name: Zitadel Deployments API
  slug: zitadel-deployments-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Event webhooks are the requests the server POSTs to a webhook sink as it stores events, one event per request and, within a project, in the order they were stored. The body is the event as `GET /event
  name: Zitadel Event Webhooks API
  slug: zitadel-event-webhooks-api
- baseURL: /api/v1
  baseurl_source: spec
  description: 'Events are the project''s audit trail: identity, session, admin and entity events. These operations list and read them; filter the list by `category` or `event_type`. An event''s `event_type` selects it'
  name: Zitadel Events API
  slug: zitadel-events-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Flow definitions are templates for user journeys such as sign-in, registration and recovery. These operations create, list and read them; each create publishes a new revision under the flow's name.
  name: Zitadel Flow Definitions API
  slug: zitadel-flow-definitions-api
- baseURL: /api/v1
  baseurl_source: spec
  description: A flow is one browser journey, such as sign-in, registration or recovery. These operations start a flow, return its current step and accept the step the user submits.
  name: Zitadel Flows API
  slug: zitadel-flows-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Grants give a user or a team the project.viewer, project.editor or project.admin role on a project. These operations create, get, query and revoke grants. There is no operation to change a grant's rol
  name: Zitadel Grants API
  slug: zitadel-grants-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Invitations are 72-hour links that grant a project role (or, later, a team role) to whoever redeems them. These operations create, list, read and cancel invitations, and look up, accept or decline one
  name: Zitadel Invitations API
  slug: zitadel-invitations-api
- baseURL: /api/v1
  baseurl_source: spec
  description: OAuth settings say whether a project's OAuth authorization server answers. A release publishes them as an immutable revision, and this operation reads one back. There is no operation that publishes th
  name: Zitadel OAuth Settings API
  slug: zitadel-oauth-settings-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Previews are the preview URLs that are live. A deployment to a URL matching one of the project's preview patterns creates or renews its preview. These operations list previews and remove one before it
  name: Zitadel Previews API
  slug: zitadel-previews-api
- baseURL: /api/v1
  baseurl_source: spec
  description: 'A release is a snapshot of a project''s configuration: one revision of each resource, plus who made it, when, and from which commit. It points at those revisions and never copies their content, which s'
  name: Zitadel Releases API
  slug: zitadel-releases-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Schemas define the typed shape of user data and of other configurable resources. These operations create, list and read schemas.
  name: Zitadel Schemas API
  slug: zitadel-schemas-api
- baseURL: /api/v1
  baseurl_source: spec
  description: 'Search finds the resources of a project, or of the projects a person can act on, that match a text, across resource types in one request. It answers with references; the resources themselves are read '
  name: Zitadel Search API
  slug: zitadel-search-api
- baseURL: /api/v1
  baseurl_source: spec
  description: A session is the durable record of an anonymous or signed-in user. These operations create and read sessions, exchange a handoff token for one, and revoke it.
  name: Zitadel Sessions API
  slug: zitadel-sessions-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Liveness and readiness probes. They answer under `/api/v1` like every operation, and at the root, `/livez` and `/readyz`, where orchestrators probe them.
  name: Zitadel System API
  slug: zitadel-system-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Teams group users inside a project and can own projects. These operations create, read, update, query and deactivate teams.
  name: Zitadel Teams API
  slug: zitadel-teams-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Named values a project enters and references from configuration documents as `${{ NAME }}`. A variable has a value per kind, `primary` or `preview`, and each deployment freezes the values of its kind.
  name: Zitadel Variables API
  slug: zitadel-variables-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage OIDC, SAML, and API applications
  name: Zitadel Applications API
  phrasing_intents:
  - id: createOidcApp
    intent: Create an OIDC application
    question: How do I register a web app that uses OpenID Connect?
  - id: createApiApp
    intent: Create an API application
    question: How do I create a machine-to-machine API app?
  - id: listApps
    intent: List applications in a project
    question: Which applications exist in my project?
  - id: getAppById
    intent: Get an application's configuration
    question: What redirect URIs and grant types does a given app have?
  - id: removeApp
    intent: Delete an application
    question: How do I remove an OIDC or API app from a project?
  phrasing_ops: 5
  slug: zitadel-applications-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage external identity provider configurations
  name: Zitadel Identity Providers API
  phrasing_intents:
  - id: listIdps
    intent: List configured identity providers
    question: Which external identity providers are configured for my organization?
  phrasing_ops: 1
  slug: zitadel-identity-providers-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage login, password, and notification policies
  name: Zitadel Policies API
  phrasing_intents:
  - id: getLoginPolicy
    intent: Get the login policy
    question: What authentication methods are allowed for my organization?
  - id: updateLoginPolicy
    intent: Update the login policy
    question: How do I disable password registration?
  - id: getPasswordLockoutPolicy
    intent: Get the password lockout policy
    question: How many failed attempts lock out a password?
  phrasing_ops: 3
  slug: zitadel-policies-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage projects and project grants
  name: Zitadel Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a project
    question: How do I group applications and roles into a project?
  - id: listProjects
    intent: Search projects
    question: Which projects exist in my organization?
  - id: getProjectById
    intent: Get a project
    question: What are the settings of one project?
  - id: updateProject
    intent: Update a project
    question: How do I rename a project?
  - id: removeProject
    intent: Delete a project
    question: How do I permanently delete a project?
  phrasing_ops: 5
  slug: zitadel-projects-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage human and machine users
  name: Zitadel Users API
  phrasing_intents:
  - id: listUsers
    intent: Search users in the organization
    question: How do I find users in my Zitadel organization by email or name?
  - id: createHumanUser
    intent: Create a human user
    question: How do I add a real person as a user with an email and password?
  - id: createMachineUser
    intent: Create a machine user
    question: How do I create a service account for my application?
  - id: getUserById
    intent: Get a user's profile
    question: How do I look up a user's profile by ID?
  - id: removeUser
    intent: Delete a user permanently
    question: How do I permanently remove a user from my organization?
  - id: deactivateUser
    intent: Deactivate a user account
    question: How do I stop a user from logging in without deleting them?
  - id: reactivateUser
    intent: Reactivate a deactivated user
    question: How do I bring a deactivated user back online?
  - id: lockUser
    intent: Lock a user account
    question: How do I lock a user account after suspicious activity?
  phrasing_ops: 11
  slug: zitadel-users-api
artifact_total: 189
asyncapis:
- description: ''
  name: Zitadel Webhooks
  slug: zitadel-webhooks
collections:
- collection_type: postman
  name: Zitadel Management Applications API
  slug: postman-zitadel-applications-api
- collection_type: postman
  name: Zitadel Management Applications Identity Providers API
  slug: postman-zitadel-identity-providers-api
- collection_type: postman
  name: Zitadel Management Applications Organizations API
  slug: postman-zitadel-organizations-api
- collection_type: postman
  name: Zitadel Management Applications Policies API
  slug: postman-zitadel-policies-api
- collection_type: postman
  name: Zitadel Management Applications Projects API
  slug: postman-zitadel-projects-api
- collection_type: postman
  name: Zitadel Management Applications Roles API
  slug: postman-zitadel-roles-api
- collection_type: postman
  name: Zitadel Management Applications Users API
  slug: postman-zitadel-users-api
- collection_type: open
  name: Zitadel Management Applications API
  slug: open-zitadel-applications-api
- collection_type: open
  name: Zitadel Management Applications Identity Providers API
  slug: open-zitadel-identity-providers-api
- collection_type: open
  name: Zitadel Management API
  slug: open-zitadel-management
- collection_type: open
  name: Zitadel Management Applications Organizations API
  slug: open-zitadel-organizations-api
- collection_type: open
  name: Zitadel Management Applications Policies API
  slug: open-zitadel-policies-api
- collection_type: open
  name: Zitadel Management Applications Projects API
  slug: open-zitadel-projects-api
- collection_type: open
  name: Zitadel Management Applications Roles API
  slug: open-zitadel-roles-api
- collection_type: open
  name: Zitadel Management Applications Users API
  slug: open-zitadel-users-api
common:
- group: design
  href: https://artifacts.apis.io/zitadel/rules/zitadel-rules.yml
  title: ''
  type: Spectral
  url: rules/zitadel-rules.yml
- group: design
  href: https://artifacts.apis.io/zitadel/rules/zitadel-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zitadel-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zitadel/vocabulary/zitadel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zitadel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zitadel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zitadel/asyncapi/zitadel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zitadel-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zitadel/data-model/zitadel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zitadel-data-model.yml
- group: design
  href: https://artifacts.apis.io/zitadel/conventions/zitadel-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zitadel-conventions.yml
- group: design
  href: https://artifacts.apis.io/zitadel/conventions/zitadel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zitadel-conventions.yml
- group: design
  href: https://artifacts.apis.io/zitadel/errors/zitadel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zitadel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zitadel/conformance/zitadel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zitadel-conformance.yml
- group: other
  href: https://artifacts.apis.io/zitadel/overlays/zitadel-applications-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zitadel-applications-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zitadel/llms/zitadel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zitadel-llms.txt
- group: auth
  href: https://artifacts.apis.io/zitadel/well-known/zitadel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zitadel-security.txt
- group: auth
  href: https://artifacts.apis.io/zitadel/well-known/zitadel-preview-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zitadel-preview-security.txt
- group: agent
  href: https://artifacts.apis.io/zitadel/well-known/zitadel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zitadel-well-known.yml
- group: other
  href: https://artifacts.apis.io/zitadel/hosts/zitadel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zitadel-hosts.yml
- group: build
  href: https://artifacts.apis.io/zitadel/integrations/zitadel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zitadel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zitadel/vendors/zitadel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zitadel-vendors.yml
- group: build
  href: https://artifacts.apis.io/zitadel/packages/zitadel-packages.yml
  title: ''
  type: Packages
  url: packages/zitadel-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zitadel.com/
- group: operate
  title: ''
  type: Support
  url: https://help.zitadel.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://zitadel.com/roadmap
- group: start
  title: ''
  type: Login
  url: https://zitadel.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://zitadel.com/docs/reference/api/org
- group: start
  title: ''
  type: GettingStarted
  url: https://zitadel.com/docs/guides/start/quickstart
- group: auth
  href: https://artifacts.apis.io/zitadel/scopes/zitadel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zitadel-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/zitadel/plans/zitadel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zitadel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zitadel/rate-limits/zitadel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zitadel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zitadel/finops/zitadel-finops.yml
  title: ''
  type: FinOps
  url: finops/zitadel-finops.yml
- group: other
  href: https://artifacts.apis.io/zitadel/capabilities/zitadel-capability-edges.yml
  title: Zitadel Business Capability Map
  type: CapabilityMap
  url: capabilities/zitadel-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/zitadel/zitadel/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/zitadel/zitadel/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/zitadel/zitadel/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/zitadel/zitadel/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/zitadel/zitadel/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zitadel/overview
- group: agent
  href: https://artifacts.apis.io/zitadel/agentic-access/zitadel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zitadel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zitadel/security/zitadel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zitadel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zitadel/security/zitadel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zitadel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zitadel/authentication/zitadel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zitadel-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://zitadel.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zitadel
- group: company
  title: ''
  type: Website
  url: https://zitadel.com
- group: docs
  title: ''
  type: Documentation
  url: https://zitadel.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zitadel
- group: build
  title: zitadel-go (Go)
  type: SDKs
  url: https://github.com/zitadel/zitadel-go
- group: build
  title: zitadel-java (Java)
  type: SDKs
  url: https://github.com/zitadel/zitadel-java
- group: build
  title: Terraform Provider for Zitadel
  type: Tools
  url: https://github.com/zitadel/terraform-provider-zitadel
- group: build
  title: Zitadel Helm Charts
  type: Tools
  url: https://github.com/zitadel/zitadel-charts
- group: commercial
  title: ''
  type: Pricing
  url: https://zitadel.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zitadel.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zitadel.com/legal/terms-of-service
- group: commercial
  title: GNU AGPLv3
  type: License
  url: https://github.com/zitadel/zitadel/blob/main/LICENSE
- group: design
  href: https://artifacts.apis.io/zitadel/json-ld/zitadel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zitadel-context.jsonld
- group: design
  href: https://artifacts.apis.io/zitadel/rules/zitadel-spectral.yaml
  title: ''
  type: SpectralRules
  url: rules/zitadel-spectral.yaml
- group: design
  href: https://artifacts.apis.io/zitadel/vocabulary/zitadel-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/zitadel-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/zitadel/terms/zitadel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zitadel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zitadel/privacy/zitadel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zitadel-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/zitadel/data-license/zitadel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zitadel-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zitadel/nextgen
created: '2026-03-25'
description: Zitadel is an open source identity infrastructure platform providing secure authentication and user management with built-in support for OAuth 2.0, OpenID Connect, SAML 2.0, SCIM, FIDO2, and passkeys. It offers multi-tenancy, fine-grained authorization, and a comprehensive management API for building and operating identity-first applications. Available as cloud-hosted and self-hosted deployments.
examples:
- key_count: 5
  name: Zitadel Management Create Human User Example
  slug: zitadel-management-create-human-user-example
- key_count: 2
  name: Zitadel Management Create Organization Example
  slug: zitadel-management-create-organization-example
- key_count: 4
  name: Zitadel Management Create Project Example
  slug: zitadel-management-create-project-example
- key_count: 2
  name: Zitadel Management List Users Example
  slug: zitadel-management-list-users-example
features:
- description: Native multi-tenant architecture with organizations and projects.
  name: Multi-Tenancy
- description: Standards-compliant OAuth 2.0 and OpenID Connect support.
  name: OAuth 2.0 / OIDC
- description: Enterprise SAML 2.0 single sign-on for identity federation.
  name: SAML 2.0
- description: SCIM-based user provisioning from upstream identity providers.
  name: SCIM
- description: Passwordless authentication with FIDO2 and passkeys.
  name: FIDO2 / Passkeys
- description: Multi-factor authentication including TOTP, U2F, and FIDO2.
  name: MFA
- description: Deploy as a managed cloud service or self-hosted on Kubernetes.
  name: Self-Hosted or Cloud
finops:
- has_sources: true
  method: derived
  name: Zitadel Finops
  primary_unit: subscription
  service_category: ''
  slug: zitadel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zitadel.png
integrations:
- description: Terraform provider for declarative Zitadel resource management.
  name: Terraform
- description: Helm charts for Zitadel deployment on Kubernetes.
  name: Kubernetes
- description: External identity provider integration with Google.
  name: Google Login
- description: External identity provider integration with GitHub.
  name: GitHub Login
- description: Federation with SAML identity providers.
  name: SAML IdPs
json_schemas:
- name: Application
  property_count: 4
  slug: zitadel-application
- name: AppResponse
  property_count: 4
  slug: zitadel-appresponse
- name: auth-attempt-response
  property_count: 10
  slug: zitadel-auth-attempt-response
- name: branding-revision-response
  property_count: 3
  slug: zitadel-branding-revision-response
- name: branding
  property_count: 8
  slug: zitadel-branding
- name: BuildReleaseRequest
  property_count: 4
  slug: zitadel-build-release-request
- name: challenge-response
  property_count: 6
  slug: zitadel-challenge-response
- name: create-auth-attempt-request
  property_count: 4
  slug: zitadel-create-auth-attempt-request
- name: CreateDeploymentRequest
  property_count: 7
  slug: zitadel-create-deployment-request
- name: create-flow-definition-request
  property_count: 3
  slug: zitadel-create-flow-definition-request
- name: create-flow-request
  property_count: 11
  slug: zitadel-create-flow-request
- name: CreateGrantRequest
  property_count: 4
  slug: zitadel-create-grant-request
- name: CreateInvitationRequest
  property_count: 0
  slug: zitadel-create-invitation-request
- name: CreateInvitationResponse
  property_count: 0
  slug: zitadel-create-invitation-response
- name: create-release-request
  property_count: 4
  slug: zitadel-create-release-request
- name: create-session-request
  property_count: 2
  slug: zitadel-create-session-request
- name: create-team-membership-request
  property_count: 1
  slug: zitadel-create-team-membership-request
- name: create-team-request
  property_count: 1
  slug: zitadel-create-team-request
- name: CreateApiAppRequest
  property_count: 2
  slug: zitadel-createapiapprequest
- name: CreateHumanUserRequest
  property_count: 6
  slug: zitadel-createhumanuserrequest
- name: CreateMachineUserRequest
  property_count: 4
  slug: zitadel-createmachineuserrequest
- name: CreateOidcAppRequest
  property_count: 11
  slug: zitadel-createoidcapprequest
- name: CreateProjectRequest
  property_count: 4
  slug: zitadel-createprojectrequest
- name: CreateUserResponse
  property_count: 2
  slug: zitadel-createuserresponse
- name: Delegation
  property_count: 15
  slug: zitadel-delegation
- name: Deployment
  property_count: 9
  slug: zitadel-deployment
- name: Error
  property_count: 3
  slug: zitadel-error
- name: event
  property_count: 0
  slug: zitadel-event
- name: exchange-request
  property_count: 2
  slug: zitadel-exchange-request
- name: flow-definition-list-response
  property_count: 2
  slug: zitadel-flow-definition-list-response
- name: flow-definition-response
  property_count: 6
  slug: zitadel-flow-definition-response
- name: flow-response
  property_count: 9
  slug: zitadel-flow-response
- name: flow-submit-request
  property_count: 7
  slug: zitadel-flow-submit-request
- name: Grant
  property_count: 8
  slug: zitadel-grant
- name: handoff-response
  property_count: 2
  slug: zitadel-handoff-response
- name: HumanEmail
  property_count: 2
  slug: zitadel-humanemail
- name: HumanPhone
  property_count: 2
  slug: zitadel-humanphone
- name: HumanProfile
  property_count: 7
  slug: zitadel-humanprofile
- name: HumanUser
  property_count: 5
  slug: zitadel-humanuser
- name: LookupInvitationResponse
  property_count: 0
  slug: zitadel-invitation-lookup-response
- name: Invitation
  property_count: 0
  slug: zitadel-invitation
- name: InvitationTokenRequest
  property_count: 1
  slug: zitadel-invitation-token-request
- name: issue-challenge-request
  property_count: 2
  slug: zitadel-issue-challenge-request
- name: list-branding-response
  property_count: 2
  slug: zitadel-list-branding-response
- name: list-deployments-response
  property_count: 2
  slug: zitadel-list-deployments-response
- name: list-events-response
  property_count: 2
  slug: zitadel-list-events-response
- name: ListInvitationsResponse
  property_count: 2
  slug: zitadel-list-invitations-response
- name: list-previews-response
  property_count: 2
  slug: zitadel-list-previews-response
- name: list-releases-response
  property_count: 2
  slug: zitadel-list-releases-response
- name: list-schemas-response
  property_count: 2
  slug: zitadel-list-schemas-response
- name: ListDetails
  property_count: 3
  slug: zitadel-listdetails
- name: ListOrgsRequest
  property_count: 2
  slug: zitadel-listorgsrequest
- name: ListOrgsResponse
  property_count: 2
  slug: zitadel-listorgsresponse
- name: ListProjectsResponse
  property_count: 2
  slug: zitadel-listprojectsresponse
- name: ListQuery
  property_count: 3
  slug: zitadel-listquery
- name: ListUsersRequest
  property_count: 2
  slug: zitadel-listusersrequest
- name: ListUsersResponse
  property_count: 2
  slug: zitadel-listusersresponse
- name: LoginPolicy
  property_count: 13
  slug: zitadel-loginpolicy
- name: MachineUser
  property_count: 3
  slug: zitadel-machineuser
- name: Application
  property_count: 5
  slug: zitadel-management-application
- name: HumanUser
  property_count: 3
  slug: zitadel-management-human-user
- name: MachineUser
  property_count: 3
  slug: zitadel-management-machine-user
- name: ObjectDetails
  property_count: 4
  slug: zitadel-management-object-details
- name: Organization
  property_count: 5
  slug: zitadel-management-organization
- name: Project
  property_count: 7
  slug: zitadel-management-project
- name: User
  property_count: 8
  slug: zitadel-management-user
- name: Membership
  property_count: 4
  slug: zitadel-membership
- name: oauth-settings-revision-response
  property_count: 3
  slug: zitadel-oauth-settings-revision-response
- name: ObjectDetails
  property_count: 4
  slug: zitadel-objectdetails
- name: Organization
  property_count: 5
  slug: zitadel-organization
- name: OrgResponse
  property_count: 1
  slug: zitadel-orgresponse
- name: Project
  property_count: 8
  slug: zitadel-project
- name: ProjectResponse
  property_count: 1
  slug: zitadel-projectresponse
- name: query-delegations-request
  property_count: 4
  slug: zitadel-query-delegations-request
- name: query-delegations-response
  property_count: 2
  slug: zitadel-query-delegations-response
- name: query-grants-request
  property_count: 5
  slug: zitadel-query-grants-request
- name: query-grants-response
  property_count: 2
  slug: zitadel-query-grants-response
- name: query-sessions-request
  property_count: 4
  slug: zitadel-query-sessions-request
- name: query-sessions-response
  property_count: 2
  slug: zitadel-query-sessions-response
- name: query-teams-request
  property_count: 4
  slug: zitadel-query-teams-request
- name: query-teams-response
  property_count: 2
  slug: zitadel-query-teams-response
- name: Release
  property_count: 6
  slug: zitadel-release
- name: RemovePreviewRequest
  property_count: 1
  slug: zitadel-remove-preview-request
- name: RollbackDeploymentRequest
  property_count: 2
  slug: zitadel-rollback-deployment-request
- name: Schema
  property_count: 3
  slug: zitadel-schema
- name: SchemaUrl
  property_count: 2
  slug: zitadel-schema-url
- name: search-request
  property_count: 3
  slug: zitadel-search-request
- name: search-response
  property_count: 4
  slug: zitadel-search-response
- name: session-response
  property_count: 11
  slug: zitadel-session-response
- name: session-with-token-response
  property_count: 2
  slug: zitadel-session-with-token-response
- name: TeamMembership
  property_count: 5
  slug: zitadel-team-membership
- name: team-response
  property_count: 5
  slug: zitadel-team-response
- name: UpdateVariablesRequest
  property_count: 0
  slug: zitadel-update-variables-request
- name: UserSchema
  property_count: 8
  slug: zitadel-user-schema
- name: User
  property_count: 7
  slug: zitadel-user
- name: UserResponse
  property_count: 1
  slug: zitadel-userresponse
- name: VariableByKind
  property_count: 2
  slug: zitadel-variable-by-kind
- name: VariablesByKind
  property_count: 0
  slug: zitadel-variables-by-kind
- name: Variables
  property_count: 0
  slug: zitadel-variables
- name: verify-challenge-request
  property_count: 0
  slug: zitadel-verify-challenge-request
json_structures:
- name: Zitadel Management Application Structure
  property_count: 4
  slug: zitadel-management-application-structure
- name: Zitadel Management Human User Structure
  property_count: 3
  slug: zitadel-management-human-user-structure
- name: Zitadel Management Machine User Structure
  property_count: 3
  slug: zitadel-management-machine-user-structure
- name: Zitadel Management Organization Structure
  property_count: 4
  slug: zitadel-management-organization-structure
- name: Zitadel Management Project Structure
  property_count: 6
  slug: zitadel-management-project-structure
- name: Zitadel Management User Structure
  property_count: 7
  slug: zitadel-management-user-structure
- name: Zitadel Structure
  property_count: 0
  slug: zitadel-structure
jsonld:
- class_count: 6
  name: Zitadel Context
  property_count: 15
  slug: zitadel-context
layout: provider
modified: '2026-09-16'
name: Zitadel
nav: Providers
network: true
overview: 'Zitadel publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Organizations API, Roles API, Authentication Attempts API, and 27 more. Tagged areas include Authentication, Authorization, Identity and Access Management, Open Source, and OAuth.


  The Zitadel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Zitadel''s developer surface includes support, API reference, getting-started guide, authentication, engineering blog, documentation, tooling, and 53 more developer resources.'
plans:
- name: Zitadel Plans Pricing
  plan_count: 3
  slug: zitadel-plans-pricing
- name: Zitadel Price Estimates
  plan_count: 0
  slug: zitadel-price-estimates
random_paper: 29
rate_limits:
- limit_count: 2
  name: Zitadel Rate Limits
  slug: zitadel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zitadel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zitadel-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Zitadel API Rules
  rule_count: 74
  severity_counts:
    error: 48
    hint: 0
    info: 7
    warn: 19
  slug: zitadel-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Zitadel — spectral rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: zitadel-spectral
scopes:
- name: Zitadel Scopes
  scope_count: 64
  slug: zitadel-scopes
  summary_line: 64 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.93
  coverage:
    artifact_dirs: 48
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 82.1
    developer_ergonomics: 56.4
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 28.0
      derived: 0
      marker_coverage: 69.2
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zitadel/zitadel-2026-06-20T201924.png
security:
- kind: authentication
  name: Zitadel Authentication
  slug: zitadel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zitadel Domain Security
  slug: zitadel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zitadel Vulnerability Disclosure
  slug: zitadel-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: zitadel-create-and-list-project-roles
  slug: zitadel-create-and-list-project-roles
  url: https://artifacts.apis.io/zitadel/skills/zitadel-create-and-list-project-roles.md
- name: zitadel-manage-org-members
  slug: zitadel-manage-org-members
  url: https://artifacts.apis.io/zitadel/skills/zitadel-manage-org-members.md
- name: zitadel-projects-view-details
  slug: zitadel-projects-view-details
  url: https://artifacts.apis.io/zitadel/skills/zitadel-projects-view-details.md
slug: zitadel
tags:
- Authentication
- Authorization
- Identity and Access Management
- Open Source
- OAuth
- OpenID Connect
- Identity Federation
use_cases:
- description: B2C identity for customer-facing applications and portals.
  name: Customer Identity
- description: B2B/B2E identity for employees, contractors, and partners.
  name: Workforce Identity
- description: Service account identity and OAuth client credentials flow.
  name: Machine Identity
- description: Tenant-isolated identity for multi-tenant SaaS applications.
  name: SaaS Multi-Tenancy
website: https://zitadel.com
---
