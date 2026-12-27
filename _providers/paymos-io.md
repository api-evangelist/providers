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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Paymos REST API for creating invoices, handling payments, and receiving signed webhooks.
  name: Paymos Merchant API
  slug: paymos-merchant-api
- baseURL: https://api.paymos.io/v1
  baseurl_source: declared
  description: Paymos API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Paymos API
  slug: paymos-io-api
artifact_total: 11
asyncapis:
- description: ''
  name: Paymos Io Webhooks
  slug: paymos-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/paymos-io/plans/paymos-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paymos-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paymos-io/rules/paymos-io-rules.yml
  title: ''
  type: Spectral
  url: rules/paymos-io-rules.yml
- group: design
  href: https://artifacts.apis.io/paymos-io/json-ld/paymos-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paymos-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/paymos-io/vocabulary/paymos-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paymos-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paymos-io/asyncapi/paymos-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paymos-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paymos-io/data-model/paymos-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paymos-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/paymos-io/changelog/paymos-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paymos-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://paymos.io/docs/security
- group: auth
  href: https://artifacts.apis.io/paymos-io/authentication/paymos-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paymos-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/paymos-io/conformance/paymos-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paymos-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paymos-io/llms/paymos-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paymos-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/paymos-io/well-known/paymos-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/paymos-io-security.txt
- group: agent
  href: https://artifacts.apis.io/paymos-io/well-known/paymos-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paymos-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/paymos-io/hosts/paymos-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paymos-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/paymos-io/vendors/paymos-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paymos-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/paymos-io/packages/paymos-io-packages.yml
  title: ''
  type: SDKs
  url: packages/paymos-io-packages.yml
- group: build
  href: https://artifacts.apis.io/paymos-io/packages/paymos-io-packages.yml
  title: ''
  type: Packages
  url: packages/paymos-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paymos.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://paymos.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paymos.io/privacy
- group: start
  title: ''
  type: Login
  url: https://paymos.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paymos-labs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.paymos.io/developers/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://paymos.io/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://api.paymos.io/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://paymos.io/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/paymos-io/security/paymos-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paymos-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paymos-io/security/paymos-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymos-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paymos.io
- group: docs
  title: ''
  type: Documentation
  url: https://paymos.io/docs/overview
- group: company
  title: ''
  type: Blog
  url: https://paymos.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://paymos.io/pricing
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://paymos.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Paymos provides a crypto payment gateway enabling businesses to accept stablecoins such as USDT, USDC, USD1, DAI, and XAUT across 13 networks. The platform offers hosted, embedded, and Telegram checkout options, mass payouts, and a widget SDK, with detailed documentation, pricing, and a blog for developers.
image: https://paymos.io/img/og/home-en.png
json_schemas:
- name: GetV1TimeResponse
  property_count: 1
  slug: paymos-io-get-v1-time-response
- name: PostV1InvoicesResponse
  property_count: 7
  slug: paymos-io-post-v1-invoices-response
jsonld:
- class_count: 2
  name: Paymos Io Context
  property_count: 8
  slug: paymos-io-context
layout: provider
modified: '2026-12-06'
name: Paymos
nav: Providers
network: true
overview: 'Paymos is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Crypto Payments, Stablecoins, Payment Gateway, Hosted Checkout, and Embedded Checkout.


  The Paymos catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Paymos'' developer surface includes changelog, authentication, API reference, getting-started guide, documentation, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Paymos Plans Pricing
  plan_count: 2
  slug: paymos-io-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Paymos API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: paymos-io-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    base: 46.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.5
    developer_ergonomics: 58.1
    discoverability: 83.9
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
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
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Paymos Authentication
  slug: paymos-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Paymos Domain Security
  slug: paymos-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Paymos Vulnerability Disclosure
  slug: paymos-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: paymos-io
tags:
- Crypto Payments
- Stablecoins
- Payment Gateway
- Hosted Checkout
- Embedded Checkout
- Mass Payouts
- REST API
- Merchant Services
website: https://paymos.io
---
