---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Tronergy Agentic Access
  operation_count: 39
  slug: tronergy-io-agentic-access
  summary_line: 39 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://apiv2.tronergy.io/api
  baseurl_source: declared
  description: List and revoke your API keys. New keys are created in the dashboard.
  name: Tronergy API keys API
  slug: tronergy-io-api-keys-api
- baseURL: https://apiv2.tronergy.io/api
  baseurl_source: declared
  description: Your prepaid TRX balance, deposits, history and usage.
  name: Tronergy Balance API
  slug: tronergy-io-balance-api
- baseURL: https://apiv2.tronergy.io/api
  baseurl_source: declared
  description: Submit many relays of one mode in a single request.
  name: Tronergy Batches API
  slug: tronergy-io-batches-api
- baseURL: https://apiv2.tronergy.io/api
  baseurl_source: declared
  description: 'Beta. Buy energy without an account or API key: create an order and pay its exact TRX amount from your own wallet.'
  name: Tronergy Checkout API
  slug: tronergy-io-checkout-api
- baseURL: https://apiv2.tronergy.io/api
  baseurl_source: declared
  description: Follow the relays you submitted.
  name: Tronergy Operations API
  slug: tronergy-io-operations-api
- baseURL: https://apiv2.tronergy.io/api
  baseurl_source: declared
  description: Live prices and price history. Public, no API key.
  name: Tronergy Pricing API
  slug: tronergy-io-pricing-api
- baseURL: https://apiv2.tronergy.io/api
  baseurl_source: declared
  description: Quote, build and submit relays and energy rentals.
  name: Tronergy Relays API
  slug: tronergy-io-relays-api
- baseURL: https://apiv2.tronergy.io/api
  baseurl_source: declared
  description: Signed HTTPS requests when a relay ends, your balance runs low or a deposit is credited.
  name: Tronergy Webhooks API
  slug: tronergy-io-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Tronergy Io Webhooks
  slug: tronergy-io-webhooks
common:
- group: build
  href: https://artifacts.apis.io/tronergy-io/integrations/tronergy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tronergy-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/tronergy-io/agentic-access/tronergy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tronergy-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tronergy-io/rate-limits/tronergy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tronergy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tronergy-io/plans/tronergy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tronergy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/rules/tronergy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tronergy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/json-ld/tronergy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tronergy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tronergy-io/vocabulary/tronergy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tronergy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tronergy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/asyncapi/tronergy-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tronergy-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/data-model/tronergy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tronergy-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tronergy-io/changelog/tronergy-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tronergy-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/conventions/tronergy-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tronergy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/conventions/tronergy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tronergy-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/tronergy-io/sandbox/tronergy-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tronergy-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tronergy-io/authentication/tronergy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tronergy-io-authentication.yml
- group: build
  href: https://artifacts.apis.io/tronergy-io/errors/tronergy-io-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/tronergy-io-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/errors/tronergy-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tronergy-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/errors/tronergy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tronergy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tronergy-io/conformance/tronergy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tronergy-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/tronergy-io/overlays/tronergy-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tronergy-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tronergy-io/llms/tronergy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tronergy-io-llms.txt
- group: build
  href: https://artifacts.apis.io/tronergy-io/mcp/tronergy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tronergy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tronergy-io/mcp/tronergy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tronergy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tronergy-io/well-known/tronergy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tronergy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tronergy-io/hosts/tronergy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tronergy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tronergy-io/vendors/tronergy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tronergy-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/tronergy-io/packages/tronergy-io-packages.yml
  title: ''
  type: Packages
  url: packages/tronergy-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tronergy.io\n
- group: auth
  href: https://artifacts.apis.io/tronergy-io/security/tronergy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tronergy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tronergy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tronergy.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tronergy.io/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tronergy.io/docs/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.tronergy.io/docs/authentication
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tronergy.io/docs/changelog
- group: build
  title: ''
  type: SDKs
  url: https://docs.tronergy.io/docs/sdks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.tronergy.io/docs/guides/webhooks
- group: operate
  title: ''
  type: FAQ
  url: https://docs.tronergy.io/docs/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://tronergy.io/price
- group: operate
  title: ''
  type: StatusPage
  url: https://apiv2.tronergy.io/status
- group: company
  title: ''
  type: Blog
  url: https://tronergy.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://tronergy.io/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tronergy.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://t.me/tronergy_io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tronergy
- group: start
  title: ''
  type: SignUp
  url: https://dash.tronergy.io/signup
created: '2026-12-24'
description: Tronergy (tronergy.io) is a paid service on the TRON blockchain that rents energy to any address for one hour, so USDT TRC-20 transfers do not burn TRX, and that relays USDT transfers signed by wallets holding no TRX. Its REST API on apiv2.tronergy.io uses one API key for both energy rental and sponsored or token-paid USDT relays, with public price and rate endpoints that need no key, signed webhooks, SDKs for TypeScript, Python and PHP, an MCP server, a Telegram bot and a web dashboard. It was submitted to the network as "TRON energy price by Tronergy".
image: https://tronergy.io/og.png
json_schemas:
- name: CheckoutOffer
  property_count: 9
  slug: tronergy-io-checkout-offer
- name: ConstructTransactionRequest
  property_count: 13
  slug: tronergy-io-construct-transaction-request
- name: ConstructedTransaction
  property_count: 10
  slug: tronergy-io-constructed-transaction
- name: EstimateRequest
  property_count: 4
  slug: tronergy-io-estimate-request
- name: Estimate
  property_count: 17
  slug: tronergy-io-estimate
- name: ExecuteRequest
  property_count: 10
  slug: tronergy-io-execute-request
jsonld:
- class_count: 88
  name: Tronergy Io Context
  property_count: 224
  slug: tronergy-io-context
layout: provider
mcp_servers:
- description: 'Hosted MCP server from Tronergy. Without a key it returns TRON energy prices and USDT transfer fee estimates, and it can prepare and track an energy order paid from the user''s own wallet. With an API '
  name: Tronergy TRON fees MCP server
  slug: tronergy-tron-fees-mcp-server
modified: '2026-12-24'
name: Tronergy
nav: Providers
network: true
overview: 'Tronergy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API keys API, Balance API, Batches API, and 5 more. Tagged areas include Company, TRON, Blockchain, Cryptocurrency, and USDT.


  The Tronergy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tronergy''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, FAQ, and 39 more developer resources.'
plans:
- name: Tronergy Plans Pricing
  plan_count: 1
  slug: tronergy-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 10
  name: Tronergy Rate Limits
  slug: tronergy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Tronergy API Rules
  rule_count: 68
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 10
  slug: tronergy-io-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.57
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 81.9
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 69.0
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
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tronergy Authentication
  slug: tronergy-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tronergy Domain Security
  slug: tronergy-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: tronergy-check-energy-price
  slug: tronergy-io-check-energy-price
  url: https://artifacts.apis.io/tronergy-io/skills/tronergy-io-check-energy-price.md
- name: tronergy-energy-order-without-account
  slug: tronergy-io-energy-order-without-account
  url: https://artifacts.apis.io/tronergy-io/skills/tronergy-io-energy-order-without-account.md
- name: tronergy-gasless-usdt-relay
  slug: tronergy-io-gasless-usdt-relay
  url: https://artifacts.apis.io/tronergy-io/skills/tronergy-io-gasless-usdt-relay.md
- name: tronergy-manage-webhooks
  slug: tronergy-io-manage-webhooks
  url: https://artifacts.apis.io/tronergy-io/skills/tronergy-io-manage-webhooks.md
- name: tronergy-rent-energy
  slug: tronergy-io-rent-energy
  url: https://artifacts.apis.io/tronergy-io/skills/tronergy-io-rent-energy.md
slug: tronergy-io
tags:
- Company
- TRON
- Blockchain
- Cryptocurrency
- USDT
- Energy Rental
- Payments
- Gasless Transactions
- Web3
website: https://tronergy.io/
---
