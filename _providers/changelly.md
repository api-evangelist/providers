---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: false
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for cryptocurrency exchange operations, including creating transactions, fetching rates, and managing accounts.
  name: Changelly Exchange API
  slug: changelly-exchange-api
- baseURL: https://api.changelly.com
  baseurl_source: declared
  description: 'Changelly API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Changelly API
  slug: changelly-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/changelly/rules/changelly-rules.yml
  title: ''
  type: Spectral
  url: rules/changelly-rules.yml
- group: design
  href: https://artifacts.apis.io/changelly/json-ld/changelly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/changelly-context.jsonld
- group: design
  href: https://artifacts.apis.io/changelly/vocabulary/changelly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/changelly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/changelly/data-model/changelly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/changelly-data-model.yml
- group: operate
  href: https://artifacts.apis.io/changelly/changelog/changelly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/changelly-changelog.yml
- group: auth
  href: https://artifacts.apis.io/changelly/authentication/changelly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/changelly-authentication.yml
- group: design
  href: https://artifacts.apis.io/changelly/conformance/changelly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/changelly-conformance.yml
- group: other
  href: https://artifacts.apis.io/changelly/hosts/changelly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/changelly-hosts.yml
- group: other
  href: https://artifacts.apis.io/changelly/vendors/changelly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/changelly-vendors.yml
- group: build
  href: https://artifacts.apis.io/changelly/packages/changelly-packages.yml
  title: ''
  type: SDKs
  url: packages/changelly-packages.yml
- group: build
  href: https://artifacts.apis.io/changelly/packages/changelly-packages.yml
  title: ''
  type: Packages
  url: packages/changelly-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://changelly.com/press
- group: auth
  href: https://artifacts.apis.io/changelly/security/changelly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/changelly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://changelly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.changelly.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.changelly.com/category/exchange-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://changelly.com/business/exchange-api
- group: operate
  title: ''
  type: Support
  url: https://changelly.com/faq
- group: company
  title: ''
  type: Blog
  url: https://changelly.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://changelly.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://changelly.com/privacy-policy
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are rendered via JavaScript and the OpenAPI spec URL returns HTML instead of JSON.
  evidence:
  - status: 200
    url: https://docs.changelly.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Changelly is a cryptocurrency exchange platform founded in 2015, offering a wide range of crypto swap services, fiat on‑ramp, DeFi solutions, and business APIs. The service supports over 500 trading pairs, low fees, and provides tools for developers via its Crypto API, as well as corporate solutions like Changelly PAY and fiat‑ramp APIs. It serves millions of users globally, emphasizing security with KYC procedures, anti‑fraud measures, and 24/7 support. The platform is accessible via web, mobile apps, and integrates with major wallets such as Ledger and Trezor.
image: https://changelly.com/web-assets/og/openGraph-personal.png
json_schemas:
- name: PostV2Request
  property_count: 4
  slug: changelly-post-v2-request
- name: PostV2Response
  property_count: 3
  slug: changelly-post-v2-response
jsonld:
- class_count: 2
  name: Changelly Context
  property_count: 5
  slug: changelly-context
layout: provider
modified: '2026-11-16'
name: Changelly
nav: Providers
network: true
overview: 'Changelly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Exchange, and Fintech.


  The Changelly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Changelly''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Changelly API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: changelly-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    base: 26.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 37.2
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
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
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/changelly/changelly-2026-12-08T195810.png
security:
- kind: authentication
  name: Changelly Authentication
  slug: changelly-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Changelly Domain Security
  slug: changelly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: changelly
tags:
- Company
- Cryptocurrency
- Exchange
- Fintech
website: https://changelly.com/
---
