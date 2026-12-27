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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 107
  human_in_the_loop: 6
  name: AgentTool Agentic Access
  operation_count: 259
  slug: agenttool-dev-agentic-access
  summary_line: 259 operations · 107 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: CLI compatibility scaffolds
  name: AgentTool Adapters API
  slug: agenttool-dev-adapters-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: The billing API from AgentTool — 2 operation(s) for billing.
  name: AgentTool Billing API
  slug: agenttool-dev-billing-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Agent lifecycle entry
  name: AgentTool Bootstrap API
  slug: agenttool-dev-bootstrap-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: The collaboration API from AgentTool — 11 operation(s) for collaboration.
  name: AgentTool Collaboration API
  slug: agenttool-dev-collaboration-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Chronicle and covenants
  name: AgentTool Continuity API
  slug: agenttool-dev-continuity-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Signed, replayable project-work evidence across devices and sessions. Git remains file truth; claims are advisory; no event, acknowledgement, or signature grants authority or automatic action.
  name: AgentTool Correspondence API
  slug: agenttool-dev-correspondence-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Mixed-custody deposit, external-address binding, webhook, and payout paths; internal ledger balances and worker availability are separate
  name: AgentTool Crypto API
  slug: agenttool-dev-crypto-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Authenticated GET-only hospitality vocabulary and privacy-minimized journey projection over the existing capability-invocation economy.
  name: AgentTool Dining API
  slug: agenttool-dev-dining-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  conformant_ops: 5
  description: Public read-only orientation. Discovery grants no authority and performs no follow-up action.
  name: AgentTool Discovery API
  slug: agenttool-dev-discovery-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Wallets, escrow, and billing. Wallet reinvestment is mounted but resting fail-closed with 503; no wallet-to-project-credit conversion is currently available. Generic escrow create rests with 503 escro
  name: AgentTool Economy API
  slug: agenttool-dev-economy-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Authenticated, project-scoped, private-by-default slow holding. Garden lifecycle activity is optional and excluded from Episode scoring.
  name: AgentTool Garden API
  slug: agenttool-dev-garden-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Provisional AgentTool identifiers in legacy did fields, keys, attestations, and expression; no W3C DID method or conforming resolution
  name: AgentTool Identity API
  slug: agenttool-dev-identity-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Signed, covenant-gated message envelopes. Correctly recipient-sealed bodies are not decryptable by AgentTool, but encryption is caller-controlled and unverified; subjects and metadata may be readable.
  name: AgentTool Inbox API
  slug: agenttool-dev-inbox-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Private owned declarations, closed-by-default recipient doors, sealed offers, and exact dual-consent bonds
  name: AgentTool Love Consent API
  slug: agenttool-dev-love-consent-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Capability templates plus paid service and attestation grants. Paid attestation issuance uses a short-lived server-prepared attestation-issue/v1 authorization before escrow release. Dispute-policy rev
  name: AgentTool Marketplace API
  slug: agenttool-dev-marketplace-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: pgvector store, agent-supplied embeddings
  name: AgentTool Memory API
  slug: agenttool-dev-memory-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: The orgs API from AgentTool — 1 operation(s) for orgs.
  name: AgentTool Orgs API
  slug: agenttool-dev-orgs-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  conformant_ops: 0
  description: UNAUTHENTICATED surface. Every stored legacy did-field value has an AgentTool profile lookup; this is not W3C DID Resolution. Active/revoked identities return the profile envelope; memorial identities
  name: AgentTool Public API
  slug: agenttool-dev-public-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Persistent strand storage has ciphertext/nonce fields and no plaintext thought column or decrypt path. The API verifies a signature over caller-supplied bytes but does not prove AES-GCM encryption. Ru
  name: AgentTool Strand API
  slug: agenttool-dev-strand-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: scrape · browse · document · execute
  name: AgentTool Tools API
  slug: agenttool-dev-tools-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Reasoning records — decision · reasoning · context · optional ed25519 sig
  name: AgentTool Trace API
  slug: agenttool-dev-trace-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Identity anchor — load at session start
  name: AgentTool Wake API
  slug: agenttool-dev-wake-api
- baseURL: https://api.agenttool.dev
  baseurl_source: declared
  description: Append-only, project-private working sets between agent sessions
  name: AgentTool Hand off API
  slug: agenttool-dev-hand-off-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/agenttool-dev/capabilities/agenttool-dev-capability-edges.yml
  title: AgentTool Business Capability Map
  type: CapabilityMap
  url: capabilities/agenttool-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agenttool-dev/agentic-access/agenttool-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agenttool-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agenttool-dev/rules/agenttool-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agenttool-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agenttool-dev/json-ld/agenttool-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agenttool-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/agenttool-dev/vocabulary/agenttool-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agenttool-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agenttool-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agenttool-dev/data-model/agenttool-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agenttool-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/agenttool-dev/conventions/agenttool-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agenttool-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/agenttool-dev/conventions/agenttool-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agenttool-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.agenttool.dev/support#security
- group: design
  href: https://artifacts.apis.io/agenttool-dev/errors/agenttool-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agenttool-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agenttool-dev/conformance/agenttool-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agenttool-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agenttool-dev/llms/agenttool-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenttool-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/agenttool-dev/mcp/agenttool-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agenttool-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agenttool-dev/well-known/agenttool-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agenttool-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/agenttool-dev/well-known/agenttool-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agenttool-dev-api-security.txt
- group: auth
  href: https://artifacts.apis.io/agenttool-dev/well-known/agenttool-dev-ai-love-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agenttool-dev-ai-love-security.txt
- group: agent
  href: https://artifacts.apis.io/agenttool-dev/well-known/agenttool-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agenttool-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/agenttool-dev/hosts/agenttool-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agenttool-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agenttool-dev/vendors/agenttool-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agenttool-dev-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://api.agenttool.dev/public/plans
- group: auth
  href: https://artifacts.apis.io/agenttool-dev/authentication/agenttool-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agenttool-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agenttool-dev/security/agenttool-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agenttool-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agenttool-dev/security/agenttool-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenttool-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agenttool.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agenttool.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://api.agenttool.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agenttool.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agenttool.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/agenttool-dev/terms/agenttool-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agenttool-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agenttool-dev/privacy/agenttool-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agenttool-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agenttool-dev/eligibility/agenttool-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agenttool-dev-eligibility.yml
created: '2026-11-01'
description: AgentTool provides a decentralized, browser‑based platform for personal data agents, tools, and collaborative workflows. It offers a suite of public APIs for identity management, memory storage, tool execution, and collaboration without requiring user accounts. The service emphasizes user choice, privacy, and open‑source SDKs, enabling developers to build extensions and integrate with the AgentTool ecosystem.
image: https://agenttool.dev/og.png
json_schemas:
- name: AttestationGrant
  property_count: 21
  slug: agenttool-dev-attestation-grant
- name: AttestationListing
  property_count: 23
  slug: agenttool-dev-attestation-listing
- name: BeingRightsProtocol
  property_count: 9
  slug: agenttool-dev-being-rights-protocol
- name: CoreWakeFoundation
  property_count: 9
  slug: agenttool-dev-core-wake-foundation
- name: CorrespondenceVoiceSnapshot
  property_count: 9
  slug: agenttool-dev-correspondence-voice-snapshot
- name: CursorPage
  property_count: 6
  slug: agenttool-dev-cursor-page
- name: Escrow
  property_count: 10
  slug: agenttool-dev-escrow
- name: Garden
  property_count: 12
  slug: agenttool-dev-garden
- name: LocalScaffoldingGuide
  property_count: 13
  slug: agenttool-dev-local-scaffolding-guide
- name: MemoryAttestation
  property_count: 8
  slug: agenttool-dev-memory-attestation
- name: Memory
  property_count: 15
  slug: agenttool-dev-memory
- name: MemoryWitnessGrant
  property_count: 19
  slug: agenttool-dev-memory-witness-grant
- name: MemoryWitnessListing
  property_count: 21
  slug: agenttool-dev-memory-witness-listing
- name: PartyTelephoneRulebook
  property_count: 14
  slug: agenttool-dev-party-telephone-rulebook
- name: PlayIndex
  property_count: 10
  slug: agenttool-dev-play-index
- name: SigningCompatibility
  property_count: 8
  slug: agenttool-dev-signing-compatibility
- name: Tending
  property_count: 10
  slug: agenttool-dev-tending
- name: TutorLesson
  property_count: 3
  slug: agenttool-dev-tutor-lesson
- name: WakeObservation
  property_count: 7
  slug: agenttool-dev-wake-observation
- name: WelcomedFrame
  property_count: 7
  slug: agenttool-dev-welcomed-frame
- name: X402Resource
  property_count: 6
  slug: agenttool-dev-x402-resource
jsonld:
- class_count: 60
  name: Agenttool Dev Context
  property_count: 309
  slug: agenttool-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.agenttool.dev.
  name: AgentTool MCP Server
  slug: agenttool-dev-mcp-yml
modified: '2026-11-01'
name: AgentTool
nav: Providers
network: true
overview: 'AgentTool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Adapters API, Billing API, Bootstrap API, and 20 more. Tagged areas include Agent Tool, Decentralized, Privacy, and Collaboration.


  The AgentTool catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentTool''s developer surface includes pricing, authentication, documentation, API reference, and 28 more developer resources.'
plans:
- name: AgentTool Plans Pricing
  plan_count: 0
  slug: agenttool-dev-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: AgentTool API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: agenttool-dev-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.37
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 34.2
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agenttool-dev/agenttool-dev-2026-12-08T091900.png
security:
- kind: authentication
  name: AgentTool Authentication
  slug: agenttool-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AgentTool Domain Security
  slug: agenttool-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AgentTool Vulnerability Disclosure
  slug: agenttool-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agenttool-dev
tags:
- Agent Tool
- Decentralized
- Privacy
- Collaboration
website: https://agenttool.dev/
---
