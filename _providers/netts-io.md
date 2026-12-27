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
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 3
  name: Netts Agentic Access
  operation_count: 81
  slug: netts-io-agentic-access
  summary_line: 81 operations · 37 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Read-only, unauthenticated MCP server over the Netts documentation, the NETTS API v2 specification, current Netts prices, TRON network parameters and public TRON blockchain data.
  name: Netts Docs MCP Server
  slug: netts-docs-mcp
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Account details and balance.
  name: Netts Account API
  slug: netts-io-account-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: TRON address screening through external AML providers.
  name: Netts AML API
  slug: netts-io-aml-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: 'Reading TRON balances: current, at a past point, dynamics and period turnover.'
  name: Netts Balances API
  slug: netts-io-balances-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Bandwidth rental. Access is granted by support on request.
  name: Netts Bandwidth API
  slug: netts-io-bandwidth-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Ordering energy and working with orders.
  name: Netts Energy API
  slug: netts-io-energy-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Renting energy to your own address pool and reselling it.
  name: Netts Host Mode API
  slug: netts-io-host-mode-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: 'Postpaid billing: credit limit, your own limits, charges, invoices and payments.'
  name: Netts Postpaid API
  slug: netts-io-postpaid-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Current prices for every service.
  name: Netts Pricing API
  slug: netts-io-pricing-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Statement files built in the background, their status and delivery notifications.
  name: Netts Reports API
  slug: netts-io-reports-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Managing sub-users (reseller scheme).
  name: Netts Sub Users API
  slug: netts-io-sub-users-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Estimating the cost of a USDT transfer between two addresses.
  name: Netts USDT API
  slug: netts-io-usdt-api
- baseURL: https://netts.io/apiv2
  baseurl_source: declared
  description: Notifications NETTS sends to your callback URL.
  name: Netts Webhooks API
  slug: netts-io-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Netts Io Webhooks
  slug: netts-io-webhooks
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://netts.io/trust/
- group: agent
  href: https://artifacts.apis.io/netts-io/agentic-access/netts-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netts-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/netts-io/rate-limits/netts-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netts-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netts-io/plans/netts-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netts-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/netts-io/rules/netts-io-rules.yml
  title: ''
  type: Spectral
  url: rules/netts-io-rules.yml
- group: design
  href: https://artifacts.apis.io/netts-io/json-ld/netts-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/netts-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/netts-io/vocabulary/netts-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netts-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/netts-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/netts-io/asyncapi/netts-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/netts-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/netts-io/data-model/netts-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netts-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/netts-io/conventions/netts-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/netts-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/netts-io/conventions/netts-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/netts-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/netts-io/security/netts-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/netts-io-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/netts-io/lifecycle/netts-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/netts-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/netts-io/lifecycle/netts-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/netts-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/netts-io/errors/netts-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/netts-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/netts-io/conformance/netts-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netts-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netts-io/llms/netts-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netts-io-llms.txt
- group: build
  href: https://artifacts.apis.io/netts-io/mcp/netts-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/netts-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/netts-io/mcp/netts-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/netts-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/netts-io/well-known/netts-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netts-io-security.txt
- group: agent
  href: https://artifacts.apis.io/netts-io/well-known/netts-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netts-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/netts-io/hosts/netts-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/netts-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/netts-io/integrations/netts-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/netts-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/netts-io/vendors/netts-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/netts-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/netts-io/authentication/netts-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netts-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/netts-io/security/netts-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netts-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netts-io/security/netts-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netts-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netts.io/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.netts.io/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.netts.io/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.netts.io/api/v2/quickstart
- group: company
  title: ''
  type: Blog
  url: https://netts.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://netts.io/pricing.php
- group: start
  title: ''
  type: Login
  url: https://netts.io/workspace/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netts.io/terms-of-use.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netts.io/privacy-policy.php
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Netts-official
- group: operate
  title: ''
  type: Support
  url: https://t.me/netts_io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://netts.io/privacy-policy.php
created: '2026-12-25'
description: Netts is a TRON infrastructure service operated by Recorise Ltd (Seychelles) that rents TRON Energy and Bandwidth so USDT TRC-20 transfers cost less, with Host Mode continuous energy management, address activation, batch orchestration, AML screening and compliance checks, balances and statements, notifications and postpaid invoicing. NETTS API v2 exposes these through one API key, documented with a published OpenAPI 3.1 specification, an llms.txt index and a public read-only MCP server over its docs and TRON data.
image: https://netts.io/img/og/netts-1200x630.png
json_schemas:
- name: TxStatementRequest
  property_count: 16
  slug: netts-io-account-transaction-export-request
- name: TxListRequest
  property_count: 16
  slug: netts-io-account-transaction-list-request
- name: AmlCheckResponse
  property_count: 3
  slug: netts-io-aml-check-response
- name: BillingInvoiceV1
  property_count: 16
  slug: netts-io-billing-invoice-v1
- name: OrchestratorStatus
  property_count: 1
  slug: netts-io-orchestrator-status
- name: ScreeningResponse
  property_count: 15
  slug: netts-io-screening-response
jsonld:
- class_count: 96
  name: Netts Io Context
  property_count: 290
  slug: netts-io-context
layout: provider
mcp_servers:
- description: Netts publishes a read-only, unauthenticated MCP server over its documentation, OpenAPI specification, public prices and TRON blockchain data, plus a separate feedback server whose tools send a messag
  name: Netts MCP servers
  slug: netts-mcp-servers
modified: '2026-12-25'
name: Netts
nav: Providers
network: true
overview: 'Netts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, AML API, Balances API, and 10 more. Tagged areas include Company, TRON, Blockchain, Cryptocurrency, and Energy Rental.


  The Netts catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Netts'' developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 33 more developer resources.'
plans:
- name: Netts Plans Pricing
  plan_count: 5
  slug: netts-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 8
  name: Netts Rate Limits
  slug: netts-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Netts API Rules
  rule_count: 72
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 12
  slug: netts-io-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 13.2
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 78.6
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Netts Authentication
  slug: netts-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Netts Domain Security
  slug: netts-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Netts Vulnerability Disclosure
  slug: netts-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: netts-io-receive-order-webhooks
  slug: netts-io-receive-order-webhooks
  url: https://artifacts.apis.io/netts-io/skills/netts-io-receive-order-webhooks.md
- name: netts-io-rent-energy-for-usdt-transfer
  slug: netts-io-rent-energy-for-usdt-transfer
  url: https://artifacts.apis.io/netts-io/skills/netts-io-rent-energy-for-usdt-transfer.md
- name: netts-io-screen-address
  slug: netts-io-screen-address
  url: https://artifacts.apis.io/netts-io/skills/netts-io-screen-address.md
slug: netts-io
tags:
- Company
- TRON
- Blockchain
- Cryptocurrency
- Energy Rental
- USDT
- AML
- Compliance
- MCP
website: https://netts.io/
---
