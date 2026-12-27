---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 100
  human_in_the_loop: 15
  name: PayWithLocus Agentic Access
  operation_count: 191
  slug: paywithlocus-com-agentic-access
  summary_line: 191 operations · 100 acting · 15 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Self-registration, human Stripe funding handoff, and restricted account setup for headless agents
  name: PayWithLocus Agent-native onboarding API
  slug: paywithlocus-com-agent-native-onboarding-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Email-verified self-serve account creation and dashboard identity
  name: PayWithLocus Authentication API
  slug: paywithlocus-com-authentication-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Metered pay-per-use calls
  name: PayWithLocus Burn API
  slug: paywithlocus-com-burn-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Enable/disable APIs and set markups
  name: PayWithLocus Catalog API
  slug: paywithlocus-com-catalog-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Feature-gated enterprise BYOK providers and schema-backed custom actions
  name: PayWithLocus Custom APIs API
  slug: paywithlocus-com-custom-apis-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Names for the customers a tenant attributes spend to, and every customer's spend
  name: PayWithLocus Customers API
  slug: paywithlocus-com-customers-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: End-user accounts, tokens, and allocations
  name: PayWithLocus End users API
  slug: paywithlocus-com-end-users-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Tenant-private TypeScript Workflow definitions, immutable versions, bounded runs, artifacts, and recovery
  name: PayWithLocus Hosted Workflows API
  slug: paywithlocus-com-hosted-workflows-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Burn/top-up history and earnings
  name: PayWithLocus Ledger API
  slug: paywithlocus-com-ledger-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Stateless Streamable HTTP transport and MCP tool-result contracts
  name: PayWithLocus MCP API
  slug: paywithlocus-com-mcp-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Feature-gated Okibi identity verification and scoped native CLI credential bootstrap
  name: PayWithLocus Okibi Identity API
  slug: paywithlocus-com-okibi-identity-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Durable resources an agent bought, such as phone numbers, inboxes and sandboxes
  name: PayWithLocus Resources API
  slug: paywithlocus-com-resources-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Delegate a multi-step outcome to Locus with one goal string. Locus compiles an acceptance contract, discovers and calls enabled catalog capabilities with the caller's own credits and spending controls
  name: PayWithLocus Tasks API
  slug: paywithlocus-com-tasks-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: The Tenant API from PayWithLocus — 1 operation(s) for tenant.
  name: PayWithLocus Tenant API
  slug: paywithlocus-com-tenant-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Tenant profile, keys, and settings (dashboard session or secret key)
  name: PayWithLocus Tenants API
  slug: paywithlocus-com-tenants-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: The Tool discovery API from PayWithLocus — 1 operation(s) for tool discovery.
  name: PayWithLocus Tool discovery API
  slug: paywithlocus-com-tool-discovery-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Locus-hosted checkout top-ups and quotes
  name: PayWithLocus Top Ups API
  slug: paywithlocus-com-top-ups-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Feature-gated multi-provider flight search, no-dispatch planning, and feedback
  name: PayWithLocus Travel routing API
  slug: paywithlocus-com-travel-routing-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Signed events, delivery inspection, and replay
  name: PayWithLocus Webhooks API
  slug: paywithlocus-com-webhooks-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: End-user JWT surface; a matching publishable key is optional
  name: PayWithLocus Widget API
  slug: paywithlocus-com-widget-api
- baseURL: https://api.paywithlocus.com/api
  baseurl_source: declared
  description: Invite-only human workspace membership and role administration
  name: PayWithLocus Workspace members API
  slug: paywithlocus-com-workspace-members-api
artifact_total: 43
asyncapis:
- description: ''
  name: Paywithlocus Com Webhooks
  slug: paywithlocus-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/paywithlocus-com/capabilities/paywithlocus-com-capability-edges.yml
  title: PayWithLocus Business Capability Map
  type: CapabilityMap
  url: capabilities/paywithlocus-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paywithlocus-com/agentic-access/paywithlocus-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paywithlocus-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/paywithlocus-com/plans/paywithlocus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paywithlocus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/rules/paywithlocus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/paywithlocus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/json-ld/paywithlocus-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paywithlocus-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/vocabulary/paywithlocus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paywithlocus-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paywithlocus-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/asyncapi/paywithlocus-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paywithlocus-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/data-model/paywithlocus-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paywithlocus-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/paywithlocus-com/cli/paywithlocus-com-cli.yml
  title: ''
  type: CLI
  url: cli/paywithlocus-com-cli.yml
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/conventions/paywithlocus-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paywithlocus-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/conventions/paywithlocus-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paywithlocus-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://paywithlocus.com/security
- group: auth
  href: https://artifacts.apis.io/paywithlocus-com/authentication/paywithlocus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paywithlocus-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/errors/paywithlocus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paywithlocus-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paywithlocus-com/conformance/paywithlocus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paywithlocus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paywithlocus-com/llms/paywithlocus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paywithlocus-com-llms.txt
- group: other
  href: https://artifacts.apis.io/paywithlocus-com/a2a/paywithlocus-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/paywithlocus-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/paywithlocus-com/mcp/paywithlocus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paywithlocus-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paywithlocus-com/well-known/paywithlocus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paywithlocus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/paywithlocus-com/hosts/paywithlocus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paywithlocus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/paywithlocus-com/vendors/paywithlocus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paywithlocus-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://platform.paywithlocus.com/signup?tier=user
- group: auth
  title: ''
  type: Security
  url: https://paywithlocus.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/locus-technologies
- group: operate
  title: ''
  type: ChangeLog
  url: https://paywithlocus.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paywithlocus.com/locus-pro/individual/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paywithlocus.com/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/paywithlocus-com/scopes/paywithlocus-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paywithlocus-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/paywithlocus-com/security/paywithlocus-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paywithlocus-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paywithlocus-com/security/paywithlocus-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paywithlocus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paywithlocus-com/security/paywithlocus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paywithlocus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paywithlocus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paywithlocus.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://paywithlocus.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://paywithlocus.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://paywithlocus.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://paywithlocus.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paywithlocus.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paywithlocus.com/terms
- group: operate
  title: ''
  type: Support
  url: https://paywithlocus.com/support
created: '2026-11-20'
description: PayWithLocus provides a platform for agents to integrate AI tools and services, offering a unified API to access a marketplace of over 17,900 tools. Developers can embed payment processing, model selection, and deployment capabilities, billing per‑call or per‑user. The company emphasizes ease of integration, transparent pricing, and support for multiple AI providers, targeting SaaS platforms and enterprises seeking to monetize AI‑driven features.
image: https://paywithlocus.com/og-image.png
json_schemas:
- name: AnalyticsResponse
  property_count: 2
  slug: paywithlocus-com-analytics-response
- name: PricingExplain
  property_count: 21
  slug: paywithlocus-com-pricing-explain
- name: TaskEnvelope
  property_count: 21
  slug: paywithlocus-com-task-envelope
- name: TravelFlightSearchRequest
  property_count: 29
  slug: paywithlocus-com-travel-flight-search-request
- name: TravelFlightSearchResponse
  property_count: 14
  slug: paywithlocus-com-travel-flight-search-response
- name: WorkspaceSpendControls
  property_count: 12
  slug: paywithlocus-com-workspace-spend-controls
jsonld:
- class_count: 120
  name: Paywithlocus Com Context
  property_count: 398
  slug: paywithlocus-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.paywithlocus.com.
  name: PayWithLocus MCP Server
  slug: paywithlocus-com-mcp-yml
modified: '2026-11-20'
name: PayWithLocus
nav: Providers
network: true
overview: 'PayWithLocus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agent-native onboarding API, Authentication API, Burn API, and 18 more. Tagged areas include Artificial Intelligence, Platform, Payments, Marketplace, and Software-as-a-Service.


  The PayWithLocus catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PayWithLocus'' developer surface includes CLI, authentication, signup flow, changelog, getting-started guide, API reference, documentation, and 34 more developer resources.'
plans:
- name: PayWithLocus Plans Pricing
  plan_count: 4
  slug: paywithlocus-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: PayWithLocus API Rules
  rule_count: 66
  severity_counts:
    error: 49
    hint: 0
    info: 6
    warn: 11
  slug: paywithlocus-com-rules
scopes:
- name: PayWithLocus Scopes
  scope_count: 3
  slug: paywithlocus-com-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 19.5
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 62.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.5
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: PayWithLocus Authentication
  slug: paywithlocus-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PayWithLocus Domain Security
  slug: paywithlocus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PayWithLocus Vulnerability Disclosure
  slug: paywithlocus-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PayWithLocus Trust Center
  slug: paywithlocus-com-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 5
skills:
- name: paywithlocus-com-agent-native-onboarding
  slug: paywithlocus-com-agent-native-onboarding
  url: https://artifacts.apis.io/paywithlocus-com/skills/paywithlocus-com-agent-native-onboarding.md
- name: paywithlocus-com-catalog-pricing
  slug: paywithlocus-com-catalog-pricing
  url: https://artifacts.apis.io/paywithlocus-com/skills/paywithlocus-com-catalog-pricing.md
- name: paywithlocus-com-manage-customers
  slug: paywithlocus-com-manage-customers
  url: https://artifacts.apis.io/paywithlocus-com/skills/paywithlocus-com-manage-customers.md
- name: paywithlocus-com-manage-webhook-secret
  slug: paywithlocus-com-manage-webhook-secret
  url: https://artifacts.apis.io/paywithlocus-com/skills/paywithlocus-com-manage-webhook-secret.md
- name: paywithlocus-com-top-ups-create
  slug: paywithlocus-com-top-ups-create
  url: https://artifacts.apis.io/paywithlocus-com/skills/paywithlocus-com-top-ups-create.md
slug: paywithlocus-com
tags:
- Artificial Intelligence
- Platform
- Payments
- Marketplace
- Software-as-a-Service
website: https://paywithlocus.com/
---
