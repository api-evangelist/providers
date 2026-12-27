---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: platform
    agentic_access: true
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 84.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 2
  name: Trusteed Agentic Access
  operation_count: 114
  slug: trusteed-xyz-agentic-access
  summary_line: 114 operations · 42 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.trusteed.xyz/api/v1
  baseurl_source: declared
  description: 'Trusteed''s REST API for agentic commerce: agents discover and search products across connected merchant stores, build carts and complete checkouts (including UCP checkout sessions) under merchant-defi'
  name: Trusteed API
  slug: trusteed-xyz-api
artifact_total: 44
asyncapis:
- description: ''
  name: Trusteed Xyz Webhooks
  slug: trusteed-xyz-webhooks
common:
- group: build
  href: https://artifacts.apis.io/trusteed-xyz/mcp/trusteed-xyz-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trusteed-xyz-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/trusteed-xyz/changelog/trusteed-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trusteed-xyz-changelog.yml
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/lifecycle/trusteed-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trusteed-xyz-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/trusteed-xyz/capabilities/trusteed-xyz-capability-edges.yml
  title: Trusteed Business Capability Map
  type: X-CapabilityMap
  url: capabilities/trusteed-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trusteed-xyz/agentic-access/trusteed-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trusteed-xyz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trusteed-xyz/plans/trusteed-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trusteed-xyz-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trusteed-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trusteed.xyz/en/trust
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/errors/trusteed-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trusteed-xyz-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/trusteed-xyz/mcp/trusteed-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trusteed-xyz-mcp.yml
- group: build
  href: https://artifacts.apis.io/trusteed-xyz/integrations/trusteed-xyz-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trusteed-xyz-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/trusteed-xyz/security/trusteed-xyz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trusteed-xyz-trust-center.yml
- group: other
  href: https://artifacts.apis.io/trusteed-xyz/vendors/trusteed-xyz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trusteed-xyz-vendors.yml
- group: operate
  href: https://artifacts.apis.io/trusteed-xyz/rate-limits/trusteed-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trusteed-xyz-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/rules/trusteed-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/trusteed-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/json-ld/trusteed-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trusteed-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/vocabulary/trusteed-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trusteed-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/asyncapi/trusteed-xyz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trusteed-xyz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/data-model/trusteed-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trusteed-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/conventions/trusteed-xyz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trusteed-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/conventions/trusteed-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trusteed-xyz-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trusteed-xyz/authentication/trusteed-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trusteed-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/trusteed-xyz/conformance/trusteed-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trusteed-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trusteed-xyz/llms/trusteed-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trusteed-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/trusteed-xyz/a2a/trusteed-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trusteed-xyz-a2a.yml
- group: auth
  href: https://artifacts.apis.io/trusteed-xyz/well-known/trusteed-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trusteed-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/trusteed-xyz/well-known/trusteed-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trusteed-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/trusteed-xyz/hosts/trusteed-xyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trusteed-xyz-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trusteed.xyz/en/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trusteed.xyz/en/terms
- group: auth
  title: ''
  type: Security
  url: https://trusteed.xyz/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trusteed.xyz/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trusteed.xyz/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://trusteed.xyz/en/press
- group: start
  title: ''
  type: Login
  url: https://trusteed.xyz/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trusteedxyz
- group: start
  title: ''
  type: GettingStarted
  url: https://trusteed.xyz/en/for-agents/quickstart
- group: company
  title: ''
  type: Blog
  url: https://trusteed.xyz/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://trusteed.xyz/en/developers
- group: auth
  href: https://artifacts.apis.io/trusteed-xyz/security/trusteed-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trusteed-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trusteed-xyz/security/trusteed-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trusteed-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trusteed.xyz/
- group: agent
  title: ''
  type: AgentSkill
  url: https://trusteed.xyz/skills/buy-on-trusteed/SKILL.md
- group: other
  title: ''
  type: X-APIsJSON
  url: https://trusteed.xyz/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://trusteed.xyz/en/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trusteed.xyz/en/developers
- group: operate
  title: ''
  type: Support
  url: mailto:hello@trusteed.xyz
- group: other
  title: ''
  type: Playground
  url: https://trusteed.xyz/en/demo-store/playground
- group: operate
  title: ''
  type: StatusPage
  url: https://trusteed.xyz/en/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://trusteed.xyz/.well-known/changelog.json
- group: operate
  title: ''
  type: Deprecation
  url: https://trusteed.xyz/en/developers/deprecation-policy
- group: start
  title: ''
  type: APIOnboarding
  url: https://trusteed.xyz/.well-known/api-onboarding
created: '2026-11-27'
description: Trusteed delivers a trust layer for agentic commerce, enabling merchants to control, audit, and record delegated operations across online stores. It offers free store audits, rule‑based purchase approvals, and signed TrustReceipts verifiable via public keys. Integrations include Shopify, WooCommerce, PrestaShop, and Magento, while the platform does not act as a payment processor or merchant of record, focusing solely on trust and compliance for AI‑driven shopping experiences.
image: https://trusteed.xyz/og-trusteed-v2.png
json_schemas:
- name: ApiSuccess
  property_count: 2
  slug: trusteed-xyz-api-success
- name: AuditCreateRequest
  property_count: 5
  slug: trusteed-xyz-audit-create-request
- name: CreateCartRequest
  property_count: 1
  slug: trusteed-xyz-create-cart-request
- name: GetApiV1TrustReceiptsBySessionCheckoutsessionidResponse
  property_count: 3
  slug: trusteed-xyz-get-api-v1-trust-receipts-by-session-checkoutsessionid-response
- name: GetWellKnownMerchantIndexJsonResponse
  property_count: 1
  slug: trusteed-xyz-get-well-known-merchant-index-json-response
- name: InitiateCheckoutRequest
  property_count: 4
  slug: trusteed-xyz-initiate-checkout-request
- name: JsonRpcResponse
  property_count: 4
  slug: trusteed-xyz-json-rpc-response
- name: NegotiateRequest
  property_count: 4
  slug: trusteed-xyz-negotiate-request
- name: PostApiV1AgentKeysRequest
  property_count: 2
  slug: trusteed-xyz-post-api-v1-agent-keys-request
- name: PostApiV1AgentSearchRequest
  property_count: 2
  slug: trusteed-xyz-post-api-v1-agent-search-request
- name: PostApiV1AgentSearchResponse
  property_count: 1
  slug: trusteed-xyz-post-api-v1-agent-search-response
- name: PostApiV1AuthLoginRequest
  property_count: 2
  slug: trusteed-xyz-post-api-v1-auth-login-request
- name: PostApiV1DemoCheckoutApprovalRequest
  property_count: 2
  slug: trusteed-xyz-post-api-v1-demo-checkout-approval-request
- name: PostApiV1DemoCheckoutApprovalResponse
  property_count: 2
  slug: trusteed-xyz-post-api-v1-demo-checkout-approval-response
- name: PostApiV1RulesEvaluateRequest
  property_count: 10
  slug: trusteed-xyz-post-api-v1-rules-evaluate-request
- name: PostSlugMcpCheckoutRequest
  property_count: 4
  slug: trusteed-xyz-post-slug-mcp-checkout-request
- name: PostSlugMcpDiscoveryRequest
  property_count: 4
  slug: trusteed-xyz-post-slug-mcp-discovery-request
- name: PostStoreslugAgUiConfirmRequest
  property_count: 4
  slug: trusteed-xyz-post-storeslug-ag-ui-confirm-request
- name: PostStoreslugAgUiRequest
  property_count: 3
  slug: trusteed-xyz-post-storeslug-ag-ui-request
- name: ProductDetailResponse
  property_count: 3
  slug: trusteed-xyz-product-detail-response
- name: ProposeRefundRequest
  property_count: 2
  slug: trusteed-xyz-propose-refund-request
- name: ProvisionWalletRequest
  property_count: 1
  slug: trusteed-xyz-provision-wallet-request
- name: SearchRequest
  property_count: 6
  slug: trusteed-xyz-search-request
- name: SearchResponse
  property_count: 3
  slug: trusteed-xyz-search-response
- name: ShippingEstimateRequest
  property_count: 3
  slug: trusteed-xyz-shipping-estimate-request
- name: X402VerifyAccepted
  property_count: 2
  slug: trusteed-xyz-x402-verify-accepted
- name: X402VerifyRequest
  property_count: 0
  slug: trusteed-xyz-x402-verify-request
jsonld:
- class_count: 28
  name: Trusteed Xyz Context
  property_count: 78
  slug: trusteed-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at trusteed.xyz.
  name: Trusteed MCP servers
  slug: trusteed-mcp-servers
modified: '2026-12-19'
name: Trusteed
nav: Providers
network: true
overview: 'Trusteed publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Agentic Commerce, Store Audit, Purchase Control, E‑commerce Integration, and AI‑assisted Shopping.


  The Trusteed catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trusteed''s developer surface includes changelog, authentication, pricing, getting-started guide, engineering blog, API reference, documentation, and 45 more developer resources.'
plans:
- name: Trusteed Plans Pricing
  plan_count: 2
  slug: trusteed-xyz-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 7
  name: Trusteed Rate Limits
  slug: trusteed-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Trusteed API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 12
  slug: trusteed-xyz-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.08
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.8
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 54.0
    developer_ergonomics: 64.5
    discoverability: 93.3
    operational_transparency: 85.7
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 17
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trusteed Authentication
  slug: trusteed-xyz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trusteed Domain Security
  slug: trusteed-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trusteed Vulnerability Disclosure
  slug: trusteed-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Trusteed Trust Center
  slug: trusteed-xyz-trust-center
  summary_line: GDPR
skill_count: 5
skills:
- name: trusteed-xyz-checkout-flow
  slug: trusteed-xyz-checkout-flow
  url: https://artifacts.apis.io/trusteed-xyz/skills/trusteed-xyz-checkout-flow.md
- name: trusteed-xyz-mcp-purchase-flow
  slug: trusteed-xyz-mcp-purchase-flow
  url: https://artifacts.apis.io/trusteed-xyz/skills/trusteed-xyz-mcp-purchase-flow.md
- name: trusteed-xyz-product-discovery
  slug: trusteed-xyz-product-discovery
  url: https://artifacts.apis.io/trusteed-xyz/skills/trusteed-xyz-product-discovery.md
- name: trusteed-xyz-provision-and-get-wallet
  slug: trusteed-xyz-provision-and-get-wallet
  url: https://artifacts.apis.io/trusteed-xyz/skills/trusteed-xyz-provision-and-get-wallet.md
- name: trusteed-xyz-ucp-create-and-complete-checkout
  slug: trusteed-xyz-ucp-create-and-complete-checkout
  url: https://artifacts.apis.io/trusteed-xyz/skills/trusteed-xyz-ucp-create-and-complete-checkout.md
slug: trusteed-xyz
tags:
- Agentic Commerce
- Store Audit
- Purchase Control
- E‑commerce Integration
- AI‑assisted Shopping
website: https://trusteed.xyz/
---
