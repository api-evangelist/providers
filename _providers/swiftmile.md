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
  href: https://artifacts.apis.io/swiftmile/plans/swiftmile-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swiftmile-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swiftmile/rate-limits/swiftmile-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swiftmile-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/swiftmile/security/swiftmile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftmile-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/swiftmile/llms/swiftmile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftmile-llms.txt
- group: company
  title: ''
  type: Website
  url: https://swiftmile.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swiftmile-inc/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/swiftmile_stock/
coverage:
  checked: '2026-08-29'
  detail: swiftmile.com no longer serves the Swiftmile website — it answers HTTP 200 with a Nexcess hosting placeholder behind a TLS certificate issued for nxcli.net, has returned that same placeholder in every Internet Archive snapshot since 2025-07-09 (the real WordPress site was still live on 2025-04-21), every interior path including /wp-json/ now 404s, and no api., developer., docs., app., dashboard. or portal. subdomain resolves.
  evidence:
  - status: 200
    url: https://swiftmile.com/
  - status: 404
    url: https://swiftmile.com/wp-json/
  - status: 403
    url: https://swiftmile.com/.well-known/agent-card.json
  - status: 404
    url: https://swiftmile.com/openapi.json
  reason: defunct
  state: none
created: '2026-08-29'
description: Swiftmile is a California-based hardware and IoT company building universal charging and parking infrastructure for micromobility — docking stations that power, secure and organize shared and privately owned e-bikes and e-scooters, including solar-powered units and integrated digital advertising panels. Founded around 2014 and headquartered on the San Francisco Peninsula, it supplied secure charging docks to the New York City DOT public e-bike charging pilot alongside PopWheels and Swobbee. Company interviews describe a fleet- and battery-management backend with integrations offered to micromobility operators, but Swiftmile has never published a public developer program, API reference, SDK, or machine-readable contract of any kind, and as of 2026-08-29 swiftmile.com no longer serves the company website at all — the domain answers with a Nexcess hosting placeholder and a TLS certificate that does not match the hostname.
layout: provider
modified: '2026-08-29'
name: Swiftmile
nav: Providers
network: true
overview: Swiftmile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Micromobility, EV Charging, Transportation, and IoT.
plans:
- name: Swiftmile Plans Pricing
  plan_count: 0
  slug: swiftmile-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Swiftmile Rate Limits
  slug: swiftmile-rate-limits
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swiftmile/swiftmile-2026-09-02T161356.png
security:
- kind: domain-security
  name: Swiftmile Domain Security
  slug: swiftmile-domain-security
  summary_line: no transport/DNS hardening detected
slug: swiftmile
tags:
- Company
- Micromobility
- EV Charging
- Transportation
- IoT
- Hardware
- Smart Cities
- Fleet Management
website: https://swiftmile.com/
---
