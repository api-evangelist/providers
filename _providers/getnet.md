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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-11-28'
api_count: 19
apis:
- description: Getnet's core REST API and Single Entry Point (SEP) for direct payment integration across Argentina, Brazil, Chile, Colombia, Mexico, Portugal, Spain, and Uruguay. One contract gives merchants omnicha
  name: Getnet Regional API (Single Entry Point)
  slug: getnet-regional-api
- description: 'Plug-and-play hosted payment surface that reduces PCI scope. Available in three integration modes: embedded iframe, lightbox pop-up, and redirect to a Getnet-hosted page. Supports credit card, debit, '
  name: Getnet Web Checkout
  slug: getnet-web-checkout
- description: 'Payment processing for multi-seller platforms: sub-seller onboarding, card capture (Visa, Mastercard, Elo, Amex, Hipercard), programmable payment splits with commission rules, receivables management, '
  name: Getnet Marketplace API
  slug: getnet-marketplace-api
- description: Programmatically generate shareable payment links so Brazilian merchants can sell without a website or virtual store. Used to distribute checkout via WhatsApp, email, SMS, and social channels, with fu
  name: Getnet Payment Link API (BR)
  slug: getnet-payment-link-api
- description: 100%-online self-accreditation API for new Getnet Brasil merchants. Covers the offer showcase (GET /v1/offerings, pricing, priced offers), establishment registration (POST/PUT /merchants, qualificatio
  name: Getnet Onboarding API (BR)
  slug: getnet-onboarding-api
- description: Dispute management API for listing, viewing, contesting, accepting, and documenting chargebacks. Three actor roles (Merchant, Platform, Auditor) with OAuth 2.0 Bearer tokens, one-hour token TTL, and s
  name: Getnet Chargeback API
  slug: getnet-chargeback-api
- description: Standardized merchant report retrieval API that simplifies multi-country reconciliation. Surfaces capture, settlement, and adjustment data sets aligned to a unified schema across Getnet markets.
  name: Getnet Merchant Reporting API
  slug: getnet-merchant-reporting-api
- description: Inter-app integration that lets a merchant's mobile or terminal app hand off a transaction to the Getnet payment app on the same device, then receive the signed result back. Covers the Get Smart and S
  name: Getnet App2App In-Store Integration
  slug: getnet-app2app
- description: Direct host-to-host terminal connectivity for back-of-house systems (PDV, ERP, automation gateways) that originate and capture transactions through Getnet terminals without the operator interacting wi
  name: Getnet Host-to-Host Terminal Integration
  slug: getnet-host-to-host
- description: POS-system integration model where the Getnet terminal is driven from a merchant point-of-sale or PDV stack. Includes capture, cancellation, reprint, totals, settlement, and consolidated lifecycle hoo
  name: Getnet Integrated POS
  slug: getnet-integrated-pos
- description: Cloud-mediated terminal command and event delivery so a remote merchant system can drive a Getnet POS terminal without on-prem middleware. Designed for omnichannel use cases that blend in-store and re
  name: Getnet Cloud-to-Cloud
  slug: getnet-cloud-to-cloud
- description: Payment surface designed for autonomous AI agents acting as the buying party in a commerce interaction. Provides agent-friendly payment intent, authorization, and capture flows aligned with Getnet's R
  name: Getnet Agentic Commerce
  slug: getnet-agentic-commerce
- description: Model Context Protocol toolkit that exposes Getnet payment operations to AI assistants such as ChatGPT, Claude, and Gemini, so an LLM-driven agent can quote, charge, refund, and inspect transactions t
  name: Getnet MCP AI Toolkit
  slug: getnet-mcp-ai-toolkit
- description: OAuth 2.0 client-credentials token endpoint used to mint bearer access tokens for Getnet APIs. Tokens are short-lived (one hour for chargeback) and must be refreshed before passing in the Authorizatio
  name: Getnet OAuth 2.0 Token API
  slug: getnet-oauth2-token-api
- description: 'Idempotency endpoint set for the legacy Plataforma Digital that lets merchants pre-register and replay request keys so retries do not result in duplicate charges or duplicate split allocations. Being '
  name: Getnet Idempotency API
  slug: getnet-idempotency-api
- description: Canais Digitais surface inside the legacy Brazilian Plataforma Digital that powers merchant-facing self-service flows and internal digital channel automations. Being migrated to docs.globalgetnet.com.
  name: Getnet Canais Digitais API
  slug: getnet-canais-digitais
- description: SAP-integrated white-label APIs covering inventory management, service order closure, evidence upload, and event webhooks for Getnet's immediate-delivery (entrega imediata) terminal logistics flow.
  name: Getnet SAP Immediate Delivery APIs
  slug: getnet-sap-immediate-delivery
- description: White-label merchant operations APIs covering terminal paper-roll ordering and merchant fee viewing and negotiation surfaces that partners can embed in their own back-office.
  name: Getnet White Label Merchant Operations
  slug: getnet-white-label-ops
- description: Spain-specific Get Smart App2App terminal-integration model for the local processor footprint, with Bizum and Spanish card-scheme support.
  name: Getnet Get Smart App2App (Spain)
  slug: getnet-local-processor-spain
artifact_total: 20
common:
- group: company
  title: ''
  type: Blog
  url: https://site.getnet.com.br/blog/
- group: company
  title: ''
  type: Website
  url: https://site.getnet.com.br/
- group: auth
  href: https://artifacts.apis.io/getnet/security/getnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getnet-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.globalgetnet.com/en
- group: auth
  title: ''
  type: Authentication
  url: https://docs.globalgetnet.com/en/products/online-payments/regional-api?doc=first-step-authentication
- group: operate
  title: ''
  type: FAQ
  url: https://site.getnet.com.br/duvidas/
- group: commercial
  title: ''
  type: Pricing
  url: https://site.getnet.com.br/taxas/
- group: start
  title: ''
  type: Sandbox
  url: https://api-homologacao.getnet.com.br/api-doc/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Getnet-Brasil
created: '2026-05-25'
description: Getnet is a leading merchant acquirer in Latin America and a payments subsidiary of Banco Santander, operating across Brazil, Argentina, Chile, Colombia, Mexico, Uruguay, Spain, and Portugal. Getnet is positioned as the region's second-largest acquirer by transaction volume and powers card processing, alternative payment methods, gateway, anti-fraud, tokenization, installments, marketplaces, and POS for over a million merchants. Its API ecosystem is now consolidated under the global Getnet Docs portal (docs.globalgetnet.com) with a Single Entry Point (SEP) Regional API alongside Web Checkout, Marketplace, Payment Link, Chargeback, Onboarding, in-store terminal integrations (App2App, Host-to-Host, Integrated POS, Cloud-to-Cloud), and an emerging Agentic Commerce / MCP AI Toolkit surface for AI-driven payments. The Brazilian developer hub at developers.getnet.com.br is being migrated to the unified global portal.
image: https://site.getnet.com.br/wp-content/themes/getnet/dist/img/logo-getnet.svg
layout: provider
modified: '2026-10-06'
name: Getnet
nav: Providers
network: true
overview: 'Getnet is listed with 19 APIs on the [APIs.io](https://apis.io/) network, including SAP Immediate Delivery APIs, and 18 more. Tagged areas include Payments, Acquirer, Brazil, Latin America, and Santander.


  Getnet''s developer surface includes engineering blog, documentation, authentication, FAQ, pricing, sandbox, and 3 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 26.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 50.0
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 24.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getnet/getnet-2026-06-20T181816.png
security:
- kind: domain-security
  name: Getnet Domain Security
  slug: getnet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getnet
tags:
- Payments
- Acquirer
- Brazil
- Latin America
- Santander
- E-Commerce
- In-Store Payments
- Point-of-Sale
- Pix
- Boleto
- Cards
- 3D
- Tokenization
- Marketplace
- Split Payments
- Payment Links
- Web Checkout
- Onboarding
- Chargebacks
- Webhook
- OAuth
- Agentic Commerce
- MCP
- Authentication
website: https://site.getnet.com.br/
---
