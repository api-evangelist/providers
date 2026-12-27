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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/airhart-aeronautics/hosts/airhart-aeronautics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airhart-aeronautics-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://airhartaero.com/blog
- group: auth
  href: https://artifacts.apis.io/airhart-aeronautics/security/airhart-aeronautics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airhart-aeronautics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airhartaero.com/
coverage:
  checked: '2026-12-07'
  detail: Airhart Aeronautics provides aerospace components and does not expose a public API.
  evidence:
  - status: 308
    url: https://www.airhartaero.com/
  reason: not-a-software-company
  state: none
created: '2026-12-07'
description: Airhart Aeronautics designs and manufactures advanced aerospace components and avionics systems for commercial and defense applications. Founded in 2020 and backed by Y Combinator, the company focuses on innovative lightweight materials, autonomous flight control, and satellite integration. Their API platform provides access to product specifications, order management, and telemetry data for developers building aerospace solutions.
image: https://framerusercontent.com/images/6yqRlG8zmm9M7zERyACam11NBbI.png
layout: provider
modified: '2026-12-07'
name: Airhart Aeronautics
nav: Providers
network: true
overview: 'Airhart Aeronautics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Avionics, Manufacturing, and Y Combinator.


  Airhart Aeronautics'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance:
    conformance: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airhart-aeronautics/airhart-aeronautics-2026-12-08T092355.png
security:
- kind: domain-security
  name: Airhart Aeronautics Domain Security
  slug: airhart-aeronautics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airhart-aeronautics
tags:
- Aerospace
- Avionics
- Manufacturing
- Y Combinator
website: https://www.airhartaero.com/
---
