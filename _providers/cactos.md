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
  href: https://artifacts.apis.io/cactos/security/cactos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cactos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cactos.com
- group: commercial
  title: ''
  type: Pricing
  url: https://cactos.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://cactos.com/support
- group: company
  title: ''
  type: Blog
  url: https://cactos.com/resources
- group: start
  title: ''
  type: Login
  url: https://app.cactos.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cactos.com/privacy-policy
- group: company
  title: ''
  type: Partners
  url: https://cactos.com/become-partner
- group: operate
  title: ''
  type: Contact
  url: https://cactos.com/contact
- group: company
  title: ''
  type: About
  url: https://cactos.com/about-us
- group: company
  title: ''
  type: News
  url: https://cactos.com/news
- group: other
  href: https://artifacts.apis.io/cactos/privacy/cactos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cactos-privacy-policy.yml
created: '2026-07-17'
description: Cactos is a Finnish clean-energy company that designs, manufactures, and operates smart battery energy storage systems (BESS) for commercial, industrial, and grid-scale use. Its hardware line (Cactos Mylo commercial storage and Cactos Cardo backup power, built in part from second-life Tesla EV batteries) is paired with Cactos Spine, a cloud software platform that optimizes each unit for load shifting, peak shaving, demand-charge reduction, solar self-consumption, backup power during outages, and participation in electricity and grid-balancing markets. Cactos serves logistics, manufacturing, EV charging, agriculture, real estate, and commercial-property operators. It is a portfolio company of Union Square Ventures. As of this profile, Cactos publishes no public developer API, SDK, or API documentation; the Cactos Spine app at app.cactos.com is a customer-facing management console rather than a documented developer API.
image: https://cdn.prod.website-files.com/674b02957275f722dd749506/674b02957275f722dd74955c_cactos-logo.svg
layout: provider
modified: '2026-07-18'
name: Cactos
nav: Providers
network: true
overview: 'Cactos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Storage, Battery, and Clean Energy.


  Cactos'' developer surface includes pricing, support, engineering blog, product news, and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 6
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cactos/cactos-2026-07-25T204205.png
security:
- kind: domain-security
  name: Cactos Domain Security
  slug: cactos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cactos
tags:
- Company
- Energy
- Energy Storage
- Battery
- Clean Energy
- Grid
- Sustainability
- IoT
website: https://cactos.com
---
