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
  href: https://artifacts.apis.io/voliro-ag/hosts/voliro-ag-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voliro-ag-hosts.yml
- group: other
  href: https://artifacts.apis.io/voliro-ag/vendors/voliro-ag-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voliro-ag-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voliro.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.voliro.com/en_US/whats-new
- group: company
  title: ''
  type: Blog
  url: https://voliro.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.voliro.com/
- group: auth
  href: https://artifacts.apis.io/voliro-ag/security/voliro-ag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voliro-ag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voliro.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.voliro.com/mcp
  - status: 200
    url: https://voliro.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Voliro AG provides drone-enabled non‑destructive testing solutions, offering the Voliro T aerial robotic platform for asset owners and inspection service providers to conduct faster, safer inspections of industrial assets such as turbines, storage tanks, flare stacks, and powerline towers.
image: https://cdn.voliro.com/wp-content/uploads/2024/04/Facebook-debugger.jpg
layout: provider
modified: '2026-12-24'
name: Voliro AG
nav: Providers
network: true
overview: 'Voliro AG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drone Inspection and Non-Destructive Testing.


  Voliro AG''s developer surface includes changelog, engineering blog, documentation, and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 14.3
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
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voliro AG Domain Security
  slug: voliro-ag-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: voliro-ag
tags:
- Drone Inspection
- Non-Destructive Testing
website: https://voliro.com
---
