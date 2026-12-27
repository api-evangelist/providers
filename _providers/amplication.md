---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://amplication.com'', ''status'': 301, ''note'': ''declared website redirects to https://overcut.ai/ — a different registrable domain (amplication.com -> overcut.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Blog
  url: https://overcut.ai/blog/
- group: auth
  href: https://artifacts.apis.io/amplication/security/amplication-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amplication-domain-security.yml
- group: build
  href: https://artifacts.apis.io/amplication/packages/amplication-packages.yml
  title: ''
  type: Packages
  url: packages/amplication-packages.yml
- group: build
  href: https://artifacts.apis.io/amplication/cli/amplication-cli.yml
  title: ''
  type: CLI
  url: cli/amplication-cli.yml
- group: operate
  href: https://artifacts.apis.io/amplication/changelog/amplication-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amplication-changelog.yml
- group: design
  href: https://artifacts.apis.io/amplication/lifecycle/amplication-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amplication-lifecycle.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amplication
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/amplication/amplication-docs
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/amplication
- group: company
  title: ''
  type: Website
  url: https://amplication.com
created: '2026-07-17'
description: Amplication is an open-source backend development platform that generates production-ready microservices — REST APIs, GraphQL endpoints, data models, DTOs, and supporting infrastructure code — from a domain model, embedding organizational best practices and standards so teams avoid repetitive backend coding. The project is TypeScript-based, distributed as @amplication npm packages and an `amp` CLI, and remains actively maintained on GitHub (16k+ stars, v3.15.0). Originally offered a hosted product at app.amplication.com; the hosted service and docs subdomain have since been retired and the amplication.com root now redirects to overcut.ai (the founders' agentic-SDLC venture), while the open-source project, npm packages, and Discord community continue.
image: https://avatars.githubusercontent.com/u/65107786?v=4
layout: provider
modified: '2026-10-06'
name: Amplication
nav: Providers
network: true
overview: 'Amplication is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backend, Code Generation, Developer Tools, and Open Source.


  Amplication''s developer surface includes engineering blog, CLI, changelog, documentation, support, and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 9.4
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
screenshot: https://apis.io/screenshots/amplication/amplication-2026-07-25T200131.png
security:
- kind: domain-security
  name: Amplication Domain Security
  slug: amplication-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amplication
tags:
- Company
- Backend
- Code Generation
- Developer Tools
- Open Source
- Platform Engineering
- Microservices
- API Development
website: https://amplication.com
---
