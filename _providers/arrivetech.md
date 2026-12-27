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
  href: https://artifacts.apis.io/arrivetech/security/arrivetech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrivetech-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arrivetech/llms/arrivetech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arrivetech-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.arriveai.com/
- group: company
  title: ''
  type: About
  url: https://www.arriveai.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.arriveai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.arriveai.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arriveai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.termsfeed.com/live/a14c73d9-ad66-4fd9-aa7f-a4b0f0f3b0dc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.termsfeed.com/live/129c7035-bb28-4c6d-b463-87264126bb07
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.arriveai.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.arriveai.com/press-releases
- group: other
  title: ''
  type: MediaCoverage
  url: https://www.arriveai.com/media-coverage
- group: other
  title: ''
  type: IntellectualProperty
  url: https://www.arriveai.com/intellectual-property
- group: company
  title: ''
  type: Careers
  url: https://www.arriveai.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arriveai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/arrive_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Arrive_AI
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/ArriveAI/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/arrive_ai/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/arrivetech_stock/
- group: commercial
  href: https://artifacts.apis.io/arrivetech/terms/arrivetech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arrivetech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arrivetech/privacy/arrivetech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arrivetech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arrivetech/eligibility/arrivetech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arrivetech-eligibility.yml
coverage:
  checked: '2026-08-06'
  detail: Arrive AI sells a smart-mailbox network but publishes nothing for developers — the word "API" appears nowhere on www.arriveai.com, /developers, /docs, /api, /graphql and /openapi.json all 404, every api./docs./developer./partners. subdomain fails to resolve, and the only integration route is an "integrating with or building on Arrive AI's network" option on the marketing contact form.
  evidence:
  - status: 404
    url: https://www.arriveai.com/developers
  - status: 404
    url: https://www.arriveai.com/openapi.json
  - status: 404
    url: https://www.arriveai.com/.well-known/agent-card.json
  - status: 200
    url: https://www.arriveai.com/solution
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'Arrive AI (Nasdaq: ARAI) is an autonomous last-mile delivery company headquartered in Fishers, Indiana, founded by Dan O''Toole and originally operating as DroneDek. Its patented Autonomous Last Mile (ALM) platform is anchored by the Arrive Point, an AI-powered smart mailbox that accepts and dispatches parcels to and from drones, ground robots and human couriers, with temperature-controlled compartments, real-time tracking, smart logistics alerts and chain-of-custody controls aimed at healthcare, pharmacy and e-commerce logistics. The company markets hardware plus a network service; as of this profile it publishes no public developer program, API reference or machine-readable specification.'
image: https://cdn.prod.website-files.com/67c5de33fe42ad3c82b5dbd6/69c56c61748119558955dff3_ArriveAI_Logo.png
layout: provider
modified: '2026-08-06'
name: Arrive AI
nav: Providers
network: true
overview: 'Arrive AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Last Mile Delivery, Autonomous Delivery, and Drones.


  Arrive AI''s developer surface includes engineering blog, support, YouTube channel, and 20 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arrivetech/arrivetech-2026-08-07T161735.png
security:
- kind: domain-security
  name: Arrive AI Domain Security
  slug: arrivetech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arrivetech
tags:
- Company
- Logistics
- Last Mile Delivery
- Autonomous Delivery
- Drones
- Robotics
- Smart Lockers
- Healthcare Logistics
- Supply Chain
- IoT
website: https://www.arriveai.com/
---
