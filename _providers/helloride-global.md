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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/helloride-global/well-known/helloride-global-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helloride-global-well-known.yml
- group: other
  href: https://artifacts.apis.io/helloride-global/hosts/helloride-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helloride-global-hosts.yml
- group: auth
  href: https://artifacts.apis.io/helloride-global/security/helloride-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helloride-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helloride-global.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.helloride-global.com/help-center/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.helloride-global.com/help-center/
- group: company
  title: ''
  type: Blog
  url: https://www.helloride-global.com/news-promotion/
created: '2026-12-13'
description: Helloride Global provides micromobility solutions, offering electric scooter and bike sharing services across multiple Asian markets. The company focuses on sustainable urban transportation, integrating a mobile app for ride booking, real‑time vehicle tracking, and a suite of safety and insurance features. It operates in Singapore, Australia, Hong Kong, and Malaysia, partnering with local municipalities and businesses to expand its fleet and promote eco‑friendly travel.
image: https://www.helloride-global.com/wp-content/uploads/2024/08/HelloRide-Social-Share-Image.jpg
layout: provider
modified: '2026-12-13'
name: Helloride Global
nav: Providers
network: true
overview: 'Helloride Global is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Micromobility, Transportation, Sustainability, and Asia.


  Helloride Global''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Helloride Global Domain Security
  slug: helloride-global-domain-security
  summary_line: TLSv1.3
slug: helloride-global
tags:
- Company
- Micromobility
- Transportation
- Sustainability
- Asia
website: https://www.helloride-global.com
---
