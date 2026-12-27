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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lace Lithography provides advanced lithography solutions for semiconductor manufacturing.
  name: Lace Lithography API
  slug: lace-lithography-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lace-lithography/llms/lace-lithography-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lace-lithography-llms.txt
- group: agent
  href: https://artifacts.apis.io/lace-lithography/well-known/lace-lithography-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lace-lithography-well-known.yml
- group: other
  href: https://artifacts.apis.io/lace-lithography/hosts/lace-lithography-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lace-lithography-hosts.yml
- group: other
  href: https://artifacts.apis.io/lace-lithography/vendors/lace-lithography-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lace-lithography-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lace-lithography/security/lace-lithography-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lace-lithography-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lacelithography.com/
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on documented API host.
  evidence:
  - status: 525
    url: https://api.lacelithography.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Lace Lithography is a semiconductor patterning technology company focused on developing advanced lithography solutions that enable the next generation of chip manufacturing. Their mission is to power the next 100 years of semiconductor manufacturing by delivering ultra‑precise, high‑throughput patterning processes. The company aims to serve semiconductor fabs and research labs with innovative equipment and services that push the limits of miniaturization and performance.
image: https://framerusercontent.com/images/bqXwmowO5h1lop7TLtr5XO6lBM.png
layout: provider
modified: '2026-12-20'
name: Lace Lithography
nav: Providers
network: true
overview: Lace Lithography is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Lithography, Manufacturing, and Technology.
random_paper: 5
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lace Lithography Domain Security
  slug: lace-lithography-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lace-lithography
tags:
- Company
- Semiconductors
- Lithography
- Manufacturing
- Technology
website: https://lacelithography.com/
---
