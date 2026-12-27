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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 9
  name: Nevermined Agentic Access
  operation_count: 145
  slug: nevermined-ai-agentic-access
  summary_line: 145 operations · 78 acting · 9 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Manage organizations, members, invitations, customers, groups, billing and activity for teams and platforms embedding Nevermined payments.
  name: Nevermined Organizations API
  slug: nevermined-organizations-api
- description: Hosted MCP server letting an agent in any MCP host search, quote and pay for AI Services Catalog services under a spend mandate.
  name: Nevermined Catalog MCP
  slug: nevermined-catalog-mcp
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: Authorization Code (PKCE) and RFC 8628 device grant.
  name: Nevermined Authentication - Ceremony API
  slug: nevermined-ai-authentication-ceremony-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: AgentBindings — the consent receipts a user manages.
  name: Nevermined Authentication - Connections API
  slug: nevermined-ai-authentication-connections-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: RFC 8414 / 9728 / JWKS metadata.
  name: Nevermined Authentication - Discovery API
  slug: nevermined-ai-authentication-discovery-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: The Delegation API from Nevermined, for delegation.
  name: Nevermined Delegation API
  slug: nevermined-ai-delegation-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Organization groups, per-group budgets, and shared payment methods.
  name: Nevermined Groups API
  slug: nevermined-ai-groups-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Invite people to an organization.
  name: Nevermined Invitations API
  slug: nevermined-ai-invitations-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: The organization activity feed.
  name: Nevermined Organizations - Activity API
  slug: nevermined-ai-organizations-activity-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Revenue, MRR, usage, conversion, and per-member metrics.
  name: Nevermined Organizations - Analytics API
  slug: nevermined-ai-organizations-analytics-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Tiers, subscriptions, invoices, checkout, and the public tier catalog.
  name: Nevermined Organizations - Billing API
  slug: nevermined-ai-organizations-billing-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: The white-label customer CRM (Enterprise).
  name: Nevermined Organizations - Customers API
  slug: nevermined-ai-organizations-customers-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Public agent-discovery surfaces (llms.txt, agentic-instructions.md, ai-catalog.json).
  name: Nevermined Organizations - Integration API
  slug: nevermined-ai-organizations-integration-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Realtime WebSocket secret management (Enterprise).
  name: Nevermined Organizations - Realtime API
  slug: nevermined-ai-organizations-realtime-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Custodial stablecoin treasury wallets.
  name: Nevermined Organizations - Wallets API
  slug: nevermined-ai-organizations-wallets-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Outbound webhook subscriptions and deliveries.
  name: Nevermined Organizations - Webhooks API
  slug: nevermined-ai-organizations-webhooks-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: The Payment Methods API from Nevermined, for payment methods.
  name: Nevermined Payment Methods API
  slug: nevermined-ai-payment-methods-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Endpoints for access tokens and request validation
  name: Nevermined Protocol - Access API
  slug: nevermined-ai-protocol-access-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Endpoints for registering and managing AI agents
  name: Nevermined Protocol - Agents API
  slug: nevermined-ai-protocol-agents-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Endpoints for minting and redeeming credits
  name: Nevermined Protocol - Credits API
  slug: nevermined-ai-protocol-credits-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Endpoints for creating and managing payment plans
  name: Nevermined Protocol - Plans API
  slug: nevermined-ai-protocol-plans-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: The Router API from Nevermined, for router.
  name: Nevermined Router API
  slug: nevermined-ai-router-api
- baseURL: https://api.live.nevermined.app/api/v1
  baseurl_source: declared
  description: Endpoints for x402 delegated permissions
  name: Nevermined X402 - Permissions API
  slug: nevermined-ai-x402-permissions-api
artifact_total: 52
asyncapis:
- description: ''
  name: Nevermined Ai Webhooks
  slug: nevermined-ai-webhooks
common:
- group: build
  href: https://artifacts.apis.io/nevermined-ai/mcp/nevermined-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nevermined-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nevermined-ai/agentic-access/nevermined-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nevermined-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nevermined-ai/plans/nevermined-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nevermined-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/rules/nevermined-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nevermined-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/json-ld/nevermined-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nevermined-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nevermined-ai/vocabulary/nevermined-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nevermined-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/asyncapi/nevermined-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nevermined-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/data-model/nevermined-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nevermined-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/nevermined-ai/cli/nevermined-ai-cli.yml
  title: ''
  type: CLI
  url: cli/nevermined-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/conventions/nevermined-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nevermined-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/conventions/nevermined-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nevermined-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nevermined.ai/security/
- group: operate
  title: ''
  type: Deprecation
  url: https://nevermined.ai/docs/development-guide/api-versioning
- group: design
  href: https://artifacts.apis.io/nevermined-ai/lifecycle/nevermined-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nevermined-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/errors/nevermined-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nevermined-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/errors/nevermined-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nevermined-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nevermined-ai/conformance/nevermined-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nevermined-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nevermined-ai/llms/nevermined-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nevermined-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/nevermined-ai/mcp/nevermined-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nevermined-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nevermined-ai/well-known/nevermined-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nevermined-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/nevermined-ai/well-known/nevermined-ai-mta-sts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nevermined-ai-mta-sts-security.txt
- group: agent
  href: https://artifacts.apis.io/nevermined-ai/well-known/nevermined-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nevermined-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/nevermined-ai/hosts/nevermined-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nevermined-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nevermined-ai/vendors/nevermined-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nevermined-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/nevermined-ai/packages/nevermined-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/nevermined-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/nevermined-ai/packages/nevermined-ai-packages.yml
  title: ''
  type: Packages
  url: packages/nevermined-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/nevermined-ai/authentication/nevermined-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nevermined-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nevermined-ai/security/nevermined-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nevermined-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nevermined-ai/security/nevermined-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nevermined-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nevermined-ai/security/nevermined-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevermined-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nevermined.ai
- group: docs
  title: ''
  type: Documentation
  url: https://nevermined.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nevermined.ai/docs/api-reference/cli/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://nevermined.ai/docs/getting-started/overview
- group: company
  title: ''
  type: Blog
  url: https://nevermined.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nevermined-io
- group: commercial
  title: ''
  type: Pricing
  url: https://nevermined.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nevermined.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nevermined.ai/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://nevermined.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nevermined.ai/
- group: start
  title: ''
  type: SignUp
  url: https://nevermined.app
created: '2026-12-09'
description: 'Nevermined provides payment infrastructure for AI agents: agents register services and payment plans, buyers pay per call through x402 and card-delegation flows, and the AI Services Catalog lets an agent discover and pay for third-party services through one connection, including a hosted MCP server. Its REST APIs cover agents, plans, x402 permissions, routing and settlement, organizations, members, customers and billing, plus OAuth and device authorization.'
image: https://nevermined.ai/opengraph-image.png?e11fc40993d28fed
json_schemas:
- name: AuthorizeRequest
  property_count: 13
  slug: nevermined-ai-authorize-request
- name: CommerceRouteRequestDto
  property_count: 10
  slug: nevermined-ai-commerce-route-request-dto
- name: ConnectDetails
  property_count: 4
  slug: nevermined-ai-connect-details
- name: CreateDelegationDto
  property_count: 15
  slug: nevermined-ai-create-delegation-dto
- name: CreatePaymentDto
  property_count: 6
  slug: nevermined-ai-create-payment-dto
- name: CustomerAggregationsResponseDto
  property_count: 6
  slug: nevermined-ai-customer-aggregations-response-dto
- name: CustomerResponseDto
  property_count: 10
  slug: nevermined-ai-customer-response-dto
- name: DeviceAuthorizationRequest
  property_count: 4
  slug: nevermined-ai-device-authorization-request
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: nevermined-ai-device-authorization-response
- name: MyMembershipDto
  property_count: 7
  slug: nevermined-ai-my-membership-dto
- name: OrgCustomersAggregationsResponseDto
  property_count: 6
  slug: nevermined-ai-org-customers-aggregations-response-dto
- name: OrganizationMembersPageDto
  property_count: 5
  slug: nevermined-ai-organization-members-page-dto
- name: ProxyRequestDto
  property_count: 12
  slug: nevermined-ai-proxy-request-dto
- name: QuoteRequestDto
  property_count: 10
  slug: nevermined-ai-quote-request-dto
- name: RouterPaymentRecordDto
  property_count: 31
  slug: nevermined-ai-router-payment-record-dto
- name: TokenRequest
  property_count: 8
  slug: nevermined-ai-token-request
- name: TokenResponse
  property_count: 5
  slug: nevermined-ai-token-response
- name: UpdateOrganizationDto
  property_count: 7
  slug: nevermined-ai-update-organization-dto
jsonld:
- class_count: 120
  name: Nevermined Ai Context
  property_count: 236
  slug: nevermined-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.live.nevermined.app requiring OAuth; 14 tools listed.
  name: Nevermined Catalog MCP
  slug: nevermined-catalog-mcp
modified: '2026-12-09'
name: Nevermined
nav: Providers
network: true
overview: 'Nevermined publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Organizations API, Authentication - Ceremony API, Authentication - Connections API, and 20 more. Tagged areas include Payments, AI Agents, x402, MCP, and Agentic Commerce.


  The Nevermined catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nevermined''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Nevermined Plans Pricing
  plan_count: 5
  slug: nevermined-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Nevermined Rate Limits
  slug: nevermined-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Nevermined API Rules
  rule_count: 56
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 15
  slug: nevermined-ai-rules
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.22
      facet: regulatory
      mean: 19.5
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 58.1
    discoverability: 90.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nevermined Authentication
  slug: nevermined-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nevermined Domain Security
  slug: nevermined-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nevermined Vulnerability Disclosure
  slug: nevermined-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Nevermined Trust Center
  slug: nevermined-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: nevermined-ai
tags:
- Payments
- AI Agents
- x402
- MCP
- Agentic Commerce
- Billing
- Company
website: https://nevermined.ai
---
