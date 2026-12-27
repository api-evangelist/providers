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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A local stdio MCP server, started with agent-signer mcp, that serves an AI agent its own wallet tools on a hardware-held key: account status, the owner''s mandate, calls and x402 payments within the ow'
  name: Agent keys MCP server
  slug: agent-keys-mcp-server
artifact_total: 10
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://postcryptum.io/trust
- group: build
  href: https://artifacts.apis.io/postcryptum-io/integrations/postcryptum-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/postcryptum-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/postcryptum-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/postcryptum-io/cli/postcryptum-io-cli.yml
  title: ''
  type: CLI
  url: cli/postcryptum-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/postcryptum-io/changelog/postcryptum-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postcryptum-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/postcryptum-io/conventions/postcryptum-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postcryptum-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/postcryptum-io/conventions/postcryptum-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postcryptum-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/postcryptum-io/sandbox/postcryptum-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/postcryptum-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/postcryptum-io/lifecycle/postcryptum-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postcryptum-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postcryptum-io/conformance/postcryptum-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postcryptum-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postcryptum-io/llms/postcryptum-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postcryptum-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/postcryptum-io/mcp/postcryptum-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postcryptum-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/postcryptum-io/well-known/postcryptum-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postcryptum-io-security.txt
- group: agent
  href: https://artifacts.apis.io/postcryptum-io/well-known/postcryptum-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postcryptum-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/postcryptum-io/hosts/postcryptum-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postcryptum-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/postcryptum-io/vendors/postcryptum-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postcryptum-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/postcryptum-io/packages/postcryptum-io-packages.yml
  title: ''
  type: SDKs
  url: packages/postcryptum-io-packages.yml
- group: build
  href: https://artifacts.apis.io/postcryptum-io/packages/postcryptum-io-packages.yml
  title: ''
  type: Packages
  url: packages/postcryptum-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/postcryptum-io/security/postcryptum-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postcryptum-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postcryptum-io/security/postcryptum-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postcryptum-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postcryptum.io/
- group: company
  title: ''
  type: Blog
  url: https://postcryptum.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://postcryptum.io/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postcryptum-research
- group: docs
  title: ''
  type: Documentation
  url: https://postcryptum.io/facts
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://postcryptum.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postcryptum.io/legal
- group: company
  title: ''
  type: About
  url: https://postcryptum.io/about
created: '2026-12-25'
description: 'PostCryptum Research builds signing control for digital assets and AI agents: the owner of a key decides what it may sign, and that decision is enforced where someone who breaks into the server cannot reach it. Its Agent keys product is a hardware-locked wallet for AI agents (an ERC-4337 smart account whose key stays in a TPM, Secure Enclave, TROPIC01 or YubiKey, with on-chain spending limits), shipped as the agent-signer CLI and a local stdio MCP server listed in the MCP Registry. It also builds a TEE signer for Bitcoin payouts with BTCPay Server, TRUST settlement logic and Confidant confidential payments on the XRP Ledger. Everything runs on test networks today.'
image: https://postcryptum.io/card.png?v=4
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 5 tools listed.
  name: PostCryptum Research MCP Server
  slug: io-github-postcryptum-research-agent-keys
modified: '2026-12-25'
name: PostCryptum Research
nav: Providers
network: true
overview: 'PostCryptum Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, MCP, Wallets, Key Management, and Blockchain.


  PostCryptum Research''s developer surface includes CLI, changelog, sandbox, engineering blog, documentation, and 23 more developer resources.'
plans:
- name: PostCryptum Research Plans Pricing
  plan_count: 0
  slug: postcryptum-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: PostCryptum Research Rate Limits
  slug: postcryptum-io-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 19.5
      score: 26.1
      weight: 0.15
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PostCryptum Research Domain Security
  slug: postcryptum-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PostCryptum Research Vulnerability Disclosure
  slug: postcryptum-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: agent-keys-incident
  slug: postcryptum-io-agent-keys-incident
  url: https://artifacts.apis.io/postcryptum-io/skills/postcryptum-io-agent-keys-incident.md
- name: postcryptum-io-agent-wallet
  slug: postcryptum-io-agent-wallet
  url: https://artifacts.apis.io/postcryptum-io/skills/postcryptum-io-agent-wallet.md
- name: postcryptum-io-mandate-review
  slug: postcryptum-io-mandate-review
  url: https://artifacts.apis.io/postcryptum-io/skills/postcryptum-io-mandate-review.md
- name: pay-x402
  slug: postcryptum-io-pay-x402
  url: https://artifacts.apis.io/postcryptum-io/skills/postcryptum-io-pay-x402.md
slug: postcryptum-io
tags:
- AI Agents
- MCP
- Wallets
- Key Management
- Blockchain
- Cryptography
- x402
- Security
website: https://postcryptum.io/
---
