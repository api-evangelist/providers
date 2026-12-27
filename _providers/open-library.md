---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Library Agentic Access
  operation_count: 9
  slug: open-library-agentic-access
  summary_line: 9 operations
api_count: 2
apis:
- description: Full-text search across the millions of digitized books in the Internet Archive's collection, returning matching passages and book identifiers.
  name: Open Library Search Inside API
  slug: open-library-search-inside-api
- description: Retrieve book and author cover images by Open Library ID, ISBN, OCLC, LCCN, or Goodreads ID, in small, medium, and large sizes.
  name: Open Library Covers API
  slug: open-library-covers-api
- description: 'Access a patron''s public reading log: Want to Read, Currently Reading, and Already Read shelves for a given Open Library account.'
  name: Open Library My Books API
  slug: open-library-mybooks-api
- description: Stream recent edits across the Open Library catalog including works, editions, authors, lists, and subjects, with filtering by kind and time range.
  name: Open Library Recent Changes API
  slug: open-library-recent-changes-api
- description: Legacy partner API that returns availability and read URLs for books matched by ISBN, OCLC, LCCN, or OLID identifiers across libraries and the Internet Archive.
  name: Open Library Read API
  slug: open-library-read-api
- baseURL: https://openlibrary.org
  baseurl_source: spec
  description: Fetch author records and their works by Open Library Author ID. Supports JSON, YAML, and RDF/XML representations.
  name: Open Library Authors API
  slug: open-library-authors-api
- baseURL: https://openlibrary.org
  baseurl_source: spec
  description: Retrieve edition-level records (specific printings, ISBNs, formats) by Open Library Edition ID, ISBN-10, ISBN-13, OCLC, or LCCN.
  name: Open Library Editions API
  slug: open-library-editions-api
- baseURL: https://openlibrary.org
  baseurl_source: spec
  description: Read and manage user-curated reading lists. Authenticated patrons can create lists and add or remove works, editions, and subjects.
  name: Open Library Lists API
  slug: open-library-lists-api
- baseURL: https://openlibrary.org
  baseurl_source: spec
  conformant_ops: 0
  description: The Recentchanges.json API from Open Library — 1 operation(s) for recentchanges.json.
  name: Open Library Recentchanges.json API
  slug: open-library-recentchanges-json-api
- baseURL: https://openlibrary.org
  baseurl_source: spec
  conformant_ops: 0
  description: Search Open Library's catalog of books, authors, lists, and subjects. Returns JSON results for full-text and faceted queries, with options for pagination, field selection, and language filtering.
  name: Open Library Search API
  slug: open-library-search-api
- baseURL: https://openlibrary.org
  baseurl_source: spec
  conformant_ops: 0
  description: The Search.json API from Open Library — 1 operation(s) for search.json.
  name: Open Library Search.json API
  slug: open-library-search-json-api
- baseURL: https://openlibrary.org
  baseurl_source: spec
  description: Retrieve books, works, and metadata grouped by subject (genre, topic, place, time, person) with paging and faceting.
  name: Open Library Subjects API
  slug: open-library-subjects-api
- baseURL: https://openlibrary.org
  baseurl_source: spec
  description: Retrieve work-level records (the abstract concept of a book independent of edition) by Open Library Work ID. Returns JSON, YAML, or RDF/XML.
  name: Open Library Works API
  slug: open-library-works-api
- description: Retrieve a specific work or edition by identifier
  name: Open Library Books API
  slug: open-library-books-api
artifact_total: 30
collections:
- collection_type: open
  name: Open Library Authors API
  slug: open-open-library-authors-api
- collection_type: open
  name: Open Library Authors Editions API
  slug: open-open-library-editions-api
- collection_type: open
  name: Open Library Authors Lists API
  slug: open-open-library-lists-api
- collection_type: open
  name: Open Library Authors Recentchanges.json API
  slug: open-open-library-recentchanges-json-api
- collection_type: open
  name: Open Library Authors Search API
  slug: open-open-library-search-api
- collection_type: open
  name: Open Library Authors Search.json API
  slug: open-open-library-search-json-api
- collection_type: open
  name: Open Library Authors Subjects API
  slug: open-open-library-subjects-api
- collection_type: open
  name: Open Library Authors Works API
  slug: open-open-library-works-api
- collection_type: open
  name: Open Library API
  slug: open-open-library
common:
- group: agent
  href: https://artifacts.apis.io/open-library/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/open-library/vendors/open-library-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-library-vendors.yml
- group: design
  href: https://artifacts.apis.io/open-library/rules/open-library-rules.yml
  title: ''
  type: Spectral
  url: rules/open-library-rules.yml
- group: design
  href: https://artifacts.apis.io/open-library/json-ld/open-library-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-library-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-library/vocabulary/open-library-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-library-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/open-library/data-model/open-library-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-library-data-model.yml
- group: design
  href: https://artifacts.apis.io/open-library/errors/open-library-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-library-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-library/conformance/open-library-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-library-conformance.yml
- group: agent
  href: https://artifacts.apis.io/open-library/llms/open-library-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-library-llms.txt
- group: other
  href: https://artifacts.apis.io/open-library/hosts/open-library-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-library-hosts.yml
- group: build
  href: https://artifacts.apis.io/open-library/integrations/open-library-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/open-library-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/open-library/packages/open-library-packages.yml
  title: ''
  type: SDKs
  url: packages/open-library-packages.yml
- group: build
  href: https://artifacts.apis.io/open-library/packages/open-library-packages.yml
  title: ''
  type: Packages
  url: packages/open-library-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://openlibrary.org/help
- group: start
  title: ''
  type: Login
  url: https://openlibrary.org/account/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openlibrary.org/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/internetarchive/openlibrary/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openlibrary.org/developers/quick-start.html
- group: commercial
  href: https://artifacts.apis.io/open-library/plans/open-library-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-library-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-library/rate-limits/open-library-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-library-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-library/finops/open-library-finops.yml
  title: ''
  type: FinOps
  url: finops/open-library-finops.yml
- group: other
  href: https://artifacts.apis.io/open-library/capabilities/open-library-capability-edges.yml
  title: Open Library Business Capability Map
  type: CapabilityMap
  url: capabilities/open-library-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/open-library/agentic-access/open-library-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-library-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-library/security/open-library-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-library-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openlibrary.org/
- group: docs
  title: ''
  type: Documentation
  url: https://openlibrary.org/developers/api
- group: other
  title: ''
  type: Bulk Data Dumps
  url: https://openlibrary.org/developers/dumps
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/internetarchive/openlibrary
- group: operate
  title: ''
  type: Issues
  url: https://github.com/internetarchive/openlibrary/issues
- group: company
  title: ''
  type: Blog
  url: https://blog.openlibrary.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archive.org/about/terms.php
created: '2025-02-06'
description: Open Library is an open, editable library catalog operated by the Internet Archive, aiming to create a web page for every book ever published. Its public APIs provide developers with programmatic access to bibliographic data, cover images, search capabilities, and user reading lists. The services return data in JSON, YAML, and RDF/XML formats and support endpoints for searching inside full‑text, retrieving covers, accessing author and edition records, and streaming recent catalog changes. These APIs enable integration of Open Library resources into applications, research tools, and digital libraries, fostering open access to the world’s published works.
finops:
- has_sources: false
  method: generated
  name: Open Library Finops
  primary_unit: request
  service_category: API
  slug: open-library-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-library.png
jsonld:
- class_count: 2
  name: Open Library Context
  property_count: 4
  slug: open-library-context
layout: provider
modified: '2026-04-28'
name: Open Library
nav: Providers
network: true
overview: 'Open Library publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Covers API, Authors API, Editions API, and 11 more. Tagged areas include Authors, Books, Catalog, Covers, and Library.


  The Open Library catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Library''s developer surface includes support, changelog, getting-started guide, documentation, engineering blog, and 26 more developer resources.'
plans:
- name: Open Library Plans Pricing
  plan_count: 3
  slug: open-library-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Open Library Rate Limits
  slug: open-library-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Open Library API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: open-library-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.51
      facet: regulatory
      mean: 18.4
      score: 8.3
      weight: 0.15
    base: 40.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.99
  coverage:
    artifact_dirs: 29
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 51.3
    developer_ergonomics: 50.5
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.0
      derived: 0
      marker_coverage: 40.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/open-library/open-library-2026-06-20T190844.png
security:
- kind: domain-security
  name: Open Library Domain Security
  slug: open-library-domain-security
  summary_line: TLSv1.3
slug: open-library
tags:
- Authors
- Books
- Catalog
- Covers
- Library
- Open Data
- Reading Lists
- Search
- Subjects
website: https://openlibrary.org/
---
