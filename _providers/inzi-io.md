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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: inzi Agentic Access
  operation_count: 26
  slug: inzi-io-agentic-access
  summary_line: 26 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.inzilink.com/api/v1
  baseurl_source: declared
  description: 'REST API for merchants: create checkouts and payment links, issue invoices, read payments, balances and wallets, inspect and retry webhook deliveries, and verify x402 payments. Authenticated with a Be'
  name: inzi Merchant API
  slug: inzi-merchant-api
- description: Read-only remote MCP server that searches the inzi developer documentation, returns docs pages as markdown and returns checked request examples for the Merchant API. No authentication.
  name: inzi Docs MCP Server
  slug: inzi-docs-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/inzi-io/changelog/inzi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inzi-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/inzi-io/agentic-access/inzi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inzi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/inzi-io/rate-limits/inzi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inzi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inzi-io/plans/inzi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inzi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inzi-io/rules/inzi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/inzi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/inzi-io/json-ld/inzi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inzi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/inzi-io/vocabulary/inzi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inzi-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inzi-io/data-model/inzi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inzi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/inzi-io/conventions/inzi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inzi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/inzi-io/conventions/inzi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inzi-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/inzi-io/sandbox/inzi-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/inzi-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/inzi-io/errors/inzi-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/inzi-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/inzi-io/errors/inzi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inzi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inzi-io/conformance/inzi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inzi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inzi-io/llms/inzi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inzi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/inzi-io/mcp/inzi-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/inzi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/inzi-io/mcp/inzi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inzi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/inzi-io/hosts/inzi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inzi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/inzi-io/vendors/inzi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inzi-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.inzilink.com
- group: auth
  href: https://artifacts.apis.io/inzi-io/authentication/inzi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inzi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inzi-io/security/inzi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inzi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inzi.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inzilink.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inzilink.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.inzilink.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://inzi.io/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://inzi.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inzi.io/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inzi.io/en/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.inzipay.com/register
- group: start
  title: ''
  type: Login
  url: https://www.inzipay.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.inzilink.com/docs/changelog
- group: other
  title: ''
  type: Leadership
  url: https://inzi.io/en/team
created: '2026-12-16'
description: inzi is a non-custodial (self-custody) stablecoin payment platform for businesses. Merchants accept USDC, USDT and EURC through checkouts, payment links and invoices, pay contractors in batches, and manage a shared treasury, with funds settling directly to the business's own wallet. The inzi Merchant API is a REST API with an OpenAPI 3.1 contract, test and live API keys, webhooks for checkout events and x402 payment verification, plus a read-only documentation MCP server.
image: https://inzi.io/en/opengraph-image?v=glass-1
jsonld:
- class_count: 2
  name: Inzi Io Context
  property_count: 2
  slug: inzi-io-context
layout: provider
mcp_servers:
- description: Read-only documentation MCP server. It serves documentation content and checked request examples only; it has no access to merchant data and never asks for an API key.
  name: inzi Docs MCP Server
  slug: inzi-docs-mcp-server
modified: '2026-12-17'
name: inzi
nav: Providers
network: true
overview: 'inzi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Merchant API, and 1 more. Tagged areas include Company, Payments, Stablecoins, Cryptocurrency, and Invoicing.


  The inzi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  inzi''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 27 more developer resources.'
plans:
- name: inzi Plans Pricing
  plan_count: 4
  slug: inzi-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: inzi Rate Limits
  slug: inzi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: inzi API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: inzi-io-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 19.5
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.5
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 58.1
    discoverability: 76.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: inzi Authentication
  slug: inzi-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: inzi Domain Security
  slug: inzi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inzi-io
tags:
- Company
- Payments
- Stablecoins
- Cryptocurrency
- Invoicing
- Payment Links
- Webhook
- x402
website: https://inzi.io
---
