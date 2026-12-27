---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Web of Science APIs Agentic Access
  operation_count: 14
  slug: web-of-science-apis-agentic-access
  summary_line: 14 operations
api_count: 2
apis:
- baseURL: https://api.clarivate.com/api/wos
  baseurl_source: spec
  description: The citations API from Web of Science APIs — 3 operation(s) for citations.
  name: Web of Science APIs Citations API
  slug: web-of-science-apis-citations-api
- baseURL: https://api.clarivate.com/apis/wos-starter/v1
  baseurl_source: spec
  description: The documents API from Web of Science APIs — 2 operation(s) for documents.
  name: Web of Science APIs Documents API
  slug: web-of-science-apis-documents-api
- baseURL: https://api.clarivate.com/apis/wos-starter/v1
  baseurl_source: spec
  description: The journals API from Web of Science APIs — 2 operation(s) for journals.
  name: Web of Science APIs Journals API
  slug: web-of-science-apis-journals-api
- baseURL: https://api.clarivate.com/api/wos
  baseurl_source: spec
  description: The records API from Web of Science APIs — 1 operation(s) for records.
  name: Web of Science APIs Records API
  slug: web-of-science-apis-records-api
- baseURL: https://api.clarivate.com/api/wos
  baseurl_source: spec
  description: The reports API from Web of Science APIs — 2 operation(s) for reports.
  name: Web of Science APIs Reports API
  slug: web-of-science-apis-reports-api
- baseURL: https://api.clarivate.com/api/wos
  baseurl_source: spec
  description: The search API from Web of Science APIs — 3 operation(s) for search.
  name: Web of Science APIs Search API
  slug: web-of-science-apis-search-api
artifact_total: 128
collections:
- collection_type: postman
  name: Web of Science API Expanded citations API
  slug: postman-web-of-science-apis-citations-api
- collection_type: postman
  name: Web of Science API Expanded citations documents API
  slug: postman-web-of-science-apis-documents-api
- collection_type: postman
  name: Web of Science API Expanded citations journals API
  slug: postman-web-of-science-apis-journals-api
- collection_type: postman
  name: Web of Science API Expanded citations records API
  slug: postman-web-of-science-apis-records-api
- collection_type: postman
  name: Web of Science API Expanded citations reports API
  slug: postman-web-of-science-apis-reports-api
- collection_type: postman
  name: Web of Science API Expanded citations search API
  slug: postman-web-of-science-apis-search-api
- collection_type: open
  name: Web of Science API Expanded citations API
  slug: open-web-of-science-apis-citations-api
- collection_type: open
  name: Web of Science API Expanded citations documents API
  slug: open-web-of-science-apis-documents-api
- collection_type: open
  name: Web of Science API Expanded citations journals API
  slug: open-web-of-science-apis-journals-api
- collection_type: open
  name: Web of Science API Expanded citations records API
  slug: open-web-of-science-apis-records-api
- collection_type: open
  name: Web of Science API Expanded citations reports API
  slug: open-web-of-science-apis-reports-api
- collection_type: open
  name: Web of Science API Expanded citations search API
  slug: open-web-of-science-apis-search-api
- collection_type: open
  name: Web of Science API Expanded
  slug: open-web-of-science-expanded
- collection_type: open
  name: Web of Science Starter API
  slug: open-web-of-science-starter
common:
- group: commercial
  href: https://artifacts.apis.io/web-of-science-apis/plans/web-of-science-apis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/web-of-science-apis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/web-of-science-apis/rate-limits/web-of-science-apis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/web-of-science-apis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/web-of-science-apis/finops/web-of-science-apis-finops.yml
  title: ''
  type: FinOps
  url: finops/web-of-science-apis-finops.yml
- group: other
  href: https://artifacts.apis.io/web-of-science-apis/capabilities/web-of-science-apis-capability-edges.yml
  title: Web of Science APIs Business Capability Map
  type: CapabilityMap
  url: capabilities/web-of-science-apis-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/web-of-science-apis/overview
- group: agent
  href: https://artifacts.apis.io/web-of-science-apis/agentic-access/web-of-science-apis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/web-of-science-apis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/web-of-science-apis/security/web-of-science-apis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/web-of-science-apis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/web-of-science-apis/authentication/web-of-science-apis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/web-of-science-apis-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clarivate
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/clarivateacademiagovernment
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clarivate.com/apis/wos-starter
- group: company
  title: ''
  type: Website
  url: https://clarivate.com/products/scientific-and-academic-research/research-discovery-and-referencing/web-of-science/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clarivate.com
- group: operate
  title: ''
  type: Support
  url: https://developer.clarivate.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clarivate.com/legal/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clarivate.com/privacy-statement/
- group: company
  title: ''
  type: Blog
  url: https://clarivate.com/blog/
- group: design
  href: https://artifacts.apis.io/web-of-science-apis/rules/web-of-science-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/web-of-science-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/web-of-science-apis/vocabulary/web-of-science-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/web-of-science-vocabulary.yml
created: '2025-02-06'
description: The Web of Science APIs provide programmatic access to Clarivate's Web of Science databases, the world's leading citation index covering over 21,000 peer-reviewed journals across the sciences, social sciences, and humanities. The API suite includes the Starter API for basic bibliographic metadata and journal discovery, and the Expanded API for advanced search, citation tracking, related records, and bibliometric reporting with h-index and year-by-year citation analysis.
examples:
- key_count: 3
  name: Web Of Science Author Example
  slug: web-of-science-author-example
- key_count: 1
  name: Web Of Science Category Context Example
  slug: web-of-science-category-context-example
- key_count: 2
  name: Web Of Science Category Count Example
  slug: web-of-science-category-count-example
- key_count: 2
  name: Web Of Science Citation Count Example
  slug: web-of-science-citation-count-example
- key_count: 6
  name: Web Of Science Citation Report Example
  slug: web-of-science-citation-report-example
- key_count: 10
  name: Web Of Science Document Example
  slug: web-of-science-document-example
- key_count: 4
  name: Web Of Science Document Identifiers Example
  slug: web-of-science-document-identifiers-example
- key_count: 2
  name: Web Of Science Document Keywords Example
  slug: web-of-science-document-keywords-example
- key_count: 3
  name: Web Of Science Document Links Example
  slug: web-of-science-document-links-example
- key_count: 1
  name: Web Of Science Document Names Example
  slug: web-of-science-document-names-example
- key_count: 4
  name: Web Of Science Document Pages Example
  slug: web-of-science-document-pages-example
- key_count: 8
  name: Web Of Science Document Source Example
  slug: web-of-science-document-source-example
- key_count: 4
  name: Web Of Science Documents Search Response Example
  slug: web-of-science-documents-search-response-example
- key_count: 1
  name: Web Of Science Dynamic Data Example
  slug: web-of-science-dynamic-data-example
- key_count: 2
  name: Web Of Science Error Response Example
  slug: web-of-science-error-response-example
- key_count: 4
  name: Web Of Science Full Record Metadata Example
  slug: web-of-science-full-record-metadata-example
- key_count: 10
  name: Web Of Science Journal Example
  slug: web-of-science-journal-example
- key_count: 4
  name: Web Of Science Journals Search Response Example
  slug: web-of-science-journals-search-response-example
- key_count: 5
  name: Web Of Science Pub Info Example
  slug: web-of-science-pub-info-example
- key_count: 3
  name: Web Of Science Query Result Example
  slug: web-of-science-query-result-example
- key_count: 2
  name: Web Of Science Record Ids Response Example
  slug: web-of-science-record-ids-response-example
- key_count: 5
  name: Web Of Science Record Summary Example
  slug: web-of-science-record-summary-example
- key_count: 1
  name: Web Of Science Records Example
  slug: web-of-science-records-example
- key_count: 7
  name: Web Of Science Search Request Example
  slug: web-of-science-search-request-example
- key_count: 2
  name: Web Of Science Search Response Example
  slug: web-of-science-search-response-example
- key_count: 2
  name: Web Of Science Static Data Example
  slug: web-of-science-static-data-example
- key_count: 2
  name: Web Of Science Time Span Example
  slug: web-of-science-time-span-example
- key_count: 3
  name: Web Of Science Wos Record Example
  slug: web-of-science-wos-record-example
- key_count: 2
  name: Web Of Science Year Count Example
  slug: web-of-science-year-count-example
features:
- description: Search over 100 million records using Web of Science Advanced Query Syntax with 16 searchable field tags including topic, author, DOI, organization, and funding agency.
  name: Advanced Document Search
- description: Track forward citations (articles citing a paper) and backward citations (reference list) to understand the full citation network of any paper.
  name: Citation Tracking
- description: Generate citation reports with h-index, total citations, average citations per item, and year-by-year citation and publication counts.
  name: Bibliometric Reporting
- description: Find research papers related to a given article by identifying records that share cited references.
  name: Related Records Discovery
- description: Retrieve journal information including ISSN, publisher, subject categories, and Journal Citation Reports profile URL.
  name: Journal Metadata
- description: Search across 12 Web of Science databases including Core Collection, MEDLINE, BIOSIS, and Zoological Record.
  name: Multi-Database Search
- description: Access real-time times-cited counts for documents across Web of Science databases for impact assessment.
  name: Times-Cited Counts
finops:
- has_sources: false
  method: generated
  name: Web of Science APIs Finops
  primary_unit: request
  service_category: API
  slug: web-of-science-apis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/web-of-science-apis.png
json_schemas:
- name: Author
  property_count: 3
  slug: web-of-science-author
- name: CategoryContext
  property_count: 1
  slug: web-of-science-category-context
- name: CategoryCount
  property_count: 2
  slug: web-of-science-category-count
- name: CitationCount
  property_count: 2
  slug: web-of-science-citation-count
- name: CitationReport
  property_count: 6
  slug: web-of-science-citation-report
- name: DocumentIdentifiers
  property_count: 4
  slug: web-of-science-document-identifiers
- name: DocumentKeywords
  property_count: 2
  slug: web-of-science-document-keywords
- name: DocumentLinks
  property_count: 3
  slug: web-of-science-document-links
- name: DocumentNames
  property_count: 1
  slug: web-of-science-document-names
- name: DocumentPages
  property_count: 4
  slug: web-of-science-document-pages
- name: Document
  property_count: 10
  slug: web-of-science-document
- name: DocumentSource
  property_count: 8
  slug: web-of-science-document-source
- name: DocumentsSearchResponse
  property_count: 4
  slug: web-of-science-documents-search-response
- name: DynamicData
  property_count: 1
  slug: web-of-science-dynamic-data
- name: ErrorResponse
  property_count: 2
  slug: web-of-science-error-response
- name: FullRecordMetadata
  property_count: 4
  slug: web-of-science-full-record-metadata
- name: Journal
  property_count: 10
  slug: web-of-science-journal
- name: JournalsSearchResponse
  property_count: 4
  slug: web-of-science-journals-search-response
- name: PubInfo
  property_count: 5
  slug: web-of-science-pub-info
- name: QueryResult
  property_count: 3
  slug: web-of-science-query-result
- name: RecordIdsResponse
  property_count: 2
  slug: web-of-science-record-ids-response
- name: RecordSummary
  property_count: 5
  slug: web-of-science-record-summary
- name: Records
  property_count: 1
  slug: web-of-science-records
- name: SearchRequest
  property_count: 7
  slug: web-of-science-search-request
- name: SearchResponse
  property_count: 2
  slug: web-of-science-search-response
- name: StaticData
  property_count: 2
  slug: web-of-science-static-data
- name: TimeSpan
  property_count: 2
  slug: web-of-science-time-span
- name: WosRecord
  property_count: 3
  slug: web-of-science-wos-record
- name: YearCount
  property_count: 2
  slug: web-of-science-year-count
json_structures:
- name: Web Of Science Author Structure
  property_count: 3
  slug: web-of-science-author-structure
- name: Web Of Science Category Context Structure
  property_count: 1
  slug: web-of-science-category-context-structure
- name: Web Of Science Category Count Structure
  property_count: 2
  slug: web-of-science-category-count-structure
- name: Web Of Science Citation Count Structure
  property_count: 2
  slug: web-of-science-citation-count-structure
- name: Web Of Science Citation Report Structure
  property_count: 6
  slug: web-of-science-citation-report-structure
- name: Web Of Science Document Identifiers Structure
  property_count: 4
  slug: web-of-science-document-identifiers-structure
- name: Web Of Science Document Keywords Structure
  property_count: 2
  slug: web-of-science-document-keywords-structure
- name: Web Of Science Document Links Structure
  property_count: 3
  slug: web-of-science-document-links-structure
- name: Web Of Science Document Names Structure
  property_count: 1
  slug: web-of-science-document-names-structure
- name: Web Of Science Document Pages Structure
  property_count: 4
  slug: web-of-science-document-pages-structure
- name: Web Of Science Document Source Structure
  property_count: 8
  slug: web-of-science-document-source-structure
- name: Web Of Science Document Structure
  property_count: 10
  slug: web-of-science-document-structure
- name: Web Of Science Documents Search Response Structure
  property_count: 4
  slug: web-of-science-documents-search-response-structure
- name: Web Of Science Dynamic Data Structure
  property_count: 1
  slug: web-of-science-dynamic-data-structure
- name: Web Of Science Error Response Structure
  property_count: 2
  slug: web-of-science-error-response-structure
- name: Web Of Science Full Record Metadata Structure
  property_count: 4
  slug: web-of-science-full-record-metadata-structure
- name: Web Of Science Journal Structure
  property_count: 10
  slug: web-of-science-journal-structure
- name: Web Of Science Journals Search Response Structure
  property_count: 4
  slug: web-of-science-journals-search-response-structure
- name: Web Of Science Pub Info Structure
  property_count: 5
  slug: web-of-science-pub-info-structure
- name: Web Of Science Query Result Structure
  property_count: 3
  slug: web-of-science-query-result-structure
- name: Web Of Science Record Ids Response Structure
  property_count: 2
  slug: web-of-science-record-ids-response-structure
- name: Web Of Science Record Summary Structure
  property_count: 5
  slug: web-of-science-record-summary-structure
- name: Web Of Science Records Structure
  property_count: 1
  slug: web-of-science-records-structure
- name: Web Of Science Search Request Structure
  property_count: 7
  slug: web-of-science-search-request-structure
- name: Web Of Science Search Response Structure
  property_count: 2
  slug: web-of-science-search-response-structure
- name: Web Of Science Static Data Structure
  property_count: 2
  slug: web-of-science-static-data-structure
- name: Web Of Science Time Span Structure
  property_count: 2
  slug: web-of-science-time-span-structure
- name: Web Of Science Wos Record Structure
  property_count: 3
  slug: web-of-science-wos-record-structure
- name: Web Of Science Year Count Structure
  property_count: 2
  slug: web-of-science-year-count-structure
jsonld:
- class_count: 0
  name: Web Of Science Context
  property_count: 113
  slug: web-of-science-context
layout: provider
modified: '2026-05-19'
name: Web of Science APIs
nav: Providers
network: true
overview: 'Web of Science APIs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Citations API, Documents API, Journals API, and 3 more. Tagged areas include Research, Academic, Bibliometrics, Citations, and Science.


  The Web of Science APIs catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Web of Science APIs'' developer surface includes authentication, documentation, support, engineering blog, and 15 more developer resources.'
plans:
- name: Web of Science APIs Plans Pricing
  plan_count: 3
  slug: web-of-science-apis-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Web of Science APIs Rate Limits
  slug: web-of-science-apis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Web of Science APIs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: web-of-science-apis-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Web of Science APIs API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: web-of-science-apis-spectral-rules
- authorship: unmarked
  effective_rule_count: 22
  extends: []
  name: Web of Science APIs — web of science rules
  rule_count: 22
  severity_counts:
    error: 8
    hint: 0
    info: 7
    warn: 7
  slug: web-of-science-spectral-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 38.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 64.1
    developer_ergonomics: 38.4
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/web-of-science-apis/web-of-science-apis-2026-06-20T201320.png
security:
- kind: authentication
  name: Web of Science APIs Authentication
  slug: web-of-science-apis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Web of Science APIs Domain Security
  slug: web-of-science-apis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: web-of-science-apis
tags:
- Research
- Academic
- Bibliometrics
- Citations
- Science
- Scholarly
use_cases:
- description: Automate systematic literature review by programmatically searching and retrieving bibliographic metadata from Web of Science.
  name: Literature Review Automation
- description: Analyze the impact of publications or researchers using citation counts, h-index, and bibliometric reports.
  name: Research Impact Analysis
- description: Build citation networks by tracing forward and backward citations to map the intellectual lineage of research topics.
  name: Citation Network Analysis
- description: Identify appropriate journals for manuscript submission by searching journal metadata and impact metrics.
  name: Journal Selection
website: https://clarivate.com/products/scientific-and-academic-research/research-discovery-and-referencing/web-of-science/
---
