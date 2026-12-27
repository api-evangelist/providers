---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/spacemakerai-com/hosts/spacemakerai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spacemakerai-com-hosts.yml
- group: other
  title: Autodesk Forma
  type: Successor
  url: https://www.autodesk.com/products/forma/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spacemakerai
coverage:
  checked: '2026-12-23'
  detail: 'Spacemaker was absorbed into Autodesk as Autodesk Forma: www.spacemakerai.com no longer completes a TLS handshake (its last archived page reads ''Spacemaker has a new home''), spacemaker.ai redirects to autodesk.com/products/forma, and the former spacemakerai GitHub org is now branded Autodesk Forma.'
  evidence:
  - status: 000 (TLS connect error, curl exit 35)
    url: https://www.spacemakerai.com/
  - status: 301
    url: http://www.spacemakerai.com/
  - status: 200
    url: https://web.archive.org/web/20230426212202/https://www.spacemakerai.com/
  - status: 200
    url: https://api.github.com/orgs/spacemakerai
  reason: defunct
  state: none
created: '2026-12-23'
description: Spacemaker was an Oslo-based proptech company that built cloud-based, AI-assisted generative design software for early-stage site planning, letting architects, developers and urban planners explore massing, sunlight, wind, noise and view analyses. Autodesk acquired Spacemaker in late 2020 and the product continues as Autodesk Forma; spacemakerai.com, the address listed in Atomico's portfolio, announced 'Spacemaker has a new home' pointing to Autodesk by 2023 and its HTTPS endpoint no longer completes a TLS handshake. Spacemaker published no public API of its own; the successor's developer surface (Forma APIs and the embedded-view SDK) is Autodesk Platform Services. This record duplicates the catalog's existing `spacemaker` provider.
layout: provider
modified: '2026-12-23'
name: Spacemaker
nav: Providers
network: true
overview: Spacemaker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Generative Design, Architecture, and Urban Planning.
random_paper: 18
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: spacemakerai-com
tags:
- Company
- PropTech
- Generative Design
- Architecture
- Urban Planning
- Acquired
- Defunct
---
