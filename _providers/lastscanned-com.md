---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 3
  name: lastscanned Agentic Access
  operation_count: 25
  slug: lastscanned-com-agentic-access
  summary_line: 25 operations · 10 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  conformant_ops: 0
  description: Track one or a batch of parcel tracking numbers across every supported carrier with automatic carrier detection, returning a normalized status and full scan timeline, and list the supported carriers a
  name: lastscanned Tracking API
  phrasing_intents:
  - id: listCarriers
    intent: List supported carriers
    question: Which carriers does lastscanned support for tracking?
  - id: trackOne
    intent: Track a single package
    question: How do I track one package by its tracking number?
  - id: trackMany
    intent: Track several packages
    question: Can I track up to 100 packages in one request?
  phrasing_ops: 3
  slug: lastscanned-com-tracking-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  description: Quote and compare USPS, UPS and FedEx shipping prices for one parcel, cheapest first, with delivery days and surcharges.
  name: lastscanned Rates API
  phrasing_intents:
  - id: getRates
    intent: Compare shipping rates between two ZIP codes
    question: What is the cheapest USPS, UPS and FedEx rate to ship a package from one US ZIP code to another?
  phrasing_ops: 1
  slug: lastscanned-com-rates-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  description: Validate and standardize US addresses to USPS Publication 28 singly or in batches, returning residential/commercial classification, label-length checks, carrier eligibility, UPS/FedEx DAS surcharge fl
  name: lastscanned Address Verification API
  phrasing_intents:
  - id: validateAddress
    intent: Validate and standardize one US address
    question: How do I standardize a US address to USPS Publication 28?
  - id: validateAddressBatch
    intent: Validate up to 1,000 US addresses at once
    question: Can I validate a batch of addresses in a single request?
  phrasing_ops: 2
  slug: lastscanned-com-address-verification-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  description: Create and manage Watches on tracking numbers and the account webhook that receives HMAC-SHA256 signed tracking.updated and watch.ended events, including test sends, delivery history and retries.
  name: lastscanned Webhooks API
  phrasing_intents:
  - id: createWatch
    intent: Watch package tracking numbers
    question: How do I get notified when a package's status or delivery date changes?
  - id: listWatches
    intent: List tracking watches
    question: Which tracking numbers am I watching?
  - id: getWatch
    intent: Get a tracking watch
    question: What is the status of one watch?
  - id: deleteWatch
    intent: Stop watching a tracking number
    question: How do I stop watching a parcel?
  - id: getWebhook
    intent: Get the webhook URL
    question: Where are my tracking updates being sent?
  - id: setWebhook
    intent: Set the webhook URL
    question: How do I change where tracking updates go?
  - id: deleteWebhook
    intent: Remove the webhook
    question: How do I stop tracking updates being sent anywhere?
  - id: testWebhook
    intent: Send a test tracking event
    question: Can I test that my webhook receives tracking updates?
  phrasing_ops: 10
  slug: lastscanned-com-webhooks-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  description: Read the account, usage and lookup history and create or revoke API keys.
  name: lastscanned Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account details
    question: What account details are available for my API key?
  - id: getUsage
    intent: Check daily API usage
    question: How many lookups have I used each day?
  - id: getLookups
    intent: Search my tracking lookup history
    question: Which tracking numbers have I looked up recently?
  - id: createKey
    intent: Create a new API key
    question: How do I generate a new API key?
  - id: revokeKey
    intent: Revoke an API key
    question: How do I revoke an old API key?
  phrasing_ops: 5
  slug: lastscanned-com-account-api
artifact_total: 30
asyncapis:
- description: ''
  name: Lastscanned Com Webhooks
  slug: lastscanned-com-webhooks
common:
- group: build
  href: https://artifacts.apis.io/lastscanned-com/mcp/lastscanned-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lastscanned-com-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/lastscanned-com/finops/lastscanned-com-finops.yml
  title: ''
  type: FinOps
  url: finops/lastscanned-com-finops.yml
- group: operate
  href: https://artifacts.apis.io/lastscanned-com/rate-limits/lastscanned-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lastscanned-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/conventions/lastscanned-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lastscanned-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/lastscanned-com/mcp/lastscanned-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lastscanned-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lastscanned-com/well-known/lastscanned-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lastscanned-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/lastscanned-com/integrations/lastscanned-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lastscanned-com-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://lastscanned.com/support
- group: other
  href: https://artifacts.apis.io/lastscanned-com/capabilities/lastscanned-com-capability-edges.yml
  title: lastscanned Business Capability Map
  type: X-CapabilityMap
  url: capabilities/lastscanned-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lastscanned-com/agentic-access/lastscanned-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lastscanned-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lastscanned-com/plans/lastscanned-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lastscanned-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/rules/lastscanned-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lastscanned-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/json-ld/lastscanned-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lastscanned-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lastscanned-com/vocabulary/lastscanned-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lastscanned-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lastscanned-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/asyncapi/lastscanned-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lastscanned-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/data-model/lastscanned-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lastscanned-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lastscanned-com/authentication/lastscanned-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lastscanned-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/errors/lastscanned-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lastscanned-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/conformance/lastscanned-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lastscanned-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lastscanned-com/llms/lastscanned-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lastscanned-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lastscanned-com/a2a/lastscanned-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lastscanned-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/lastscanned-com/hosts/lastscanned-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lastscanned-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lastscanned-com/vendors/lastscanned-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lastscanned-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lastscanned.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://lastscanned.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lastscanned.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.lastscanned.com/login
- group: auth
  href: https://artifacts.apis.io/lastscanned-com/security/lastscanned-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lastscanned-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lastscanned.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lastscanned.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lastscanned.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lastscanned.com
- group: commercial
  title: ''
  type: Pricing
  url: https://lastscanned.com/pricing
- group: commercial
  href: https://artifacts.apis.io/lastscanned-com/terms/lastscanned-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lastscanned-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lastscanned-com/privacy/lastscanned-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lastscanned-com-privacy-policy.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://lastscanned.com/apis.json
- group: company
  title: ''
  type: Blog
  url: https://lastscanned.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.lastscanned.com/login
created: '2026-10-29'
description: lastscanned is a unified package tracking, US shipping rates and US address verification API covering 1,087 carriers worldwide (USPS, UPS, FedEx, DHL, Canada Post, Royal Mail, Yanwen, 4PX, Cainiao, Maersk and more) with no carrier developer accounts or carrier OAuth. It returns a normalized status and full scan timeline synchronously, chains two-hop cross-border handoffs as one shipment, offers Watches with HMAC-signed webhooks, and serves a remote Streamable HTTP MCP server at mcp.lastscanned.com with OAuth 2.1, Bearer keys or a keyless daily trial. Keyless callers get 1 free lookup a day per IP and then pay per request through HTTP 402 Stripe MPP; plans run Free, Pro and Growth.
finops:
- has_sources: true
  method: derived
  name: lastscanned Finops
  primary_unit: subscription
  service_category: ''
  slug: lastscanned-com-finops
  template: false
image: https://lastscanned.com/opengraph-image.png?opengraph-image.34e8ufk3hu7w5.png
json_schemas:
- name: AddressValidateBatchRequest
  property_count: 2
  slug: lastscanned-com-address-validate-batch-request
- name: AddressValidateBatchResponse
  property_count: 3
  slug: lastscanned-com-address-validate-batch-response
- name: AddressValidateRequest
  property_count: 9
  slug: lastscanned-com-address-validate-request
- name: AddressValidateResponse
  property_count: 11
  slug: lastscanned-com-address-validate-response
- name: BatchEntry
  property_count: 3
  slug: lastscanned-com-batch-entry
- name: CarrierId
  property_count: 0
  slug: lastscanned-com-carrier-id
- name: Delivery
  property_count: 12
  slug: lastscanned-com-delivery
- name: KeySummary
  property_count: 4
  slug: lastscanned-com-key-summary
- name: Notice
  property_count: 0
  slug: lastscanned-com-notice
- name: RateResult
  property_count: 5
  slug: lastscanned-com-rate-result
- name: TrackingResult
  property_count: 14
  slug: lastscanned-com-tracking-result
- name: Watch
  property_count: 15
  slug: lastscanned-com-watch
- name: Webhook
  property_count: 3
  slug: lastscanned-com-webhook
jsonld:
- class_count: 11
  name: Lastscanned Com Context
  property_count: 42
  slug: lastscanned-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lastscanned.com requiring OAuth; 6 tools listed.
  name: lastscanned MCP server
  slug: lastscanned-mcp-server
modified: '2026-12-19'
name: lastscanned
nav: Providers
network: true
overview: 'lastscanned publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Tracking API, Rates API, Address Verification API, and 2 more. Tagged areas include Company, Tracking, Logistics, MCP, and Shipping.


  The lastscanned catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  lastscanned''s developer surface includes support, authentication, documentation, API reference, pricing, engineering blog, signup flow, and 32 more developer resources.'
plans:
- name: lastscanned Plans Pricing
  plan_count: 4
  slug: lastscanned-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: lastscanned Rate Limits
  slug: lastscanned-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: lastscanned API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 1
  slug: lastscanned-com-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.35
  coverage:
    artifact_dirs: 36
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.5
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 45.9
    discoverability: 81.7
    operational_transparency: 40.5
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lastscanned-com/lastscanned-com-2026-11-03T134657.png
security:
- kind: authentication
  name: lastscanned Authentication
  slug: lastscanned-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: lastscanned Domain Security
  slug: lastscanned-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: lastscanned-com-manage-keys
  slug: lastscanned-com-manage-keys
  url: https://artifacts.apis.io/lastscanned-com/skills/lastscanned-com-manage-keys.md
- name: lastscanned-com-set-webhook
  slug: lastscanned-com-set-webhook
  url: https://artifacts.apis.io/lastscanned-com/skills/lastscanned-com-set-webhook.md
slug: lastscanned-com
tags:
- Company
- Tracking
- Logistics
- MCP
- Shipping
- Package Tracking
- Address Verification
- Agentic Payments
website: https://lastscanned.com
---
