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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The pnpm command-line interface for managing JavaScript/Node.js packages. Provides commands for installing, updating, and removing dependencies; running package scripts; executing one-off packages via
  name: pnpm CLI
  slug: pnpm-cli
- description: Native monorepo support driven by a `pnpm-workspace.yaml` file at the repository root. Supports the `workspace:` protocol for explicit local package references, a shared workspace lockfile, package fi
  name: pnpm Workspaces
  slug: pnpm-workspaces
- description: A content-addressable store that holds every version of every package exactly once on disk and hard-links (or reflinks) files into project `node_modules`. This produces a strict, non-flat dependency l
  name: pnpm Content-Addressable Store
  slug: pnpm-store
- description: Programmatic extension points for customizing dependency resolution and installation behavior. `.pnpmfile.cjs` exposes lifecycle hooks (`readPackage`, `afterAllResolved`) that let projects rewrite pac
  name: pnpm Hooks
  slug: pnpm-hooks
- description: Configuration surface for pnpm spanning `.npmrc`, environment variables, and `pnpm`-prefixed fields in `package.json`. Controls registry selection, authentication tokens, store location, hoisting beha
  name: pnpm Configuration
  slug: pnpm-config
artifact_total: 38
common:
- group: company
  title: ''
  type: Website
  url: https://www.pnpm.io/
- group: auth
  href: https://artifacts.apis.io/pnpm/security/pnpm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pnpm-domain-security.yml
- group: start
  title: pnpm Website
  type: Portal
  url: https://pnpm.io
- group: start
  title: Installation
  type: GettingStarted
  url: https://pnpm.io/installation
- group: docs
  title: Motivation
  type: Documentation
  url: https://pnpm.io/motivation
- group: docs
  title: pnpm CLI Reference
  type: Documentation
  url: https://pnpm.io/pnpm-cli
- group: build
  title: pnpm on GitHub
  type: GitHubRepository
  url: https://github.com/pnpm/pnpm
- group: build
  title: pnpm GitHub Organization
  type: GitHubOrganization
  url: https://github.com/pnpm
- group: operate
  title: pnpm Releases
  type: ReleaseNotes
  url: https://github.com/pnpm/pnpm/releases
- group: commercial
  title: MIT License
  type: Legal
  url: https://github.com/pnpm/pnpm/blob/main/LICENSE
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://github.com/pnpm/pnpm/blob/main/CHANGELOG.md
- group: operate
  title: Issues
  type: Support
  url: https://github.com/pnpm/pnpm/issues
- group: operate
  title: GitHub Discussions
  type: Support
  url: https://github.com/pnpm/pnpm/discussions
- group: operate
  title: pnpm Discord
  type: Contact
  url: https://chat.pnpm.io/
- group: other
  title: pnpm on X
  type: X
  url: https://x.com/pnpmjs
- group: operate
  title: pnpm on Bluesky
  type: Contact
  url: https://bsky.app/profile/pnpm.io
- group: learn
  title: pnpm on YouTube
  type: YouTube
  url: https://www.youtube.com/@pnpmjs
- group: operate
  title: pnpm on Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/pnpm
- group: build
  title: pnpm on npm
  type: SDKs
  url: https://www.npmjs.com/package/pnpm
- group: build
  title: '@pnpm/exe (bundled executable)'
  type: SDKs
  url: https://www.npmjs.com/package/@pnpm/exe
- group: build
  title: pnpm/action-setup (GitHub Action)
  type: Integrations
  url: https://github.com/pnpm/action-setup
- group: build
  title: pnpm/setup (multi-runtime GitHub Action)
  type: Integrations
  url: https://github.com/pnpm/setup
- group: build
  title: pnpm/exec
  type: Integrations
  url: https://github.com/pnpm/exec
- group: commercial
  title: pnpm on Open Collective
  type: Pricing
  url: https://opencollective.com/pnpm
- group: commercial
  title: GitHub Sponsors
  type: Pricing
  url: https://github.com/sponsors/pnpm
- group: company
  title: pnpm Blog
  type: Blog
  url: https://pnpm.io/blog
- group: docs
  title: Feature comparison vs npm/Yarn
  type: Documentation
  url: https://pnpm.io/feature-comparison
- group: docs
  title: Benchmarks
  type: Documentation
  url: https://pnpm.io/benchmarks
- group: operate
  title: FAQ
  type: FAQ
  url: https://pnpm.io/faq
- group: other
  title: Who uses pnpm
  type: Showcase
  url: https://pnpm.io/uses
- group: docs
  title: pnpm RFCs
  type: Documentation
  url: https://github.com/pnpm/rfcs
created: '2026-05-25'
description: pnpm is a fast, disk space efficient package manager for JavaScript and Node.js projects. It uses a content-addressable store and a strict, symlinked node_modules layout so every version of every package is stored exactly once on disk and projects can only access dependencies they explicitly declare. pnpm provides first-class monorepo support via pnpm-workspace.yaml, the workspace protocol, Catalogs, package filtering, and a shared lockfile, and ships supply-chain safety features such as minimumReleaseAge, opt-in lifecycle scripts, dependency overrides, and a built-in patch workflow. Developed in the open under the MIT license on GitHub with an Open Collective sponsorship model, pnpm is used by major JavaScript projects including Next.js, Vue, Vite, Nuxt, Material UI, Prisma, Astro, and SvelteKit.
features:
- description: Each package version is stored once on disk and hard-linked into projects, saving substantial disk space across all projects on the machine.
  name: Content-addressable store
- description: A symlinked node_modules layout means packages can only access dependencies they explicitly declare, catching phantom-dependency bugs at install time.
  name: Strict, non-flat node_modules
- description: Optimized installation pipeline that is consistently faster than npm and Yarn on cold and warm installs, especially for large monorepos.
  name: Up to 2x faster installs
- description: First-class workspaces driven by pnpm-workspace.yaml with the workspace protocol, recursive commands, package filtering, and Catalogs for shared version pinning.
  name: Native workspace and monorepo support
- description: Centralized dependency-version management across a monorepo so every package shares a single pinned version of common dependencies.
  name: Catalogs
- description: pnpm-lock.yaml captures the exact resolved dependency graph, peer relationships, and patches for reproducible installs.
  name: Deterministic lockfile
- description: minimumReleaseAge to delay adoption of brand-new package versions, ignoredBuiltDependencies and onlyBuiltDependencies to opt into lifecycle scripts, and removal of postinstall scripts by default.
  name: Supply-chain safety controls
- description: Built-in workflow to patch installed dependencies and persist the patch in pnpm.patchedDependencies without forking the package.
  name: pnpm patch
- description: Repository-level dependency rewriting and peer-dependency repair without forking upstream packages.
  name: pnpm overrides and packageExtensions
- description: readPackage and afterAllResolved hooks let you programmatically rewrite manifests during resolution and installation.
  name: .pnpmfile.cjs hooks
- description: Run packages without installing them globally, with caching in the store.
  name: pnx (dlx) and pnpm exec
- description: pnpm env install lets you manage Node.js (and other JavaScript runtime) versions directly through pnpm.
  name: Built-in runtime management
- description: Distributed as @pnpm/exe, a single self-contained executable that does not require an existing Node.js installation.
  name: Cross-platform standalone binary
- description: First-class support for Node.js Corepack so projects can pin a specific pnpm version via packageManager in package.json.
  name: Corepack-compatible
- description: Permissively licensed and developed in the open on GitHub with an Open Collective sponsorship model.
  name: MIT-licensed open source
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pnpm.png
integrations:
- description: pnpm is one of the package managers managed by Corepack, enabling version pinning via packageManager in package.json.
  name: Node.js Corepack
- description: Official pnpm/action-setup and pnpm/setup actions for installing pnpm and a JavaScript runtime in a single step.
  name: GitHub Actions
- description: Recommended workflow tool for versioning and publishing packages in pnpm monorepos.
  name: Changesets
- description: Rush uses pnpm under the hood for large monorepos at Microsoft and elsewhere.
  name: Microsoft Rush
- description: Nx integrates with pnpm workspaces for monorepo task orchestration and caching.
  name: Nx
- description: First-class pnpm workspace support for incremental builds and remote caching.
  name: Turbo (Turborepo)
- description: Official guidance for using pnpm in Docker images, including the standalone binary and lockfile-aware multi-stage builds.
  name: Docker
- description: Works with any npm-compatible registry including Verdaccio, JFrog Artifactory, GitHub Packages, and AWS CodeArtifact.
  name: Verdaccio and private registries
- description: Bit Cloud (a Platinum sponsor) uses pnpm as a foundation for component-based development.
  name: Bit
- description: First-class support for pnpm in major JavaScript deployment platforms with workspace-aware installs.
  name: Vercel, Netlify, Cloudflare Pages
layout: provider
modified: '2026-05-25'
name: pnpm
nav: Providers
network: true
overview: 'pnpm is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Node.js, Package Manager, Monorepo, JavaScript, and Open Source.


  pnpm''s developer surface includes developer portal, getting-started guide, documentation, release notes, legal docs, changelog, support, and 24 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 19.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pnpm/pnpm-2026-06-20T191821.png
security:
- kind: domain-security
  name: pnpm Domain Security
  slug: pnpm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pnpm
tags:
- Node.js
- Package Manager
- Monorepo
- JavaScript
- Open Source
- Developer Tools
- Dependency Management
- CLI
use_cases:
- description: Manage hundreds of interdependent packages with a single shared lockfile, the workspace protocol, Catalogs, and recursive commands.
  name: Large JavaScript monorepos
- description: Cut install time substantially in CI by leveraging the content-addressable store and the official pnpm/action-setup GitHub Action.
  name: CI/CD pipeline acceleration
- description: Share a single copy of each package version across every project on a machine, dramatically reducing disk usage compared to npm or Yarn.
  name: Disk-constrained developer machines
- description: Use minimumReleaseAge, ignoredBuiltDependencies, and strict lifecycle script policy to reduce exposure to malicious or compromised npm packages.
  name: Supply-chain hardening
- description: The strict non-flat node_modules layout surfaces undeclared dependencies during local development rather than in production.
  name: Phantom dependency detection
- description: pnpm-lock.yaml plus pnpm.overrides and pnpm.patchedDependencies make installations byte-reproducible across machines.
  name: Reproducible builds
- description: Use the pnpm/setup action and pnpm env to standardize Node.js, Bun, or Deno versions across teams.
  name: Multi-runtime JavaScript projects
website: https://www.pnpm.io/
---
