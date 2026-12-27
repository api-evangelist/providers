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
- description: 'The Nixpacks command-line interface is the primary interface for generating build plans and producing Docker images from application source. Core commands include `nixpacks plan` (emit the JSON build '
  name: Nixpacks CLI
  slug: cli
- description: The Nixpacks build plan is the JSON representation of how a source directory will be turned into a container image. A plan declares the list of providers used, top-level `variables`, `staticAssets`, `
  name: Nixpacks Build Plan
  slug: build-plan
- description: Projects can override or extend the auto-detected build plan by committing a `nixpacks.toml` (or `nixpacks.json`) file at the root of the repository. The configuration file mirrors the build-plan stru
  name: Nixpacks Configuration File (nixpacks.toml)
  slug: configuration-file
- description: Providers are the pluggable modules that detect a language or framework in the source directory and contribute their portion of the build plan. Nixpacks ships with providers for Node (npm, pnpm, Yarn,
  name: Nixpacks Language Providers
  slug: providers
- description: The official `iloveitaly/github-action-nixpacks` GitHub Action wraps the Nixpacks CLI so that CI pipelines can build and optionally push OCI images directly from a workflow without installing Nixpacks
  name: Nixpacks GitHub Action
  slug: github-action
artifact_total: 6
common:
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/railwayapp/nixpacks/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/nixpacks/security/nixpacks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nixpacks-domain-security.yml
- group: company
  title: Nixpacks Website
  type: Website
  url: https://nixpacks.com
- group: docs
  title: Nixpacks Documentation
  type: Documentation
  url: https://nixpacks.com/docs
- group: start
  title: Nixpacks Getting Started
  type: GettingStarted
  url: https://nixpacks.com/docs/getting-started
- group: other
  title: Nixpacks Install Guide
  type: Install
  url: https://nixpacks.com/docs/install
- group: build
  title: Railway GitHub Organization
  type: GitHubOrganization
  url: https://github.com/railwayapp
- group: build
  title: Nixpacks GitHub Repository
  type: GitHubRepository
  url: https://github.com/railwayapp/nixpacks
- group: build
  title: Nixpacks Source
  type: SourceCode
  url: https://github.com/railwayapp/nixpacks
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/railwayapp/nixpacks/blob/main/LICENSE
- group: operate
  title: Nixpacks Issues
  type: Issues
  url: https://github.com/railwayapp/nixpacks/issues
- group: operate
  title: Nixpacks Releases
  type: ChangeLog
  url: https://github.com/railwayapp/nixpacks/releases
- group: other
  title: Nixpacks Docker Image
  type: ContainerImage
  url: https://github.com/railwayapp/nixpacks/pkgs/container/nixpacks
- group: other
  title: Railway
  type: Provider
  url: https://railway.app
- group: other
  title: Railpack
  type: Successor
  url: https://github.com/railwayapp/railpack
- group: company
  title: Railway on Twitter/X
  type: Twitter
  url: https://twitter.com/Railway
- group: commercial
  href: https://artifacts.apis.io/nixpacks/terms/nixpacks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nixpacks-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/nixpacks/data-license/nixpacks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nixpacks-data-license.yml
created: '2026-05-24'
description: Nixpacks is an open-source build tool that converts application source code into OCI-compliant Docker images by combining language-specific providers, Nix packages, and Buildkit. Originally created by Railway as the build system powering the Railway platform, Nixpacks inspects a project's source, selects one or more providers (Node, Python, Ruby, Go, Java, Rust, PHP, Elixir, Deno, Crystal, .NET, Swift, Scala, Dart, Haskell, Gleam, Zig, Clojure, Lunatic, Cobol, Scheme, F#, Staticfile, and more), and produces a reproducible build plan composed of setup, install, build, and start phases. The plan declares Nix packages, apt packages, environment variables, commands, and cache directories, and can be customized via a `nixpacks.toml` file, CLI flags, or environment variables. Compared with Cloud Native Buildpacks, Nixpacks uses Nix as its package layer, ships as a single Rust CLI, and outputs a plain Dockerfile/OCI image without requiring a buildpack lifecycle. The project is MIT
  licensed and currently in maintenance mode; Railway recommends Railpack as the actively developed successor.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nixpacks.png
layout: provider
modified: '2026-05-24'
name: Nixpacks
nav: Providers
network: true
overview: 'Nixpacks is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Build Tools, Cloud Native Buildpacks, Docker, OCI, and Nix.


  Nixpacks'' developer surface includes documentation, getting-started guide, changelog, and 15 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.81
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/nixpacks/nixpacks-2026-06-20T190333.png
security:
- kind: domain-security
  name: Nixpacks Domain Security
  slug: nixpacks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nixpacks
tags:
- Build Tools
- Cloud Native Buildpacks
- Docker
- OCI
- Nix
- Nixpkgs
- Container Images
- Application Packaging
- Railway
- Open Source
- Rust
- DevOps
- Platform Engineering
- Platform-as-a-Service
website: https://nixpacks.com
---
