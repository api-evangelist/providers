---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Alpen''s public JSON-RPC interface exposed by the full node and bundler on the Alpen Testnet (chain ID 8150, Signet BTC). Supports standard Ethereum eth_* methods, twenty-five Strata-specific strata_* '
  name: Alpen Testnet JSON-RPC
  slug: alpen-testnet-json-rpc
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://alpenlabs.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alpenlabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alpenlabs.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alpenlabs.io/build-alpen-apps/rpc-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alpenlabs.io/welcome/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alpenlabs
- group: company
  title: ''
  type: Blog
  url: https://www.alpenlabs.io/blog
- group: operate
  title: ''
  type: Support
  url: https://github.com/alpenlabs/alpen/issues
- group: auth
  title: ''
  type: Security
  url: https://docs.alpenlabs.io/community/security
- group: agent
  href: https://artifacts.apis.io/alpen-labs/llms/alpen-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alpen-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/alpen-labs/well-known/alpen-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpen-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/alpen-labs/well-known/alpen-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alpen-labs-security.txt
- group: build
  href: https://artifacts.apis.io/alpen-labs/cli/alpen-labs-cli.yml
  title: ''
  type: CLI
  url: cli/alpen-labs-cli.yml
- group: start
  href: https://artifacts.apis.io/alpen-labs/sandbox/alpen-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alpen-labs-sandbox.yml
- group: design
  href: https://artifacts.apis.io/alpen-labs/conformance/alpen-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alpen-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/alpen-labs/security/alpen-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpen-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alpen-labs/security/alpen-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alpen-labs-vulnerability-disclosure.yml
created: '2026-07-17'
description: 'Alpen Labs is a Bitcoin infrastructure company building Alpen (formerly Strata), an EVM-compatible zero-knowledge validity rollup on Bitcoin that lets developers deploy standard Solidity smart contracts and applications settled to the Bitcoin base layer. The developer surface is a public JSON-RPC interface: an Ethereum-compatible full node exposing standard eth_* methods, twenty-five Strata-specific strata_* methods, and an ERC-4337 account-abstraction bundler (EIP-7769). Developers get a testnet (chain ID 8150, Signet BTC), a PoW faucet, a block/checkpoint explorer, and the first-party Rust alpen CLI for wallet, deposit, withdraw and bridge operations. Backed by Ribbit Capital.'
image: https://cdn.prod.website-files.com/67cfca80708eb505376820af/68401b6ec3fbeab26b54650f_OpenGAlpen.png
layout: provider
modified: '2026-09-16'
name: Alpen Labs
nav: Providers
network: true
overview: 'Alpen Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Bitcoin, Blockchain, and Rollup.


  Alpen Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, sandbox, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 24.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alpen-labs/alpen-labs-2026-07-25T195749.png
security:
- kind: domain-security
  name: Alpen Labs Domain Security
  slug: alpen-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alpen Labs Vulnerability Disclosure
  slug: alpen-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: alpen-labs
tags:
- Company
- Cryptocurrency
- Bitcoin
- Blockchain
- Rollup
- Zero Knowledge
- EVM
- JSON-RPC
- Web3
- Smart Contracts
website: https://alpenlabs.io
---
