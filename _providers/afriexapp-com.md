---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Afriex Agentic Access
  operation_count: 53
  slug: afriexapp-com-agentic-access
  summary_line: 53 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: View your business wallet balances.
  name: Afriex Balance API
  slug: afriexapp-com-balance-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Create hosted checkout sessions.
  name: Afriex Checkout Sessions API
  slug: afriexapp-com-checkout-sessions-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Create and manage your customers.
  name: Afriex Customers API
  slug: afriexapp-com-customers-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Create, list and withdraw marketplace orders.
  name: Afriex Marketplace API
  slug: afriexapp-com-marketplace-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Generate presigned URLs for secure file uploads.
  name: Afriex Media API
  slug: afriexapp-com-media-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Manage payment batches, their recipients and their runs. Where payload signing is enabled for your business, sign the JSON of the request body for POST and PATCH routes that take one. For GET routes w
  name: Afriex Payment Batches API
  slug: afriexapp-com-payment-batches-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Register and resolve customer payout and collection methods.
  name: Afriex Payment Methods API
  slug: afriexapp-com-payment-methods-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Fetch real-time exchange rates.
  name: Afriex Rates API
  slug: afriexapp-com-rates-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: 'Sandbox-only endpoints for testing: top up your balance, complete a transaction, pay into a virtual account, and send yourself a webhook.'
  name: Afriex Sandbox helpers API
  slug: afriexapp-com-sandbox-helpers-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Register your business as an SME so its virtual accounts are issued under its own legal entity.
  name: Afriex SME Registration API
  slug: afriexapp-com-sme-registration-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Create and track deposits, withdrawals, and swaps.
  name: Afriex Transactions API
  slug: afriexapp-com-transactions-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Webhook event payloads.
  name: Afriex Webhooks API
  slug: afriexapp-com-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Afriexapp Com Webhooks
  slug: afriexapp-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/afriexapp-com/agentic-access/afriexapp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/afriexapp-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/afriexapp-com/rate-limits/afriexapp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/afriexapp-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/afriexapp-com/rules/afriexapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/afriexapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/afriexapp-com/json-ld/afriexapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/afriexapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/afriexapp-com/vocabulary/afriexapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/afriexapp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/afriexapp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/afriexapp-com/asyncapi/afriexapp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/afriexapp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/afriexapp-com/data-model/afriexapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/afriexapp-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/afriexapp-com/changelog/afriexapp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/afriexapp-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/afriexapp-com/conventions/afriexapp-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/afriexapp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/afriexapp-com/conventions/afriexapp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/afriexapp-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/afriexapp-com/sandbox/afriexapp-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/afriexapp-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/afriexapp-com/authentication/afriexapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/afriexapp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/afriexapp-com/errors/afriexapp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/afriexapp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/afriexapp-com/conformance/afriexapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/afriexapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/afriexapp-com/llms/afriexapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afriexapp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/afriexapp-com/a2a/afriexapp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/afriexapp-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/afriexapp-com/hosts/afriexapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/afriexapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/afriexapp-com/vendors/afriexapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/afriexapp-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/afriexapp-com/packages/afriexapp-com-packages.yml
  title: ''
  type: SDKs
  url: packages/afriexapp-com-packages.yml
- group: build
  href: https://artifacts.apis.io/afriexapp-com/packages/afriexapp-com-packages.yml
  title: ''
  type: Packages
  url: packages/afriexapp-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.afriex.com/terms-and-condition
- group: operate
  title: ''
  type: Support
  url: https://www.afriex.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afriex.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.afriex.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.afriex.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.afriex.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.afriex.com/
- group: auth
  href: https://artifacts.apis.io/afriexapp-com/security/afriexapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afriexapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.afriexapp.com
created: '2026-12-06'
description: Afriex provides a global payments infrastructure that enables businesses to collect, hold, convert, and move money across Africa and the world. Their platform offers local accounts, FX, payouts, and collections, targeting enterprises seeking seamless cross‑border financial operations. Afriex’s API‑first approach allows developers to integrate payments, manage accounts, and automate currency conversions, supporting a range of use‑cases from payroll to e‑commerce. The service emphasizes security, compliance, and scalability for high‑volume transactions.
image: https://cdn.prod.website-files.com/62ce94ab2b9c3a3597a7acd4/62f26e44523cfa8d7d76823e_Website%20Open%20Graph.webp
json_schemas:
- name: MarketPlaceOrder
  property_count: 13
  slug: afriexapp-com-market-place-order
- name: PaymentMethodInstitution
  property_count: 12
  slug: afriexapp-com-payment-method-institution
- name: PaymentMethodRecipient
  property_count: 14
  slug: afriexapp-com-payment-method-recipient
- name: PaymentMethod
  property_count: 25
  slug: afriexapp-com-payment-method
- name: SmeRegistrationSubmitData
  property_count: 11
  slug: afriexapp-com-sme-registration-submit-data
- name: Transaction
  property_count: 18
  slug: afriexapp-com-transaction
jsonld:
- class_count: 34
  name: Afriexapp Com Context
  property_count: 123
  slug: afriexapp-com-context
layout: provider
modified: '2026-12-06'
name: Afriex
nav: Providers
network: true
overview: 'Afriex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Balance API, Checkout Sessions API, Customers API, and 9 more. Tagged areas include Payments, Cross-border Transfers, FX Management, Local Bank Accounts, and Programmable Payouts.


  The Afriex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Afriex''s developer surface includes changelog, sandbox, authentication, support, engineering blog, getting-started guide, API reference, and 23 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 3
  name: Afriex Rate Limits
  slug: afriexapp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Afriex API Rules
  rule_count: 74
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 12
  slug: afriexapp-com-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.13
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/afriexapp-com/afriexapp-com-2026-12-08T091500.png
security:
- kind: authentication
  name: Afriex Authentication
  slug: afriexapp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Afriex Domain Security
  slug: afriexapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: afriexapp-com-create-and-authorize-transaction
  slug: afriexapp-com-create-and-authorize-transaction
  url: https://artifacts.apis.io/afriexapp-com/skills/afriexapp-com-create-and-authorize-transaction.md
- name: afriexapp-com-create-and-execute-payment-batch
  slug: afriexapp-com-create-and-execute-payment-batch
  url: https://artifacts.apis.io/afriexapp-com/skills/afriexapp-com-create-and-execute-payment-batch.md
- name: afriexapp-com-create-and-verify-customer
  slug: afriexapp-com-create-and-verify-customer
  url: https://artifacts.apis.io/afriexapp-com/skills/afriexapp-com-create-and-verify-customer.md
- name: afriexapp-com-create-payment-method
  slug: afriexapp-com-create-payment-method
  url: https://artifacts.apis.io/afriexapp-com/skills/afriexapp-com-create-payment-method.md
- name: afriexapp-com-marketplace-create-and-view-order
  slug: afriexapp-com-marketplace-create-and-view-order
  url: https://artifacts.apis.io/afriexapp-com/skills/afriexapp-com-marketplace-create-and-view-order.md
slug: afriexapp-com
tags:
- Payments
- Cross-border Transfers
- FX Management
- Local Bank Accounts
- Programmable Payouts
- Fintech Infrastructure
website: https://www.afriexapp.com
---
