---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: HiPay Agentic Access
  operation_count: 51
  slug: hipay-agentic-access
  summary_line: 51 operations · 21 acting
api_count: 9
apis:
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Manage the balance of a HiPay account
  name: HiPay Balance API
  slug: hipay-balance-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Manage bank informations of a HiPay account
  name: HiPay Bank Info API
  slug: hipay-bank-info-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Generate captcha
  name: HiPay Captcha Generation API
  slug: hipay-captcha-generation-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: The Connector API from HiPay — 1 operation(s) for connector.
  name: HiPay Connector API
  slug: hipay-connector-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Manage your account with our API tools
  name: HiPay Constants API
  slug: hipay-constants-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Manage your identification documents
  name: HiPay Identification API
  slug: hipay-identification-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Manage marketplace invoices
  name: HiPay Invoice API
  slug: hipay-invoice-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Perform operations (capture, refund) on transactions
  name: HiPay Maintenance API
  slug: hipay-maintenance-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Manage merchant groups
  name: HiPay Merchant Group API
  slug: hipay-merchant-group-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: The Order API from HiPay — 2 operation(s) for order.
  name: HiPay Order API
  slug: hipay-order-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Everything you need to create orders and transactions
  name: HiPay Payments API
  slug: hipay-payments-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: The Routing API from HiPay — 1 operation(s) for routing.
  name: HiPay Routing API
  slug: hipay-routing-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: The Sessions API from HiPay — 1 operation(s) for sessions.
  name: HiPay Sessions API
  slug: hipay-sessions-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Everything you need to get all settlement details
  name: HiPay Settlement API
  slug: hipay-settlement-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Everything you need to tokenize payment cards
  name: HiPay Tokenization API
  slug: hipay-tokenization-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: The Transaction API from HiPay — 6 operation(s) for transaction.
  name: HiPay Transaction API
  slug: hipay-transaction-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Transfer funds between HiPay accounts
  name: HiPay Transfer API
  slug: hipay-transfer-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Manage your Ultimate Beneficial Ownerships (UBO)
  name: HiPay Ubo API
  slug: hipay-ubo-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Manage your HiPay account
  name: HiPay User Account API
  slug: hipay-user-account-api
- baseURL: https://api-gateway.hipay.com
  baseurl_source: declared
  description: Request a withdrawal from a HiPay account
  name: HiPay Withdrawal API
  slug: hipay-withdrawal-api
artifact_total: 47
collections:
- collection_type: open
  name: Hipay Payment Gateway balance API
  slug: open-hipay-balance-api
- collection_type: open
  name: Hipay Payment Gateway balance bank-info API
  slug: open-hipay-bank-info-api
- collection_type: open
  name: Hipay Payment Gateway balance captcha-generation API
  slug: open-hipay-captcha-generation-api
- collection_type: open
  name: Hipay Payment Gateway balance Connector API
  slug: open-hipay-connector-api
- collection_type: open
  name: Hipay Payment Gateway balance constants API
  slug: open-hipay-constants-api
- collection_type: open
  name: Hipay Payment Gateway balance identification API
  slug: open-hipay-identification-api
- collection_type: open
  name: Hipay Payment Gateway balance invoice API
  slug: open-hipay-invoice-api
- collection_type: open
  name: Hipay Payment Gateway balance maintenance API
  slug: open-hipay-maintenance-api
- collection_type: open
  name: Hipay Payment Gateway balance merchant-group API
  slug: open-hipay-merchant-group-api
- collection_type: open
  name: Hipay Payment Gateway balance Order API
  slug: open-hipay-order-api
- collection_type: open
  name: Hipay Payment Gateway balance payments API
  slug: open-hipay-payments-api
- collection_type: open
  name: Hipay Payment Gateway balance Routing API
  slug: open-hipay-routing-api
- collection_type: open
  name: Hipay Payment Gateway balance Sessions API
  slug: open-hipay-sessions-api
- collection_type: open
  name: Hipay Payment Gateway balance settlement API
  slug: open-hipay-settlement-api
- collection_type: open
  name: Hipay Payment Gateway balance tokenization API
  slug: open-hipay-tokenization-api
- collection_type: open
  name: Hipay Payment Gateway balance Transaction API
  slug: open-hipay-transaction-api
- collection_type: open
  name: Hipay Payment Gateway balance transfer API
  slug: open-hipay-transfer-api
- collection_type: open
  name: Hipay Payment Gateway balance ubo API
  slug: open-hipay-ubo-api
- collection_type: open
  name: Hipay Payment Gateway balance user-account API
  slug: open-hipay-user-account-api
- collection_type: open
  name: Hipay Payment Gateway balance withdrawal API
  slug: open-hipay-withdrawal-api
common:
- group: other
  href: https://artifacts.apis.io/hipay/capabilities/hipay-capability-edges.yml
  title: HiPay Business Capability Map
  type: CapabilityMap
  url: capabilities/hipay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hipay/agentic-access/hipay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hipay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hipay/security/hipay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hipay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hipay/authentication/hipay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hipay-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.hipay.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hipay.com
- group: docs
  title: ''
  type: OpenAPI Repository
  url: https://github.com/hipay/openapi-hipay
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hipay
- group: operate
  title: ''
  type: Support
  url: https://support.hipay.com
- group: company
  title: ''
  type: Blog
  url: https://blog.hipay.com
- group: company
  title: ''
  type: Website
  url: https://hipay.com/en/
- group: design
  title: ''
  type: Webhooks
  url: https://developer.hipay.com/online-payments/payment/notifications
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/hipay/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/hipay/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/hipay/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: HiPay is a European omnichannel payment platform headquartered in Levallois-Perret, France, offering REST APIs for online payments, in-store terminal management, fraud prevention, 3DS authentication, tokenization, marketplace payments, and payment reporting. Founded in 2011, HiPay is listed on Euronext Growth Paris and processes over €7.5 billion in transactions annually across five European countries.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hipay.png
layout: provider
modified: '2026-06-13'
name: HiPay
nav: Providers
network: true
overview: 'HiPay publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Balance API, Bank Info API, Captcha Generation API, and 17 more. Tagged areas include Payments, Fintech, Europe, Omnichannel, and Point-of-Sale.


  The HiPay catalog on APIs.io includes 1 Spectral governance ruleset.


  HiPay''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 10 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 19
rate_limits:
- limit_count: 4
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: HiPay API Rules
  rule_count: 52
  severity_counts:
    error: 34
    hint: 0
    info: 5
    warn: 13
  slug: hipay-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.75
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 47.7
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 10.0
      total: 20
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hipay/hipay-2026-06-20T182747.png
security:
- kind: authentication
  name: HiPay Authentication
  slug: hipay-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: HiPay Domain Security
  slug: hipay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hipay
tags:
- Payments
- Fintech
- Europe
- Omnichannel
- Point-of-Sale
- Fraud Prevention
- Tokenization
- Marketplace
website: https://hipay.com/en/
---
