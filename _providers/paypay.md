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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: PayPay Agentic Access
  operation_count: 10
  slug: paypay-agentic-access
  summary_line: 10 operations · 7 acting
api_count: 1
apis:
- baseURL: https://apigw.paypay.ne.jp
  baseurl_source: declared
  description: Everything involved in the payment life cycle
  name: PayPay Payment API
  slug: paypay-payment-api
- baseURL: https://apigw.paypay.ne.jp
  baseurl_source: declared
  description: The Payments API from PayPay — 1 operation(s) for payments.
  name: PayPay Payments API
  slug: paypay-payments-api
artifact_total: 11
asyncapis:
- description: ''
  name: Paypay Webhooks
  slug: paypay-webhooks
collections:
- collection_type: open
  name: Dynamic QR Payment API
  slug: open-paypay-payment-api
- collection_type: open
  name: Dynamic QR Payment Payments API
  slug: open-paypay-payments-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.paypay.ne.jp/feed/
- group: other
  href: https://artifacts.apis.io/paypay/capabilities/paypay-capability-edges.yml
  title: PayPay Business Capability Map
  type: CapabilityMap
  url: capabilities/paypay-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://paypay.ne.jp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.paypay.ne.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://www.paypay.ne.jp/opa/doc/v1.0/dynamicqrcode
- group: docs
  title: ''
  type: APIReference
  url: https://www.paypay.ne.jp/opa/doc/v1.0/dynamicqrcode
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.paypay.ne.jp/
- group: start
  title: ''
  type: SignUp
  url: https://developer.paypay.ne.jp/
- group: operate
  title: ''
  type: Support
  url: https://integration.paypay.ne.jp/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paypay
- group: docs
  href: https://artifacts.apis.io/paypay/openapi/_original/paypay-opa-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/paypay-opa-openapi-original.json
- group: other
  href: https://artifacts.apis.io/paypay/overlays/paypay-opa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paypay-opa-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/paypay/authentication/paypay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paypay-authentication.yml
- group: build
  href: https://artifacts.apis.io/paypay/packages/paypay-packages.yml
  title: ''
  type: Packages
  url: packages/paypay-packages.yml
- group: build
  href: https://artifacts.apis.io/paypay/packages/paypay-packages.yml
  title: ''
  type: SDKs
  url: packages/paypay-packages.yml
- group: design
  href: https://artifacts.apis.io/paypay/conventions/paypay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paypay-conventions.yml
- group: design
  href: https://artifacts.apis.io/paypay/conventions/paypay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paypay-conventions.yml
- group: design
  href: https://artifacts.apis.io/paypay/errors/paypay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paypay-problem-types.yml
- group: build
  href: https://artifacts.apis.io/paypay/errors/paypay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/paypay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/paypay/lifecycle/paypay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paypay-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/paypay/lifecycle/paypay-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/paypay-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/paypay/changelog/paypay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paypay-changelog.yml
- group: design
  href: https://artifacts.apis.io/paypay/data-model/paypay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paypay-data-model.yml
- group: design
  href: https://artifacts.apis.io/paypay/asyncapi/paypay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paypay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/paypay/mcp/paypay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paypay-mcp.yml
- group: design
  href: https://artifacts.apis.io/paypay/conformance/paypay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paypay-conformance.yml
- group: start
  href: https://artifacts.apis.io/paypay/sandbox/paypay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paypay-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/paypay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/paypay/llms/paypay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paypay-llms.txt
- group: auth
  href: https://artifacts.apis.io/paypay/security/paypay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paypay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/paypay/agentic-access/paypay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paypay-agentic-access.yml
created: '2026-07-17'
description: PayPay is Japan's largest QR/barcode mobile-payment network (a SoftBank / Yahoo Japan / Paytm joint venture) with tens of millions of users. Its Open Payment API (OPA v2) lets payment partners and merchants collect payments from PayPay wallet users through dynamic QR codes, web checkout (Web Cashier), app-invoke deep links, and a pre-authorize-and-capture flow. The REST API (base //apigw.paypay.ne.jp) is secured with HMAC-SHA256 request signatures, settles in JPY, sends transaction webhooks plus daily reconciliation files, and ships official Node, PHP, Python and Java SDKs under the github.com/paypay organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paypay.png
layout: provider
modified: '2026-10-06'
name: PayPay
nav: Providers
network: true
overview: 'PayPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Payment API and Payments API. Tagged areas include Company, Fintech, Payments, Mobile Payments, and QR Code Payments.


  The PayPay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PayPay''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, changelog, and 24 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: PayPay API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 7
  slug: paypay-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.68
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paypay/paypay-2026-08-07T191649.png
security:
- kind: authentication
  name: PayPay Authentication
  slug: paypay-authentication
  summary_line: http/hmac · 2 schemes
- kind: domain-security
  name: PayPay Domain Security
  slug: paypay-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: Collect a payment with a PayPay dynamic QR code
  slug: paypay-collect-qr-payment
  url: https://artifacts.apis.io/paypay/skills/paypay-collect-qr-payment.md
- name: Pre-authorize and capture a PayPay payment
  slug: paypay-preauth-capture
  url: https://artifacts.apis.io/paypay/skills/paypay-preauth-capture.md
slug: paypay
tags:
- Company
- Fintech
- Payments
- Mobile Payments
- QR Code Payments
- Digital Wallet
- Japan
- Merchant Payments
website: https://paypay.ne.jp
---
