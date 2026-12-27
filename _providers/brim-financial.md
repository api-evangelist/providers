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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/brim-financial/security/brim-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brim-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brimfinancial.com/
- group: company
  title: ''
  type: About
  url: https://brimfinancial.com/about-us
- group: auth
  title: ''
  type: Security
  url: https://brimfinancial.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brimfinancial.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brimfinancial.com/legal
- group: operate
  title: ''
  type: Support
  url: https://brimfinancial.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://brimfinancial.com/inthenews
- group: company
  title: ''
  type: Careers
  url: https://brimfinancial.com/careers
- group: start
  title: ''
  type: Login
  url: https://webportal.brimfinancial.com/login
- group: auth
  href: https://artifacts.apis.io/brim-financial/security/brim-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brim-financial-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brim-financial-inc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/BrimFinancial/
- group: other
  href: https://artifacts.apis.io/brim-financial/privacy/brim-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brim-financial-privacy-policy.yml
created: '2026-07-23'
description: 'Brim Financial is a Toronto-based Canadian fintech (founded 2017) that operates a fully-integrated, API-first credit-card Platform-as-a-Service (PaaS). It is not a chartered Schedule I or Schedule II bank; it describes itself as the only fintech in North America licensed to issue credit cards, and it delivers Credit-Cards-as-a-Service (CCaaS), loyalty/rewards, BNPL, and money-movement infrastructure to banks, credit unions, fintechs, and large brands (clients include Manulife Bank, Laurentian Bank, Canadian Western Bank, Affinity Credit Union, and Air France-KLM). Brim is registered under Canada''s Retail Payment Activities Act (RPAA) to Bank of Canada standards and was admitted to Payments Canada as a payment service provider, and has partnered with Mastercard to embed open-banking capabilities. Although Brim markets a comprehensive API-first platform, that API is delivered to enterprise/embedded-finance partners through a commercial onboarding relationship: as of this review
  there is no public, self-serve first-party developer portal, no downloadable OpenAPI/Swagger, and no operational consumer-driven-banking (open-banking) API, consistent with Canada''s voluntary, not-yet-live open-finance framework.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Brim Financial
nav: Providers
network: true
overview: 'Brim Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Fintech, and Credit Cards.


  Brim Financial''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brim-financial/brim-financial-2026-07-25T203902.png
security:
- kind: domain-security
  name: Brim Financial Domain Security
  slug: brim-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brim-financial
tags:
- Financial Services
- Banking
- Canada
- Fintech
- Credit Cards
- Platform-as-a-Service
- Payments
- Embedded Finance
- Payments Canada
website: https://brimfinancial.com/
---
