---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.internationaltrucks.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.international.com/ — a different registrable domain (internationaltrucks.com -> international.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/navistar-international/security/navistar-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navistar-international-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/navistar-inc
- group: company
  title: ''
  type: Website
  url: https://www.internationaltrucks.com/
- group: company
  title: ''
  type: Website
  url: https://www.navistar.com/
created: '2026-03-24'
description: Navistar International is a holding company that produces International brand commercial and military trucks, proprietary diesel engines, and IC Bus brand school and commercial buses. The company is now part of Traton Group (a Volkswagen Group subsidiary). No public APIs have been identified at this time; the legacy navistar-international.com domain currently redirects to a parts marketplace.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/navistar-international.png
layout: provider
modified: '2026-04-28'
name: Navistar International
nav: Providers
network: true
overview: Navistar International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trucks, Commercial Vehicles, Manufacturing, and Fortune 500.
press:
- date: ''
  title: 'SEC: Navistar International and Former CEO Misled ...'
  url: https://www.sec.gov/newsroom/press-releases/2016-62
- date: ''
  title: Navistar and TuSimple partner to bring autonomous trucks ...
  url: https://telematicswire.net/navistar-and-tusimple-partner-to-bring-autonomous-trucks-to-market-navistar-invests-in-autonomous-trucking-company/
- date: ''
  title: Volkswagen Truck & Bus enters into strategic alliance with ...
  url: https://www.volkswagen-group.com/en/press-releases/volkswagen-truck-and-bus-enters-into-strategic-alliance-with-navistar-16423
- date: ''
  title: Navistar Makes Strides Toward Autonomous Technology ...
  url: https://www.prnewswire.com/news-releases/navistar-makes-strides-toward-autonomous-technology-for-hub-to-hub-transport-302086048.html
- date: ''
  title: International and PlusAI Accelerate Level 4 Autonomous ...
  url: https://news.international.com/2025-10-28-International-and-PlusAI-Accelerate-Level-4-Autonomous-Truck-Development-Powered-by-NVIDIA-DRIVE-AGX-Hyperion-Platform
random_paper: 37
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/navistar-international/navistar-international-2026-06-20T190103.png
security:
- kind: domain-security
  name: Navistar International Domain Security
  slug: navistar-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: navistar-international
tags:
- Trucks
- Commercial Vehicles
- Manufacturing
- Fortune 500
website: https://www.internationaltrucks.com/
---
