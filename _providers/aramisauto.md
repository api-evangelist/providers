---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Aramis Group publishes the machine-readable contracts behind the Aramisauto vehicle catalog as ten JSON Schema 2020-12 documents at https://schemas.aramis.group/ — a search request envelope (criteria/
  name: Aramisauto Vehicle Catalog Contracts
  slug: aramisauto-vehicle-catalog-contracts
artifact_total: 20
common:
- group: auth
  href: https://artifacts.apis.io/aramisauto/security/aramisauto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aramisauto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aramisauto.com/
- group: docs
  href: https://artifacts.apis.io/aramisauto/json-schema/_index.yml
  title: ''
  type: JSONSchema
  url: json-schema/_index.yml
- group: build
  href: https://artifacts.apis.io/aramisauto/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/aramisauto/vocabulary/aramisauto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aramisauto-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aramisauto/data-model/aramisauto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aramisauto-data-model.yml
- group: design
  href: https://artifacts.apis.io/aramisauto/conventions/aramisauto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aramisauto-conventions.yml
- group: design
  href: https://artifacts.apis.io/aramisauto/conformance/aramisauto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aramisauto-conformance.yml
- group: build
  href: https://artifacts.apis.io/aramisauto/packages/aramisauto-packages.yml
  title: ''
  type: Packages
  url: packages/aramisauto-packages.yml
- group: commercial
  href: https://artifacts.apis.io/aramisauto/plans/aramisauto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aramisauto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aramisauto/rate-limits/aramisauto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aramisauto-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/aramisauto/llms/aramisauto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aramisauto-llms.txt
- group: start
  title: ''
  type: SchemaRegistry
  url: https://schemas.aramis.group/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ARAMISAUTO
- group: operate
  title: ''
  type: Support
  url: https://www.aramisauto.com/aide/faq
- group: operate
  title: ''
  type: Contact
  url: https://www.aramisauto.com/contact/vos-coordonnees/
- group: company
  title: ''
  type: Blog
  url: https://www.aramisauto.com/guide-pratique/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aramisauto.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aramisauto.com/mentions-legales/politique-de-protection-des-donnees/
- group: commercial
  title: ''
  type: LegalNotices
  url: https://www.aramisauto.com/mentions-legales/mentions-legales/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.aramisauto.com/mentions-legales/gerer-mes-cookies/
- group: company
  title: ''
  type: About
  url: https://www.aramisauto.com/qui-sommes-nous
- group: other
  title: ''
  type: ParentCompany
  url: https://www.aramis-group.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aramisauto
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@aramisauto
- group: other
  href: https://artifacts.apis.io/aramisauto/privacy/aramisauto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aramisauto-privacy-policy.yml
created: '2026-08-17'
description: 'Aramisauto is the French retail brand of Aramis Group (Euronext Paris: ARAMI, majority-owned by Stellantis), founded in 2001 by Nicolas Chartier and Guillaume Paoli. It sells used, 0km and new cars online as a mandataire, reconditions vehicles in its own refurbishing centres, runs a trade-in service ("reprise") that pays within 24 hours, and arranges financing (crédit, LOA, LLD) through Cetelem, Socram, PSA Banque, Lizauto and Opteven. Aramisauto operates no public developer programme: there is no portal, no OpenAPI and no SDK. What it does publish is machine-readable and first-party — ten JSON Schema 2020-12 contracts at schemas.aramis.group covering the vehicle catalog (search request/response, the multi-language ingest model, the single-language read model served from "the preheated cache for the APIs", and the search-index projection) plus the four-stage collect/map/filter/enrich configuration contracts third-party marketplace sellers are onboarded with — and an llms.txt
  at the site root. Its API vhost, api.aramisauto.com, answers every anonymous request with an HTTP 403 demanding a WSSE (WS-Security UsernameToken) credential.'
examples:
- key_count: 7
  name: AramisAuto Catalog Search Request
  slug: aramisauto-catalog-search-request
- key_count: 6
  name: AramisAuto Catalog Search Response
  slug: aramisauto-catalog-search-response
- key_count: 79
  name: AramisAuto Catalog Vehicle Multi Language Input
  slug: aramisauto-catalog-vehicle-multi-language-input
- key_count: 83
  name: AramisAuto Catalog Vehicle Single Language Output
  slug: aramisauto-catalog-vehicle-single-language-output
- key_count: 59
  name: AramisAuto Catalog Vehicle Single Language Searchable Data
  slug: aramisauto-catalog-vehicle-single-language-searchable-data
image: https://website-app-static-content-ecommerce.aramisauto.com/common/icon/apple-touch-icon.png
json_schemas:
- name: Aramisauto Catalog Base.Schema
  property_count: 0
  slug: aramisauto-catalog-base.schema
- name: Aramisauto Catalog Search Request.Schema
  property_count: 7
  slug: aramisauto-catalog-search-request.schema
- name: Aramisauto Catalog Search Response.Schema
  property_count: 6
  slug: aramisauto-catalog-search-response.schema
- name: Aramisauto Catalog Vehicle Multi Language Input.Schema
  property_count: 80
  slug: aramisauto-catalog-vehicle-multi-language-input.schema
- name: Aramisauto Catalog Vehicle Single Language Output.Schema
  property_count: 83
  slug: aramisauto-catalog-vehicle-single-language-output.schema
- name: Aramisauto Catalog Vehicle Single Language Searchable Data.Schema
  property_count: 61
  slug: aramisauto-catalog-vehicle-single-language-searchable-data.schema
- name: Aramisauto Marketplace Collect.Schema
  property_count: 1
  slug: aramisauto-marketplace-collect.schema
- name: Aramisauto Marketplace Enrich.Schema
  property_count: 1
  slug: aramisauto-marketplace-enrich.schema
- name: Aramisauto Marketplace Filter.Schema
  property_count: 1
  slug: aramisauto-marketplace-filter.schema
- name: Aramisauto Marketplace Map.Schema
  property_count: 1
  slug: aramisauto-marketplace-map.schema
layout: provider
modified: '2026-08-17'
name: AramisAuto
nav: Providers
network: true
overview: 'AramisAuto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Automotive, E-Commerce, and Used Cars.


  AramisAuto''s developer surface includes code examples, support, engineering blog, YouTube channel, and 22 more developer resources.'
plans:
- name: AramisAuto Plans Pricing
  plan_count: 0
  slug: aramisauto-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: AramisAuto Rate Limits
  slug: aramisauto-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.81
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.3
    catalog_earned_first_party: 6.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 8.3
    contract_quality: 17.3
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 18.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aramisauto/aramisauto-2026-09-02T144124.png
security:
- kind: authentication
  name: AramisAuto Authentication
  slug: aramisauto-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AramisAuto Domain Security
  slug: aramisauto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aramisauto
tags:
- Company
- Consumer
- Automotive
- E-Commerce
- Used Cars
- Vehicle Data
- Marketplace
- Retail
- Auto Finance
- France
- JSON Schema
website: https://www.aramisauto.com/
---
