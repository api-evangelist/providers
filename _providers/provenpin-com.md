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
  href: https://artifacts.apis.io/provenpin-com/hosts/provenpin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/provenpin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/provenpin-com/vendors/provenpin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/provenpin-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/provenpin
- group: auth
  href: https://artifacts.apis.io/provenpin-com/security/provenpin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provenpin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://provenpin.com/
coverage:
  checked: '2026-11-22'
  detail: The provider's website returns a short static page with no API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://provenpin.com/
  reason: not-a-software-company
  state: none
created: '2026-11-22'
description: ProvenPin is a technology company currently on a temporary pause. The site states the service is paused and will return soon, with no active API endpoints available at this time. This placeholder description reflects the limited public information and the company’s intent to resume operations in the future.
layout: provider
modified: '2026-11-22'
name: ProvenPin
nav: Providers
network: true
overview: ProvenPin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, Placeholder, Pause, and Company.
random_paper: 37
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.09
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
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.1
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
  name: ProvenPin Domain Security
  slug: provenpin-com-domain-security
  summary_line: TLSv1.3
slug: provenpin-com
tags:
- Technology
- Placeholder
- Pause
- Company
website: https://provenpin.com/
---
