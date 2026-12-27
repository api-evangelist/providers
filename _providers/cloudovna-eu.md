---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 6
  name: Cloudovňa Agentic Access
  operation_count: 114
  slug: cloudovna-eu-agentic-access
  summary_line: 114 operations · 67 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  conformant_ops: 1
  description: The Catalog API from Cloudovňa — 1 operation(s) for catalog.
  name: Cloudovňa Catalog API
  slug: cloudovna-eu-catalog-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Cloudovňa — 1 operation(s) for health.
  name: Cloudovňa Health API
  slug: cloudovna-eu-health-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Hooks API from Cloudovňa — 1 operation(s) for hooks.
  name: Cloudovňa Hooks API
  slug: cloudovna-eu-hooks-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Images API from Cloudovňa — 3 operation(s) for images.
  name: Cloudovňa Images API
  slug: cloudovna-eu-images-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Integrations API from Cloudovňa — 11 operation(s) for integrations.
  name: Cloudovňa Integrations API
  slug: cloudovna-eu-integrations-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Invitations API from Cloudovňa — 2 operation(s) for invitations.
  name: Cloudovňa Invitations API
  slug: cloudovna-eu-invitations-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Invoices API from Cloudovňa — 2 operation(s) for invoices.
  name: Cloudovňa Invoices API
  slug: cloudovna-eu-invoices-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Mcp API from Cloudovňa — 1 operation(s) for mcp.
  name: Cloudovňa MCP API
  slug: cloudovna-eu-mcp-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Oauth API from Cloudovňa — 8 operation(s) for oauth.
  name: Cloudovňa OAuth API
  slug: cloudovna-eu-oauth-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Organizations API from Cloudovňa — 7 operation(s) for organizations.
  name: Cloudovňa Organizations API
  slug: cloudovna-eu-organizations-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Payments API from Cloudovňa — 3 operation(s) for payments.
  name: Cloudovňa Payments API
  slug: cloudovna-eu-payments-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Pool API from Cloudovňa — 2 operation(s) for pool.
  name: Cloudovňa Pool API
  slug: cloudovna-eu-pool-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Public API from Cloudovňa — 4 operation(s) for public.
  name: Cloudovňa Public API
  slug: cloudovna-eu-public-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Services API from Cloudovňa — 38 operation(s) for services.
  name: Cloudovňa Services API
  slug: cloudovna-eu-services-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  description: The Stacks API from Cloudovňa — 6 operation(s) for stacks.
  name: Cloudovňa Stacks API
  slug: cloudovna-eu-stacks-api
- baseURL: https://admin.cloudovna.eu
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Cloudovňa — 5 operation(s) for .well known.
  name: Cloudovňa .well Known API
  slug: cloudovna-eu-well-known-api
artifact_total: 55
common:
- group: other
  href: https://artifacts.apis.io/cloudovna-eu/capabilities/cloudovna-eu-capability-edges.yml
  title: Cloudovňa Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudovna-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudovna-eu/agentic-access/cloudovna-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudovna-eu-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cloudovna-eu/plans/cloudovna-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudovna-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudovna-eu/rules/cloudovna-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudovna-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudovna-eu/json-ld/cloudovna-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudovna-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudovna-eu/vocabulary/cloudovna-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudovna-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudovna-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudovna-eu/data-model/cloudovna-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudovna-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudovna-eu/conventions/cloudovna-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudovna-eu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudovna-eu/authentication/cloudovna-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudovna-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudovna-eu/scopes/cloudovna-eu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudovna-eu-scopes.yml
- group: operate
  href: https://artifacts.apis.io/cloudovna-eu/lifecycle/cloudovna-eu-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cloudovna-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudovna-eu/lifecycle/cloudovna-eu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudovna-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudovna-eu/errors/cloudovna-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudovna-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudovna-eu/conformance/cloudovna-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudovna-eu-conformance.yml
- group: other
  href: https://artifacts.apis.io/cloudovna-eu/overlays/cloudovna-eu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudovna-eu-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cloudovna-eu/llms/cloudovna-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudovna-eu-llms.txt
- group: build
  href: https://artifacts.apis.io/cloudovna-eu/mcp/cloudovna-eu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudovna-eu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudovna-eu/mcp/cloudovna-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudovna-eu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudovna-eu/well-known/cloudovna-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudovna-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudovna-eu/hosts/cloudovna-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudovna-eu-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudovna-eu/integrations/cloudovna-eu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudovna-eu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudovna-eu/vendors/cloudovna-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudovna-eu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloudovna-eu/security/cloudovna-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudovna-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudovna.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudovna.eu/docs
- group: docs
  title: ''
  type: APIReference
  url: https://admin.cloudovna.eu/api/reference
- group: company
  title: ''
  type: Blog
  url: https://cloudovna.eu/blog
- group: start
  title: ''
  type: SignUp
  url: https://admin.cloudovna.eu/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudovna.eu/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudovna.eu/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/Cloudovna
- group: commercial
  href: https://artifacts.apis.io/cloudovna-eu/terms/cloudovna-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudovna-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudovna-eu/privacy/cloudovna-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudovna-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudovna-eu/eligibility/cloudovna-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudovna-eu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudovna-eu/ai-preferences/cloudovna-eu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudovna-eu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudovna-eu/data-license/cloudovna-eu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudovna-eu-data-license.yml
created: '2026-11-04'
description: Cloudovňa (cloudovna.eu) is an EU-based Docker and database hosting service operated from Košice, Slovakia (trade name of Martin Vlček, company ID 54 031 371). It runs any image from Docker Hub or GitHub Container Registry with managed PostgreSQL 18 or SQL Server 2025 Express databases on servers in the EU, on a free cloudovna.app address or a custom domain with automatic HTTPS, Cloudflare DNS integration and health checks. Services can be ordered and managed from the dashboard, a REST API, GitHub Actions, or AI agents (Claude Code, Cursor, VS Code) via its MCP server. Container plus database starts at 5.40 EUR a month, with a 7-day free trial.
image: https://cloudovna.eu/og.png
json_schemas:
- name: AuthorizationPromptResponse
  property_count: 5
  slug: cloudovna-eu-authorization-prompt-response
- name: CatalogResponse
  property_count: 5
  slug: cloudovna-eu-catalog-response
- name: ChangeMemberRequest
  property_count: 1
  slug: cloudovna-eu-change-member-request
- name: CloudflareAccountsResponse
  property_count: 2
  slug: cloudovna-eu-cloudflare-accounts-response
- name: CloudflareZoneDto
  property_count: 2
  slug: cloudovna-eu-cloudflare-zone-dto
- name: ConnectedAppDto
  property_count: 7
  slug: cloudovna-eu-connected-app-dto
- name: CreateContainerRequest
  property_count: 15
  slug: cloudovna-eu-create-container-request
- name: CreateOrganizationRequest
  property_count: 4
  slug: cloudovna-eu-create-organization-request
- name: DecideAuthorizationRequest
  property_count: 4
  slug: cloudovna-eu-decide-authorization-request
- name: DecideAuthorizationResponse
  property_count: 1
  slug: cloudovna-eu-decide-authorization-response
- name: HealthResponse
  property_count: 1
  slug: cloudovna-eu-health-response
- name: HubRepository
  property_count: 5
  slug: cloudovna-eu-hub-repository
- name: HubTag
  property_count: 4
  slug: cloudovna-eu-hub-tag
- name: ImageLookup
  property_count: 13
  slug: cloudovna-eu-image-lookup
- name: InvitationInfoResponse
  property_count: 5
  slug: cloudovna-eu-invitation-info-response
- name: InviteRequest
  property_count: 2
  slug: cloudovna-eu-invite-request
- name: InvoiceResponse
  property_count: 18
  slug: cloudovna-eu-invoice-response
- name: LinkRegistryAccountRequest
  property_count: 3
  slug: cloudovna-eu-link-registry-account-request
- name: OrganizationResponse
  property_count: 10
  slug: cloudovna-eu-organization-response
- name: OrganizationSummaryDto
  property_count: 5
  slug: cloudovna-eu-organization-summary-dto
- name: PaymentResponse
  property_count: 21
  slug: cloudovna-eu-payment-response
- name: PoolResponse
  property_count: 19
  slug: cloudovna-eu-pool-response
- name: RegistryAccountsResponse
  property_count: 2
  slug: cloudovna-eu-registry-accounts-response
- name: ServiceResponse
  property_count: 29
  slug: cloudovna-eu-service-response
- name: UpdateOrganizationRequest
  property_count: 3
  slug: cloudovna-eu-update-organization-request
jsonld:
- class_count: 120
  name: Cloudovna Eu Context
  property_count: 254
  slug: cloudovna-eu-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server (Streamable HTTP) operated by Cloudovňa for managing containers, databases, stacks, domains, backups, the resource pool and payments. Tool list is the provider''s documented '
  name: Cloudovňa MCP Server
  slug: cloudov-a-mcp-server
modified: '2026-11-04'
name: Cloudovňa
nav: Providers
network: true
overview: 'Cloudovňa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Catalog API, Health API, Hooks API, and 13 more. Tagged areas include Company, Cloud Hosting, Containers, Docker, and Database.


  The Cloudovňa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloudovňa''s developer surface includes authentication, documentation, API reference, engineering blog, signup flow, and 32 more developer resources.'
plans:
- name: Cloudovňa Plans Pricing
  plan_count: 2
  slug: cloudovna-eu-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Cloudovňa Rate Limits
  slug: cloudovna-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Cloudovňa API Rules
  rule_count: 45
  severity_counts:
    error: 32
    hint: 0
    info: 5
    warn: 8
  slug: cloudovna-eu-rules
scopes:
- name: Cloudovňa Scopes
  scope_count: 2
  slug: cloudovna-eu-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.25
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 54.3
    contract_governance: 35.6
    contract_quality: 62.4
    developer_ergonomics: 28.5
    discoverability: 75.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cloudovňa Authentication
  slug: cloudovna-eu-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cloudovňa Domain Security
  slug: cloudovna-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: add-custom-domain
  slug: cloudovna-eu-add-custom-domain
  url: https://artifacts.apis.io/cloudovna-eu/skills/cloudovna-eu-add-custom-domain.md
- name: ci-deploy-webhook
  slug: cloudovna-eu-ci-deploy-webhook
  url: https://artifacts.apis.io/cloudovna-eu/skills/cloudovna-eu-ci-deploy-webhook.md
- name: database-backups
  slug: cloudovna-eu-database-backups
  url: https://artifacts.apis.io/cloudovna-eu/skills/cloudovna-eu-database-backups.md
- name: deploy-app-stack
  slug: cloudovna-eu-deploy-app-stack
  url: https://artifacts.apis.io/cloudovna-eu/skills/cloudovna-eu-deploy-app-stack.md
- name: resize-resource-pool
  slug: cloudovna-eu-resize-resource-pool
  url: https://artifacts.apis.io/cloudovna-eu/skills/cloudovna-eu-resize-resource-pool.md
slug: cloudovna-eu
tags:
- Company
- Cloud Hosting
- Containers
- Docker
- Database
- PostgreSQL
- SQL Server
- European Union
- MCP
website: https://cloudovna.eu/
---
