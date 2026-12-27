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
  href: https://artifacts.apis.io/bestmile/security/bestmile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestmile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bestmile.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bestmile
coverage:
  checked: '2026-08-17'
  detail: bestmile.com refuses HTTPS entirely and its HTTP/80 root serves a Gandi.net registrar parking page; api., docs., developer., platform. and app.bestmile.com are NXDOMAIN, and the surviving github.com/Bestmile org holds only forks of third-party OSS (secor, alpakka, chimney, squants) with no spec or SDK, because ZF Friedrichshafen absorbed the technology into SCALAR in November 2021.
  evidence:
  - status: 0
    url: https://bestmile.com/
  - status: 200
    url: http://bestmile.com/
  - status: 200
    url: http://bestmile.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/bestmile
  - status: 404
    url: https://pypi.org/pypi/bestmile/json
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Bestmile was a Swiss fleet-orchestration SaaS company, spun out of EPFL in Lausanne in 2014, whose cloud platform planned, dispatched and optimized mixed fleets of autonomous and human-driven vehicles for on-demand mobility and transit operators. The platform was described by the company as API-first, with documented Fleet, Booking and Transportation APIs for integrating operator booking apps, fleet-management systems and traveler-information systems. The company no longer operates: ZF Friedrichshafen acquired Bestmile''s technology in November 2021 and folded it into its own SCALAR fleet-orchestration platform, so any successor API belongs to ZF rather than to Bestmile. As of 2026-08-17 bestmile.com is a parked Gandi.net registrar domain that refuses HTTPS, and no developer portal, documentation, OpenAPI, package or /.well-known surface survives. Surfaced originally as a Partech portfolio company.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bestmile.png
layout: provider
modified: '2026-08-17'
name: Bestmile
nav: Providers
network: true
overview: Bestmile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Mobility, Fleet Orchestration, and Autonomous Vehicles.
random_paper: 13
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.46
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bestmile Domain Security
  slug: bestmile-domain-security
  summary_line: no transport/DNS hardening detected
slug: bestmile
tags:
- Company
- Applicative Saas
- Mobility
- Fleet Orchestration
- Autonomous Vehicles
- Transportation
- Mobility As A Service
website: https://bestmile.com/
---
