---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Enterprise API providing South African trade data, HS code classification, duties, VAT, landed cost, tariff rules, change alerts via webhooks, and trade statistics.
  name: Trade Caravan Enterprise API
  slug: trade-caravan-enterprise-api
- description: Trade Caravan API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Trade Caravan API
  slug: tradecaravan-co-za-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/tradecaravan-co-za/plans/tradecaravan-co-za-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradecaravan-co-za-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tradecaravan-co-za/rules/tradecaravan-co-za-rules.yml
  title: ''
  type: Spectral
  url: rules/tradecaravan-co-za-rules.yml
- group: design
  href: https://artifacts.apis.io/tradecaravan-co-za/json-ld/tradecaravan-co-za-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tradecaravan-co-za-context.jsonld
- group: design
  href: https://artifacts.apis.io/tradecaravan-co-za/vocabulary/tradecaravan-co-za-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradecaravan-co-za-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tradecaravan-co-za/data-model/tradecaravan-co-za-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradecaravan-co-za-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tradecaravan-co-za/authentication/tradecaravan-co-za-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradecaravan-co-za-authentication.yml
- group: operate
  href: https://artifacts.apis.io/tradecaravan-co-za/lifecycle/tradecaravan-co-za-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tradecaravan-co-za-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tradecaravan-co-za/lifecycle/tradecaravan-co-za-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tradecaravan-co-za-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tradecaravan-co-za/conformance/tradecaravan-co-za-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradecaravan-co-za-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradecaravan-co-za/llms/tradecaravan-co-za-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradecaravan-co-za-llms.txt
- group: other
  href: https://artifacts.apis.io/tradecaravan-co-za/hosts/tradecaravan-co-za-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradecaravan-co-za-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradecaravan-co-za/vendors/tradecaravan-co-za-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradecaravan-co-za-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradecaravan.co.za/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradecaravan.co.za/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://tradecaravan.co.za/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://tradecaravan.co.za/news/
- group: start
  title: ''
  type: Login
  url: https://tradecaravan.co.za/auth/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tradecaravan.co.za/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://tradecaravan.co.za/developers/docs
- group: auth
  href: https://artifacts.apis.io/tradecaravan-co-za/security/tradecaravan-co-za-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradecaravan-co-za-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradecaravan.co.za/developers/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://tradecaravan.co.za/developers/docs/
coverage:
  checked: '2026-12-13'
  detail: Documentation pages are rendered client‑side JavaScript and no OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://tradecaravan.co.za/developers/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Trade Caravan provides an enterprise API delivering South African trade data, including HS code classification, duty, VAT, landed cost calculations, tariff and trade rule information, change alerts via webhooks, and early access trade statistics. The platform also offers courses, tools, and reports to help businesses integrate trade compliance into their systems.
image: https://tradecaravan.co.za/og-image.png
json_schemas:
- name: GetApiV1Response
  property_count: 3
  slug: tradecaravan-co-za-get-api-v1-response
- name: PostApiV1CustomsValueRequest
  property_count: 7
  slug: tradecaravan-co-za-post-api-v1-customs-value-request
- name: PostApiV1DutyCalculatorRequest
  property_count: 4
  slug: tradecaravan-co-za-post-api-v1-duty-calculator-request
- name: PostApiV1SaLandedCostExplainRequest
  property_count: 1
  slug: tradecaravan-co-za-post-api-v1-sa-landed-cost-explain-request
- name: PostApiV1SaLandedCostQuoteRequest
  property_count: 9
  slug: tradecaravan-co-za-post-api-v1-sa-landed-cost-quote-request
jsonld:
- class_count: 5
  name: Tradecaravan Co Za Context
  property_count: 21
  slug: tradecaravan-co-za-context
layout: provider
modified: '2026-12-13'
name: Trade Caravan
nav: Providers
network: true
overview: 'Trade Caravan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trade Data, South Africa, and Tariffs.


  The Trade Caravan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trade Caravan''s developer surface includes authentication, pricing, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Trade Caravan Plans Pricing
  plan_count: 2
  slug: tradecaravan-co-za-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Trade Caravan API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: tradecaravan-co-za-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 35.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.15
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trade Caravan Authentication
  slug: tradecaravan-co-za-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trade Caravan Domain Security
  slug: tradecaravan-co-za-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradecaravan-co-za
tags:
- Company
- Trade Data
- South Africa
- Tariffs
website: https://tradecaravan.co.za/developers/docs/
---
