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
- description: Documentation for the Web Service API used by MuseumPlus and related products.
  name: MuseumPlus API
  slug: museumplus-api
- description: 'zetcom Informatikdienstleistungs AG API as documented publicly: 87 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: zetcom Informatikdienstleistungs AG API
  slug: zetcom-api
artifact_total: 11
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zetcom.com/fr/mentions-legales-fr/
- group: design
  href: https://artifacts.apis.io/zetcom/rules/zetcom-rules.yml
  title: ''
  type: Spectral
  url: rules/zetcom-rules.yml
- group: design
  href: https://artifacts.apis.io/zetcom/json-ld/zetcom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zetcom-context.jsonld
- group: design
  href: https://artifacts.apis.io/zetcom/vocabulary/zetcom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zetcom-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zetcom/data-model/zetcom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zetcom-data-model.yml
- group: design
  href: https://artifacts.apis.io/zetcom/conformance/zetcom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zetcom-conformance.yml
- group: other
  href: https://artifacts.apis.io/zetcom/hosts/zetcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zetcom-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zetcom.com/
- group: auth
  href: https://artifacts.apis.io/zetcom/security/zetcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zetcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zetcom.com/
- group: other
  title: ''
  type: Imprint
  url: https://www.zetcom.com/impressum_de/
- group: operate
  title: ''
  type: Contact
  url: https://www.zetcom.com/kontakt_de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zetcom.com/datenschutz/
coverage:
  checked: '2026-11-16'
  detail: Documentation is HTML pages without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.zetcom.com/framework-public/ws/ws-api-examples.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: zetcom Informatikdienstleistungs AG provides collection management software solutions such as MuseumPlus, eMuseumPlus, ArtPlus and other specialized products for museums, archives, foundations, associations and environmental agencies. Based in Bern, Switzerland, the company serves over 2,500 institutions worldwide, offering modular, scalable, web‑based platforms for managing collections, exhibitions, research data and environmental protection tasks.
image: https://www.zetcom.com/wp-content/uploads/2021/03/Zetcom-social.jpg
json_schemas:
- name: GetRiaWsApplicationSessionlogActiveResponse
  property_count: 1
  slug: zetcom-get-ria-ws-application-sessionlog-active-response
- name: GetRiaWsApplicationSessionlogFinishedResponse
  property_count: 1
  slug: zetcom-get-ria-ws-application-sessionlog-finished-response
- name: GetRiaWsApplicationUpdatelogSearchResponse
  property_count: 1
  slug: zetcom-get-ria-ws-application-updatelog-search-response
- name: PostRiaWsApplicationModuleModuleSearchSavedqueryIdRequest
  property_count: 1
  slug: zetcom-post-ria-ws-application-module-module-search-savedquery-id-request
- name: PostRiaWsApplicationVocabularyInstancesInstancenameNodeclass
  property_count: 1
  slug: zetcom-post-ria-ws-application-vocabulary-instances-instancename-nodeclass
- name: PostRiaWsApplicationVocabularyInstancesInstancenameTermclass
  property_count: 1
  slug: zetcom-post-ria-ws-application-vocabulary-instances-instancename-termclass
jsonld:
- class_count: 47
  name: Zetcom Context
  property_count: 20
  slug: zetcom-context
layout: provider
modified: '2026-11-16'
name: zetcom Informatikdienstleistungs AG
nav: Providers
network: true
overview: 'zetcom Informatikdienstleistungs AG is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Collection Management and Museum Software.


  The zetcom Informatikdienstleistungs AG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  zetcom Informatikdienstleistungs AG''s developer surface includes documentation and 12 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: zetcom Informatikdienstleistungs AG API Rules
  rule_count: 37
  severity_counts:
    error: 30
    hint: 0
    info: 4
    warn: 3
  slug: zetcom-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 19.8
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: zetcom Informatikdienstleistungs AG Domain Security
  slug: zetcom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zetcom
tags:
- Collection Management
- Museum Software
website: https://zetcom.com/
---
