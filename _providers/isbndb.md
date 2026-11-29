---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ISBNdb Agentic Access
  operation_count: 16
  slug: isbndb-agentic-access
  summary_line: 16 operations
api_count: 2
apis:
- baseURL: https://api2.isbndb.com
  baseurl_source: declared
  description: Author endpoints
  name: ISBNdb Author API
  slug: isbndb-author-api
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
  description: API key management
  name: ISBNdb Key API
  slug: isbndb-key-api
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
artifact_total: 29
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
- group: other
  href: https://artifacts.apis.io/isbndb/capabilities/isbndb-capability-edges.yml
  title: ''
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
description: ISBNdb is the world's largest book database REST API providing access to metadata for over 110 million books and publications. Search by ISBN (ISBN-10 or ISBN-13), title, author, publisher, or subject to retrieve up to 19 data points per book including cover images, publication dates, descriptions, and real-time pricing. The API supports bulk lookups of up to 1,000 ISBNs per request on eligible plans.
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
overview: 'ISBNdb publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Author API, Books API, Feed API, and 5 more. Tagged areas include Books, ISBN, Publishing, Metadata, and Library.


  The ISBNdb catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ISBNdb''s developer surface includes authentication, documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: ISBNdb Plans Pricing
  plan_count: 5
  slug: isbndb-plans-pricing
random_paper: 2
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
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 18.4
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.69
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 56.5
    developer_ergonomics: 28.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
