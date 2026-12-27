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
  href: https://artifacts.apis.io/glasspoint/security/glasspoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glasspoint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.glasspoint.com/
- group: company
  title: ''
  type: About
  url: https://www.glasspoint.com/about
- group: other
  title: ''
  type: Product
  url: https://www.glasspoint.com/technology
- group: other
  title: ''
  type: Customers
  url: https://www.glasspoint.com/projects
- group: company
  title: ''
  type: News
  url: https://www.glasspoint.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.glasspoint.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.glasspoint.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/glasspoint-inc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/glasspointsolar
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Glasspointsolar
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/glasspoint_stock/
coverage:
  checked: '2026-08-22'
  detail: GlassPoint sells enclosed-trough solar thermal plants and Steam-as-a-Service contracts for industrial heat, and its entire web presence is a 24-page Squarespace marketing and press site with no developer, docs, or API section in its own sitemap and no GitHub organization.
  evidence:
  - status: 200
    url: https://www.glasspoint.com/sitemap.xml
  - status: 404
    url: https://www.glasspoint.com/openapi.json
  - status: 404
    url: https://www.glasspoint.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/glasspoint
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'GlassPoint is an industrial solar process heat company founded in 2009 that designs, builds, owns and operates enclosed-trough solar thermal systems delivering steam to industrial customers under a Steam-as-a-Service model. Its enclosed trough places mirrors inside a glasshouse to cut capital cost and wind loading, and it has delivered commercial solar process steam since the Amal project in Oman went online in 2012, followed by Miraah and the Ma''aden Solar I project in Saudi Arabia. The company sells decarbonized industrial heat and energy plants, not software: it operates a marketing and press site at glasspoint.com and publishes no developer program, API, SDK, or machine-readable specification of any kind.'
image: https://static1.squarespace.com/static/622ba70eb380531fbf6cb5df/t/6a3931508a10fa02d8b47a27/1784668758101/GlassPoint-social-1200x630.jpg?format=1500w
layout: provider
modified: '2026-08-22'
name: GlassPoint
nav: Providers
network: true
overview: 'GlassPoint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Solar, Industrial, and Sustainability.


  GlassPoint''s developer surface includes product news, YouTube channel, and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.31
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/glasspoint/glasspoint-2026-09-02T145605.png
security:
- kind: domain-security
  name: GlassPoint Domain Security
  slug: glasspoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glasspoint
tags:
- Company
- Energy
- Solar
- Industrial
- Sustainability
- Clean Energy
- Manufacturing
- Oil and Gas
website: https://www.glasspoint.com/
---
