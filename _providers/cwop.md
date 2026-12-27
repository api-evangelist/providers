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
- group: other
  href: https://artifacts.apis.io/cwop/hosts/cwop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cwop-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cwop/security/cwop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cwop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.wxqa.com/
- group: start
  title: ''
  type: GettingStarted
  url: http://www.wxqa.com/SIGN-UP.html
coverage:
  checked: '2026-10-28'
  detail: The CWOP website provides weather data but offers no developer program or API documentation.
  evidence:
  - status: 200
    url: http://www.wxqa.com/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: The Citizen Weather Observer Program (CWOP) is a public‑private partnership that collects weather observations contributed by citizen volunteers worldwide. It makes these data available to weather services, homeland security, and researchers, while providing contributors feedback on data quality. The program operates through the wxqa.com website, offering maps, station lists, data quality tools, and resources for weather enthusiasts and amateur radio operators.
layout: provider
modified: '2026-10-28'
name: Citizen Weather Observer Program
nav: Providers
network: true
overview: 'Citizen Weather Observer Program is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Citizen Science, Data Collection, Public Private Partnership, and Community.


  Citizen Weather Observer Program''s developer surface includes getting-started guide and 3 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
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
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cwop/cwop-2026-11-03T125930.png
security:
- kind: domain-security
  name: Citizen Weather Observer Program Domain Security
  slug: cwop-domain-security
  summary_line: no transport/DNS hardening detected
slug: cwop
tags:
- Weather
- Citizen Science
- Data Collection
- Public Private Partnership
- Community
website: http://www.wxqa.com/
---
