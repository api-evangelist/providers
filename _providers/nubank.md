---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 5
apis:
- description: Open Finance Brasil endpoints registered by Nubank in the Central Bank directory. Provides consent-driven access to account, credit-card, loan, and payment-initiation data for authorised TPPs under th
  name: Nubank Open Finance Brasil API
  slug: open-finance
- description: 'REST API for creating and managing NuPay checkout orders, querying payment status, cancelling unpaid orders, and processing refunds for completed transactions. Built for Brazilian merchants accepting '
  name: NuPay for Business - Checkout API
  slug: nupay-checkout
- description: OAuth2 app-based authorization, CIBA (Client-Initiated Backchannel Authentication) for web flows, OTP validation, and token issuance / refresh for NuPay merchant integrations.
  name: NuPay for Business - Authentication API
  slug: nupay-auth
- description: Register, query, and version final beneficiaries on NuPay orders with document validation across CPF, CNPJ, and international identifier types.
  name: NuPay for Business - Beneficiary Management API
  slug: nupay-beneficiaries
- description: Signed webhook callbacks delivering payment-status and refund-status updates to merchant-configured endpoints. Includes signature validation headers so merchants can verify NuPay as the sender.
  name: NuPay for Business - Event Webhooks
  slug: nupay-webhook
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/nubank/plans/nubank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nubank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nubank/rate-limits/nubank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nubank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nubank/finops/nubank-finops.yml
  title: ''
  type: FinOps
  url: finops/nubank-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.nubank.com.br/rss.xml
- group: auth
  href: https://artifacts.apis.io/nubank/security/nubank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nubank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nubank/security/nubank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nubank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nubank.com.br/
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.nu/
- group: company
  title: ''
  type: Engineering Blog
  url: https://building.nubank.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/nubank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nubank
- group: other
  title: ''
  type: Open Finance Directory
  url: https://openfinance.dev.br/provider/Nubank
- group: docs
  title: ''
  type: NuPay Documentation
  url: https://docs.nupaybusiness.com.br/
created: '2026-05-23'
description: Nu Holdings (Nubank) is Latin America's largest digital bank, with tens of millions of customers across Brazil, Mexico, and Colombia. Its core product surface - credit card, account, lending, investments, and insurance - is consumer-facing through the Nu mobile app, and Nubank does not publish a general-purpose public developer portal. Nubank participates in Brazil's Open Finance (Open Banking Brasil) regime, which standardises consent-driven access to account, transaction, and payment-initiation APIs for authorised third parties; Nubank's Open Finance endpoints are registered with the Brazilian Central Bank's directory. For merchant acceptance, Nubank operates NuPay for Business, a REST API for checkout payments, refunds, OAuth2/CIBA-based authorization, beneficiary management, and webhook event notifications, hosted at api.spinpay.com.br.
finops:
- has_sources: false
  method: generated
  name: Nu (Nubank) Finops
  primary_unit: ''
  service_category: API
  slug: nubank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nubank.png
layout: provider
modified: '2026-10-06'
name: Nu (Nubank)
nav: Providers
network: true
overview: 'Nu (Nubank) is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Neobank, Banking, Credit Cards, Open Finance, and Payments.


  Nu (Nubank)''s developer surface includes GitHub presence and 12 more developer resources.'
plans:
- name: Nu (Nubank) Plans Pricing
  plan_count: 1
  slug: nubank-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Nu (Nubank) Rate Limits
  slug: nubank-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 20.4
      score: 9.4
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    - colombia
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nubank/nubank-2026-06-20T190506.png
security:
- kind: domain-security
  name: Nu (Nubank) Domain Security
  slug: nubank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nu (Nubank) Vulnerability Disclosure
  slug: nubank-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nubank
tags:
- Neobank
- Banking
- Credit Cards
- Open Finance
- Payments
- Brazil
- Mexico
- Colombia
- Latin America
- Consumer Banking
website: https://nubank.com.br/
---
