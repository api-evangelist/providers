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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/markovianprotocol-com/llms/markovianprotocol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markovianprotocol-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/markovianprotocol-com/well-known/markovianprotocol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/markovianprotocol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/markovianprotocol-com/hosts/markovianprotocol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/markovianprotocol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/markovianprotocol-com/vendors/markovianprotocol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/markovianprotocol-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarkovianProtocol
- group: auth
  href: https://artifacts.apis.io/markovianprotocol-com/security/markovianprotocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markovianprotocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markovianprotocol.com/
created: '2026-11-17'
description: Markovian Protocol, operated by SigmaSynth LLC, provides a transparency platform that records, verifies, and publishes organizational claims about their systems. It aggregates public data, runs independent scripts to re‑measure claims, and stores results in immutable logs anchored to Bitcoin and public repositories. The site offers measurement papers, datasets on Hugging Face, and source code on GitHub, all openly accessible for scrutiny and reuse.
layout: provider
modified: '2026-11-17'
name: Markovian Protocol
nav: Providers
network: true
overview: Markovian Protocol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transparency, Data, Open Source, and Research.
random_paper: 14
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/markovianprotocol-com/markovianprotocol-com-2026-12-08T230224.png
security:
- kind: domain-security
  name: Markovian Protocol Domain Security
  slug: markovianprotocol-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: markovianprotocol-com
tags:
- Company
- Transparency
- Data
- Open Source
- Research
website: https://markovianprotocol.com/
---
