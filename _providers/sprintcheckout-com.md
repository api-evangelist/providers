---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sprintcheckout.com
  baseurl_source: declared
  description: 'Sprintcheckout API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Sprintcheckout API
  slug: sprintcheckout-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/sprintcheckout-com/capabilities/sprintcheckout-com-capability-edges.yml
  title: Sprintcheckout Business Capability Map
  type: CapabilityMap
  url: capabilities/sprintcheckout-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sprintcheckout-com/rules/sprintcheckout-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sprintcheckout-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sprintcheckout-com/json-ld/sprintcheckout-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sprintcheckout-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sprintcheckout-com/vocabulary/sprintcheckout-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sprintcheckout-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sprintcheckout-com/data-model/sprintcheckout-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sprintcheckout-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sprintcheckout-com/authentication/sprintcheckout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sprintcheckout-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sprintcheckout-com/conformance/sprintcheckout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sprintcheckout-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sprintcheckout-com/llms/sprintcheckout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sprintcheckout-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sprintcheckout-com/a2a/sprintcheckout-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sprintcheckout-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sprintcheckout-com/well-known/sprintcheckout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sprintcheckout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sprintcheckout-com/hosts/sprintcheckout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sprintcheckout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sprintcheckout-com/vendors/sprintcheckout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sprintcheckout-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprintcheckout.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprintcheckout.com/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://sprintcheckout.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sprintcheckout.com/api-reference/sessions/quickstart
- group: auth
  href: https://artifacts.apis.io/sprintcheckout-com/security/sprintcheckout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprintcheckout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprintcheckout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sprintcheckout.com/
coverage:
  checked: '2026-11-25'
  detail: Documentation is provided as markdown pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.sprintcheckout.com/api-reference/sessions/quickstart.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sprintcheckout provides digital dollar payments for businesses, allowing them to get paid in stablecoins like USDT and USDC with zero fees. Their platform offers QR code payments, instant liquidity, automated accounting, and integration via a simple API, targeting physical stores, e‑commerce, services, and freelancers. The solution emphasizes no‑bank, no‑paperwork, and AI‑agent payments, aiming to reduce friction and improve conversion for crypto‑based transactions.
image: https://sprintcheckout.com/assets/hero_background.png
json_schemas:
- name: GetApiCheckoutV2PaymentSessionResponse
  property_count: 2
  slug: sprintcheckout-com-get-api-checkout-v2-payment-session-response
- name: GetCheckoutV2OrdersReceiptPublicorderidResponse
  property_count: 1
  slug: sprintcheckout-com-get-checkout-v2-orders-receipt-publicorderid-response
- name: GetCheckoutV2X402SessionA7Xk9Mq2PrResponse
  property_count: 4
  slug: sprintcheckout-com-get-checkout-v2-x402-session-a7-xk9-mq2-pr-response
- name: PostApiCheckoutV2PaymentSessionResponse
  property_count: 2
  slug: sprintcheckout-com-post-api-checkout-v2-payment-session-response
- name: PostCheckoutV2PaymentSessionRequest
  property_count: 4
  slug: sprintcheckout-com-post-checkout-v2-payment-session-request
- name: PostMcpRequest
  property_count: 3
  slug: sprintcheckout-com-post-mcp-request
jsonld:
- class_count: 7
  name: Sprintcheckout Com Context
  property_count: 13
  slug: sprintcheckout-com-context
layout: provider
modified: '2026-11-25'
name: Sprintcheckout
nav: Providers
network: true
overview: 'Sprintcheckout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Cryptocurrency, Stablecoins, and QR Payments.


  The Sprintcheckout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sprintcheckout''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Sprintcheckout API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: sprintcheckout-com-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 26.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sprintcheckout Authentication
  slug: sprintcheckout-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sprintcheckout Domain Security
  slug: sprintcheckout-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sprintcheckout-com
tags:
- Payments
- Cryptocurrency
- Stablecoins
- QR Payments
website: https://sprintcheckout.com/
---
