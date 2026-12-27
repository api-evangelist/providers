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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: ARES (Czech business register) Agentic Access
  operation_count: 26
  slug: ares-gov-cz-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 2
apis:
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ciselniky-nazevniky operations
  name: ARES (Czech business register) Ciselniky Nazevniky API
  slug: ares-gov-cz-ciselniky-nazevniky-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty operations
  name: ARES (Czech business register) Ekonomicke Subjekty API
  slug: ares-gov-cz-ekonomicke-subjekty-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-ceu operations
  name: ARES (Czech business register) Ekonomicke Subjekty Ceu API
  slug: ares-gov-cz-ekonomicke-subjekty-ceu-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-notifikace operations
  name: ARES (Czech business register) Ekonomicke Subjekty Notifikace API
  slug: ares-gov-cz-ekonomicke-subjekty-notifikace-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-nrpzs operations
  name: ARES (Czech business register) Ekonomicke Subjekty Nrpzs API
  slug: ares-gov-cz-ekonomicke-subjekty-nrpzs-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-rcns operations
  name: ARES (Czech business register) Ekonomicke Subjekty Rcns API
  slug: ares-gov-cz-ekonomicke-subjekty-rcns-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-res operations
  name: ARES (Czech business register) Ekonomicke Subjekty Res API
  slug: ares-gov-cz-ekonomicke-subjekty-res-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-ros operations
  name: ARES (Czech business register) Ekonomicke Subjekty Ros API
  slug: ares-gov-cz-ekonomicke-subjekty-ros-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-rpsh operations
  name: ARES (Czech business register) Ekonomicke Subjekty Rpsh API
  slug: ares-gov-cz-ekonomicke-subjekty-rpsh-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-rs operations
  name: ARES (Czech business register) Ekonomicke Subjekty Rs API
  slug: ares-gov-cz-ekonomicke-subjekty-rs-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-rzp operations
  name: ARES (Czech business register) Ekonomicke Subjekty Rzp API
  slug: ares-gov-cz-ekonomicke-subjekty-rzp-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-szr operations
  name: ARES (Czech business register) Ekonomicke Subjekty Szr API
  slug: ares-gov-cz-ekonomicke-subjekty-szr-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: ekonomicke-subjekty-vr operations
  name: ARES (Czech business register) Ekonomicke Subjekty Vr API
  slug: ares-gov-cz-ekonomicke-subjekty-vr-api
- baseURL: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest
  baseurl_source: declared
  description: standardizovane-adresy operations
  name: ARES (Czech business register) Standardizovane Adresy API
  slug: ares-gov-cz-standardizovane-adresy-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/ares-gov-cz/capabilities/ares-gov-cz-capability-edges.yml
  title: ARES (Czech business register) Business Capability Map
  type: CapabilityMap
  url: capabilities/ares-gov-cz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ares-gov-cz/agentic-access/ares-gov-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ares-gov-cz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ares-gov-cz/rate-limits/ares-gov-cz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ares-gov-cz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ares-gov-cz/plans/ares-gov-cz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ares-gov-cz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ares-gov-cz/rules/ares-gov-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/ares-gov-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/ares-gov-cz/json-ld/ares-gov-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ares-gov-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/ares-gov-cz/vocabulary/ares-gov-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ares-gov-cz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ares-gov-cz/data-model/ares-gov-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ares-gov-cz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ares-gov-cz/changelog/ares-gov-cz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ares-gov-cz-changelog.yml
- group: design
  href: https://artifacts.apis.io/ares-gov-cz/conventions/ares-gov-cz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ares-gov-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/ares-gov-cz/lifecycle/ares-gov-cz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ares-gov-cz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ares-gov-cz/errors/ares-gov-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ares-gov-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ares-gov-cz/conformance/ares-gov-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ares-gov-cz-conformance.yml
- group: other
  href: https://artifacts.apis.io/ares-gov-cz/hosts/ares-gov-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ares-gov-cz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ares-gov-cz/authentication/ares-gov-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ares-gov-cz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ares-gov-cz/security/ares-gov-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ares-gov-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ares.gov.cz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ares.gov.cz/stranky/vyvojar-info
- group: operate
  title: ''
  type: ChangeLog
  url: https://ares.gov.cz/stranky/changelog-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ares.gov.cz/stranky/podminky-provozu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ares.gov.cz/stranky/informace-o-zpracovani-osobnich-udaju
- group: operate
  title: ''
  type: Support
  url: https://ares.gov.cz/stranky/faq
created: '2026-11-11'
description: ARES (Administrativní registr ekonomických subjektů, Administrative Register of Economic Entities) is the Czech Ministry of Finance's information system that aggregates public data on economic entities from source registers -- the Commercial Register (VR), Trade Licensing Register (RŽP), Statistical Business Register (RES), health-provider, church, foundation and other registers. It publishes a free, anonymous public REST API (OpenAPI 3.0, v1.4) for looking up and searching entities by IČO, address standardisation, code lists and change-notification batches.
json_schemas:
- name: CiselnikyZakladniFiltr
  property_count: 5
  slug: ares-gov-cz-ciselniky-zakladni-filtr
- name: EkonomickeSubjektyKomplexFiltr
  property_count: 10
  slug: ares-gov-cz-ekonomicke-subjekty-komplex-filtr
- name: EkonomickeSubjektyNotifikaceFiltr
  property_count: 1
  slug: ares-gov-cz-ekonomicke-subjekty-notifikace-filtr
- name: EkonomickySubjekt
  property_count: 19
  slug: ares-gov-cz-ekonomicky-subjekt
- name: StandardizovanaAdresaFiltr
  property_count: 17
  slug: ares-gov-cz-standardizovana-adresa-filtr
- name: StandardizovaneAdresySeznam
  property_count: 4
  slug: ares-gov-cz-standardizovane-adresy-seznam
jsonld:
- class_count: 90
  name: Ares Gov Cz Context
  property_count: 215
  slug: ares-gov-cz-context
layout: provider
modified: '2026-11-11'
name: ARES (Czech business register)
nav: Providers
network: true
overview: 'ARES (Czech business register) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Ciselniky Nazevniky API, Ekonomicke Subjekty API, Ekonomicke Subjekty Ceu API, and 11 more. Tagged areas include Company, Government, Business Register, Czech Republic, and Open Data.


  The ARES (Czech business register) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ARES (Czech business register)''s developer surface includes changelog, authentication, support, and 19 more developer resources.'
plans:
- name: ARES (Czech business register) Plans Pricing
  plan_count: 1
  slug: ares-gov-cz-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: ARES (Czech business register) Rate Limits
  slug: ares-gov-cz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ARES (Czech business register) API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 4
  slug: ares-gov-cz-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 13.3
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 76.8
    catalog_earned_first_party: 16.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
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
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ares-gov-cz/ares-gov-cz-2026-12-08T192811.png
security:
- kind: authentication
  name: ARES (Czech business register) Authentication
  slug: ares-gov-cz-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ARES (Czech business register) Domain Security
  slug: ares-gov-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: ares-gov-cz
tags:
- Company
- Government
- Business Register
- Czech Republic
- Open Data
- Company Data
- Public Sector
website: https://ares.gov.cz
---
