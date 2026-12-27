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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 2
  name: 9in Agentic Access
  operation_count: 12
  slug: 9in-io-agentic-access
  summary_line: 12 operations · 8 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Every tenant is an OpenID Connect issuer exposing discovery, authorize, token, userinfo, revoke, introspect, logout, device authorization and dynamic client registration endpoints, with metadata at <i
  name: 9in OAuth and OpenID Connect Endpoints
  slug: 9in-oauth-oidc-endpoints
- description: Remote MCP server (Streamable HTTP, OAuth sign-in) that lets an AI assistant list a person's 9in tenants, read tenant settings, create a tenant for a local project and propose changes the person confi
  name: 9in MCP Server
  slug: 9in-mcp-server
- baseURL: https://{tenant}.9in.app/api/v1
  baseurl_source: declared
  description: The Sessions API from 9in, for sessions.
  name: 9in Sessions API
  slug: 9in-io-sessions-api
- baseURL: https://{tenant}.9in.app/api/v1
  baseurl_source: declared
  description: The Users API from 9in, for users.
  name: 9in Users API
  slug: 9in-io-users-api
artifact_total: 23
asyncapis:
- description: ''
  name: 9In Io Webhooks
  slug: 9in-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/9in-io/overlays/9in-io-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/9in-io-management-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/9in-io/agentic-access/9in-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/9in-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/9in-io/rate-limits/9in-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/9in-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/9in-io/plans/9in-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/9in-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/9in-io/rules/9in-io-rules.yml
  title: ''
  type: Spectral
  url: rules/9in-io-rules.yml
- group: design
  href: https://artifacts.apis.io/9in-io/json-ld/9in-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/9in-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/9in-io/vocabulary/9in-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/9in-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/9in-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/9in-io/asyncapi/9in-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/9in-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/9in-io/data-model/9in-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/9in-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/9in-io/cli/9in-io-cli.yml
  title: ''
  type: CLI
  url: cli/9in-io-cli.yml
- group: design
  href: https://artifacts.apis.io/9in-io/conventions/9in-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/9in-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/9in-io/sandbox/9in-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/9in-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/9in-io/lifecycle/9in-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/9in-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/9in-io/errors/9in-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/9in-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/9in-io/errors/9in-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/9in-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/9in-io/conformance/9in-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/9in-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/9in-io/llms/9in-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/9in-io-llms.txt
- group: build
  href: https://artifacts.apis.io/9in-io/mcp/9in-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/9in-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/9in-io/mcp/9in-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/9in-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/9in-io/well-known/9in-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/9in-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/9in-io/hosts/9in-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/9in-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/9in-io/integrations/9in-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/9in-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/9in-io/vendors/9in-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/9in-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/9in-io/packages/9in-io-packages.yml
  title: ''
  type: SDKs
  url: packages/9in-io-packages.yml
- group: build
  href: https://artifacts.apis.io/9in-io/packages/9in-io-packages.yml
  title: ''
  type: Packages
  url: packages/9in-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/9in-io/authentication/9in-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/9in-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/9in-io/scopes/9in-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/9in-io-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://9in.io/
- group: docs
  title: ''
  type: Documentation
  url: https://9in.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://9in.io/docs/reference/management-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://9in.io/docs/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/9in-io
- group: commercial
  title: ''
  type: Pricing
  url: https://9in.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.9in.io/login
- group: start
  title: ''
  type: Login
  url: https://app.9in.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://9in.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://9in.io/privacy
- group: auth
  href: https://artifacts.apis.io/9in-io/security/9in-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/9in-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://9in.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://9in.io/docs/concepts/
- group: other
  title: ''
  type: Subprocessors
  url: https://9in.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://9in.io/privacy
created: '2026-12-24'
description: '9in (formerly SSOfy) is a hosted login service and OpenID Connect provider (OAuth 2.1): apps redirect users to hosted sign-in pages on the tenant''s own domain and get standard tokens back, with passwords, passwordless codes, passkeys, two-factor, social and enterprise SSO, webhooks, a bring-your-own-user-database adapter protocol and a Management API for users and sessions. It also acts as an OAuth authorization server for MCP servers and AI agents (dynamic client registration, Client ID Metadata Documents, resource-bound tokens), and runs its own remote MCP server and CLI so coding assistants can create and configure tenants.'
image: https://9in.io/app-icon.png
json_schemas:
- name: ImportResult
  property_count: 7
  slug: 9in-io-import-result
- name: ImportUser
  property_count: 20
  slug: 9in-io-import-user
- name: Passkey
  property_count: 6
  slug: 9in-io-passkey
- name: Session
  property_count: 9
  slug: 9in-io-session
- name: UserInput
  property_count: 16
  slug: 9in-io-user-input
- name: User
  property_count: 24
  slug: 9in-io-user
jsonld:
- class_count: 8
  name: 9In Io Context
  property_count: 48
  slug: 9in-io-context
layout: provider
mcp_servers:
- description: Remote MCP server that lets an AI assistant work in a 9in account -- list tenants and their settings, create a tenant for a local project and propose changes the person confirms in the console. Listed
  name: 9in MCP Server
  slug: 9in-mcp-server
modified: '2026-12-24'
name: 9in
nav: Providers
network: true
overview: '9in publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Sessions API, Users API, and 2 more. Tagged areas include Authentication, Identity, OAuth, OpenID Connect, and SSO.


  The 9in catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  9in''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 36 more developer resources.'
plans:
- name: 9in Plans Pricing
  plan_count: 4
  slug: 9in-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: 9in Rate Limits
  slug: 9in-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: 9in API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: 9in-io-rules
scopes:
- name: 9in Scopes
  scope_count: 6
  slug: 9in-io-scopes
  summary_line: 6 scopes · clientCredentials
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.35
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: 9in Authentication
  slug: 9in-io-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: 9in Domain Security
  slug: 9in-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: add-sign-in
  slug: 9in-io-add-sign-in
  url: https://artifacts.apis.io/9in-io/skills/9in-io-add-sign-in.md
- name: manage-tenant-users
  slug: 9in-io-manage-tenant-users
  url: https://artifacts.apis.io/9in-io/skills/9in-io-manage-tenant-users.md
- name: protect-mcp-server
  slug: 9in-io-protect-mcp-server
  url: https://artifacts.apis.io/9in-io/skills/9in-io-protect-mcp-server.md
slug: 9in-io
tags:
- Authentication
- Identity
- OAuth
- OpenID Connect
- SSO
- Passkeys
- MCP
- Developer Tools
- User Management
- Company
website: https://9in.io/
---
