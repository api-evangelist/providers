---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: na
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.cardspro.com/cards/v1
  baseurl_source: declared
  description: 'Virtual card issuing API from CardsPro: issue cards from card products, top up and withdraw card balances, freeze, unfreeze and block cards, manage PINs, email and phone, read card details, OTP (3DS) '
  name: CardsPro Cards API
  slug: cardspro-com-api
artifact_total: 11
asyncapis:
- description: ''
  name: Cardspro Com Callbacks Webhooks
  slug: cardspro-com-callbacks-webhooks
common:
- group: design
  href: https://artifacts.apis.io/cardspro-com/rules/cardspro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cardspro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cardspro-com/json-ld/cardspro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cardspro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cardspro-com/vocabulary/cardspro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardspro-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cardspro-com/asyncapi/cardspro-com-callbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cardspro-com-callbacks-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cardspro-com/data-model/cardspro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardspro-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cardspro-com/conventions/cardspro-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cardspro-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cardspro-com/conformance/cardspro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardspro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cardspro-com/llms/cardspro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardspro-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cardspro-com/hosts/cardspro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardspro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardspro-com/vendors/cardspro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardspro-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cardspro-com/security/cardspro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardspro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardspro.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cardspro.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.cardspro.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cardspro.com/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://ads.cardspro.com/en/tariffs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardspro.com/en/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardspro.com/en/legal/terms-of-service
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cardspro.com/api/cards
created: '2026-12-17'
description: CardsPro is a virtual card issuing platform offering an API for programmatic card issuance, top-ups, withdrawals, freeze/unfreeze and blocking, PIN management, transaction retrieval, OTP (3DS) codes, KYC onboarding and event callbacks. Requests are authenticated with an API key and SHA-256 signed headers (CAP-TOKEN, CAP-NONCE, CAP-SIGN). The documentation references fee charges made through Capitalist, a related payments company.
image: https://cardspro.com/landing-assets/images/og/en_og.png
json_schemas:
- name: GetListResponse
  property_count: 11
  slug: cardspro-com-get-list-response
- name: GetProductsResponse
  property_count: 10
  slug: cardspro-com-get-products-response
- name: GetRequestsResponse
  property_count: 8
  slug: cardspro-com-get-requests-response
- name: GetSanDetailsResponse
  property_count: 15
  slug: cardspro-com-get-san-details-response
- name: PostIssueRequest
  property_count: 12
  slug: cardspro-com-post-issue-request
- name: PostSanTransactionsResponse
  property_count: 18
  slug: cardspro-com-post-san-transactions-response
jsonld:
- class_count: 34
  name: Cardspro Com Context
  property_count: 66
  slug: cardspro-com-context
layout: provider
modified: '2026-12-17'
name: CardsPro
nav: Providers
network: true
overview: 'CardsPro is listed with 1 API on the [APIs.io](https://apis.io/) network: Cards API. Tagged areas include Company, Payments, Virtual Cards, Card Issuing, and Fintech.


  The CardsPro catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CardsPro''s developer surface includes documentation, engineering blog, getting-started guide, pricing, API reference, and 14 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: CardsPro API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 1
  slug: cardspro-com-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 19.5
      score: 11.0
      weight: 0.15
    base: 31.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CardsPro Domain Security
  slug: cardspro-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cardspro-com
tags:
- Company
- Payments
- Virtual Cards
- Card Issuing
- Fintech
- KYC
- Webhook
website: https://cardspro.com
---
