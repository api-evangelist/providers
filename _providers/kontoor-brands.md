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
  href: https://artifacts.apis.io/kontoor-brands/security/kontoor-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kontoor-brands-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kontoor-brands
- group: company
  title: ''
  type: Website
  url: https://www.kontoorbrands.com
- group: other
  title: ''
  type: Brands
  url: https://www.kontoorbrands.com/our-brands
- group: company
  title: ''
  type: News
  url: https://www.kontoorbrands.com/news
- group: other
  title: ''
  type: Sustainability
  url: https://www.kontoorbrands.com/sustainability
- group: company
  title: ''
  type: Careers
  url: https://www.kontoorbrands.com/careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.kontoorbrands.com/investors
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kontoorbrands.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kontoorbrands.com/terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://www.kontoorbrands.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.kontoorbrands.com/news-media/news
- group: commercial
  href: https://artifacts.apis.io/kontoor-brands/terms/kontoor-brands-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kontoor-brands-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kontoor-brands/privacy/kontoor-brands-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kontoor-brands-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/kontoor-brands/data-license/kontoor-brands-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kontoor-brands-data-license.yml
created: '2026-05-04'
description: Kontoor Brands, Inc. is a global lifestyle apparel company with a portfolio of iconic denim and casual apparel brands including Wrangler, Lee, and Rock & Republic. Headquartered in Greensboro, North Carolina, the company designs, manufactures, sources, markets, and distributes its apparel products worldwide through wholesale, retail, and direct-to-consumer channels. Kontoor Brands does not currently publish a public developer API or documentation portal.
image: https://www.kontoorbrands.com/favicon.ico
layout: provider
modified: '2026-05-04'
name: Kontoor Brands
nav: Providers
network: true
overview: 'Kontoor Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Apparel, Fashion, Denim, Consumer Goods, and Retail.


  Kontoor Brands'' developer surface includes product news, engineering blog, and 13 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.6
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
screenshot: https://apis.io/screenshots/kontoor-brands/kontoor-brands-2026-06-20T184137.png
security:
- kind: domain-security
  name: Kontoor Brands Domain Security
  slug: kontoor-brands-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kontoor-brands
tags:
- Apparel
- Fashion
- Denim
- Consumer Goods
- Retail
website: https://www.kontoorbrands.com
---
