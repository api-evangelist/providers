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
  href: https://artifacts.apis.io/enthought/hosts/enthought-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enthought-hosts.yml
- group: other
  href: https://artifacts.apis.io/enthought/vendors/enthought-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enthought-vendors.yml
- group: build
  href: https://artifacts.apis.io/enthought/packages/enthought-packages.yml
  title: ''
  type: SDKs
  url: packages/enthought-packages.yml
- group: build
  href: https://artifacts.apis.io/enthought/packages/enthought-packages.yml
  title: ''
  type: Packages
  url: packages/enthought-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.enthought.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.enthought.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.enthought.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.enthought.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enthought
- group: auth
  href: https://artifacts.apis.io/enthought/security/enthought-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enthought-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enthought.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.enthought.com/technical-resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enthought.com/privacy-cookies-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://www.enthought.com/mcp
  - status: 403
    url: https://events.enthought.com/mcp
  - status: 403
    url: https://support.enthought.com/mcp
  - status: 200
    url: https://www.enthought.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Enthought provides science‑first AI and enterprise software solutions that accelerate research and development in materials, chemistry, semiconductor, energy, and life‑science industries. With over 25 years of experience, they deliver full‑stack services including strategy, data systems, AI‑enabled software, and advanced modeling to help scientific companies turn data into long‑term advantage.
layout: provider
modified: '2026-12-01'
name: Enthought
nav: Providers
network: true
overview: 'Enthought is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Scientific Computing, Enterprise Software, and R&D.


  Enthought''s developer surface includes support, engineering blog, documentation, and 10 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 11.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enthought Domain Security
  slug: enthought-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enthought
tags:
- Company
- Artificial Intelligence
- Scientific Computing
- Enterprise Software
- R&D
website: https://www.enthought.com
---
