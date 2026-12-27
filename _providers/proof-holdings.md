---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 149
  human_in_the_loop: 7
  name: Proof Holdings Agentic Access
  operation_count: 308
  slug: proof-holdings-agentic-access
  summary_line: 308 operations · 149 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Agent-driven account bootstrap. Public endpoint that creates a User on first identity or transparently pivots to login for existing ones.
  name: Proof Holdings Accounts API
  slug: proof-holdings-accounts-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: API key management (2FA protected)
  name: Proof Holdings API Keys API
  slug: proof-holdings-api-keys-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Verified asset management
  name: Proof Holdings Assets API
  slug: proof-holdings-assets-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Passwordless authentication for dashboard
  name: Proof Holdings Auth API
  slug: proof-holdings-auth-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Channel authorization management for confirmations
  name: Proof Holdings Authorizations API
  slug: proof-holdings-authorizations-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Subscription and payment management
  name: Proof Holdings Billing API
  slug: proof-holdings-billing-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Circle people-primitive — named groups of trusted contacts, their members, and member channels
  name: Proof Holdings Circles API
  slug: proof-holdings-circles-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: HITL confirmation requests and approvals
  name: Proof Holdings Confirmations API
  slug: proof-holdings-confirmations-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Proof of Delegation — a proven domain authorizes an artifact (package or endpoint) with an independently revocable signed token
  name: Proof Holdings Delegations API
  slug: proof-holdings-delegations-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Stored DNS provider credentials
  name: Proof Holdings DNS Credentials API
  slug: proof-holdings-dns-credentials-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Domain verification and DNS management
  name: Proof Holdings Domains API
  slug: proof-holdings-domains-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Email address management
  name: Proof Holdings Emails API
  slug: proof-holdings-emails-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: HITL configuration management
  name: Proof Holdings HITL API
  slug: proof-holdings-hitl-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Watch newly-published npm, PyPI, Packagist, Go module and MCP-registry artifacts for names confusable with your brand. Not a billed proof — no quota is charged.
  name: Proof Holdings Lookalike Watch API
  slug: proof-holdings-lookalike-watch-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: OAuth provider callbacks
  name: Proof Holdings OAuth API
  slug: proof-holdings-oauth-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Phone number management
  name: Proof Holdings Phones API
  slug: proof-holdings-phones-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Public profile management
  name: Proof Holdings Profiles API
  slug: proof-holdings-profiles-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Validate and revoke proof tokens
  name: Proof Holdings Proofs API
  slug: proof-holdings-proofs-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Public endpoints (no authentication)
  name: Proof Holdings Public API
  slug: proof-holdings-public-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Phone-first verification sessions
  name: Proof Holdings Sessions API
  slug: proof-holdings-sessions-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: User settings and account management
  name: Proof Holdings Settings API
  slug: proof-holdings-settings-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Message template customization
  name: Proof Holdings Templates API
  slug: proof-holdings-templates-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Dashboard verification request management
  name: Proof Holdings User Requests API
  slug: proof-holdings-user-requests-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Multi-asset verification flows
  name: Proof Holdings Verification Requests API
  slug: proof-holdings-verification-requests-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Create and manage verification challenges
  name: Proof Holdings Verifications API
  slug: proof-holdings-verifications-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Public verification flow for end users
  name: Proof Holdings Verify API
  slug: proof-holdings-verify-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Webhook delivery management
  name: Proof Holdings Webhook Deliveries API
  slug: proof-holdings-webhook-deliveries-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: 'Where outbound webhooks are delivered: endpoints owned by the account, each serving all sub-accounts or the ones it names'
  name: Proof Holdings Webhook Endpoints API
  slug: proof-holdings-webhook-endpoints-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Inbound webhook endpoints for messaging providers and billing
  name: Proof Holdings Webhooks API
  slug: proof-holdings-webhooks-api
- baseURL: https://api.proof.holdings
  baseurl_source: declared
  description: Two-factor authentication for sensitive operations
  name: Proof Holdings 2 FA API
  slug: proof-holdings-2-fa-api
artifact_total: 44
asyncapis:
- description: ''
  name: Proof Holdings Webhooks
  slug: proof-holdings-webhooks
common:
- group: other
  href: https://artifacts.apis.io/proof-holdings/capabilities/proof-holdings-capability-edges.yml
  title: Proof Holdings Business Capability Map
  type: CapabilityMap
  url: capabilities/proof-holdings-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/proof-holdings/agentic-access/proof-holdings-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proof-holdings-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/proof-holdings/plans/proof-holdings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proof-holdings-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proof-holdings/rules/proof-holdings-rules.yml
  title: ''
  type: Spectral
  url: rules/proof-holdings-rules.yml
- group: design
  href: https://artifacts.apis.io/proof-holdings/json-ld/proof-holdings-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proof-holdings-context.jsonld
- group: design
  href: https://artifacts.apis.io/proof-holdings/vocabulary/proof-holdings-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proof-holdings-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/proof-holdings/asyncapi/proof-holdings-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/proof-holdings-webhooks.yml
- group: design
  href: https://artifacts.apis.io/proof-holdings/data-model/proof-holdings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proof-holdings-data-model.yml
- group: auth
  href: https://artifacts.apis.io/proof-holdings/security/proof-holdings-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/proof-holdings-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/proof-holdings/errors/proof-holdings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proof-holdings-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proof-holdings/conformance/proof-holdings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proof-holdings-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proof-holdings/llms/proof-holdings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proof-holdings-llms.txt
- group: other
  href: https://artifacts.apis.io/proof-holdings/a2a/proof-holdings-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/proof-holdings-a2a.yml
- group: auth
  href: https://artifacts.apis.io/proof-holdings/well-known/proof-holdings-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proof-holdings-security.txt
- group: auth
  href: https://artifacts.apis.io/proof-holdings/well-known/proof-holdings-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proof-holdings-api-security.txt
- group: agent
  href: https://artifacts.apis.io/proof-holdings/well-known/proof-holdings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proof-holdings-well-known.yml
- group: other
  href: https://artifacts.apis.io/proof-holdings/hosts/proof-holdings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proof-holdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/proof-holdings/vendors/proof-holdings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proof-holdings-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.proof.holdings
- group: commercial
  title: ''
  type: Pricing
  url: https://proof.holdings/docs/pricing
- group: start
  title: ''
  type: Login
  url: https://proof.holdings/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProofHoldings
- group: auth
  href: https://artifacts.apis.io/proof-holdings/authentication/proof-holdings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proof-holdings-authentication.yml
- group: auth
  href: https://artifacts.apis.io/proof-holdings/security/proof-holdings-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proof-holdings-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proof-holdings/security/proof-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proof-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proof.holdings/
- group: docs
  title: ''
  type: Documentation
  url: https://proof.holdings/docs
- group: docs
  title: ''
  type: APIReference
  url: https://proof.holdings/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://proof.holdings/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proof.holdings/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proof.holdings/terms
created: '2026-11-21'
description: Proof Holdings, operated by LT Telecom, provides API-based identity verification for phone numbers, email addresses, and domains. It enables businesses to obtain signed human approval before actions, delegate authority, and manage domain‑based authorization. Founded in 2015, the service targets telecom operators, AI agents, and developers needing trustworthy proof of control.
image: https://proof.holdings/api/og
json_schemas:
- name: AddApiVerifiedDomainResponse
  property_count: 44
  slug: proof-holdings-add-api-verified-domain-response
- name: Domain
  property_count: 45
  slug: proof-holdings-domain
- name: MeAssetSearchResponse
  property_count: 2
  slug: proof-holdings-me-asset-search-response
- name: TemplateDefaultsResponse
  property_count: 1
  slug: proof-holdings-template-defaults-response
- name: ValidateProofResponse
  property_count: 10
  slug: proof-holdings-validate-proof-response
- name: VerificationRequest
  property_count: 19
  slug: proof-holdings-verification-request
jsonld:
- class_count: 120
  name: Proof Holdings Context
  property_count: 221
  slug: proof-holdings-context
layout: provider
modified: '2026-11-21'
name: Proof Holdings
nav: Providers
network: true
overview: 'Proof Holdings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Accounts API, API Keys API, Assets API, and 27 more. Tagged areas include Identity, Verification, Telecommunications, and Artificial Intelligence.


  The Proof Holdings catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Proof Holdings'' developer surface includes pricing, authentication, documentation, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: Proof Holdings Plans Pricing
  plan_count: 5
  slug: proof-holdings-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Proof Holdings API Rules
  rule_count: 69
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 20
  slug: proof-holdings-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.4
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Proof Holdings Authentication
  slug: proof-holdings-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Proof Holdings Domain Security
  slug: proof-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Proof Holdings Vulnerability Disclosure
  slug: proof-holdings-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: proof-holdings
tags:
- Identity
- Verification
- Telecommunications
- Artificial Intelligence
website: https://proof.holdings/
---
