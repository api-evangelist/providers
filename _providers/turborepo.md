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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Turborepo Agentic Access
  operation_count: 6
  slug: turborepo-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL_template: '{protocol}://{host}'
  baseurl_source: spec_template
  description: Operations for recording cache usage analytics
  name: Turborepo Analytics API
  slug: turborepo-analytics-api
- baseURL_template: '{protocol}://{host}'
  baseurl_source: spec_template
  description: Operations for managing cache artifacts
  name: Turborepo Artifacts API
  slug: turborepo-artifacts-api
artifact_total: 30
collections:
- collection_type: open
  name: Turborepo Remote Cache analytics API
  slug: open-turborepo-analytics-api
- collection_type: open
  name: Turborepo Remote Cache analytics artifacts API
  slug: open-turborepo-artifacts-api
- collection_type: open
  name: Turborepo Remote Cache API
  slug: open-turborepo-remote-cache-api
common:
- group: other
  href: https://artifacts.apis.io/turborepo/capabilities/turborepo-capability-edges.yml
  title: Turborepo Business Capability Map
  type: CapabilityMap
  url: capabilities/turborepo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.turborepo.dev/
- group: agent
  href: https://artifacts.apis.io/turborepo/agentic-access/turborepo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turborepo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/turborepo/security/turborepo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turborepo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/turborepo/authentication/turborepo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turborepo-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://turborepo.dev
- group: docs
  title: ''
  type: Documentation
  url: https://turborepo.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://turborepo.dev/docs/getting-started/installation
- group: docs
  title: turbo.json Configuration Reference
  type: Documentation
  url: https://turborepo.dev/docs/reference/configuration
- group: docs
  title: CLI Reference
  type: Documentation
  url: https://turborepo.dev/docs/reference
- group: docs
  title: Remote Caching
  type: Documentation
  url: https://turborepo.dev/docs/core-concepts/remote-caching
- group: docs
  title: Crafting Your Repository
  type: Documentation
  url: https://turborepo.dev/docs/crafting-your-repository
- group: docs
  title: Telemetry
  type: Documentation
  url: https://turborepo.dev/docs/telemetry
- group: company
  title: ''
  type: Blog
  url: https://turborepo.dev/blog
- group: docs
  title: Showcase
  type: Documentation
  url: https://turborepo.dev/showcase
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vercel/turborepo
- group: build
  title: Turborepo (vercel/turborepo)
  type: SourceCode
  url: https://github.com/vercel/turborepo
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/vercel/turborepo/releases
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/vercel/turborepo/blob/main/LICENSE
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/vercel/turborepo/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/vercel/turborepo/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: Contributing Guide
  type: Documentation
  url: https://github.com/vercel/turborepo/blob/main/CONTRIBUTING.md
- group: build
  title: turbo on npm
  type: Package
  url: https://www.npmjs.com/package/turbo
- group: build
  title: create-turbo on npm
  type: Package
  url: https://www.npmjs.com/package/create-turbo
- group: build
  title: eslint-config-turbo
  type: Package
  url: https://www.npmjs.com/package/eslint-config-turbo
- group: build
  title: eslint-plugin-turbo
  type: Package
  url: https://www.npmjs.com/package/eslint-plugin-turbo
- group: build
  title: turbo-ignore
  type: Package
  url: https://www.npmjs.com/package/turbo-ignore
- group: build
  title: Examples
  type: CodeExamples
  url: https://github.com/vercel/turborepo/tree/main/examples
- group: docs
  title: Turborepo on Vercel
  type: Documentation
  url: https://vercel.com/docs/monorepos/turborepo
- group: docs
  title: Remote Caching on Vercel
  type: Documentation
  url: https://vercel.com/docs/monorepos/remote-caching
- group: commercial
  title: Vercel Pricing (Remote Cache)
  type: Pricing
  url: https://vercel.com/pricing
- group: auth
  title: Vercel Tokens
  type: Authentication
  url: https://vercel.com/account/tokens
- group: operate
  title: ''
  type: Forums
  url: https://github.com/vercel/turborepo/discussions
- group: other
  title: ''
  type: X
  url: https://x.com/turborepo
- group: company
  title: ''
  type: BlueSky
  url: https://bsky.app/profile/turborepo.com
- group: commercial
  href: https://artifacts.apis.io/turborepo/terms/turborepo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/turborepo-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/turborepo/data-license/turborepo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/turborepo-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Turborepo is a high-performance build system for JavaScript and TypeScript codebases, built by Vercel and written in Rust. It accelerates monorepo development by orchestrating task pipelines with explicit dependency graphs, hashing task inputs to skip redundant work, and caching task outputs locally and remotely so the same build/lint/test never runs twice across developers and CI. The project ships the turbo CLI (turbo run, prune, watch, boundaries, ls, query, generate, login, link, telemetry) plus an open Remote Cache HTTP API specification that any server can implement — Vercel's Remote Cache is the reference, and community implementations enable fully self-hosted caching. Turborepo is MIT-licensed open source at github.com/vercel/turborepo.
features:
- High-performance build system for JavaScript and TypeScript monorepos, written in Rust
- Task pipeline orchestration with dependsOn graphs (turbo run build, lint, test)
- Content-addressable local caching of task outputs
- Remote Caching with shared artifact store across teammates and CI
- Open Remote Cache API specification — any HTTP server can implement it
- Vercel Remote Cache as the reference implementation (api.vercel.com)
- Self-hosted remote cache compatible (ducktors/turborepo-remote-cache, brunojppb/turbo-cache-server)
- Package manager support — npm, pnpm, Yarn, Bun
- turbo prune for shipping minimal monorepo subsets to Docker/production
- turbo watch for single-process dependency-aware task watching
- turbo boundaries for enforcing architectural rules between packages
- turbo query — GraphQL queries over monorepo structure
- turbo ls for listing packages and dependencies
- turbo gen scaffolding for new apps and packages
- turbo-ignore helper for CI skip-build decisions based on affected packages
- Codemods via turbo-codemod for upgrading between major versions
- VS Code extension (turbo-vsc) and ESLint plugin/config
- Telemetry CLI (turbo telemetry enable/disable/status) with anonymous opt-out
- Login flow (turbo login, turbo link, turbo unlink) for Remote Cache provider auth
- turbo bin and turbo docs helper commands
- MIT licensed, open source on GitHub (vercel/turborepo)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turborepo.png
layout: provider
modified: '2026-05-25'
name: Turborepo
nav: Providers
network: true
overview: 'Turborepo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Analytics API and Artifacts API. Tagged areas include Build Systems, Monorepo, JavaScript, TypeScript, and Caching.


  The Turborepo catalog on APIs.io includes 1 Spectral governance ruleset.


  Turborepo''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, changelog, code examples, and 30 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Turborepo API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 1
  slug: turborepo-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/turborepo/turborepo-2026-06-20T195834.png
security:
- kind: authentication
  name: Turborepo Authentication
  slug: turborepo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Turborepo Domain Security
  slug: turborepo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turborepo
tags:
- Build Systems
- Monorepo
- JavaScript
- TypeScript
- Caching
- Open Source
- Rust
- Vercel
- Developer Tools
- CI/CD
website: https://www.turborepo.dev/
---
