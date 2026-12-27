---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.externalintegration.payex.com
  baseurl_source: declared
  description: The Psp API from Swedbank Pay — 6 operation(s) for psp.
  name: Swedbank Pay Psp API
  phrasing_intents:
  - id: patch_psp_creditcard_payments_7e6cdfc3_1276_44e9_9992_7cf4419750e1
    intent: Abort a credit card payment
    question: How do I cancel a shopper's credit card payment before it settles?
  - id: get_psp_paymentorders_09ccd29a_7c4f_4752_9396_12100cbfecce_09ccd29a7c4f475293961
    intent: Check if a payment order was aborted
    question: Was a shopper's payment order actually aborted?
  - id: get_psp_paymentorders_7e6cdfc3_1276_44e9_9992_7cf4419750e1_payeeInfo
    intent: Get payee info for a payment order
    question: Which merchant account received the funds for a payment order?
  - id: get_psp_pspid_payments_7e6cdfc3_1276_44e9_9992_7cf4419750e1
    intent: Get metadata about an invoice payment
    question: What metadata is stored for an invoice payment?
  - id: post_psp_pspid_payments_7e6cdfc3_1276_44e9_9992_7cf4419750e1
    intent: Send metadata to an invoice payment
    question: Can I send metadata to an invoice payment?
  - id: get_psp_pspid_payments_7e6cdfc3_1276_44e9_9992_7cf4419750e1_aborted
    intent: Check if an invoice payment was aborted
    question: Has a shopper's invoice payment been aborted?
  - id: get_psp_pspid_payments_7e6cdfc3_1276_44e9_9992_7cf4419750e1_paid
    intent: Check if an invoice payment was paid
    question: Has a shopper's invoice payment been paid yet?
  phrasing_ops: 7
  slug: swedbank-pay-psp-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/swedbank-pay/rules/swedbank-pay-rules.yml
  title: ''
  type: Spectral
  url: rules/swedbank-pay-rules.yml
- group: start
  href: https://artifacts.apis.io/swedbank-pay/sandbox/swedbank-pay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/swedbank-pay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/swedbank-pay/conformance/swedbank-pay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swedbank-pay-conformance.yml
- group: auth
  href: https://artifacts.apis.io/swedbank-pay/well-known/swedbank-pay-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swedbank-pay-status-security.txt
- group: agent
  href: https://artifacts.apis.io/swedbank-pay/well-known/swedbank-pay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swedbank-pay-well-known.yml
- group: other
  href: https://artifacts.apis.io/swedbank-pay/hosts/swedbank-pay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swedbank-pay-hosts.yml
- group: other
  href: https://artifacts.apis.io/swedbank-pay/vendors/swedbank-pay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swedbank-pay-vendors.yml
- group: build
  href: https://artifacts.apis.io/swedbank-pay/packages/swedbank-pay-packages.yml
  title: ''
  type: SDKs
  url: packages/swedbank-pay-packages.yml
- group: build
  href: https://artifacts.apis.io/swedbank-pay/packages/swedbank-pay-packages.yml
  title: ''
  type: Packages
  url: packages/swedbank-pay-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.swedbankpay.com/checkout-v3/features/customize-ui/tos/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.swedbankpay.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.swedbankpay.com/old-implementations/checkout-v2/technical-reference/prices/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.swedbankpay.com/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.swedbankpay.com/checkout-v3/get-started/setup/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SwedbankPay
- group: auth
  href: https://artifacts.apis.io/swedbank-pay/security/swedbank-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swedbank-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swedbankpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.swedbankpay.com/
- group: operate
  title: ''
  type: Support
  url: https://www.swedbankpay.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.swedbankpay.com/newsroom
coverage:
  checked: '2026-10-15'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.swedbankpay.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: Swedbank Pay provides a comprehensive, end‑to‑end payment platform for merchants and developers across Sweden and the Nordics. It offers in‑store, online, and acquiring solutions, along with a developer portal, sandbox environment, and extensive documentation to integrate payments, recurring billing, and tokenisation into web, mobile, and POS applications.
layout: provider
modified: '2026-10-14'
name: Swedbank Pay
nav: Providers
network: true
overview: 'Swedbank Pay is listed with 1 API on the [APIs.io](https://apis.io/) network: Psp API. Tagged areas include Company, Payments, Fintech, and Nordic.


  The Swedbank Pay catalog on APIs.io includes 1 Spectral governance ruleset.


  Swedbank Pay''s developer surface includes sandbox, pricing, changelog, getting-started guide, documentation, support, engineering blog, and 13 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Swedbank Pay API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: swedbank-pay-rules
score:
  band: thin
  composite: 27.8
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
    base: 29.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 13.1
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 27.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/swedbank-pay/swedbank-pay-2026-11-03T144150.png
security:
- kind: domain-security
  name: Swedbank Pay Domain Security
  slug: swedbank-pay-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: swedbank-pay
tags:
- Company
- Payments
- Fintech
- Nordic
website: https://swedbankpay.com/
---
