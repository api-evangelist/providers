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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hexa3D
- group: other
  href: https://artifacts.apis.io/hexa3d/hosts/hexa3d-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hexa3d-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hexa3d/security/hexa3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hexa3d-domain-security.yml
coverage:
  checked: '2026-12-23'
  detail: 'Marked dead 2026-12-23: a secondary-market stub with no company website; hexa3d.io is a parked lander and hexa3d.com is listed for sale.'
  evidence:
  - status: parked lander
    url: https://hexa3d.io
  reason: defunct
  state: none
created: '2026-12-03'
description: Hexa3d is currently listed in the API Evangelist catalog with minimal publicly available information. Extensive attempts to locate an official corporate website, developer portal, or API documentation have been unsuccessful. The domain hexa3d.io redirects to a generic landing page that appears to be a domain parking service rather than an active company site. No verifiable online presence, documentation, or API endpoints could be identified, suggesting that Hexa3d does not maintain a public developer program or accessible APIs at this time.
layout: provider
modified: '2026-12-03'
name: Hexa3d
nav: Providers
network: true
overview: Hexa3d is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D, Modeling, Technology, and Placeholder.
random_paper: 13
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
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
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
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 2.5
  provenance: null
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
screenshot: https://apis.io/screenshots/hexa3d/hexa3d-2026-12-08T214459.png
security:
- kind: domain-security
  name: Hexa3d Domain Security
  slug: hexa3d-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hexa3d
tags:
- Company
- 3D
- Modeling
- Technology
- Placeholder
---
