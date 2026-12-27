---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sweep-dev/security/sweep-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sweep-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sweep-dev/security/sweep-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweep-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sweep.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sweep.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://sweep.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.sweep.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sweep.dev/changelog
- group: other
  title: ''
  type: JetBrainsMarketplace
  url: https://plugins.jetbrains.com/plugin/24701-sweep-ai
- group: build
  title: ''
  type: VSCodeMarketplace
  url: https://marketplace.visualstudio.com/items?itemName=sweepai.sweep
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sweepai
- group: build
  title: ''
  type: LegacyGitHubAgent
  url: https://github.com/sweepai/sweep
- group: other
  title: ''
  type: YCombinatorLaunch
  url: https://www.ycombinator.com/launches/JAE-sweep-ai-powered-junior-developer
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sweep__ai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/sweep
- group: operate
  title: ''
  type: Contact
  url: mailto:team@sweep.dev
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sweepai/jetbrains_plugin
created: '2026-05-25'
description: Sweep is a San Francisco-based, Y Combinator-backed company (originally launched as "Sweep — AI-powered junior developer") that has pivoted from being a GitHub App which turned issues into pull requests into an AI coding assistant delivered primarily as a JetBrains IDE plugin, with autocomplete-only support for VS Code and Zed. The current Sweep product pairs a proprietary "Tab model" next-edit autocomplete with an in-IDE Agent for chat, inline editing, AI commit messages, and AI code review across IntelliJ IDEA, PyCharm, WebStorm, GoLand, PhpStorm, Rider, Android Studio, RustRover, RubyMine, CLion, and Aqua. The plugin indexes the local codebase for context, supports Remote MCP Servers with OAuth, web search and fetch tools, and ships under a commercial credit-based pricing model (Free Trial, Basic $10/mo, Pro $20/mo, Ultra $60/mo) with enterprise SOC 2 and zero-data-retention options via contact sales. Sweep has no public developer REST API, no SDK, and no documented webhooks;
  the company's primary distribution surfaces are the JetBrains Marketplace, the VS Code Marketplace, and the Zed extension registry, and its open-source footprint on GitHub has narrowed to research forks (SWE-bench, SGLang), tokenizer/diff utilities (bpe-qwen, difflib-rs), and the now-legacy sweepai/sweep repository that documented the original GitHub PR agent. Sweep is profiled here as an AI developer-experience vendor rather than as an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sweep-dev.png
layout: provider
modified: '2026-05-25'
name: Sweep
nav: Providers
network: true
overview: 'Sweep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Coding Assistant, AI Developer Tools, AI Agents, Code Autocomplete, and Next Edit Suggestions.


  Sweep''s developer surface includes documentation, pricing, engineering blog, changelog, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 14.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 48.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sweep-dev/sweep-dev-2026-06-20T194800.png
security:
- kind: domain-security
  name: Sweep Domain Security
  slug: sweep-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sweep Trust Center
  slug: sweep-dev-trust-center
  summary_line: SOC 2
slug: sweep-dev
tags:
- AI Coding Assistant
- AI Developer Tools
- AI Agents
- Code Autocomplete
- Next Edit Suggestions
- JetBrains Plugin
- IntelliJ Platform
- VS Code Extension
- Zed Editor
- Code Review
- AI Commit Messages
- Inline Editing
- MCP
- Developer Productivity
- GitHub Issues
- Pull Request Automation
- Y Combinator
website: https://sweep.dev
---
