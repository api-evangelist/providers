---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RailRoute provides journey planning APIs as described on their website. No public machine‑readable contract was found.
  name: RailRoute API
  slug: railroute-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/railroute-in/llms/railroute-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/railroute-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/railroute-in/well-known/railroute-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/railroute-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/railroute-in/hosts/railroute-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/railroute-in-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.railroute.in/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.railroute.in/legal/privacy
- group: auth
  href: https://artifacts.apis.io/railroute-in/security/railroute-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/railroute-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://railroute.in/
coverage:
  checked: '2026-11-22'
  detail: MCP endpoint requires POST and returns 405 to GET, indicating authentication is required for API access.
  evidence:
  - status: 405
    url: https://www.railroute.in/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-22'
description: RailRoute provides a comprehensive train, flight, and bus journey planning service for India, offering real‑time seat availability, waitlist alternatives, and multi‑modal travel options. Users can search across train routes, airlines, and bus operators, view live status, and receive AI‑generated travel suggestions. The platform aggregates data from Indian Railways, airline partners, and bus services, presenting it through a web interface and mobile app, while maintaining clear disclosures about data sources and affiliations.
image: https://www.railroute.in/og-default.png
layout: provider
modified: '2026-11-22'
name: RailRoute
nav: Providers
network: true
overview: RailRoute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Transportation, India, and Journey Planner.
random_paper: 3
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: RailRoute Domain Security
  slug: railroute-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: railroute-in
tags:
- Travel
- Transportation
- India
- Journey Planner
website: https://railroute.in/
---
