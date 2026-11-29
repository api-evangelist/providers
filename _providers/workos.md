---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 96
  human_in_the_loop: 5
  name: WorkOS Agentic Access
  operation_count: 172
  slug: workos-agentic-access
  summary_line: 172 operations · 96 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Endpoints for the Admin Portal API.
  name: WorkOS Admin Portal API
  slug: workos-admin-portal-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage API keys for environments.
  name: WorkOS API Keys API
  slug: workos-api-keys-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage client secrets for Connect Applications.
  name: WorkOS Application.client Secrets API
  slug: workos-application-client-secrets-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage Connect Applications.
  name: WorkOS Applications API
  slug: workos-applications-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Create and query audit log events.
  name: WorkOS Audit Logs API
  slug: workos-audit-logs-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Authorization and access control.
  name: WorkOS Authorization API
  slug: workos-authorization-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage SSO connections.
  name: WorkOS Connections API
  slug: workos-connections-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage directories.
  name: WorkOS Directories API
  slug: workos-directories-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage directory groups.
  name: WorkOS Directory Groups API
  slug: workos-directory-groups-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage directory users.
  name: WorkOS Directory Users API
  slug: workos-directory-users-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Query events and event streams.
  name: WorkOS Events API
  slug: workos-events-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage feature flags.
  name: WorkOS Feature Flags API
  slug: workos-feature-flags-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage feature flag targets.
  name: WorkOS Feature Flags.targets API
  slug: workos-feature-flags-targets-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Organize and manage user groups within organizations.
  name: WorkOS Groups API
  slug: workos-groups-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Multi-factor authentication factor management.
  name: WorkOS Multi Factor Auth API
  slug: workos-multi-factor-auth-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Multi-factor authentication challenge verification.
  name: WorkOS Multi Factor Auth.challenges API
  slug: workos-multi-factor-auth-challenges-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organization domains.
  name: WorkOS Organization Domains API
  slug: workos-organization-domains-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organization-scoped API keys.
  name: WorkOS Organizations.api Keys API
  slug: workos-organizations-api-keys-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organizations.
  name: WorkOS Organizations API
  slug: workos-organizations-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage organization-scoped feature flags.
  name: WorkOS Organizations.feature Flags API
  slug: workos-organizations-feature-flags-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage permissions.
  name: WorkOS Permissions API
  slug: workos-permissions-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Data integration endpoints.
  name: WorkOS Pipes API
  slug: workos-pipes-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Radar fraud detection.
  name: WorkOS Radar API
  slug: workos-radar-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Single Sign-On endpoints.
  name: WorkOS SSO API
  slug: workos-sso-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: User authentication endpoints.
  name: WorkOS User Management.authentication API
  slug: workos-user-management-authentication-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage CORS origins for user management.
  name: WorkOS User Management.cors Origins API
  slug: workos-user-management-cors-origins-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage data providers.
  name: WorkOS User Management.data Providers API
  slug: workos-user-management-data-providers-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage user invitations.
  name: WorkOS User Management.invitations API
  slug: workos-user-management-invitations-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage JWT templates.
  name: WorkOS User Management.jwt Template API
  slug: workos-user-management-jwt-template-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Magic auth endpoints.
  name: WorkOS User Management.magic Auth API
  slug: workos-user-management-magic-auth-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Multi-factor authentication endpoints.
  name: WorkOS User Management.multi Factor Authentication API
  slug: workos-user-management-multi-factor-authentication-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage user organization memberships.
  name: WorkOS User Management.organization Membership API
  slug: workos-user-management-organization-membership-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage groups for a user organization membership.
  name: WorkOS User Management.organization Membership.groups API
  slug: workos-user-management-organization-membership-groups-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage redirect URIs.
  name: WorkOS User Management.redirect Uris API
  slug: workos-user-management-redirect-uris-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Session token verification keys.
  name: WorkOS User Management.session Tokens API
  slug: workos-user-management-session-tokens-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage users.
  name: WorkOS User Management.users API
  slug: workos-user-management-users-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage authorized applications for users.
  name: WorkOS User Management.users.authorized Applications API
  slug: workos-user-management-users-authorized-applications-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage user-scoped feature flags.
  name: WorkOS User Management.users.feature Flags API
  slug: workos-user-management-users-feature-flags-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Manage webhooks.
  name: WorkOS Webhooks API
  slug: workos-webhooks-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: Widget endpoints.
  name: WorkOS Widgets API
  slug: workos-widgets-api
- baseURL: https://api.workos.com
  baseurl_source: declared
  description: A unified interface that simplifies authentication and authorization across customers, partners, and external SaaS tools.
  name: WorkOS-connect API
  slug: workos-workos-connect-api
artifact_total: 348
collections:
- collection_type: postman
  name: WorkOS admin-portal API
  slug: postman-workos-admin-portal-api
- collection_type: postman
  name: WorkOS admin-portal api_keys API
  slug: postman-workos-api-keys-api
- collection_type: postman
  name: WorkOS admin-portal application.client-secrets API
  slug: postman-workos-application-client-secrets-api
- collection_type: postman
  name: WorkOS admin-portal applications API
  slug: postman-workos-applications-api
- collection_type: postman
  name: WorkOS admin-portal audit-logs API
  slug: postman-workos-audit-logs-api
- collection_type: postman
  name: WorkOS admin-portal authorization API
  slug: postman-workos-authorization-api
- collection_type: postman
  name: WorkOS admin-portal connections API
  slug: postman-workos-connections-api
- collection_type: postman
  name: WorkOS admin-portal directories API
  slug: postman-workos-directories-api
- collection_type: postman
  name: WorkOS admin-portal directory-groups API
  slug: postman-workos-directory-groups-api
- collection_type: postman
  name: WorkOS admin-portal directory-users API
  slug: postman-workos-directory-users-api
- collection_type: postman
  name: WorkOS admin-portal events API
  slug: postman-workos-events-api
- collection_type: postman
  name: WorkOS admin-portal feature-flags API
  slug: postman-workos-feature-flags-api
- collection_type: postman
  name: WorkOS admin-portal feature-flags.targets API
  slug: postman-workos-feature-flags-targets-api
- collection_type: postman
  name: WorkOS admin-portal groups API
  slug: postman-workos-groups-api
- collection_type: postman
  name: WorkOS admin-portal multi-factor-auth API
  slug: postman-workos-multi-factor-auth-api
- collection_type: postman
  name: WorkOS admin-portal multi-factor-auth.challenges API
  slug: postman-workos-multi-factor-auth-challenges-api
- collection_type: postman
  name: WorkOS admin-portal organization-domains API
  slug: postman-workos-organization-domains-api
- collection_type: postman
  name: WorkOS admin-portal organizations.api_keys API
  slug: postman-workos-organizations-api-keys-api
- collection_type: postman
  name: WorkOS admin-portal organizations API
  slug: postman-workos-organizations-api
- collection_type: postman
  name: WorkOS admin-portal organizations.feature-flags API
  slug: postman-workos-organizations-feature-flags-api
- collection_type: postman
  name: WorkOS admin-portal permissions API
  slug: postman-workos-permissions-api
- collection_type: postman
  name: WorkOS admin-portal pipes API
  slug: postman-workos-pipes-api
- collection_type: postman
  name: WorkOS admin-portal radar API
  slug: postman-workos-radar-api
- collection_type: postman
  name: WorkOS admin-portal sso API
  slug: postman-workos-sso-api
- collection_type: postman
  name: WorkOS admin-portal user-management.authentication API
  slug: postman-workos-user-management-authentication-api
- collection_type: postman
  name: WorkOS admin-portal user-management.cors-origins API
  slug: postman-workos-user-management-cors-origins-api
- collection_type: postman
  name: WorkOS admin-portal user-management.data-providers API
  slug: postman-workos-user-management-data-providers-api
- collection_type: postman
  name: WorkOS admin-portal user-management.invitations API
  slug: postman-workos-user-management-invitations-api
- collection_type: postman
  name: WorkOS admin-portal user-management.jwt-template API
  slug: postman-workos-user-management-jwt-template-api
- collection_type: postman
  name: WorkOS admin-portal user-management.magic-auth API
  slug: postman-workos-user-management-magic-auth-api
- collection_type: postman
  name: WorkOS admin-portal user-management.multi-factor-authentication API
  slug: postman-workos-user-management-multi-factor-authentication-api
- collection_type: postman
  name: WorkOS admin-portal user-management.organization-membership API
  slug: postman-workos-user-management-organization-membership-api
- collection_type: postman
  name: WorkOS admin-portal user-management.organization-membership.groups API
  slug: postman-workos-user-management-organization-membership-groups-api
- collection_type: postman
  name: WorkOS admin-portal user-management.redirect-uris API
  slug: postman-workos-user-management-redirect-uris-api
- collection_type: postman
  name: WorkOS admin-portal user-management.session-tokens API
  slug: postman-workos-user-management-session-tokens-api
- collection_type: postman
  name: WorkOS admin-portal user-management.users API
  slug: postman-workos-user-management-users-api
- collection_type: postman
  name: WorkOS admin-portal user-management.users.authorized-applications API
  slug: postman-workos-user-management-users-authorized-applications-api
- collection_type: postman
  name: WorkOS admin-portal user-management.users.feature-flags API
  slug: postman-workos-user-management-users-feature-flags-api
- collection_type: postman
  name: WorkOS admin-portal webhooks API
  slug: postman-workos-webhooks-api
- collection_type: postman
  name: WorkOS admin-portal widgets API
  slug: postman-workos-widgets-api
- collection_type: postman
  name: WorkOS admin-portal workos-connect API
  slug: postman-workos-workos-connect-api
- collection_type: open
  name: WorkOS admin-portal API
  slug: open-workos-admin-portal-api
- collection_type: open
  name: WorkOS admin-portal api_keys API
  slug: open-workos-api-keys-api
- collection_type: open
  name: WorkOS admin-portal application.client-secrets API
  slug: open-workos-application-client-secrets-api
- collection_type: open
  name: WorkOS admin-portal applications API
  slug: open-workos-applications-api
- collection_type: open
  name: WorkOS admin-portal audit-logs API
  slug: open-workos-audit-logs-api
- collection_type: open
  name: WorkOS admin-portal authorization API
  slug: open-workos-authorization-api
- collection_type: open
  name: WorkOS admin-portal connections API
  slug: open-workos-connections-api
- collection_type: open
  name: WorkOS admin-portal directories API
  slug: open-workos-directories-api
- collection_type: open
  name: WorkOS admin-portal directory-groups API
  slug: open-workos-directory-groups-api
- collection_type: open
  name: WorkOS admin-portal directory-users API
  slug: open-workos-directory-users-api
- collection_type: open
  name: WorkOS admin-portal events API
  slug: open-workos-events-api
- collection_type: open
  name: WorkOS admin-portal feature-flags API
  slug: open-workos-feature-flags-api
- collection_type: open
  name: WorkOS admin-portal feature-flags.targets API
  slug: open-workos-feature-flags-targets-api
- collection_type: open
  name: WorkOS admin-portal groups API
  slug: open-workos-groups-api
- collection_type: open
  name: WorkOS admin-portal multi-factor-auth API
  slug: open-workos-multi-factor-auth-api
- collection_type: open
  name: WorkOS admin-portal multi-factor-auth.challenges API
  slug: open-workos-multi-factor-auth-challenges-api
- collection_type: open
  name: WorkOS admin-portal organization-domains API
  slug: open-workos-organization-domains-api
- collection_type: open
  name: WorkOS admin-portal organizations.api_keys API
  slug: open-workos-organizations-api-keys-api
- collection_type: open
  name: WorkOS admin-portal organizations API
  slug: open-workos-organizations-api
- collection_type: open
  name: WorkOS admin-portal organizations.feature-flags API
  slug: open-workos-organizations-feature-flags-api
- collection_type: open
  name: WorkOS admin-portal permissions API
  slug: open-workos-permissions-api
- collection_type: open
  name: WorkOS admin-portal pipes API
  slug: open-workos-pipes-api
- collection_type: open
  name: WorkOS admin-portal radar API
  slug: open-workos-radar-api
- collection_type: open
  name: WorkOS admin-portal sso API
  slug: open-workos-sso-api
- collection_type: open
  name: WorkOS admin-portal user-management.authentication API
  slug: open-workos-user-management-authentication-api
- collection_type: open
  name: WorkOS admin-portal user-management.cors-origins API
  slug: open-workos-user-management-cors-origins-api
- collection_type: open
  name: WorkOS admin-portal user-management.data-providers API
  slug: open-workos-user-management-data-providers-api
- collection_type: open
  name: WorkOS admin-portal user-management.invitations API
  slug: open-workos-user-management-invitations-api
- collection_type: open
  name: WorkOS admin-portal user-management.jwt-template API
  slug: open-workos-user-management-jwt-template-api
- collection_type: open
  name: WorkOS admin-portal user-management.magic-auth API
  slug: open-workos-user-management-magic-auth-api
- collection_type: open
  name: WorkOS admin-portal user-management.multi-factor-authentication API
  slug: open-workos-user-management-multi-factor-authentication-api
- collection_type: open
  name: WorkOS admin-portal user-management.organization-membership API
  slug: open-workos-user-management-organization-membership-api
- collection_type: open
  name: WorkOS admin-portal user-management.organization-membership.groups API
  slug: open-workos-user-management-organization-membership-groups-api
- collection_type: open
  name: WorkOS admin-portal user-management.redirect-uris API
  slug: open-workos-user-management-redirect-uris-api
- collection_type: open
  name: WorkOS admin-portal user-management.session-tokens API
  slug: open-workos-user-management-session-tokens-api
- collection_type: open
  name: WorkOS admin-portal user-management.users API
  slug: open-workos-user-management-users-api
- collection_type: open
  name: WorkOS admin-portal user-management.users.authorized-applications API
  slug: open-workos-user-management-users-authorized-applications-api
- collection_type: open
  name: WorkOS admin-portal user-management.users.feature-flags API
  slug: open-workos-user-management-users-feature-flags-api
- collection_type: open
  name: WorkOS admin-portal webhooks API
  slug: open-workos-webhooks-api
- collection_type: open
  name: WorkOS admin-portal widgets API
  slug: open-workos-widgets-api
- collection_type: open
  name: WorkOS admin-portal workos-connect API
  slug: open-workos-workos-connect-api
- collection_type: open
  name: WorkOS
  slug: open-workos
common:
- group: other
  href: https://artifacts.apis.io/workos/vendor-facets/workos-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/workos-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/workos/capabilities/workos-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/workos-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/workos/openapi-spec/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/workos/openapi-spec/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/workos/openapi-spec/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workos/overview
- group: agent
  href: https://artifacts.apis.io/workos/agentic-access/workos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workos/security/workos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workos-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workos/security/workos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workos/security/workos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workos/authentication/workos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://workos.com
- group: docs
  title: ''
  type: Documentation
  url: https://workos.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://workos.com/docs/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workos
- group: company
  title: ''
  type: Blog
  url: https://workos.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://workos.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workos.com
- group: commercial
  title: ''
  type: Pricing
  url: https://workos.com/pricing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workos-inc
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/openapi/workos-openapi.yml
- group: other
  title: ''
  type: Capabilities
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/capabilities/shared/workos.yaml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/vocabulary/workos-vocabulary.yml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/json-ld/workos-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/rules/workos-rules.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/plans/workos-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/rate-limits/workos-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/workos/main/finops/workos-finops.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-node
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-python
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-ruby
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-php
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-dotnet
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-kotlin
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-rust
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-elixir
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/workos-php-laravel
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-nextjs
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-react
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-remix
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-react-router
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-sveltekit
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-tanstack-start
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-js
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-session
- group: build
  title: ''
  type: SDKs
  url: https://github.com/workos/authkit-xmcp
- group: build
  title: ''
  type: CLI
  url: https://github.com/workos/cli
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/cli-action
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/homebrew-tap
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/workos/pipes-mcp
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/mcp.shop
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/mcp-shop-cloudflare
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/vercel-mcp-example
- group: other
  title: ''
  type: Standards
  url: https://github.com/workos/auth.md
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/workos/skills
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/edge-agent
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/fga-row-level-access-control-postgres
- group: other
  title: ''
  type: StarterKit
  url: https://github.com/workos/next-b2b-starter-kit
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/migrate-clerk-users
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/migrate-auth0-users
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/workos-migrations
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/oagen
- group: build
  title: ''
  type: Tools
  url: https://github.com/workos/oagen-emitters
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/next-authkit-example
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/react-authkit-example
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/remix-authkit-example
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/electron-authkit-example
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/expo-authkit-example
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/python-authkit-example
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/ruby-authkit-example
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/workos-custom-ui-authkit-example
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/go-example-applications
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/php-example-applications
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/python-django-example-applications
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/dotnet-example-applications
- group: build
  title: ''
  type: Examples
  url: https://github.com/workos/widgets-examples
- group: other
  href: https://artifacts.apis.io/workos/compliance/workos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workos-compliance.yml
created: '2026-03-25'
description: WorkOS is the "Enterprise Ready" identity platform for B2B SaaS — providing AuthKit user management, enterprise SSO (SAML/OIDC), Directory Sync (SCIM 2.0), Multi-Factor Authentication, Audit Logs, Admin Portal, Fine-Grained Authorization (FGA, formerly Warrant), Radar bot/fraud protection, and an emerging suite of agent-oriented surfaces (Pipes, MCP Auth, auth.md).
examples:
- key_count: 6
  name: WorkOS Auditlogeventscontroller Create Example
  slug: workos-auditlogeventscontroller-create-example
- key_count: 6
  name: WorkOS Auditlogexportscontroller Export Example
  slug: workos-auditlogexportscontroller-export-example
- key_count: 6
  name: WorkOS Auditlogexportscontroller Exports Example
  slug: workos-auditlogexportscontroller-exports-example
- key_count: 6
  name: WorkOS Authenticationfactorscontroller Get Example
  slug: workos-authenticationfactorscontroller-get-example
- key_count: 6
  name: WorkOS Authorizationroleassignmentscontroller Assignrole Example
  slug: workos-authorizationroleassignmentscontroller-assignrole-example
- key_count: 6
  name: WorkOS Create Organization Example
  slug: workos-create-organization-example
- key_count: 6
  name: WorkOS Fga Check Example
  slug: workos-fga-check-example
- key_count: 6
  name: WorkOS Get User Example
  slug: workos-get-user-example
- key_count: 6
  name: WorkOS List Connections Example
  slug: workos-list-connections-example
- key_count: 6
  name: WorkOS List Directories Example
  slug: workos-list-directories-example
- key_count: 6
  name: WorkOS List Directory Groups Example
  slug: workos-list-directory-groups-example
- key_count: 6
  name: WorkOS List Directory Users Example
  slug: workos-list-directory-users-example
- key_count: 6
  name: WorkOS List Events Example
  slug: workos-list-events-example
- key_count: 6
  name: WorkOS List Feature Flags Example
  slug: workos-list-feature-flags-example
- key_count: 6
  name: WorkOS List Organization Memberships Example
  slug: workos-list-organization-memberships-example
- key_count: 6
  name: WorkOS List Organizations Example
  slug: workos-list-organizations-example
- key_count: 6
  name: WorkOS Organizationscontroller Create Example
  slug: workos-organizationscontroller-create-example
- key_count: 6
  name: WorkOS Organizationscontroller Updateorganization Example
  slug: workos-organizationscontroller-updateorganization-example
- key_count: 6
  name: WorkOS Redirecturiscontroller Create Example
  slug: workos-redirecturiscontroller-create-example
- key_count: 6
  name: WorkOS Send Magic Auth Example
  slug: workos-send-magic-auth-example
- key_count: 6
  name: WorkOS Validate Api Key Example
  slug: workos-validate-api-key-example
features:
- 'Tagline: "Your app, Enterprise Ready."'
- 'AuthKit: free up to 1M MAU, then $2,500/mo per additional 1M'
- 'Single Sign-On: tiered $50-$125 per active SAML/OIDC connection (1-200+ tiers)'
- 'Directory Sync (SCIM): tiered $50-$125 per connection mirroring SSO'
- 'Audit Logs: $125/mo per SIEM destination + $99/mo per 1M events retained'
- 'Radar: 1,000 checks free, then $100/mo per 50K checks'
- 'Custom Domain: $99/mo'
- 'Scale Support: $1,000/mo; Enterprise custom'
- 'REST base URL: https://api.workos.com (staging: api.workos-test.com)'
- 'Default rate limit: 600 req/min; auth 60 req/min; Directory Sync 10/sec'
- 50+ identity provider integrations (Okta, Entra, Google Workspace, JumpCloud, OneLogin, PingFederate, etc.)
- 'SCIM 2.0 directory providers: Azure SCIM, Okta SCIM, BambooHR, Workday, HiBob, Rippling, JumpCloud, OneLogin, PingFederate, S/FTP, generic SCIM 2.0'
- Bearer token auth (sk_test_*/sk_live_*); supports organization-scoped and user-scoped API keys
- Sealed sessions, magic auth, passkeys, social, password, enterprise SSO
- 'FGA (formerly Warrant): relationship-based authorization, custom roles, edge agent'
- Audit Logs stream to Splunk, Datadog, Elastic and other SIEMs
- MCP Auth + Resource Indicators (RFC 8707) for per-server scoping
- 'Pipes: human-approved, provider-scoped credentials for AI agents'
- 'auth.md open protocol: agents register for services via Markdown at a domain'
- Self-service Admin Portal (white-label) for IT admins
- SOC 2 Type 2, GDPR, HIPAA-eligible
finops:
- has_sources: true
  method: derived
  name: WorkOS Finops
  primary_unit: connection
  service_category: ''
  slug: workos-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workos.png
json_schemas:
- name: AddRolePermissionDto
  property_count: 1
  slug: workos-addrolepermissiondto
- name: ApiKey
  property_count: 9
  slug: workos-apikey
- name: ApiKeyValidationResponse
  property_count: 1
  slug: workos-apikeyvalidationresponse
- name: AssignRoleDto
  property_count: 1
  slug: workos-assignroledto
- name: WorkOS Audit Log Event
  property_count: 9
  slug: workos-audit-event
- name: AuditLogActionJson
  property_count: 5
  slug: workos-auditlogactionjson
- name: AuditLogConfiguration
  property_count: 4
  slug: workos-auditlogconfiguration
- name: AuditLogEventActorDto
  property_count: 4
  slug: workos-auditlogeventactordto
- name: AuditLogEventContextDto
  property_count: 2
  slug: workos-auditlogeventcontextdto
- name: AuditLogEventCreateResponse
  property_count: 1
  slug: workos-auditlogeventcreateresponse
- name: AuditLogEventDto
  property_count: 7
  slug: workos-auditlogeventdto
- name: AuditLogEventIngestionDto
  property_count: 2
  slug: workos-auditlogeventingestiondto
- name: AuditLogEventTargetDto
  property_count: 4
  slug: workos-auditlogeventtargetdto
- name: AuditLogExportCreationDto
  property_count: 8
  slug: workos-auditlogexportcreationdto
- name: AuditLogExportJson
  property_count: 6
  slug: workos-auditlogexportjson
- name: AuditLogSchemaActorDto
  property_count: 1
  slug: workos-auditlogschemaactordto
- name: AuditLogSchemaDto
  property_count: 3
  slug: workos-auditlogschemadto
- name: AuditLogSchemaJson
  property_count: 6
  slug: workos-auditlogschemajson
- name: AuditLogSchemaTargetDto
  property_count: 2
  slug: workos-auditlogschematargetdto
- name: AuditLogsRetentionJson
  property_count: 1
  slug: workos-auditlogsretentionjson
- name: AuthenticationChallenge
  property_count: 7
  slug: workos-authenticationchallenge
- name: AuthenticationChallengeVerifyResponse
  property_count: 2
  slug: workos-authenticationchallengeverifyresponse
- name: AuthenticationFactor
  property_count: 8
  slug: workos-authenticationfactor
- name: AuthenticationFactorEnrolled
  property_count: 8
  slug: workos-authenticationfactorenrolled
- name: AuthorizationCheck
  property_count: 1
  slug: workos-authorizationcheck
- name: AuthorizationPermission
  property_count: 9
  slug: workos-authorizationpermission
- name: AuthorizationPermissionList
  property_count: 3
  slug: workos-authorizationpermissionlist
- name: AuthorizationResource
  property_count: 10
  slug: workos-authorizationresource
- name: AuthorizationResourceList
  property_count: 3
  slug: workos-authorizationresourcelist
- name: AuthorizedConnectApplicationList
  property_count: 3
  slug: workos-authorizedconnectapplicationlist
- name: ChallengeAuthenticationFactorDto
  property_count: 1
  slug: workos-challengeauthenticationfactordto
- name: CheckAuthorizationDto
  property_count: 1
  slug: workos-checkauthorizationdto
- name: ConfirmEmailChangeDto
  property_count: 1
  slug: workos-confirmemailchangedto
- name: ConnectApplication
  property_count: 8
  slug: workos-connectapplication
- name: ConnectApplicationList
  property_count: 3
  slug: workos-connectapplicationlist
- name: ConnectedAccount
  property_count: 8
  slug: workos-connectedaccount
- name: WorkOS SSO Connection
  property_count: 10
  slug: workos-connection
- name: ConnectionList
  property_count: 3
  slug: workos-connectionlist
- name: CorsOriginResponse
  property_count: 5
  slug: workos-corsoriginresponse
- name: CreateApplicationSecretDto
  property_count: 0
  slug: workos-createapplicationsecretdto
- name: CreateAuthorizationPermissionDto
  property_count: 4
  slug: workos-createauthorizationpermissiondto
- name: CreateAuthorizationResourceDto
  property_count: 5
  slug: workos-createauthorizationresourcedto
- name: CreateCorsOriginDto
  property_count: 1
  slug: workos-createcorsorigindto
- name: CreateGroupDto
  property_count: 2
  slug: workos-creategroupdto
- name: CreateGroupMembershipDto
  property_count: 1
  slug: workos-creategroupmembershipdto
- name: CreateM2MApplicationDto
  property_count: 5
  slug: workos-createm2mapplicationdto
- name: CreateOAuthApplicationDto
  property_count: 8
  slug: workos-createoauthapplicationdto
- name: CreateOrganizationApiKeyDto
  property_count: 2
  slug: workos-createorganizationapikeydto
- name: CreateOrganizationDomainDto
  property_count: 2
  slug: workos-createorganizationdomaindto
- name: CreateOrganizationRoleDto
  property_count: 4
  slug: workos-createorganizationroledto
- name: CreatePasswordResetDto
  property_count: 2
  slug: workos-createpasswordresetdto
- name: CreatePasswordResetTokenDto
  property_count: 1
  slug: workos-createpasswordresettokendto
- name: CreateRedirectUriDto
  property_count: 1
  slug: workos-createredirecturidto
- name: CreateRoleDto
  property_count: 4
  slug: workos-createroledto
- name: CreateUserApiKeyDto
  property_count: 3
  slug: workos-createuserapikeydto
- name: CreateUserlandMagicCodeAndReturnDto
  property_count: 2
  slug: workos-createuserlandmagiccodeandreturndto
- name: CreateUserlandUserDto
  property_count: 6
  slug: workos-createuserlanduserdto
- name: CreateUserlandUserInviteOptionsDto
  property_count: 6
  slug: workos-createuserlanduserinviteoptionsdto
- name: CreateUserlandUserOrganizationMembershipDto
  property_count: 2
  slug: workos-createuserlanduserorganizationmembershipdto
- name: CreateWebhookEndpointDto
  property_count: 2
  slug: workos-createwebhookendpointdto
- name: DataIntegrationAccessTokenResponse
  property_count: 0
  slug: workos-dataintegrationaccesstokenresponse
- name: DataIntegrationAuthorizeUrlResponse
  property_count: 1
  slug: workos-dataintegrationauthorizeurlresponse
- name: DataIntegrationsListResponse
  property_count: 2
  slug: workos-dataintegrationslistresponse
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: workos-deviceauthorizationresponse
- name: WorkOS Directory
  property_count: 9
  slug: workos-directory
- name: DirectoryGroup
  property_count: 9
  slug: workos-directorygroup
- name: DirectoryGroupList
  property_count: 3
  slug: workos-directorygrouplist
- name: DirectoryList
  property_count: 3
  slug: workos-directorylist
- name: DirectoryUser
  property_count: 19
  slug: workos-directoryuser
- name: DirectoryUserList
  property_count: 3
  slug: workos-directoryuserlist
- name: DirectoryUserWithGroups
  property_count: 20
  slug: workos-directoryuserwithgroups
- name: DomainVerificationIntentOptions
  property_count: 1
  slug: workos-domainverificationintentoptions
- name: EmailChange
  property_count: 5
  slug: workos-emailchange
- name: EmailVerification
  property_count: 8
  slug: workos-emailverification
- name: EnrollUserlandUserAuthenticationFactorDto
  property_count: 4
  slug: workos-enrolluserlanduserauthenticationfactordto
- name: EventContextActorDto
  property_count: 3
  slug: workos-eventcontextactordto
- name: EventContextDto
  property_count: 6
  slug: workos-eventcontextdto
- name: EventList
  property_count: 3
  slug: workos-eventlist
- name: EventSchema
  property_count: 6
  slug: workos-eventschema
- name: ExternalAuthCompleteResponse
  property_count: 1
  slug: workos-externalauthcompleteresponse
- name: WorkOS FGA Authorization Check
  property_count: 3
  slug: workos-fga-check
- name: Flag
  property_count: 11
  slug: workos-flag
- name: FlagList
  property_count: 3
  slug: workos-flaglist
- name: GenerateLinkDto
  property_count: 6
  slug: workos-generatelinkdto
- name: Group
  property_count: 7
  slug: workos-group
- name: GroupList
  property_count: 3
  slug: workos-grouplist
- name: IntentOptions
  property_count: 2
  slug: workos-intentoptions
- name: JwksResponse
  property_count: 1
  slug: workos-jwksresponse
- name: JwtTemplate
  property_count: 4
  slug: workos-jwttemplate
- name: MagicAuth
  property_count: 8
  slug: workos-magicauth
- name: NewConnectApplicationSecret
  property_count: 7
  slug: workos-newconnectapplicationsecret
- name: WorkOS Organization
  property_count: 8
  slug: workos-organization
- name: OrganizationApiKey
  property_count: 9
  slug: workos-organizationapikey
- name: OrganizationApiKeyList
  property_count: 3
  slug: workos-organizationapikeylist
- name: OrganizationApiKeyWithValue
  property_count: 10
  slug: workos-organizationapikeywithvalue
- name: OrganizationDomainDataDto
  property_count: 2
  slug: workos-organizationdomaindatadto
- name: OrganizationDomainStandAlone
  property_count: 10
  slug: workos-organizationdomainstandalone
- name: OrganizationDto
  property_count: 6
  slug: workos-organizationdto
- name: OrganizationList
  property_count: 3
  slug: workos-organizationlist
- name: PaginationOrder
  property_count: 0
  slug: workos-paginationorder
- name: PasswordReset
  property_count: 8
  slug: workos-passwordreset
- name: PortalLinkResponse
  property_count: 1
  slug: workos-portallinkresponse
- name: Profile
  property_count: 15
  slug: workos-profile
- name: RadarListEntryAlreadyPresentResponse
  property_count: 1
  slug: workos-radarlistentryalreadypresentresponse
- name: RadarStandaloneResponse
  property_count: 5
  slug: workos-radarstandaloneresponse
- name: RedirectUri
  property_count: 6
  slug: workos-redirecturi
- name: RedirectUriDto
  property_count: 2
  slug: workos-redirecturidto
- name: RemoveRoleDto
  property_count: 1
  slug: workos-removeroledto
- name: ResendUserlandUserInviteOptionsDto
  property_count: 1
  slug: workos-resenduserlanduserinviteoptionsdto
- name: ResetPasswordResponse
  property_count: 1
  slug: workos-resetpasswordresponse
- name: Role
  property_count: 10
  slug: workos-role
- name: RoleList
  property_count: 2
  slug: workos-rolelist
- name: SendEmailChangeDto
  property_count: 1
  slug: workos-sendemailchangedto
- name: SendVerificationEmailResponse
  property_count: 1
  slug: workos-sendverificationemailresponse
- name: SetRolePermissionsDto
  property_count: 1
  slug: workos-setrolepermissionsdto
- name: SlimRole
  property_count: 1
  slug: workos-slimrole
- name: SsoAuthorizeUrlResponse
  property_count: 1
  slug: workos-ssoauthorizeurlresponse
- name: SsoIntentOptions
  property_count: 2
  slug: workos-ssointentoptions
- name: SsoLogoutAuthorizeResponse
  property_count: 2
  slug: workos-ssologoutauthorizeresponse
- name: SsoTokenResponse
  property_count: 5
  slug: workos-ssotokenresponse
- name: TokenQueryDto
  property_count: 4
  slug: workos-tokenquerydto
- name: UpdateAuditLogsRetentionDto
  property_count: 1
  slug: workos-updateauditlogsretentiondto
- name: UpdateAuthorizationPermissionDto
  property_count: 2
  slug: workos-updateauthorizationpermissiondto
- name: UpdateAuthorizationResourceDto
  property_count: 2
  slug: workos-updateauthorizationresourcedto
- name: UpdateGroupDto
  property_count: 2
  slug: workos-updategroupdto
- name: UpdateJwtTemplateDto
  property_count: 1
  slug: workos-updatejwttemplatedto
- name: UpdateOAuthApplicationDto
  property_count: 4
  slug: workos-updateoauthapplicationdto
- name: UpdateOrganizationDto
  property_count: 7
  slug: workos-updateorganizationdto
- name: UpdateOrganizationRoleDto
  property_count: 2
  slug: workos-updateorganizationroledto
- name: UpdateRoleDto
  property_count: 2
  slug: workos-updateroledto
- name: UpdateUserlandUserDto
  property_count: 7
  slug: workos-updateuserlanduserdto
- name: UpdateUserlandUserOrganizationMembershipDto
  property_count: 0
  slug: workos-updateuserlanduserorganizationmembershipdto
- name: UpdateWebhookEndpointDto
  property_count: 3
  slug: workos-updatewebhookendpointdto
- name: WorkOS User
  property_count: 12
  slug: workos-user
- name: UserApiKey
  property_count: 9
  slug: workos-userapikey
- name: UserApiKeyList
  property_count: 3
  slug: workos-userapikeylist
- name: UserApiKeyWithValue
  property_count: 10
  slug: workos-userapikeywithvalue
- name: UserConsentOption
  property_count: 4
  slug: workos-userconsentoption
- name: UserlandAuthenticateResponse
  property_count: 8
  slug: workos-userlandauthenticateresponse
- name: UserlandRevokeSessionDto
  property_count: 2
  slug: workos-userlandrevokesessiondto
- name: UserlandUser
  property_count: 13
  slug: workos-userlanduser
- name: UserlandUserAuthenticationFactorEnrollResponse
  property_count: 2
  slug: workos-userlanduserauthenticationfactorenrollresponse
- name: UserlandUserAuthenticationFactorList
  property_count: 3
  slug: workos-userlanduserauthenticationfactorlist
- name: UserlandUserInvite
  property_count: 15
  slug: workos-userlanduserinvite
- name: UserlandUserList
  property_count: 3
  slug: workos-userlanduserlist
- name: UserlandUserOrganizationMembership
  property_count: 12
  slug: workos-userlanduserorganizationmembership
- name: UserlandUserOrganizationMembershipBaseList
  property_count: 3
  slug: workos-userlanduserorganizationmembershipbaselist
- name: UserlandUserOrganizationMembershipBaseWithUser
  property_count: 11
  slug: workos-userlanduserorganizationmembershipbasewithuser
- name: UserlandUserOrganizationMembershipBaseWithUserList
  property_count: 3
  slug: workos-userlanduserorganizationmembershipbasewithuserlist
- name: UserManagementLoginRequest
  property_count: 3
  slug: workos-usermanagementloginrequest
- name: UserObject
  property_count: 5
  slug: workos-userobject
- name: UserRoleAssignment
  property_count: 7
  slug: workos-userroleassignment
- name: UserRoleAssignmentList
  property_count: 3
  slug: workos-userroleassignmentlist
- name: ValidateApiKeyDto
  property_count: 1
  slug: workos-validateapikeydto
- name: VaultByokKeyProvider
  property_count: 0
  slug: workos-vaultbyokkeyprovider
- name: VerifyEmailAddressDto
  property_count: 1
  slug: workos-verifyemailaddressdto
- name: VerifyEmailResponse
  property_count: 1
  slug: workos-verifyemailresponse
- name: WaitlistUser
  property_count: 7
  slug: workos-waitlistuser
- name: WebhookEndpointJson
  property_count: 8
  slug: workos-webhookendpointjson
- name: WebhookEndpointList
  property_count: 3
  slug: workos-webhookendpointlist
- name: WidgetSessionTokenDto
  property_count: 3
  slug: workos-widgetsessiontokendto
- name: WidgetSessionTokenResponse
  property_count: 1
  slug: workos-widgetsessiontokenresponse
json_structures:
- name: WorkOS Audit Event Structure
  property_count: 0
  slug: workos-audit-event-structure
- name: WorkOS Organization Structure
  property_count: 0
  slug: workos-organization-structure
- name: WorkOS Structure
  property_count: 0
  slug: workos-structure
- name: WorkOS User Structure
  property_count: 0
  slug: workos-user-structure
jsonld:
- class_count: 18
  name: Workos Context
  property_count: 5
  slug: workos-context
layout: provider
mcp_servers:
- description: ''
  name: Pipes MCP Server
  slug: pipes-mcp-server
- description: Remote MCP server at mcp.workos.com over HTTP.
  name: WorkOS MCP Server
  slug: workos
modified: '2026-09-16'
name: WorkOS
nav: Providers
network: true
overview: 'WorkOS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Admin Portal API, API Keys API, Application.client Secrets API, and 38 more. Tagged areas include Authentication, Identity Provider, SSO, SAML, and OpenID Connect.


  The WorkOS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WorkOS''s developer surface includes authentication, documentation, API reference, engineering blog, changelog, pricing, CLI, and 72 more developer resources.'
plans:
- name: WorkOS Plans Pricing
  plan_count: 8
  slug: workos-plans-pricing
- name: WorkOS Price Estimates
  plan_count: 0
  slug: workos-price-estimates
random_paper: 1
rate_limits:
- limit_count: 15
  name: WorkOS Rate Limits
  slug: workos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WorkOS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: workos-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: WorkOS API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 6
  slug: workos-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    - against: base
      contribution: -3.54
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.89
  coverage:
    artifact_dirs: 32
    catalog_earned: 81.0
    catalog_earned_first_party: 24.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 27.3
    contract_quality: 70.5
    developer_ergonomics: 62.4
    discoverability: 75.0
    operational_transparency: 71.4
  open_source:
    applies: true
    score: 25.0
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/workos/workos-2026-06-20T201614.png
security:
- kind: authentication
  name: WorkOS Authentication
  slug: workos-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WorkOS Domain Security
  slug: workos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WorkOS Vulnerability Disclosure
  slug: workos-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: WorkOS Trust Center
  slug: workos-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: workos-widgets
  slug: workos-widgets
- name: workos
  slug: workos
slug: workos
tags:
- Authentication
- Identity Provider
- SSO
- SAML
- OpenID Connect
- SCIM
- Directory Sync
- Authorization
- FGA
- Audit Logs
- MFA
- B2B SaaS
- Agents
- MCP
- Identity Federation
website: https://workos.com
---
