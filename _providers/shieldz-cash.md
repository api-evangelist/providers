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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Shieldz Agentic Access
  operation_count: 15
  slug: shieldz-cash-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://shieldz.cash/api/v1
  baseurl_source: declared
  description: One payment for an amount, or for line_items priced from your catalog. The buyer pays at pay_url.
  name: Shieldz Invoices API
  slug: shieldz-cash-invoices-api
- baseURL: https://shieldz.cash/api/v1
  baseurl_source: declared
  description: 'A hosted order page at /l/plink_… for one or more prices, and the target of the widget''s buy button. These are catalog links tied to your shop and API key. They have no test mode: a link takes real pa'
  name: Shieldz Payment links API
  slug: shieldz-cash-payment-links-api
- baseURL: https://shieldz.cash/api/v1
  baseurl_source: declared
  description: 'What a product costs: fixed, or a range the customer picks from. A price''s amount never changes; add a new price instead.'
  name: Shieldz Prices API
  slug: shieldz-cash-prices-api
- baseURL: https://shieldz.cash/api/v1
  baseurl_source: declared
  description: 'What you sell: a name, description and image, with a default price.'
  name: Shieldz Products API
  slug: shieldz-cash-products-api
artifact_total: 19
asyncapis:
- description: ''
  name: Shieldz Cash Webhooks
  slug: shieldz-cash-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/shieldz-cash/agentic-access/shieldz-cash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shieldz-cash-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shieldz-cash/plans/shieldz-cash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shieldz-cash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shieldz-cash/rules/shieldz-cash-rules.yml
  title: ''
  type: Spectral
  url: rules/shieldz-cash-rules.yml
- group: design
  href: https://artifacts.apis.io/shieldz-cash/json-ld/shieldz-cash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shieldz-cash-context.jsonld
- group: design
  href: https://artifacts.apis.io/shieldz-cash/vocabulary/shieldz-cash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shieldz-cash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shieldz-cash/asyncapi/shieldz-cash-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shieldz-cash-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shieldz-cash/data-model/shieldz-cash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shieldz-cash-data-model.yml
- group: design
  href: https://artifacts.apis.io/shieldz-cash/conventions/shieldz-cash-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shieldz-cash-conventions.yml
- group: design
  href: https://artifacts.apis.io/shieldz-cash/conventions/shieldz-cash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shieldz-cash-conventions.yml
- group: design
  href: https://artifacts.apis.io/shieldz-cash/errors/shieldz-cash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shieldz-cash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shieldz-cash/conformance/shieldz-cash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shieldz-cash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shieldz-cash/llms/shieldz-cash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shieldz-cash-llms.txt
- group: other
  href: https://artifacts.apis.io/shieldz-cash/a2a/shieldz-cash-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shieldz-cash-a2a.yml
- group: agent
  href: https://artifacts.apis.io/shieldz-cash/mcp/shieldz-cash-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shieldz-cash-mcp.yml
- group: auth
  href: https://artifacts.apis.io/shieldz-cash/well-known/shieldz-cash-swap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shieldz-cash-swap-security.txt
- group: auth
  href: https://artifacts.apis.io/shieldz-cash/well-known/shieldz-cash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shieldz-cash-security.txt
- group: agent
  href: https://artifacts.apis.io/shieldz-cash/well-known/shieldz-cash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shieldz-cash-well-known.yml
- group: other
  href: https://artifacts.apis.io/shieldz-cash/hosts/shieldz-cash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shieldz-cash-hosts.yml
- group: other
  href: https://artifacts.apis.io/shieldz-cash/vendors/shieldz-cash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shieldz-cash-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://shieldz.cash/glossary/webhook
- group: auth
  title: ''
  type: TrustCenter
  url: https://shieldz.cash/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shieldz.cash/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://shieldz.cash/status
- group: auth
  title: ''
  type: Security
  url: https://shieldz.cash/.well-known/security.txt
- group: build
  title: ''
  type: SDKs
  url: https://shieldz.cash/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shieldz.cash/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://shieldz.cash/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShieldZCash
- group: docs
  title: ''
  type: Documentation
  url: https://shieldz.cash/docs
- group: company
  title: ''
  type: Blog
  url: https://shieldz.cash/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://shieldz.cash/reference
- group: auth
  href: https://artifacts.apis.io/shieldz-cash/authentication/shieldz-cash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shieldz-cash-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shieldz-cash/security/shieldz-cash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shieldz-cash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shieldz-cash/security/shieldz-cash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shieldz-cash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shieldz.cash/
created: '2026-11-24'
description: Shieldz is a non-custodial crypto payment gateway that enables merchants to accept USDC, USDT, Bitcoin, and shielded Zcash across multiple blockchains with $0 platform fees and no KYC. Built by the LeoKit team, it routes payments directly to the merchant's wallet and provides webhooks, SDKs, and a free dashboard. The service emphasizes privacy, zero chargebacks, and transparent fee structures, supporting over 300 assets on 45 chains.
image: https://shieldz.cash/assets/brand/og-card.png
json_schemas:
- name: InvoiceCreate
  property_count: 10
  slug: shieldz-cash-invoice-create
- name: Invoice
  property_count: 15
  slug: shieldz-cash-invoice
- name: PaymentLinkCreate
  property_count: 6
  slug: shieldz-cash-payment-link-create
- name: PaymentLink
  property_count: 13
  slug: shieldz-cash-payment-link
- name: ProductCreate
  property_count: 5
  slug: shieldz-cash-product-create
- name: Product
  property_count: 9
  slug: shieldz-cash-product
jsonld:
- class_count: 15
  name: Shieldz Cash Context
  property_count: 46
  slug: shieldz-cash-context
layout: provider
mcp_servers:
- description: Remote MCP server at shieldz.cash.
  name: Shieldz MCP Server
  slug: shieldz-cash-mcp-yml
modified: '2026-11-24'
name: Shieldz
nav: Providers
network: true
overview: 'Shieldz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Invoices API, Payment links API, Prices API, and 1 more. Tagged areas include Crypto Payments, Non-custodial, Payment Gateway, Checkout, and Stablecoin Settlement.


  The Shieldz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Shieldz''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 30 more developer resources.'
plans:
- name: Shieldz Plans Pricing
  plan_count: 2
  slug: shieldz-cash-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Shieldz API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: shieldz-cash-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.71
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 37.2
    discoverability: 91.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Shieldz Authentication
  slug: shieldz-cash-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shieldz Domain Security
  slug: shieldz-cash-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Shieldz Vulnerability Disclosure
  slug: shieldz-cash-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shieldz-cash
tags:
- Crypto Payments
- Non-custodial
- Payment Gateway
- Checkout
- Stablecoin Settlement
website: https://shieldz.cash/
---
