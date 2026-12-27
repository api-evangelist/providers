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
- description: Fintonic provides personal finance management services; API details are not publicly documented.
  name: Fintonic API
  slug: fintonic-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fintonic/llms/fintonic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintonic-llms.txt
- group: start
  title: ''
  type: Login
  url: https://www.fintonic.com/private/login
- group: company
  title: ''
  type: Blog
  url: https://www.fintonic.com/blog/
- group: other
  href: https://artifacts.apis.io/fintonic/hosts/fintonic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fintonic-hosts.yml
- group: other
  href: https://artifacts.apis.io/fintonic/vendors/fintonic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fintonic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fintonic/security/fintonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintonic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fintonic.com
coverage:
  checked: '2026-12-22'
  detail: All attempted OpenAPI spec URLs on api.fintonic.com returned 404, and no documentation host provides a machine‑readable spec.
  evidence:
  - status: 404
    url: https://api.fintonic.com/openapi.json
  - status: 404
    url: https://api.fintonic.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: 'Fintonic is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://static.fintonic.com/favicon/social-fintonic.png
layout: provider
modified: '2026-12-01'
name: Fintonic
nav: Providers
network: true
overview: 'Fintonic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Fintonic''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.6
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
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
  name: Fintonic Domain Security
  slug: fintonic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fintonic
tags:
- Company
website: https://fintonic.com
---
