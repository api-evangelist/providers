---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API that lets e-commerce merchants create Addi buy-now-pay-later credit applications at checkout. Authentication is handled through Auth0 using the OAuth2 client-credentials flow (client_id + cli
  name: Addi Credit & Checkout API
  slug: addi-credit-checkout-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://co.addi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.addi.com/
- group: build
  href: https://artifacts.apis.io/addi/integrations/addi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/addi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/addi/vendors/addi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/addi-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://medium.com/addi-com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdelanteFinancialHoldings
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
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.addi.com/openapi.json
  - status: 404
    url: https://api-docs-sandbox.addi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Addi is a Colombian financial technology company founded in 2018 that provides buy-now-pay-later (BNPL) credit at the point of sale across Latin America. Consumers split purchases into installments using only a national ID — no credit card required — while merchants integrate Addi as a checkout payment method through first-party e-commerce plugins (VTEX IO, Magento 2, PrestaShop) and a REST API secured with Auth0 OAuth2 client-credentials. Addi serves more than two million customers and tens of thousands of merchants in Colombia and Brazil, and is regulated by the Superintendencia Financiera de Colombia.
image: https://framerusercontent.com/assets/8Hhy9sRJUr3NC5YbnftP6MrFAOQ.jpg
layout: provider
modified: '2026-07-17'
name: Addi
nav: Providers
network: true
overview: 'Addi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Buy Now Pay Later, and Credit.


  Addi''s developer surface includes engineering blog, authentication, sandbox, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 19.5
      score: 11.9
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.0
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  summary_line: TLSv1.3 · DMARC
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
