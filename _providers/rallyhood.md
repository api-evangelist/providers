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
- group: operate
  href: https://artifacts.apis.io/rallyhood/changelog/rallyhood-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rallyhood-changelog.yml
- group: design
  href: https://artifacts.apis.io/rallyhood/conformance/rallyhood-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rallyhood-conformance.yml
- group: other
  href: https://artifacts.apis.io/rallyhood/hosts/rallyhood-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rallyhood-hosts.yml
- group: other
  href: https://artifacts.apis.io/rallyhood/vendors/rallyhood-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rallyhood-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://rallyhood.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.rallyhood.com/
- group: auth
  href: https://artifacts.apis.io/rallyhood/security/rallyhood-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rallyhood-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rallyhood.com/
coverage:
  checked: '2026-12-20'
  detail: No public API documentation or machine-readable contract found on the website.
  evidence:
  - status: 200
    url: https://www.rallyhood.com/
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: Rallyhood provides an all‑in‑one platform for groups, causes and member organizations to communicate, collaborate, share resources, manage events and collect money. It offers customizable, ad‑free group sites with tools such as message walls, event registration, calendars, dues collection and analytics. The service is aimed at organizations of any size that need a private, secure space for member engagement.
image: https://www.rallyhood.com/og-default.png
layout: provider
modified: '2026-12-20'
name: Rallyhood
nav: Providers
network: true
overview: 'Rallyhood is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Member Engagement, Group Communication, and Collaboration Platform.


  Rallyhood''s developer surface includes changelog, documentation, and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rallyhood Domain Security
  slug: rallyhood-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rallyhood
tags:
- Member Engagement
- Group Communication
- Collaboration Platform
website: https://www.rallyhood.com/
---
