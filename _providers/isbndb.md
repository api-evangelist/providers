---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ISBNdb Agentic Access
  operation_count: 16
  slug: isbndb-agentic-access
  summary_line: 16 operations
api_count: 3
apis:
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: Book endpoints
  name: ISBNdb Books API
  slug: isbndb-books-api
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: Feed endpoints for incremental sync
  name: ISBNdb Feed API
  slug: isbndb-feed-api
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: Publisher endpoints
  name: ISBNdb Publisher API
  slug: isbndb-publisher-api
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: Legacy search endpoints (deprecated)
  name: ISBNdb Search API
  slug: isbndb-search-api
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: Database statistics
  name: ISBNdb Stats API
  slug: isbndb-stats-api
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: Subject endpoints
  name: ISBNdb Subject API
  slug: isbndb-subject-api
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: The plan behind your API key and how much of today's quota it has spent.
  name: ISBNdb Account API
  slug: isbndb-account-api
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: Author endpoints
  name: ISBNdb Author API
  slug: isbndb-author-api
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: 'Thema, the international book subject scheme maintained by EDItEUR. Every code has a type: `subject` codes say what a book is about, and qualifier codes (`place`, `language`, `time`, `education`, `int'
  name: ISBNdb Thema API
  slug: isbndb-thema-api
artifact_total: 46
collections:
- collection_type: open
  name: ISBNdb API v2 Author API
  slug: open-isbndb-author-api
- collection_type: open
  name: ISBNdb API v2 Books API
  slug: open-isbndb-books-api
- collection_type: open
  name: ISBNdb API v2 Feed API
  slug: open-isbndb-feed-api
- collection_type: open
  name: ISBNdb API v2 Key API
  slug: open-isbndb-key-api
- collection_type: open
  name: ISBNdb API v2 Publisher API
  slug: open-isbndb-publisher-api
- collection_type: open
  name: ISBNdb API v2 Search API
  slug: open-isbndb-search-api
- collection_type: open
  name: ISBNdb API v2 Stats API
  slug: open-isbndb-stats-api
- collection_type: open
  name: ISBNdb API v2 Subject API
  slug: open-isbndb-subject-api
common:
- group: design
  href: https://artifacts.apis.io/isbndb/rules/isbndb-rules.yml
  title: ''
  type: Spectral
  url: rules/isbndb-rules.yml
- group: design
  href: https://artifacts.apis.io/isbndb/rules/isbndb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/isbndb-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/isbndb/json-ld/isbndb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/isbndb-context.jsonld
- group: design
  href: https://artifacts.apis.io/isbndb/vocabulary/isbndb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/isbndb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/isbndb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/isbndb/data-model/isbndb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/isbndb-data-model.yml
- group: design
  href: https://artifacts.apis.io/isbndb/errors/isbndb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/isbndb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/isbndb/conformance/isbndb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isbndb-conformance.yml
- group: other
  href: https://artifacts.apis.io/isbndb/hosts/isbndb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isbndb-hosts.yml
- group: build
  href: https://artifacts.apis.io/isbndb/integrations/isbndb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/isbndb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/isbndb/vendors/isbndb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isbndb-vendors.yml
- group: build
  href: https://artifacts.apis.io/isbndb/packages/isbndb-packages.yml
  title: ''
  type: SDKs
  url: packages/isbndb-packages.yml
- group: build
  href: https://artifacts.apis.io/isbndb/packages/isbndb-packages.yml
  title: ''
  type: Packages
  url: packages/isbndb-packages.yml
- group: other
  href: https://artifacts.apis.io/isbndb/capabilities/isbndb-capability-edges.yml
  title: ISBNdb Business Capability Map
  type: CapabilityMap
  url: capabilities/isbndb-capability-edges.yml
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/api-evangelist/isbndb/collection/86oo60r/isbndb-api
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/api-evangelist/isbndb
- group: agent
  href: https://artifacts.apis.io/isbndb/agentic-access/isbndb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/isbndb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/isbndb/security/isbndb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isbndb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/isbndb/authentication/isbndb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/isbndb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://isbndb.com
- group: docs
  title: ''
  type: Documentation
  url: https://isbndb.com/api-documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://isbndb.com/isbn-database
- group: company
  title: ''
  type: Blog
  url: https://isbndb.com/blog/
- group: other
  title: ''
  type: X
  url: https://x.com/ISBNdb_com
- group: commercial
  href: https://artifacts.apis.io/isbndb/plans/isbndb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/isbndb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/isbndb/rate-limits/isbndb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/isbndb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/isbndb/finops/isbndb-finops.yml
  title: ''
  type: FinOps
  url: finops/isbndb-finops.yml
created: '2026-06-13'
description: ISBNdb is the world’s largest book database and API, offering comprehensive metadata for over 110 million unique ISBNs. Developers can query by ISBN‑10, ISBN‑13, title, author, publisher, or subject to obtain up to 19 data points per title, including cover images, publication dates, summaries, and real‑time pricing information. The service also provides bulk lookup capabilities for up to 1,000 ISBNs in a single request, making it suitable for large‑scale applications and data enrichment workflows.
examples:
- key_count: 6
  name: Author Details Response
  slug: author-details-response
- key_count: 1
  name: Book Get Response
  slug: book-get-response
- key_count: 1
  name: Books Bulk Request
  slug: books-bulk-request
- key_count: 3
  name: Books Search Response
  slug: books-search-response
finops:
- has_sources: false
  method: generated
  name: ISBNdb Finops
  primary_unit: ''
  service_category: ''
  slug: isbndb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/isbndb.png
json_schemas:
- name: Book
  property_count: 25
  slug: book
- name: AuthorDetailsResponse
  property_count: 6
  slug: isbndb-author-details-response
- name: BaseStatsResponse
  property_count: 4
  slug: isbndb-base-stats-response
- name: DetailsResponse
  property_count: 5
  slug: isbndb-details-response
- name: GetBookResponse
  property_count: 1
  slug: isbndb-get-book-response
- name: GetBooksMultipleRequest
  property_count: 1
  slug: isbndb-get-books-multiple-request
- name: GetBooksMultipleResponse
  property_count: 3
  slug: isbndb-get-books-multiple-response
- name: KeyResponse
  property_count: 2
  slug: isbndb-key-response
- name: SearchBaseResponse
  property_count: 5
  slug: isbndb-search-base-response
- name: SearchBookResponse
  property_count: 4
  slug: isbndb-search-book-response
- name: SearchPublishersResponse
  property_count: 5
  slug: isbndb-search-publishers-response
- name: SearchSubjectResponse
  property_count: 5
  slug: isbndb-search-subject-response
- name: SubjectDetailsResponse
  property_count: 6
  slug: isbndb-subject-details-response
- name: ThemaDetailsResponse
  property_count: 7
  slug: isbndb-thema-details-response
- name: UpdatedBooksResponse
  property_count: 3
  slug: isbndb-updated-books-response
jsonld:
- class_count: 2
  name: Isbndb Context
  property_count: 32
  slug: isbndb-context
layout: provider
modified: '2026-06-13'
name: ISBNdb
nav: Providers
network: true
overview: 'ISBNdb publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Books API, Feed API, Publisher API, and 6 more. Tagged areas include Books, ISBN, Publishing, Metadata, and Library.


  The ISBNdb catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ISBNdb''s developer surface includes authentication, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: ISBNdb Plans Pricing
  plan_count: 5
  slug: isbndb-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 10
  name: ISBNdb Rate Limits
  slug: isbndb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ISBNdb — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: isbndb-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ISBNdb API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 8
  slug: isbndb-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.55
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 36.6
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 36.5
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
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/isbndb/isbndb-2026-06-20T183614.png
security:
- kind: authentication
  name: ISBNdb Authentication
  slug: isbndb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ISBNdb Domain Security
  slug: isbndb-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: isbndb-get-multiple-books
  slug: isbndb-get-multiple-books
  url: https://artifacts.apis.io/isbndb/skills/isbndb-get-multiple-books.md
slug: isbndb
tags:
- Books
- ISBN
- Publishing
- Metadata
- Library
- Bibliography
website: https://isbndb.com
---
