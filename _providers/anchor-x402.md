---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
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
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Anchor API from anchor-x402 — 1 operation(s) for anchor.
  name: anchor-x402 Anchor API
  phrasing_intents:
  - id: anchor_v1_anchor_post
    intent: Anchor a hash on both chains
    question: How do I create a dual-chain proof anchoring a hash?
  phrasing_ops: 1
  slug: anchor-x402-anchor-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Attest API from anchor-x402 — 2 operation(s) for attest.
  name: anchor-x402 Attest API
  phrasing_intents:
  - id: attest_v1_attest_post
    intent: Anchor an AI decision to a receipt
    question: How do I get a signed receipt for an AI agent's decision?
  - id: attest_verify_v1_attest_verify_post
    intent: Verify an anchored decision attestation
    question: How do I prove an AI decision was anchored on-chain?
  phrasing_ops: 2
  slug: anchor-x402-attest-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Aura API from anchor-x402 — 1 operation(s) for aura.
  name: anchor-x402 Aura API
  phrasing_intents:
  - id: aura_v1_aura_post
    intent: Read a wallet's aura color, tier and score
    question: What aura color and tier does a wallet have?
  phrasing_ops: 1
  slug: anchor-x402-aura-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Decode API from anchor-x402 — 2 operation(s) for decode.
  name: anchor-x402 Decode API
  phrasing_intents:
  - id: decode_tx_v1_decode_tx_post
    intent: Parse a Base or Solana transaction
    question: Can I get a plain-English summary of a Base transaction?
  - id: decode_calldata_v1_decode_calldata_post
    intent: Decode EVM calldata into a function call
    question: How do I turn raw EVM calldata into a named function call?
  phrasing_ops: 2
  slug: anchor-x402-decode-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Grade API from anchor-x402 — 1 operation(s) for grade.
  name: anchor-x402 Grade API
  phrasing_intents:
  - id: grade_v1_grade_post
    intent: Give a letter grade and notes to text
    question: Can I get a letter grade and margin notes for a student's essay?
  phrasing_ops: 1
  slug: anchor-x402-grade-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Health API from anchor-x402 — 1 operation(s) for health.
  name: anchor-x402 Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check service health and version
    question: Is the x402 service up and what version is it running?
  phrasing_ops: 1
  slug: anchor-x402-health-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Intel API from anchor-x402 — 1 operation(s) for intel.
  name: anchor-x402 Intel API
  phrasing_intents:
  - id: intel_wallet_post_v1_intel_wallet_post
    intent: Check a wallet's sanctions, balance and activity
    question: Is this wallet address sanctioned?
  phrasing_ops: 1
  slug: anchor-x402-intel-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Investigate API from anchor-x402 — 2 operation(s) for investigate.
  name: anchor-x402 Investigate API
  phrasing_intents:
  - id: investigate_dispatch_v1_investigate_post
    intent: Start a wallet due-diligence investigation
    question: How do I get a private agent to screen a wallet for risks?
  - id: investigate_status_v1_investigate_status__job_id__get
    intent: Check an investigation's status and report
    question: Has my wallet investigation finished?
  phrasing_ops: 2
  slug: anchor-x402-investigate-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Ledger API from anchor-x402 — 3 operation(s) for ledger.
  name: anchor-x402 Ledger API
  phrasing_intents:
  - id: ledger_summary_v1_ledger_summary_post
    intent: Reconstruct a wallet's x402 spend
    question: Can I get categorized x402 spend for a wallet computed at request time?
  - id: ledger_summary_get_v1_ledger_summary_get
    intent: Summarize a wallet's ledger totals
    question: How much has a wallet spent on x402 services over a period?
  - id: ledger_report_dispatch_v1_ledger_report_post
    intent: Build a wallet spend ledger report
    question: How do I get a full accounting report of x402 spend for one wallet on Base?
  - id: ledger_report_dispatch_get_v1_ledger_report_get
    intent: Start an async ledger accounting report
    question: How do I generate a full accounting report for a wallet ledger?
  - id: ledger_report_status_v1_ledger_report__job_id__get
    intent: Check a ledger report job
    question: Has my ledger report finished building?
  phrasing_ops: 5
  slug: anchor-x402-ledger-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Oracle API from anchor-x402 — 1 operation(s) for oracle.
  name: anchor-x402 Oracle API
  phrasing_intents:
  - id: oracle_v1_oracle_post
    intent: Get a signed verdict on a yes/no question
    question: Can I get a signed oracle verdict on a yes/no question?
  phrasing_ops: 1
  slug: anchor-x402-oracle-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Parse API from anchor-x402 — 1 operation(s) for parse.
  name: anchor-x402 Parse API
  phrasing_intents:
  - id: parse_datetime_v1_parse_datetime_post
    intent: Parse a natural-language date
    question: How do I turn a messy date string into a normalized datetime?
  phrasing_ops: 1
  slug: anchor-x402-parse-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Price API from anchor-x402 — 1 operation(s) for price.
  name: anchor-x402 Price API
  phrasing_intents:
  - id: token_price_post_v1_price_token_post
    intent: Get a token's price in US dollars
    question: What is the current price of a token in US dollars?
  phrasing_ops: 1
  slug: anchor-x402-price-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Resolve API from anchor-x402 — 1 operation(s) for resolve.
  name: anchor-x402 Resolve API
  phrasing_intents:
  - id: resolve_name_post_v1_resolve_name_post
    intent: Resolve an ENS or Solana name to a wallet address
    question: How do I turn a human-readable ENS name like vitalik.eth into a wallet address?
  phrasing_ops: 1
  slug: anchor-x402-resolve-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Roast API from anchor-x402 — 1 operation(s) for roast.
  name: anchor-x402 Roast API
  phrasing_intents:
  - id: roast_v1_roast_post
    intent: Roast a wallet's trading history
    question: Can I get a funny roast of a crypto wallet's trades?
  phrasing_ops: 1
  slug: anchor-x402-roast-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Roll API from anchor-x402 — 1 operation(s) for roll.
  name: anchor-x402 Roll API
  phrasing_intents:
  - id: roll_v1_roll_post
    intent: Roll verifiable dice
    question: Can I roll a random number between 1 and 100 with a signed result?
  phrasing_ops: 1
  slug: anchor-x402-roll-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Screen API from anchor-x402 — 1 operation(s) for screen.
  name: anchor-x402 Screen API
  phrasing_intents:
  - id: screen_post_v1_screen_post
    intent: Screen a wallet address for sanctions and risk
    question: Is this wallet address on any sanctions lists?
  phrasing_ops: 1
  slug: anchor-x402-screen-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Tldr API from anchor-x402 — 1 operation(s) for tldr.
  name: anchor-x402 Tldr API
  phrasing_intents:
  - id: tldr_v1_tldr_post
    intent: Summarize long text into a short TL;DR
    question: How do I turn a long article into a one-sentence summary?
  phrasing_ops: 1
  slug: anchor-x402-tldr-api
- baseURL: https://api.anchor-x402.com
  baseurl_source: declared
  description: The Feedback API from anchor-x402 — 1 operation(s) for feedback.
  name: anchor-x402 Feedback API
  phrasing_intents:
  - id: feedback_help_v1_feedback_get
    intent: Get help reporting a problem with a route
    question: How do I report a bug in an anchor-x402 route?
  - id: feedback_v1_feedback_post
    intent: Report a problem with an anchor-x402 route
    question: How do I report a route that returned an error or wrong result?
  phrasing_ops: 2
  slug: anchor-x402-feedback-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/anchor-x402/capabilities/anchor-x402-capability-edges.yml
  title: anchor-x402 Business Capability Map
  type: CapabilityMap
  url: capabilities/anchor-x402-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/anchor-x402/overlays/anchor-x402-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anchor-x402-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://anchor-x402.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anchor-x402.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.anchor-x402.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.anchor-x402.com/redoc
- group: start
  title: ''
  type: GettingStarted
  url: https://anchor-x402.com/guides/pay-x402-api-node/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hypeprinter007-stack
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/hypeprinter007-stack/anchor-x402
- group: commercial
  title: ''
  type: Pricing
  url: https://anchor-x402.com/.well-known/x402.json
- group: operate
  title: ''
  type: StatusPage
  url: https://anchor-x402.betteruptime.com
- group: auth
  href: https://artifacts.apis.io/anchor-x402/security/anchor-x402-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/anchor-x402-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anchor-x402/security/anchor-x402-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anchor-x402-trust-center.yml
- group: start
  href: https://artifacts.apis.io/anchor-x402/sandbox/anchor-x402-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/anchor-x402-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/anchor-x402/llms/anchor-x402-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anchor-x402-llms.txt
- group: other
  href: https://artifacts.apis.io/anchor-x402/a2a/anchor-x402-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/anchor-x402-a2a.yml
- group: agent
  href: https://artifacts.apis.io/anchor-x402/mcp/anchor-x402-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anchor-x402-mcp.yml
- group: build
  href: https://artifacts.apis.io/anchor-x402/mcp/anchor-x402-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anchor-x402-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anchor-x402/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/anchor-x402/well-known/anchor-x402-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anchor-x402-well-known.yml
- group: build
  href: https://artifacts.apis.io/anchor-x402/packages/anchor-x402-packages.yml
  title: ''
  type: Packages
  url: packages/anchor-x402-packages.yml
- group: build
  href: https://artifacts.apis.io/anchor-x402/packages/anchor-x402-packages.yml
  title: ''
  type: SDKs
  url: packages/anchor-x402-packages.yml
- group: auth
  href: https://artifacts.apis.io/anchor-x402/authentication/anchor-x402-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anchor-x402-authentication.yml
- group: design
  href: https://artifacts.apis.io/anchor-x402/conventions/anchor-x402-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anchor-x402-conventions.yml
- group: design
  href: https://artifacts.apis.io/anchor-x402/errors/anchor-x402-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anchor-x402-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anchor-x402/lifecycle/anchor-x402-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anchor-x402-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anchor-x402/conformance/anchor-x402-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anchor-x402-conformance.yml
- group: auth
  href: https://artifacts.apis.io/anchor-x402/security/anchor-x402-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchor-x402-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anchor-x402/security/anchor-x402-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anchor-x402-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/anchor-x402/data-model/anchor-x402-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anchor-x402-data-model.yml
- group: build
  href: https://artifacts.apis.io/anchor-x402/examples/anchor-x402-examples.yml
  title: ''
  type: Examples
  url: examples/anchor-x402-examples.yml
- group: commercial
  href: https://artifacts.apis.io/anchor-x402/plans/anchor-x402-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anchor-x402-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anchor-x402/rate-limits/anchor-x402-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anchor-x402-rate-limits.yml
created: '2026-09-11'
description: anchor-x402 operates a pay-per-call API surface for AI agents, billed with the x402 HTTP payment protocol instead of API keys or accounts. Eighteen stateless services run on AWS Lambda and FastAPI behind https://api.anchor-x402.com, each returning an x402 v2 402 PaymentRequired challenge that a caller settles per request in USDC on Base or Solana (select routes also settle JPYC on Polygon) via EIP-3009 transferWithAuthorization. The catalog spans on-chain anchoring and attestation, wallet sanctions and risk screening, Web3 data decoding, ENS/SNS name resolution, token pricing, x402 spend accounting, verifiable signed randomness, and LLM-backed content analysis, priced from $0.001 to $1.77 per call. The same 18 services are exposed over MCP (a hosted Streamable HTTP endpoint at https://api.anchor-x402.com/mcp whose tools/list is free and anonymous, plus an npm stdio package) and over a signed A2A JSON-RPC door at /v1/a2a, with a conformant A2A 0.3.0 agent card and a hosted Claude
  chatbot at chat.anchor-x402.com for non-developers. Source is MIT licensed and the operator publishes a trust portal that states plainly it holds no SOC 2, ISO 27001, PCI or HIPAA certification.
finops:
- has_sources: true
  method: derived
  name: anchor-x402 Finops
  primary_unit: call
  service_category: ''
  slug: anchor-x402-finops
  template: false
image: https://anchor-x402.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.anchor-x402.com over streamable HTTP; 18 tools listed.
  name: anchor-x402 MCP Server
  slug: anchor-x402
modified: '2026-09-11'
name: anchor-x402
nav: Providers
network: true
overview: 'anchor-x402 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Anchor API, Attest API, Aura API, and 15 more. Tagged areas include Company, x402, Agents, Payments, and Blockchain.


  The anchor-x402 catalog on APIs.io includes 1 Spectral governance ruleset.


  anchor-x402''s developer surface includes documentation, API reference, getting-started guide, pricing, sandbox, authentication, code examples, and 26 more developer resources.'
plans:
- name: anchor-x402 Plans Pricing
  plan_count: 18
  slug: anchor-x402-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: anchor-x402 Rate Limits
  slug: anchor-x402-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: anchor-x402 API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: anchor-x402-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 19.5
      score: 24.7
      weight: 0.15
    - against: base
      contribution: -1.55
      facet: open_source
      score: 35.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.01
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 53.5
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 35.0
  previous_composite: 49.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 94.4
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anchor-x402/anchor-x402-2026-10-11T094006.png
security:
- kind: authentication
  name: anchor-x402 Authentication
  slug: anchor-x402-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: anchor-x402 Domain Security
  slug: anchor-x402-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: anchor-x402 Vulnerability Disclosure
  slug: anchor-x402-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: anchor-x402 Trust Center
  slug: anchor-x402-trust-center
  summary_line: trust center published
skill_count: 9
skills:
- name: calldata-decode
  slug: anchor-x402-calldata-decode
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-calldata-decode.md
- name: datetime-parse
  slug: anchor-x402-datetime-parse
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-datetime-parse.md
- name: decision-attest
  slug: anchor-x402-decision-attest
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-decision-attest.md
- name: dual-chain
  slug: anchor-x402-dual-chain
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-dual-chain.md
- name: intel-wallet
  slug: anchor-x402-intel-wallet
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-intel-wallet.md
- name: name-resolve
  slug: anchor-x402-name-resolve
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-name-resolve.md
- name: token-price
  slug: anchor-x402-token-price
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-token-price.md
- name: tx-decode
  slug: anchor-x402-tx-decode
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-tx-decode.md
- name: wallet-screen
  slug: anchor-x402-wallet-screen
  url: https://artifacts.apis.io/anchor-x402/skills/anchor-x402-wallet-screen.md
slug: anchor-x402
tags:
- Company
- x402
- Agents
- Payments
- Blockchain
- MCP
- Web3
- Pay-per-call
- Agentic Payments
- Stablecoins
- Compliance
- Attestation
- A2A
website: https://anchor-x402.com
---
