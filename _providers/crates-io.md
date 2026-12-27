---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: crates.io Agentic Access
  operation_count: 15
  slug: crates-io-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 2
apis:
- baseURL: https://index.crates.io
  baseurl_source: spec
  description: Registry configuration document
  name: crates.io Config API
  phrasing_intents:
  - id: getRegistryConfig
    intent: Get the sparse index configuration
    question: Where does a sparse-index client fetch the registry configuration?
  phrasing_ops: 1
  slug: crates-io-config-api
- baseURL: https://crates.io
  baseurl_source: spec
  conformant_ops: 0
  description: Search and manage Rust crates
  name: crates.io Crates API
  phrasing_intents:
  - id: searchCrates
    intent: Search the crate registry
    question: How do I find a crate by name or keyword?
  - id: publishCrate
    intent: Publish a new crate version
    question: How do I publish a new version of a crate?
  - id: getCrate
    intent: Get a crate's details and versions
    question: Who owns a crate and what versions does it have?
  phrasing_ops: 3
  slug: crates-io-crates-api
- baseURL: https://index.crates.io
  baseurl_source: spec
  description: Per-crate index metadata files served over HTTP
  name: crates.io Index API
  phrasing_intents:
  - id: getIndexOneChar
    intent: Get the index for a one-letter crate
    question: How do I read the index entries for a single-character crate like a or z?
  - id: getIndexTwoChar
    intent: Get the index for a two-character crate
    question: What does the sparse index contain for a crate whose name is only two characters?
  - id: getIndexThreeChar
    intent: Get the index for a three-letter crate
    question: How do I read the index for a three-letter crate name?
  - id: getIndexLong
    intent: Get the index for a long crate name
    question: How do I read the sparse index entries for a crate longer than four characters?
  phrasing_ops: 4
  slug: crates-io-index-api
- baseURL: https://crates.io
  baseurl_source: spec
  description: List, add, and remove crate owners
  name: crates.io Owners API
  phrasing_intents:
  - id: listOwners
    intent: List owners of a crate
    question: Who owns a given crate on crates.io?
  - id: addOwner
    intent: Invite owners to a crate
    question: How do I add a new owner to a crate?
  - id: removeOwner
    intent: Remove owners from a crate
    question: How do I take away crate ownership from someone?
  phrasing_ops: 3
  slug: crates-io-owners-api
- baseURL: https://crates.io
  baseurl_source: spec
  description: Yank and unyank crate versions
  name: crates.io Versions API
  phrasing_intents:
  - id: getCrateVersion
    intent: Get a crate's version metadata
    question: What does a particular version of a crate contain?
  - id: downloadCrate
    intent: Download a crate's tarball
    question: How do I download a crate's source tarball?
  - id: yankVersion
    intent: Yank a crate version
    question: How do I stop Cargo from picking a bad crate version?
  - id: unyankVersion
    intent: Restore a yanked crate version
    question: Can I undo a yank on a crate version?
  phrasing_ops: 4
  slug: crates-io-versions-api
artifact_total: 40
collections:
- collection_type: open
  name: crates.io Sparse Index Config API
  slug: open-crates-io-config-api
- collection_type: open
  name: .io Sparse Index Config Crates API
  slug: open-crates-io-crates-api
- collection_type: open
  name: crates.io Sparse Config Index API
  slug: open-crates-io-index-api
- collection_type: open
  name: crates.io Sparse Index Config Owners API
  slug: open-crates-io-owners-api
- collection_type: open
  name: crates.io Sparse Index API
  slug: open-crates-io-sparse-index
- collection_type: open
  name: crates.io Sparse Index Config Versions API
  slug: open-crates-io-versions-api
- collection_type: open
  name: crates.io Web API
  slug: open-crates-io-web-api
common:
- group: other
  href: https://artifacts.apis.io/crates-io/capabilities/crates-io-capability-edges.yml
  title: crates.io Business Capability Map
  type: CapabilityMap
  url: capabilities/crates-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crates-io/agentic-access/crates-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crates-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crates-io/security/crates-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crates-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crates-io/security/crates-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crates-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crates-io/authentication/crates-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crates-io-authentication.yml
- group: start
  title: crates.io
  type: Portal
  url: https://crates.io
- group: docs
  title: The Cargo Book
  type: Documentation
  url: https://doc.rust-lang.org/cargo/
- group: docs
  title: Registry Web API Reference
  type: Documentation
  url: https://doc.rust-lang.org/cargo/reference/registry-web-api.html
- group: docs
  title: Registry Index (Sparse + Git) Reference
  type: Documentation
  url: https://doc.rust-lang.org/cargo/reference/registry-index.html
- group: docs
  title: Cargo Registries Overview
  type: Documentation
  url: https://doc.rust-lang.org/cargo/reference/registries.html
- group: docs
  title: Registry Authentication
  type: Documentation
  url: https://doc.rust-lang.org/cargo/reference/registry-authentication.html
- group: start
  title: Publishing on crates.io
  type: GettingStarted
  url: https://doc.rust-lang.org/cargo/reference/publishing.html
- group: build
  title: rust-lang/crates.io Source Code
  type: GitHubOrganization
  url: https://github.com/rust-lang/crates.io
- group: build
  title: rust-lang/crates.io-index (legacy git index)
  type: SourceCode
  url: https://github.com/rust-lang/crates.io-index
- group: build
  title: crates.io-index Archive
  type: SourceCode
  url: https://github.com/rust-lang/crates.io-index-archive
- group: build
  title: rust-lang/cargo
  type: SourceCode
  url: https://github.com/rust-lang/cargo
- group: build
  title: crates-io-auth-action (Trusted Publishing)
  type: Tools
  url: https://github.com/rust-lang/crates-io-auth-action
- group: build
  title: crates.io and Cargo Teams Home
  type: GitHubOrganization
  url: https://github.com/rust-lang/crates-io-cargo-teams
- group: build
  title: crates-io-ops-bot
  type: Tools
  url: https://github.com/rust-lang/crates-io-ops-bot
- group: build
  title: crates.io OpenGraph image generator
  type: Tools
  url: https://github.com/rust-lang/crates_io_og_image
- group: build
  title: crates.io Heroku metrics collector
  type: Tools
  url: https://github.com/rust-lang/crates-io-heroku-metrics
- group: operate
  title: crates.io Status
  type: StatusPage
  url: https://status.crates.io/
- group: company
  title: Inside Rust Blog
  type: Blog
  url: https://blog.rust-lang.org/inside-rust/
- group: operate
  title: Rust 1.68 — Sparse registry protocol
  type: ChangeLog
  url: https://blog.rust-lang.org/2023/03/09/Rust-1.68.0.html
- group: docs
  title: Contributing to crates.io
  type: Documentation
  url: https://github.com/rust-lang/crates.io/blob/main/CONTRIBUTING.md
- group: auth
  title: Security Policy
  type: SecurityPolicy
  url: https://github.com/rust-lang/crates.io/blob/main/SECURITY.md
- group: build
  title: Code of Conduct
  type: CodeOfConduct
  url: https://github.com/rust-lang/crates.io/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache 2.0 License
  type: License
  url: https://github.com/rust-lang/crates.io/blob/main/LICENSE-APACHE
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/rust-lang/crates.io/blob/main/LICENSE-MIT
- group: operate
  title: help@crates.io
  type: Support
  url: mailto:help@crates.io
- group: operate
  title: Zulip —
  type: Forums
  url: https://rust-lang.zulipchat.com/#narrow/stream/318791-t-crates-io
- group: operate
  title: GitHub Discussions
  type: Forums
  url: https://github.com/rust-lang/crates.io/discussions
- group: docs
  title: Policies
  type: Documentation
  url: https://crates.io/policies
- group: docs
  title: Data Access
  type: Documentation
  url: https://crates.io/data-access
- group: docs
  title: docs.rs (companion documentation host)
  type: Documentation
  url: https://docs.rs
- group: other
  title: Rust Foundation
  type: Sponsor
  url: https://foundation.rust-lang.org/
- group: other
  title: Amazon Web Services (infrastructure)
  type: Sponsor
  url: https://aws.amazon.com/
- group: other
  title: Fastly (CDN)
  type: Sponsor
  url: https://www.fastly.com/
- group: commercial
  href: https://artifacts.apis.io/crates-io/data-license/crates-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crates-io-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: crates.io is the official package registry for the Rust programming language, operated by the crates.io team under the Rust Foundation with infrastructure support from Amazon Web Services and Fastly. It exposes a Web API at /api/v1 used by Cargo and the website for search, publishing, yanking, and owner management, plus a sparse HTTP index at index.crates.io that has been Cargo's default registry protocol since Rust 1.70 (June 2023). The legacy git index is still mirrored. Every published version is checksummed with SHA-256 and companion documentation is auto-built on docs.rs. The crates.io source code is dual-licensed under Apache-2.0 and MIT and runs on Rust (axum, diesel) with a SvelteKit frontend.
examples:
- key_count: 2
  name: crates.io Config Example
  slug: crates-io-config-example
- key_count: 2
  name: crates.io Get Crate Example
  slug: crates-io-get-crate-example
- key_count: 2
  name: crates.io Search Example
  slug: crates-io-search-example
- key_count: 2
  name: crates.io Sparse Index Example
  slug: crates-io-sparse-index-example
features:
- Centralized package registry for the Rust programming language operated by the crates.io team under the Rust Foundation
- Web API at https://crates.io/api/v1 for search, crate detail, version detail, download redirect, publish, yank, unyank, and owner management
- Sparse HTTP index at https://index.crates.io (default for Cargo since Rust 1.70) — replaces the legacy git index for the vast majority of fetches
- Legacy git index at https://github.com/rust-lang/crates.io-index still mirrored for source replacement and offline scenarios
- SHA-256 checksums published per version for tamper-evident downloads
- Index format v2 with features2 map for namespaced and weak-dep features
- Per-crate keywords, categories, and reverse-dependency listings on the website
- Authentication via per-user API tokens scoped to publish, yank, and owner-management permissions
- Trusted Publishing flow via crates-io-auth-action exchanging GitHub Actions OIDC tokens for short-lived publish tokens
- Open source under Apache-2.0 and MIT — backend in Rust (axum + diesel), frontend in SvelteKit/TypeScript
- Infrastructure sponsored by Amazon Web Services (file hosting) and Fastly (CDN)
- Status page at status.crates.io reporting crates.io and docs.rs uptime
- Companion documentation host docs.rs auto-builds and serves docs for every published crate version
- No paid plans — operated as a public good of the Rust ecosystem
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crates-io.png
json_schemas:
- name: crates.io Crate
  property_count: 4
  slug: crates-io-crate
- name: crates.io Sparse Index Entry
  property_count: 10
  slug: crates-io-index-entry
json_structures:
- name: crates.io Crate Structure
  property_count: 0
  slug: crates-io-crate-structure
jsonld:
- class_count: 0
  name: Crates Io Context
  property_count: 8
  slug: crates-io-context
layout: provider
modified: '2026-05-25'
name: crates.io
nav: Providers
network: true
overview: 'crates.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Config API, Crates API, Index API, and 2 more. Tagged areas include Rust, Package Registry, Crates, Cargo, and Open Source.


  The crates.io catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  crates.io''s developer surface includes authentication, developer portal, documentation, getting-started guide, tooling, engineering blog, changelog, and 32 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: crates.io — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: crates-io-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: crates.io API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 2
    info: 1
    warn: 3
  slug: crates-io-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.91
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 13.6
    contract_quality: 69.7
    developer_ergonomics: 48.8
    discoverability: 57.1
    operational_transparency: 42.9
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crates-io/crates-io-2026-06-20T175213.png
security:
- kind: authentication
  name: crates.io Authentication
  slug: crates-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: crates.io Domain Security
  slug: crates-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: crates.io Vulnerability Disclosure
  slug: crates-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: crates-io
tags:
- Rust
- Package Registry
- Crates
- Cargo
- Open Source
- Developer Tools
- Rust Foundation
website: https://crates.io
---
