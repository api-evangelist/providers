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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 6.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for third-party sellers and integrators to connect to the KaBuM! marketplace (operated on the Mirakl platform). Covers category hierarchies, product attribute mapping, product and offer impor
  name: KaBuM! Marketplace Seller Integration API
  slug: kabum-marketplace-seller-integration-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.kabum.com.br/feed/
- group: company
  title: ''
  type: Website
  url: https://www.kabum.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kabum.com.br/hotsite/documentacao-hubscore/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kabum.com.br/hotsite/documentacao-hubscore/
- group: start
  title: ''
  type: SignUp
  url: https://marketplace-kabum.mirakl.net/login
- group: operate
  title: ''
  type: Support
  url: https://www.kabum.com.br/atendimento
- group: company
  title: ''
  type: Blog
  url: https://www.kabum.com.br/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kabum.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kabum.com.br/privacidade
- group: auth
  href: https://artifacts.apis.io/kabum/authentication/kabum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kabum-authentication.yml
- group: design
  href: https://artifacts.apis.io/kabum/conventions/kabum-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kabum-conventions.yml
- group: design
  href: https://artifacts.apis.io/kabum/conventions/kabum-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kabum-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kabum/security/kabum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kabum-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kabum/privacy/kabum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kabum-privacy-policy.yml
created: '2026-07-17'
description: KaBuM! is the largest e-commerce retailer of technology, computer hardware, electronics, and games in Latin America, headquartered in Limeira, Brazil and part of the Magalu (Magazine Luiza) group. Beyond its consumer storefront, KaBuM! operates a third-party seller marketplace on the Mirakl platform and publishes an integration guide for sellers and integrators to connect their ERP/OMS to the marketplace via a REST API — managing product catalog, attribute mapping, offers (price/stock), order retrieval, shipping carriers, document uploads, and tracking/ship confirmation. Authentication is API-key based, write operations are expected to be idempotent, and integrations poll asynchronous import jobs by id. This profile was added to the API Evangelist network from a VC portfolio lead and enriched from KaBuM!'s public integration documentation.
image: https://logo.clearbit.com/kabum.com.br
layout: provider
modified: '2026-10-06'
name: KaBum!
nav: Providers
network: true
overview: 'KaBum! is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Marketplace, and Technology.


  KaBum!''s developer surface includes documentation, signup flow, support, engineering blog, authentication, and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kabum/kabum-2026-07-25T223359.png
security:
- kind: authentication
  name: KaBum! Authentication
  slug: kabum-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: KaBum! Domain Security
  slug: kabum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kabum
tags:
- Company
- E-Commerce
- Retail
- Marketplace
- Technology
- Electronics
- Games
- Brazil
- Seller Integration
- Mirakl
website: https://www.kabum.com.br/
---
