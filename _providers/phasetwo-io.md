---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 91
  human_in_the_loop: 4
  name: Phase Two Agentic Access
  operation_count: 166
  slug: phasetwo-io-agentic-access
  summary_line: 166 operations · 91 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'Remote MCP server (streamable HTTP) that lets coding agents configure Keycloak on a Phase Two cluster: authentication flows, identity providers, clients, users, realm settings, organizations, events a'
  name: Phase Two MCP Server
  slug: phase-two-mcp-server
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Attributes API from Phase Two, for attributes.
  name: Phase Two Attributes API
  slug: phasetwo-io-attributes-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: Subscriptions, payment methods, billing contacts, and Stripe billing portal sessions.
  name: Phase Two Billing API
  slug: phasetwo-io-billing-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: Dedicated Keycloak cluster lifecycle and configuration.
  name: Phase Two Clusters API
  slug: phasetwo-io-clusters-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: Custom hostnames for a dedicated cluster.
  name: Phase Two Customer Domains API
  slug: phasetwo-io-customer-domains-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: Deployments (realms) running on a dedicated cluster.
  name: Phase Two Deployments API
  slug: phasetwo-io-deployments-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: Custom environment variables for a dedicated cluster.
  name: Phase Two Environment Variables API
  slug: phasetwo-io-environment-variables-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Events API from Phase Two, for events.
  name: Phase Two Events API
  slug: phasetwo-io-events-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: Custom Keycloak extensions (providers, themes) for a dedicated cluster.
  name: Phase Two Extensions API
  slug: phasetwo-io-extensions-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Identity Providers API from Phase Two, for identity providers.
  name: Phase Two Identity Providers API
  slug: phasetwo-io-identity-providers-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: IP allow/deny rules for a dedicated cluster.
  name: Phase Two Ip Rules API
  slug: phasetwo-io-ip-rules-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: Log access for a dedicated cluster.
  name: Phase Two Logs API
  slug: phasetwo-io-logs-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Organization API from Phase Two, for organization.
  name: Phase Two Organization API
  slug: phasetwo-io-organization-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Organization Domains API from Phase Two, for organization domains.
  name: Phase Two Organization Domains API
  slug: phasetwo-io-organization-domains-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Organization Invitation API from Phase Two, for organization invitation.
  name: Phase Two Organization Invitation API
  slug: phasetwo-io-organization-invitation-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Organization Memberships API from Phase Two, for organization memberships.
  name: Phase Two Organization Memberships API
  slug: phasetwo-io-organization-memberships-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Organization Roles API from Phase Two, for organization roles.
  name: Phase Two Organization Roles API
  slug: phasetwo-io-organization-roles-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Organization SCIM API from Phase Two, for organization scim.
  name: Phase Two Organization SCIM API
  slug: phasetwo-io-organization-scim-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Organizations API from Phase Two, for organizations.
  name: Phase Two Organizations API
  slug: phasetwo-io-organizations-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: Organizations and their API secrets.
  name: Phase Two Orgs API
  slug: phasetwo-io-orgs-api
- baseURL: https://app.phasetwo.io/auth/realms
  baseurl_source: declared
  description: The Users API from Phase Two, for users.
  name: Phase Two Users API
  slug: phasetwo-io-users-api
artifact_total: 48
common:
- group: agent
  href: https://artifacts.apis.io/phasetwo-io/mcp/phasetwo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phasetwo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/phasetwo-io/agentic-access/phasetwo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phasetwo-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/phasetwo-io/rate-limits/phasetwo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phasetwo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/phasetwo-io/plans/phasetwo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phasetwo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phasetwo-io/rules/phasetwo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/phasetwo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/phasetwo-io/json-ld/phasetwo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phasetwo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/phasetwo-io/vocabulary/phasetwo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phasetwo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phasetwo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phasetwo-io/data-model/phasetwo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phasetwo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/phasetwo-io/conventions/phasetwo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phasetwo-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.phasetwo.io/
- group: auth
  href: https://artifacts.apis.io/phasetwo-io/security/phasetwo-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phasetwo-io-trust-center.yml
- group: design
  href: https://artifacts.apis.io/phasetwo-io/lifecycle/phasetwo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/phasetwo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phasetwo-io/errors/phasetwo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phasetwo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phasetwo-io/conformance/phasetwo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phasetwo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phasetwo-io/llms/phasetwo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phasetwo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/phasetwo-io/well-known/phasetwo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phasetwo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/phasetwo-io/hosts/phasetwo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phasetwo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/phasetwo-io/integrations/phasetwo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/phasetwo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/phasetwo-io/vendors/phasetwo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phasetwo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/phasetwo-io/packages/phasetwo-io-packages.yml
  title: ''
  type: Packages
  url: packages/phasetwo-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/phasetwo-io/scopes/phasetwo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/phasetwo-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/phasetwo-io/authentication/phasetwo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phasetwo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/phasetwo-io/security/phasetwo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phasetwo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phasetwo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://phasetwo.io/docs/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://phasetwo.io/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://phasetwo.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/p2-inc
- group: commercial
  title: ''
  type: Pricing
  url: https://phasetwo.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://dash.phasetwo.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phasetwo.io/company/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phasetwo.io/company/terms/
- group: operate
  title: ''
  type: Support
  url: https://phasetwo.io/support/
- group: docs
  title: ''
  type: APIReference
  url: https://phasetwo.io/api/phase-two-admin-rest-api/
- group: build
  title: ''
  type: SDKs
  url: https://phasetwo.io/docs/api/sdks/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://phasetwo.io/llms.txt
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.phasetwo.io/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://phasetwo.io/hosting/eu-data-residency/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://phasetwo.io/company/data-processing/
- group: other
  title: ''
  type: TransparencyReport
  url: https://phasetwo.io/company/government-requests/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://phasetwo.io/company/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://phasetwo.io/company/data-processing/
- group: operate
  title: ''
  type: SLA
  url: https://phasetwo.io/company/sla/
created: '2026-12-25'
description: 'Phase Two is a managed Keycloak hosting and enterprise Keycloak support company that also builds a suite of open-source Keycloak extensions (organizations and multi-tenancy, magic links, events and webhooks, SCIM provisioning, admin portal, themes and user migration). It publishes two OpenAPI-described APIs: the Phase Two Admin REST API, which extends the Keycloak Admin REST API on each customer cluster, and the Cluster Management API, a control plane for creating clusters, realms, custom domains, extensions, IP rules and billing. It also runs a remote MCP server at mcp.phasetwo.io, open-source Keycloak Agent Skills, SDKs for JavaScript, Python and Java, and a Terraform provider.'
image: https://phasetwo.io/img/og_image.jpg
json_schemas:
- name: AccessTokenResponse
  property_count: 9
  slug: phasetwo-io-access-token-response
- name: Cluster
  property_count: 11
  slug: phasetwo-io-cluster
- name: DedicatedClusterRequest
  property_count: 8
  slug: phasetwo-io-dedicated-cluster-request
- name: Deployment
  property_count: 11
  slug: phasetwo-io-deployment
- name: EventRepresentation
  property_count: 14
  slug: phasetwo-io-event-representation
- name: ExtensionVersion
  property_count: 17
  slug: phasetwo-io-extension-version
- name: IdentityProviderRepresentation
  property_count: 12
  slug: phasetwo-io-identity-provider-representation
- name: MagicLinkRequest
  property_count: 17
  slug: phasetwo-io-magic-link-request
- name: OrganizationConfigRepresentation
  property_count: 8
  slug: phasetwo-io-organization-config-representation
- name: OrganizationScimRepresentation
  property_count: 4
  slug: phasetwo-io-organization-scim-representation
- name: PaymentMethod
  property_count: 9
  slug: phasetwo-io-payment-method
- name: Subscription
  property_count: 10
  slug: phasetwo-io-subscription
jsonld:
- class_count: 95
  name: Phasetwo Io Context
  property_count: 229
  slug: phasetwo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.phasetwo.io over streamable HTTP requiring OAuth.
  name: Phase Two MCP Server
  slug: io-github-p2-inc-keycloak
modified: '2026-12-25'
name: Phase Two
nav: Providers
network: true
overview: 'Phase Two publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Attributes API, Billing API, Clusters API, and 18 more. Tagged areas include Company, Identity, Keycloak, Authentication, and SSO.


  The Phase Two catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Phase Two''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, API reference, and 37 more developer resources.'
plans:
- name: Phase Two Plans Pricing
  plan_count: 4
  slug: phasetwo-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Phase Two Rate Limits
  slug: phasetwo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Phase Two API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 8
  slug: phasetwo-io-rules
scopes:
- name: Phase Two Scopes
  scope_count: 2
  slug: phasetwo-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.28
      facet: regulatory
      mean: 15.1
      score: 57.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.04
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 57.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Phase Two Authentication
  slug: phasetwo-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Phase Two Domain Security
  slug: phasetwo-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Phase Two Trust Center
  slug: phasetwo-io-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, GDPR
skill_count: 5
skills:
- name: attach-custom-domain
  slug: phasetwo-io-attach-custom-domain
  url: https://artifacts.apis.io/phasetwo-io/skills/phasetwo-io-attach-custom-domain.md
- name: keycloak
  slug: phasetwo-io-keycloak
  url: https://artifacts.apis.io/phasetwo-io/skills/phasetwo-io-keycloak.md
- name: onboard-organization
  slug: phasetwo-io-onboard-organization
  url: https://artifacts.apis.io/phasetwo-io/skills/phasetwo-io-onboard-organization.md
- name: provision-cluster
  slug: phasetwo-io-provision-cluster
  url: https://artifacts.apis.io/phasetwo-io/skills/phasetwo-io-provision-cluster.md
- name: securing-apps
  slug: phasetwo-io-securing-apps
  url: https://artifacts.apis.io/phasetwo-io/skills/phasetwo-io-securing-apps.md
slug: phasetwo-io
tags:
- Company
- Identity
- Keycloak
- Authentication
- SSO
- Multi-Tenancy
- Open Source
- MCP
- SCIM
- OAuth
website: https://phasetwo.io/
---
