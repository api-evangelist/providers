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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/coast-guard/coasts/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/coast-guard/coasts/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/coasts/security/coasts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coasts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coasts.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coasts.dev/docs
- group: docs
  title: ''
  type: Documentation
  url: https://coasts.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://coasts.dev/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://coasts.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://coasts.dev/contact
- group: operate
  title: Discord
  type: Community
  url: https://discord.gg/Nj87zwt7Kc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coast-guard
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/coast-guard/coasts
- group: commercial
  title: MIT
  type: License
  url: https://github.com/coast-guard/coasts/blob/main/LICENSE
- group: build
  href: https://artifacts.apis.io/coasts/cli/coasts-cli.yml
  title: ''
  type: CLI
  url: cli/coasts-cli.yml
- group: operate
  href: https://artifacts.apis.io/coasts/changelog/coasts-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coasts-changelog.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/coast-guard/coasts/releases
- group: build
  href: https://artifacts.apis.io/coasts/packages/coasts-packages.yml
  title: ''
  type: Packages
  url: packages/coasts-packages.yml
- group: agent
  href: https://artifacts.apis.io/coasts/llms/coasts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coasts-llms.txt
created: '2026-07-17'
description: Coasts (Containerized Hosts) is an open-source, MIT-licensed CLI tool that provides localhost service isolation and orchestration for git worktrees. It spawns multiple fully isolated development runtimes for the same project on a single machine, giving each worktree its own ports, databases, and services so parallel AI coding agents (Claude Code, Cursor, Codex, Conductor, and others) can build and test side by side without clashing. Built on Docker Compose, with a thin CLI client talking to a local coastd daemon over a unix socket plus a bundled React/Vite web observability UI, Coasts is local-first and offline-capable, with optional extension to remote machines over SSH. Backed by Y Combinator (Fall 2025) and founded by Jamie Sunderland and Dan Hyman.
image: https://coasts.dev/coasts-og.png
layout: provider
modified: '2026-07-18'
name: Coasts
nav: Providers
network: true
overview: 'Coasts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, CLI, Version Control, and Containers.


  Coasts'' developer surface includes documentation, getting-started guide, engineering blog, support, CLI, changelog, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 3.27
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 17.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.64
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
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 18.6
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
screenshot: https://apis.io/screenshots/coasts/coasts-2026-07-25T205837.png
security:
- kind: domain-security
  name: Coasts Domain Security
  slug: coasts-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coasts
tags:
- Company
- Developer Tools
- CLI
- Version Control
- Containers
- Docker
- Local Development
- AI Agents
- Developer Productivity
- Open Source
- DevOps
website: https://coasts.dev
---
