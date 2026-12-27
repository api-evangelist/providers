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
  href: https://artifacts.apis.io/orqa/security/orqa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orqa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orqafpv.com
- group: operate
  title: ''
  type: Support
  url: https://orqafpv.freshdesk.com/support/solutions
- group: company
  title: ''
  type: Blog
  url: https://orqafpv.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orqafpv.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/orqa/privacy/orqa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orqa-privacy-policy.yml
created: '2026-07-17'
description: Orqa is an aerial robotics company founded in 2018 and headquartered in Osijek, Croatia, that designs and manufactures mission-ready FPV (first-person view) drone systems for the defense and enterprise markets. With full vertical integration, Orqa builds every component in-house — tactical drones such as the MRM1-5 and MRM2-10, FPV goggles (FPV.One Pilot), controllers, simulators, and detection equipment — to keep its supply chain secure and its systems high-performance. The company is ISO 9001 certified and backed by Lightspeed Venture Partners (Seed round, 2024, partners Antoine Moyroud and Alexander Schmitt). As of this profile Orqa is a hardware manufacturer and does not publish a public developer API, SDKs, or a programmatic developer surface; this repository tracks it for identity and network completeness.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orqa.png
layout: provider
modified: '2026-07-20'
name: Orqa
nav: Providers
network: true
overview: 'Orqa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Robotics, FPV, and Defense.


  Orqa''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - croatia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orqa/orqa-2026-08-07T190951.png
security:
- kind: domain-security
  name: Orqa Domain Security
  slug: orqa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: orqa
tags:
- Company
- Drones
- Robotics
- FPV
- Defense
- Aerial Robotics
- Hardware
- Enterprise
website: https://orqafpv.com
---
