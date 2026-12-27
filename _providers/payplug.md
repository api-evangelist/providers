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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.payplug.com
  baseurl_source: declared
  description: The Cards API from PayPlug — 1 operation(s) for cards.
  name: PayPlug Cards API
  phrasing_intents:
  - id: delete_v1_cards_card_kFVrvXm2kYlZVmgk2sk1m9
    intent: Remove a saved card
    question: How do I delete a card I saved for a customer?
  phrasing_ops: 1
  slug: payplug-cards-api
- baseURL: https://api.payplug.com
  baseurl_source: declared
  description: The Installment Plans API from PayPlug — 1 operation(s) for installment plans.
  name: PayPlug Installment Plans API
  phrasing_intents:
  - id: get_v1_installment_plans_installmentPlanId
    intent: Get an installment plan
    question: What are the details of a specific installment plan?
  - id: patch_v1_installment_plans_installmentPlanId
    intent: Update an installment plan
    question: Can I change the metadata on an installment plan?
  phrasing_ops: 2
  slug: payplug-installment-plans-api
- baseURL: https://api.payplug.com
  baseurl_source: declared
  description: The Payments API from PayPlug — 4 operation(s) for payments.
  name: PayPlug Payments API
  phrasing_intents:
  - id: get_v1_payments
    intent: List all payments
    question: Which payments have been made through PayPlug?
  - id: get_v1_payments_paymentId
    intent: Retrieve a payment
    question: What are the details of one payment?
  - id: patch_v1_payments_paymentId
    intent: Update a payment's metadata
    question: Can I add custom metadata to a payment?
  - id: get_v1_payments_paymentId_refunds
    intent: List refunds on a payment
    question: Which refunds have been issued against a payment?
  - id: post_v1_payments_paymentId_refunds
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: get_v1_payments_paymentId_refunds_refundId
    intent: Retrieve a refund
    question: What are the details of a refund?
  phrasing_ops: 6
  slug: payplug-payments-api
- baseURL: https://api.payplug.com
  baseurl_source: declared
  description: The PayPlug API API from PayPlug — 2 operation(s) for payplug api.
  name: PayPlug PayPlug API
  phrasing_intents:
  - id: get
    intent: Get the PayPlug API root
    question: What does the PayPlug API root return?
  - id: post_v1_v1id
    intent: Create an installment plan
    question: How do I set up a subscription with PayPlug?
  phrasing_ops: 2
  slug: payplug-payplug-api-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/payplug/capabilities/payplug-capability-edges.yml
  title: PayPlug Business Capability Map
  type: CapabilityMap
  url: capabilities/payplug-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/payplug/rules/payplug-rules.yml
  title: ''
  type: Spectral
  url: rules/payplug-rules.yml
- group: design
  href: https://artifacts.apis.io/payplug/json-ld/payplug-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payplug-context.jsonld
- group: design
  href: https://artifacts.apis.io/payplug/vocabulary/payplug-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payplug-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/payplug/data-model/payplug-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payplug-data-model.yml
- group: operate
  href: https://artifacts.apis.io/payplug/changelog/payplug-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/payplug-changelog.yml
- group: design
  href: https://artifacts.apis.io/payplug/lifecycle/payplug-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payplug-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/payplug/conformance/payplug-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payplug-conformance.yml
- group: auth
  href: https://artifacts.apis.io/payplug/well-known/payplug-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payplug-status-security.txt
- group: agent
  href: https://artifacts.apis.io/payplug/well-known/payplug-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payplug-well-known.yml
- group: other
  href: https://artifacts.apis.io/payplug/hosts/payplug-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payplug-hosts.yml
- group: other
  href: https://artifacts.apis.io/payplug/vendors/payplug-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payplug-vendors.yml
- group: build
  href: https://artifacts.apis.io/payplug/packages/payplug-packages.yml
  title: ''
  type: SDKs
  url: packages/payplug-packages.yml
- group: build
  href: https://artifacts.apis.io/payplug/packages/payplug-packages.yml
  title: ''
  type: Packages
  url: packages/payplug-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.payplug.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.payplug.com/hc/fr
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payplug.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payplug.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.payplug.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.payplug.com/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.payplug.com/
- group: company
  title: ''
  type: Blog
  url: https://www.payplug.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.payplug.com/api/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payplug.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payplug
- group: auth
  href: https://artifacts.apis.io/payplug/security/payplug-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payplug-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.payplug.com
- group: commercial
  href: https://artifacts.apis.io/payplug/terms/payplug-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payplug-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payplug/privacy/payplug-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payplug-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/payplug/data-license/payplug-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/payplug-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: Documentation at https://docs.payplug.com/api/ provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.payplug.com/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: 'PayPlug is a company surfaced via the API Evangelist harvest backlog (source: tag-qc) and added to the network as a stub for full-pipeline profiling.'
image: https://www.payplug.com/wp-content/uploads/2023/02/visuel-payplug-1024x536-1.jpg
json_schemas:
- name: GetV1InstallmentPlansInstallmentplanidResponse
  property_count: 3
  slug: payplug-get-v1-installment-plans-installmentplanid-response
- name: GetV1PaymentsPaymentidRefundsRefundidResponse
  property_count: 3
  slug: payplug-get-v1-payments-paymentid-refunds-refundid-response
- name: GetV1PaymentsPaymentidResponse
  property_count: 9
  slug: payplug-get-v1-payments-paymentid-response
- name: PostV1PaymentsPaymentidRefundsResponse
  property_count: 3
  slug: payplug-post-v1-payments-paymentid-refunds-response
- name: PostV1V1IdRequest
  property_count: 9
  slug: payplug-post-v1-v1-id-request
- name: PostV1V1IdResponse
  property_count: 24
  slug: payplug-post-v1-v1-id-response
jsonld:
- class_count: 12
  name: Payplug Context
  property_count: 28
  slug: payplug-context
layout: provider
modified: '2026-10-14'
name: PayPlug
nav: Providers
network: true
overview: 'PayPlug is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Cards API, Installment Plans API, Payments API, and 1 more. Tagged areas include Company.


  The PayPlug catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PayPlug''s developer surface includes changelog, support, pricing, engineering blog, getting-started guide, documentation, and 24 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: PayPlug API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: payplug-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.42
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 29.4
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 42.9
  previous_composite: 38.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payplug/payplug-2026-11-03T141031.png
security:
- kind: domain-security
  name: PayPlug Domain Security
  slug: payplug-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: payplug
tags:
- Company
website: https://www.payplug.com
---
