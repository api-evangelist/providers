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
  href: https://artifacts.apis.io/general-fusion/security/general-fusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-fusion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://generalfusion.com/
- group: company
  title: ''
  type: About
  url: https://generalfusion.com/about/
- group: company
  title: ''
  type: Blog
  url: https://generalfusion.com/news-insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://generalfusion.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://generalfusion.com/about/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GeneralFusion
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://generalfusion.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://generalfusion.com/terms-and-conditions/
- group: other
  title: ''
  type: CookiePolicy
  url: https://generalfusion.com/cookie-policy/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.generalfusion.com/
- group: company
  title: ''
  type: Careers
  url: https://generalfusion.com/careers/
- group: other
  title: ''
  type: Research
  url: https://generalfusion.com/our-fusion-technology/research-library/
- group: company
  title: ''
  type: Partners
  url: https://generalfusion.com/path-to-commercialization/partners-early-adopters-facilities/
- group: agent
  href: https://artifacts.apis.io/general-fusion/llms/general-fusion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/general-fusion-llms.txt
- group: other
  title: Hiive secondary-market listing
  type: SecondaryMarket
  url: https://www.hiive.com/securities/general-fusion-stock
- group: commercial
  href: https://artifacts.apis.io/general-fusion/terms/general-fusion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/general-fusion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/general-fusion/privacy/general-fusion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/general-fusion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/general-fusion/eligibility/general-fusion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/general-fusion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/general-fusion/ai-preferences/general-fusion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/general-fusion-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/general-fusion/data-license/general-fusion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/general-fusion-data-license.yml
created: '2026-08-04'
description: 'General Fusion is a Canadian fusion energy company founded in 2002 by physicist Dr. Michel Laberge and headquartered in Richmond, British Columbia, in the Vancouver area. It is developing Magnetized Target Fusion (MTF), an approach that combines plasma formation, mechanical compression by a liquid metal liner, and practical heat capture for electricity generation. The company operates LM26, which it describes as the world''s largest and most powerful operational fusion plasma injector, and reports 24 plasma prototypes, more than 200,000 plasma experiments, 35+ peer-reviewed papers, and roughly 210 issued and pending patents. In July 2026 General Fusion completed a business combination with Spring Valley Acquisition Corp. III and became the first publicly listed fusion energy company, trading on Nasdaq under the ticker GFUZ. It is an energy hardware and research company rather than a software or API provider: it publishes no public developer portal, API documentation, SDKs,
  or machine-readable API contracts. Its only machine-readable public surfaces are a Yoast-generated llms.txt and the WordPress REST discovery index behind its marketing site.'
image: https://generalfusion.com/wp-content/uploads/2026/06/2026-06-03_luisamunera_add-neon-blueprint-lines-to-_machine_v3-only-to-the-main-machine-in-the-cente_2-1-1024x572.png
layout: provider
modified: '2026-08-04'
name: General Fusion
nav: Providers
network: true
overview: 'General Fusion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Fusion Energy, Clean Energy, and Nuclear Fusion.


  General Fusion''s developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/general-fusion/general-fusion-2026-08-07T165605.png
security:
- kind: domain-security
  name: General Fusion Domain Security
  slug: general-fusion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: general-fusion
tags:
- Company
- Energy
- Fusion Energy
- Clean Energy
- Nuclear Fusion
- Deep Tech
- Research
- Canada
website: https://generalfusion.com/
---
