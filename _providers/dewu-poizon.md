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
    agent_skills: documented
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dewu (POIZON) API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Dewu (POIZON) API
  slug: dewu-poizon-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/dewu-poizon/rules/dewu-poizon-rules.yml
  title: ''
  type: Spectral
  url: rules/dewu-poizon-rules.yml
- group: design
  href: https://artifacts.apis.io/dewu-poizon/json-ld/dewu-poizon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dewu-poizon-context.jsonld
- group: design
  href: https://artifacts.apis.io/dewu-poizon/vocabulary/dewu-poizon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dewu-poizon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dewu-poizon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dewu-poizon/data-model/dewu-poizon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dewu-poizon-data-model.yml
- group: design
  href: https://artifacts.apis.io/dewu-poizon/conventions/dewu-poizon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dewu-poizon-conventions.yml
- group: design
  href: https://artifacts.apis.io/dewu-poizon/conformance/dewu-poizon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dewu-poizon-conformance.yml
- group: other
  href: https://artifacts.apis.io/dewu-poizon/hosts/dewu-poizon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dewu-poizon-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://dewu.com/news/
- group: auth
  href: https://artifacts.apis.io/dewu-poizon/security/dewu-poizon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dewu-poizon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dewu-poizon/authentication/dewu-poizon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dewu-poizon-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.poizon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.poizon.com/doc/list/documentationDetail/15
- group: docs
  title: ''
  type: APIReference
  url: https://open.poizon.com/doc/list/apiDetail/166?openKey=1
- group: company
  title: ''
  type: Website
  url: https://dewu.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dewu.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dewu.com/terms
- group: company
  title: POIZON (global)
  type: Website
  url: https://www.poizon.com/
coverage:
  checked: '2026-12-12'
  detail: Provider documentation is served as custom HTML pages without machine‑readable OpenAPI/AsyncAPI/GraphQL specs.
  evidence:
  - status: 200
    url: https://open.poizon.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Dewu (POIZON) is a leading Chinese online marketplace for sneakers, streetwear, luxury goods, and collectibles, distinguished by its integrated product authentication (legit-check) service that verifies items before they ship to buyers. Operated by Shanghai-based Poizon and backed by Hongshan (formerly Sequoia China), it runs both the domestic Dewu (得物) app and the global POIZON marketplace. For developers it operates the POIZON / Dewu Open Platform (open.poizon.com and open.dewu.com), a partner program that lets sellers, ISVs, and ERP integrators connect to the marketplace over an app-key plus request-signature authenticated API covering product data, pricing, catalog search, delivery modes, and vendor information.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dewu-poizon.png
json_schemas:
- name: PostDopApiV1PopApiV1BiddingBondedCancelResponse
  property_count: 13
  slug: dewu-poizon-post-dop-api-v1-pop-api-v1-bidding-bonded-cancel-response
- name: PostDopApiV1PopApiV1BiddingBondedCreateRequest
  property_count: 6
  slug: dewu-poizon-post-dop-api-v1-pop-api-v1-bidding-bonded-create-request
- name: PostDopApiV1PopApiV1BiddingBondedUpdateRequest
  property_count: 7
  slug: dewu-poizon-post-dop-api-v1-pop-api-v1-bidding-bonded-update-request
- name: PostDopApiV1PopApiV1IntlCommodityIntlSpuSpuBasicInfoByArticl
  property_count: 12
  slug: dewu-poizon-post-dop-api-v1-pop-api-v1-intl-commodity-intl-spu-spu-basic-info-by-articl
- name: PostDopApiV1PopApiV1OrderConfirmRequest
  property_count: 3
  slug: dewu-poizon-post-dop-api-v1-pop-api-v1-order-confirm-request
- name: PostDopApiV1PopApiV1OrderConfirmResponse
  property_count: 6
  slug: dewu-poizon-post-dop-api-v1-pop-api-v1-order-confirm-response
jsonld:
- class_count: 9
  name: Dewu Poizon Context
  property_count: 34
  slug: dewu-poizon-context
layout: provider
modified: '2026-10-06'
name: Dewu (POIZON)
nav: Providers
network: true
overview: 'Dewu (POIZON) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, E-Commerce, Marketplace, and Retail.


  The Dewu (POIZON) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dewu (POIZON)''s developer surface includes engineering blog, authentication, documentation, API reference, and 14 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Dewu (POIZON) API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: dewu-poizon-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 23.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.95
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 20.2
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 23.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dewu-poizon/dewu-poizon-2026-07-25T211934.png
security:
- kind: authentication
  name: Dewu (POIZON) Authentication
  slug: dewu-poizon-authentication
  summary_line: apiKey/signature · 1 scheme
- kind: domain-security
  name: Dewu (POIZON) Domain Security
  slug: dewu-poizon-domain-security
  summary_line: TLSv1.2 · DMARC
slug: dewu-poizon
tags:
- Company
- Technology
- E-Commerce
- Marketplace
- Retail
- Sneakers
- Luxury Goods
- Authentication
- China
website: https://dewu.com
---
