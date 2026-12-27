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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/metawave/llms/metawave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metawave-llms.txt
- group: agent
  href: https://artifacts.apis.io/metawave/well-known/metawave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metawave-well-known.yml
- group: other
  href: https://artifacts.apis.io/metawave/hosts/metawave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metawave-hosts.yml
- group: other
  href: https://artifacts.apis.io/metawave/vendors/metawave-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metawave-vendors.yml
- group: auth
  href: https://artifacts.apis.io/metawave/security/metawave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metawave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metawave.io
coverage:
  checked: '2026-12-16'
  detail: Metawave is a consultancy with no public API surface.
  evidence:
  - status: 200
    url: https://www.metawave.io
  reason: tenant-only
  state: none
created: '2026-12-15'
description: Metawave Management Consultancy helps businesses navigate disruptive technologies in both physical and virtual spaces. The consultancy offers engagements to pinpoint business opportunities, apply intelligent solutions, and implement leading technologies. Their services assist companies in spotting new market opportunities and emerging trends, using data‑driven insights to build durable competitive advantages for their clients.
image: https://static.wixstatic.com/media/0110d3_0a033ea8cd4843d093fb07ddef2c79a7%7Emv2.png/v1/fit/w_2500,h_1330,al_c/0110d3_0a033ea8cd4843d093fb07ddef2c79a7%7Emv2.png
layout: provider
modified: '2026-12-15'
name: Metawave
nav: Providers
network: true
overview: Metawave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consultancy, Technology, Business-Strategy, and Innovation.
random_paper: 18
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.59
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
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Metawave Domain Security
  slug: metawave-domain-security
  summary_line: TLSv1.3 · HSTS
slug: metawave
tags:
- Company
- Consultancy
- Technology
- Business-Strategy
- Innovation
website: https://www.metawave.io
---
