---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hurtownia danych CEIDG i Biznes.gov.pl Agentic Access
  operation_count: 9
  slug: dane-biznes-gov-pl-agentic-access
  summary_line: 9 operations
api_count: 3
apis:
- baseURL: https://konfigurator.biznes.gov.pl/pl/services-descriptions-api
  baseurl_source: declared
  description: The public-fbc-service-descriptions-controller API from Hurtownia danych CEIDG i Biznes.gov.pl — 2 operation(s) for public-fbc-service-descriptions-controller.
  name: Hurtownia danych CEIDG i Biznes.gov.pl Public Fbc Service Descriptions Controller API
  slug: dane-biznes-gov-pl-public-fbc-service-descriptions-controller-api
- baseURL: https://dane.biznes.gov.pl/api/ceidg/v3/
  baseurl_source: declared
  description: The Resource API from Hurtownia danych CEIDG i Biznes.gov.pl — 7 operation(s) for resource.
  name: Hurtownia danych CEIDG i Biznes.gov.pl Resource API
  slug: dane-biznes-gov-pl-resource-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/dane-biznes-gov-pl/capabilities/dane-biznes-gov-pl-capability-edges.yml
  title: Hurtownia danych CEIDG i Biznes.gov.pl Business Capability Map
  type: CapabilityMap
  url: capabilities/dane-biznes-gov-pl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dane-biznes-gov-pl/agentic-access/dane-biznes-gov-pl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dane-biznes-gov-pl-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dane-biznes-gov-pl/rate-limits/dane-biznes-gov-pl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dane-biznes-gov-pl-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dane-biznes-gov-pl/rules/dane-biznes-gov-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/dane-biznes-gov-pl-rules.yml
- group: design
  href: https://artifacts.apis.io/dane-biznes-gov-pl/json-ld/dane-biznes-gov-pl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dane-biznes-gov-pl-context.jsonld
- group: design
  href: https://artifacts.apis.io/dane-biznes-gov-pl/vocabulary/dane-biznes-gov-pl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dane-biznes-gov-pl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dane-biznes-gov-pl/data-model/dane-biznes-gov-pl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dane-biznes-gov-pl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dane-biznes-gov-pl/changelog/dane-biznes-gov-pl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dane-biznes-gov-pl-changelog.yml
- group: design
  href: https://artifacts.apis.io/dane-biznes-gov-pl/conventions/dane-biznes-gov-pl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dane-biznes-gov-pl-conventions.yml
- group: start
  href: https://artifacts.apis.io/dane-biznes-gov-pl/sandbox/dane-biznes-gov-pl-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dane-biznes-gov-pl-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/dane-biznes-gov-pl/authentication/dane-biznes-gov-pl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dane-biznes-gov-pl-authentication.yml
- group: design
  href: https://artifacts.apis.io/dane-biznes-gov-pl/errors/dane-biznes-gov-pl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dane-biznes-gov-pl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dane-biznes-gov-pl/conformance/dane-biznes-gov-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dane-biznes-gov-pl-conformance.yml
- group: other
  href: https://artifacts.apis.io/dane-biznes-gov-pl/hosts/dane-biznes-gov-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dane-biznes-gov-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/dane-biznes-gov-pl/vendors/dane-biznes-gov-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dane-biznes-gov-pl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dane-biznes-gov-pl/security/dane-biznes-gov-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dane-biznes-gov-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dane.biznes.gov.pl
- group: docs
  title: ''
  type: Documentation
  url: https://akademia.biznes.gov.pl/hurtownia-danych-instrukcje-i-dokumentacja/
- group: operate
  title: ''
  type: Support
  url: https://www.biznes.gov.pl/pl/centrum-pomocy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biznes.gov.pl/pl/polityka-prywatnosci
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biznes.gov.pl/pl/uwagi-prawne
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/biznes-gov-pl/
created: '2026-11-11'
description: Hurtownia danych CEIDG i Biznes.gov.pl is the Polish government data warehouse for the Centralna Ewidencja i Informacja o Działalności Gospodarczej (CEIDG, the Central Registration and Information on Business), run on the Biznes.gov.pl portal supervised by the Ministerstwo Rozwoju i Technologii. Registered users download data, statistics and reports on sole traders registered in CEIDG, and integrators query the read-only REST API v3 (firmy, firma, raporty, zmiana) with a JWT Bearer token, limited to 1000 requests per 60 minutes. Biznes.gov.pl also publishes an informational OpenAPI for the Firma Bezpieczna Cyfrowo (FBC) services.
image: https://www.biznes.gov.pl/static_common/dist/img/og_image_pl.jpg
json_schemas:
- name: FbcServiceDetailsDto
  property_count: 7
  slug: dane-biznes-gov-pl-fbc-service-details-dto
- name: FbcServiceOnListDto
  property_count: 6
  slug: dane-biznes-gov-pl-fbc-service-on-list-dto
- name: FirmaResponse
  property_count: 2
  slug: dane-biznes-gov-pl-firma-response
- name: FirmyResponse
  property_count: 4
  slug: dane-biznes-gov-pl-firmy-response
- name: GetRdrInfoResponse
  property_count: 10
  slug: dane-biznes-gov-pl-get-rdr-info-response
- name: RaportyResponse
  property_count: 2
  slug: dane-biznes-gov-pl-raporty-response
- name: ZmianaResponse
  property_count: 4
  slug: dane-biznes-gov-pl-zmiana-response
jsonld:
- class_count: 37
  name: Dane Biznes Gov Pl Context
  property_count: 134
  slug: dane-biznes-gov-pl-context
layout: provider
modified: '2026-11-11'
name: Hurtownia danych CEIDG i Biznes.gov.pl
nav: Providers
network: true
overview: 'Hurtownia danych CEIDG i Biznes.gov.pl publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Public Fbc Service Descriptions Controller API and Resource API. Tagged areas include Government, Business Registry, Open Data, Poland, and Companies.


  The Hurtownia danych CEIDG i Biznes.gov.pl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hurtownia danych CEIDG i Biznes.gov.pl''s developer surface includes changelog, sandbox, authentication, documentation, support, and 17 more developer resources.'
plans:
- name: Hurtownia danych CEIDG i Biznes.gov.pl Plans Pricing
  plan_count: 0
  slug: dane-biznes-gov-pl-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Hurtownia danych CEIDG i Biznes.gov.pl Rate Limits
  slug: dane-biznes-gov-pl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Hurtownia danych CEIDG i Biznes.gov.pl API Rules
  rule_count: 31
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 2
  slug: dane-biznes-gov-pl-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 13.3
      score: 20.9
      weight: 0.15
    base: 39.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.19
  coverage:
    artifact_dirs: 24
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 33.3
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
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Hurtownia danych CEIDG i Biznes.gov.pl Authentication
  slug: dane-biznes-gov-pl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hurtownia danych CEIDG i Biznes.gov.pl Domain Security
  slug: dane-biznes-gov-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dane-biznes-gov-pl
tags:
- Government
- Business Registry
- Open Data
- Poland
- Companies
- Public Sector
website: https://dane.biznes.gov.pl
---
