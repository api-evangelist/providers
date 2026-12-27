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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Paymentwall provides a global payment platform with various payment products.
  name: Paymentwall API
  slug: paymentwall-api-2
- baseURL: https://api.paymentwall.com
  baseurl_source: declared
  description: Paymentwall API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Paymentwall API
  slug: paymentwall-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/paymentwall/rules/paymentwall-rules.yml
  title: ''
  type: Spectral
  url: rules/paymentwall-rules.yml
- group: design
  href: https://artifacts.apis.io/paymentwall/json-ld/paymentwall-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paymentwall-context.jsonld
- group: design
  href: https://artifacts.apis.io/paymentwall/vocabulary/paymentwall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paymentwall-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paymentwall/data-model/paymentwall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paymentwall-data-model.yml
- group: design
  href: https://artifacts.apis.io/paymentwall/conformance/paymentwall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paymentwall-conformance.yml
- group: other
  href: https://artifacts.apis.io/paymentwall/hosts/paymentwall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paymentwall-hosts.yml
- group: build
  href: https://artifacts.apis.io/paymentwall/packages/paymentwall-packages.yml
  title: ''
  type: SDKs
  url: packages/paymentwall-packages.yml
- group: build
  href: https://artifacts.apis.io/paymentwall/packages/paymentwall-packages.yml
  title: ''
  type: Packages
  url: packages/paymentwall-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paymentwall.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.paymentwall.com/en/press
- group: start
  title: ''
  type: Login
  url: https://api.paymentwall.com/pwaccount/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paymentwall
- group: auth
  href: https://artifacts.apis.io/paymentwall/security/paymentwall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymentwall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paymentwall.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paymentwall.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paymentwall.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paymentwall.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paymentwall.com/integration/checkout-home
- group: operate
  title: ''
  type: Support
  url: https://www.paymentwall.com/support
- group: company
  title: ''
  type: Blog
  url: https://blog.paymentwall.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paymentwall.com/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paymentwall.com/terms
coverage:
  checked: '2026-12-18'
  detail: API documentation is available but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 404
    url: https://api.paymentwall.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Paymentwall provides a global payment platform offering a suite of products including credit card processing, local payment methods, unified gateway, invoicing, business operations, and subscription billing. It serves merchants worldwide across e‑commerce, gaming, travel, SaaS, and enterprise sectors, delivering APIs, SDKs, and developer tools to integrate payments, fraud protection, and reporting.
image: https://www.paymentwall.com/images/paymentwall-social-media.jpg
json_schemas:
- name: GetApiRestPaymentResponse
  property_count: 11
  slug: paymentwall-get-api-rest-payment-response
- name: GetApiRestProductResponse
  property_count: 17
  slug: paymentwall-get-api-rest-product-response
- name: PostDevelopersTokidokiApiCreatePackageRequest
  property_count: 8
  slug: paymentwall-post-developers-tokidoki-api-create-package-request
- name: PostDevelopersTokidokiApiRequestChangePackageRequest
  property_count: 9
  slug: paymentwall-post-developers-tokidoki-api-request-change-package-request
- name: PostDevelopersTokidokiApiUpdatePackageRequest
  property_count: 8
  slug: paymentwall-post-developers-tokidoki-api-update-package-request
- name: PostDevelopersTokidokiApiWidgetUrlRequest
  property_count: 5
  slug: paymentwall-post-developers-tokidoki-api-widget-url-request
jsonld:
- class_count: 29
  name: Paymentwall Context
  property_count: 70
  slug: paymentwall-context
layout: provider
modified: '2026-12-18'
name: Paymentwall
nav: Providers
network: true
overview: 'Paymentwall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, E-Commerce, and Gaming.


  The Paymentwall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Paymentwall''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 17 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Paymentwall API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: paymentwall-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 34.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 51.2
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Paymentwall Domain Security
  slug: paymentwall-domain-security
  summary_line: TLSv1.2 · DMARC
slug: paymentwall
tags:
- Company
- Payments
- Fintech
- E-Commerce
- Gaming
- Software-as-a-Service
website: https://www.paymentwall.com
---
