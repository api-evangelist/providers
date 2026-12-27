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
- description: API for Pontoro platform (no public machine‑readable spec discovered)
  name: Pontoro API
  slug: pontoro-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pontoro/hosts/pontoro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pontoro-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pontoro.com/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pontoro
- group: auth
  href: https://artifacts.apis.io/pontoro/security/pontoro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pontoro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pontoro.com/
created: '2026-12-19'
description: Pontoro provides an automated liquidity pool platform for private funds, enabling asset managers to unlock capital and distribute it to investors. The service offers rule‑based liquidity, secondary market access, and tools for managing private‑fund interests, aiming to improve capital formation and investor reach across institutional and retail channels.
layout: provider
modified: '2026-12-19'
name: Pontoro
nav: Providers
network: true
overview: Pontoro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Liquidity, Private Funds, Asset Management, and Technology.
random_paper: 25
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pontoro Domain Security
  slug: pontoro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pontoro
tags:
- Finance
- Liquidity
- Private Funds
- Asset Management
- Technology
website: https://pontoro.com/
---
