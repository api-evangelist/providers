---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Efí Agentic Access
  operation_count: 34
  slug: efi-bank-agentic-access
  summary_line: 34 operations · 22 acting
api_count: 1
apis:
- baseURL: https://pix.api.efipay.com.br
  baseurl_source: declared
  description: OAuth2 client-credentials token endpoints (per host).
  name: Efí Authorization API
  slug: efi-bank-authorization-api
- baseURL: https://pix.api.efipay.com.br
  baseurl_source: declared
  description: Installment booklets. Host cobrancas.api.efipay.com.br, no mTLS.
  name: Efí Carnê API
  slug: efi-bank-carn-api
- baseURL: https://pix.api.efipay.com.br
  baseurl_source: declared
  description: Boleto / card / Pix charges. Host cobrancas.api.efipay.com.br, no mTLS.
  name: Efí Cobranças API
  slug: efi-bank-cobran-as-api
- baseURL: https://pix.api.efipay.com.br
  baseurl_source: declared
  description: Pix payment initiation via Open Finance. Host openfinance.api.efipay.com.br, mTLS required.
  name: Efí Open Finance API
  slug: efi-bank-open-finance-api
- baseURL: https://pix.api.efipay.com.br
  baseurl_source: declared
  description: Immediate (cob) and dated (cobv) Pix charges and payload locations. Host pix.api.efipay.com.br, mTLS required.
  name: Efí Pix Charges API
  slug: efi-bank-pix-charges-api
- baseURL: https://pix.api.efipay.com.br
  baseurl_source: declared
  description: Received Pix, sent Pix, and refunds. Host pix.api.efipay.com.br, mTLS required.
  name: Efí Pix Payments API
  slug: efi-bank-pix-payments-api
- baseURL: https://pix.api.efipay.com.br
  baseurl_source: declared
  description: Webhook registration for received-Pix notifications. Host pix.api.efipay.com.br, mTLS required.
  name: Efí Pix Webhooks API
  slug: efi-bank-pix-webhooks-api
artifact_total: 23
collections:
- collection_type: open
  name: Efí (formerly Gerencianet) Payments Authorization API
  slug: open-efi-bank-authorization-api
- collection_type: open
  name: Efí (formerly Gerencianet) Payments Authorization Carnê API
  slug: open-efi-bank-carn-api
- collection_type: open
  name: Efí (formerly Gerencianet) Payments Authorization Cobranças API
  slug: open-efi-bank-cobran-as-api
- collection_type: open
  name: Efí (formerly Gerencianet) Payments Authorization Open Finance API
  slug: open-efi-bank-open-finance-api
- collection_type: open
  name: Efí (formerly Gerencianet) Payments Authorization Pix Charges API
  slug: open-efi-bank-pix-charges-api
- collection_type: open
  name: Efí (formerly Gerencianet) Payments Authorization Pix Payments API
  slug: open-efi-bank-pix-payments-api
- collection_type: open
  name: Efí (formerly Gerencianet) Payments Authorization Pix Webhooks API
  slug: open-efi-bank-pix-webhooks-api
- collection_type: open
  name: Efí (formerly Gerencianet) Payments API
  slug: open-efi-bank
common:
- group: company
  title: ''
  type: Blog
  url: https://sejaefi.com.br/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sejaefi.com.br/tarifas
- group: other
  href: https://artifacts.apis.io/efi-bank/capabilities/efi-bank-capability-edges.yml
  title: Efí Business Capability Map
  type: CapabilityMap
  url: capabilities/efi-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/efi-bank/agentic-access/efi-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/efi-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/efi-bank/security/efi-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/efi-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/efi-bank/authentication/efi-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/efi-bank-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://sejaefi.com.br
- group: docs
  title: ''
  type: Documentation
  url: https://dev.efipay.com.br
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/efibank
- group: commercial
  href: https://artifacts.apis.io/efi-bank/plans/efi-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/efi-bank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/efi-bank/rate-limits/efi-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/efi-bank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/efi-bank/finops/efi-bank-finops.yml
  title: ''
  type: FinOps
  url: finops/efi-bank-finops.yml
created: '2026-07-12'
description: Efí (formerly Gerencianet) is a Brazilian payment institution and digital bank that exposes well-documented public REST APIs for the Brazilian financial system - Pix (immediate and dated charges, send/receive, refunds, webhooks), Boletos and Charges (Cobranças), Carnê installment booklets, subscriptions and payment links, Pix via Open Finance, and account financial services. Pix and Open Finance APIs require OAuth2 client-credentials plus a mutual TLS (mTLS) client certificate as mandated by the Brazilian Central Bank; the Cobranças API uses OAuth2 without mTLS.
finops:
- has_sources: true
  method: generated
  name: Efí Finops
  primary_unit: ''
  service_category: Financial Services and Payments
  slug: efi-bank-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/efi-bank.png
layout: provider
modified: '2026-10-06'
name: Efí
nav: Providers
network: true
overview: 'Efí publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authorization API, Carnê API, Cobranças API, and 4 more. Tagged areas include Payments, Pix, Boleto, Banking, and Brazil.


  The Efí catalog on APIs.io includes 1 Spectral governance ruleset.


  Efí''s developer surface includes engineering blog, pricing, authentication, documentation, and 8 more developer resources.'
plans:
- name: Efí Plans Pricing
  plan_count: 17
  slug: efi-bank-plans-pricing
- name: Efí Price Estimates
  plan_count: 0
  slug: efi-bank-price-estimates
random_paper: 5
rate_limits:
- limit_count: 4
  name: Efí Rate Limits
  slug: efi-bank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Efí API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 4
  slug: efi-bank-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.4
      score: 11.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/efi-bank/efi-bank-2026-07-25T212946.png
security:
- kind: authentication
  name: Efí Authentication
  slug: efi-bank-authentication
  summary_line: oauth2/mutualTLS · 2 schemes
- kind: domain-security
  name: Efí Domain Security
  slug: efi-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: efi-bank
tags:
- Payments
- Pix
- Boleto
- Banking
- Brazil
- Latin America
- Charges
- Digital Account
- Financial Infrastructure
- Fintech
website: https://sejaefi.com.br
---
