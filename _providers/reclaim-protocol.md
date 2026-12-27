---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 2
  name: Reclaim Protocol Agentic Access
  operation_count: 132
  slug: reclaim-protocol-agentic-access
  summary_line: 132 operations · 76 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: Authenticated, quota-accounted remote browser sessions used by local provider-authoring agents. Live-view URLs are shareable; CDP URLs are confidential connection credentials.
  name: Reclaim Protocol Agents API
  slug: reclaim-protocol-agents-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: Plans, subscriptions, usage, credits, and invoices.
  name: Reclaim Protocol Billing API
  slug: reclaim-protocol-billing-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: Register webhook subscriptions to receive verification results, inspect delivery attempts, and retry failed ones.
  name: Reclaim Protocol Callbacks API
  slug: reclaim-protocol-callbacks-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: Public volunteer attempts and authenticated maintainer review for contribution-enabled providers. Public attempts never expose browser credentials or raw account values.
  name: Reclaim Protocol Contributions API
  slug: reclaim-protocol-contributions-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: Resolve a website to the providers and data points already available for it.
  name: Reclaim Protocol Discovery API
  slug: reclaim-protocol-discovery-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: Operations that are also exposed as tools by `reclaim-mcp-server` (the `@reclaimprotocol/agent` package), for use from an AI agent.
  name: Reclaim Protocol MCP API
  slug: reclaim-protocol-mcp-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: This API reference, the specification document, the result-signing JWKS, and the mobile app-association files.
  name: Reclaim Protocol Meta API
  slug: reclaim-protocol-meta-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: Organizations, members, API tokens, and the result-encryption key pair.
  name: Reclaim Protocol Organizations API
  slug: reclaim-protocol-organizations-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: The provider catalogue and version lifecycle — authoring a recipe, submitting it for review, and publishing it.
  name: Reclaim Protocol Providers API
  slug: reclaim-protocol-providers-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: 'The full verification session lifecycle, from both ends. A consumer creates a session and follows it to a signed result with an organization token (`rorg_…`) issued by `POST /orgs/{orgId}/token`. The '
  name: Reclaim Protocol Verification Clients API
  slug: reclaim-protocol-verification-clients-api
- baseURL: https://build.reclaimprotocol.org
  baseurl_source: declared
  description: Attestor authorization for zkFetch callers. A zkFetch call has no claimant and never becomes a verification session — the caller fetches and proves in its own process. Builder's only role is to charge
  name: Reclaim Protocol Zk Fetch API
  slug: reclaim-protocol-zkfetch-api
artifact_total: 31
asyncapis:
- description: ''
  name: Reclaim Protocol Webhooks
  slug: reclaim-protocol-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/reclaim-protocol/agentic-access/reclaim-protocol-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reclaim-protocol-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reclaim-protocol/plans/reclaim-protocol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reclaim-protocol-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/rules/reclaim-protocol-rules.yml
  title: ''
  type: Spectral
  url: rules/reclaim-protocol-rules.yml
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/json-ld/reclaim-protocol-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reclaim-protocol-context.jsonld
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/vocabulary/reclaim-protocol-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reclaim-protocol-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reclaim-protocol/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/asyncapi/reclaim-protocol-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reclaim-protocol-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/data-model/reclaim-protocol-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reclaim-protocol-data-model.yml
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/conventions/reclaim-protocol-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reclaim-protocol-conventions.yml
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/conventions/reclaim-protocol-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reclaim-protocol-conventions.yml
- group: start
  href: https://artifacts.apis.io/reclaim-protocol/sandbox/reclaim-protocol-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/reclaim-protocol-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.reclaimprotocol.org/
- group: auth
  href: https://artifacts.apis.io/reclaim-protocol/security/reclaim-protocol-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/reclaim-protocol-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reclaimprotocol.org
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/lifecycle/reclaim-protocol-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reclaim-protocol-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/errors/reclaim-protocol-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reclaim-protocol-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reclaim-protocol/conformance/reclaim-protocol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reclaim-protocol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reclaim-protocol/llms/reclaim-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reclaim-protocol-llms.txt
- group: build
  href: https://artifacts.apis.io/reclaim-protocol/mcp/reclaim-protocol-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/reclaim-protocol-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/reclaim-protocol/mcp/reclaim-protocol-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reclaim-protocol-mcp.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-protocol/well-known/reclaim-protocol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reclaim-protocol-security.txt
- group: agent
  href: https://artifacts.apis.io/reclaim-protocol/well-known/reclaim-protocol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reclaim-protocol-well-known.yml
- group: other
  href: https://artifacts.apis.io/reclaim-protocol/hosts/reclaim-protocol-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reclaim-protocol-hosts.yml
- group: other
  href: https://artifacts.apis.io/reclaim-protocol/vendors/reclaim-protocol-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reclaim-protocol-vendors.yml
- group: build
  href: https://artifacts.apis.io/reclaim-protocol/packages/reclaim-protocol-packages.yml
  title: ''
  type: SDKs
  url: packages/reclaim-protocol-packages.yml
- group: build
  href: https://artifacts.apis.io/reclaim-protocol/packages/reclaim-protocol-packages.yml
  title: ''
  type: Packages
  url: packages/reclaim-protocol-packages.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-protocol/authentication/reclaim-protocol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reclaim-protocol-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-protocol/security/reclaim-protocol-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reclaim-protocol-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-protocol/security/reclaim-protocol-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reclaim-protocol-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-protocol/security/reclaim-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reclaim-protocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reclaimprotocol.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reclaimprotocol.org
- group: docs
  title: ''
  type: APIReference
  url: https://build.reclaimprotocol.org/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://build.reclaimprotocol.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reclaimprotocol
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reclaimprotocol.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reclaimprotocol.notion.site/Terms-of-Service-Reclaim-Protocol-13c275b816cb80b1a5ade76c6f2532dd
- group: company
  title: ''
  type: Blog
  url: https://blog.reclaimprotocol.org
- group: operate
  title: ''
  type: Support
  url: mailto:support@reclaimprotocol.org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reclaimprotocol/
- group: commercial
  title: ''
  type: Pricing
  url: https://build.reclaimprotocol.org/billing/plans
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.reclaimprotocol.org/section/subprocessors
created: '2026-12-23'
description: 'Reclaim Protocol lets applications verify facts about their users directly from the source: the user logs in to an existing online account (an employer HR portal, a university portal, a bank or any website), and Reclaim uses zero-knowledge proofs over TLS (zkTLS) and trusted execution environments to return signed, verifiable evidence of only the requested data point. Developers build verification providers and sessions through the Reclaim Protocol Builder API, receive results by callback, and integrate with SDKs for web, mobile and blockchains, plus zkFetch for proving arbitrary HTTPS responses. Backed by Y Combinator.'
image: https://reclaimprotocol.org/social-home.png
json_schemas:
- name: AiVerificationSession
  property_count: 14
  slug: reclaim-protocol-ai-verification-session
- name: BillingPlan
  property_count: 42
  slug: reclaim-protocol-billing-plan
- name: CreateAiVerificationSessionRequest
  property_count: 7
  slug: reclaim-protocol-create-ai-verification-session-request
- name: CreateVerificationSessionRequest
  property_count: 8
  slug: reclaim-protocol-create-verification-session-request
- name: Provider
  property_count: 19
  slug: reclaim-protocol-provider
- name: VerificationSession
  property_count: 30
  slug: reclaim-protocol-verification-session
jsonld:
- class_count: 120
  name: Reclaim Protocol Context
  property_count: 379
  slug: reclaim-protocol-context
layout: provider
mcp_servers:
- description: MCP server; 77 tools listed.
  name: Reclaim Protocol MCP server
  slug: reclaim-mcp-server
modified: '2026-12-23'
name: Reclaim Protocol
nav: Providers
network: true
overview: 'Reclaim Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agents API, Billing API, Callbacks API, and 8 more. Tagged areas include Company, Identity Verification, Zero-Knowledge Proofs, zkTLS, and Data Verification.


  The Reclaim Protocol catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Reclaim Protocol''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, support, pricing, and 35 more developer resources.'
plans:
- name: Reclaim Protocol Plans Pricing
  plan_count: 3
  slug: reclaim-protocol-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Reclaim Protocol Rate Limits
  slug: reclaim-protocol-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Reclaim Protocol API Rules
  rule_count: 59
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 11
  slug: reclaim-protocol-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.45
      facet: regulatory
      mean: 15.1
      score: 38.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 59.9
    discoverability: 81.7
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 18.2
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Reclaim Protocol Authentication
  slug: reclaim-protocol-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Reclaim Protocol Domain Security
  slug: reclaim-protocol-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Reclaim Protocol Vulnerability Disclosure
  slug: reclaim-protocol-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Reclaim Protocol Trust Center
  slug: reclaim-protocol-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: reclaim-protocol-author-and-publish-a-provider
  slug: reclaim-protocol-author-and-publish-a-provider
  url: https://artifacts.apis.io/reclaim-protocol/skills/reclaim-protocol-author-and-publish-a-provider.md
- name: reclaim-protocol-billing-overview
  slug: reclaim-protocol-billing-overview
  url: https://artifacts.apis.io/reclaim-protocol/skills/reclaim-protocol-billing-overview.md
- name: reclaim-protocol-run-a-verification-session
  slug: reclaim-protocol-run-a-verification-session
  url: https://artifacts.apis.io/reclaim-protocol/skills/reclaim-protocol-run-a-verification-session.md
slug: reclaim-protocol
tags:
- Company
- Identity Verification
- Zero-Knowledge Proofs
- zkTLS
- Data Verification
- Privacy
- Web3
- Attestation
website: https://reclaimprotocol.org
---
