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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Aleo Agentic Access
  operation_count: 13
  slug: aleo-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.explorer.provable.com/v1
  baseurl_source: declared
  description: Block and transaction queries
  name: Aleo Blocks API
  slug: aleo-blocks-api
- baseURL: https://api.explorer.provable.com/v1
  baseurl_source: declared
  description: Latest chain state
  name: Aleo Chain API
  slug: aleo-chain-api
- baseURL: https://api.explorer.provable.com/v1
  baseurl_source: declared
  description: Committee and consensus state
  name: Aleo Network API
  slug: aleo-network-api
- baseURL: https://api.explorer.provable.com/v1
  baseurl_source: declared
  description: Deployed program and mapping queries
  name: Aleo Programs API
  slug: aleo-programs-api
- baseURL: https://api.explorer.provable.com/v1
  baseurl_source: declared
  description: Transaction submission
  name: Aleo Transactions API
  slug: aleo-transactions-api
artifact_total: 20
collections:
- collection_type: open
  name: Aleo Node REST Blocks API
  slug: open-aleo-blocks-api
- collection_type: open
  name: Aleo Node REST Blocks Chain API
  slug: open-aleo-chain-api
- collection_type: open
  name: Aleo Node REST Blocks Network API
  slug: open-aleo-network-api
- collection_type: open
  name: Aleo Node REST Blocks Programs API
  slug: open-aleo-programs-api
- collection_type: open
  name: Aleo Node REST Blocks Transactions API
  slug: open-aleo-transactions-api
common:
- group: design
  href: https://artifacts.apis.io/aleo/rules/aleo-rules.yml
  title: ''
  type: Spectral
  url: rules/aleo-rules.yml
- group: design
  href: https://artifacts.apis.io/aleo/json-ld/aleo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aleo-context.jsonld
- group: design
  href: https://artifacts.apis.io/aleo/vocabulary/aleo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aleo-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/aleo/hosts/aleo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aleo-hosts.yml
- group: build
  href: https://artifacts.apis.io/aleo/integrations/aleo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aleo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aleo/vendors/aleo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aleo-vendors.yml
- group: other
  href: https://artifacts.apis.io/aleo/capabilities/aleo-capability-edges.yml
  title: Aleo Business Capability Map
  type: CapabilityMap
  url: capabilities/aleo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aleo.org
- group: commercial
  title: ''
  type: Pricing
  url: https://aleo.org/pricing
- group: auth
  href: https://artifacts.apis.io/aleo/security/aleo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aleo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aleo/agentic-access/aleo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aleo-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aleo.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aleo.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aleo.org/build/sdk/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aleo.org/build/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProvableHQ
- group: company
  title: ''
  type: Blog
  url: https://provable.com/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/aleo
- group: start
  href: https://artifacts.apis.io/aleo/sandbox/aleo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aleo-sandbox.yml
- group: other
  title: ''
  type: Playground
  url: https://play.leo-lang.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://provable.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aleo.org/
- group: other
  title: ''
  type: X
  url: https://x.com/provablehq
- group: build
  href: https://artifacts.apis.io/aleo/packages/aleo-packages.yml
  title: ''
  type: Packages
  url: packages/aleo-packages.yml
- group: build
  href: https://artifacts.apis.io/aleo/packages/aleo-packages.yml
  title: ''
  type: SDKs
  url: packages/aleo-packages.yml
- group: build
  href: https://artifacts.apis.io/aleo/cli/aleo-cli.yml
  title: ''
  type: CLI
  url: cli/aleo-cli.yml
- group: agent
  href: https://artifacts.apis.io/aleo/mcp/aleo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aleo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aleo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aleo/well-known/aleo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aleo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/aleo/llms/aleo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aleo-llms.txt
- group: other
  href: https://artifacts.apis.io/aleo/overlays/aleo-node-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aleo-node-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/aleo/conformance/aleo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aleo-conformance.yml
- group: design
  href: https://artifacts.apis.io/aleo/errors/aleo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aleo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aleo/lifecycle/aleo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aleo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aleo/conventions/aleo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aleo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/aleo/changelog/aleo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aleo-changelog.yml
- group: design
  href: https://artifacts.apis.io/aleo/data-model/aleo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aleo-data-model.yml
- group: other
  href: https://artifacts.apis.io/aleo/privacy/aleo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aleo-privacy-policy.yml
created: '2026-07-17'
description: Aleo is a privacy-first, zero-knowledge Layer-1 blockchain for building fully private applications. Developers write smart contracts in Leo — a purpose-built language for zero-knowledge applications — compile them with snarkVM, and run them on the decentralized snarkOS network, keeping inputs, outputs, and program state private using zk-SNARK proofs while still being publicly verifiable. The ecosystem, developed by Provable (ProvableHQ), includes the Leo language and CLI, the snarkVM zkVM and snarkOS operating system, JavaScript/TypeScript and Python SDKs, a WASM runtime for in-browser proving, the Aleo Explorer, and a public node REST API for reading on-chain state and broadcasting transactions across mainnet and testnet. Aleo is a portfolio company of a16z.
image: https://aleo.org/social.webp
json_schemas:
- name: Block
  property_count: 4
  slug: aleo-block
- name: Transaction
  property_count: 4
  slug: aleo-transaction
jsonld:
- class_count: 2
  name: Aleo Context
  property_count: 8
  slug: aleo-context
layout: provider
modified: '2026-09-16'
name: Aleo
nav: Providers
network: true
overview: 'Aleo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Blocks API, Chain API, Network API, and 2 more. Tagged areas include Company, Blockchain, Zero Knowledge, Cryptography, and Privacy.


  The Aleo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aleo''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, support, sandbox, and 31 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Aleo API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: aleo-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.1
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aleo/aleo-2026-07-25T195557.png
security:
- kind: authentication
  name: Aleo Authentication
  slug: aleo-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Aleo Domain Security
  slug: aleo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: broadcast-a-signed-aleo-transaction
  slug: aleo-broadcast-transaction
  url: https://artifacts.apis.io/aleo/skills/aleo-broadcast-transaction.md
- name: read-aleo-chain-state
  slug: aleo-read-chain-state
  url: https://artifacts.apis.io/aleo/skills/aleo-read-chain-state.md
- name: read-aleo-program-and-mapping-state
  slug: aleo-read-program-state
  url: https://artifacts.apis.io/aleo/skills/aleo-read-program-state.md
slug: aleo
tags:
- Company
- Blockchain
- Zero Knowledge
- Cryptography
- Privacy
- Web3
- Developer Tools
- Cryptocurrency
- Smart Contracts
website: https://aleo.org
---
