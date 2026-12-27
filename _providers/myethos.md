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
  href: https://artifacts.apis.io/myethos/hosts/myethos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myethos-hosts.yml
- group: auth
  href: https://artifacts.apis.io/myethos/security/myethos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myethos-domain-security.yml
coverage:
  checked: '2026-12-15'
  detail: Attempts to fetch OpenAPI specifications from https://api.myethos.cn returned no response, and no documentation host is known.
  evidence:
  - status: 0
    url: https://api.myethos.cn/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Myethos is a technology company based in China that focuses on providing enterprise solutions for financial institutions and other large organizations. Public information about its services and APIs is limited, and attempts to locate an official website or documentation have resulted in redirects to domain parking pages and error responses. The primary domain associated with the company, myethos.cn, leads to a parked page with no substantive content. No verifiable developer portal, documentation site, or API reference could be found despite extensive probing of common documentation hosts and well‑known endpoints. This lack of accessible resources suggests that Myethos does not currently expose public APIs or provide machine‑readable specifications for external developers, and its online presence remains minimal.
layout: provider
modified: '2026-12-14'
name: Myethos
nav: Providers
network: true
overview: Myethos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Finance, China, and Enterprise.
random_paper: 17
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.48
  coverage:
    artifact_dirs: 7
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
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 2.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Myethos Domain Security
  slug: myethos-domain-security
  summary_line: no transport/DNS hardening detected
slug: myethos
tags:
- Company
- Technology
- Finance
- China
- Enterprise
---
