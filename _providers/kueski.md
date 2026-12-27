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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The HTTP API behind the Kueski Pay merchant widgets. The widgets.js library authenticates with the merchant public key as an HTTP bearer token and reads merchant configuration and installment-messagin
  name: Kueski Pay Widget Configuration API
  slug: kueski-pay-widget-configuration-api
- description: The merchant-facing Kueski Pay order API used by the first-party e-commerce plugins. It validates merchant API keys, creates a Kueski Pay order and returns a hosted checkout callback URL for redirect,
  name: Kueski Pay Merchant Orders API
  slug: kueski-pay-merchant-orders-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.kueski.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/kueski-dev/Dev-Center/wiki
- group: docs
  title: ''
  type: Documentation
  url: https://www.kueskipay.com/guias-de-integracion
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kueskipay.com/para-comercios
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kueski-dev
- group: operate
  title: ''
  type: Support
  url: https://preguntas.frecuentes.kueski.com/hc/es/categories/14632860970907-Kueski-Pay
- group: operate
  title: ''
  type: HelpCenter
  url: https://kueskib2b.zendesk.com/hc/es-mx
- group: company
  title: ''
  type: Blog
  url: https://blog.kueski.com/comercio-electronico/
- group: start
  title: ''
  type: SignUp
  url: https://www.kueskipay.com/registro-comercios
- group: start
  title: ''
  type: Login
  url: https://negocios.kueski.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kueskipay.com/tyc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://preguntas.frecuentes.kueski.com/hc/es/articles/12385599806747-PRIVACY-NOTICE-FOR-THIRD-PARTIES-AND-COMMERCIAL-ALLIES-OF-KUESKI-SAPI-DE-CV-SOFOM-ENR
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kueski.com/
- group: design
  href: https://artifacts.apis.io/kueski/lifecycle/kueski-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kueski-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kueski/changelog/kueski-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kueski-changelog.yml
- group: build
  href: https://artifacts.apis.io/kueski/packages/kueski-packages.yml
  title: ''
  type: Packages
  url: packages/kueski-packages.yml
- group: design
  href: https://artifacts.apis.io/kueski/components/kueski-components.yml
  title: ''
  type: Components
  url: components/kueski-components.yml
- group: design
  href: https://artifacts.apis.io/kueski/conventions/kueski-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kueski-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kueski/authentication/kueski-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kueski-authentication.yml
- group: design
  href: https://artifacts.apis.io/kueski/errors/kueski-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kueski-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kueski/conformance/kueski-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kueski-conformance.yml
- group: start
  href: https://artifacts.apis.io/kueski/sandbox/kueski-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kueski-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/kueski/well-known/kueski-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kueski-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kueski/security/kueski-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kueski-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kueski/llms/kueski-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kueski-llms.txt
- group: other
  href: https://artifacts.apis.io/kueski/privacy/kueski-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kueski-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kueski/eligibility/kueski-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kueski-eligibility.yml
created: '2026-08-04'
description: Kueski is a Mexican financial technology company founded in 2012 and headquartered in Guadalajara, Jalisco, offering online consumer credit across Mexico. Its flagship product, Kueski Pay, is a buy-now-pay-later (BNPL) payment method that lets shoppers buy without a credit card and repay in biweekly installments at thousands of online and physical merchants. Kueski also offers personal loans and cash advances. For merchants, Kueski Pay is distributed as e-commerce platform plugins (WooCommerce, Shopify, VTEX IO, Magento, PrestaShop, Tiendanube, T1 Paginas) plus a JavaScript widget library and a bearer-token HTTP merchant API for order creation, order synchronization and refunds. Kueski operates as a SOFOM E.N.R. regulated entity registered with Mexico's CONDUSEF.
image: https://cdn.prod.website-files.com/614d688b383096276930acef/64e2c5d130257b8c874270de_kueskipay.svg
layout: provider
modified: '2026-08-04'
name: Kueski
nav: Providers
network: true
overview: 'Kueski is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Buy Now Pay Later, Lending, and Fintech.


  Kueski''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, changelog, authentication, and 20 more developer resources.'
random_paper: 12
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 28.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.77
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 28.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kueski/kueski-2026-08-07T171345.png
security:
- kind: authentication
  name: Kueski Authentication
  slug: kueski-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Kueski Domain Security
  slug: kueski-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kueski
tags:
- Company
- Payments
- Buy Now Pay Later
- Lending
- Fintech
- Financial Services
- Consumer Credit
- E-Commerce
- Checkout
- Mexico
- Latin America
website: https://www.kueski.com/
---
