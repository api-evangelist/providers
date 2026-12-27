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
- description: API for Dstillery's DS-1 audience platform, documented at the Dstillery docs site.
  name: Dstillery DS-1 API
  slug: dstillery-ds-1-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/media6degrees/vendors/media6degrees-vendors.yml
  title: ''
  type: Vendors
  url: vendors/media6degrees-vendors.yml
- group: other
  href: https://artifacts.apis.io/media6degrees/hosts/media6degrees-hosts.yml
  title: ''
  type: Hosts
  url: hosts/media6degrees-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/media6degrees
- group: auth
  href: https://artifacts.apis.io/media6degrees/security/media6degrees-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/media6degrees-domain-security.yml
coverage:
  checked: '2026-12-15'
  detail: Documentation is served as markdown with no machine‑readable OpenAPI/GraphQL spec, only human guides.
  evidence:
  - status: 200
    url: https://docs.dstillery.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: 'Media6degrees is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-15'
name: Media6degrees
nav: Providers
network: true
overview: Media6degrees is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 21
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.94
  coverage:
    artifact_dirs: 4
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
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Media6degrees Domain Security
  slug: media6degrees-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: media6degrees
tags:
- Company
website: https://equityzen.com/company/media6degrees
---
