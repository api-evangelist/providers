---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/3d-robotics/plans/3d-robotics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/3d-robotics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/3d-robotics/rate-limits/3d-robotics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/3d-robotics-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.3dr.com/
- group: company
  title: ''
  type: About
  url: https://www.3dr.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://docs.3dr.com/
- group: operate
  title: ''
  type: Support
  url: https://store.3dr.com/contact-us/
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/E9XgqbpeGP
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.3dr.com/irc/privacy-policy
- group: other
  title: ''
  type: X-Store
  url: https://store.3dr.com/
- group: other
  title: ''
  type: X-SecondaryMarket
  url: https://forgeglobal.com/3d-robotics_stock/
- group: build
  href: https://artifacts.apis.io/3d-robotics/packages/3d-robotics-packages.yml
  title: ''
  type: Packages
  url: packages/3d-robotics-packages.yml
- group: design
  href: https://artifacts.apis.io/3d-robotics/lifecycle/3d-robotics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/3d-robotics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/3d-robotics/conformance/3d-robotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/3d-robotics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/3d-robotics/conformance/3d-robotics-conformance.yml
  title: ''
  type: Compliance
  url: conformance/3d-robotics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/3d-robotics/security/3d-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3d-robotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/3d-robotics/llms/3d-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3d-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/3d-robotics/privacy/3d-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3d-robotics-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: 3DR, Inc. is an electronics manufacturer — docs.3dr.com / 3dr.wiki is a 61-page hardware knowledge base (autopilots, GNSS, telemetry, DroneCAN accessories) with no API reference, and the only machine endpoint on any 3DR host is BigCommerce's own storefront GraphQL on the store tenant, which answers 401 "GraphQL credentials were missing"; the web API the pre-2023 3D Robotics ran at api.3drobotics.com is NXDOMAIN.
  evidence:
  - status: 404
    url: https://3dr.wiki/openapi.json
  - status: 404
    url: https://docs.3dr.com/llms.txt
  - status: 404
    url: https://www.3dr.com/.well-known/api-catalog
  - status: 401
    url: https://store.3dr.com/graphql
  - status: 0
    url: https://api.3drobotics.com/
  reason: not-a-software-company
  state: none
created: '2026-09-05'
description: '3DR, Inc. is an American designer and manufacturer of electronic systems for unmanned vehicles, drones and UAVs, based in Chula Vista, California, and focused on open-source and open-hardware flight control: Control N1 / Control Zero / Pixracer Pro autopilots, Location One and ZED-F9P RTK GNSS receivers, SiK and Dualband Wi-Fi telemetry radios, DroneCAN power modules and sensors, ESCs, and an ArduRemoteID-based Remote ID module. The company states on its own site that "3DR Inc was a distinct entity before the year 2023" and does not support products sold under the earlier 3D Robotics label (Solo, Site Scan, DroneKit). Its published surface is a hardware knowledge base and a storefront; it operates no public web API.'
image: https://framerusercontent.com/assets/AIVTA0StByUN8m9CoyeXOFCN3E.jpg
layout: provider
modified: '2026-09-05'
name: 3DR
nav: Providers
network: true
overview: '3DR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, UAV, Robotics, and Hardware.


  3DR''s developer surface includes documentation, support, and 15 more developer resources.'
plans:
- name: 3DR Plans Pricing
  plan_count: 0
  slug: 3d-robotics-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: 3DR Rate Limits
  slug: 3d-robotics-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3d-robotics/3d-robotics-2026-10-11T092048.png
security:
- kind: domain-security
  name: 3DR Domain Security
  slug: 3d-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 3d-robotics
tags:
- Company
- Drones
- UAV
- Robotics
- Hardware
- Autopilots
- GNSS
- Telemetry
- Electronics Manufacturing
- Open Source Hardware
website: https://www.3dr.com/
---
