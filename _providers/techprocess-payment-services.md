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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Merchant payment-gateway and checkout API for the TechProcess / Worldline India (Paynimo) platform — card, Net-banking, NACH, UPI, IMPS and e-wallet payment collection via hosted/embeddable checkout a
  name: Paynimo Payment Gateway (Worldline India)
  slug: paynimo-payment-gateway-worldline-india
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/techprocess-payment-services/security/techprocess-payment-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/techprocess-payment-services-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://worldline.com/en-in/home/top-navigation/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.paynimo.com/paynimocheckout/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Worldline-Ind
- group: build
  href: https://artifacts.apis.io/techprocess-payment-services/packages/techprocess-payment-services-packages.yml
  title: ''
  type: Packages
  url: packages/techprocess-payment-services-packages.yml
- group: build
  href: https://artifacts.apis.io/techprocess-payment-services/packages/techprocess-payment-services-packages.yml
  title: ''
  type: SDKs
  url: packages/techprocess-payment-services-packages.yml
- group: design
  href: https://artifacts.apis.io/techprocess-payment-services/components/techprocess-payment-services-components.yml
  title: ''
  type: Components
  url: components/techprocess-payment-services-components.yml
created: '2026-07-17'
description: TechProcess Payment Services is an Indian digital-payments pioneer that has been building and operating cloud-based electronic-payment platforms since 2000, when it launched BillJunction.com, India's first electronic bill presentment and payment service. Its payment gateway supports card payments, Net-banking, NACH, NEFT/RTGS, IMPS, UPI and e-wallets for merchants across India. The business is now part of Worldline India (ePayments India), whose merchant checkout product is Paynimo, offering hosted and embeddable checkout, native mobile SDKs, and 20+ e-commerce platform plugins so developers can accept digital payments with a few lines of code. Originally a Battery Ventures portfolio company, it was acquired by Ingenico Group and folded into Worldline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/techprocess-payment-services.png
layout: provider
modified: '2026-07-21'
name: TechProcess Payment Services
nav: Providers
network: true
overview: 'TechProcess Payment Services is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payment Gateway, Financial Services, and India.


  TechProcess Payment Services'' developer surface includes documentation and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 12.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/techprocess-payment-services/techprocess-payment-services-2026-10-11T130721.png
security:
- kind: domain-security
  name: TechProcess Payment Services Domain Security
  slug: techprocess-payment-services-domain-security
  summary_line: TLSv1.3 · DMARC
slug: techprocess-payment-services
tags:
- Company
- Payments
- Payment Gateway
- Financial Services
- India
- Checkout
- E-Commerce
- NACH
website: https://worldline.com/en-in/home/top-navigation/developers
---
