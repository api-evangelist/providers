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
  href: https://artifacts.apis.io/powerlight-technologies/security/powerlight-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerlight-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powerlighttech.com/
- group: company
  title: ''
  type: Blog
  url: https://powerlighttech.com/media/
- group: company
  title: ''
  type: BlogRSS
  url: https://powerlighttech.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://powerlighttech.com/contact-form/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PowerLightTech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/powerlight-technologies/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/PowerLightTech
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PowerLightTech
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Powerlight_Technologies
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/powerlight-technologies_stock/
coverage:
  checked: '2026-08-26'
  detail: PowerLight Technologies sells laser power-beaming hardware (power-over-fiber and free-space kilowatt laser links) and publishes no developer surface at all — its 22-page WordPress marketing site has no developer, API, docs or pricing page, no api/developer/docs subdomain resolves, every /.well-known/ and spec path 404s, and its GitHub org (PowerLightTech) holds only a .github repo and a fork of a third-party Sorensen power-supply driver. The only machine-readable surface on the domain is the default WordPress core /wp-json/ endpoint, which is the CMS's, not a PowerLight API.
  evidence:
  - status: 404
    url: https://powerlighttech.com/openapi.json
  - status: 404
    url: https://powerlighttech.com/.well-known/agent-card.json
  - status: 200
    url: https://powerlighttech.com/page-sitemap.xml
  - status: 200
    url: https://api.github.com/orgs/PowerLightTech/repos
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: PowerLight Technologies is an American engineering company headquartered in Kent, Washington that develops laser power beaming systems — wireless transmission of kilowatt-level electrical power over free space and over optical fiber. Founded as LaserMotive and renamed in 2017, the company builds power-over-fiber and free-space laser power links for defense unmanned aerial systems, telecom sites, temporary and disaster power, smart-grid applications, and lunar and satellite power distribution, including work under DARPA's LunA-10 program. Its products are hardware energy-transmission systems rather than software, and the company publishes no public developer program, API, or machine-readable API contract.
image: https://powerlighttech.com/wp-content/uploads/2024/06/IMG_3454-scaled.jpg
layout: provider
modified: '2026-08-26'
name: PowerLight Technologies
nav: Providers
network: true
overview: 'PowerLight Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Wireless Power, Power Beaming, and Lasers.


  PowerLight Technologies'' developer surface includes engineering blog, support, YouTube channel, and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.15
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/powerlight-technologies/powerlight-technologies-2026-09-02T151844.png
security:
- kind: domain-security
  name: PowerLight Technologies Domain Security
  slug: powerlight-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: powerlight-technologies
tags:
- Company
- Energy
- Wireless Power
- Power Beaming
- Lasers
- Aerospace
- Defense
- Space
- Telecommunications
- Hardware
website: https://powerlighttech.com/
---
