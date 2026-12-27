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
  href: https://artifacts.apis.io/project-greenland/hosts/project-greenland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/project-greenland-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://project-greenland.com/privacy-cookies-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://project-greenland.com/news/
- group: auth
  href: https://artifacts.apis.io/project-greenland/security/project-greenland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/project-greenland-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://project-greenland.com
coverage:
  checked: '2026-12-17'
  detail: Project Greenland provides environmental initiatives and does not expose a software API.
  evidence:
  - status: 200
    url: https://project-greenland.com
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: GREENLand is an innovative strategy aiming to create a microplastic‑free environment through digital cloud‑based systems. The project focuses on transforming ecosystems, reducing plastic pollution, and promoting sustainable practices worldwide. It offers resources, research, and community initiatives to support environmental stewardship and climate resilience.
image: https://project-greenland.com/wp-content/uploads/2024/03/close-up-shot-of-microplastics-placed-on-a-person-2023-11-27-05-21-51-utc2-1024x683.jpg
layout: provider
modified: '2026-12-17'
name: GREENLand - Microplastic free environment
nav: Providers
network: true
overview: GREENLand - Microplastic free environment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Environment, Sustainability, Climate, Community, and Technology.
random_paper: 28
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GREENLand - Microplastic free environment Domain Security
  slug: project-greenland-domain-security
  summary_line: TLSv1.3
slug: project-greenland
tags:
- Environment
- Sustainability
- Climate
- Community
- Technology
website: https://project-greenland.com
---
