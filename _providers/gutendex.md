---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gutendex Agentic Access
  operation_count: 2
  slug: gutendex-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://gutendex.com
  baseurl_source: spec
  conformant_ops: 1
  description: Query and retrieve metadata for Project Gutenberg ebooks.
  name: Gutendex Books API
  slug: gutendex-books-api
artifact_total: 45
collections:
- collection_type: open
  name: Gutendex API
  slug: open-gutendex-api
- collection_type: open
  name: Gutendex Books API
  slug: open-gutendex-books-api
common:
- group: other
  href: https://artifacts.apis.io/gutendex/overlays/gutendex-books-api-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/gutendex-books-api-openapi-overlay.yml
- group: agent
  href: https://artifacts.apis.io/gutendex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gutendex/rules/gutendex-rules.yml
  title: ''
  type: Spectral
  url: rules/gutendex-rules.yml
- group: design
  href: https://artifacts.apis.io/gutendex/rules/gutendex-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gutendex-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gutendex/data-model/gutendex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gutendex-data-model.yml
- group: design
  href: https://artifacts.apis.io/gutendex/errors/gutendex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gutendex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gutendex/conformance/gutendex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gutendex-conformance.yml
- group: other
  href: https://artifacts.apis.io/gutendex/hosts/gutendex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gutendex-hosts.yml
- group: build
  href: https://artifacts.apis.io/gutendex/integrations/gutendex-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gutendex-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gutendex/vendors/gutendex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gutendex-vendors.yml
- group: build
  href: https://artifacts.apis.io/gutendex/packages/gutendex-packages.yml
  title: ''
  type: SDKs
  url: packages/gutendex-packages.yml
- group: build
  href: https://artifacts.apis.io/gutendex/packages/gutendex-packages.yml
  title: ''
  type: Packages
  url: packages/gutendex-packages.yml
- group: other
  href: https://artifacts.apis.io/gutendex/capabilities/gutendex-capability-edges.yml
  title: Gutendex Business Capability Map
  type: CapabilityMap
  url: capabilities/gutendex-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/garethbjohnson/gutendex/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/garethbjohnson/gutendex/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/gutendex/agentic-access/gutendex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gutendex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gutendex/security/gutendex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gutendex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gutendex.com
- group: docs
  href: https://artifacts.apis.io/gutendex/openapi/_original/gutendex-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/gutendex-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/gutendex/json-schema/gutendex-book-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gutendex-book-schema.json
- group: design
  href: https://artifacts.apis.io/gutendex/json-ld/gutendex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gutendex-context.jsonld
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/garethbjohnson/gutendex
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/gutendex/plans/gutendex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gutendex-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/gutendex/plans/gutendex-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/gutendex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gutendex/rate-limits/gutendex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gutendex-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gutendex/rules/gutendex-rules.yml
  title: ''
  type: SpectralRules
  url: rules/gutendex-rules.yml
- group: design
  href: https://artifacts.apis.io/gutendex/vocabulary/gutendex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gutendex-vocabulary.yml
- group: auth
  title: ''
  type: Authentication
  url: https://gutendex.com
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/garethbjohnson/gutendex/wiki/Installation-Guide
- group: build
  title: Project Gutenberg MCP Server (bobbyhouse)
  type: Tools
  url: https://github.com/bobbyhouse/project-gutenberg-mcp
- group: build
  title: Project Gutenberg MCP Server (vellankis-space)
  type: Tools
  url: https://github.com/vellankis-space/project-gutenberg-mcp-server
- group: build
  title: Gutenberg MCP Server (nasimcoderex)
  type: Tools
  url: https://github.com/nasimcoderex/gutenberg-mcp-server
created: '2026-05-28'
description: Gutendex is a simple, self-hosted JSON-based web API for serving book catalog information from Project Gutenberg, providing structured metadata for over 70,000 free ebooks including titles, authors, subjects, bookshelves, languages, copyright status, media types, downloadable formats, and download counts. The hosted instance at gutendex.com runs the open-source Django project by Gareth B. Johnson under the MIT license.
examples:
- key_count: 13
  name: Gutendex Book Example
  slug: gutendex-book-example
- key_count: 1
  name: Gutendex Error Example
  slug: gutendex-error-example
- key_count: 6
  name: Gutendex Format Example
  slug: gutendex-format-example
- key_count: 13
  name: Gutendex Get Book Example
  slug: gutendex-get-book-example
- key_count: 4
  name: Gutendex List Books Example
  slug: gutendex-list-books-example
- key_count: 3
  name: Gutendex Person Example
  slug: gutendex-person-example
features:
- description: No API key, no signup, no rate limit documented; gutendex.com is openly available.
  name: Free Public API
- description: Mirrors the full Project Gutenberg catalog of free public-domain ebooks.
  name: 70,000+ Ebook Catalog
- description: Filter by author birth/death year, copyright status, language, MIME type, IDs, search keywords, and topic.
  name: Rich Filtering
- description: Sort results by popularity (default), ascending ID, or descending ID.
  name: Multiple Sort Orders
- description: Each book exposes a Format object mapping MIME types (HTML, EPUB, MOBI, plain text, JPEG) to direct download URLs.
  name: Multi-format Downloads
- description: Books are tagged with Library of Congress subject headings and curated Project Gutenberg bookshelves.
  name: Bookshelves and Subjects
- description: Books are indexed by two-character ISO language codes; filter by multiple languages at once.
  name: Multi-language Support
- description: MIT-licensed Django app that operators can run on their own infrastructure with nightly Project Gutenberg catalog sync.
  name: Self-Hostable
image: https://gutendex.com/static/images/gutendex.png
integrations:
- description: Upstream source. Gutendex nightly-ingests the official Project Gutenberg XML catalog and republishes it as JSON.
  name: Project Gutenberg
- description: Built on Django + Django REST Framework. Operators can extend the API with additional viewsets.
  name: Django REST Framework
- description: Community-maintained MCP servers expose Project Gutenberg / Gutendex to LLM agents (bobbyhouse, vellankis-space, nasimcoderex).
  name: Model Context Protocol
- description: Default Django storage backends used by self-hosted instances for catalog persistence.
  name: PostgreSQL / SQLite
json_schemas:
- name: BookList
  property_count: 4
  slug: gutendex-book-list
- name: Book
  property_count: 13
  slug: gutendex-book
- name: Error
  property_count: 1
  slug: gutendex-error
- name: Format
  property_count: 0
  slug: gutendex-format
- name: Person
  property_count: 3
  slug: gutendex-person
json_structures:
- name: Gutendex Book List Structure
  property_count: 4
  slug: gutendex-book-list-structure
- name: Gutendex Book Structure
  property_count: 13
  slug: gutendex-book-structure
- name: Gutendex Error Structure
  property_count: 1
  slug: gutendex-error-structure
- name: Gutendex Format Structure
  property_count: 0
  slug: gutendex-format-structure
- name: Gutendex Person Structure
  property_count: 3
  slug: gutendex-person-structure
jsonld:
- class_count: 12
  name: Gutendex Context
  property_count: 12
  slug: gutendex-context
layout: provider
modified: '2026-05-29'
name: Gutendex
nav: Providers
network: true
overview: 'Gutendex publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Books API. Tagged areas include Books, Catalog, Ebooks, Library, and Literature.


  The Gutendex catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Gutendex''s developer surface includes pricing, authentication, getting-started guide, tooling, and 29 more developer resources.'
plans:
- name: Gutendex Plans Pricing
  plan_count: 2
  slug: gutendex-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Gutendex Rate Limits
  slug: gutendex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Gutendex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: gutendex-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 13
  extends: []
  name: Gutendex API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 4
  slug: gutendex-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    - against: base
      contribution: -3.82
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 38.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.13
  coverage:
    artifact_dirs: 29
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 28.0
    contract_quality: 70.8
    developer_ergonomics: 36.5
    discoverability: 57.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gutendex/gutendex-2026-06-20T182442.png
security:
- kind: domain-security
  name: Gutendex Domain Security
  slug: gutendex-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: gutendex-books
  slug: gutendex-books
  url: https://artifacts.apis.io/gutendex/skills/gutendex-books.md
slug: gutendex
tags:
- Books
- Catalog
- Ebooks
- Library
- Literature
- Metadata
- Open Source
- Project Gutenberg
- Public APIs
- Public Domain
use_cases:
- description: Power large-scale analysis of public-domain literature by ingesting the structured Project Gutenberg catalog.
  name: Literature Analytics
- description: Build classroom or self-study apps that surface public-domain texts by subject, author, or reading level.
  name: Educational Apps
- description: Use the download_count and bookshelf data to recommend popular classics or themed reading lists.
  name: Reading Recommendation Engines
- description: Power library catalog interfaces and ebook reader apps with a clean JSON facade over Project Gutenberg's XML archives.
  name: Digital Library Backends
- description: Use the catalog to discover bulk text downloads for training language models on public-domain corpora.
  name: Natural Language Processing Datasets
- description: Power author/title lookup widgets in citation managers and academic writing tools.
  name: Citation and Reference Tools
website: https://gutendex.com
---
