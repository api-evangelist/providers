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
  href: https://artifacts.apis.io/phantom-space/security/phantom-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phantom-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phantomspace.com/
- group: company
  title: ''
  type: About
  url: https://phantomspace.com/about-us/
- group: other
  title: ''
  type: Products
  url: https://phantomspace.com/products/
- group: operate
  title: ''
  type: Contact
  url: https://phantomspace.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://phantomspace.bamboohr.com/careers
- group: company
  title: Phantom News
  type: Blog
  url: https://phantomspace.com/phantom-news/
- group: company
  title: Site RSS feed
  type: BlogFeeds
  url: https://phantomspace.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/phantom-space
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/phantomspace/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/phantomspaceco/
coverage:
  checked: '2026-08-05'
  detail: Phantom Space builds Daytona launch vehicles and satellite buses and sells launch capacity and spacecraft builds by direct contract — its entire public surface is a twelve-page WordPress marketing site where no api./docs./developer. subdomain even resolves in DNS, and the only machine-readable endpoint on the origin is bare WordPress core at /wp-json.
  evidence:
  - status: 404
    url: https://phantomspace.com/openapi.json
  - status: 404
    url: https://phantomspace.com/.well-known/agent-card.json
  - status: 404
    url: https://phantomspace.com/.well-known/security.txt
  - status: 404
    url: https://phantomspace.com/llms.txt
  - status: 200
    url: https://phantomspace.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Phantom Space Corporation is an American space transportation and satellite manufacturing company founded in 2019 and headquartered at 1816 S Research Loop in Tucson, Arizona. Co-founded by Jim Cantrell, Michael D'Angelo and Michal Prywata, it is developing the Daytona family of small-lift orbital launch vehicles — Daytona I, II and III — alongside modular satellite buses, spacecraft manufacturing and constellation deployment services, pursuing a mass-manufacturing, fully US-based supply chain approach to launch and spacecraft production. The company acquired StratSpace and Micro Aerospace Solutions in 2021 to build out its satellite supply chain. Phantom Space sells launch capacity and satellite build programs through direct commercial contracts; it publishes no public developer program, API, SDK or machine-readable specification of any kind.
image: https://phantomspace.com/wp-content/uploads/2024/12/Phantom-Space-Logo-BW-Black-clear.png
layout: provider
modified: '2026-08-05'
name: Phantom Space
nav: Providers
network: true
overview: 'Phantom Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Satellite, and Spacecraft.


  Phantom Space''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phantom-space/phantom-space-2026-09-02T151129.png
security:
- kind: domain-security
  name: Phantom Space Domain Security
  slug: phantom-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phantom-space
tags:
- Company
- Space
- Aerospace
- Satellite
- Spacecraft
- Launch Services
- Small Satellites
- Manufacturing
website: https://phantomspace.com/
---
