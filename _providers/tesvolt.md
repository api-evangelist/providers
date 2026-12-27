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
api_count: 1
apis:
- description: TESVOLT provides energy storage systems and digital infrastructure; no public machine‑readable API contract was found.
  name: TESVOLT API
  slug: tesvolt-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tesvolt/well-known/tesvolt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tesvolt-well-known.yml
- group: other
  href: https://artifacts.apis.io/tesvolt/hosts/tesvolt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tesvolt-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tesvolt.com/de/datenschutz.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.tesvolt.com/de/news/
- group: auth
  href: https://artifacts.apis.io/tesvolt/security/tesvolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesvolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tesvolt.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.tesvolt.com/api/mcp
  - status: 200
    url: https://www.tesvolt.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: TESVOLT AG is a German manufacturer and system integrator providing commercial, industrial, agricultural and municipal energy storage solutions. They deliver complete, cyber‑secure systems including battery cabinets, digital infrastructure, energy management software, and energy trading platforms. The company serves partners across Europe, offering planning tools, installation services, and specialist support for renewable energy integration.
image: https://www.tesvolt.com/_media/_processed_/e6/c3/95/TESVOLT_HQ_Wittenberg_Quelle-TESVOLT_4314_1920x1920.jpg?v=e629219b
layout: provider
modified: '2026-12-23'
name: TESVOLT AG
nav: Providers
network: true
overview: TESVOLT AG is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Battery Storage, Energy Management, Industrial Energy, Energy Trading, and Grid Services.
random_paper: 25
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 13.2
      score: 9.7
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.07
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TESVOLT AG Domain Security
  slug: tesvolt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tesvolt
tags:
- Battery Storage
- Energy Management
- Industrial Energy
- Energy Trading
- Grid Services
- IoT
- Commercial Energy
website: https://www.tesvolt.com/
---
