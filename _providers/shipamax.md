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
- description: Shipamax provides logistics and supply chain APIs as part of WiseTech Global. Documentation is not publicly machine-readable.
  name: Shipamax API
  slug: shipamax-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/shipamax/well-known/shipamax-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipamax-security.txt
- group: agent
  href: https://artifacts.apis.io/shipamax/well-known/shipamax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipamax-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipamax/hosts/shipamax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipamax-hosts.yml
- group: auth
  href: https://artifacts.apis.io/shipamax/security/shipamax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipamax-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: Documentation is only a JavaScript redirect page with no public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.shipamax.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Shipamax provides logistics and supply chain software solutions as part of WiseTech Global. It offers a platform that integrates shipping, freight forwarding, and customs compliance, enabling businesses to automate and optimize cargo operations. The service includes APIs for managing shipments, tracking containers, and handling documentation, supporting integration with enterprise systems. Shipamax aims to improve visibility, efficiency, and regulatory adherence across global trade workflows.
layout: provider
modified: '2026-11-30'
name: Shipamax
nav: Providers
network: true
overview: Shipamax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Supply Chain, and Freight.
random_paper: 19
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 5.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shipamax Domain Security
  slug: shipamax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: shipamax
tags:
- Company
- Logistics
- Supply Chain
- Freight
---
