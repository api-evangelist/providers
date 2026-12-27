---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Milkman is an extensible request/response workbench for various protocols like HTTP, gRPC, GraphQL, WebSocket, Socket.IO, JDBC/SQL, Cassandra, and MCP. The plugin-based desktop application supports wo
  name: Milkman
  slug: milkman
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/milkman/cli/milkman-cli.yml
  title: ''
  type: CLI
  url: cli/milkman-cli.yml
- group: auth
  href: https://artifacts.apis.io/milkman/authentication/milkman-authentication.yml
  title: ''
  type: Authentication
  url: authentication/milkman-authentication.yml
- group: other
  href: https://artifacts.apis.io/milkman/hosts/milkman-hosts.yml
  title: ''
  type: Hosts
  url: hosts/milkman-hosts.yml
- group: other
  href: https://artifacts.apis.io/milkman/vendors/milkman-vendors.yml
  title: ''
  type: Vendors
  url: vendors/milkman-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://milkman.dev/docs/development/setup
- group: auth
  href: https://artifacts.apis.io/milkman/security/milkman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/milkman-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/milkman/plans/milkman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/milkman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/milkman/rate-limits/milkman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/milkman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/milkman/finops/milkman-finops.yml
  title: ''
  type: FinOps
  url: finops/milkman-finops.yml
- group: company
  title: ''
  type: Website
  url: https://milkman.dev
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/warmuuh/milkman#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/warmuuh/milkman
- group: company
  title: ''
  type: Blog
  url: https://milkman.dev/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://milkman.dev/privacy-policy
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/warmuuh/milkman/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/warmuuh/milkman/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/warmuuh/milkman/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/milkman/terms/milkman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/milkman-terms-of-service.yml
- group: docs
  title: ''
  type: Documentation
  url: https://milkman.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://milkman.dev/docs/
- group: operate
  title: ''
  type: Support
  url: https://milkman.dev/community/
- group: company
  title: ''
  type: Blog
  url: https://milkman.dev/blog/
- group: commercial
  href: https://artifacts.apis.io/milkman/data-license/milkman-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/milkman-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: 0
    url: https://api.milkman.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-27'
description: Milkman is a JavaFX‑based, open‑source request/response workbench that serves as a desktop alternative to tools like Postman and Insomnia. It offers a plugin‑driven architecture supporting a wide range of protocols such as HTTP/REST, GraphQL, gRPC (including server reflection and streaming), WebSocket, Socket.IO, JDBC/SQL, Cassandra CQL, and the Model Context Protocol (MCP). The application emphasizes low memory usage compared to Electron‑based clients and provides features like workspaces, environments, collections, OAuth handling, import from Postman/Insomnia, Git‑based team sync, a CLI for terminal usage, and a test runner for sequential request execution. The official site https://milkman.dev presents documentation, a blog, community links, and a privacy policy, highlighting its extensibility and active development.
finops:
- has_sources: false
  method: generated
  name: Milkman Finops
  primary_unit: request
  service_category: API
  slug: milkman-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/milkman.png
layout: provider
modified: '2026-04-28'
name: Milkman
nav: Providers
network: true
overview: 'Milkman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, Cassandra, Desktop Application, GraphQL, and gRPC.


  Milkman''s developer surface includes CLI, authentication, getting-started guide, documentation, engineering blog, release notes, API reference, and 16 more developer resources.'
plans:
- name: Milkman Plans Pricing
  plan_count: 3
  slug: milkman-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Milkman Rate Limits
  slug: milkman-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 24.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 24.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/milkman/milkman-2026-06-20T185559.png
security:
- kind: authentication
  name: Milkman Authentication
  slug: milkman-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Milkman Domain Security
  slug: milkman-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: milkman
tags:
- API Client
- Cassandra
- Desktop Application
- GraphQL
- gRPC
- HTTP Client
- JDBC
- MCP
- Open Source
- Socket.IO
- WebSocket
website: https://milkman.dev
---
