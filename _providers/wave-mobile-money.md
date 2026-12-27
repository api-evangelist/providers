---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Hosted payment session API for accepting one-off payments from Wave wallet users. Create a checkout session, redirect the customer to the returned wave_launch_url, then receive a checkout.session.comp
  name: Wave Checkout API
  slug: wave-checkout-api
- description: Programmatic disbursement API for sending money from a business wallet to individual Wave wallets, identified by E.164 mobile number. Supports single payouts, payout batches (submit many at once and p
  name: Wave Payout API
  slug: wave-payout-api
- description: Read-side API for inspecting a business wallet's current balance and enumerating its transactions for accounting and reconciliation. GET /v1/balance returns the live wallet balance (optionally aggrega
  name: Wave Balance & Reconciliation API
  slug: wave-balance-reconciliation-api
- description: Sub-merchant management API for aggregators, payment service providers, and platforms that accept Wave payments on behalf of many downstream businesses. Full CRUD over aggregated merchant records — li
  name: Wave Aggregated Merchants API
  slug: wave-aggregated-merchants-api
- description: Outbound event delivery channel for asynchronously notifying merchant systems when state changes on the Wave platform. Events include checkout.session.completed, checkout.session.payment_failed, b2b.p
  name: Wave Webhooks
  slug: wave-webhooks
- baseURL: https://api.wave.com
  baseurl_source: declared
  description: Wave Mobile Money API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Wave Mobile Money API
  slug: wave-mobile-money-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/wave-mobile-money/rules/wave-mobile-money-rules.yml
  title: ''
  type: Spectral
  url: rules/wave-mobile-money-rules.yml
- group: design
  href: https://artifacts.apis.io/wave-mobile-money/json-ld/wave-mobile-money-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wave-mobile-money-context.jsonld
- group: design
  href: https://artifacts.apis.io/wave-mobile-money/vocabulary/wave-mobile-money-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wave-mobile-money-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wave-mobile-money/data-model/wave-mobile-money-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wave-mobile-money-data-model.yml
- group: design
  href: https://artifacts.apis.io/wave-mobile-money/conformance/wave-mobile-money-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wave-mobile-money-conformance.yml
- group: auth
  href: https://artifacts.apis.io/wave-mobile-money/well-known/wave-mobile-money-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wave-mobile-money-security.txt
- group: agent
  href: https://artifacts.apis.io/wave-mobile-money/well-known/wave-mobile-money-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wave-mobile-money-well-known.yml
- group: other
  href: https://artifacts.apis.io/wave-mobile-money/hosts/wave-mobile-money-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wave-mobile-money-hosts.yml
- group: build
  href: https://artifacts.apis.io/wave-mobile-money/integrations/wave-mobile-money-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wave-mobile-money-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wave.com/
- group: auth
  href: https://artifacts.apis.io/wave-mobile-money/security/wave-mobile-money-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wave-mobile-money-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wave-mobile-money/security/wave-mobile-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wave-mobile-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wave.com
- group: start
  title: ''
  type: Portal
  url: https://www.wave.com/en/
- group: start
  title: Wave for Business
  type: Portal
  url: https://business.wave.com/
- group: docs
  title: Wave Business API Reference
  type: Documentation
  url: https://docs.wave.com/business
- group: docs
  title: Wave Checkout API
  type: Documentation
  url: https://docs.wave.com/checkout
- group: docs
  title: Wave Payout API
  type: Documentation
  url: https://docs.wave.com/payout
- group: docs
  title: Wave Balance and Reconciliation API
  type: Documentation
  url: https://docs.wave.com/balance-api
- group: docs
  title: Wave Aggregated Merchants API
  type: Documentation
  url: https://docs.wave.com/aggregated-merchants
- group: docs
  title: Wave Webhooks
  type: Documentation
  url: https://docs.wave.com/webhook
- group: company
  title: ''
  type: About
  url: https://www.wave.com/en/about/
- group: company
  title: ''
  type: Careers
  url: https://www.wave.com/en/careers/
- group: company
  title: ''
  type: Blog
  url: https://www.wave.com/en/blog/
- group: company
  title: Wave Engineering Blog
  type: Blog
  url: https://wave.engineering/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wave.com/en/terms_and_conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wave.com/en/privacy/
- group: auth
  title: Responsible Disclosure
  type: Security
  url: https://www.wave.com/en/security/responsible_disclosure
- group: operate
  title: Complaints Policy
  type: Support
  url: https://www.wave.com/en/complaints-policy/
- group: other
  title: Wave Digital Finance
  type: Product
  url: https://www.wave.com/en/wdf/
- group: commercial
  title: 1% Send Fee, Free Deposit/Withdrawal
  type: Pricing
  url: https://www.wave.com/en/
- group: auth
  title: Bearer API Key with Optional HMAC-SHA256 Request Signing
  type: Authentication
  url: https://docs.wave.com/business
- group: operate
  title: HTTP 429 Returned on Excess Requests
  type: RateLimits
  url: https://docs.wave.com/business
- group: company
  title: ''
  type: CrunchBase
  url: https://www.crunchbase.com/organization/wave-mobile-money
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/wave
- group: company
  title: ''
  type: Twitter
  url: https://x.com/WaveSenegal
- group: other
  href: https://artifacts.apis.io/wave-mobile-money/privacy/wave-mobile-money-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wave-mobile-money-privacy-policy.yml
coverage:
  checked: '2026-12-21'
  detail: OpenAPI spec at https://api.wave.com/openapi.json returns 401 Unauthorized, requiring an auth header.
  evidence:
  - status: 401
    url: https://api.wave.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-24'
description: Wave is a Dakar, Senegal-headquartered mobile money company on a mission to "make Africa the first cashless continent." Founded by Drew Durbin and Lincoln Quirk (who previously built the Sendwave remittance service) and publicly launched in Senegal in 2018, Wave provides a smartphone- and agent-based wallet that lets users deposit and withdraw cash for free and send money domestically for a flat 1% fee — roughly 70% cheaper than the telco-led mobile money incumbents in the region. Wave operates today in Senegal, Côte d'Ivoire, Uganda, Mali, Burkina Faso, and The Gambia, working through a dense network of human agents alongside the Wave app and a separate Wave Business portal for merchants and enterprises. In September 2021, Wave raised a USD 200M Series A led by Sequoia Heritage, Founders Fund, Stripe, and Ribbit at a USD 1.7B valuation — the largest Series A ever raised on the African continent at the time. For developers, Wave exposes a tier-1 B2B platform via api.wave.com,
  documented at docs.wave.com, with Checkout (hosted payment sessions), Payout (single and batch disbursements, reversals, recipient verification), Balance & Reconciliation (wallet balance, transactions, refunds), Aggregated Merchants (sub-merchant management for aggregators and PSPs), and Webhooks with HMAC-SHA256 signing for asynchronous event delivery. API keys are scoped per-API, support IP allowlisting and optional request signing, and the platform enforces idempotency on POST mutations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wave-mobile-money.png
json_schemas:
- name: GetV1CheckoutSessionsIdResponse
  property_count: 16
  slug: wave-mobile-money-get-v1-checkout-sessions-id-response
- name: GetV1PayoutIdResponse
  property_count: 13
  slug: wave-mobile-money-get-v1-payout-id-response
- name: GetV1RemittancesExternalreferenceResponse
  property_count: 10
  slug: wave-mobile-money-get-v1-remittances-externalreference-response
- name: GetV1TransactionsResponse
  property_count: 3
  slug: wave-mobile-money-get-v1-transactions-response
- name: PostErrorRequest
  property_count: 3
  slug: wave-mobile-money-post-error-request
- name: PostSuccessRequest
  property_count: 3
  slug: wave-mobile-money-post-success-request
jsonld:
- class_count: 27
  name: Wave Mobile Money Context
  property_count: 50
  slug: wave-mobile-money-context
layout: provider
modified: '2026-05-24'
name: Wave Mobile Money
nav: Providers
network: true
overview: 'Wave Mobile Money is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile Money, Payments, Fintech, Financial Inclusion, and Africa.


  The Wave Mobile Money catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wave Mobile Money''s developer surface includes developer portal, documentation, engineering blog, support, pricing, authentication, and 31 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Wave Mobile Money API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: wave-mobile-money-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    base: 34.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.7
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 37.2
    discoverability: 82.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - burkina-faso
    - mali
    - senegal
    - uganda
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 22.6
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
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wave-mobile-money/wave-mobile-money-2026-06-20T201254.png
security:
- kind: domain-security
  name: Wave Mobile Money Domain Security
  slug: wave-mobile-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wave Mobile Money Vulnerability Disclosure
  slug: wave-mobile-money-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wave-mobile-money
tags:
- Mobile Money
- Payments
- Fintech
- Financial Inclusion
- Africa
- West Africa
- Senegal
- Cote d'Ivoire
- Uganda
- Mali
- Burkina Faso
- Wallets
- Disbursements
- Checkout
- Payouts
- Money Transfer
website: https://www.wave.com
---
