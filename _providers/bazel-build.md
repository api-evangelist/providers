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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bazel Agentic Access
  operation_count: 5
  slug: bazel-build-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: The `bazel` command line tool is the primary user-facing surface of Bazel. It exposes commands such as `build`, `test`, `run`, `query`, `cquery`, `aquery`, `mod`, `fetch`, `info`, `coverage`, and `cle
  name: Bazel Command Line Interface
  slug: bazel-cli
- description: Bazel's build rules, macros, and module extensions are written in Starlark — a deterministic Python dialect. The Starlark Build API exposes the rule(), repository_rule(), module_extension(), aspect(),
  name: Bazel Starlark Build API
  slug: bazel-starlark-api
- description: Bazel speaks the open Remote Execution API (REAPI), a gRPC protocol for content-addressable storage and distributed action execution. REAPI lets Bazel offload compile, test, and link actions to a remo
  name: Bazel Remote Execution API
  slug: bazel-remote-execution-api
- description: The Build Event Protocol (BEP) is Bazel's structured stream of build events — target configured, progress, test results, action executed, build finished — emitted during every invocation. BEP can be w
  name: Bazel Build Event Protocol
  slug: bazel-build-event-protocol
- baseURL: https://bcr.bazel.build
  baseurl_source: declared
  description: Per-module metadata and version manifests
  name: Bazel Modules API
  slug: bazel-build-modules-api
- baseURL: https://bcr.bazel.build
  baseurl_source: declared
  conformant_ops: 1
  description: Registry-wide metadata
  name: Bazel Registry API
  slug: bazel-build-registry-api
artifact_total: 32
collections:
- collection_type: open
  name: Bazel Central Registry Modules API
  slug: open-bazel-build-modules-api
- collection_type: open
  name: Bazel Central Modules Registry API
  slug: open-bazel-build-registry-api
- collection_type: open
  name: Bazel Central Registry API
  slug: open-bazel-central-registry
common:
- group: other
  href: https://artifacts.apis.io/bazel-build/capabilities/bazel-build-capability-edges.yml
  title: Bazel Business Capability Map
  type: CapabilityMap
  url: capabilities/bazel-build-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://bazel.build/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bazelbuild/remote-apis/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/bazelbuild/remote-apis/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bazelbuild/remote-apis/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/bazel-build/agentic-access/bazel-build-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bazel-build-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bazel-build/security/bazel-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bazel-build-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://bazel.build/
- group: docs
  title: ''
  type: Documentation
  url: https://bazel.build/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://bazel.build/start
- group: docs
  title: ''
  type: APIReference
  url: https://bazel.build/reference
- group: company
  title: ''
  type: Blog
  url: https://blog.bazel.build/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bazelbuild
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bazelbuild/bazel
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bazelbuild/bazel-central-registry
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bazelbuild/bazelisk
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bazelbuild/buildtools
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bazelbuild/bazel-gazelle
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bazelbuild/bazel-skylib
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bazelbuild/remote-apis
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/bazelbuild/bazel/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/bazelbuild/bazel/issues
- group: operate
  title: ''
  type: RoadMap
  url: https://bazel.build/about/roadmap
- group: other
  title: ''
  type: Governance
  url: https://bazel.build/contribute/contribution-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/bazelbuild/bazel/blob/master/LICENSE
- group: auth
  title: ''
  type: Security
  url: https://bazel.build/about/security
- group: operate
  title: ''
  type: Forums
  url: https://slack.bazel.build/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/bazel
- group: build
  title: Bazelisk (Bazel version launcher)
  type: Tools
  url: https://github.com/bazelbuild/bazelisk
- group: build
  title: Buildifier, Buildozer, Unused_deps formatters
  type: Tools
  url: https://github.com/bazelbuild/buildtools
- group: build
  title: Gazelle BUILD file generator
  type: Tools
  url: https://github.com/bazelbuild/bazel-gazelle
- group: build
  title: rules_java
  type: SDKs
  url: https://github.com/bazelbuild/rules_java
- group: build
  title: rules_cc
  type: SDKs
  url: https://github.com/bazelbuild/rules_cc
- group: build
  title: rules_python
  type: SDKs
  url: https://github.com/bazelbuild/rules_python
- group: build
  title: rules_go
  type: SDKs
  url: https://github.com/bazelbuild/rules_go
- group: build
  title: rules_rust
  type: SDKs
  url: https://github.com/bazelbuild/rules_rust
- group: build
  title: rules_swift
  type: SDKs
  url: https://github.com/bazelbuild/rules_swift
- group: build
  title: rules_apple
  type: SDKs
  url: https://github.com/bazelbuild/rules_apple
- group: build
  title: rules_kotlin
  type: SDKs
  url: https://github.com/bazelbuild/rules_kotlin
- group: build
  title: rules_scala
  type: SDKs
  url: https://github.com/bazelbuild/rules_scala
- group: build
  title: rules_nodejs
  type: SDKs
  url: https://github.com/bazelbuild/rules_nodejs
- group: build
  title: rules_docker
  type: SDKs
  url: https://github.com/bazelbuild/rules_docker
- group: build
  title: rules_oci
  type: SDKs
  url: https://github.com/bazelbuild/rules_oci
- group: build
  title: rules_proto
  type: SDKs
  url: https://github.com/bazelbuild/rules_proto
- group: build
  title: rules_pkg
  type: SDKs
  url: https://github.com/bazelbuild/rules_pkg
- group: build
  title: bazel-skylib (common Starlark functions)
  type: SDKs
  url: https://github.com/bazelbuild/bazel-skylib
- group: build
  title: IntelliJ / CLion / Android Studio plugin
  type: Plugins
  url: https://github.com/bazelbuild/intellij
- group: build
  title: VS Code Bazel extension
  type: Plugins
  url: https://github.com/bazelbuild/vscode-bazel
- group: build
  title: Bazel examples repository
  type: CodeExamples
  url: https://github.com/bazelbuild/examples
- group: design
  href: https://artifacts.apis.io/bazel-build/vocabulary/bazel-build-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bazel-build-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bazel-build/json-ld/bazel-build-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bazel-build-context.jsonld
- group: design
  href: https://artifacts.apis.io/bazel-build/rules/bazel-build-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bazel-build-rules.yml
- group: commercial
  title: Apache License 2.0
  type: License
  url: https://github.com/bazelbuild/bazel/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/bazel-build/terms/bazel-build-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bazel-build-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/bazel-build/data-license/bazel-build-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bazel-build-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bazel.build/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bazel.build/.well-known/skills/index.json
created: '2026-05-25'
description: Bazel is a fast, scalable, multi-language and extensible build tool open-sourced by Google. It supports software projects of any size across Java, C++, Go, Python, Rust, Swift, Kotlin, Scala, Android, iOS, and many other languages and platforms. Bazel uses a hermetic, sandboxed execution model with content-addressable caching, parallel builds, and remote execution. The project ships the `bazel` CLI, the Starlark extension language for build rules, the MODULE.bazel external-dependency system (Bzlmod), and the Bazel Central Registry — a public HTTP index registry that hosts community-maintained Bazel modules.
examples:
- key_count: 5
  name: Bcr Rules Python Metadata Example
  slug: bcr-rules-python-metadata-example
- key_count: 6
  name: Bcr Source Archive Example
  slug: bcr-source-archive-example
features:
- description: One build tool spans Java, C++, Go, Python, Rust, Swift, Kotlin, Scala, Android, iOS, Objective-C, and dozens of community-maintained language rules.
  name: Multi-Language Support
- description: Sandboxed action execution and explicit dependency declarations make Bazel builds reproducible across machines and CI runners.
  name: Hermetic, Reproducible Builds
- description: Fine-grained action graph and Merkle-tree based caching mean only what changed gets rebuilt, even in monorepos with millions of targets.
  name: Incremental Builds
- description: Bazel speaks the open Remote Execution API (REAPI) so teams can share a Content-Addressable Store and offload actions to a remote build farm.
  name: Remote Caching and Execution
- description: MODULE.bazel + the Bazel Central Registry replace the legacy WORKSPACE system with versioned, transitive, registry-resolved modules.
  name: Bzlmod External Dependencies
- description: A deterministic Python-like DSL for writing custom rules, repository rules, module extensions, and aspects without touching Bazel internals.
  name: Starlark Extension Language
- description: Every invocation emits a structured BEP/BES stream consumable by CI dashboards, observability tools, and flake detectors.
  name: Build Event Protocol
- description: bazel query, cquery (configured), and aquery (action graph) let you inspect dependency graphs, configuration transitions, and the actual actions Bazel will run.
  name: Query Languages
- description: Platform-aware toolchain selection lets one BUILD graph target Linux, macOS, Windows, Android, iOS, and embedded targets from the same source tree.
  name: Toolchain Resolution
- description: Long-lived worker processes (javac, scalac, etc.) amortize JVM and compiler startup across many actions for faster incremental builds.
  name: Persistent Workers
- description: Default public index of Bazel modules at bcr.bazel.build with searchable UI at registry.bazel.build.
  name: Bazel Central Registry
- description: Pins the exact Bazel version per project via .bazelversion so every contributor and CI runner uses the same build tool.
  name: Bazelisk Version Launcher
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bazel-build.png
json_schemas:
- name: Bazel Registry Metadata
  property_count: 2
  slug: bcr-bazel-registry
- name: BCR Module Metadata
  property_count: 5
  slug: bcr-metadata
- name: BCR Module Source
  property_count: 1
  slug: bcr-source
jsonld:
- class_count: 33
  name: Bazel Build Context
  property_count: 2
  slug: bazel-build-context
layout: provider
mcp_servers:
- description: Remote MCP server at bazel.build over HTTP; 3 tools listed.
  name: Bazel MCP Server
  slug: bazel-build
modified: '2026-05-25'
name: Bazel
nav: Providers
network: true
overview: 'Bazel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Modules API, Registry API, and 4 more. Tagged areas include Build Systems, Build Tools, Bzlmod, CI/CD, and Developer Tools.


  The Bazel catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Bazel''s developer surface includes developer portal, documentation, getting-started guide, API reference, engineering blog, changelog, Stack Overflow tag, and 50 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bazel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bazel-build-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Bazel API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: bazel-build-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 48.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.13
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 30.4
    contract_governance: 27.3
    contract_quality: 67.9
    developer_ergonomics: 66.7
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bazel-build/bazel-build-2026-06-20T173055.png
security:
- kind: domain-security
  name: Bazel Domain Security
  slug: bazel-build-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bazel-build
tags:
- Build Systems
- Build Tools
- Bzlmod
- CI/CD
- Developer Tools
- Hermetic Builds
- Monorepo
- Open Source
- Remote Execution
- Starlark
website: https://bazel.build/
---
