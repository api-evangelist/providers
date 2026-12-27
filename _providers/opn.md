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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 20.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Omise provides payment processing APIs documented at https://docs.omise.co/.
  name: Omise API
  slug: omise-api
- baseURL: https://api.omise.co
  baseurl_source: declared
  description: Opn API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Opn API
  slug: opn-api
artifact_total: 14
asyncapis:
- description: ''
  name: Opn Webhooks
  slug: opn-webhooks
common:
- group: other
  href: https://artifacts.apis.io/opn/vendors/opn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opn-vendors.yml
- group: design
  href: https://artifacts.apis.io/opn/rules/opn-rules.yml
  title: ''
  type: Spectral
  url: rules/opn-rules.yml
- group: design
  href: https://artifacts.apis.io/opn/json-ld/opn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opn-context.jsonld
- group: design
  href: https://artifacts.apis.io/opn/vocabulary/opn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opn-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opn/asyncapi/opn-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opn-webhooks.yml
- group: design
  href: https://artifacts.apis.io/opn/data-model/opn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opn-data-model.yml
- group: operate
  href: https://artifacts.apis.io/opn/changelog/opn-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opn-changelog.yml
- group: design
  href: https://artifacts.apis.io/opn/conventions/opn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opn-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: auth
  href: https://artifacts.apis.io/opn/authentication/opn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opn-authentication.yml
- group: design
  href: https://artifacts.apis.io/opn/lifecycle/opn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opn/conformance/opn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opn-conformance.yml
- group: other
  href: https://artifacts.apis.io/opn/hosts/opn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opn-hosts.yml
- group: build
  href: https://artifacts.apis.io/opn/packages/opn-packages.yml
  title: ''
  type: SDKs
  url: packages/opn-packages.yml
- group: build
  href: https://artifacts.apis.io/opn/packages/opn-packages.yml
  title: ''
  type: Packages
  url: packages/opn-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.omise.co/terms
- group: operate
  title: ''
  type: Support
  url: https://omise.co/th/contact-support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omise.co
- group: commercial
  title: ''
  type: Pricing
  url: https://omise.co/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://omise.co/en/newsroom
- group: start
  title: ''
  type: Login
  url: https://dashboard.omise.co/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.omise.co/en/release-notes/international
- group: company
  title: ''
  type: Blog
  url: https://omise.co/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.omise.co/en/docs/international
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omise.co/
- group: company
  title: ''
  type: Website
  url: https://omise.co/en
- group: auth
  href: https://artifacts.apis.io/opn/security/opn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opn/security/opn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opn-domain-security.yml
coverage:
  detail: Documentation is served as JavaScript‑rendered pages, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.omise.co/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Opn is identified as a secondary‑market listed entity with a public stock‑trading profile on platforms such as Clarity. No dedicated corporate website is found; the opn.com domain is parked for sale. The company appears in financial listings and investor‑focused services, but lacks an official online presence that confirms its branding, product offerings, or contact information. Consequently, the profile reflects a company known primarily through market data rather than a proprietary web presence.
image: https://cdn.prod.website-files.com/67481ca1f2e8301c5e5e3895/67d7992fd01eb8fd6ac0c2a1_IMG_4731.png
json_schemas:
- name: GetAccountApiVersionsResponse
  property_count: 22
  slug: opn-get-account-api-versions-response
- name: GetForexCurrencyResponse
  property_count: 6
  slug: opn-get-forex-currency-response
- name: GetTokensIdResponse
  property_count: 8
  slug: opn-get-tokens-id-response
- name: PatchCustomersIdCardsCardidRequest
  property_count: 5
  slug: opn-patch-customers-id-cards-cardid-request
- name: PostTokensRequest
  property_count: 13
  slug: opn-post-tokens-request
- name: PostTokensResponse
  property_count: 8
  slug: opn-post-tokens-response
jsonld:
- class_count: 8
  name: Opn Context
  property_count: 41
  slug: opn-context
layout: provider
modified: '2026-12-17'
name: Opn
nav: Providers
network: true
overview: 'Opn is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Stocks, Market Data, and Secondary Market.


  The Opn catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Opn''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Opn API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: opn-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 20.6
      score: 27.9
      weight: 0.15
    base: 40.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.42
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 46.5
    discoverability: 67.9
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Opn Authentication
  slug: opn-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Opn Domain Security
  slug: opn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Opn Vulnerability Disclosure
  slug: opn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: opn
tags:
- Company
- Finance
- Stocks
- Market Data
- Secondary Market
website: https://omise.co/en
---
