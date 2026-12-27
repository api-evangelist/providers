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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rapyuta Robotics provides warehouse automation solutions and offers an API referenced in legacy documentation, but no current machine‑readable contract is publicly available.
  name: Rapyuta Robotics API
  slug: rapyuta-robotics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rapyuta-robotics/well-known/rapyuta-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rapyuta-robotics-well-known.yml
- group: other
  href: https://artifacts.apis.io/rapyuta-robotics/hosts/rapyuta-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rapyuta-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/rapyuta-robotics/vendors/rapyuta-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rapyuta-robotics-vendors.yml
- group: build
  href: https://artifacts.apis.io/rapyuta-robotics/packages/rapyuta-robotics-packages.yml
  title: ''
  type: SDKs
  url: packages/rapyuta-robotics-packages.yml
- group: build
  href: https://artifacts.apis.io/rapyuta-robotics/packages/rapyuta-robotics-packages.yml
  title: ''
  type: Packages
  url: packages/rapyuta-robotics-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rapyuta-robotics.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.rapyuta-robotics.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rapyuta-robotics
- group: auth
  href: https://artifacts.apis.io/rapyuta-robotics/security/rapyuta-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapyuta-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rapyuta-robotics.com
coverage:
  checked: '2026-12-24'
  detail: Documentation pages are publicly reachable but no OpenAPI, AsyncAPI, GraphQL, or gRPC specifications were found despite probing known locations.
  evidence:
  - status: 200
    url: https://www.rapyuta-robotics.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Rapyuta Robotics provides warehouse automation solutions, including ASRS systems and autonomous mobile robots (AMRs). Their modular platforms enable flexible, high‑performance material handling, aiming to make robotics accessible to enterprises of all sizes. The company emphasizes empathy‑driven automation to replace dirty, dull, and dangerous work, offering integrated software, patented picking stations, and scalable robot fleets for diverse industries.
image: https://www.rapyuta-robotics.com/wp-content/uploads/2022/06/rapyuta-robotics-logo.png
layout: provider
modified: '2026-12-20'
name: Rapyuta Robotics
nav: Providers
network: true
overview: 'Rapyuta Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse Automation, ASRS, and AMR.


  Rapyuta Robotics'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 9.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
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
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rapyuta Robotics Domain Security
  slug: rapyuta-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rapyuta-robotics
tags:
- Company
- Robotics
- Warehouse Automation
- ASRS
- AMR
website: https://www.rapyuta-robotics.com
---
