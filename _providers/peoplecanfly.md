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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peoplecanfly.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peoplecanfly.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://peoplecanfly.com/news/
- group: company
  title: ''
  type: Blog
  url: https://peoplecanfly.com/blog/
- group: other
  href: https://artifacts.apis.io/peoplecanfly/hosts/peoplecanfly-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peoplecanfly-hosts.yml
- group: auth
  href: https://artifacts.apis.io/peoplecanfly/security/peoplecanfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peoplecanfly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peoplecanfly.com
coverage:
  checked: '2026-12-23'
  detail: api.peoplecanfly.com returned 404 for all attempted OpenAPI spec URLs and no API documentation host was discovered.
  evidence:
  - status: 404
    url: https://api.peoplecanfly.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-18'
description: 'People Can Fly is a global video game development studio that creates and publishes action‑oriented video games, including titles such as Gears of War: E‑Day, Outriders, Lost Rift, and Bulletstorm VR. It develops games for platforms like PC, consoles, and VR in collaboration with partners such as Microsoft, Sony, 2K Games, and Krafton, and sells them to gamers worldwide.'
image: https://peoplecanfly.com/wp-content/uploads/2020/12/outriders-keyart-1200x630-1.png
layout: provider
modified: '2026-12-18'
name: Peoplecanfly
nav: Providers
network: true
overview: 'Peoplecanfly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video Games, Game Development, Action Games, Unreal Engine, and Publishing.


  Peoplecanfly''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peoplecanfly Domain Security
  slug: peoplecanfly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peoplecanfly
tags:
- Video Games
- Game Development
- Action Games
- Unreal Engine
- Publishing
- Virtual Reality
website: https://peoplecanfly.com
---
