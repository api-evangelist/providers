---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://trusteed.xyz
  baseurl_source: declared
  description: Trusteed API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Trusteed API
  slug: trusteed-xyz-api
artifact_total: 14
asyncapis:
- description: ''
  name: Trusteed Xyz Webhooks
  slug: trusteed-xyz-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trusteed-xyz/vendors/trusteed-xyz-vendors.yml
  title: ''
  type: Vendors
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
  type: Hosts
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
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Trusteedxyz/agentic-commerce-prestashop/releases/latest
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
created: '2026-11-27'
description: Trusteed provides merchants with tools to control and record delegated operations in online commerce. It offers free store audits, rule‑based purchase approvals, and signed TrustReceipts that can be verified against public keys. The service integrates with platforms such as Shopify, WooCommerce, PrestaShop and Magento, and does not act as a payment processor or merchant of record.
image: https://trusteed.xyz/og-trusteed-v2.png
json_schemas:
- name: GetApiV1TrustReceiptsBySessionCheckoutsessionidResponse
  property_count: 3
  slug: trusteed-xyz-get-api-v1-trust-receipts-by-session-checkoutsessionid-response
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
jsonld:
- class_count: 13
  name: Trusteed Xyz Context
  property_count: 32
  slug: trusteed-xyz-context
layout: provider
modified: '2026-11-27'
name: Trusteed
nav: Providers
network: true
overview: 'Trusteed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agentic Commerce, Store Audit, Purchase Control, and E‑commerce Integration.


  The Trusteed catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trusteed''s developer surface includes authentication, pricing, getting-started guide, changelog, engineering blog, API reference, and 25 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 6
  name: Trusteed Rate Limits
  slug: trusteed-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Trusteed API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: trusteed-xyz-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    base: 42.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.44
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 33.3
    discoverability: 76.8
    operational_transparency: 64.3
  previous_composite: 45.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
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
slug: trusteed-xyz
tags:
- Agentic Commerce
- Store Audit
- Purchase Control
- E‑commerce Integration
website: https://trusteed.xyz/
---
