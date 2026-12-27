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
  - '{''url'': ''https://www.limepay.com.au/'', ''status'': 301, ''note'': ''declared website redirects to https://meetapril.com/ — a different registrable domain (limepay.com.au -> meetapril.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API for accepting and managing card and BNPL payments — create and pay orders, capture or void authorised (pre-auth) transactions, issue refunds, save cards as payment sources, and run 3-D Secure
  name: Limepay Payments API
  slug: limepay-payments-api
- description: 'REST API for platform and marketplace integrations to onboard and manage sub-merchants: create platform merchants, merchant bank accounts and merchant persons, run KYC/identification, retrieve merchan'
  name: Limepay Platform API
  slug: limepay-platform-api
- description: Embeddable, customisable checkout that merchants drop into a web store (with plugins for WooCommerce, Magento, PrestaShop and Salesforce Commerce Cloud) to accept card payments and present the pay-in-
  name: Limepay Checkout
  slug: limepay-checkout
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/limepay/security/limepay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limepay-domain-security.yml
- group: build
  href: https://artifacts.apis.io/limepay/packages/limepay-packages.yml
  title: ''
  type: Packages
  url: packages/limepay-packages.yml
- group: build
  href: https://artifacts.apis.io/limepay/packages/limepay-packages.yml
  title: ''
  type: SDKs
  url: packages/limepay-packages.yml
- group: design
  href: https://artifacts.apis.io/limepay/components/limepay-components.yml
  title: ''
  type: Components
  url: components/limepay-components.yml
- group: auth
  href: https://artifacts.apis.io/limepay/authentication/limepay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limepay-authentication.yml
- group: design
  href: https://artifacts.apis.io/limepay/data-model/limepay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/limepay-data-model.yml
- group: design
  href: https://artifacts.apis.io/limepay/conformance/limepay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limepay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/limepay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/limepay/llms/limepay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limepay-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.limepay.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.limepay.com.au/developer-portal/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.limepay.com.au/developer-portal/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.limepay.com.au/developer-portal/api-reference
created: '2026-07-24'
description: Limepay was a Melbourne-based Australian embedded-payments and white-label buy-now-pay-later (BNPL) company that let merchants and platforms accept card payments and offer pay-in-instalments through a single drop-in checkout and a REST API. Its developer surface covered an embeddable Checkout, a Payments API (orders, order-pay, transaction capture/void, refunds, 3-D Secure and wallet payments such as Apple Pay and Google Pay), and a Platform API for marketplaces to onboard and manage sub-merchants, run KYC/identification, and pull settlement reports. Authentication used a Publishable API key for frontend/checkout calls, a Secret API key for server-to-server calls, and a platform API key for administrative onboarding, all passed as Bearer tokens. After a failed 2021 IPO, Limepay was acquired by ASX-listed Spenda in 2024 and its product line was continued under the April Solutions brand; the primary domain limepay.com.au now redirects to meetapril.com and the docs.limepay.com.au
  developer portal is gated behind a Redocly login. This profile documents Limepay's real, historically public API family honestly; no machine-readable OpenAPI is currently downloadable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Limepay
nav: Providers
network: true
overview: 'Limepay is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Australia, Buy Now Pay Later, Payment Gateway, and Checkout.


  Limepay''s developer surface includes authentication, documentation, API reference, and 10 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 19.5
      score: 15.4
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 10.2
  provenance:
    conformance: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limepay/limepay-2026-07-25T225213.png
security:
- kind: authentication
  name: Limepay Authentication
  slug: limepay-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Limepay Domain Security
  slug: limepay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: limepay-accept-payment
  slug: limepay-accept-payment
  url: https://artifacts.apis.io/limepay/skills/limepay-accept-payment.md
slug: limepay
tags:
- Payments
- Australia
- Buy Now Pay Later
- Payment Gateway
- Checkout
- Embedded Payments
- White Label
- Card Payments
- Marketplace
- Instalments
website: https://www.limepay.com.au/
---
