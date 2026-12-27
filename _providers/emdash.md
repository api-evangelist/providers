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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/generalaction/emdash/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/generalaction/emdash/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/generalaction/emdash/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/generalaction/emdash/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://emdash.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://emdash.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://emdash.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://emdash.ai/docs/installation.md
- group: operate
  title: ''
  type: Roadmap
  url: https://emdash.ai/docs/roadmap.md
- group: company
  title: ''
  type: Blog
  url: https://emdash.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://emdash.ai/blog/rss.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://emdash.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/generalaction
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/generalaction/emdash
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/f2fv7YxuR2
- group: start
  title: ''
  type: SignUp
  url: https://emdash.ai/download
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emdash.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emdash.ai/privacy
- group: agent
  href: https://artifacts.apis.io/emdash/llms/emdash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emdash-llms.txt
- group: build
  href: https://artifacts.apis.io/emdash/packages/emdash-packages.yml
  title: ''
  type: Packages
  url: packages/emdash-packages.yml
- group: operate
  href: https://artifacts.apis.io/emdash/changelog/emdash-changelog.yml
  title: Emdash changelog (structured)
  type: ChangeLog
  url: changelog/emdash-changelog.yml
- group: agent
  href: https://artifacts.apis.io/emdash/well-known/emdash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emdash-well-known.yml
- group: auth
  href: https://artifacts.apis.io/emdash/security/emdash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emdash-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/emdash/terms/emdash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emdash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emdash/privacy/emdash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emdash-privacy-policy.yml
created: '2026-07-17'
description: Emdash (YC W26) is a free, open-source agentic development environment (ADE) built by General Action, Inc. in San Francisco. It lets engineering teams run multiple AI coding agents such as Claude Code and Codex in parallel, each isolated in its own git worktree so their work never collides, then compare, review diffs, and open pull requests from one desktop app. Emdash supports 25+ coding agent providers without vendor lock-in, schedules recurring agent work (bug sweeps, release prep, reviews), previews apps in a built-in browser, runs agents on remote machines over SSH, and manages a shared library of reusable prompts, skills, and MCP servers. It is a local-first desktop application (macOS, Windows, Linux) distributed as signed binaries and a Homebrew cask rather than a hosted web API; there is no public REST API surface. Not related to the em dash punctuation mark.
image: https://emdash.ai/opengraph-image.png
layout: provider
modified: '2026-07-19'
name: Emdash
nav: Providers
network: true
overview: 'Emdash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, AI Coding Agents, Agentic Development Environment, and Open Source.


  Emdash''s developer surface includes documentation, getting-started guide, engineering blog, changelog, support, signup flow, and 19 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    - against: base
      contribution: 2.67
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 23.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 50.0
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emdash/emdash-2026-07-25T213231.png
security:
- kind: domain-security
  name: Emdash Domain Security
  slug: emdash-domain-security
  summary_line: TLSv1.3 · DMARC
slug: emdash
tags:
- Company
- Developer Tools
- AI Coding Agents
- Agentic Development Environment
- Open Source
- Desktop Application
- Developer Productivity
- Git Worktrees
- MCP
- Y Combinator
website: https://emdash.ai
---
