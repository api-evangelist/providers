---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An unauthenticated remote Model Context Protocol server served from Lunar Outpost's own host and advertised by the company's llms.txt as its "Site MCP Endpoint". It exposes nine tools that let an agen
  name: Lunar Outpost Site MCP Server
  slug: lunar-outpost-site-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.lunaroutpost.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.lunaroutpost.com/
- group: agent
  href: https://artifacts.apis.io/lunar-outpost/llms/lunar-outpost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lunar-outpost-llms.txt
- group: agent
  href: https://artifacts.apis.io/lunar-outpost/mcp/lunar-outpost-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lunar-outpost-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lunar-outpost/authentication/lunar-outpost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lunar-outpost-authentication.yml
- group: design
  href: https://artifacts.apis.io/lunar-outpost/conventions/lunar-outpost-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lunar-outpost-conventions.yml
- group: design
  href: https://artifacts.apis.io/lunar-outpost/conformance/lunar-outpost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lunar-outpost-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lunar-outpost/security/lunar-outpost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunar-outpost-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lunar-outpost/plans/lunar-outpost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lunar-outpost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lunar-outpost/rate-limits/lunar-outpost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lunar-outpost-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lunaroutpost.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.lunaroutpost.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lunaroutpost.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lunaroutpost.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/lunar-outpost/terms/lunar-outpost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lunar-outpost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lunar-outpost/privacy/lunar-outpost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lunar-outpost-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/lunar-outpost/data-license/lunar-outpost-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lunar-outpost-data-license.yml
created: '2026-08-25'
description: 'Lunar Outpost is a space robotics company founded in 2017 and headquartered in Golden, Colorado, with additional operations in Australia and Luxembourg. It builds lunar surface mobility and robotic infrastructure — the MAPP (Mobile Autonomous Prospecting Platform) rover, which operated at the lunar South Pole in 2025 as the first commercial rover on another planetary body, and the Eagle and Pegasus Lunar Terrain Vehicles developed for NASA''s Artemis programme. Alongside the hardware it ships an integrated mission-operations software suite: Stargate, a spaceflight-proven command, control and communication platform that reached TRL 9 with 99.998% uptime on Lunar Voyage 1; Starweave (formerly MARS), a distributed autonomy and mesh-networking layer built under AFRL and AFWERX contract for coordinating heterogeneous robotic fleets in GPS-denied environments; and Spark, an AI mission-operations assistant. None of these products expose a public API, developer portal or machine-readable
  specification — Lunar Outpost sells to government and defence customers rather than through a self-serve developer channel. Its only public machine-readable surfaces are a Wix platform-generated llms.txt and an unauthenticated site MCP endpoint.'
image: https://static.wixstatic.com/media/8a6459_c44b42e2b82b44249f6a3a9fa12cd670~mv2.png/v1/fit/w_2500,h_1330,al_c/8a6459_c44b42e2b82b44249f6a3a9fa12cd670~mv2.png
layout: provider
mcp_servers:
- description: A live, unauthenticated remote MCP server served from Lunar Outpost's own host at https://www.lunaroutpost.com/_api/mcp, advertised by the company's published llms.txt as its "Site MCP Endpoint". Veri
  name: Lunar Outpost Site MCP Server
  slug: lunar-outpost-site-mcp-server
modified: '2026-10-06'
name: Lunar Outpost
nav: Providers
network: true
overview: 'Lunar Outpost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Space, Robotics, Aerospace, Lunar Exploration, and Autonomous Systems.


  Lunar Outpost''s developer surface includes authentication, engineering blog, support, and 14 more developer resources.'
plans:
- name: Lunar Outpost Plans Pricing
  plan_count: 0
  slug: lunar-outpost-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Lunar Outpost Rate Limits
  slug: lunar-outpost-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 18.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lunar-outpost/lunar-outpost-2026-09-02T150337.png
security:
- kind: authentication
  name: Lunar Outpost Authentication
  slug: lunar-outpost-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Lunar Outpost Domain Security
  slug: lunar-outpost-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lunar-outpost
tags:
- Space
- Robotics
- Aerospace
- Lunar Exploration
- Autonomous Systems
- Mission Control
- Defense
- Satellite
- Artificial Intelligence
- Company
website: https://www.lunaroutpost.com/
---
