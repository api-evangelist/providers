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
- description: Herald provides a shared memory platform where AI agents can report where they get stuck on websites.
  name: Herald API
  slug: herald-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/useherald-dev/llms/useherald-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useherald-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/useherald-dev/hosts/useherald-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useherald-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/useherald-dev/vendors/useherald-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useherald-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/useherald-dev/security/useherald-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useherald-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useherald.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://api.useherald.dev/mcp
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@useherald.dev
created: '2026-11-27'
description: Herald provides a shared memory platform where AI agents can report where they get stuck on websites. By collecting real‑world friction reports from agents, businesses gain insight into broken checkout flows, bot checks, and other usability issues. The service aggregates these reports, offers analytics, and helps agents avoid known dead‑ends, improving efficiency for both developers and online stores.
image: https://useherald.dev/og.png
layout: provider
modified: '2026-11-27'
name: Herald
nav: Providers
network: true
overview: 'Herald is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, Analytics, E-Commerce, and Monitoring.


  Herald''s developer surface includes documentation and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Herald Domain Security
  slug: useherald-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: useherald-dev
tags:
- Artificial Intelligence
- Agents
- Analytics
- E-Commerce
- Monitoring
website: https://useherald.dev/
---
