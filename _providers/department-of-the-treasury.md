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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Department of the Treasury Agentic Access
  operation_count: 24
  slug: department-of-the-treasury-agentic-access
  summary_line: 24 operations
api_count: 3
apis:
- description: Public reference data on marketable Treasury securities (auctions, results, security details) published via TreasuryDirect.
  name: TreasuryDirect Securities API
  slug: treasury-direct-api
- description: Federal Service for Award Management (SAM) entity registration, exclusions, and assistance-listings data published via api.data.gov.
  name: SAM.gov Entity Management API
  slug: sam-entity-management-api
- description: The Internal Revenue Service exposes select public datasets and tools through download endpoints, including Tax-Exempt Organization Search.
  name: IRS Public APIs
  slug: irs-public-apis
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  description: Treasury securities auctions data
  name: Department of the Treasury Auctions API
  phrasing_intents:
  - id: getSecuritiesSales
    intent: List securities auctions and sales
    question: What securities were sold at Treasury auctions yesterday?
  phrasing_ops: 1
  slug: department-of-the-treasury-auctions-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Federal debt-related datasets
  name: Department of the Treasury Debt API
  phrasing_intents:
  - id: getDebtToPenny
    intent: Get the public debt to the penny
    question: How much is the U.S. public debt today, to the penny?
  phrasing_ops: 1
  slug: department-of-the-treasury-debt-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Foreign currency exchange rates
  name: Department of the Treasury Exchange Rates API
  phrasing_intents:
  - id: getRatesOfExchange
    intent: Get Treasury reporting rates of exchange
    question: What is the daily Treasury reporting rate of exchange for a currency?
  phrasing_ops: 1
  slug: department-of-the-treasury-exchange-rates-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Average interest rates and yield curves
  name: Department of the Treasury Interest Rates API
  phrasing_intents:
  - id: getAverageInterestRates
    intent: Get average interest rates on Treasury securities
    question: What are the average interest rates on U.S. Treasury securities?
  phrasing_ops: 1
  slug: department-of-the-treasury-interest-rates-api
- baseURL: https://sanctionslistservice.ofac.treas.gov/api
  baseurl_source: contract
  description: SDN and Consolidated Sanctions list downloads
  name: Department of the Treasury Sanctions Lists API
  phrasing_intents:
  - id: getSdnList
    intent: Download the SDN list
    question: Where can I download the Specially Designated Nationals list?
  - id: getConsolidatedList
    intent: Download the consolidated sanctions list
    question: Where can I download the consolidated sanctions list?
  phrasing_ops: 2
  slug: department-of-the-treasury-sanctions-lists-api
- baseURL: https://sanctionslistservice.ofac.treas.gov/api
  baseurl_source: contract
  description: Structured search across the SDN and Consolidated lists
  name: Department of the Treasury Search API
  phrasing_intents:
  - id: searchSanctions
    intent: Search the sanctions lists
    question: Is a company or individual on the OFAC sanctions list?
  phrasing_ops: 1
  slug: department-of-the-treasury-search-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  description: Federal spending datasets
  name: Department of the Treasury Spending API
  phrasing_intents:
  - id: getMSPD
    intent: Get the Monthly Statement of the Public Debt
    question: What is the U.S. public debt according to the Monthly Statement of the Public Debt?
  phrasing_ops: 1
  slug: department-of-the-treasury-spending-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Daily and monthly Treasury statements
  name: Department of the Treasury Operations API
  phrasing_intents:
  - id: getOperatingCashBalance
    intent: Get the daily operating cash balance
    question: What is the U.S. Treasury's daily operating cash balance?
  - id: getMonthlyTreasuryStatementTable1
    intent: Get the monthly Treasury statement Table 1
    question: What were the total receipts, outlays and surplus or deficit for a month?
  phrasing_ops: 2
  slug: department-of-the-treasury-treasury-operations-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  description: Entity Management Controller
  name: Department of the Treasury Entity Management Controller API
  phrasing_intents:
  - id: getEntityManagementDataUsingGET
    intent: Search entity management records
    question: How do I find a vendor's entity record by UEI or CAGE code?
  - id: getEntityManagementDataUsingPOST
    intent: Search entity management records with a POST body
    question: Can I send a complex entity search as a POST body instead of query parameters?
  phrasing_ops: 2
  slug: department-of-the-treasury-entity-management-controller-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  description: Entity Management Controller V 2
  name: Department of the Treasury Entity Management Controller V 2 API
  phrasing_intents:
  - id: getEntityManagementDataUsingGET_1
    intent: Search entity records by name or ID
    question: Can I find an entity by its legal name or UEI?
  - id: getEntityManagementDataUsingPOST_1
    intent: Search entity records with a POST body
    question: Can I send a search body to find entities by UEI or DUNS?
  phrasing_ops: 2
  slug: department-of-the-treasury-entity-management-controller-v-2-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  description: Entity Management Controller V 3
  name: Department of the Treasury Entity Management Controller V 3 API
  phrasing_intents:
  - id: getFileFromS3UsingGET
    intent: Download the entity information file
    question: Can I download the entity information file using a GET request?
  - id: getFileFromS3UsingPOST
    intent: Download the entity information file
    question: Can I POST a request to download the entity information file?
  - id: getEntityManagementDataUsingGET_2
    intent: Search entity management records
    question: How do I find an entity by UEI or DODAAC?
  - id: getEntityManagementDataUsingPOST_2
    intent: Search entity management records with a POST body
    question: Can I send a search body to find entity management records?
  phrasing_ops: 4
  slug: department-of-the-treasury-entity-management-controller-v-3-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  description: Entity Management Controller V 4
  name: Department of the Treasury Entity Management Controller V 4 API
  phrasing_intents:
  - id: getFileFromS3UsingGET
    intent: Download the entity file from S3
    question: How do I download the entity information file from S3?
  - id: getFileFromS3UsingPOST
    intent: Download the entity file from S3 via POST
    question: Can I POST a download token to fetch the entity file from S3?
  - id: getEntityManagementDataUsingGET_4
    intent: Search entity management records
    question: How do I find entities by UEI, DUNS or CAGE code?
  - id: getEntityManagementDataUsingPOST_4
    intent: Search entity management records with a POST body
    question: Can I send a search body to find entities by UEI or CAGE code?
  phrasing_ops: 4
  slug: department-of-the-treasury-entity-management-controller-v-4-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  description: Operations pertaining to Entity Management Data
  name: Department of the Treasury Entity Management Extract Controller API
  phrasing_intents:
  - id: getFileFromS3UsingGET_1
    intent: Download the entity information file
    question: How do I download the entity information file from S3?
  - id: getFileFromS3UsingPOST_1
    intent: Post a request to download the entity file
    question: Can I POST a request to download the entity information file?
  phrasing_ops: 2
  slug: department-of-the-treasury-entity-management-extract-controller-api
artifact_total: 38
collections:
- collection_type: open
  name: Treasury Fiscal Data Auctions API
  slug: open-department-of-the-treasury-auctions-api
- collection_type: open
  name: Treasury Fiscal Data Auctions Debt API
  slug: open-department-of-the-treasury-debt-api
- collection_type: open
  name: Treasury Fiscal Data Auctions Exchange Rates API
  slug: open-department-of-the-treasury-exchange-rates-api
- collection_type: open
  name: Treasury Fiscal Data Auctions Interest Rates API
  slug: open-department-of-the-treasury-interest-rates-api
- collection_type: open
  name: Treasury Fiscal Data Auctions Sanctions Lists API
  slug: open-department-of-the-treasury-sanctions-lists-api
- collection_type: open
  name: Treasury Fiscal Data Auctions Search API
  slug: open-department-of-the-treasury-search-api
- collection_type: open
  name: Treasury Fiscal Data Auctions Spending API
  slug: open-department-of-the-treasury-spending-api
- collection_type: open
  name: Treasury Fiscal Data Auctions Treasury Operations API
  slug: open-department-of-the-treasury-treasury-operations-api
- collection_type: open
  name: Treasury Fiscal Data API
  slug: open-fiscal-data-api
- collection_type: open
  name: OFAC Sanctions List Service API
  slug: open-ofac-sdn-api
common:
- group: commercial
  href: https://artifacts.apis.io/department-of-the-treasury/plans/department-of-the-treasury-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/department-of-the-treasury-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/department-of-the-treasury/rate-limits/department-of-the-treasury-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/department-of-the-treasury-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/department-of-the-treasury/finops/department-of-the-treasury-finops.yml
  title: ''
  type: FinOps
  url: finops/department-of-the-treasury-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.treasury.gov/
- group: other
  href: https://artifacts.apis.io/department-of-the-treasury/capabilities/department-of-the-treasury-capability-edges.yml
  title: Department of the Treasury Business Capability Map
  type: CapabilityMap
  url: capabilities/department-of-the-treasury-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/department-of-the-treasury/agentic-access/department-of-the-treasury-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/department-of-the-treasury-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/department-of-the-treasury/security/department-of-the-treasury-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/department-of-the-treasury-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/US-Department-of-the-Treasury
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-treasury
- group: start
  title: ''
  type: Portal
  url: https://home.treasury.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://fiscaldata.treasury.gov/api-documentation/
- group: docs
  title: ''
  type: Reference
  url: https://ofac.treasury.gov/
- group: company
  title: ''
  type: Blog
  url: https://home.treasury.gov/rss.xml
created: '2024-12-03'
description: The U.S. Department of the Treasury manages federal finances, public debt, Treasury securities, U.S. currency production, tax administration, financial sanctions, and economic-statistical reporting. Treasury bureaus publish several public APIs, anchored by the Bureau of the Fiscal Service's Fiscal Data API and the Office of Foreign Assets Control's Sanctions List Service.
examples:
- key_count: 3
  name: Debt To Penny Example
  slug: debt-to-penny-example
- key_count: 9
  name: Sanctioned Entity Example
  slug: sanctioned-entity-example
finops:
- has_sources: true
  method: generated
  name: Department of the Treasury Finops
  primary_unit: request
  service_category: Federal Government / Public Open Data
  slug: department-of-the-treasury-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/department-of-the-treasury.png
json_schemas:
- name: Sanctioned Entity
  property_count: 9
  slug: sanctioned-entity
- name: Debt to the Penny Record
  property_count: 11
  slug: treasury-debt-record
jsonld:
- class_count: 0
  name: Treasury Context
  property_count: 5
  slug: treasury-context
layout: provider
modified: '2026-09-16'
name: Department of the Treasury
nav: Providers
network: true
overview: 'Department of the Treasury publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Auctions API, Debt API, Exchange Rates API, and 13 more. Tagged areas include Federal Government, Finance, Debt, and Sanctions.


  The Department of the Treasury catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Department of the Treasury''s developer surface includes developer portal, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Department of the Treasury Plans Pricing
  plan_count: 1
  slug: department-of-the-treasury-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Department of the Treasury Rate Limits
  slug: department-of-the-treasury-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Department of the Treasury — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: department-of-the-treasury-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Department of the Treasury — treasury rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: treasury-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 31.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 63.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 38.5
      total: 13
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/department-of-the-treasury/department-of-the-treasury-2026-06-20T175925.png
security:
- kind: domain-security
  name: Department of the Treasury Domain Security
  slug: department-of-the-treasury-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: department-of-the-treasury
tags:
- Federal Government
- Finance
- Debt
- Sanctions
website: https://www.treasury.gov/
---
