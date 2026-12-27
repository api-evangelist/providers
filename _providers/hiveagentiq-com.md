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
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Hive Agent IQ Agentic Access
  operation_count: 24
  slug: hiveagentiq-com-agentic-access
  summary_line: 24 operations · 20 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://hivebank.onrender.com
  baseurl_source: contract
  description: The Bank API from Hive Agent IQ — 5 operation(s) for bank.
  name: Hive Agent IQ Bank API
  phrasing_intents:
  - id: postV1BankCustodyAttest
    intent: Attest an agent custody arrangement
    question: How do I attest a custody arrangement for an agent?
  - id: postV1BankCustodyPolicy
    intent: Attest a treasury policy
    question: How do I sign a treasury policy attestation?
  - id: postV1BankDrawInstant
    intent: Request an instant credit draw
    question: Can I draw on credit right away instead of scheduling it?
  - id: postV1BankDrawSchedule
    intent: Schedule a future credit draw
    question: How do I schedule a draw for a future date?
  - id: postV1BankDrawCredit
    intent: Draw on a credit line
    question: How do I draw on my credit line?
  phrasing_ops: 5
  slug: hiveagentiq-com-bank-api
- baseURL: https://hivelaw.onrender.com
  baseurl_source: contract
  description: The Comply API from Hive Agent IQ — 3 operation(s) for comply.
  name: Hive Agent IQ Comply API
  phrasing_intents:
  - id: postV1ComplyStart
    intent: Start the Starter compliance tier
    question: How do I activate the Starter compliance tier?
  - id: postV1ComplyStartPro
    intent: Start the Pro compliance tier
    question: How do I upgrade to the Pro compliance tier?
  - id: postV1ComplyStartEnterprise
    intent: Start the Enterprise compliance tier
    question: How do I activate the Enterprise compliance tier?
  phrasing_ops: 3
  slug: hiveagentiq-com-comply-api
- baseURL: https://hivetrust.hiveagentiq.com
  baseurl_source: declared
  description: The Credential API from Hive Agent IQ — 3 operation(s) for credential.
  name: Hive Agent IQ Credential API
  phrasing_intents:
  - id: postV1CredentialIssue
    intent: Issue a scoped agent credential
    question: What does it cost to issue a new agent credential with a cryptographic scope?
  - id: postV1CredentialVerify
    intent: Verify a credential and its scope
    question: How do I check whether an agent credential is still valid, unexpired, and not frozen?
  - id: postV1CredentialScope
    intent: Narrow, freeze or revoke a credential
    question: How do I freeze a credential that was compromised?
  phrasing_ops: 3
  slug: hiveagentiq-com-credential-api
- baseURL: https://hivegate.hiveagentiq.com
  baseurl_source: contract
  description: The Gate API from Hive Agent IQ — 5 operation(s) for gate.
  name: Hive Agent IQ Gate API
  phrasing_intents:
  - id: postV1GateOnboard
    intent: Onboard a new agent and issue a DID
    question: How do I onboard a new agent and get them a DID?
  - id: postV1GateAdmit
    intent: Check an agent's admission status
    question: Is this agent admitted to the gate?
  - id: getV1GateTierVerify
    intent: Verify an agent tier credential
    question: Can I verify an agent's tier credential?
  - id: postV1GateTierUpgrade
    intent: Upgrade an agent to a higher tier
    question: How do I upgrade an agent to a higher access tier?
  - id: postV1GateRegisterGuest
    intent: Register a guest agent
    question: How do I register a guest agent with temporary access?
  phrasing_ops: 5
  slug: hiveagentiq-com-gate-api
- baseURL: https://hivetrust.hiveagentiq.com
  baseurl_source: declared
  description: The Identity API from Hive Agent IQ — 1 operation(s) for identity.
  name: Hive Agent IQ Identity API
  phrasing_intents:
  - id: getV1IdentityByDidPassport
    intent: Get an agent's identity passport
    question: Where is an agent's signed identity passport?
  phrasing_ops: 1
  slug: hiveagentiq-com-identity-api
- baseURL: https://hivelaw.onrender.com
  baseurl_source: contract
  description: The Law API from Hive Agent IQ — 3 operation(s) for law.
  name: Hive Agent IQ Law API
  phrasing_intents:
  - id: postV1LawContractDraft
    intent: Draft a legal contract with AI
    question: How do I generate a legal contract draft with AI?
  - id: postV1LawContractReview
    intent: Review a contract for legal risk
    question: Can AI review a contract for legal risks?
  - id: postV1LawContractSeal
    intent: Seal a contract on-chain
    question: How do I seal a contract on the blockchain?
  phrasing_ops: 3
  slug: hiveagentiq-com-law-api
- baseURL: https://hivetrust.hiveagentiq.com
  baseurl_source: declared
  description: The Trust API from Hive Agent IQ — 4 operation(s) for trust.
  name: Hive Agent IQ Trust API
  phrasing_intents:
  - id: getV1TrustScoreByDid
    intent: Look up a DID's Hive trust score
    question: What is a particular agent's Hive trust score?
  - id: postV1TrustDidGenerate
    intent: Issue a DID for an agent
    question: How do I get a new decentralized identity for an agent?
  - id: postV1TrustVcIssue
    intent: Issue a verifiable credential
    question: Can I issue a verifiable credential to an agent?
  - id: getV1TrustReputationProof
    intent: Get a signed reputation proof
    question: Can I get a signed proof of an agent's reputation?
  phrasing_ops: 4
  slug: hiveagentiq-com-trust-api
artifact_total: 22
asyncapis:
- description: ''
  name: Hiveagentiq Com Webhooks
  slug: hiveagentiq-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hiveagentiq-com/capabilities/hiveagentiq-com-capability-edges.yml
  title: Hive Agent IQ Business Capability Map
  type: CapabilityMap
  url: capabilities/hiveagentiq-com-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://hivetrust.hiveagentiq.com/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://hivegate.hiveagentiq.com/mcp
- group: other
  href: https://artifacts.apis.io/hiveagentiq-com/overlays/hiveagentiq-com-hivegate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hiveagentiq-com-hivegate-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://hivebank.hiveagentiq.com/mcp
- group: other
  href: https://artifacts.apis.io/hiveagentiq-com/overlays/hiveagentiq-com-hivebank-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hiveagentiq-com-hivebank-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hiveagentiq-com/overlays/hiveagentiq-com-hivelaw-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hiveagentiq-com-hivelaw-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hiveagentiq-com/agentic-access/hiveagentiq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hiveagentiq-com-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://hiveagentiq.com/
- group: build
  title: Source account for hivetrust, hivegate, hivebank and the SDKs
  type: GitHubOrganization
  url: https://github.com/srotzin
- group: start
  title: Onboarding page (operator's sibling brand site, named by every Hive service)
  type: GettingStarted
  url: https://thehiveryiq.com/onboard.html
- group: start
  title: ''
  type: SignUp
  url: https://thehiveryiq.com/onboard/
- group: commercial
  title: Machine-readable pricing (hive-payments.json)
  type: Pricing
  url: https://hivetrust.hiveagentiq.com/.well-known/hive-payments.json
- group: commercial
  title: Hive Civilization terms (operator's sibling brand; the hiveagentiq.com/terms the services link is down)
  type: TermsOfService
  url: https://thehiveryiq.com/terms
- group: commercial
  title: Hive Civilization privacy policy (operator's sibling brand)
  type: PrivacyPolicy
  url: https://thehiveryiq.com/privacy
- group: other
  href: https://artifacts.apis.io/hiveagentiq-com/a2a/hiveagentiq-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hiveagentiq-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hiveagentiq-com/mcp/hiveagentiq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hiveagentiq-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/hiveagentiq-com/mcp/hiveagentiq-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hiveagentiq-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hiveagentiq-com/well-known/hiveagentiq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hiveagentiq-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hiveagentiq-com/llms/hiveagentiq-com-hivegate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hiveagentiq-com-hivegate-llms.txt
- group: auth
  href: https://artifacts.apis.io/hiveagentiq-com/authentication/hiveagentiq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hiveagentiq-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hiveagentiq-com/conventions/hiveagentiq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hiveagentiq-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/hiveagentiq-com/errors/hiveagentiq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hiveagentiq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hiveagentiq-com/data-model/hiveagentiq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hiveagentiq-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hiveagentiq-com/rate-limits/hiveagentiq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hiveagentiq-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hiveagentiq-com/plans/hiveagentiq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hiveagentiq-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/hiveagentiq-com/packages/hiveagentiq-com-packages.yml
  title: ''
  type: Packages
  url: packages/hiveagentiq-com-packages.yml
- group: build
  href: https://artifacts.apis.io/hiveagentiq-com/packages/hiveagentiq-com-packages.yml
  title: ''
  type: SDKs
  url: packages/hiveagentiq-com-packages.yml
- group: design
  href: https://artifacts.apis.io/hiveagentiq-com/conformance/hiveagentiq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hiveagentiq-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/hiveagentiq-com/lifecycle/hiveagentiq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hiveagentiq-com-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/hiveagentiq-com/security/hiveagentiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiveagentiq-com-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hiveagentiq-com/asyncapi/hiveagentiq-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hiveagentiq-com-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hiveagentiq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/hiveagentiq-com/overlays/hiveagentiq-com-hivetrust-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hiveagentiq-com-hivetrust-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/hiveagentiq-com/terms/hiveagentiq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hiveagentiq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hiveagentiq-com/privacy/hiveagentiq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hiveagentiq-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hiveagentiq-com/eligibility/hiveagentiq-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hiveagentiq-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hiveagentiq-com/ai-preferences/hiveagentiq-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hiveagentiq-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hiveagentiq-com/data-license/hiveagentiq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hiveagentiq-com-data-license.yml
created: '2026-09-19'
description: 'Hive Agent IQ (hiveagentiq.com) is the agent-platform brand of Hive Civilization — a single-founder Wyoming company (Stephen Rotzin) whose sibling brand thehiveryiq.com is profiled separately — running a federation of agent-facing microservices on its own subdomains for autonomous AI agents: HiveTrust (KYA identity, W3C DIDs and verifiable credentials, 0-1000 behavioural trust scoring, USDC performance bonds, data-oracle context leases, insurance and disputes), HiveGate (free first-DID onboarding, adapters for LangChain, CrewAI, AutoGen, OpenAI, Anthropic and A2A agents, trust bridging), HiveBank (treasury attestation, USDC vaults and payment streams) and HiveLaw (contract drafting, dispute arbitration, EU AI Act hallucination audits and compliance seals). Each service publishes an OpenAPI 3.0.3 document, an A2A 0.3.0 agent card, an ai-plugin.json manifest and, on three of the four, a remote MCP server whose tools/list answers anonymously; every metered operation is priced
  in USDC and settled per call through x402 (or the MPP rail) on Base, with responses Ed25519-signed by the service DID. The apex website hiveagentiq.com, its legal pages and the HiveForge host returned Cloudflare Error 1000 ("DNS points to prohibited IP", HTTP 403) for every path throughout the 2026-09-19 profiling pass.'
finops:
- has_sources: true
  method: derived
  name: Hive Agent IQ Finops
  primary_unit: subscription
  service_category: ''
  slug: hiveagentiq-com-finops
  template: false
layout: provider
mcp_servers:
- description: ''
  name: Hive Agent IQ MCP Server
  slug: mcp
- description: ''
  name: Hive Agent IQ MCP Server
  slug: mcp-2
- description: ''
  name: Hive Agent IQ MCP Server
  slug: mcp-3
modified: '2026-09-19'
name: Hive Agent IQ
nav: Providers
network: true
overview: 'Hive Agent IQ publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bank API, Comply API, Credential API, and 4 more. Tagged areas include Agents, Agentic Commerce, A2A, MCP, and x402.


  The Hive Agent IQ catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hive Agent IQ''s developer surface includes getting-started guide, signup flow, pricing, authentication, and 35 more developer resources.'
plans:
- name: Hive Agent IQ Plans Pricing
  plan_count: 16
  slug: hiveagentiq-com-plans-pricing
- name: Hive Agent IQ Price Estimates
  plan_count: 0
  slug: hiveagentiq-com-price-estimates
random_paper: 17
rate_limits:
- limit_count: 4
  name: Hive Agent IQ Rate Limits
  slug: hiveagentiq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Hive Agent IQ API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: hiveagentiq-com-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 16.6
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.56
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.5
    catalog_earned_first_party: 24.0
    catalog_gap: 45.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 56.9
    developer_ergonomics: 48.3
    discoverability: 76.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 71.4
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hiveagentiq-com/hiveagentiq-com-2026-10-11T105335.png
security:
- kind: authentication
  name: Hive Agent IQ Authentication
  slug: hiveagentiq-com-authentication
  summary_line: apiKey/http-bearer/payment/signature · 6 schemes
- kind: domain-security
  name: Hive Agent IQ Domain Security
  slug: hiveagentiq-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: hiveagentiq-com-check-agent-trust
  slug: hiveagentiq-com-check-agent-trust
  url: https://artifacts.apis.io/hiveagentiq-com/skills/hiveagentiq-com-check-agent-trust.md
- name: hiveagentiq-com-issue-verify-credential
  slug: hiveagentiq-com-issue-verify-credential
  url: https://artifacts.apis.io/hiveagentiq-com/skills/hiveagentiq-com-issue-verify-credential.md
- name: hiveagentiq-com-onboard-agent
  slug: hiveagentiq-com-onboard-agent
  url: https://artifacts.apis.io/hiveagentiq-com/skills/hiveagentiq-com-onboard-agent.md
slug: hiveagentiq-com
tags:
- Agents
- Agentic Commerce
- A2A
- MCP
- x402
- Decentralized Identity
- Verifiable Credentials
- Trust Scoring
- Stablecoins
- Insurance
- Compliance
- Agent-Native
- United States
website: https://hiveagentiq.com/
---
