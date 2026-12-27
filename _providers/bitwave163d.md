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
  href: https://artifacts.apis.io/bitwave163d/hosts/bitwave163d-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitwave163d-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitwave163d/vendors/bitwave163d-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitwave163d-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bitwave163d/security/bitwave163d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitwave163d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/bitwave163d
coverage:
  checked: '2026-09-28'
  detail: Bitwave's website provides documentation but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://www.bitwave.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: 'Bitwave163d is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling. No public website or documentation could be located despite searches of equityzen.com, Google, Bing, and other search engines. The company appears only as a listing in secondary-market data sources, and no API endpoints, developer portals, or other online resources were discovered.'
layout: provider
modified: '2026-09-28'
name: Bitwave163d
nav: Providers
network: true
overview: Bitwave163d is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Finance, and Startups.
random_paper: 8
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 5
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
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.6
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
security:
- kind: domain-security
  name: Bitwave163d Domain Security
  slug: bitwave163d-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bitwave163d
tags:
- Company
- Technology
- Finance
- Startups
website: https://equityzen.com/company/bitwave163d
---
