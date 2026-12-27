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
- group: agent
  href: https://artifacts.apis.io/bunchtechnology/llms/bunchtechnology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bunchtechnology-llms.txt
- group: auth
  href: https://artifacts.apis.io/bunchtechnology/well-known/bunchtechnology-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bunchtechnology-status-security.txt
- group: agent
  href: https://artifacts.apis.io/bunchtechnology/well-known/bunchtechnology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bunchtechnology-well-known.yml
- group: other
  href: https://artifacts.apis.io/bunchtechnology/hosts/bunchtechnology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bunchtechnology-hosts.yml
- group: other
  href: https://artifacts.apis.io/bunchtechnology/vendors/bunchtechnology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bunchtechnology-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.iot.bunchtech.io/
- group: company
  title: ''
  type: Blog
  url: https://www.bunchtech.io/blog
- group: auth
  href: https://artifacts.apis.io/bunchtechnology/security/bunchtechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunchtechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bunchtech.io
coverage:
  checked: '2026-10-06'
  detail: No developer program or API documentation is publicly available.
  evidence:
  - status: 200
    url: https://www.bunchtech.io
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Bunchtechnology (Bunch Tech) provides enterprise IoT solutions for intelligent real‑estate and smart building management. It designs, procures, and deploys multi‑sensor ecosystems that reduce operational costs, improve occupant experiences, and enable data‑driven building automation across energy, air quality, occupancy, leak detection, and more. The company serves large‑scale commercial properties, offering plug‑and‑play device access, cloud integration, and consulting to simplify IoT deployments and accelerate digital transformation.
layout: provider
modified: '2026-10-06'
name: Bunchtechnology
nav: Providers
network: true
overview: 'Bunchtechnology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Smart Buildings, and Real Estate.


  Bunchtechnology''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 8.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 23.8
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bunchtechnology/bunchtechnology-2026-11-03T122754.png
security:
- kind: domain-security
  name: Bunchtechnology Domain Security
  slug: bunchtechnology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bunchtechnology
tags:
- Company
- IoT
- Smart Buildings
- Real Estate
website: https://www.bunchtech.io
---
