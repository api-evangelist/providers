---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 15.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API reference for Notbank Exchange platform offering crypto asset services.
  name: Notbank API
  slug: notbank-api-2
- baseURL: https://api.notbank.com
  baseurl_source: declared
  description: 'Notbank API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Notbank API
  slug: notbank-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/notbank/capabilities/notbank-capability-edges.yml
  title: Notbank Business Capability Map
  type: CapabilityMap
  url: capabilities/notbank-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/notbank/plans/notbank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notbank-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/notbank/rules/notbank-rules.yml
  title: ''
  type: Spectral
  url: rules/notbank-rules.yml
- group: design
  href: https://artifacts.apis.io/notbank/json-ld/notbank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notbank-context.jsonld
- group: design
  href: https://artifacts.apis.io/notbank/vocabulary/notbank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notbank-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/notbank/data-model/notbank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notbank-data-model.yml
- group: operate
  href: https://artifacts.apis.io/notbank/changelog/notbank-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/notbank-changelog.yml
- group: design
  href: https://artifacts.apis.io/notbank/conformance/notbank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notbank-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notbank/well-known/notbank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notbank-well-known.yml
- group: other
  href: https://artifacts.apis.io/notbank/hosts/notbank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notbank-hosts.yml
- group: other
  href: https://artifacts.apis.io/notbank/vendors/notbank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notbank-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.notbank.com/account/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.notbank.com/learn/changelog
- group: auth
  href: https://artifacts.apis.io/notbank/security/notbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notbank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.notbank.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.notbank.com/learn/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.notbank.com/en
- group: operate
  title: ''
  type: Support
  url: https://support.notbank.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.notbank.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.notbank.com/en/legal
coverage:
  checked: '2026-11-16'
  detail: The Notbank documentation provides markdown pages but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are publicly available.
  evidence:
  - status: 200
    url: https://www.notbank.com/learn/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Notbank is a global payments platform offering crypto asset brokerage, custody, and a suite of digital asset services. Operated by Dysopsis Limited (Ireland) and part of the CryptoMarket Group, Notbank provides stablecoins, instant cross‑border payments, institutional custody, and crypto‑as‑a‑service across multiple Latin American jurisdictions. The service includes interest‑bearing accounts, a crypto exchange, and developer tools for integrating payments and digital assets into applications.
image: https://www.notbank.com/images/og/countries.png
json_schemas:
- name: GetLearnApiReferenceGeneralMdResponse
  property_count: 4
  slug: notbank-get-learn-api-reference-general-md-response
- name: PostApiNbAccountRegisterRequest
  property_count: 4
  slug: notbank-post-api-nb-account-register-request
- name: PostApiNbAccountVerificationBasicRequest
  property_count: 8
  slug: notbank-post-api-nb-account-verification-basic-request
- name: PostApiNbAccountVerificationTraderRequest
  property_count: 6
  slug: notbank-post-api-nb-account-verification-trader-request
- name: PostApiNbWalletCryptoWithdrawalRequest
  property_count: 7
  slug: notbank-post-api-nb-wallet-crypto-withdrawal-request
- name: PostApiNbWalletTransferFundsRequest
  property_count: 6
  slug: notbank-post-api-nb-wallet-transfer-funds-request
jsonld:
- class_count: 20
  name: Notbank Context
  property_count: 39
  slug: notbank-context
layout: provider
modified: '2026-11-16'
name: Notbank
nav: Providers
network: true
overview: 'Notbank is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cryptocurrency, Fintech, and Digital Assets.


  The Notbank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Notbank''s developer surface includes changelog, documentation, getting-started guide, support, and 17 more developer resources.'
plans:
- name: Notbank Plans Pricing
  plan_count: 8
  slug: notbank-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Notbank API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 5
  slug: notbank-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 35.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.95
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.7
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Notbank Domain Security
  slug: notbank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notbank
tags:
- Company
- Payments
- Cryptocurrency
- Fintech
- Digital Assets
website: https://notbank.com/
---
