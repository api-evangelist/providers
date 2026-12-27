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
    cli: three_quarters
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://bun.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bun.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://bun.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://bun.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://bun.com/docs/installation
- group: docs
  title: ''
  type: Guides
  url: https://bun.com/guides
- group: company
  title: ''
  type: Blog
  url: https://bun.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oven-sh
- group: operate
  title: ''
  type: Support
  url: https://bun.com/discord
- group: build
  href: https://artifacts.apis.io/bun/cli/bun-cli.yml
  title: ''
  type: CLI
  url: cli/bun-cli.yml
- group: operate
  href: https://artifacts.apis.io/bun/changelog/bun-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bun-changelog.yml
- group: build
  href: https://artifacts.apis.io/bun/packages/bun-packages.yml
  title: ''
  type: Packages
  url: packages/bun-packages.yml
- group: build
  href: https://artifacts.apis.io/bun/packages/bun-packages.yml
  title: ''
  type: SDKs
  url: packages/bun-packages.yml
- group: agent
  href: https://artifacts.apis.io/bun/llms/bun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bun-llms.txt
- group: auth
  href: https://artifacts.apis.io/bun/security/bun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bun-domain-security.yml
created: '2026-07-17'
description: Bun is a fast, all-in-one JavaScript and TypeScript toolkit built by Oven (oven-sh). A single self-contained binary bundles a Node.js-compatible runtime, a package manager (a drop-in, dramatically faster replacement for npm/yarn/pnpm), a native bundler and single-file executable compiler, and a Jest-compatible test runner. Bun is designed as an incrementally adoptable drop-in replacement for Node.js, emphasizing startup speed, install speed, and elegant built-in APIs. It is open source, distributed as a binary via an install script, Homebrew, Docker, and npm, and is surfaced here as a Kleiner Perkins portfolio company. Bun exposes no hosted REST API; the CLI and the runtime/bundler APIs are the developer surface.
image: https://bun.com/logo.svg
layout: provider
modified: '2026-07-18'
name: Bun
nav: Providers
network: true
overview: 'Bun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, JavaScript, TypeScript, and Runtime.


  Bun''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, changelog, and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 20.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.18
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 18.2
  provenance: null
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
screenshot: https://apis.io/screenshots/bun/bun-2026-07-25T204106.png
security:
- kind: domain-security
  name: Bun Domain Security
  slug: bun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bun
tags:
- Company
- Developer Tools
- JavaScript
- TypeScript
- Runtime
- Package Manager
- Bundler
- Test Runner
website: https://bun.com
---
