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
  href: https://artifacts.apis.io/range-bio/hosts/range-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/range-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/range-bio/vendors/range-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/range-bio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://range.bio/news
- group: auth
  href: https://artifacts.apis.io/range-bio/security/range-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/range-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://range.bio
coverage:
  checked: '2026-12-24'
  detail: The provider's site https://range.bio returns HTML but no machine‑readable API specification was found.
  evidence:
  - status: 0
    url: https://api.range.bio/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Range Biotechnologies provides an end‑to‑end solution for translational proteomics and is developing next‑generation diagnostics. The company targets strategic partners, investors, and prospective employees interested in high‑throughput laboratory science and diagnostic research.
layout: provider
modified: '2026-12-20'
name: Range Biotechnologies
nav: Providers
network: true
overview: Range Biotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Proteomics, Diagnostics, Translational Research, and High‑throughput Laboratory Sciences.
random_paper: 4
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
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
  name: Range Biotechnologies Domain Security
  slug: range-bio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: range-bio
tags:
- Proteomics
- Diagnostics
- Translational Research
- High‑throughput Laboratory Sciences
website: https://range.bio
---
