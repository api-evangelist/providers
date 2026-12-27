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
  href: https://artifacts.apis.io/la-vie/security/la-vie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-vie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.laviefoods.com/
- group: company
  title: ''
  type: About
  url: https://www.laviefoods.com/en/mission/
- group: other
  title: ''
  type: Products
  url: https://www.laviefoods.com/en/products/
- group: company
  title: ''
  type: Blog
  url: https://www.laviefoods.com/en/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.laviefoods.com/en/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.laviefoods.com/en/faq/
- group: operate
  title: ''
  type: Contact
  url: https://www.laviefoods.com/en/contact/
- group: company
  title: ''
  type: Press
  url: https://www.laviefoods.com/en/newsroom/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.laviefoods.com/en/legal-informations/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laviefoods.com/en/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.laviefoods.com/en/cookies-policy/
- group: commercial
  href: https://artifacts.apis.io/la-vie/terms/la-vie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/la-vie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/la-vie/privacy/la-vie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/la-vie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/la-vie/eligibility/la-vie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/la-vie-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/la-vie/data-license/la-vie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/la-vie-data-license.yml
created: '2026-07-17'
description: 'La Vie Foods is a Paris-based plant-based food company that makes vegan alternatives to pork products, including bacon, smoked lardons, ham, salami sticks, croquettes and meatballs, sold across French and UK retail and foodservice. Its stated mission is to move people from animal to vegetable fat without compromising on taste, citing 88% less CO2, 82% less water and 74% less land use than conventional pork. Its products are stocked by retailers including Tesco, Sainsbury''s, Waitrose, Whole Foods Market and Planet Organic, and used by restaurant partners such as Burger King. The company was surfaced as a portfolio company of partech. La Vie Foods operates as a consumer packaged-goods brand rather than an API provider: it publishes no public developer portal, OpenAPI, SDKs, CLI, packages or programmatic API surface, and exposes no /.well-known/ discovery documents. This profile therefore captures the company''s real public web, legal, press and domain-security surface rather
  than developer artifacts.'
image: https://www.laviefoods.com/wp-content/uploads/2021/10/cropped-favicon-la-vie-2-270x270.png
layout: provider
modified: '2026-07-19'
name: La Vie
nav: Providers
network: true
overview: 'La Vie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food & Agritech, Plant-Based, Food and Beverage, and Consumer Packaged Goods.


  La Vie''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/la-vie/la-vie-2026-07-25T224407.png
security:
- kind: domain-security
  name: La Vie Domain Security
  slug: la-vie-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: la-vie
tags:
- Company
- Food & Agritech
- Plant-Based
- Food and Beverage
- Consumer Packaged Goods
- Sustainability
- France
website: https://www.laviefoods.com/
---
