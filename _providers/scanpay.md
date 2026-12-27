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
    error_semantics: documented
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
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Scanpay payment processing as documented in the developer portal.
  name: Scanpay API
  slug: scanpay-api-2
- baseURL: https://api.scanpay.dk
  baseurl_source: declared
  description: 'Scanpay API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Scanpay API
  slug: scanpay-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/scanpay/capabilities/scanpay-capability-edges.yml
  title: Scanpay Business Capability Map
  type: CapabilityMap
  url: capabilities/scanpay-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/scanpay/rules/scanpay-rules.yml
  title: ''
  type: Spectral
  url: rules/scanpay-rules.yml
- group: design
  href: https://artifacts.apis.io/scanpay/json-ld/scanpay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scanpay-context.jsonld
- group: design
  href: https://artifacts.apis.io/scanpay/vocabulary/scanpay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scanpay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scanpay/data-model/scanpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scanpay-data-model.yml
- group: auth
  href: https://artifacts.apis.io/scanpay/security/scanpay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scanpay-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/scanpay/errors/scanpay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/scanpay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/scanpay/errors/scanpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scanpay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scanpay/conformance/scanpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scanpay-conformance.yml
- group: auth
  href: https://artifacts.apis.io/scanpay/well-known/scanpay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scanpay-security.txt
- group: agent
  href: https://artifacts.apis.io/scanpay/well-known/scanpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scanpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/scanpay/hosts/scanpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scanpay-hosts.yml
- group: build
  href: https://artifacts.apis.io/scanpay/packages/scanpay-packages.yml
  title: ''
  type: SDKs
  url: packages/scanpay-packages.yml
- group: build
  href: https://artifacts.apis.io/scanpay/packages/scanpay-packages.yml
  title: ''
  type: Packages
  url: packages/scanpay-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scanpay.dev/
- group: auth
  href: https://artifacts.apis.io/scanpay/security/scanpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scanpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scanpay/security/scanpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scanpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scanpay.dk
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scanpay.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scanpay.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://scanpay.dk/priser
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scanpay.dk/betingelser
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are HTML shells without downloadable OpenAPI/AsyncAPI/GraphQL specs.
  evidence:
  - status: 200
    url: https://docs.scanpay.dev
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Scanpay is a Danish payment gateway offering businesses of all sizes a secure, PCI‑DSS‑certified solution for processing card payments, MobilePay, and other methods. Founded by Snare ApS, the service provides transparent pricing at 25 øre per transaction, no setup fees, and boasts less than 30 minutes of downtime over the past four years. Features include fast integration via APIs, embeddable payment windows, 24/7 support, and robust IT‑security with encrypted data and PCI compliance. The platform serves merchants through a developer portal and dashboard, emphasizing reliability and ease of use for Danish and international merchants alike.
image: https://scanpay.dk/a/img/og.png
json_schemas:
- name: PostV1NewRequest
  property_count: 32
  slug: scanpay-post-v1-new-request
- name: PostV1NewResponse
  property_count: 1
  slug: scanpay-post-v1-new-response
- name: PostV1SubscribersSubscriberidChargeRequest
  property_count: 1
  slug: scanpay-post-v1-subscribers-subscriberid-charge-request
- name: PostV1Transactions329169203CaptureRequest
  property_count: 2
  slug: scanpay-post-v1-transactions329169203-capture-request
jsonld:
- class_count: 4
  name: Scanpay Context
  property_count: 31
  slug: scanpay-context
layout: provider
modified: '2026-11-23'
name: Scanpay
nav: Providers
network: true
overview: 'Scanpay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, PCI DSS, and Denmark.


  The Scanpay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scanpay''s developer surface includes getting-started guide, documentation, API reference, pricing, and 18 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Scanpay API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: scanpay-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 19.5
      score: 21.9
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.71
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 34.9
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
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
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scanpay Domain Security
  slug: scanpay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Scanpay Vulnerability Disclosure
  slug: scanpay-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scanpay
tags:
- Company
- Payments
- PCI DSS
- Denmark
website: https://scanpay.dk
---
