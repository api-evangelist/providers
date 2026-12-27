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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/interlune/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.interlune.space/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interlune.space/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.interlune.space/news
- group: company
  title: ''
  type: Blog
  url: https://www.interlune.space/blog
- group: other
  href: https://artifacts.apis.io/interlune/hosts/interlune-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/interlune-hosts.yml
- group: other
  href: https://artifacts.apis.io/interlune/vendors/interlune-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/interlune-vendors.yml
- group: auth
  href: https://artifacts.apis.io/interlune/security/interlune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interlune-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.interlune.space
coverage:
  checked: '2026-12-23'
  detail: No machine-readable API specification was found at the provider's API host.
  evidence:
  - status: 0
    url: https://api.interlune.space/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Interlune is a technology company focused on providing innovative lunar data services and analytics platforms for space exploration and research. The company offers APIs that deliver real-time moon surface imagery, terrain models, and scientific datasets to developers, researchers, and commercial partners. By integrating satellite observations, rover telemetry, and AI-driven processing, Interlune enables advanced applications in navigation, resource mapping, and scientific discovery, supporting both governmental space agencies and private enterprises.
image: https://cdn.prod.website-files.com/6a305d355b2f0f2b8bae3a71/6aa0a02e362427db4dfffb5b_e4a2a0da150d5f49f412315f63265e8b_rover_large_fullframe.jpg
layout: provider
modified: '2026-12-04'
name: Interlune
nav: Providers
network: true
overview: 'Interlune is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Data, and Analytics.


  Interlune''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
    skills: unknown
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
screenshot: https://apis.io/screenshots/interlune/interlune-2026-12-08T220952.png
security:
- kind: domain-security
  name: Interlune Domain Security
  slug: interlune-domain-security
  summary_line: TLSv1.3 · HSTS
slug: interlune
tags:
- Company
- Space
- Data
- Analytics
website: https://www.interlune.space
---
