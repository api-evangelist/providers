---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CertNode Agentic Access
  operation_count: 5
  slug: certnode-io-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: REST API that signs content (AI outputs, images, documents, JSON events) into receipts carrying an ES256 JWS signature, RFC 3161 timestamps and a Bitcoin anchor (POST /sign), verifies them publicly (P
  name: CertNode AI Provenance API
  slug: certnode-ai-provenance-api
- baseURL: https://certnode.io/api
  baseurl_source: declared
  description: The Receipts API from CertNode, for receipts.
  name: CertNode Receipts API
  slug: certnode-io-receipts-api
- baseURL: https://certnode.io/api
  baseurl_source: declared
  description: The Search API from CertNode, for search.
  name: CertNode Search API
  slug: certnode-io-search-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/certnode-io/agentic-access/certnode-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/certnode-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/certnode-io/rate-limits/certnode-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/certnode-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/certnode-io/plans/certnode-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/certnode-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/certnode-io/rules/certnode-io-rules.yml
  title: ''
  type: Spectral
  url: rules/certnode-io-rules.yml
- group: design
  href: https://artifacts.apis.io/certnode-io/json-ld/certnode-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/certnode-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/certnode-io/vocabulary/certnode-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/certnode-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/certnode-io/data-model/certnode-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/certnode-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/certnode-io/cli/certnode-io-cli.yml
  title: ''
  type: CLI
  url: cli/certnode-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/certnode-io/changelog/certnode-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/certnode-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/certnode-io/conventions/certnode-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/certnode-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/certnode-io/sandbox/certnode-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/certnode-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://certnode.io/trust
- group: design
  href: https://artifacts.apis.io/certnode-io/lifecycle/certnode-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/certnode-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/certnode-io/errors/certnode-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/certnode-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/certnode-io/conformance/certnode-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certnode-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/certnode-io/overlays/certnode-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/certnode-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/certnode-io/llms/certnode-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/certnode-io-llms.txt
- group: build
  href: https://artifacts.apis.io/certnode-io/mcp/certnode-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/certnode-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/certnode-io/mcp/certnode-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/certnode-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/certnode-io/hosts/certnode-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/certnode-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/certnode-io/integrations/certnode-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/certnode-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/certnode-io/vendors/certnode-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/certnode-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/certnode-io/packages/certnode-io-packages.yml
  title: ''
  type: SDKs
  url: packages/certnode-io-packages.yml
- group: build
  href: https://artifacts.apis.io/certnode-io/packages/certnode-io-packages.yml
  title: ''
  type: Packages
  url: packages/certnode-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/certnode-io/authentication/certnode-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certnode-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/certnode-io/security/certnode-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/certnode-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/certnode-io/security/certnode-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/certnode-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/certnode-io/security/certnode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certnode-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://certnode.io/
- group: docs
  title: ''
  type: Documentation
  url: https://certnode.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://certnode.io/for-developers
- group: docs
  title: ''
  type: APIReference
  url: https://certnode.io/docs/provenance/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://certnode.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://certnode.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://certnode.io/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://certnode.io/changelog
- group: auth
  title: ''
  type: Security
  url: https://certnode.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://certnode.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://certnode.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://certnode.io/contact
created: '2026-12-24'
description: CertNode is a cryptographic proof engine for events that get challenged later. Its API signs a critical event (a transaction, a document, an agent action or an AI output) into a verifiable receipt combining an ES256 signature, independent RFC 3161 timestamps and a Bitcoin anchor, following the published cn.receipt.v1 spec, so anyone can confirm the record has not changed without trusting the issuer's database. Products built on it include done-for-you Stripe chargeback defense, digital delivery receipts, and AI provenance and agent-action proof.
image: https://certnode.io/apple-touch-icon.png
json_schemas:
- name: Receipt
  property_count: 8
  slug: certnode-io-receipt
jsonld:
- class_count: 2
  name: Certnode Io Context
  property_count: 10
  slug: certnode-io-context
layout: provider
mcp_servers:
- description: 'CertNode ships two local (stdio) MCP servers as npm packages under its own @certnode scope. Neither is a hosted endpoint: an agent can reach them only after someone installs and runs the package with '
  name: CertNode MCP servers
  slug: certnode-mcp-servers
modified: '2026-12-24'
name: CertNode
nav: Providers
network: true
overview: 'CertNode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Receipts API, Search API, and 1 more. Tagged areas include Company, Cryptography, Provenance, Chargebacks, and Payments.


  The CertNode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CertNode''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 33 more developer resources.'
plans:
- name: CertNode Plans Pricing
  plan_count: 14
  slug: certnode-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: CertNode Rate Limits
  slug: certnode-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: CertNode API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: certnode-io-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 19.5
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.43
  coverage:
    artifact_dirs: 28
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 67.0
    developer_ergonomics: 76.7
    discoverability: 71.7
    operational_transparency: 42.9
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
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CertNode Authentication
  slug: certnode-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: CertNode Domain Security
  slug: certnode-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CertNode Vulnerability Disclosure
  slug: certnode-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: CertNode Trust Center
  slug: certnode-io-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
slug: certnode-io
tags:
- Company
- Cryptography
- Provenance
- Chargebacks
- Payments
- Timestamping
- AI Agents
- Verification
website: https://certnode.io/
---
