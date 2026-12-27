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
  href: https://artifacts.apis.io/redwood-materials/security/redwood-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redwood-materials-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/redwood-materials/llms/redwood-materials-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redwood-materials-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.redwoodmaterials.com/
- group: company
  title: ''
  type: About
  url: https://www.redwoodmaterials.com/about/
- group: company
  title: ''
  type: News
  url: https://www.redwoodmaterials.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.redwoodmaterials.com/news/
- group: company
  title: ''
  type: Partners
  url: https://www.redwoodmaterials.com/partner-with-us/
- group: company
  title: ''
  type: Careers
  url: https://www.redwoodmaterials.com/join/
- group: start
  title: Redwood Partner Portal (auto recyclers, AWS Cognito)
  type: Login
  url: https://portal.redwoodmaterials.com/
- group: operate
  title: ''
  type: Contact
  url: mailto:press@redwoodmaterials.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redwoodmaterials.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redwoodmaterials
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/redwood-materials/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RedwoodMat/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/redwoodmaterials/
- group: other
  title: ''
  type: Sustainability
  url: https://www.redwoodmaterials.com/materials/
- group: company
  title: Forge Global secondary-market listing
  type: Investors
  url: https://forgeglobal.com/redwood-materials_stock/
- group: other
  href: https://artifacts.apis.io/redwood-materials/privacy/redwood-materials-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redwood-materials-privacy-policy.yml
created: '2026-08-02'
description: 'Redwood Materials is a Carson City, Nevada battery materials company founded in 2017 by former Tesla CTO JB Straubel. It operates a domestic circular supply chain for lithium-ion batteries: collecting and recycling end-of-life EV, consumer, micromobility and stationary-storage batteries, refining the recovered lithium, nickel, cobalt and copper, and remanufacturing anode copper foil and cathode active material for North American cell producers. Through Redwood Energy it also deploys second-life battery energy storage systems for data centers and the grid. Redwood runs the Tahoe Campus in Northern Nevada, the Carolina Campus outside Charleston, South Carolina, and an R&D center in San Francisco, and works with Panasonic, Toyota, GM, BMW, VW/Audi, Rivian, Caterpillar, Isuzu and Lime. Redwood publishes no public developer API, OpenAPI, SDK or MCP server; its only machine-facing surface is a gated AWS Cognito partner portal used by automotive dismantlers to price and sell end-of-life
  battery packs.'
image: https://a.storyblok.com/f/170040/3840x2160/8b86e266ab/battery_packs_2.png/m/1200x630
layout: provider
modified: '2026-08-02'
name: Redwood Materials
nav: Providers
network: true
overview: 'Redwood Materials is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Recycling, Critical Minerals, Energy Storage, and Electric Vehicles.


  Redwood Materials'' developer surface includes product news, engineering blog, and 16 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 11.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 10.4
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
screenshot: https://apis.io/screenshots/redwood-materials/redwood-materials-2026-09-02T153207.png
security:
- kind: domain-security
  name: Redwood Materials Domain Security
  slug: redwood-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redwood-materials
tags:
- Company
- Battery Recycling
- Critical Minerals
- Energy Storage
- Electric Vehicles
- Circular Economy
- Manufacturing
- Supply Chain
- Sustainability
- Cleantech
- Materials
website: https://www.redwoodmaterials.com/
---
