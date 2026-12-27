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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Peer cryptocurrency trading platform API
  name: Peer API
  slug: peer-api
- baseURL: https://api.pay.peer.xyz
  baseurl_source: declared
  description: 'Peer API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Peer API
  slug: peer-xyz-api
artifact_total: 14
asyncapis:
- description: ''
  name: Peer Xyz Webhooks
  slug: peer-xyz-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/peer-xyz/plans/peer-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peer-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peer-xyz/rules/peer-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/peer-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/peer-xyz/json-ld/peer-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peer-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/peer-xyz/vocabulary/peer-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peer-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/peer-xyz/asyncapi/peer-xyz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/peer-xyz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/peer-xyz/data-model/peer-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peer-xyz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/peer-xyz/changelog/peer-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/peer-xyz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/peer-xyz/authentication/peer-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peer-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/peer-xyz/conformance/peer-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peer-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peer-xyz/llms/peer-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peer-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/peer-xyz/hosts/peer-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peer-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/peer-xyz/vendors/peer-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peer-xyz-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zkp2p
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.peer.xyz/guides/for-buyers/complete-guide-to-onboarding
- group: auth
  href: https://artifacts.apis.io/peer-xyz/security/peer-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peer-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peer.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.peer.xyz
- group: operate
  title: ''
  type: Support
  url: https://support.peer.xyz
- group: company
  title: ''
  type: Blog
  url: https://docs.peer.xyz/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peer.xyz/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peer.xyz/pp
created: '2026-11-20'
description: Peer is a peer-to-peer cryptocurrency trading platform that enables users to buy, sell, and exchange crypto assets directly through popular payment apps such as Venmo, PayPal, Cash App, Zelle, Revolut, and Wise. By leveraging zero-knowledge proofs, Peer ensures private, fast, and low-fee transactions without requiring extensive identity verification. The service supports multiple fiat and crypto currencies, offers SDKs for integration, and provides comprehensive documentation for developers.
image: https://peer.xyz/og-image.png
json_schemas:
- name: GetApiV1IntegrationStatusResponse
  property_count: 4
  slug: peer-xyz-get-api-v1-integration-status-response
- name: GetApiV1MerchantsMeInvoiceResponse
  property_count: 4
  slug: peer-xyz-get-api-v1-merchants-me-invoice-response
- name: GetApiV1MerchantsMeOrdersOrderidActionsActionidResponse
  property_count: 4
  slug: peer-xyz-get-api-v1-merchants-me-orders-orderid-actions-actionid-response
- name: GetApiV1MerchantsMeOrdersOrderidPaymentsResponse
  property_count: 4
  slug: peer-xyz-get-api-v1-merchants-me-orders-orderid-payments-response
- name: GetApiV1MerchantsMeOrdersResponse
  property_count: 4
  slug: peer-xyz-get-api-v1-merchants-me-orders-response
- name: PostApiV1OrdersResponse
  property_count: 4
  slug: peer-xyz-post-api-v1-orders-response
jsonld:
- class_count: 14
  name: Peer Xyz Context
  property_count: 5
  slug: peer-xyz-context
layout: provider
modified: '2026-11-20'
name: Peer
nav: Providers
network: true
overview: 'Peer is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Peer-to-Peer, Payments, Finance, and Trading.


  The Peer catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Peer''s developer surface includes changelog, authentication, getting-started guide, documentation, support, engineering blog, and 15 more developer resources.'
plans:
- name: Peer Plans Pricing
  plan_count: 1
  slug: peer-xyz-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Peer API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: peer-xyz-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 36.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 33.2
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Peer Authentication
  slug: peer-xyz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Peer Domain Security
  slug: peer-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peer-xyz
tags:
- Cryptocurrency
- Peer-to-Peer
- Payments
- Finance
- Trading
website: https://peer.xyz/
---
