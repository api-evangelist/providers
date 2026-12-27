---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Lucid Green platform providing UPC and supply chain data.
  name: Lucid Green API
  slug: lucid-green-api
- baseURL: https://source.lucidgreen.io
  baseurl_source: declared
  description: Lucidgreen API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Lucidgreen API
  slug: lucidgreen-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/lucidgreen/rate-limits/lucidgreen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lucidgreen-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lucidgreen/rules/lucidgreen-rules.yml
  title: ''
  type: Spectral
  url: rules/lucidgreen-rules.yml
- group: design
  href: https://artifacts.apis.io/lucidgreen/json-ld/lucidgreen-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lucidgreen-context.jsonld
- group: design
  href: https://artifacts.apis.io/lucidgreen/vocabulary/lucidgreen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lucidgreen-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lucidgreen/data-model/lucidgreen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lucidgreen-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lucidgreen/changelog/lucidgreen-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lucidgreen-changelog.yml
- group: design
  href: https://artifacts.apis.io/lucidgreen/conventions/lucidgreen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lucidgreen-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lucidgreen/authentication/lucidgreen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucidgreen-authentication.yml
- group: design
  href: https://artifacts.apis.io/lucidgreen/lifecycle/lucidgreen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lucidgreen-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lucidgreen/conformance/lucidgreen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucidgreen-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lucidgreen.io/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lucidgreen.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lucidgreen.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lucidgreen.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.lucidgreen.io/account/sign-in/?next=/stash-cabinet/
- group: company
  title: ''
  type: Blog
  url: https://www.lucidgreen.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lucidgreen.io/quickstart.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lucidgreen.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lucidgreen
- group: other
  href: https://artifacts.apis.io/lucidgreen/hosts/lucidgreen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lucidgreen-hosts.yml
- group: other
  href: https://artifacts.apis.io/lucidgreen/vendors/lucidgreen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lucidgreen-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lucidgreen/security/lucidgreen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucidgreen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lucidgreen.io
coverage:
  checked: '2026-12-06'
  detail: The website is a research blog with no developer program or API documentation.
  evidence:
  - status: 200
    url: https://lucidgreen.com/
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Lucid Green provides an intelligent UPC system for the cannabis industry, offering supply chain operational efficiency, brand marketing solutions, and transparency tools for cannabis brands, distributors, and retailers. Their platform aims to reduce costs, increase transparency, and drive revenue through advanced tracking and data analytics across the cannabis supply chain.
image: https://static1.squarespace.com/static/6161d3431181ba25a28d9c54/t/63dbddc3db3b621ab46ca6b9/1675353539769/LucidGreenLogo_onWhite.png?format=1500w
json_schemas:
- name: GetApiV15BatchesResponse2
  property_count: 13
  slug: lucidgreen-get-api-v15-batches-response2
- name: GetApiV15Brands37Mp2Qr7Vlwn4Tyhb3CjdxResponse
  property_count: 14
  slug: lucidgreen-get-api-v15-brands37-mp2-qr7-vlwn4-tyhb3-cjdx-response
- name: GetApiV15Brands37Mp2Qr7Vlwn4Tyhb3CjdxResponse2
  property_count: 14
  slug: lucidgreen-get-api-v15-brands37-mp2-qr7-vlwn4-tyhb3-cjdx-response2
- name: GetApiV15ItemsByvtkbzszkx5R2B97F2OResponse
  property_count: 9
  slug: lucidgreen-get-api-v15-items-byvtkbzszkx5-r2-b97-f2-oresponse
- name: PatchApiV15BatchesHvgye2Kx6NgzusjgjxbqrvPackagedProductsIqng2
  property_count: 5
  slug: lucidgreen-patch-api-v15-batches-hvgye2-kx6-ngzusjgjxbqrv-packaged-products-iqng2
- name: PostApiV15BatchesHvgye2Kx6NgzusjgjxbqrvPackagedProductsRespo
  property_count: 5
  slug: lucidgreen-post-api-v15-batches-hvgye2-kx6-ngzusjgjxbqrv-packaged-products-respo
jsonld:
- class_count: 46
  name: Lucidgreen Context
  property_count: 51
  slug: lucidgreen-context
layout: provider
modified: '2026-12-06'
name: Lucidgreen
nav: Providers
network: true
overview: 'Lucidgreen is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, Supply Chain, UPC, Brand Marketing, and Transparency.


  The Lucidgreen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lucidgreen''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 3
  name: Lucidgreen Rate Limits
  slug: lucidgreen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Lucidgreen API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: lucidgreen-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 38.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 61.9
  previous_composite: 38.8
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucidgreen/lucidgreen-2026-12-08T225459.png
security:
- kind: authentication
  name: Lucidgreen Authentication
  slug: lucidgreen-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lucidgreen Domain Security
  slug: lucidgreen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lucidgreen
tags:
- Cannabis
- Supply Chain
- UPC
- Brand Marketing
- Transparency
website: https://www.lucidgreen.io
---
