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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The PowerSync Service exposes a streaming sync protocol over HTTP/WebSocket that client SDKs connect to using JWT authentication. Clients submit their current bucket state and the service streams real
  name: PowerSync Sync Service API
  slug: sync-service
- description: 'Client SDK for JavaScript and browser environments using Wasm-backed SQLite. Provides a PowerSyncDatabase class for local SQLite management with reactive queries, offline write queuing, and automatic '
  name: PowerSync JavaScript / Web SDK
  slug: javascript-sdk
- description: Client SDK for React Native and Expo applications, enabling offline-first mobile apps backed by embedded SQLite synced to Postgres, MongoDB, MySQL, or SQL Server.
  name: PowerSync React Native SDK
  slug: react-native-sdk
- description: Client SDK for Flutter and Dart applications providing embedded SQLite sync with Rust-backed native connection pools and built-in encryption support.
  name: PowerSync Flutter / Dart SDK
  slug: flutter-sdk
- description: Client SDK for Kotlin Multiplatform applications, enabling offline-first Android and cross-platform apps with embedded SQLite synced to backend databases.
  name: PowerSync Kotlin SDK
  slug: kotlin-sdk
- description: Client SDK for Swift applications enabling offline-first iOS and macOS apps with embedded SQLite synced to backend databases via the PowerSync Service.
  name: PowerSync Swift SDK
  slug: swift-sdk
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/powersync/security/powersync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powersync-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powersync.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.powersync.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/powersync-ja
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/journeyapps-powersync/
- group: company
  title: ''
  type: Blog
  url: https://powersync.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://powersync.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.powersync.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/powersync_
- group: operate
  title: ''
  type: ChangeLog
  url: https://releases.powersync.com/
- group: commercial
  href: https://artifacts.apis.io/powersync/plans/powersync-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/powersync-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/powersync/rate-limits/powersync-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/powersync-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/powersync/finops/powersync-finops.yml
  title: ''
  type: FinOps
  url: finops/powersync-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/powersync-ja/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://powersync.com/.well-known/agent-skills/index.json
created: '2026-06-12'
description: 'PowerSync is a sync engine that automatically synchronizes backend databases (Postgres, MongoDB, MySQL, SQL Server) with client-side SQLite, enabling offline-first and local-first applications. It consists of two components: the PowerSync Service (available as a managed cloud service or self-hosted via Docker) and a set of open-source client SDKs. Client SDKs are available for JavaScript/Web, React Native, Flutter/Dart, Kotlin, Swift, Node.js, .NET, and Rust. Authentication is handled via JWT tokens, with support for major providers including Auth0, Firebase, Supabase, Amazon Cognito, and Azure AD. PowerSync streams database changes in real-time so clients can query and mutate local SQLite without waiting on the network.'
finops:
- has_sources: true
  method: generated
  name: PowerSync Finops
  primary_unit: ''
  service_category: Database
  slug: powersync-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/powersync.png
jsonld:
- class_count: 4
  name: Powersync Context
  property_count: 37
  slug: powersync-context
layout: provider
modified: '2026-06-12'
name: PowerSync
nav: Providers
network: true
overview: 'PowerSync is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Database, Sync, Offline-First, and SQLite.


  The PowerSync catalog on APIs.io includes 1 JSON-LD context.


  PowerSync''s developer surface includes documentation, engineering blog, pricing, changelog, and 11 more developer resources.'
plans:
- name: PowerSync Plans Pricing
  plan_count: 4
  slug: powersync-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 10
  name: PowerSync Rate Limits
  slug: powersync-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 17.9
    discoverability: 69.6
    operational_transparency: 40.5
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/powersync/powersync-2026-06-20T192032.png
security:
- kind: domain-security
  name: PowerSync Domain Security
  slug: powersync-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: powersync
tags:
- Developer Tools
- Database
- Sync
- Offline-First
- SQLite
- Local-First
- Real-Time
website: https://powersync.com/
---
