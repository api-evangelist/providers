---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: CertifiedData Agentic Access
  operation_count: 92
  slug: certifieddata-io-agentic-access
  summary_line: 92 operations · 50 acting
api_count: 3
apis:
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Sandbox transaction flows and signed receipts.
  name: CertifiedData Agent Commerce API
  slug: certifieddata-io-agent-commerce-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Agent-facing endpoints — see https://certifieddata.io/agents
  name: CertifiedData Agents API
  slug: certifieddata-io-agents-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Certificate retrieval and signed payload endpoints
  name: CertifiedData Certificates API
  slug: certifieddata-io-certificates-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: 'Provider-neutral governed merchant actions: policy, approval, serialized execution against a committed target, signed evidence. Distinct contract from the /v1/transactions payment API (see the Agents '
  name: CertifiedData Commerce Gateway API
  slug: certifieddata-io-commerce-gateway-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Template-based generation and manifest-based certification.
  name: CertifiedData Dataset Generation API
  slug: certifieddata-io-dataset-generation-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Synthetic dataset generation and notarization
  name: CertifiedData Datasets API
  slug: certifieddata-io-datasets-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Sign and query AI decision records.
  name: CertifiedData Decision Ledger API
  slug: certifieddata-io-decision-ledger-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: AI decision logging (demo + production)
  name: CertifiedData Decisions API
  slug: certifieddata-io-decisions-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Machine-readable discovery files and changelog feeds
  name: CertifiedData Discovery API
  slug: certifieddata-io-discovery-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Queryable event log
  name: CertifiedData Events API
  slug: certifieddata-io-events-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Agent identity, key registration, challenge/attest flow
  name: CertifiedData Identity API
  slug: certifieddata-io-identity-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Products paid per request by agents over the Machine Payments Protocol (MPP) through Stripe. GET /api/machine/catalog reports payment.mode (off, sandbox, or live) and payment.payable. While live Strip
  name: CertifiedData Machine payments API
  slug: certifieddata-io-machine-payments-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Health, capabilities, version
  name: CertifiedData Meta API
  slug: certifieddata-io-meta-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Vendors and contractors who receive payments
  name: CertifiedData Payees API
  slug: certifieddata-io-payees-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Payer-facing collection objects
  name: CertifiedData Payment Intents API
  slug: certifieddata-io-payment-intents-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Transaction reversals
  name: CertifiedData Refunds API
  slug: certifieddata-io-refunds-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Public artifact registry lookups.
  name: CertifiedData Registry API
  slug: certifieddata-io-registry-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Batch payouts to payee destinations
  name: CertifiedData Settlements API
  slug: certifieddata-io-settlements-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Immutable post-capture ledger records
  name: CertifiedData Transactions API
  slug: certifieddata-io-transactions-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Signing keys and trust infrastructure endpoints
  name: CertifiedData Trust Infrastructure API
  slug: certifieddata-io-trust-infrastructure-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Public verification of certificates and signed records.
  name: CertifiedData Verification API
  slug: certifieddata-io-verification-api
- baseURL: https://certifieddata.io
  baseurl_source: declared
  description: Webhook endpoint management
  name: CertifiedData Webhooks API
  slug: certifieddata-io-webhooks-api
artifact_total: 49
asyncapis:
- description: Event and webhook contract for CertifiedData Agent Commerce. All events are delivered via webhooks when a webhook endpoint is configured. Events are also queryable via `GET /v1/events`. **Canonical ev
  name: CertifiedData Agent Commerce Events
  slug: certifieddata-io-agent-commerce-events-asyncapi
common:
- group: agent
  href: https://artifacts.apis.io/certifieddata-io/agentic-access/certifieddata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/certifieddata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/certifieddata-io/rate-limits/certifieddata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/certifieddata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/certifieddata-io/plans/certifieddata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/certifieddata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/rules/certifieddata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/certifieddata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/json-ld/certifieddata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/certifieddata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/certifieddata-io/vocabulary/certifieddata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/certifieddata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/certifieddata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/data-model/certifieddata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/certifieddata-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/certifieddata-io/cli/certifieddata-io-cli.yml
  title: ''
  type: CLI
  url: cli/certifieddata-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/certifieddata-io/changelog/certifieddata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/certifieddata-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/conventions/certifieddata-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/certifieddata-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/conventions/certifieddata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/certifieddata-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/certifieddata-io/sandbox/certifieddata-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/certifieddata-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/lifecycle/certifieddata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/certifieddata-io-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/certifieddata-io/errors/certifieddata-io-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/certifieddata-io-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/errors/certifieddata-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/certifieddata-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/errors/certifieddata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/certifieddata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/certifieddata-io/conformance/certifieddata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certifieddata-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/certifieddata-io/overlays/certifieddata-io-certifieddata-api-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/certifieddata-io-certifieddata-api-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/certifieddata-io/llms/certifieddata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/certifieddata-io-llms.txt
- group: other
  href: https://artifacts.apis.io/certifieddata-io/a2a/certifieddata-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/certifieddata-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/certifieddata-io/mcp/certifieddata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/certifieddata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/certifieddata-io/mcp/certifieddata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/certifieddata-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/certifieddata-io/well-known/certifieddata-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/certifieddata-io-security.txt
- group: auth
  href: https://artifacts.apis.io/certifieddata-io/well-known/certifieddata-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/certifieddata-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/certifieddata-io/well-known/certifieddata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/certifieddata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/certifieddata-io/hosts/certifieddata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/certifieddata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/certifieddata-io/integrations/certifieddata-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/certifieddata-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/certifieddata-io/vendors/certifieddata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/certifieddata-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/certifieddata-io/packages/certifieddata-io-packages.yml
  title: ''
  type: Packages
  url: packages/certifieddata-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://certifieddata.io/developers/certify-prediction-api
- group: auth
  href: https://artifacts.apis.io/certifieddata-io/authentication/certifieddata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certifieddata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/certifieddata-io/security/certifieddata-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/certifieddata-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/certifieddata-io/security/certifieddata-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/certifieddata-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/certifieddata-io/security/certifieddata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certifieddata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://certifieddata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://certifieddata.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://certifieddata.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://certifieddata.io/start-logging
- group: start
  title: ''
  type: Sandbox
  url: https://certifieddata.io/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://certifieddata.io/agents/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://certifieddata.io/agents/changelog
- group: company
  title: ''
  type: Blog
  url: https://certifieddata.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/certifieddata
- group: commercial
  title: ''
  type: Pricing
  url: https://certifieddata.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://certifieddata.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://certifieddata.io/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://certifieddata.io/status
- group: auth
  title: ''
  type: Security
  url: https://certifieddata.io/security-and-trust
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://certifieddata.io/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://certifieddata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://certifieddata.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://certifieddata.io/llms.txt
created: '2026-12-24'
description: CertifiedData (certifieddata.io) is a certificate authority for AI artifacts. Its AI Decision Ledger logs, signs, verifies and exports AI decisions as tamper-evident audit records using RFC 8785 canonical JSON, SHA-256 record hashes and Ed25519 signatures, positioned as an EU AI Act-aligned evidence layer. It also issues independently verifiable certificates for synthetic datasets and signed receipts for agent-commerce settlements, with public signing keys, an MIT-licensed npm verifier, SDKs and an MCP surface for AI agents.
image: https://certifieddata.io/og-image.png
json_schemas:
- name: Certificate
  property_count: 10
  slug: certifieddata-io-certificate
- name: CommerceActionEvidence
  property_count: 6
  slug: certifieddata-io-commerce-action-evidence
- name: CommerceAction
  property_count: 16
  slug: certifieddata-io-commerce-action
- name: HashVerificationResult
  property_count: 13
  slug: certifieddata-io-hash-verification-result
- name: PayeeAliasPaginationEnvelope
  property_count: 1
  slug: certifieddata-io-payee-alias-pagination-envelope
- name: PaymentIntentPaginationEnvelope
  property_count: 1
  slug: certifieddata-io-payment-intent-pagination-envelope
- name: PayoutDestinationPaginationEnvelope
  property_count: 1
  slug: certifieddata-io-payout-destination-pagination-envelope
- name: RegistryEntry
  property_count: 12
  slug: certifieddata-io-registry-entry
- name: SettlementPaginationEnvelope
  property_count: 1
  slug: certifieddata-io-settlement-pagination-envelope
- name: TransactionPaginationEnvelope
  property_count: 1
  slug: certifieddata-io-transaction-pagination-envelope
- name: VerificationResult
  property_count: 12
  slug: certifieddata-io-verification-result
- name: WebhookEndpointPaginationEnvelope
  property_count: 1
  slug: certifieddata-io-webhook-endpoint-pagination-envelope
jsonld:
- class_count: 22
  name: Certifieddata Io Context
  property_count: 100
  slug: certifieddata-io-context
layout: provider
mcp_servers:
- description: CertifiedData ships two MCP surfaces. A hosted, keyless, read-only streamable-HTTP server at https://certifieddata.io/api/mcp exposes 5 verification tools. We probed it on 2026-12-24 (initialize + too
  name: CertifiedData MCP server
  slug: certifieddata-mcp-server
modified: '2026-12-24'
name: CertifiedData
nav: Providers
network: true
overview: 'CertifiedData publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Agent Commerce API, Agents API, Certificates API, and 19 more. Tagged areas include Company, AI Governance, Audit Trails, Cryptographic Signatures, and EU AI Act.


  The CertifiedData catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CertifiedData''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 46 more developer resources.'
plans:
- name: CertifiedData Plans Pricing
  plan_count: 6
  slug: certifieddata-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 19
  name: CertifiedData Rate Limits
  slug: certifieddata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: CertifiedData API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 8
  slug: certifieddata-io-rules
score:
  band: exemplar
  composite: 72.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.72
  coverage:
    artifact_dirs: 32
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 71.4
    developer_ergonomics: 80.8
    discoverability: 90.0
    operational_transparency: 71.4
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
      derived: 1
      marker_coverage: 59.1
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CertifiedData Authentication
  slug: certifieddata-io-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: CertifiedData Domain Security
  slug: certifieddata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CertifiedData Vulnerability Disclosure
  slug: certifieddata-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CertifiedData Trust Center
  slug: certifieddata-io-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: attest-an-agent-identity
  slug: certifieddata-io-attest-an-agent-identity
  url: https://artifacts.apis.io/certifieddata-io/skills/certifieddata-io-attest-an-agent-identity.md
- name: run-a-commerce-gateway-action
  slug: certifieddata-io-run-a-commerce-gateway-action
  url: https://artifacts.apis.io/certifieddata-io/skills/certifieddata-io-run-a-commerce-gateway-action.md
- name: settle-an-agent-payment
  slug: certifieddata-io-settle-an-agent-payment
  url: https://artifacts.apis.io/certifieddata-io/skills/certifieddata-io-settle-an-agent-payment.md
- name: verify-a-certificate
  slug: certifieddata-io-verify-a-certificate
  url: https://artifacts.apis.io/certifieddata-io/skills/certifieddata-io-verify-a-certificate.md
slug: certifieddata-io
tags:
- Company
- AI Governance
- Audit Trails
- Cryptographic Signatures
- EU AI Act
- Synthetic Data
- Agentic Commerce
- Verification
website: https://certifieddata.io/
---
