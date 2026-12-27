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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/doubledutch/security/doubledutch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doubledutch-domain-security.yml
- group: other
  title: Cvent
  type: ParentCompany
  url: https://apis.io/providers/cvent/
- group: company
  title: ''
  type: Website
  url: https://www.doubledutch.me/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doubledutch.github.io/
- group: docs
  title: ''
  type: Documentation
  url: https://doubledutch.github.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://doubledutch.github.io/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doubledutch
- group: company
  title: ''
  type: Blog
  url: https://doubledutch.github.io/blog
- group: build
  href: https://artifacts.apis.io/doubledutch/packages/doubledutch-packages.yml
  title: ''
  type: Packages
  url: packages/doubledutch-packages.yml
- group: build
  href: https://artifacts.apis.io/doubledutch/packages/doubledutch-packages.yml
  title: ''
  type: SDKs
  url: packages/doubledutch-packages.yml
- group: build
  href: https://artifacts.apis.io/doubledutch/cli/doubledutch-cli.yml
  title: ''
  type: CLI
  url: cli/doubledutch-cli.yml
- group: agent
  href: https://artifacts.apis.io/doubledutch/llms/doubledutch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doubledutch-llms.txt
created: '2026-07-17'
description: DoubleDutch was a San Francisco mobile event technology company backed by Bessemer Venture Partners. Its Developer Platform (DDDP) let event organizers and third-party developers build React Native extensions that install into any DoubleDutch event app, with a Firebase-backed data layer, a UI component library, an admin/CMS client, and a command-line interface — all published as official @doubledutch npm packages. DoubleDutch was acquired by Cvent in 2019 and its technology now lives under Cvent's mobile event apps product; www.doubledutch.me redirects to Cvent. The developer surface (GitHub org, the doubledutch.github.io documentation site, and the npm packages) remains published but is unmaintained. There is no public REST OpenAPI — the platform is a client-side extension SDK rather than a hosted web API.
image: https://avatars.githubusercontent.com/u/1390024?v=4
layout: provider
modified: '2026-07-18'
name: DoubleDutch
nav: Providers
network: true
overview: 'DoubleDutch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Event Technology, Mobile App, and Developer Platform.


  DoubleDutch''s developer surface includes documentation, getting-started guide, engineering blog, CLI, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doubledutch/doubledutch-2026-07-25T212325.png
security:
- kind: domain-security
  name: DoubleDutch Domain Security
  slug: doubledutch-domain-security
  summary_line: TLSv1.2 · HSTS
slug: doubledutch
tags:
- Company
- Vertical Software
- Event Technology
- Mobile App
- Developer Platform
- SDK
- React Native
- Acquired
website: https://www.doubledutch.me/
---
