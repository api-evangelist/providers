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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: documented
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'Entitlement-gated hosted Model Context Protocol server (atomadic-mcp 0.6.9) at mcp.atomadic.tech: 68 tools across agents, compliance, DeFi, escrow, identity, inference, ratchet, reputation, RNG, SLA, '
  name: Atomadic MCP Server
  slug: atomadic-mcp-server
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 1
  description: Agent registration, topology, planning, intent classification, and reputation
  name: Atomadic Tech Agents API
  slug: atomadic-tech-agents-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Audit event logging, trail retrieval, and export
  name: Atomadic Tech Audit API
  slug: atomadic-tech-audit-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Regulatory compliance: EU AI Act, fairness, explainability, lineage, oversight, incidents, transparency'
  name: Atomadic Tech Compliance API
  slug: atomadic-tech-compliance-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Credit balance, usage history, and detailed usage breakdown
  name: Atomadic Tech Credits API
  slug: atomadic-tech-credits-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Decentralized finance: LP optimization, risk scoring, oracle guard, liquidation shield, bridge proof, contract audit, yield oracle'
  name: Atomadic Tech De Fi API
  slug: atomadic-tech-defi-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: UCAN delegation chain validation, revocation, and depth queries
  name: Atomadic Tech Delegation API
  slug: atomadic-tech-delegation-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: DriftGuard model drift detection and certification
  name: Atomadic Tech Drift API
  slug: atomadic-tech-drift-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Agent-to-agent escrow: create, release, dispute, status'
  name: Atomadic Tech Escrow API
  slug: atomadic-tech-escrow-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 2
  description: 'Model marketplace: leaderboard, quarantine, verification, delta submission, badges'
  name: Atomadic Tech Forge API
  slug: atomadic-tech-forge-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 10
  description: Endpoints that require no authentication or payment
  name: Atomadic Tech Free API
  slug: atomadic-tech-free-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 1
  description: Agent identity registration, lookup, revocation, and challenges
  name: Atomadic Tech Identity API
  slug: atomadic-tech-identity-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: LLM inference with built-in hallucination guard
  name: Atomadic Tech Inference API
  slug: atomadic-tech-inference-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Cryptographic key generation, rotation, and revocation
  name: Atomadic Tech Keys API
  slug: atomadic-tech-keys-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Federated LoRA training coordination and adapter registry
  name: Atomadic Tech Lo RA API
  slug: atomadic-tech-lora-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 2
  description: Entropy oracle and hallucination detection
  name: Atomadic Tech Oracle API
  slug: atomadic-tech-oracle-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Stripe payment sessions, price listing, and payment verification
  name: Atomadic Tech Payments API
  slug: atomadic-tech-payments-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Protocol discovery endpoints: MCP and A2A agent card'
  name: Atomadic Tech Protocol API
  slug: atomadic-tech-protocol-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: The Rag API from Atomadic Tech — 1 operation(s) for rag.
  name: Atomadic Tech Rag API
  slug: atomadic-tech-rag-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Reputation ledger: record interactions, score queries, history'
  name: Atomadic Tech Reputation API
  slug: atomadic-tech-reputation-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: RatchetGate session security, identity verification, threat scoring, and compliance
  name: Atomadic Tech Security API
  slug: atomadic-tech-security-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'AAAA Shield: post-quantum key exchange, session management, key rotation'
  name: Atomadic Tech Shield API
  slug: atomadic-tech-shield-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'SLA management: register, report violations, status checks'
  name: Atomadic Tech SLA API
  slug: atomadic-tech-sla-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Swarm messaging: relay, broadcast, join, leave, topology, peers'
  name: Atomadic Tech Swarm API
  slug: atomadic-tech-swarm-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Text processing utilities: summarization, sentiment, NER, translation, and more'
  name: Atomadic Tech Text API
  slug: atomadic-tech-text-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Bounded trust scoring and trust history (TCM-100-BoundedMonotonicity)
  name: Atomadic Tech Trust API
  slug: atomadic-tech-trust-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: UCAN token creation, verification, revocation, and delegation
  name: Atomadic Tech UCAN API
  slug: atomadic-tech-ucan-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Premium verifiable random bytes and batch/stream RNG
  name: Atomadic Tech Veri Rand API
  slug: atomadic-tech-verirand-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Verifiable random function for gaming draws and verification
  name: Atomadic Tech VRF API
  slug: atomadic-tech-vrf-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/atomadic-tech/capabilities/atomadic-tech-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/atomadic-tech-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://atomadic.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atomadic.tech/docs.html
- group: docs
  title: ''
  type: Documentation
  url: https://atomadic.tech/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://atomadic.tech/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://atomadic.tech/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://atomadic.tech/pricing
- group: start
  title: ''
  type: SignUp
  url: https://atomadic.tech/pay
- group: operate
  title: ''
  type: StatusPage
  url: https://atomadic.tech/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://atomadic.tech/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atomadic.tech/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomadic.tech/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomadictech
- group: agent
  href: https://artifacts.apis.io/atomadic-tech/llms/atomadic-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atomadic-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/atomadic-tech/well-known/atomadic-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atomadic-tech-well-known.yml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/well-known/atomadic-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atomadic-tech-security.txt
- group: other
  href: https://artifacts.apis.io/atomadic-tech/a2a/atomadic-tech-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/atomadic-tech-a2a.yml
- group: agent
  href: https://artifacts.apis.io/atomadic-tech/mcp/atomadic-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atomadic-tech-mcp.yml
- group: build
  href: https://artifacts.apis.io/atomadic-tech/packages/atomadic-tech-packages.yml
  title: ''
  type: Packages
  url: packages/atomadic-tech-packages.yml
- group: build
  href: https://artifacts.apis.io/atomadic-tech/packages/atomadic-tech-packages.yml
  title: ''
  type: SDKs
  url: packages/atomadic-tech-packages.yml
- group: build
  href: https://artifacts.apis.io/atomadic-tech/cli/atomadic-tech-cli.yml
  title: ''
  type: CLI
  url: cli/atomadic-tech-cli.yml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/authentication/atomadic-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atomadic-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/conventions/atomadic-tech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atomadic-tech-conventions.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/conformance/atomadic-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atomadic-tech-conformance.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/lifecycle/atomadic-tech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atomadic-tech-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/atomadic-tech/changelog/atomadic-tech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atomadic-tech-changelog.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/errors/atomadic-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atomadic-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/data-model/atomadic-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atomadic-tech-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/atomadic-tech/plans/atomadic-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atomadic-tech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atomadic-tech/rate-limits/atomadic-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atomadic-tech-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/atomadic-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/atomadic-tech/overlays/atomadic-tech-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atomadic-tech-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/security/atomadic-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomadic-tech-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/security/atomadic-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atomadic-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/security/atomadic-tech-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/atomadic-tech-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/atomadic-tech/terms/atomadic-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atomadic-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atomadic-tech/privacy/atomadic-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomadic-tech-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/atomadic-tech/data-license/atomadic-tech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atomadic-tech-data-license.yml
created: '2026-09-19'
description: 'Atomadic Tech operates AAAA-Nexus, an "agent control plane" for autonomous AI agents: a 149-operation REST API on atomadic.tech covering security and threat scoring, trust and reputation oracles, agent-to-agent escrow, SLA enforcement, EU AI Act compliance checks, agent discovery, verified randomness, RatchetGate session security and LLM inference, priced per call in USDC through the x402 protocol on Base L2 or by prepaid API-key credit packs. The company also ships an A2A agent card, four hosted MCP servers (mcp.atomadic.tech, atomadic.tech/mcp, nexus. and fuse.) sold as entitlement-keyed monthly suites, an llms.txt, and Python and TypeScript SDKs.'
finops:
- has_sources: true
  method: derived
  name: Atomadic Tech Finops
  primary_unit: subscription
  service_category: ''
  slug: atomadic-tech-finops
  template: false
image: https://atomadic.tech/logo.png
layout: provider
mcp_servers:
- description: Atomadic ships FOUR hosted MCP surfaces and one stdio package, all under its own domain. The primary is mcp.atomadic.tech ("atomadic-mcp" 0.6.9, entitlement-gated by a Bearer ato_ key, tools/list open
  name: Atomadic Tech MCP Server
  slug: atomadic-tech-mcp-yml
modified: '2026-09-19'
name: Atomadic Tech
nav: Providers
network: true
overview: 'Atomadic Tech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Agents API, Audit API, Compliance API, and 26 more. Tagged areas include Company, AI Agents, Agent Infrastructure, MCP, and A2A.


  The Atomadic Tech catalog on APIs.io includes 1 Spectral governance ruleset.


  Atomadic Tech''s developer surface includes documentation, getting-started guide, API reference, pricing, signup flow, changelog, CLI, and 31 more developer resources.'
plans:
- name: Atomadic Tech Plans Pricing
  plan_count: 6
  slug: atomadic-tech-plans-pricing
- name: Atomadic Tech Price Estimates
  plan_count: 0
  slug: atomadic-tech-price-estimates
random_paper: 25
rate_limits:
- limit_count: 0
  name: Atomadic Tech Rate Limits
  slug: atomadic-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Atomadic Tech API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: atomadic-tech-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.28
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 66.3
    developer_ergonomics: 66.1
    discoverability: 85.0
    operational_transparency: 47.6
  previous_composite: 64.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atomadic-tech/atomadic-tech-2026-10-11T100725.png
security:
- kind: authentication
  name: Atomadic Tech Authentication
  slug: atomadic-tech-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Atomadic Tech Domain Security
  slug: atomadic-tech-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Atomadic Tech Vulnerability Disclosure
  slug: atomadic-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Check EU AI Act compliance and certify drift
  slug: atomadic-tech-check-eu-ai-act-compliance
- name: Pay for a call with x402
  slug: atomadic-tech-pay-per-call-with-x402
- name: Run an agent-to-agent escrow
  slug: atomadic-tech-run-an-agent-escrow
- name: Secure a session with RatchetGate
  slug: atomadic-tech-secure-a-session-with-ratchetgate
slug: atomadic-tech
tags:
- Company
- AI Agents
- Agent Infrastructure
- MCP
- A2A
- x402
- Payments
- Compliance
- Security
- Trust
- Identity
- Escrow
- Inference
- Cryptography
website: https://atomadic.tech/
---
