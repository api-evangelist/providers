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
  href: https://artifacts.apis.io/usa-rare-earth/security/usa-rare-earth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usa-rare-earth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usare.com/
- group: company
  title: ''
  type: About
  url: https://www.usare.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://www.usare.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://www.usare.com/newsroom/
- group: operate
  title: ''
  type: PressReleases
  url: https://investors.usare.com/news-events/news-releases
- group: company
  title: ''
  type: BlogFeeds
  url: https://www.usare.com/feed/
- group: company
  title: ''
  type: Investors
  url: https://investors.usare.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.usare.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usarareearth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usare.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usare.com/standard-terms-and-conditions-of-usa-rare-earth-llc/
- group: commercial
  href: https://artifacts.apis.io/usa-rare-earth/terms/usa-rare-earth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usa-rare-earth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usa-rare-earth/privacy/usa-rare-earth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usa-rare-earth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usa-rare-earth/eligibility/usa-rare-earth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usa-rare-earth-eligibility.yml
coverage:
  checked: '2026-08-05'
  detail: USA Rare Earth makes physical goods — sintered NdFeB magnets and rare earth oxides/metals — and www.usare.com is a WordPress marketing site whose only machine-readable endpoint is the /wp-json index; every spec and /.well-known/ path 404s and the site's own WordPress REST content routes answer 401 rest_forbidden, so there is no developer surface to profile.
  evidence:
  - status: 404
    url: https://www.usare.com/openapi.json
  - status: 404
    url: https://www.usare.com/.well-known/agent-card.json
  - status: 401
    url: https://www.usare.com/wp-json/wp/v2/posts
  - status: 404
    url: https://www.usare.com/llms.txt
  - status: 404
    url: https://investors.usare.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'USA Rare Earth, Inc. (Nasdaq: USAR) is an American critical-minerals and advanced-materials company building a domestic mine-to-magnet rare earth supply chain. It operates a 310,000 sq. ft. sintered neodymium-iron-boron (NdFeB) permanent magnet manufacturing facility in Stillwater, Oklahoma, and holds the Round Top heavy rare earth and critical minerals deposit in Hudspeth County, West Texas. The company produces rare earth elements, oxides, metals and sintered permanent magnets for defense, automotive, robotics, industrial and clean-energy customers, with the stated aim of reducing U.S. dependence on offshore rare earth processing and magnet production. It is a materials producer and manufacturer, not a software or data company, and publishes no public developer program, API, or machine-readable interface.'
image: https://www.usare.com/wp-content/uploads/2026/03/usare-main-logo.png
layout: provider
modified: '2026-08-05'
name: USA Rare Earth
nav: Providers
network: true
overview: USA Rare Earth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Rare Earth, Critical Minerals, Advanced Materials, and Permanent Magnets.
random_paper: 17
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.8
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
screenshot: https://apis.io/screenshots/usa-rare-earth/usa-rare-earth-2026-09-02T165223.png
security:
- kind: domain-security
  name: USA Rare Earth Domain Security
  slug: usa-rare-earth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usa-rare-earth
tags:
- Company
- Rare Earth
- Critical Minerals
- Advanced Materials
- Permanent Magnets
- Mining
- Manufacturing
- Supply Chain
- Defense
- Energy
website: https://www.usare.com/
---
