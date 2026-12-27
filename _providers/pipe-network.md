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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Content-addressed decentralized object storage on Solana. Create users, upload/download files, resolve deterministic public URLs, and manage prepaid USDC credits. Auth is SIWS (Sign In With Solana -> '
  name: Pipe Storage (Firestarter) API
  slug: pipe-storage-firestarter-api
artifact_total: 5
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PipeNetwork/lib-storage/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/PipeNetwork/lib-storage/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://pipe.network
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PipeNetwork
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/PipeNetwork/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/PipeNetwork/docs/blob/main/docs/cdn-api/api-documentation.md
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/PipeNetwork/lib-storage
- group: other
  title: ''
  type: X
  url: https://x.com/pipenetwork
- group: build
  href: https://artifacts.apis.io/pipe-network/packages/pipe-network-packages.yml
  title: ''
  type: Packages
  url: packages/pipe-network-packages.yml
- group: build
  href: https://artifacts.apis.io/pipe-network/packages/pipe-network-packages.yml
  title: ''
  type: SDKs
  url: packages/pipe-network-packages.yml
- group: build
  href: https://artifacts.apis.io/pipe-network/cli/pipe-network-cli.yml
  title: ''
  type: CLI
  url: cli/pipe-network-cli.yml
- group: auth
  href: https://artifacts.apis.io/pipe-network/authentication/pipe-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipe-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/pipe-network/conventions/pipe-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipe-network-conventions.yml
- group: operate
  href: https://artifacts.apis.io/pipe-network/changelog/pipe-network-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pipe-network-changelog.yml
- group: design
  href: https://artifacts.apis.io/pipe-network/lifecycle/pipe-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pipe-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pipe-network/components/pipe-network-components.yml
  title: ''
  type: Components
  url: components/pipe-network-components.yml
- group: design
  href: https://artifacts.apis.io/pipe-network/conformance/pipe-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipe-network-conformance.yml
- group: design
  href: https://artifacts.apis.io/pipe-network/data-model/pipe-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipe-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/pipe-network/errors/pipe-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipe-network-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/pipe-network/mcp/pipe-network-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pipe-network-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pipe-network/llms/pipe-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipe-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/pipe-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/pipe-network/security/pipe-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipe-network-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pipe-network/data-license/pipe-network-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pipe-network-data-license.yml
created: '2026-07-17'
description: Pipe Network is a decentralized storage and content-delivery network built on Solana, marketed as "Firestarter" storage. It offers content-addressed (Blake3) object storage with client-side AES-256-GCM and post-quantum (Kyber-1024 / Dilithium5) encryption, deterministic public URLs of the form /{account}/{hash}, prepaid-USDC billing funded via Solana Pay, and first-party TypeScript / Python / Rust SDKs plus a Rust CLI. The SDKs ship native agent- framework tool adapters (OpenAI, Anthropic, LangChain, LlamaIndex, Vercel AI SDK, Cloudflare AI Workflows, AutoGen, CrewAI) and x402 machine-to-machine payment support. Backed by Multicoin Capital.
image: https://github.com/PipeNetwork.png
layout: provider
modified: '2026-07-20'
name: Pipe Network
nav: Providers
network: true
overview: 'Pipe Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Storage, Decentralized Storage, and CDN.


  Pipe Network''s developer surface includes documentation, API reference, CLI, authentication, changelog, and 19 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: -1.86
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 18.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.13
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 0.0
  previous_composite: 16.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pipe-network/pipe-network-2026-09-02T151313.png
security:
- kind: authentication
  name: Pipe Network Authentication
  slug: pipe-network-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pipe Network Domain Security
  slug: pipe-network-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: pipe-network-fetch-object
  slug: pipe-network-fetch-object
  url: https://artifacts.apis.io/pipe-network/skills/pipe-network-fetch-object.md
- name: pipe-network-store-and-share
  slug: pipe-network-store-and-share
  url: https://artifacts.apis.io/pipe-network/skills/pipe-network-store-and-share.md
slug: pipe-network
tags:
- Company
- Web3
- Storage
- Decentralized Storage
- CDN
- Solana
- Encryption
- AI Agents
website: https://pipe.network
---
