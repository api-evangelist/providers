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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: recallsapi-com Agentic Access
  operation_count: 31
  slug: recallsapi-com-agentic-access
  summary_line: 31 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Account API from recallsapi-com — 1 operation(s) for account.
  name: recallsapi-com Account API
  phrasing_intents:
  - id: account
    intent: Check my plan, limits and usage
    question: What plan am I on and what are my limits?
  phrasing_ops: 1
  slug: recallsapi-com-account-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Alerts API from recallsapi-com — 1 operation(s) for alerts.
  name: recallsapi-com Alerts API
  phrasing_intents:
  - id: unsubscribePage
    intent: Open the alert unsubscribe confirmation page
    question: How do I open the page that confirms I'm unsubscribing from alert emails?
  - id: unsubscribe
    intent: Unsubscribe from a catalog's alert emails
    question: How do I stop getting alert emails for a catalog without deleting the catalog?
  phrasing_ops: 2
  slug: recallsapi-com-alerts-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Billing API from recallsapi-com — 2 operation(s) for billing.
  name: recallsapi-com Billing API
  phrasing_intents:
  - id: checkout
    intent: Start a paid plan checkout
    question: How do I sign up for a paid plan through Stripe Checkout?
  - id: billingPortal
    intent: Open the customer billing portal
    question: How do I open the customer portal to manage my subscription?
  phrasing_ops: 2
  slug: recallsapi-com-billing-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Catalogs API from recallsapi-com — 7 operation(s) for catalogs.
  name: recallsapi-com Catalogs API
  phrasing_intents:
  - id: listCatalogs
    intent: List my monitored catalogs
    question: Which recall catalogs am I monitoring?
  - id: createCatalog
    intent: Create a monitored recall catalog
    question: How do I start monitoring a new product recall catalog?
  - id: addItems
    intent: Add or replace items in a catalog
    question: How do I upload my product SKUs to a catalog?
  - id: listItems
    intent: List items in a catalog
    question: What SKUs are in my recall catalog?
  - id: listMatches
    intent: List recall matches for a catalog
    question: Which recalls match the products in my catalog?
  - id: listCatalogSignals
    intent: List early-warning signals for a catalog
    question: What early-warning signals apply to my catalog?
  - id: dismissCatalogSignal
    intent: Dismiss an early-warning signal
    question: How do I dismiss a signal that doesn't apply to my products?
  - id: updateCatalogAlertEmail
    intent: Change a catalog's alert email
    question: Can I change the email that gets recall alerts for a catalog?
  phrasing_ops: 10
  slug: recallsapi-com-catalogs-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Check API from recallsapi-com — 2 operation(s) for check.
  name: recallsapi-com Check API
  phrasing_intents:
  - id: checkProduct
    intent: Check whether a product is recalled
    question: Is this brand-new baby bottle on my shelf actually recalled?
  - id: checkProducts
    intent: Check up to 100 products at once
    question: Can I check a whole shopping list of products for recalls in one request?
  phrasing_ops: 2
  slug: recallsapi-com-check-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Credits API from recallsapi-com — 2 operation(s) for credits.
  name: recallsapi-com Credits API
  phrasing_intents:
  - id: creditTopup
    intent: Buy prepaid x402 credit
    question: How do I buy prepaid x402 credit for my agents?
  - id: creditBalance
    intent: Check a prepaid x402 credit balance
    question: How much prepaid x402 credit is left on my token?
  phrasing_ops: 2
  slug: recallsapi-com-credits-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from recallsapi-com — 1 operation(s) for health.
  name: recallsapi-com Health API
  phrasing_intents:
  - id: health
    intent: Check freshness of recall sources
    question: How fresh are the recall records from each agency source?
  phrasing_ops: 1
  slug: recallsapi-com-health-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Keys API from recallsapi-com — 1 operation(s) for keys.
  name: recallsapi-com Keys API
  phrasing_intents:
  - id: createKey
    intent: Get a free API key
    question: How do I get a free API key for recallsapi.com?
  phrasing_ops: 1
  slug: recallsapi-com-keys-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Mcp API from recallsapi-com — 1 operation(s) for mcp.
  name: recallsapi-com MCP API
  phrasing_intents:
  - id: mcp
    intent: Connect to the MCP server
    question: How do I stream MCP data over HTTP with JSON responses?
  phrasing_ops: 1
  slug: recallsapi-com-mcp-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Recalls API from recallsapi-com — 2 operation(s) for recalls.
  name: recallsapi-com Recalls API
  phrasing_intents:
  - id: searchRecalls
    intent: Search product recalls
    question: Which food or drug recalls match a keyword?
  - id: getRecall
    intent: Get one recall with identifiers
    question: What identifiers are on a specific recall?
  phrasing_ops: 2
  slug: recallsapi-com-recalls-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Receipts API from recallsapi-com — 2 operation(s) for receipts.
  name: recallsapi-com Receipts API
  phrasing_intents:
  - id: getReceipt
    intent: Get a stored check receipt
    question: Where can I see the receipt a check returned for a product?
  - id: verifyReceipt
    intent: Verify a receipt signature
    question: How do I check that a receipt was really issued by recallsapi.com?
  phrasing_ops: 2
  slug: recallsapi-com-receipts-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Signals API from recallsapi-com — 2 operation(s) for signals.
  name: recallsapi-com Signals API
  phrasing_intents:
  - id: searchSignals
    intent: Search early-warning signals
    question: What investigations, violation notices or Prop 65 filings have been issued?
  - id: getSignal
    intent: Get one early-warning signal
    question: What identifiers are on a specific signal?
  phrasing_ops: 2
  slug: recallsapi-com-signals-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  description: The Vehicles API from recallsapi-com — 2 operation(s) for vehicles.
  name: recallsapi-com Vehicles API
  phrasing_intents:
  - id: checkVin
    intent: Check NHTSA recall campaigns for a VIN
    question: Has my car been recalled by NHTSA?
  - id: checkVehicle
    intent: Check recall campaigns for a vehicle
    question: Has there been an NHTSA recall campaign for my car's VIN?
  phrasing_ops: 2
  slug: recallsapi-com-vehicles-api
- baseURL: https://api.recallsapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The .well Known API from recallsapi-com — 1 operation(s) for .well known.
  name: recallsapi-com .well Known API
  phrasing_intents:
  - id: receiptKeys
    intent: Get the public keys for receipt signatures
    question: Where do I get the public keys to verify signed receipts?
  phrasing_ops: 1
  slug: recallsapi-com-well-known-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/recallsapi-com/capabilities/recallsapi-com-capability-edges.yml
  title: recallsapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/recallsapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recallsapi-com/agentic-access/recallsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recallsapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/recallsapi-com/plans/recallsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recallsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recallsapi-com/rules/recallsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/recallsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/recallsapi-com/json-ld/recallsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recallsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/recallsapi-com/vocabulary/recallsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recallsapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recallsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recallsapi-com/data-model/recallsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recallsapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/recallsapi-com/conventions/recallsapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recallsapi-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://recallsapi.com/privacy#security
- group: auth
  href: https://artifacts.apis.io/recallsapi-com/authentication/recallsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recallsapi-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.recallsapi.com/v1/health
- group: design
  href: https://artifacts.apis.io/recallsapi-com/lifecycle/recallsapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recallsapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recallsapi-com/errors/recallsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recallsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recallsapi-com/conformance/recallsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recallsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recallsapi-com/llms/recallsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recallsapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/recallsapi-com/mcp/recallsapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/recallsapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/recallsapi-com/mcp/recallsapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recallsapi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/recallsapi-com/well-known/recallsapi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recallsapi-com-security.txt
- group: agent
  href: https://artifacts.apis.io/recallsapi-com/well-known/recallsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recallsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/recallsapi-com/hosts/recallsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recallsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/recallsapi-com/vendors/recallsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recallsapi-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://recallsapi.com/news
- group: auth
  href: https://artifacts.apis.io/recallsapi-com/security/recallsapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recallsapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/recallsapi-com/security/recallsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recallsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recallsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://recallsapi.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://recallsapi.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://recallsapi.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://recallsapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recallsapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recallsapi.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://recallsapi.com/
- group: start
  title: ''
  type: SignUp
  url: https://recallsapi.com/pricing
- group: commercial
  href: https://artifacts.apis.io/recallsapi-com/terms/recallsapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recallsapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recallsapi-com/privacy/recallsapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recallsapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recallsapi-com/eligibility/recallsapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recallsapi-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/recallsapi-com/data-license/recallsapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/recallsapi-com-data-license.yml
created: '2026-10-31'
description: recallsapi.com provides a US recalls API and monitoring service for marketplace sellers. It aggregates recall records from nine US agencies—including CPSC, FDA, NHTSA, US Coast Guard, FAA—and offers alerts via email, signed webhooks, and a REST API. The service is sold by PrimeZen LLC and supports integration with Amazon, Walmart, eBay, and Shopify platforms. Developers can obtain an API key instantly, explore quickstart guides, and use the MCP server for bulk monitoring. The platform emphasizes compliance, safety, and easy integration for e‑commerce businesses.
finops:
- has_sources: true
  method: derived
  name: recallsapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: recallsapi-com-finops
  template: true
jsonld:
- class_count: 10
  name: Recallsapi Com Context
  property_count: 51
  slug: recallsapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.recallsapi.com requiring an API key.
  name: recallsapi-com MCP Server
  slug: recallsapi-com-mcp-yml
modified: '2026-10-31'
name: recallsapi-com
nav: Providers
network: true
overview: 'recallsapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Alerts API, Billing API, and 11 more. Tagged areas include Company, Recall, E-Commerce, Safety, and US-Agencies.


  The recallsapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  recallsapi-com''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, signup flow, and 31 more developer resources.'
plans:
- name: recallsapi-com Plans Pricing
  plan_count: 4
  slug: recallsapi-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: recallsapi-com Rate Limits
  slug: recallsapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: recallsapi-com API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: recallsapi-com-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.69
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 50.5
    discoverability: 83.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/recallsapi-com/recallsapi-com-2026-11-03T142037.png
security:
- kind: authentication
  name: recallsapi-com Authentication
  slug: recallsapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: recallsapi-com Domain Security
  slug: recallsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: recallsapi-com Vulnerability Disclosure
  slug: recallsapi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: check-product
  slug: recallsapi-com-check-product
  url: https://artifacts.apis.io/recallsapi-com/skills/recallsapi-com-check-product.md
- name: check-vehicle
  slug: recallsapi-com-check-vehicle
  url: https://artifacts.apis.io/recallsapi-com/skills/recallsapi-com-check-vehicle.md
- name: get-recall
  slug: recallsapi-com-get-recall
  url: https://artifacts.apis.io/recallsapi-com/skills/recallsapi-com-get-recall.md
- name: search-recalls
  slug: recallsapi-com-search-recalls
  url: https://artifacts.apis.io/recallsapi-com/skills/recallsapi-com-search-recalls.md
slug: recallsapi-com
tags:
- Company
- Recall
- E-Commerce
- Safety
- US-Agencies
website: https://recallsapi.com/
---
