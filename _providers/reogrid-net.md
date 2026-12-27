---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reogrid-net/plans/reogrid-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reogrid-net-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reogrid-net/changelog/reogrid-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reogrid-net-changelog.yml
- group: auth
  href: https://artifacts.apis.io/reogrid-net/authentication/reogrid-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reogrid-net-authentication.yml
- group: agent
  href: https://artifacts.apis.io/reogrid-net/llms/reogrid-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reogrid-net-llms.txt
- group: other
  href: https://artifacts.apis.io/reogrid-net/hosts/reogrid-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reogrid-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/reogrid-net/vendors/reogrid-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reogrid-net-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://reogrid.net/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://reogrid.net/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://reogrid.net/docs/v5/reference/api-index
- group: start
  title: ''
  type: GettingStarted
  url: https://reogrid.net/docs/v5/getting-started/overview
- group: auth
  href: https://artifacts.apis.io/reogrid-net/security/reogrid-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reogrid-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reogrid.net/
- group: docs
  title: ''
  type: Documentation
  url: https://reogrid.net/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://reogrid.net/pricing
- group: operate
  title: ''
  type: Support
  url: https://reogrid.net/support
- group: operate
  title: ''
  type: Roadmap
  url: https://reogrid.net/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reogrid.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reogrid.net/privacy
created: '2026-11-23'
description: ReoGrid provides a high‑performance, Excel‑like spreadsheet component for .NET developers, supporting WinForms, WPF, Avalonia and web via ReoGrid Web. The library offers a formula engine, charting, PDF export, and fast virtualized rendering of millions of cells, with cross‑platform support and a permissive licensing model. It is used across manufacturing, finance, healthcare and other industries, with over 180 K NuGet downloads and active community contributions.
image: https://reogrid.net/og-image.png
layout: provider
modified: '2026-11-23'
name: ReoGrid
nav: Providers
network: true
overview: 'ReoGrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Spreadsheets, .NET, Components, Open Source, and Excel Compatible.


  ReoGrid''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, pricing, support, and 11 more developer resources.'
plans:
- name: ReoGrid Plans Pricing
  plan_count: 4
  slug: reogrid-net-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ReoGrid Authentication
  slug: reogrid-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ReoGrid Domain Security
  slug: reogrid-net-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: reogrid-net
tags:
- Spreadsheets
- .NET
- Components
- Open Source
- Excel Compatible
website: https://reogrid.net/
---
