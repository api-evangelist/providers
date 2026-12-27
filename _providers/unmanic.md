---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: Unmanic provides a web UI and plugin system for media file optimisation. The API is documented on the developer docs site.
  name: Unmanic API
  slug: unmanic-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/unmanic/authentication/unmanic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unmanic-authentication.yml
- group: other
  href: https://artifacts.apis.io/unmanic/hosts/unmanic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unmanic-hosts.yml
- group: other
  href: https://artifacts.apis.io/unmanic/vendors/unmanic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unmanic-vendors.yml
- group: build
  href: https://artifacts.apis.io/unmanic/packages/unmanic-packages.yml
  title: ''
  type: SDKs
  url: packages/unmanic-packages.yml
- group: build
  href: https://artifacts.apis.io/unmanic/packages/unmanic-packages.yml
  title: ''
  type: Packages
  url: packages/unmanic-packages.yml
- group: auth
  href: https://artifacts.apis.io/unmanic/security/unmanic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unmanic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unmanic.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unmanic.app/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Unmanic
- group: other
  title: ''
  type: Central
  url: https://central.unmanic.app/
- group: operate
  title: ''
  type: Support
  url: https://docs.unmanic.app/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unmanic.app/
coverage:
  checked: '2026-10-28'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.unmanic.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: Unmanic is an open‑source library optimisation tool that automates the management of media files. It can automatically organise, convert, and compress files, freeing up storage space while supporting plugins for extensibility. Users can run it in the background, configure tasks via a web UI, and integrate custom plugins, making it suitable for both casual home users and advanced media enthusiasts.
image: http://docs.unmanic.app/img/docusaurus-social-card.jpg
layout: provider
modified: '2026-10-28'
name: Unmanic
nav: Providers
network: true
overview: 'Unmanic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Automation, Open Source, File Management, and Optimization.


  Unmanic''s developer surface includes authentication, documentation, GitHub presence, support, getting-started guide, and 7 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 15.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unmanic/unmanic-2026-11-03T145448.png
security:
- kind: authentication
  name: Unmanic Authentication
  slug: unmanic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Unmanic Domain Security
  slug: unmanic-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: unmanic
tags:
- Media
- Automation
- Open Source
- File Management
- Optimization
website: https://unmanic.app/
---
