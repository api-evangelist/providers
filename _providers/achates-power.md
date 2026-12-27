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
  href: https://artifacts.apis.io/achates-power/security/achates-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/achates-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://achatespower.com/
- group: company
  title: ''
  type: Blog
  url: https://achatespower.com/news-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://achatespower.com/news-blog/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://achatespower.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://achatespower.com/wp-content/uploads/2020/03/achates_power_terms_and_conditions.pdf
- group: company
  title: ''
  type: Careers
  url: https://achatespower.com/careers/
- group: company
  title: ''
  type: About
  url: https://achatespower.com/about-achates-power/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/achates-power_stock/
coverage:
  checked: '2026-08-06'
  detail: Achates Power licenses opposed-piston engine hardware designs and simulation tooling to OEMs under contract; its entire 26-page WordPress sitemap contains no developer, API or docs page, its only partner surface is a supplier-application contact form, and no api/developer/docs subdomain resolves in DNS.
  evidence:
  - status: 404
    url: https://achatespower.com/openapi.json
  - status: 404
    url: https://achatespower.com/.well-known/agent-card.json
  - status: 404
    url: https://achatespower.com/.well-known/security.txt
  - status: 404
    url: https://achatespower.com/llms.txt
  - status: 200
    url: https://achatespower.com/page-sitemap.xml
  - status: 200
    url: https://achatespower.com/supplier-portal/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: Achates Power is a San Diego, California engine technology company founded in 2004 by Dr. James Lemke and John Walton that develops opposed-piston, two-stroke compression-ignition engine architecture and licenses the resulting engine designs, development tools, simulation software and patents to engine manufacturers and OEMs. Its engines target passenger vehicles, medium and heavy-duty commercial trucks, military vehicles, and off-road and power-generation applications, and the company has claimed fuel-efficiency improvements of as much as 30 percent over conventional engines at comparable or better emissions. Achates Power has received U.S. Army TARDEC, Department of Energy and ARPA-E funding and partners with engine manufacturers such as Fairbanks Morse. It is a privately held hardware and engineering licensing business and publishes no public developer program, API, or machine-readable API artifacts.
image: https://achatespower.com/wp-content/uploads/2019/10/AchatesPower_Logo_RBG.svg
layout: provider
modified: '2026-08-06'
name: Achates Power
nav: Providers
network: true
overview: 'Achates Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Engines, Manufacturing, and Clean Technology.


  Achates Power''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/achates-power/achates-power-2026-08-07T160824.png
security:
- kind: domain-security
  name: Achates Power Domain Security
  slug: achates-power-domain-security
  summary_line: DMARC
slug: achates-power
tags:
- Company
- Automotive
- Engines
- Manufacturing
- Clean Technology
- Transportation
- Defense
- Power Generation
website: https://achatespower.com/
---
