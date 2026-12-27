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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/onehope/llms/onehope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onehope-llms.txt
- group: other
  href: https://artifacts.apis.io/onehope/hosts/onehope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onehope-hosts.yml
- group: other
  href: https://artifacts.apis.io/onehope/vendors/onehope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onehope-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.onehope.com/login
- group: auth
  href: https://artifacts.apis.io/onehope/security/onehope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onehope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onehope.com/
- group: company
  title: ''
  type: Blog
  url: https://www.onehope.com/blog
coverage:
  checked: '2026-12-17'
  detail: No public API contract discovered; attempts to fetch OpenAPI spec at api.onehope.com returned no response.
  evidence:
  - status: 0
    url: https://api.onehope.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: OneHope is a faith‑based organization offering spiritual resources, online courses, and community support aimed at helping individuals deepen their relationship with God. The site provides a store, blog, audio‑video Bibles, health resources, and a free trial for its Gospel Champions Course, emphasizing personal growth, spiritual fulfillment, and Christian teachings.
layout: provider
modified: '2026-12-17'
name: OneHope
nav: Providers
network: true
overview: 'OneHope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  OneHope''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    mcp: derived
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
  name: OneHope Domain Security
  slug: onehope-domain-security
  summary_line: TLSv1.3 · DMARC
slug: onehope
tags:
- Company
website: https://www.onehope.com/
---
