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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: PagBank Agentic Access
  operation_count: 47
  slug: pagbank-agentic-access
  summary_line: 47 operations · 27 acting · 1 human-in-the-loop
api_count: 12
apis:
- description: Dedicated API for PIX instant payment infrastructure in Brazil. Supports immediate charge creation via QR codes, payment receipt confirmation, and real-time notifications for PIX transactions.
  name: PagBank PIX API
  slug: pagbank-pix-api
- description: Subscription billing API for managing recurring charges. Handles subscription creation, billing cycles, payment method updates, and recurring payment indicators for installment plans.
  name: PagBank Recurring Payments API
  slug: pagbank-recurring-payments-api
- description: Boleto Bancário issuance and collection. Generates a printable / scannable boleto tied to an Order, with status callbacks once the buyer pays at a bank, lottery house, or via internet banking.
  name: PagBank Boleto API
  slug: boleto
- description: Payment-division (split) settlement for marketplaces and platforms. Splits a single charge across multiple receivers (with optional custody / release control) so each seller is settled directly by Pag
  name: PagBank Marketplace / Split API
  slug: split
- description: Electronic Data Interchange surface for downloading transaction and settlement statements for reconciliation — a structured replacement for manual CSV/PDF statement processing.
  name: PagBank EDI API
  slug: edi
- description: Issues digital certificates for mTLS authentication, layered on top of bearer-token auth for higher-trust integrations and sensitive payouts / Pix Bacen flows.
  name: PagBank Digital Certificate (mTLS) API
  slug: certificates
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Accounts API from PagBank — 2 operation(s) for accounts.
  name: PagBank Accounts API
  slug: pagbank-accounts-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Charges API from PagBank — 4 operation(s) for charges.
  name: PagBank Charges API
  slug: pagbank-charges-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Checkout API from PagBank — 4 operation(s) for checkout.
  name: PagBank Checkout API
  slug: pagbank-checkout-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Connect API from PagBank — 6 operation(s) for connect.
  name: PagBank Connect API
  slug: pagbank-connect-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Coupons API from PagBank — 2 operation(s) for coupons.
  name: PagBank Coupons API
  slug: pagbank-coupons-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Invoices API from PagBank — 2 operation(s) for invoices.
  name: PagBank Invoices API
  slug: pagbank-invoices-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Orders API from PagBank — 2 operation(s) for orders.
  name: PagBank Orders API
  slug: pagbank-orders-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Plans API from PagBank — 4 operation(s) for plans.
  name: PagBank Plans API
  slug: pagbank-plans-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Public Keys API from PagBank — 2 operation(s) for public keys.
  name: PagBank Public Keys API
  slug: pagbank-public-keys-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Refunds API from PagBank — 2 operation(s) for refunds.
  name: PagBank Refunds API
  slug: pagbank-refunds-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Subscribers API from PagBank — 3 operation(s) for subscribers.
  name: PagBank Subscribers API
  slug: pagbank-subscribers-api
- baseURL: https://api.pagseguro.com
  baseurl_source: declared
  description: The Subscriptions API from PagBank — 5 operation(s) for subscriptions.
  name: PagBank Subscriptions API
  slug: pagbank-subscriptions-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/pagbank/agentic-access/pagbank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagbank-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pagbank/rules/pagbank-rules.yml
  title: ''
  type: Spectral
  url: rules/pagbank-rules.yml
- group: design
  href: https://artifacts.apis.io/pagbank/vocabulary/pagbank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagbank-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pagbank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagbank/conformance/pagbank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagbank-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagbank/llms/pagbank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagbank-llms.txt
- group: agent
  href: https://artifacts.apis.io/pagbank/well-known/pagbank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagbank-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagbank/hosts/pagbank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagbank-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagbank/vendors/pagbank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagbank-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://acesso.pagbank.com.br/sandbox
- group: auth
  href: https://artifacts.apis.io/pagbank/authentication/pagbank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagbank-authentication.yml
- group: other
  href: https://artifacts.apis.io/pagbank/capabilities/pagbank-capability-edges.yml
  title: PagBank Business Capability Map
  type: CapabilityMap
  url: capabilities/pagbank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/pagbank/security/pagbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagbank.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pagbank.com.br/docs/apis-pagbank
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.pagbank.com.br/docs/primeiros-passos
- group: docs
  title: ''
  type: APIReference
  url: https://developer.pagbank.com.br/reference/introducao
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/pagseguro/
- group: company
  title: ''
  type: Blog
  url: https://developer.pagbank.com.br/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://pagbank.com.br/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pagbank.com.br/
- group: other
  title: ''
  type: X
  url: https://twitter.com/PagBank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pagbank
- group: commercial
  href: https://artifacts.apis.io/pagbank/plans/pagbank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagbank-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/pagbank/finops/pagbank-finops.yml
  title: ''
  type: FinOps
  url: finops/pagbank-finops.yml
coverage:
  checked: '2026-12-10'
  detail: Developer portal returns HTTP 429 for OpenAPI spec requests, indicating authentication is required to access the contract.
  evidence:
  - status: 429
    url: https://developer.pagbank.com.br/openapi.json
  - status: 429
    url: https://developer.pagbank.com.br/openapi.yaml
  reason: auth-required
  state: gated
created: '2026-06-13'
description: PagBank (formerly PagSeguro) is a Brazilian digital bank and payment platform operated by PagoSeguro Internet Instituição de Pagamento S/A, a subsidiary of Universo Online (UOL). It provides REST APIs for Pix instant transfers, credit and debit card processing, e-commerce checkout, boleto bancário, recurring payments, POS terminal integration, and financial account management. PagBank serves e-commerce merchants, SaaS platforms, and marketplaces across Brazil and supports over 29.5 million customers.
finops:
- has_sources: false
  method: generated
  name: PagBank Finops
  primary_unit: ''
  service_category: ''
  slug: pagbank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pagbank.png
layout: provider
modified: '2026-06-13'
name: PagBank
nav: Providers
network: true
overview: 'PagBank publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Charges API, Checkout API, and 15 more. Tagged areas include Payments, Digital Banking, Brazil, Pix, and Fintech.


  The PagBank catalog on APIs.io includes 1 Spectral governance ruleset.


  PagBank''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: PagBank Plans Pricing
  plan_count: 2
  slug: pagbank-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: PagBank Rate Limits
  slug: pagbank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: PagBank API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: pagbank-rules
score:
  band: thin
  composite: 36.5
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
    base: 38.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.54
  coverage:
    artifact_dirs: 27
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 47.1
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: unknown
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
screenshot: https://apis.io/screenshots/pagbank/pagbank-2026-06-20T191323.png
security:
- kind: authentication
  name: PagBank Authentication
  slug: pagbank-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PagBank Domain Security
  slug: pagbank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: pagbank-create-and-retrieve-order
  slug: pagbank-create-and-retrieve-order
  url: https://artifacts.apis.io/pagbank/skills/pagbank-create-and-retrieve-order.md
- name: pagbank-create-and-retrieve-sub-merchant-account
  slug: pagbank-create-and-retrieve-sub-merchant-account
  url: https://artifacts.apis.io/pagbank/skills/pagbank-create-and-retrieve-sub-merchant-account.md
- name: pagbank-create-application-and-token
  slug: pagbank-create-application-and-token
  url: https://artifacts.apis.io/pagbank/skills/pagbank-create-application-and-token.md
- name: pagbank-create-subscriber
  slug: pagbank-create-subscriber
  url: https://artifacts.apis.io/pagbank/skills/pagbank-create-subscriber.md
slug: pagbank
tags:
- Payments
- Digital Banking
- Brazil
- Pix
- Fintech
- E-Commerce
- Point-of-Sale
- Recurring Payments
- Boleto
website: https://pagbank.com.br/
---
