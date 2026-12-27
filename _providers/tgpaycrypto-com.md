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
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: TgPay Crypto Agentic Access
  operation_count: 35
  slug: tgpaycrypto-com-agentic-access
  summary_line: 35 operations · 16 acting
api_count: 1
apis:
- baseURL: https://app.tgpaycrypto.com/pay/api
  baseurl_source: declared
  description: App identity, balance, currencies, rates, stats.
  name: TgPay Crypto App API
  slug: tgpaycrypto-com-app-api
- baseURL: https://app.tgpaycrypto.com/pay/api
  baseurl_source: declared
  description: Claimable crypto checks funded from the app balance, including named recipient lists.
  name: TgPay Crypto Checks API
  slug: tgpaycrypto-com-checks-api
- baseURL: https://app.tgpaycrypto.com/pay/api
  baseurl_source: declared
  description: Exchange of the app balance between assets.
  name: TgPay Crypto Exchange API
  slug: tgpaycrypto-com-exchange-api
- baseURL: https://app.tgpaycrypto.com/pay/api
  baseurl_source: declared
  description: Payment requests and refunds.
  name: TgPay Crypto Invoices API
  slug: tgpaycrypto-com-invoices-api
- baseURL: https://app.tgpaycrypto.com/pay/api
  baseurl_source: declared
  description: Recurring billing — plans and subscriptions.
  name: TgPay Crypto Subscriptions API
  slug: tgpaycrypto-com-subscriptions-api
- baseURL: https://app.tgpaycrypto.com/pay/api
  baseurl_source: declared
  description: Payouts to Telegram users from the app balance.
  name: TgPay Crypto Transfers API
  slug: tgpaycrypto-com-transfers-api
- baseURL: https://app.tgpaycrypto.com/pay/api
  baseurl_source: declared
  description: Links that open a person's own Withdraw screen prefilled with the app's address.
  name: TgPay Crypto Withdrawal Links API
  slug: tgpaycrypto-com-withdrawal-links-api
- baseURL: https://app.tgpaycrypto.com/pay/api
  baseurl_source: declared
  description: On-chain withdrawals from the app balance to external addresses, their fees and saved addresses.
  name: TgPay Crypto Withdrawals API
  slug: tgpaycrypto-com-withdrawals-api
artifact_total: 25
asyncapis:
- description: ''
  name: Tgpaycrypto Com Webhooks
  slug: tgpaycrypto-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tgpaycrypto-com/capabilities/tgpaycrypto-com-capability-edges.yml
  title: TgPay Crypto Business Capability Map
  type: CapabilityMap
  url: capabilities/tgpaycrypto-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tgpaycrypto-com/agentic-access/tgpaycrypto-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tgpaycrypto-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/rules/tgpaycrypto-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tgpaycrypto-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/json-ld/tgpaycrypto-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tgpaycrypto-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/vocabulary/tgpaycrypto-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tgpaycrypto-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tgpaycrypto-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/asyncapi/tgpaycrypto-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tgpaycrypto-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/data-model/tgpaycrypto-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tgpaycrypto-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/conventions/tgpaycrypto-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tgpaycrypto-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/conventions/tgpaycrypto-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tgpaycrypto-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tgpaycrypto-com/authentication/tgpaycrypto-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tgpaycrypto-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/errors/tgpaycrypto-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tgpaycrypto-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tgpaycrypto-com/conformance/tgpaycrypto-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tgpaycrypto-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tgpaycrypto-com/llms/tgpaycrypto-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tgpaycrypto-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tgpaycrypto-com/hosts/tgpaycrypto-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tgpaycrypto-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tgpaycrypto-com/vendors/tgpaycrypto-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tgpaycrypto-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.tgpaycrypto.com/official-requests/
- group: auth
  href: https://artifacts.apis.io/tgpaycrypto-com/security/tgpaycrypto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tgpaycrypto-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tgpaycrypto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tgpaycrypto.com/en/api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tgpaycrypto.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tgpaycrypto.com/crypto-pay-openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tgpaycrypto.com/getting-started-as-a-developer/
- group: company
  title: ''
  type: Blog
  url: https://tgpaycrypto.com/en/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tgpaycrypto.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tgpaycrypto.com/en/privacy/
created: '2026-11-25'
description: TgPay Crypto is a custodial crypto wallet integrated within Telegram as a Mini App. Users can store, send, swap, and pay with cryptocurrencies directly in the Telegram chat without separate sign‑up or seed phrases. The service offers merchant APIs for invoices, subscriptions, checks, and payouts, supporting multiple networks and tokens, with optional PIN and biometric protection for transactions.
image: https://tgpaycrypto.com/og/en/index.png
json_schemas:
- name: AppInfo
  property_count: 11
  slug: tgpaycrypto-com-app-info
- name: CreateCheckRequest
  property_count: 13
  slug: tgpaycrypto-com-create-check-request
- name: CreateInvoiceRequest
  property_count: 22
  slug: tgpaycrypto-com-create-invoice-request
- name: Invoice
  property_count: 57
  slug: tgpaycrypto-com-invoice
- name: TransferRequest
  property_count: 9
  slug: tgpaycrypto-com-transfer-request
- name: Withdrawal
  property_count: 24
  slug: tgpaycrypto-com-withdrawal
jsonld:
- class_count: 40
  name: Tgpaycrypto Com Context
  property_count: 166
  slug: tgpaycrypto-com-context
layout: provider
modified: '2026-11-25'
name: TgPay Crypto
nav: Providers
network: true
overview: 'TgPay Crypto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including App API, Checks API, Exchange API, and 5 more. Tagged areas include Cryptocurrency, Wallets, Telegram, and Payments.


  The TgPay Crypto catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TgPay Crypto''s developer surface includes authentication, support, documentation, API reference, getting-started guide, engineering blog, and 20 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: TgPay Crypto API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 4
  slug: tgpaycrypto-com-rules
score:
  band: developing
  composite: 42.2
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
    base: 43.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.2
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TgPay Crypto Authentication
  slug: tgpaycrypto-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TgPay Crypto Domain Security
  slug: tgpaycrypto-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: tgpaycrypto-com-create-invoice-with-address
  slug: tgpaycrypto-com-create-invoice-with-address
  url: https://artifacts.apis.io/tgpaycrypto-com/skills/tgpaycrypto-com-create-invoice-with-address.md
- name: tgpaycrypto-com-create-subscription-plan
  slug: tgpaycrypto-com-create-subscription-plan
  url: https://artifacts.apis.io/tgpaycrypto-com/skills/tgpaycrypto-com-create-subscription-plan.md
- name: tgpaycrypto-com-manage-checks
  slug: tgpaycrypto-com-manage-checks
  url: https://artifacts.apis.io/tgpaycrypto-com/skills/tgpaycrypto-com-manage-checks.md
- name: tgpaycrypto-com-payout-to-telegram-user
  slug: tgpaycrypto-com-payout-to-telegram-user
  url: https://artifacts.apis.io/tgpaycrypto-com/skills/tgpaycrypto-com-payout-to-telegram-user.md
- name: tgpaycrypto-com-withdraw-funds
  slug: tgpaycrypto-com-withdraw-funds
  url: https://artifacts.apis.io/tgpaycrypto-com/skills/tgpaycrypto-com-withdraw-funds.md
slug: tgpaycrypto-com
tags:
- Cryptocurrency
- Wallets
- Telegram
- Payments
website: https://tgpaycrypto.com/
---
