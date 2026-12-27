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
- description: Memonic API documentation
  name: Memonic API
  slug: memonic-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/memonic/hosts/memonic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memonic-hosts.yml
- group: other
  href: https://artifacts.apis.io/memonic/vendors/memonic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memonic-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.memonic.com/
- group: auth
  href: https://artifacts.apis.io/memonic/security/memonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memonic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memonic.com
coverage:
  checked: '2026-12-16'
  detail: Help site renders HTML without providing a machine‑readable OpenAPI spec despite probing common spec URLs.
  evidence:
  - status: 0
    url: https://api.memonic.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Memonic was a note‑taking and knowledge‑capture service that allowed users to save web clippings, PDFs and screenshots to a personal library. The company announced its service has been sunset, directing former customers to Squirro for data‑insight solutions. Support remains reachable via email for legacy inquiries.
layout: provider
modified: '2026-12-15'
name: Memonic
nav: Providers
network: true
overview: 'Memonic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Note Taking, Knowledge Management, Sunset, and Data Insights.


  Memonic''s developer surface includes documentation and 4 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Memonic Domain Security
  slug: memonic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: memonic
tags:
- Company
- Note Taking
- Knowledge Management
- Sunset
- Data Insights
website: https://memonic.com
---
