---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/valar-atomics/security/valar-atomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valar-atomics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/valar-atomics/well-known/valar-atomics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valar-atomics-well-known.yml
- group: agent
  href: https://artifacts.apis.io/valar-atomics/llms/valar-atomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valar-atomics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.valaratomics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Valar-Atomics
- group: company
  title: ''
  type: Careers
  url: https://www.valaratomics.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valar-atomics/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/valaratomics
created: '2026-07-17'
description: Valar Atomics is a nuclear energy company developing high-temperature gas reactors (HTGR) with TRISO fuel, graphite moderators, and helium coolant, deployed as grid-independent gigasites of many small reactors that power heavy industry - hydrogen production via the sulfur-iodine cycle, AI data center power, industrial process heat, and clean synthetic hydrocarbon fuels via Fischer-Tropsch synthesis with captured CO2. Its Ward 250 test reactor is a partnership with the U.S. Department of Energy, the San Rafael Energy Research Center, and the State of Utah. Founded by Isaiah Taylor and backed by Initialized Capital, the company publishes no public API or developer surface as of July 2026.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valar-atomics.png
layout: provider
modified: '2026-07-21'
name: Valar Atomics
nav: Providers
network: true
overview: Valar Atomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Nuclear Energy, Energy, and Hydrogen.
random_paper: 11
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.6
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valar-atomics/valar-atomics-2026-09-02T165306.png
security:
- kind: domain-security
  name: Valar Atomics Domain Security
  slug: valar-atomics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: valar-atomics
tags:
- Company
- Climate
- Nuclear Energy
- Energy
- Hydrogen
- Synthetic Fuels
- Small Modular Reactor
website: https://www.valaratomics.com/
---
