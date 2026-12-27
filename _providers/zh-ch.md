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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Kanton Zürich Agentic Access
  operation_count: 19
  slug: zh-ch-agentic-access
  summary_line: 19 operations · 4 acting
api_count: 3
apis:
- description: JSON web service of the cantonal open-data metadata catalog (dataset entries with distributions, licences, contact points), published by the Fachstelle OGD as dataset 1461.
  name: Kanton Zürich Metadata Catalog Web Service
  slug: metadata-catalog
- baseURL: https://vdp.zh.ch/pws
  baseurl_source: declared
  conformant_ops: 1
  description: Current MIV collector configuration.
  name: Kanton Zürich Collector configuration API
  slug: zh-ch-collector-configuration-api
- baseURL: https://vdp.zh.ch/pws
  baseurl_source: declared
  conformant_ops: 0
  description: Current MIV collector state.
  name: Kanton Zürich Collector state API
  slug: zh-ch-collector-state-api
- baseURL: https://www.bista.zh.ch/basicapi
  baseurl_source: declared
  description: The Funktional API from Kanton Zürich — 10 operation(s) for funktional.
  name: Kanton Zürich Funktional API
  slug: zh-ch-funktional-api
- baseURL: https://vdp.zh.ch/pws
  baseurl_source: declared
  description: Ongoing and calculated vehicle data and aggregations.
  name: Kanton Zürich Online Data API
  slug: zh-ch-online-data-api
- baseURL: https://www.bista.zh.ch/basicapi
  baseurl_source: declared
  conformant_ops: 0
  description: The Tests API from Kanton Zürich — 2 operation(s) for tests.
  name: Kanton Zürich Tests API
  slug: zh-ch-tests-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/zh-ch/agentic-access/zh-ch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zh-ch-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zh-ch/rules/zh-ch-rules.yml
  title: ''
  type: Spectral
  url: rules/zh-ch-rules.yml
- group: design
  href: https://artifacts.apis.io/zh-ch/json-ld/zh-ch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zh-ch-context.jsonld
- group: design
  href: https://artifacts.apis.io/zh-ch/vocabulary/zh-ch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zh-ch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zh-ch/data-model/zh-ch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zh-ch-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://app.bugbounty.ch/public/engagement/details/43f98579-7afc-400e-a5fa-f64c15e2bb90
- group: design
  href: https://artifacts.apis.io/zh-ch/errors/zh-ch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zh-ch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zh-ch/conformance/zh-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zh-ch-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zh-ch/well-known/zh-ch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zh-ch-security.txt
- group: agent
  href: https://artifacts.apis.io/zh-ch/well-known/zh-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zh-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/zh-ch/hosts/zh-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zh-ch-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zh-ch/authentication/zh-ch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zh-ch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zh-ch/security/zh-ch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zh-ch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zh-ch/security/zh-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zh-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zh.ch
- group: docs
  title: ''
  type: Documentation
  url: https://www.zh.ch/de/politik-staat/statistik-daten.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://datenkatalog.statistik.zh.ch/
- group: company
  title: ''
  type: Newsroom
  url: https://www.zh.ch/de/news-uebersicht.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/statistikZH
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zh.ch/de/nutzungshinweise.html
- group: start
  title: ''
  type: Portal
  url: https://geo.zh.ch/
created: '2026-11-10'
description: 'The Canton of Zurich (Kanton Zürich) is the most populous Swiss canton. Its administration publishes open government data through the Amt für Statistik und Daten metadata catalog (datenkatalog.statistik.zh.ch, ~740 datasets including 22 interfaces), a geoportal (geo.zh.ch), and a small set of public web services with published OpenAPI documents: the Tiefbauamt live traffic-count service (vdp.zh.ch) and the Bildungsstatistik BasicAPI for education data (bista.zh.ch).'
image: https://www.zh.ch/content/dam/zhweb/bilder-dokumente/footer/social-media-links/kantonzuerich.png.zhweb-transform/open-graph-teaser-image-large/kantonzuerich.1792785750348.png
json_schemas:
- name: AggVdp
  property_count: 4
  slug: zh-ch-agg-vdp
- name: CollectorCfg
  property_count: 5
  slug: zh-ch-collector-cfg
- name: CollectorState
  property_count: 4
  slug: zh-ch-collector-state
- name: Heartbeat
  property_count: 1
  slug: zh-ch-heartbeat
- name: VbvData
  property_count: 24
  slug: zh-ch-vbv-data
jsonld:
- class_count: 9
  name: Zh Ch Context
  property_count: 45
  slug: zh-ch-context
layout: provider
modified: '2026-11-10'
name: Kanton Zürich
nav: Providers
network: true
overview: 'Kanton Zürich publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Collector configuration API, Collector state API, Funktional API, and 3 more. Tagged areas include Government, Open Data, Switzerland, Statistics, and Traffic.


  The Kanton Zürich catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kanton Zürich''s developer surface includes authentication, documentation, developer portal, and 18 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 0
  name: Kanton Zürich Rate Limits
  slug: zh-ch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Kanton Zürich API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 3
  slug: zh-ch-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 13.3
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.42
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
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
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kanton Zürich Authentication
  slug: zh-ch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kanton Zürich Domain Security
  slug: zh-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kanton Zürich Vulnerability Disclosure
  slug: zh-ch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zh-ch
tags:
- Government
- Open Data
- Switzerland
- Statistics
- Traffic
- Education
- Geodata
website: https://www.zh.ch
---
