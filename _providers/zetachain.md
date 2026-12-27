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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: deployed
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ZetaChain Agentic Access
  operation_count: 183
  slug: zetachain-agentic-access
  summary_line: 183 operations · 6 acting
api_count: 1
apis:
- description: Protobuf Query and Msg services of the zetacore node modules (authority, crosschain, emissions, fungible, ibccrosschain, lightclient, observer), published in the zeta-chain/node repository.
  name: ZetaChain zetacore gRPC Services
  slug: zetachain-zetacore-grpc
- description: Ethereum-compatible JSON-RPC interface to the ZetaChain EVM (e.g. eth_blockNumber), plus Tendermint HTTP, RPC and WebSocket endpoints, served publicly via BlockPI and Ankr and privately via listed RPC
  name: ZetaChain EVM JSON-RPC
  slug: zetachain-evm-json-rpc
- baseURL: https://zetachain-athens.blockpi.network/lcd/v1/public
  baseurl_source: declared
  description: The Query API from ZetaChain, for query.
  name: ZetaChain Query API
  slug: zetachain-query-api
- baseURL: https://zetachain-athens.blockpi.network/lcd/v1/public
  baseurl_source: declared
  description: The Service API from ZetaChain, for service.
  name: ZetaChain Service API
  slug: zetachain-service-api
artifact_total: 15
common:
- group: build
  href: https://artifacts.apis.io/zetachain/integrations/zetachain-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zetachain-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/zetachain/agentic-access/zetachain-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zetachain-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zetachain/rules/zetachain-rules.yml
  title: ''
  type: Spectral
  url: rules/zetachain-rules.yml
- group: design
  href: https://artifacts.apis.io/zetachain/vocabulary/zetachain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zetachain-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zetachain/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zetachain/data-model/zetachain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zetachain-data-model.yml
- group: build
  href: https://artifacts.apis.io/zetachain/cli/zetachain-cli.yml
  title: ''
  type: CLI
  url: cli/zetachain-cli.yml
- group: operate
  href: https://artifacts.apis.io/zetachain/changelog/zetachain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zetachain-changelog.yml
- group: design
  href: https://artifacts.apis.io/zetachain/conventions/zetachain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zetachain-conventions.yml
- group: start
  href: https://artifacts.apis.io/zetachain/sandbox/zetachain-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zetachain-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/zetachain/lifecycle/zetachain-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zetachain-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zetachain/lifecycle/zetachain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zetachain-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zetachain/errors/zetachain-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zetachain-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zetachain/conformance/zetachain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zetachain-conformance.yml
- group: other
  href: https://artifacts.apis.io/zetachain/overlays/zetachain-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zetachain-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zetachain/llms/zetachain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zetachain-llms.txt
- group: other
  href: https://artifacts.apis.io/zetachain/a2a/zetachain-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zetachain-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zetachain/well-known/zetachain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zetachain-well-known.yml
- group: other
  href: https://artifacts.apis.io/zetachain/hosts/zetachain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zetachain-hosts.yml
- group: other
  href: https://artifacts.apis.io/zetachain/vendors/zetachain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zetachain-vendors.yml
- group: build
  href: https://artifacts.apis.io/zetachain/packages/zetachain-packages.yml
  title: ''
  type: SDKs
  url: packages/zetachain-packages.yml
- group: build
  href: https://artifacts.apis.io/zetachain/packages/zetachain-packages.yml
  title: ''
  type: Packages
  url: packages/zetachain-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zetachain.com/
- group: auth
  href: https://artifacts.apis.io/zetachain/security/zetachain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zetachain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zetachain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zetachain.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.zetachain.com/docs/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zetachain.com/docs/start/overview
- group: operate
  title: ''
  type: Support
  url: https://www.zetachain.com/docs/support
- group: company
  title: ''
  type: Blog
  url: https://www.zetachain.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeta-chain
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zetachain.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zetachain.com/privacy
created: '2026-12-02'
description: 'ZetaChain is a blockchain project whose documentation covers its universal EVM chain, ZETA token, nodes and validators, a CLI for staking and governance, and public RPC/HTTP API endpoints for developers. The company now describes itself as bringing private AI to crypto: ZetaLabs puts leading AI models and live market data in one chat encrypted by the user, and the ZETA token is moving to Solana.'
image: https://www.zetachain.com/img/logos/og-banner.png
layout: provider
modified: '2026-12-02'
name: ZetaChain
nav: Providers
network: true
overview: 'ZetaChain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Query API, Service API, and 2 more. Tagged areas include Company, Blockchain, Cryptocurrency, Web3, and Artificial Intelligence.


  The ZetaChain catalog on APIs.io includes 1 Spectral governance ruleset.


  ZetaChain''s developer surface includes CLI, changelog, sandbox, documentation, API reference, getting-started guide, support, and 26 more developer resources.'
plans:
- name: ZetaChain Plans Pricing
  plan_count: 0
  slug: zetachain-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: ZetaChain Rate Limits
  slug: zetachain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: ZetaChain API Rules
  rule_count: 26
  severity_counts:
    error: 19
    hint: 0
    info: 4
    warn: 3
  slug: zetachain-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.01
  coverage:
    artifact_dirs: 30
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 45.2
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ZetaChain Authentication
  slug: zetachain-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ZetaChain Domain Security
  slug: zetachain-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: estimate-cross-chain-fees
  slug: zetachain-estimate-cross-chain-fees
  url: https://artifacts.apis.io/zetachain/skills/zetachain-estimate-cross-chain-fees.md
- name: inspect-account-and-staking
  slug: zetachain-inspect-account-and-staking
  url: https://artifacts.apis.io/zetachain/skills/zetachain-inspect-account-and-staking.md
- name: query-chain-state
  slug: zetachain-query-chain-state
  url: https://artifacts.apis.io/zetachain/skills/zetachain-query-chain-state.md
- name: submit-transaction
  slug: zetachain-submit-transaction
  url: https://artifacts.apis.io/zetachain/skills/zetachain-submit-transaction.md
- name: track-cross-chain-transaction
  slug: zetachain-track-cross-chain-transaction
  url: https://artifacts.apis.io/zetachain/skills/zetachain-track-cross-chain-transaction.md
slug: zetachain
tags:
- Company
- Blockchain
- Cryptocurrency
- Web3
- Artificial Intelligence
- Privacy
- Solana
- RPC
website: https://www.zetachain.com/
---
