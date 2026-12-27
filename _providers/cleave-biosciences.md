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
- group: other
  href: https://artifacts.apis.io/cleave-biosciences/hosts/cleave-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleave-biosciences-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cleave-biosciences/security/cleave-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleave-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleavetherapeutics.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://cleavetherapeutics.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Cleave Biosciences is a biotech company focused on developing innovative cellular therapies and tools for genome editing. The company aims to accelerate research and therapeutic development by providing advanced platforms for precise DNA manipulation, high-throughput screening, and data-driven insights. Backed by NEA and part of the API Evangelist network, Cleave Biosciences seeks to empower scientists with cutting‑edge technologies to advance precision medicine and functional genomics.
layout: provider
modified: '2026-10-22'
name: Cleave Biosciences
nav: Providers
network: true
overview: Cleave Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Genomics, Cellular Therapy, Platform, and NEA-backed.
random_paper: 28
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.08
  coverage:
    artifact_dirs: 6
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
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cleave Biosciences Domain Security
  slug: cleave-biosciences-domain-security
  summary_line: TLSv1.3
slug: cleave-biosciences
tags:
- Biotechnology
- Genomics
- Cellular Therapy
- Platform
- NEA-backed
website: https://cleavetherapeutics.com
---
