---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Eurostat Agentic Access
  operation_count: 30
  slug: eurostat-agentic-access
  summary_line: 30 operations
api_count: 1
apis:
- description: The primary REST API for accessing Eurostat datasets in JSON-stat 2.0 format. Supports filtering by geography, time period, and any dataset dimension. Returns synchronous or asynchronous responses dep
  name: Eurostat Statistics API
  slug: eurostat-statistics-api
- description: SDMX 3.0-compliant web service providing access to Eurostat datasets, dataflows, data structure definitions, and codelists. Supports SDMX-ML 3.0 and 2.1, SDMX-CSV 2.0 and 1.0, TSV, and JSON-stat forma
  name: Eurostat SDMX 3.0 API
  slug: eurostat-sdmx-30-api
- description: Asynchronous dissemination API for large dataset extractions between 500,000 and 5,000,000 cells. Clients submit a request, receive a unique key, poll for status, and download results when available.
  name: Eurostat Asynchronous API
  slug: eurostat-asynchronous-api
- description: API for discovering all publicly available Eurostat datasets, browsing the navigation tree, and retrieving dataset metadata before querying.
  name: Eurostat Catalogue API
  slug: eurostat-catalogue-api
- baseURL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/
  baseurl_source: declared
  description: asynchronous processing
  name: Eurostat Async API
  phrasing_intents:
  - id: getAsyncStatus
    intent: Check an asynchronous request's status
    question: Has my long-running Eurostat request finished yet?
  - id: getAsyncData
    intent: Download data from an asynchronous request
    question: How do I download the data from an asynchronous request?
  phrasing_ops: 2
  slug: eurostat-async-api
- baseURL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/
  baseurl_source: declared
  description: The Catalogue queries API from Eurostat — 7 operation(s) for catalogue queries.
  name: Eurostat Catalogue queries API
  phrasing_intents:
  - id: getCatalogueDcatByAgencyID
    intent: Get an RDF dataset catalogue for an agency
    question: Can I get a dataset catalogue for a specific agency in RDF format?
  - id: getCatalogueDcatByAgencyIDByExtractionType
    intent: Get an agency's dataset catalogue as RDF
    question: What is the catalogue of datasets maintained by a given agency in RDF format?
  - id: getCatalogueMetabaseTxtGz
    intent: Download the Metabase catalogue
    question: Where is the Metabase that defines all datasets?
  - id: getCatalogueRssByLanguageStatisticsUpdateRss
    intent: Get a statistics update feed
    question: Can I subscribe to statistics updates in my language?
  - id: getCatalogueTocTableOfContentXsd
    intent: Get the XML Schema for the Table of Content
    question: What does the XML Schema for the Table of Content look like?
  - id: getCatalogueTocTxt
    intent: Get the Table of Content text
    question: Can I read the Table of Content in text format?
  - id: getCatalogueTocXml
    intent: Get the Table of Content XML for all languages
    question: How do I get the Table of Content in XML for every language?
  phrasing_ops: 7
  slug: eurostat-catalogue-queries-api
- baseURL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/
  baseurl_source: declared
  description: The SDMX 2.1 Data queries API from Eurostat — 1 operation(s) for sdmx 2.1 data queries.
  name: Eurostat SDMX 2.1 Data queries API
  phrasing_intents:
  - id: getSdmx21DataByFlowByKey
    intent: Get data for a statistical flow
    question: How do I get exchange rate data for a given period?
  phrasing_ops: 1
  slug: eurostat-sdmx-2-1-data-queries-api
- baseURL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/
  baseurl_source: declared
  description: The SDMX 2.1 Navigation Structure queries API from Eurostat — 2 operation(s) for sdmx 2.1 navigation structure queries.
  name: Eurostat SDMX 2.1 Navigation Structure queries API
  phrasing_intents:
  - id: getSdmx21CategoryschemeByAgencyIDByResourceIDByVersion
    intent: Get a category scheme
    question: How do I read the categories used to classify a dataset?
  - id: getSdmx21CategorisationByAgencyIDByResourceIDByVersion
    intent: Get a categorisation
    question: How do I read how a dataset is categorised?
  phrasing_ops: 2
  slug: eurostat-sdmx-2-1-navigation-structure-queries-api
- baseURL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/
  baseurl_source: declared
  description: The SDMX 2.1 Structure queries API from Eurostat — 5 operation(s) for sdmx 2.1 structure queries.
  name: Eurostat SDMX 2.1 Structure queries API
  phrasing_intents:
  - id: getSdmx21DataflowByAgencyIDByResourceIDByVersion
    intent: Get a dataflow definition
    question: What does a particular dataflow definition contain?
  - id: getSdmx21ContentconstraintByAgencyIDByResourceIDByVersion
    intent: Get a content constraint
    question: What content constraints apply to a dataflow?
  - id: getSdmx21DatastructureByAgencyIDByResourceIDByVersion
    intent: Get a data structure
    question: What dimensions and attributes make up a data structure?
  - id: getSdmx21ConceptschemeByAgencyIDByResourceIDByVersion
    intent: Get a concept scheme
    question: What concepts are defined in a concept scheme?
  - id: getSdmx21CodelistByAgencyIDByResourceIDByVersion
    intent: Get a code list
    question: What codes are in a codelist?
  phrasing_ops: 5
  slug: eurostat-sdmx-2-1-structure-queries-api
- baseURL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/
  baseurl_source: declared
  description: The SDMX 3.0 Data queries API from Eurostat — 2 operation(s) for sdmx 3.0 data queries.
  name: Eurostat SDMX 3.0 Data queries API
  phrasing_intents:
  - id: getSdmx30DataDataflowByAgencyIDByResourceIDByVersion
    intent: Get data from a dataflow
    question: How do I pull data from an SDMX dataflow?
  - id: getSdmx30DataDataflowByAgencyIDByResourceIDByVersionByKey
    intent: Get a series from a dataflow
    question: How do I get one time series from a dataflow?
  phrasing_ops: 2
  slug: eurostat-sdmx-3-0-data-queries-api
- baseURL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/
  baseurl_source: declared
  description: The SDMX 3.0 Structure queries API from Eurostat — 10 operation(s) for sdmx 3.0 structure queries.
  name: Eurostat SDMX 3.0 Structure queries API
  phrasing_intents:
  - id: getSdmx30StructureDataflowByAgencyIDByResourceID
    intent: Get a dataflow's structure
    question: What does the dataflow structure look like for a dataset?
  - id: getSdmx30StructureDataflowByAgencyIDByResourceIDByVersion
    intent: Get a dataflow's structure at a version
    question: Can I fetch an older version of a dataflow's structure?
  - id: getSdmx30StructureDataconstraintByAgencyIDByResourceID
    intent: Get a data constraint's structure
    question: What does the data constraint structure look like for a dataset?
  - id: getSdmx30StructureDataconstraintByAgencyIDByResourceIDByVersion
    intent: Get a data constraint's structure at a version
    question: Can I fetch an older version of a data constraint's structure?
  - id: getSdmx30StructureDatastructureByAgencyIDByResourceID
    intent: Get a dataset's data structure
    question: What dimensions and attributes make up a dataset's data structure?
  - id: getSdmx30StructureDatastructureByAgencyIDByResourceIDByVersion
    intent: Get a specific version of a dataset's data structure
    question: Can I fetch a particular version of a dataset's structure instead of the latest?
  - id: getSdmx30StructureConceptschemeByAgencyIDByResourceID
    intent: Get a concept scheme's structure
    question: What does the concept scheme structure look like?
  - id: getSdmx30StructureConceptschemeByAgencyIDByResourceIDByVersion
    intent: Get a concept scheme's structure at a version
    question: Can I fetch an older version of a concept scheme's structure?
  phrasing_ops: 10
  slug: eurostat-sdmx-3-0-structure-queries-api
- baseURL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/
  baseurl_source: declared
  description: The Statistics data queries API from Eurostat — 1 operation(s) for statistics data queries.
  name: Eurostat Statistics data queries API
  phrasing_intents:
  - id: getStatistics10DataByDatasetCode
    intent: Query data from a statistics dataset
    question: How do I pull time series data from an Eurostat statistics dataset?
  phrasing_ops: 1
  slug: eurostat-statistics-data-queries-api
artifact_total: 29
collections:
- collection_type: open
  name: Eurostat SDMX RESTful Async API
  slug: open-eurostat-async-api
- collection_type: open
  name: Eurostat SDMX RESTful Async Catalogue queries API
  slug: open-eurostat-catalogue-queries-api
- collection_type: open
  name: Eurostat SDMX RESTful Async SDMX 2.1 Data queries API
  slug: open-eurostat-sdmx-2-1-data-queries-api
- collection_type: open
  name: Eurostat SDMX RESTful Async SDMX 2.1 Navigation Structure queries API
  slug: open-eurostat-sdmx-2-1-navigation-structure-queries-api
- collection_type: open
  name: Eurostat SDMX RESTful Async SDMX 2.1 Structure queries API
  slug: open-eurostat-sdmx-2-1-structure-queries-api
- collection_type: open
  name: Eurostat SDMX RESTful Async SDMX 3.0 Data queries API
  slug: open-eurostat-sdmx-3-0-data-queries-api
- collection_type: open
  name: Eurostat SDMX RESTful Async SDMX 3.0 Structure queries API
  slug: open-eurostat-sdmx-3-0-structure-queries-api
- collection_type: open
  name: Eurostat SDMX RESTful Async Statistics data queries API
  slug: open-eurostat-statistics-data-queries-api
common:
- group: design
  href: https://artifacts.apis.io/eurostat/rules/eurostat-rules.yml
  title: ''
  type: Spectral
  url: rules/eurostat-rules.yml
- group: design
  href: https://artifacts.apis.io/eurostat/rules/eurostat-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/eurostat-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/eurostat/vocabulary/eurostat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eurostat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eurostat/errors/eurostat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eurostat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eurostat/conformance/eurostat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eurostat-conformance.yml
- group: other
  href: https://artifacts.apis.io/eurostat/overlays/eurostat-async-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eurostat-async-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eurostat/hosts/eurostat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eurostat-hosts.yml
- group: other
  href: https://artifacts.apis.io/eurostat/vendors/eurostat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eurostat-vendors.yml
- group: build
  href: https://artifacts.apis.io/eurostat/packages/eurostat-packages.yml
  title: ''
  type: SDKs
  url: packages/eurostat-packages.yml
- group: build
  href: https://artifacts.apis.io/eurostat/packages/eurostat-packages.yml
  title: ''
  type: Packages
  url: packages/eurostat-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commission.europa.eu/privacy-policy-websites-managed-european-commission_en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commission.europa.eu/legal-notice_en
- group: operate
  title: ''
  type: Support
  url: https://ec.europa.eu/eurostat/help
- group: company
  title: ''
  type: Newsroom
  url: https://ec.europa.eu/eurostat/news
- group: agent
  href: https://artifacts.apis.io/eurostat/agentic-access/eurostat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eurostat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eurostat/security/eurostat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eurostat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ec.europa.eu/eurostat
- group: docs
  title: ''
  type: Documentation
  url: https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access/api-introduction
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/eurostat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eurostat/
- group: company
  title: ''
  type: Blog
  url: https://ec.europa.eu/eurostat/news/news-articles
- group: commercial
  title: ''
  type: Pricing
  url: https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access/api-introduction
- group: operate
  title: ''
  type: StatusPage
  url: https://ec.europa.eu/eurostat/help/maintenance-information
- group: other
  title: ''
  type: X
  url: https://x.com/EU_Eurostat
- group: commercial
  href: https://artifacts.apis.io/eurostat/plans/eurostat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eurostat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eurostat/rate-limits/eurostat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eurostat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eurostat/finops/eurostat-finops.yml
  title: ''
  type: FinOps
  url: finops/eurostat-finops.yml
- group: operate
  title: ''
  type: FAQ
  url: https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access/api-faq
created: '2026-06-13'
description: Eurostat is the statistical office of the European Union, providing free and open REST APIs for programmatic access to European statistical data covering demographics, economy, trade, agriculture, transport, environment, and dozens of other indicators across EU member states and regions.
examples:
- key_count: 3
  name: Eurostat Statistics Api Example
  slug: eurostat-statistics-api-example
finops:
- has_sources: false
  method: generated
  name: Eurostat Finops
  primary_unit: ''
  service_category: ''
  slug: eurostat-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eurostat.png
json_schemas:
- name: Eurostat Data Query Parameters
  property_count: 6
  slug: eurostat-data-query
layout: provider
modified: '2026-06-13'
name: Eurostat
nav: Providers
network: true
overview: 'Eurostat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Async API, Catalogue queries API, SDMX 2.1 Data queries API, and 9 more. Tagged areas include Statistics, European Union, Open Data, Demographics, and Economy.


  The Eurostat catalog on APIs.io includes 2 Spectral governance rulesets.


  Eurostat''s developer surface includes support, documentation, engineering blog, pricing, FAQ, and 23 more developer resources.'
plans:
- name: Eurostat Plans Pricing
  plan_count: 1
  slug: eurostat-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Eurostat Rate Limits
  slug: eurostat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Eurostat — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: eurostat-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Eurostat API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: eurostat-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 13.3
      score: 15.4
      weight: 0.15
    base: 38.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 52.2
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/eurostat/eurostat-2026-06-20T180900.png
security:
- kind: domain-security
  name: Eurostat Domain Security
  slug: eurostat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: eurostat
tags:
- Statistics
- European Union
- Open Data
- Demographics
- Economy
- Trade
- Agriculture
- Transport
- Environment
- SDMX
- Government Data
website: https://ec.europa.eu/eurostat
---
