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
  type: BlogRSS
  url: https://teradar.com/feed/
- group: company
  title: ''
  type: Website
  url: https://teradar.com/
- group: other
  title: ''
  type: Products
  url: https://teradar.com/products/
- group: company
  title: ''
  type: About
  url: https://teradar.com/company/
- group: operate
  title: ''
  type: ContactUs
  url: https://teradar.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://teradar.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teradar.com/privacy-policy/
- group: other
  title: ''
  type: Media
  url: https://teradar.com/media/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teradar
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UChtcEwZbyk1GWgO2cWNf2ew
- group: other
  title: ''
  type: Sitemap
  url: https://teradar.com/sitemap_index.xml
- group: agent
  href: https://artifacts.apis.io/teradar/llms/teradar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teradar-llms.txt
- group: auth
  href: https://artifacts.apis.io/teradar/security/teradar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teradar-domain-security.yml
- group: company
  title: ''
  type: InvestorProfile
  url: https://forgeglobal.com/teradar_stock/
- group: other
  href: https://artifacts.apis.io/teradar/privacy/teradar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teradar-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Teradar sells terahertz sensor silicon and modules to automakers and defense primes, not software — the whole public site is a nine-page WordPress marketing brochure whose only machine-readable surfaces are a Yoast-generated llms.txt and the CMS's own /wp-json/ endpoint, and api./docs./developer. teradar.com do not resolve in DNS.
  evidence:
  - status: 200
    url: https://teradar.com/llms.txt
  - status: 404
    url: https://teradar.com/developers
  - status: 404
    url: https://teradar.com/openapi.json
  - status: 404
    url: https://teradar.com/.well-known/agent-card.json
  - status: 0
    url: https://api.teradar.com/
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Teradar is a Boston, Massachusetts semiconductor and sensing company founded in 2020 by Matthew Carey, Gregory Charvat and Nicholas Saiz that is commercializing terahertz-band vision sensors for vehicles, defense and security screening. Its Modular Terahertz Engine (MTE) is an all-solid-state chip architecture built from proprietary transmit (TX), receive (RX) and Teracore processing silicon, delivering 0.13-degree native angular resolution at 300+ meters in day, night, rain, fog and snow, positioned to sit alongside cameras and to displace radar and lidar in SAE L1-L5 driver assistance and autonomy programs. The company emerged from stealth in late 2025 with a $150M Series B led by VXI Capital with Ibex Investors, Capricorn Investment Group, The Engine Ventures and Lockheed Martin Ventures, and is working with global OEMs and Tier-One suppliers toward a 2028 model-year launch. Teradar is a hardware and silicon company: it publishes a marketing site and product specification
  sheets, but no public developer program, API, SDK, or machine-readable interface contract.'
image: https://teradar.com/wp-content/themes/teradar-theme/assets/images/teradar-logo-grey.svg
layout: provider
modified: '2026-10-06'
name: Teradar
nav: Providers
network: true
overview: 'Teradar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sensors, Semiconductors, Terahertz, and Automotive.


  Teradar''s developer surface includes YouTube channel and 14 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/teradar/teradar-2026-09-02T163131.png
security:
- kind: domain-security
  name: Teradar Domain Security
  slug: teradar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teradar
tags:
- Company
- Sensors
- Semiconductors
- Terahertz
- Automotive
- Autonomous Vehicles
- Radar
- LiDAR
- Perception
- Defense
- Hardware
website: https://teradar.com/
---
