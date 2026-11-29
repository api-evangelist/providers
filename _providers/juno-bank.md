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
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/juno-bank/security/juno-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juno-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juno.com.br
- group: start
  title: ''
  type: Portal
  url: https://dev.juno.com.br
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/autorizacao/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/cobrancas/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/pix/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/pagamento/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/assinatura/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/notificacoes/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/saldo/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/technicalTerms/
- group: docs
  title: ''
  type: Documentation
  url: https://integracao.juno.com.br/docs/perguntas-frequentes/
- group: company
  title: ''
  type: Blog
  url: https://blog.juno.com.br
- group: start
  title: ''
  type: Signup
  url: https://app.juno.com.br/#/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tamojuno
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tamojuno/direct-checkout-android
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tamojuno/direct-checkout-ios
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tamojuno/direct-checkout-flutter
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tamojuno/juno-marketplace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juno-pagamentos
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/junopagamentos
- group: other
  title: ''
  type: Company
  url: https://www.ebanx.com
- group: operate
  title: ''
  type: PressRelease
  url: https://business.ebanx.com/en/press-room/press-releases/ebanx-acquires-b2b-fintech-juno-in-brazil
created: '2026-05-25'
description: Juno is a Brazilian B2B payments fintech, acquired by EBANX in October 2021, that provides a complete billing and payments platform for Brazilian companies. Founded in 2014 in Maringá, Paraná, Juno powers more than 35,000 small and medium businesses with online sales and collections via Pix, boleto bancário, boleto_pix, and credit cards, plus marketplace payment split, recurring subscriptions, and a digital business account (Conta Juno) with Banking-as-a-Service capabilities. Juno is a participant of the Brazilian Interbank Payments Chamber (CIP). The company exposes a public REST API v2 through the Juno Developer Academy at integracao.juno.com.br, secured with OAuth 2.0 client_credentials, plus HMAC-SHA256 signed webhooks and native mobile Direct Checkout SDKs for Android and iOS for PCI-safe card data encryption.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/juno-bank.png
layout: provider
modified: '2026-05-25'
name: Juno
nav: Providers
network: true
overview: 'Juno is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Billing, Subscription, Pix, and Boleto.


  Juno''s developer surface includes developer portal, documentation, engineering blog, signup flow, and 20 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.1
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Juno Domain Security
  slug: juno-bank-domain-security
  summary_line: no transport/DNS hardening detected
slug: juno-bank
tags:
- Payments
- Billing
- Subscription
- Pix
- Boleto
- Boleto Pix
- Credit Cards
- Marketplace
- Payment Split
- Banking as a Service
- Digital Account
- Webhook
- Brazil
- Fintech
- EBANX
website: https://juno.com.br
---
