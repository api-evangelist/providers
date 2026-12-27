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
  type: Website
  url: https://www.murphyusa.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/murphyusa
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.murphyusa.com/murphyusa/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.murphyusa.com/murphyusa/legal#privacy-a
- group: operate
  title: ''
  type: Support
  url: https://www.murphyusa.com/murphyusa/Contact-Us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.murphyusa.com/murphyusa/faqs
- group: auth
  href: https://artifacts.apis.io/murphy-usa/security/murphy-usa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murphy-usa-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/murphy-usa/terms/murphy-usa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/murphy-usa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/murphy-usa/privacy/murphy-usa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/murphy-usa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/murphy-usa/eligibility/murphy-usa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/murphy-usa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/murphy-usa/ai-preferences/murphy-usa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/murphy-usa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/murphy-usa/data-license/murphy-usa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/murphy-usa-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: Murphy USA runs its consumer surface on a Kentico CMS that 404s every spec path and 403s the entire /.well-known/ prefix on all three hosts, has no api. or developer. subdomain in DNS, and no GitHub organization — the only programmatic surface is the private backend of the Murphy Drive Rewards mobile app.
  evidence:
  - status: 404
    url: https://www.murphyusa.com/openapi.json
  - status: 403
    url: https://www.murphyusa.com/.well-known/api-catalog
  - status: 404
    url: https://www.murphyusa.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/murphyusa
  - status: 200
    url: https://www.murphy-usa.com/
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: 'Murphy USA (NYSE: MUSA) is a Fortune 500 retailer of gasoline and convenience merchandise, headquartered in El Dorado, Arkansas. The company operates roughly 1,700 Murphy USA and Murphy Express stores across a 27-state footprint in the southern and midwestern United States, most of them sited in or adjacent to Walmart Supercenter parking lots, and it also owns the QuickChek chain of fresh convenience stores in New Jersey and New York. Its fuel slate spans E-10, E-15, FlexFuel (E85), ethanol-free E0, ULSD diesel, biodiesel and winterized diesel, marketed alongside a FuelAssure fuel-quality monitoring program. Consumer digital engagement runs through the Murphy Drive Rewards loyalty app and a Business Fuel Card program. Murphy USA publishes no public developer program, API reference or machine-readable contract.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/murphy-usa.png
layout: provider
modified: '2026-08-28'
name: Murphy USA
nav: Providers
network: true
overview: 'Murphy USA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Fuel Retail, Convenience Stores, Gas Stations, and Retail.


  Murphy USA''s developer surface includes support and 11 more developer resources.'
press:
- date: ''
  title: Murphy USA signals 45 to 55 new sites in 2026 while ...
  url: https://seekingalpha.com/news/4583125-murphy-usa-signals-45-to-55-new-sites-in-2026-while-keeping-guidance-unchanged-amid-fuel
- date: ''
  title: Murphy USA Inc (MUSA-N) Press Releases
  url: https://www.theglobeandmail.com/investing/markets/stocks/MUSA-N/pressreleases/
- date: ''
  title: 'From Manual to Strategic: Murphy USA''s IR Transformation'
  url: https://q4blog.com/how-murphy-usa-unlocked-their-full-potential-with-q4/
- date: ''
  title: Murphy USA Q1 2026 earnings preview
  url: https://www.msn.com/en-us/money/savingandinvesting/murphy-usa-q1-2026-earnings-preview/ar-AA21X21Z?ocid=finance-verthp-feeds
- date: ''
  title: How Murphy USA is gearing up for the future
  url: https://www.cstoredive.com/news/how-murphy-usa-is-gearing-up-for-the-future/709562/
random_paper: 11
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/murphy-usa/murphy-usa-2026-06-20T185903.png
security:
- kind: domain-security
  name: Murphy USA Domain Security
  slug: murphy-usa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: murphy-usa
tags:
- Fortune 500
- Fuel Retail
- Convenience Stores
- Gas Stations
- Retail
- Loyalty Programs
- Energy
website: https://www.murphyusa.com
---
