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
api_count: 1
apis:
- description: RailRunner provides a logistics API (details behind login).
  name: RailRunner API
  slug: railrunner-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/railrunner/hosts/railrunner-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/railrunner-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.railrunner.com/
- group: auth
  href: https://artifacts.apis.io/railrunner/security/railrunner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/railrunner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://railrunner.com/
coverage:
  checked: '2026-12-20'
  detail: Developer portal redirects to a WordPress login page, preventing access to machine‑readable specs.
  evidence:
  - status: 302
    url: https://dev.railrunner.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: RailRunner is a rail products and services company that provides low‑cost intermodal transportation solutions to underserved markets worldwide. Its Terminal Anywhere system lets shippers combine the economics of rail with the flexibility of trucking and connects directly to the international containerized shipping network. The company serves a broad range of applications including short‑haul intermodal, feeder networks, inland terminals, and specialized container markets.
layout: provider
modified: '2026-12-20'
name: RailRunner
nav: Providers
network: true
overview: 'RailRunner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Intermodal Transportation, Rail Services, Container Shipping, and Low‑Cost Shipping.


  RailRunner''s developer surface includes documentation and 3 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RailRunner Domain Security
  slug: railrunner-domain-security
  summary_line: TLSv1.3
slug: railrunner
tags:
- Intermodal Transportation
- Rail Services
- Container Shipping
- Low‑Cost Shipping
website: https://railrunner.com/
---
