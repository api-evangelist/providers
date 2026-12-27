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
  href: https://artifacts.apis.io/udaan/security/udaan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/udaan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://udaan.com/
- group: build
  href: https://artifacts.apis.io/udaan/packages/udaan-packages.yml
  title: ''
  type: Packages
  url: packages/udaan-packages.yml
- group: agent
  href: https://artifacts.apis.io/udaan/llms/udaan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/udaan-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://medium.com/engineering-udaan
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/udaan-com
- group: operate
  title: ''
  type: Support
  url: https://udaan.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://udaan.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://udaan.com/s/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/udaan/terms/udaan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/udaan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/udaan/privacy/udaan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/udaan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/udaan/eligibility/udaan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/udaan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/udaan/ai-preferences/udaan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/udaan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/udaan/data-license/udaan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/udaan-data-license.yml
created: '2026-07-17'
description: Udaan is India's largest eB2B trade platform, connecting small businesses - kirana stores, chemists, hotels, restaurants, and offices - with manufacturers, brands, and wholesalers across categories including FMCG, staples, fruits and vegetables, pharma, and general merchandise. The platform combines supply chain and logistics operations with financial services for small businesses through udaanCapital, its working-capital fintech arm. Udaan is backed by Lightspeed Venture Partners and GGV Capital. It publishes no public developer API; buyer and seller experiences are delivered through its web and mobile apps, with api.udaan.com serving as the private app backend.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/udaan.png
layout: provider
modified: '2026-07-21'
name: Udaan
nav: Providers
network: true
overview: 'Udaan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, B2B, E-Commerce, and Wholesale.


  Udaan''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 14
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/udaan/udaan-2026-09-02T164735.png
security:
- kind: domain-security
  name: Udaan Domain Security
  slug: udaan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: udaan
tags:
- Company
- Marketplace
- B2B
- E-Commerce
- Wholesale
- Retail
- India
- Supply Chain
website: https://udaan.com/
---
