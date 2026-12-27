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
- group: company
  title: ''
  type: Website
  url: https://aeronext.com/
- group: company
  title: ''
  type: Blog
  url: https://aeronext.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://aeronext.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://aeronext.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aeronext.com/policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aeronext
- group: agent
  href: https://artifacts.apis.io/aeronext/llms/aeronext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeronext-llms.txt
- group: build
  href: https://artifacts.apis.io/aeronext/packages/aeronext-packages.yml
  title: ''
  type: Packages
  url: packages/aeronext-packages.yml
- group: commercial
  href: https://artifacts.apis.io/aeronext/plans/aeronext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aeronext-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aeronext/rate-limits/aeronext-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aeronext-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/aeronext/security/aeronext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeronext-domain-security.yml
- group: other
  href: https://artifacts.apis.io/aeronext/privacy/aeronext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeronext-privacy-policy.yml
coverage:
  checked: '2026-09-10'
  detail: 'Aeronext licenses drone airframe technology (4D GRAVITY) to manufacturers and, through NEXT DELIVERY Inc., sells the SkyHub logistics service and its TMS to municipalities - it runs software but ships no developer program: /developers, /api and /docs all 404 on aeronext.com, the SkyHub TMS app at tms.skyhub.jp is a sign-in-only React SPA that returns the same index.html for /openapi.json and /api-docs, and its only public integration (SkyHub TMS to KDDI Smart Drone UTM) was arranged bilaterally with no published contract.'
  evidence:
  - status: 404
    url: https://aeronext.com/developers
  - status: 404
    url: https://aeronext.com/api
  - status: 404
    url: https://aeronext.com/docs/
  - status: 404
    url: https://aeronext.com/openapi.json
  - status: 404
    url: https://aeronext.co.jp/openapi.json
  - status: 200
    url: https://tms.skyhub.jp/openapi.json
  - status: 404
    url: https://skyhub.jp/.well-known/agent-card.json
  - status: 200
    url: https://aeronext.co.jp/llms.txt
  reason: no-developer-program
  state: none
created: '2026-09-10'
description: Aeronext Inc. (株式会社エアロネクスト) is a Tokyo-based industrial drone technology startup, founded April 2017 by Keisuke Toji in Ebisu-Nishi, Shibuya-ku. Its core product is 4D GRAVITY(R), a patented airframe design that separates the flight unit from the payload unit and actively controls the center of gravity, improving stability, flight efficiency and payload performance. Aeronext monetizes through technology licensing and joint development — the Next-series airframes (AirTruck, LogiAir, PD4B-M-AN with PRODRONE) are built by licensee manufacturers — rather than through software. Its subsidiary NEXT DELIVERY Inc. operates SkyHub(R), a drone-plus-ground smart logistics platform co-developed with Seino Holdings and deployed across Japanese municipalities, with the SkyHub TMS system and a SkyHub Provider License program. Aeronext publishes no public developer program, API reference or machine-readable API contract.
image: https://aeronext.com/wp-content/themes/aeronext_re/public/assets/img/icon/aeronext-logo.png
layout: provider
modified: '2026-09-10'
name: Aeronext
nav: Providers
network: true
overview: 'Aeronext is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, UAV, Logistics, and Last Mile Delivery.


  Aeronext''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Aeronext Plans Pricing
  plan_count: 0
  slug: aeronext-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Aeronext Rate Limits
  slug: aeronext-rate-limits
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aeronext/aeronext-2026-10-11T092936.png
security:
- kind: domain-security
  name: Aeronext Domain Security
  slug: aeronext-domain-security
  summary_line: TLSv1.3
slug: aeronext
tags:
- Company
- Drones
- UAV
- Logistics
- Last Mile Delivery
- Transportation
- Robotics
- Aerospace
- Supply Chain
- Japan
website: https://aeronext.com/
---
