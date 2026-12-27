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
  href: https://artifacts.apis.io/vaqueromidstream/hosts/vaqueromidstream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaqueromidstream-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaqueromidstream.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://vaqueromidstream.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://vaqueromidstream.com/leadership/
- group: auth
  href: https://artifacts.apis.io/vaqueromidstream/security/vaqueromidstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaqueromidstream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaqueromidstream.com
coverage:
  checked: '2026-12-15'
  detail: Vaquero Midstream provides energy infrastructure services and does not expose a public API.
  evidence:
  - status: 0
    url: https://api.vaqueromidstream.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-14'
description: Vaquero Midstream is an independent, large‑scale rich gas gathering and processing business operating in the Southern Delaware Basin. It provides gathering, compression, processing, and marketing services for natural gas and associated liquids, supporting producers across the region with infrastructure and expertise. The company focuses on safety, environmental stewardship, and delivering reliable energy solutions to its partners and customers.
layout: provider
modified: '2026-12-14'
name: Vaquero Midstream
nav: Providers
network: true
overview: Vaquero Midstream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Natural Gas, Midstream, Infrastructure, and Gas Processing.
random_paper: 17
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vaquero Midstream Domain Security
  slug: vaqueromidstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vaqueromidstream
tags:
- Energy
- Natural Gas
- Midstream
- Infrastructure
- Gas Processing
website: https://vaqueromidstream.com
---
