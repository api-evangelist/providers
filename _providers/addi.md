---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 2.5
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: REST API that lets e-commerce merchants create Addi buy-now-pay-later credit applications at checkout. Authentication is handled through Auth0 using the OAuth2 client-credentials flow (client_id + cli
  name: Addi Credit & Checkout API
  slug: addi-credit-checkout-api
artifact_total: 3
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs-sandbox.addi.com/auth/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs-sandbox.addi.com/auth/
- group: company
  title: ''
  type: Website
  url: https://co.addi.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/addi-com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdelanteFinancialHoldings
- group: operate
  title: ''
  type: Support
  url: https://co.addi.com/preguntas-frecuentes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://co.addi.com/tyc-links-addi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://co.addi.com/pp
- group: start
  title: ''
  type: SignUp
  url: https://co.addi.com/
- group: build
  href: https://artifacts.apis.io/addi/packages/addi-packages.yml
  title: ''
  type: Packages
  url: packages/addi-packages.yml
- group: build
  href: https://artifacts.apis.io/addi/packages/addi-packages.yml
  title: ''
  type: SDKs
  url: packages/addi-packages.yml
- group: auth
  href: https://artifacts.apis.io/addi/authentication/addi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/addi-authentication.yml
- group: start
  href: https://artifacts.apis.io/addi/sandbox/addi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/addi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/addi/conformance/addi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/addi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/addi/llms/addi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/addi-llms.txt
- group: auth
  href: https://artifacts.apis.io/addi/security/addi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/addi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/addi/terms/addi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/addi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/addi/privacy/addi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/addi-privacy-policy.yml
created: '2026-07-17'
description: Addi is a Colombian financial technology company founded in 2018 that provides buy-now-pay-later (BNPL) credit at the point of sale across Latin America. Consumers split purchases into installments using only a national ID — no credit card required — while merchants integrate Addi as a checkout payment method through first-party e-commerce plugins (VTEX IO, Magento 2, PrestaShop) and a REST API secured with Auth0 OAuth2 client-credentials. Addi serves more than two million customers and tens of thousands of merchants in Colombia and Brazil, and is regulated by the Superintendencia Financiera de Colombia.
image: https://framerusercontent.com/assets/8Hhy9sRJUr3NC5YbnftP6MrFAOQ.jpg
layout: provider
modified: '2026-07-17'
name: Addi
nav: Providers
network: true
overview: 'Addi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Buy Now Pay Later, and Credit.


  Addi''s developer surface includes documentation, engineering blog, support, signup flow, authentication, sandbox, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    base: 26.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 52.4
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 25.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/addi/addi-2026-07-25T181615.png
security:
- kind: authentication
  name: Addi Authentication
  slug: addi-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Addi Domain Security
  slug: addi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: addi
tags:
- Company
- Fintech
- Payments
- Buy Now Pay Later
- Credit
- Lending
- Checkout
- E-Commerce
- Latin America
- Colombia
website: https://co.addi.com/
---
