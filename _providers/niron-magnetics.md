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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://nironmagnetics.com/
- group: company
  title: ''
  type: About
  url: https://nironmagnetics.com/about/
- group: company
  title: ''
  type: Blog
  url: https://nironmagnetics.com/news-press/
- group: company
  title: ''
  type: PressCoverage
  url: https://nironmagnetics.com/press-coverage/
- group: operate
  title: ''
  type: Contact
  url: https://nironmagnetics.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://nironmagnetics.com/careers/
- group: other
  title: ''
  type: Leadership
  url: https://nironmagnetics.com/leadership/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nironmagnetics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nironmagnetics.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/niron-magnetics-inc./
- group: company
  title: ''
  type: Twitter
  url: https://x.com/NironMagnetics
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@nironmagnetics1012/videos/
- group: agent
  href: https://artifacts.apis.io/niron-magnetics/llms/niron-magnetics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/niron-magnetics-llms.txt
- group: auth
  href: https://artifacts.apis.io/niron-magnetics/security/niron-magnetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niron-magnetics-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/niron-magnetics_stock/
- group: commercial
  href: https://artifacts.apis.io/niron-magnetics/terms/niron-magnetics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/niron-magnetics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/niron-magnetics/privacy/niron-magnetics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/niron-magnetics-privacy-policy.yml
coverage:
  checked: '2026-08-04'
  detail: Niron Magnetics manufactures Iron Nitride permanent magnets; its entire web presence is a WordPress marketing site whose only machine-readable endpoint is the stock WordPress /wp-json/ core route (oembed, jetpack, rankmath, HubSpot leadin) — there is no product API, no developer subdomain (api./developer./docs. all fail to resolve), and no published contract.
  evidence:
  - status: 200
    url: https://nironmagnetics.com/llms.txt
  - status: 404
    url: https://nironmagnetics.com/openapi.json
  - status: 404
    url: https://nironmagnetics.com/.well-known/agent-card.json
  - status: 0
    url: https://api.nironmagnetics.com/
  - status: 0
    url: https://developer.nironmagnetics.com/
  reason: not-a-software-company
  state: none
created: '2026-08-04'
description: 'Niron Magnetics is a U.S. advanced-manufacturing company commercializing high-performance permanent magnets made from Iron Nitride rather than rare-earth elements. Spun out of University of Minnesota and U.S. Department of Energy ARPA-E research and founded in 2013, the company holds 150+ patents around its Clean Earth Magnet technology and is building the first full-scale Iron Nitride magnet plant in Sartell, Minnesota, alongside its Minneapolis headquarters and a Washington, D.C. policy office. Its magnets target electric-motor, automotive, consumer-audio, industrial and defense applications, with announced collaborations including Stellantis, Moog, Aspina, FaitalPRO, MATTER and Bimotal. Niron Magnetics is a materials and hardware manufacturer: it publishes no developer program, no public API, and no machine-readable API contract.'
image: https://nironmagnetics.com/wp-content/uploads/2026/04/NironHrzGrnLogoBlckType-1.svg
layout: provider
modified: '2026-08-04'
name: Niron Magnetics
nav: Providers
network: true
overview: 'Niron Magnetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Advanced Materials, Permanent Magnets, and Rare Earth Alternatives.


  Niron Magnetics'' developer surface includes engineering blog, YouTube channel, and 15 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/niron-magnetics/niron-magnetics-2026-08-07T185336.png
security:
- kind: domain-security
  name: Niron Magnetics Domain Security
  slug: niron-magnetics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: niron-magnetics
tags:
- Company
- Manufacturing
- Advanced Materials
- Permanent Magnets
- Rare Earth Alternatives
- Electric Motors
- Clean Energy
- Industrial
- Defense
website: https://nironmagnetics.com/
---
