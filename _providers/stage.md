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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    openapi_examples: documented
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ReviewStage/stage-cli/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ReviewStage/stage-cli/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/stage/security/stage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stagereview.app/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/ReviewStage/stage-cli#readme
- group: company
  title: ''
  type: Blog
  url: https://stagereview.app/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReviewStage
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ReviewStage/stage-cli
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/kfEa6a4wTp
- group: build
  title: ''
  type: Examples
  url: https://stagereview.app/explore
- group: company
  title: ''
  type: Twitter
  url: https://x.com/StageReviewApp
- group: build
  href: https://artifacts.apis.io/stage/cli/stage-cli.yml
  title: Stage CLI (stagereview)
  type: CLI
  url: cli/stage-cli.yml
- group: build
  href: https://artifacts.apis.io/stage/packages/stage-packages.yml
  title: Stage npm package
  type: Packages
  url: packages/stage-packages.yml
- group: agent
  href: https://artifacts.apis.io/stage/skills/_index.yml
  title: stage-chapters skill
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/stage/terms/stage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stage-terms-of-service.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/reviewstage/stage-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/reviewstage/vespin
created: '2026-07-17'
description: 'Stage is a code review tool that reorganizes local git changes and pull requests into logical, ordered "chapters" so engineers can review and merge changes far faster — a workflow built for teams shipping large volumes of AI-generated code. Stage ships an open-source (MIT) command-line tool, "stagereview", that runs entirely on the developer''s machine and works with any AI coding agent (Claude Code, Cursor, Codex, Gemini, opencode): it diffs the current branch or a GitHub PR, clusters the hunks into narrated chapters with a prologue, and opens them in a local browser SPA for review. The full hosted Stage experience lives at stagereview.app. Stage is a Y Combinator (Spring 2026) company founded by Charles Pan and Dean Stratakos.'
image: https://raw.githubusercontent.com/ReviewStage/stage-cli/main/assets/stage-mark.svg
layout: provider
modified: '2026-07-21'
name: Stage
nav: Providers
network: true
overview: 'Stage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Code Review, Developer Tools, CLI, and AI Coding Agents.


  Stage''s developer surface includes documentation, engineering blog, support, code examples, CLI, and 12 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    - against: base
      contribution: -1.38
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 13.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 10.8
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stage/stage-2026-09-02T160717.png
security:
- kind: domain-security
  name: Stage Domain Security
  slug: stage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: stage-chapters
  slug: stage-chapters
  url: https://artifacts.apis.io/stage/skills/stage-chapters.md
slug: stage
tags:
- Company
- Code Review
- Developer Tools
- CLI
- AI Coding Agents
- Pull Requests
- Version Control
- Software Development
website: https://stagereview.app/
---
