---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    openapi_examples: verified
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Ontop Agentic Access
  operation_count: 27
  slug: ontop-agentic-access
  summary_line: 27 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.stg.getontop.com
  baseurl_source: declared
  description: Get the access token used by every other endpoint.
  name: Ontop Authentication API
  slug: ontop-authentication-api
- baseURL: https://api.demo.getontop.com
  baseurl_source: declared
  description: The Client Wallet API from Ontop, for client wallet.
  name: Ontop Client Wallet API
  slug: ontop-client-wallet-api
- baseURL: https://api.stg.getontop.com
  baseurl_source: declared
  description: Invoices issued for your payments, one by one or in bulk.
  name: Ontop Invoices API
  slug: ontop-invoices-api
- baseURL: https://api.stg.getontop.com
  baseurl_source: declared
  description: Your prepaid balance and its transaction history (top-ups, payments and withdrawals).
  name: Ontop Ontop Balance API
  slug: ontop-ontop-balance-api
- baseURL: https://api.demo.getontop.com
  baseurl_source: declared
  description: The Paylist API from Ontop, for paylist.
  name: Ontop Paylist API
  slug: ontop-paylist-api
- baseURL: https://api.stg.getontop.com
  baseurl_source: declared
  description: Payment records, one per payment you made, with the bills and invoices each one covered.
  name: Ontop Payments API
  slug: ontop-payments-api
- baseURL: https://api.demo.getontop.com
  baseurl_source: declared
  description: The Webhooks API from Ontop, for webhooks.
  name: Ontop Webhooks API
  slug: ontop-webhooks-api
- baseURL: https://api.demo.getontop.com
  baseurl_source: declared
  description: The Worker API from Ontop, for worker.
  name: Ontop Worker API
  slug: ontop-worker-api
artifact_total: 27
asyncapis:
- description: ''
  name: Ontop Webhooks Catalog
  slug: ontop-webhooks-catalog
common:
- group: agent
  href: https://artifacts.apis.io/ontop/agentic-access/ontop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ontop-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ontop/plans/ontop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ontop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ontop/rules/ontop-rules.yml
  title: ''
  type: Spectral
  url: rules/ontop-rules.yml
- group: design
  href: https://artifacts.apis.io/ontop/json-ld/ontop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ontop-context.jsonld
- group: design
  href: https://artifacts.apis.io/ontop/vocabulary/ontop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ontop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ontop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ontop/asyncapi/ontop-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/ontop-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/ontop/data-model/ontop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ontop-data-model.yml
- group: design
  href: https://artifacts.apis.io/ontop/conventions/ontop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ontop-conventions.yml
- group: design
  href: https://artifacts.apis.io/ontop/conventions/ontop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ontop-conventions.yml
- group: start
  href: https://artifacts.apis.io/ontop/sandbox/ontop-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ontop-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ontop/security/ontop-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ontop-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getontop.com/legal-submit-vulnerability-report
- group: auth
  href: https://artifacts.apis.io/ontop/security/ontop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ontop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ontop/authentication/ontop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ontop-authentication.yml
- group: operate
  href: https://artifacts.apis.io/ontop/lifecycle/ontop-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ontop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ontop/lifecycle/ontop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ontop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ontop/errors/ontop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ontop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ontop/conformance/ontop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ontop/llms/ontop-v2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ontop-v2-llms.txt
- group: agent
  href: https://artifacts.apis.io/ontop/llms/ontop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ontop-llms.txt
- group: other
  href: https://artifacts.apis.io/ontop/hosts/ontop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ontop-hosts.yml
- group: build
  href: https://artifacts.apis.io/ontop/integrations/ontop-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ontop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ontop/vendors/ontop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ontop-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getontop.com/
- group: auth
  href: https://artifacts.apis.io/ontop/security/ontop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getontop.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.getontop.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.getontop.com/reference
- group: docs
  title: ''
  type: Documentation
  url: https://www.getontop.com/api
- group: company
  title: ''
  type: Blog
  url: https://www.getontop.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.getontop.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getontop.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getontop.com/policy/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getontop.com/policy/client-general-terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.getontop.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ontop.privacy.saymine.io/Ontop-privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.getontop.com/policy/privacy-policy
created: '2026-12-23'
description: 'Ontop is a global contractor hiring and payments platform: companies hire, contract and pay independent contractors in 150+ countries, acting as contractor of record, while workers receive payouts into an Ontop Global Account with a card and wallet. Its developer portal at developer.getontop.com publishes the Ontop Reports API (balance activity, payments and invoice downloads) and a 2.0.0-alpha ONTOP API for inviting workers, checking the client wallet, sending batch paylists and subscribing to payment, KYC and top-up webhooks. A read-only MCP Server is offered as a pilot. Backed by Y Combinator.'
image: https://cdn.prod.website-files.com/61d30e8161ba278f7d77b818/69e0f61e820356ebc86a7eec_Group%201321316300.png?4362984378
json_schemas:
- name: BalanceTransaction
  property_count: 10
  slug: ontop-balance-transaction
- name: InvoiceItemPage
  property_count: 6
  slug: ontop-invoice-item-page
- name: LoginRequest
  property_count: 7
  slug: ontop-login-request
- name: LoginResponse
  property_count: 5
  slug: ontop-login-response
- name: PaymentRecordDetail
  property_count: 31
  slug: ontop-payment-record-detail
- name: PrepaidBalance
  property_count: 2
  slug: ontop-prepaid-balance
jsonld:
- class_count: 14
  name: Ontop Context
  property_count: 84
  slug: ontop-context
layout: provider
modified: '2026-12-23'
name: Ontop
nav: Providers
network: true
overview: 'Ontop publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Client Wallet API, Invoices API, and 5 more. Tagged areas include Company, Payroll, Contractor Payments, Payouts, and Global Workforce.


  The Ontop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ontop''s developer surface includes sandbox, authentication, API reference, documentation, engineering blog, pricing, support, and 31 more developer resources.'
plans:
- name: Ontop Plans Pricing
  plan_count: 1
  slug: ontop-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Ontop Rate Limits
  slug: ontop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Ontop API Rules
  rule_count: 40
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 6
  slug: ontop-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.8
      facet: regulatory
      mean: 18.8
      score: 44.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 38.1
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
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ontop Authentication
  slug: ontop-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ontop Domain Security
  slug: ontop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ontop Vulnerability Disclosure
  slug: ontop-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Ontop Trust Center
  slug: ontop-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: ontop-balance-activity
  slug: ontop-balance-activity
  url: https://artifacts.apis.io/ontop/skills/ontop-balance-activity.md
- name: ontop-download-invoices
  slug: ontop-download-invoices
  url: https://artifacts.apis.io/ontop/skills/ontop-download-invoices.md
- name: ontop-reconcile-payments
  slug: ontop-reconcile-payments
  url: https://artifacts.apis.io/ontop/skills/ontop-reconcile-payments.md
slug: ontop
tags:
- Company
- Payroll
- Contractor Payments
- Payouts
- Global Workforce
- Fintech
- Invoices
- Webhook
website: https://www.getontop.com/
---
