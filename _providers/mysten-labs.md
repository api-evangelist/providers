---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Sui full-node JSON-RPC API (OpenRPC 1.2.6) for reading objects, coins, balances, events, checkpoints, dynamic fields, and system state, and for dry-running/executing transaction blocks. 56 methods
  name: Sui JSON-RPC API
  slug: sui-json-rpc-api
- description: The Sui GraphQL RPC API — a GraphQL interface over Sui network data (objects, transactions, events, checkpoints, coins, name service) served from indexed full-node data. Recommended replacement for JS
  name: Sui GraphQL RPC API
  slug: sui-graphql-rpc-api
- description: The Sui full-node gRPC API (Protobuf, sui.rpc.v2) exposing LedgerService, StateService, TransactionExecutionService, MovePackageService, SignatureVerificationService, and SubscriptionService for high-
  name: Sui gRPC API
  slug: sui-grpc-api
artifact_total: 9
asyncapis:
- description: ''
  name: Mysten Labs Subscriptions
  slug: mysten-labs-subscriptions
common:
- group: other
  href: https://artifacts.apis.io/mysten-labs/hosts/mysten-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mysten-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/mysten-labs/integrations/mysten-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mysten-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mysten-labs/vendors/mysten-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mysten-labs-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mystenlabs.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mystenlabs.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.mystenlabs.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sui.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sui.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sui.io/references/sui-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sui.io/guides/developer/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MystenLabs
- group: company
  title: ''
  type: Blog
  url: https://blog.sui.io
- group: company
  title: ''
  type: Website
  url: https://mystenlabs.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sui.io
- group: agent
  href: https://artifacts.apis.io/mysten-labs/llms/mysten-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mysten-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/mysten-labs/well-known/mysten-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mysten-labs-well-known.yml
- group: build
  href: https://artifacts.apis.io/mysten-labs/packages/mysten-labs-packages.yml
  title: ''
  type: Packages
  url: packages/mysten-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/mysten-labs/packages/mysten-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/mysten-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/mysten-labs/mcp/mysten-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mysten-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mysten-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/mysten-labs/grpc/sui/rpc/v2/ledger_service.proto
  title: ''
  type: Protobuf
  url: grpc/sui/rpc/v2/ledger_service.proto
- group: design
  href: https://artifacts.apis.io/mysten-labs/conformance/mysten-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mysten-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mysten-labs/authentication/mysten-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mysten-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/mysten-labs/lifecycle/mysten-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mysten-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mysten-labs/lifecycle/mysten-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mysten-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mysten-labs/changelog/mysten-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mysten-labs-changelog.yml
- group: build
  href: https://artifacts.apis.io/mysten-labs/cli/mysten-labs-cli.yml
  title: ''
  type: CLI
  url: cli/mysten-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/mysten-labs/conventions/mysten-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mysten-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/mysten-labs/errors/mysten-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mysten-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mysten-labs/data-model/mysten-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mysten-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/mysten-labs/asyncapi/mysten-labs-subscriptions.yml
  title: ''
  type: Webhooks
  url: asyncapi/mysten-labs-subscriptions.yml
- group: auth
  href: https://artifacts.apis.io/mysten-labs/security/mysten-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mysten-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mysten-labs/security/mysten-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mysten-labs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/MystenLabs/sui/blob/main/SECURITY.md
- group: start
  href: https://artifacts.apis.io/mysten-labs/sandbox/mysten-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mysten-labs-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mysten-labs/components/mysten-labs-components.yml
  title: ''
  type: Components
  url: components/mysten-labs-components.yml
- group: other
  href: https://artifacts.apis.io/mysten-labs/privacy/mysten-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mysten-labs-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mystenlabs/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mystenlabs/walrus-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mystenlabs/community-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mystenlabs/move-code-review-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mystenlabs/walrus-memory
created: '2026-07-17'
description: 'Mysten Labs is the web3 infrastructure company that created Sui, a Layer 1 blockchain and smart-contract platform built on the Move programming language, and Walrus, a decentralized blob-storage network coordinated on Sui. Mysten Labs publishes the Sui developer platform: a JSON-RPC (OpenRPC) API, a GraphQL RPC API, and a gRPC (Protobuf) API for reading chain state, querying objects and events, and executing transactions, together with first-party TypeScript, Rust, and Move SDKs, the `sui` command-line interface, dApp Kit, and zkLogin/Enoki authentication tooling. The public full-node RPC endpoints are open (no API key), and the platform is fully open source under Apache 2.0.'
image: https://avatars.githubusercontent.com/MystenLabs
layout: provider
mcp_servers:
- description: 'The official Sui documentation MCP server (kapa.ai-powered) for up-to-date answers grounded in Sui docs. Referenced by the Mysten Labs agent-skills repo as the recommended MCP server to query for Sui '
  name: Mysten Labs MCP Server
  slug: sui-docs
modified: '2026-10-06'
name: Mysten Labs
nav: Providers
network: true
overview: 'Mysten Labs is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Web3, Sui, and Move.


  The Mysten Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Mysten Labs'' developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, CLI, and 35 more developer resources.'
random_paper: 15
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 44.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.7
  coverage:
    artifact_dirs: 30
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 79.1
    discoverability: 81.7
    operational_transparency: 61.9
  previous_composite: 46.7
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mysten-labs/mysten-labs-2026-08-07T184544.png
security:
- kind: authentication
  name: Mysten Labs Authentication
  slug: mysten-labs-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Mysten Labs Domain Security
  slug: mysten-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mysten Labs Vulnerability Disclosure
  slug: mysten-labs-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: accessing-data
  slug: mysten-labs-accessing-data
  url: https://artifacts.apis.io/mysten-labs/skills/mysten-labs-accessing-data.md
slug: mysten-labs
tags:
- Company
- Blockchain
- Web3
- Sui
- Move
- JSON-RPC
- GraphQL
- gRPC
- SDK
- Smart Contracts
- Decentralized Storage
- Cryptocurrency
website: https://mystenlabs.com
---
