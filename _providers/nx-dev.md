---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: The Nx command-line interface — the primary surface for running, caching, and orchestrating tasks across a monorepo. Built in Rust for performance and extensible via TypeScript plugins. Supports `nx r
  name: Nx CLI
  slug: nx-cli
- description: 'The Nx plugin system lets you package generators, executors, and inferred-task plugins for any tech stack. Official plugins cover Angular, React, Next.js, Remix, Nuxt, Vue, Node, Express, Nest, Expo, '
  name: Nx Plugin System
  slug: nx-plugin-system
- description: Nx builds a project graph and a task graph from your workspace, then uses them to run only the tasks affected by a given change set. `nx graph` opens an interactive visualization; `nx affected -t buil
  name: Nx Graph and Affected
  slug: nx-graph-and-affected
- description: Nx caches task outputs locally based on a hash of inputs (source files, env vars, configuration, and dependencies). Cached tasks are replayed instantly without re-execution. Nx 22.7 introduces worktre
  name: Nx Cache
  slug: nx-cache
- description: '`nx release` is Nx''s first-class versioning, changelog generation, and publishing pipeline for monorepos. Supports independent and fixed versioning, conventional commits, semantic versioning, GitHub R'
  name: Nx Release
  slug: nx-release
- description: Nx Console is the official IDE extension for Nx and Lerna, available for Visual Studio Code, Cursor, and JetBrains IDEs (WebStorm, IntelliJ, RustRover). Provides project detail views, generator UI, wo
  name: Nx Console
  slug: nx-console
- description: 'Nx Cloud Remote Cache shares cached task outputs across machines and CI agents. Cache hits skip redundant builds and tests in CI and on teammates'' machines. Authenticated via `NX_CLOUD_ACCESS_TOKEN`. '
  name: Nx Cloud Remote Cache
  slug: nx-cloud-remote-cache
- description: Nx Agents distribute task execution across managed CI machines with automatic load-balancing, flaky-task retries, and dynamic agent allocation sized to the affected task graph. Includes Atomized E2E t
  name: Nx Agents (Distributed Task Execution)
  slug: nx-agents
- description: 'AI-powered CI agent that watches Nx Cloud pipelines, detects failing tasks, analyzes root causes, proposes fixes as PR suggestions, and re-runs flaky tests automatically. Now supports GitHub, GitLab, '
  name: Nx Self-Healing CI
  slug: nx-self-healing-ci
- description: The Nx MCP server exposes the Nx project graph, task graph, generator catalog, and documentation to MCP-compatible AI agents (Claude Code, Cursor, Copilot, Windsurf). Lets agents reason about workspac
  name: Nx MCP Server
  slug: nx-mcp
artifact_total: 34
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://nx.dev/pricing
- group: commercial
  href: https://artifacts.apis.io/nx-dev/plans/nx-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nx-dev-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.nx.dev/
- group: auth
  href: https://artifacts.apis.io/nx-dev/security/nx-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nx-dev-domain-security.yml
- group: start
  title: Nx
  type: Portal
  url: https://nx.dev
- group: docs
  title: ''
  type: Documentation
  url: https://nx.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nx.dev/getting-started/intro
- group: docs
  title: ''
  type: Documentation
  url: https://nx.dev/getting-started/installation
- group: learn
  title: Tutorials
  type: Courses
  url: https://nx.dev/getting-started/tutorials
- group: docs
  title: Concepts
  type: Documentation
  url: https://nx.dev/concepts
- group: docs
  title: nx.json Reference
  type: Documentation
  url: https://nx.dev/reference/nx-json
- group: docs
  title: Project Configuration Reference
  type: Documentation
  url: https://nx.dev/reference/project-configuration
- group: docs
  title: CLI Reference
  type: Documentation
  url: https://nx.dev/reference/nx-commands
- group: docs
  title: Plugin Registry
  type: Documentation
  url: https://nx.dev/plugin-registry
- group: operate
  title: Community
  type: Forums
  url: https://nx.dev/community
- group: company
  title: ''
  type: Blog
  url: https://nx.dev/blog
- group: operate
  title: Nx Changelog
  type: ChangeLog
  url: https://nx.dev/changelog
- group: commercial
  title: Nx Cloud Pricing
  type: Pricing
  url: https://nx.dev/pricing
- group: start
  title: Nx Cloud Sign Up
  type: Signup
  url: https://cloud.nx.app/get-started
- group: operate
  title: Nx Cloud Status
  type: StatusPage
  url: https://status.nx.app
- group: build
  title: Nrwl GitHub Organization
  type: GitHubOrganization
  url: https://github.com/nrwl
- group: build
  title: nrwl/nx
  type: SourceCode
  url: https://github.com/nrwl/nx
- group: build
  title: nrwl/nx-console
  type: SourceCode
  url: https://github.com/nrwl/nx-console
- group: build
  title: nrwl/nx-examples
  type: CodeExamples
  url: https://github.com/nrwl/nx-examples
- group: build
  title: nrwl/nx-recipes
  type: CodeExamples
  url: https://github.com/nrwl/nx-recipes
- group: build
  title: nrwl/nx-labs
  type: SourceCode
  url: https://github.com/nrwl/nx-labs
- group: build
  title: Nx Cloud Helm Charts
  type: SourceCode
  url: https://github.com/nrwl/nx-cloud-helm
- group: build
  title: nx (npm)
  type: Package
  url: https://www.npmjs.com/package/nx
- group: build
  title: create-nx-workspace (npm)
  type: Package
  url: https://www.npmjs.com/package/create-nx-workspace
- group: build
  title: '@nx scope on npm'
  type: Package
  url: https://www.npmjs.com/org/nx
- group: docs
  title: Editor Setup
  type: Documentation
  url: https://nx.dev/getting-started/editor-setup
- group: build
  title: Nx Console for VS Code
  type: Tools
  url: https://marketplace.visualstudio.com/items?itemName=nrwl.angular-console
- group: build
  title: Nx Console for JetBrains
  type: Tools
  url: https://plugins.jetbrains.com/plugin/21060-nx-console
- group: operate
  title: Nx Discord
  type: Forums
  url: https://discord.gg/nx
- group: other
  title: Nx on X
  type: SocialMedia
  url: https://x.com/nxdevtools
- group: learn
  title: Nx YouTube
  type: Training
  url: https://www.youtube.com/@nxdevtools
- group: start
  title: Nrwl
  type: Portal
  url: https://nrwl.io
- group: docs
  title: Nrwl Services
  type: Documentation
  url: https://nrwl.io/services
- group: other
  title: Monorepo World
  type: Events
  url: https://nx.dev/conf
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.nx.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://nx.dev/.well-known/agent-skills/index.json
created: '2026-05-25'
description: Nx is a smart, fast, extensible monorepo build system and integrated CI platform created and maintained by Nrwl. The Nx CLI (Rust core, TypeScript plugins) provides task orchestration, dependency-graph analysis, affected-only execution, local caching, and code generation across Angular, React, Next.js, Node, Vue, Vite, Webpack, Jest, Cypress, Playwright, Storybook, Gradle, .NET, Go, and dozens of other ecosystems. Nx Cloud extends the CLI with remote caching, distributed task execution via Nx Agents, atomized E2E test splitting, and AI-powered Self-Healing CI that detects, fixes, and retries failing pipelines. The Nx Console IDE extension and Nx MCP server make the workspace graph and generators consumable by editors and AI agents including Claude Code, Cursor, and Copilot. MIT licensed, with 28k+ GitHub stars, millions of monthly npm downloads, and adoption by 30% of the Fortune 500.
features:
- Nx CLI — Rust-powered task runner for monorepos with `nx run`, `nx affected`, `nx graph`, `nx generate`, `nx migrate`, `nx release`, `nx sync`, and `nx init`
- Polyglot plugin system — first-party plugins for Angular, React, Next.js, Remix, Nuxt, Vue, Node, Express, Nest, Expo, React Native, Detox, Vite, Webpack, Rspack, Esbuild, Rollup, Jest, Vitest, Cypress, Playwright, Storybook, ESLint, Web Components, Gradle, and .NET
- Inferred tasks — auto-discovers `package.json` scripts and tasks from Vite, Webpack, Jest, Vitest, ESLint, Gradle, Maven, .NET, Go, and more without manual configuration
- Project graph and task graph with `nx graph` interactive visualization
- Affected commands (`nx affected -t build|test|lint`) run only what changed since a base ref
- Local task caching with input-hash invalidation; worktree-aware in Nx 22.7
- Task sandboxing (Nx 22.6) traces undeclared file I/O similar to Bazel
- '`nx release` for versioning, changelog generation, and publishing'
- '`nx migrate` automates version upgrades with codemods for major Nx and plugin releases'
- '`nx sync` synchronizes generated files (TypeScript references, package.json deps) across the workspace'
- Nx Console IDE extension for VS Code, Cursor, and JetBrains IDEs
- Nx MCP server — exposes workspace graph, generators, and docs to MCP-compatible AI agents
- AI-enhanced chat in VS Code/Cursor through Nx Console workspace context injection
- Nx Cloud Remote Cache shares cache hits across teammates and CI
- Nx Agents distribute tasks across managed CI machines with dynamic agent allocation
- Atomized E2E test splitting for Cypress and Playwright
- Self-Healing CI — AI agent detects failed tasks, proposes fixes as PR suggestions, retries flaky tests
- CI provider integrations: GitHub, GitLab, Bitbucket, Azure DevOps, CircleCI, Jenkins
- Nx Cloud self-hosted deployment via Helm charts (Enterprise)
- '`create-nx-workspace` scaffolds new workspaces; `nx init` adopts Nx incrementally'
- Conformance rules and circular-dependency detection (Enterprise)
- Workspace analytics with CI duration percentiles
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nx-dev.png
layout: provider
modified: '2026-05-25'
name: Nx
nav: Providers
network: true
overview: 'Nx is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monorepo, Builds, Build Systems, Task Runner, and Dependency-Graph.


  Nx''s developer surface includes pricing, developer portal, documentation, getting-started guide, engineering blog, changelog, signup flow, and 34 more developer resources.'
plans:
- name: Nx Plans Pricing
  plan_count: 3
  slug: nx-dev-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 30.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 43.5
    discoverability: 69.6
    operational_transparency: 33.3
  previous_composite: 29.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nx-dev/nx-dev-2026-08-07T185821.png
security:
- kind: domain-security
  name: Nx Domain Security
  slug: nx-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nx-dev
tags:
- Monorepo
- Builds
- Build Systems
- Task Runner
- Dependency-Graph
- Cache
- Remote Cache
- CI
- Distributed Execution
- Developer Tools
- Developer Experience
- IDE
- Artificial Intelligence
- Agents
- MCP
- TypeScript
- JavaScript
- Rust
- Open Source
website: https://www.nx.dev/
---
