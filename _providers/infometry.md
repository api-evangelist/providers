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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/infometry/well-known/infometry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infometry-well-known.yml
- group: other
  href: https://artifacts.apis.io/infometry/hosts/infometry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infometry-hosts.yml
- group: other
  href: https://artifacts.apis.io/infometry/vendors/infometry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infometry-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.infometry.net/tag/management/
- group: auth
  href: https://artifacts.apis.io/infometry/security/infometry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infometry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infometry.net/
- group: company
  title: ''
  type: Blog
  url: https://www.infometry.net/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://www.infometry.net/
- group: operate
  title: ''
  type: Support
  url: https://www.infometry.net/contact/
created: '2026-10-20'
description: Infometry provides enterprise data analytics and AI-driven solutions that transform raw data into actionable insights. Their platform offers cloud integration, advanced analytics, and AI capabilities to help businesses make smarter decisions. With a focus on data transformation, visualization, and predictive modeling, Infometry serves a range of industries seeking to leverage data for strategic advantage.
layout: provider
modified: '2026-10-20'
name: Infometry
nav: Providers
network: true
overview: 'Infometry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Analytics, Artificial Intelligence, Enterprise, and Solutions.


  Infometry''s developer surface includes engineering blog, documentation, support, and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 7.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.72
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infometry/infometry-2026-11-03T133801.png
security:
- kind: domain-security
  name: Infometry Domain Security
  slug: infometry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infometry
tags:
- Data
- Analytics
- Artificial Intelligence
- Enterprise
- Solutions
website: https://infometry.net/
---
