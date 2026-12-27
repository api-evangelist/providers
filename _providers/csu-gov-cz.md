---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Czech Statistical Office (CZSO) Agentic Access
  operation_count: 67
  slug: csu-gov-cz-agentic-access
  summary_line: 67 operations · 9 acting
api_count: 2
apis:
- description: Geostatistical reporting service on geodata.csu.gov.cz; access is granted on request to the CZSO (contact georeporty@csu.gov.cz).
  name: GeoReports API (Georeporty)
  slug: georeports-api-georeporty
- baseURL: https://data.csu.gov.cz/api/katalog/v1
  baseurl_source: declared
  description: Konfigurační parametry a soubory systému UDV
  name: Czech Statistical Office (CZSO) Administrace API
  slug: csu-gov-cz-administrace-api
- baseURL: https://data.csu.gov.cz/api/dotaz/v1
  baseurl_source: declared
  description: Vrací aktuální obsah dat předdefinovaných a ad-hoc výběrů z datových sad
  name: Czech Statistical Office (CZSO) Data API
  slug: csu-gov-cz-data-api
- baseURL: https://data.csu.gov.cz/api/katalog/v1
  baseurl_source: declared
  description: Varianty dimenzí a jejich položky
  name: Czech Statistical Office (CZSO) Dimenze API
  slug: csu-gov-cz-dimenze-api
- baseURL: https://data.csu.gov.cz/api/katalog/v1
  baseurl_source: declared
  description: Hierarchický katalog datových sad
  name: Czech Statistical Office (CZSO) Katalog API
  slug: csu-gov-cz-katalog-api
- baseURL: https://data.csu.gov.cz/api/dotaz/v1
  baseurl_source: declared
  description: Vrací informace o rozsahu a časech zveřejnění aktuálního a historického obsahu datových sad
  name: Czech Statistical Office (CZSO) Metadata API
  slug: csu-gov-cz-metadata-api
- baseURL: https://data.csu.gov.cz/api/katalog/v1
  baseurl_source: declared
  description: Datové sady a jejich verze
  name: Czech Statistical Office (CZSO) Sady API
  slug: csu-gov-cz-sady-api
- baseURL: https://data.csu.gov.cz/api/katalog/v1
  baseurl_source: declared
  description: Ukazatele použité v datových sadách
  name: Czech Statistical Office (CZSO) Ukazatele API
  slug: csu-gov-cz-ukazatele-api
- baseURL: https://data.csu.gov.cz/api/dotaz/v1
  baseurl_source: declared
  description: Vrací informaci o předpokládaném rozsahu výsledku dotazu a možnosti stažení dat v jednotlivých formátech s ohledem na poskytovatelem stanovené limity.
  name: Czech Statistical Office (CZSO) Velikosti API
  slug: csu-gov-cz-velikosti-api
- baseURL: https://data.csu.gov.cz/api/katalog/v1
  baseurl_source: declared
  description: Předdefinované výběry (tabulky) z datových sad
  name: Czech Statistical Office (CZSO) Vybery API
  slug: csu-gov-cz-vybery-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/csu-gov-cz/capabilities/csu-gov-cz-capability-edges.yml
  title: Czech Statistical Office (CZSO) Business Capability Map
  type: CapabilityMap
  url: capabilities/csu-gov-cz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/csu-gov-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/csu-gov-cz/agentic-access/csu-gov-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/csu-gov-cz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/csu-gov-cz/rules/csu-gov-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/csu-gov-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/csu-gov-cz/json-ld/csu-gov-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/csu-gov-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/csu-gov-cz/vocabulary/csu-gov-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/csu-gov-cz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/csu-gov-cz/data-model/csu-gov-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/csu-gov-cz-data-model.yml
- group: design
  href: https://artifacts.apis.io/csu-gov-cz/conventions/csu-gov-cz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/csu-gov-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/csu-gov-cz/errors/csu-gov-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/csu-gov-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/csu-gov-cz/conformance/csu-gov-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/csu-gov-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/csu-gov-cz/well-known/csu-gov-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/csu-gov-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/csu-gov-cz/hosts/csu-gov-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/csu-gov-cz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/csu-gov-cz/security/csu-gov-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/csu-gov-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://csu.gov.cz
- group: docs
  title: ''
  type: Documentation
  url: https://csu.gov.cz/zakladni-informace-pro-pouziti-api-datastatu
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.csu.gov.cz
- group: company
  title: ''
  type: Blog
  url: https://csu.gov.cz/aktuality
- group: operate
  title: ''
  type: Support
  url: https://csu.gov.cz/kontakty_statistika
- group: commercial
  title: ''
  type: TermsOfService
  url: https://csu.gov.cz/podminky_pro_vyuzivani_a_dalsi_zverejnovani_statistickych_udaju_csu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://csu.gov.cz/ochrana-osobnich-udaju-gdpr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/czstatistika
- group: other
  title: ''
  type: X
  url: https://x.com/czstatistika
created: '2026-11-11'
description: 'The Czech Statistical Office (Český statistický úřad, ČSÚ) is the central state administration body of the Czech Republic for official statistics. Its DataStat platform at data.csu.gov.cz exposes two public, unauthenticated REST APIs published with their own OpenAPI documents: the Katalog UDV catalogue API (datasets, dimensions, indicators and predefined views) and the Datový obsah UDV query API, which returns dataset and view data as JSON-stat, CSV, HTML or XLSX. A separate GeoReports (Georeporty) API on geodata.csu.gov.cz is available on request.'
image: https://csu.gov.cz/resources/statistika/images/og-image-default-cz-jvs.png
json_schemas:
- name: GetDatasetTimeDimRange200ResponseInner
  property_count: 4
  slug: csu-gov-cz-get-dataset-time-dim-range200-response-inner
- name: HodnotaInformace
  property_count: 9
  slug: csu-gov-cz-hodnota-informace
- name: ObsahVyberu
  property_count: 8
  slug: csu-gov-cz-obsah-vyberu
- name: PolozkaVariantyDimenzeDetail
  property_count: 31
  slug: csu-gov-cz-polozka-varianty-dimenze-detail
- name: PolozkaVariantyDimenze
  property_count: 32
  slug: csu-gov-cz-polozka-varianty-dimenze
- name: SadaDetail
  property_count: 22
  slug: csu-gov-cz-sada-detail
- name: SadaInformace
  property_count: 9
  slug: csu-gov-cz-sada-informace
- name: UkazatelDto
  property_count: 18
  slug: csu-gov-cz-ukazatel-dto
- name: VariantaDimenzeDetail
  property_count: 17
  slug: csu-gov-cz-varianta-dimenze-detail
- name: VariantaDimenze
  property_count: 18
  slug: csu-gov-cz-varianta-dimenze
- name: VelikostiVystupu
  property_count: 3
  slug: csu-gov-cz-velikosti-vystupu
- name: VyberInformace
  property_count: 10
  slug: csu-gov-cz-vyber-informace
jsonld:
- class_count: 120
  name: Csu Gov Cz Context
  property_count: 291
  slug: csu-gov-cz-context
layout: provider
modified: '2026-11-11'
name: Czech Statistical Office (CZSO)
nav: Providers
network: true
overview: 'Czech Statistical Office (CZSO) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Administrace API, Data API, Dimenze API, and 7 more. Tagged areas include Government, Statistics, Open Data, Czech Republic, and JSON-stat.


  The Czech Statistical Office (CZSO) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Czech Statistical Office (CZSO)''s developer surface includes documentation, engineering blog, support, and 19 more developer resources.'
plans:
- name: Czech Statistical Office (CZSO) Plans Pricing
  plan_count: 0
  slug: csu-gov-cz-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Czech Statistical Office (CZSO) Rate Limits
  slug: csu-gov-cz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Czech Statistical Office (CZSO) API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 9
  slug: csu-gov-cz-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 13.3
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 0.0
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
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Czech Statistical Office (CZSO) Authentication
  slug: csu-gov-cz-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Czech Statistical Office (CZSO) Domain Security
  slug: csu-gov-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: csu-gov-cz-fetch-dataset-data
  slug: csu-gov-cz-fetch-dataset-data
  url: https://artifacts.apis.io/csu-gov-cz/skills/csu-gov-cz-fetch-dataset-data.md
slug: csu-gov-cz
tags:
- Government
- Statistics
- Open Data
- Czech Republic
- JSON-stat
- Public Sector
website: https://csu.gov.cz
---
