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
api_count: 1
apis:
- description: API reference not publicly documented; no machine-readable spec found.
  name: Venti Technologies API
  slug: venti-technologies-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/venti-technologies/hosts/venti-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/venti-technologies-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ventitech.ai/press
- group: auth
  href: https://artifacts.apis.io/venti-technologies/security/venti-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venti-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ventitechnologies.com
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.ventitechnologies.com/openapi.json
  - status: 0
    url: https://api.ventitech.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Venti Technologies is a technology company specializing in advanced airflow and ventilation solutions for commercial and industrial applications. Founded to innovate in energy-efficient air movement, the company offers a suite of products including smart vents, IoT-enabled airflow controllers, and analytics platforms that help clients monitor and optimize indoor air quality and system performance. Their services target building managers, HVAC contractors, and sustainability engineers seeking to reduce energy consumption while maintaining optimal environmental conditions.
layout: provider
modified: '2026-12-24'
name: Venti Technologies
nav: Providers
network: true
overview: Venti Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Airflow, IoT, Energy Efficiency, and HVAC.
random_paper: 39
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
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
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Venti Technologies Domain Security
  slug: venti-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: venti-technologies
tags:
- Company
- Airflow
- IoT
- Energy Efficiency
- HVAC
website: https://ventitechnologies.com
---
