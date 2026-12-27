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
- group: company
  title: ''
  type: Blog
  url: https://curtsyapp.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://curtsyapp.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://curtsyapp.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.curtsyapp.com/
- group: operate
  title: ''
  type: Support
  url: https://curtsyapp.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curtsyapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curtsyapp.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/us/app/id1029107786
- group: auth
  href: https://artifacts.apis.io/curtsy/security/curtsy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curtsy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/curtsy/terms/curtsy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curtsy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curtsy/privacy/curtsy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curtsy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curtsy/eligibility/curtsy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curtsy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curtsy/ai-preferences/curtsy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curtsy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/curtsy/data-license/curtsy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curtsy-data-license.yml
created: '2026-07-17'
description: Curtsy is a mobile-first resale marketplace for secondhand women's fashion, focused on Gen Z and young-millennial shoppers roughly ages 15 to 30. Through its free iOS and Android apps, users buy and sell trending clothing, shoes, and accessories from brands like Lululemon, Free People, and SKIMS, saving up to 70% off retail. Curtsy holds no inventory of its own — sellers ship directly to buyers using prepaid shipping labels and free Curtsy-branded starter kits — and the company earns a 20% fee on each completed sale. Founded in 2016 as part of Y Combinator's Summer 2016 batch and headquartered in San Francisco, Curtsy has raised venture funding from Canaan Partners and Index Ventures. Curtsy is a consumer app with no public developer API, SDKs, or documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/curtsy.png
layout: provider
modified: '2026-10-06'
name: Curtsy
nav: Providers
network: true
overview: 'Curtsy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Resale, Marketplace, Fashion, and E-Commerce.


  Curtsy''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/curtsy/curtsy-2026-07-25T210958.png
security:
- kind: domain-security
  name: Curtsy Domain Security
  slug: curtsy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: curtsy
tags:
- Company
- Resale
- Marketplace
- Fashion
- E-Commerce
- Secondhand
- Consumer
- Mobile
website: https://curtsyapp.com/
---
