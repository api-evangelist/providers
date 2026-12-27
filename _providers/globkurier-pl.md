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
    markdown_negotiation: true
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
  score: 17.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for GlobKurier courier service, documented at the developer portal.
  name: GlobKurier API
  slug: globkurier-api
- baseURL: https://test.api.globkurier.pl
  baseurl_source: declared
  description: 'GlobKurier API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GlobKurier API
  slug: globkurier-pl-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/globkurier-pl/capabilities/globkurier-pl-capability-edges.yml
  title: GlobKurier Business Capability Map
  type: CapabilityMap
  url: capabilities/globkurier-pl-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/globkurier-pl/rules/globkurier-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/globkurier-pl-rules.yml
- group: design
  href: https://artifacts.apis.io/globkurier-pl/json-ld/globkurier-pl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/globkurier-pl-context.jsonld
- group: design
  href: https://artifacts.apis.io/globkurier-pl/vocabulary/globkurier-pl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/globkurier-pl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/globkurier-pl/data-model/globkurier-pl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/globkurier-pl-data-model.yml
- group: auth
  href: https://artifacts.apis.io/globkurier-pl/authentication/globkurier-pl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/globkurier-pl-authentication.yml
- group: design
  href: https://artifacts.apis.io/globkurier-pl/conformance/globkurier-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/globkurier-pl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/globkurier-pl/llms/globkurier-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globkurier-pl-llms.txt
- group: other
  href: https://artifacts.apis.io/globkurier-pl/hosts/globkurier-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globkurier-pl-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.globkurier.pl/register
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.globkurier.pl/pricing-summary-before-ordering-pl-1268214m0
- group: company
  title: ''
  type: Newsroom
  url: https://www.globkurier.pl/media/kongres-hr
- group: company
  title: ''
  type: Blog
  url: https://www.globkurier.pl/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.globkurier.pl/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/globkurier
- group: auth
  href: https://artifacts.apis.io/globkurier-pl/security/globkurier-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globkurier-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globkurier.pl/
coverage:
  checked: '2026-11-10'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.globkurier.pl/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GlobKurier offers a low-cost courier service aggregating major carriers like DPD, DHL, InPost, GLS, and UPS. It provides nationwide and international parcel and pallet shipping in Poland, with a platform to quickly order couriers at up to 70% cheaper rates. The service focuses on fast, affordable logistics solutions for businesses and individuals.
json_schemas:
- name: GetV1CountriesResponse
  property_count: 11
  slug: globkurier-pl-get-v1-countries-response
- name: GetV1PointsResponse
  property_count: 11
  slug: globkurier-pl-get-v1-points-response
- name: GetV1StatesResponse
  property_count: 5
  slug: globkurier-pl-get-v1-states-response
- name: PostV1AuthBotRequest
  property_count: 8
  slug: globkurier-pl-post-v1-auth-bot-request
- name: PostV1OrderBestpriceRequest
  property_count: 13
  slug: globkurier-pl-post-v1-order-bestprice-request
- name: PostV1OrderBestpriceResponse
  property_count: 22
  slug: globkurier-pl-post-v1-order-bestprice-response
jsonld:
- class_count: 14
  name: Globkurier Pl Context
  property_count: 70
  slug: globkurier-pl-context
layout: provider
modified: '2026-11-10'
name: GlobKurier
nav: Providers
network: true
overview: 'GlobKurier is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Couriers, Poland, and Shipping.


  The GlobKurier catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GlobKurier''s developer surface includes authentication, signup flow, pricing, engineering blog, documentation, and 12 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: GlobKurier API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: globkurier-pl-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.69
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/globkurier-pl/globkurier-pl-2026-12-08T212534.png
security:
- kind: authentication
  name: GlobKurier Authentication
  slug: globkurier-pl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GlobKurier Domain Security
  slug: globkurier-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: globkurier-pl
tags:
- Company
- Logistics
- Couriers
- Poland
- Shipping
website: https://globkurier.pl/
---
