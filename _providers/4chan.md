---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: 4chan Agentic Access
  operation_count: 6
  slug: 4chan-agentic-access
  summary_line: 6 operations
api_count: 6
apis:
- baseURL: https://a.4cdn.org
  baseurl_source: declared
  description: Per-board list of OP numbers for closed, archived threads.
  name: 4chan Archive API
  slug: 4chan-archive-api
- baseURL: https://a.4cdn.org
  baseurl_source: declared
  conformant_ops: 1
  description: List of all boards on 4chan and 4channel and their per-board settings.
  name: 4chan Boards API
  slug: 4chan-boards-api
- baseURL: https://a.4cdn.org
  baseurl_source: declared
  description: Per-board catalog snapshot containing every OP and its preview replies, grouped by index page.
  name: 4chan Catalog API
  slug: 4chan-catalog-api
- baseURL: https://a.4cdn.org
  baseurl_source: declared
  description: Per-board, per-page index document of threads (each with a posts array including the OP and a small number of preview replies).
  name: 4chan Indexes API
  slug: 4chan-indexes-api
- baseURL: https://a.4cdn.org
  baseurl_source: declared
  description: Per-board summary list of every live thread (id, last-modified, reply count) grouped by index page.
  name: 4chan Threadlist API
  slug: 4chan-threadlist-api
- baseURL: https://a.4cdn.org
  baseurl_source: declared
  description: Single-thread document containing the OP and every reply.
  name: 4chan Threads API
  slug: 4chan-threads-api
artifact_total: 57
collections:
- collection_type: open
  name: 4chan Read-Only JSON API
  slug: open-4chan-api
- collection_type: open
  name: 4chan Read-Only JSON Archive API
  slug: open-4chan-archive-api
- collection_type: open
  name: 4chan Read-Only JSON Archive Boards API
  slug: open-4chan-boards-api
- collection_type: open
  name: 4chan Read-Only JSON Archive Catalog API
  slug: open-4chan-catalog-api
- collection_type: open
  name: 4chan Read-Only JSON Archive Indexes API
  slug: open-4chan-indexes-api
- collection_type: open
  name: 4chan Read-Only JSON Archive Threadlist API
  slug: open-4chan-threadlist-api
- collection_type: open
  name: 4chan Read-Only JSON Archive Threads API
  slug: open-4chan-threads-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/4chan/4chan-JS/issues
- group: agent
  href: https://artifacts.apis.io/4chan/agentic-access/4chan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/4chan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/4chan/security/4chan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/4chan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/4chan/security/4chan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4chan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.4chan.org
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/4chan/4chan-API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/4chan
- group: build
  title: 4chan native browser extension source
  type: SourceCode
  url: https://github.com/4chan/4chan-JS
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:api@4chan.org
- group: build
  title: MCP Server (community, unofficial)
  type: Tools
  url: https://github.com/sh0n0/chan-mcp-server
- group: build
  title: Python Wrapper (BASC-py4chan, community)
  type: SDKs
  url: https://github.com/bibanon/BASC-py4chan
- group: build
  title: Python Wrapper (py-4chan, community)
  type: SDKs
  url: https://github.com/e000/py-4chan
- group: build
  title: Node.js Client (4chanjs, community)
  type: SDKs
  url: https://github.com/yocontra/4chanjs
- group: build
  title: Go Client (go-4chan-api, community)
  type: SDKs
  url: https://github.com/moshee/go-4chan-api
- group: build
  title: Rust Client (rchan, community)
  type: SDKs
  url: https://github.com/insomnimus/rchan
- group: build
  title: Racket Client (yotsubAPI, community)
  type: SDKs
  url: https://github.com/g-gundam/yotsubAPI
- group: build
  title: BA Thread Archiver (community)
  type: Tools
  url: https://github.com/hydrusnetwork/BA-4chan-thread-archiver
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/4chan/plans/4chan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/4chan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/4chan/rate-limits/4chan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/4chan-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/4chan/vocabulary/4chan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/4chan-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/4chan/rules/4chan-rules.yml
  title: ''
  type: SpectralRules
  url: rules/4chan-rules.yml
- group: design
  href: https://artifacts.apis.io/4chan/json-ld/4chan-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/4chan-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/4chan/terms/4chan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4chan-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/4chan/data-license/4chan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/4chan-data-license.yml
created: '2026-05-28'
description: 4chan is a simple image-based bulletin board where anyone can post comments and share images across topic-specific boards. 4chan exposes a read-only JSON API (launched September 2012) that serves the same board, thread, catalog, and archive data consumed by the public site via static JSON files at a.4cdn.org. The API supports GET/HEAD/OPTIONS only — there is no posting, authentication, or write surface.
examples:
- key_count: 29
  name: 4chan Api Board Example
  slug: 4chan-api-board-example
- key_count: 1
  name: 4chan Api Boards Response Example
  slug: 4chan-api-boards-response-example
- key_count: 2
  name: 4chan Api Catalog Page Example
  slug: 4chan-api-catalog-page-example
- key_count: 3
  name: 4chan Api Cooldowns Example
  slug: 4chan-api-cooldowns-example
- key_count: 1
  name: 4chan Api Index Page Response Example
  slug: 4chan-api-index-page-response-example
- key_count: 1
  name: 4chan Api Index Page Thread Example
  slug: 4chan-api-index-page-thread-example
- key_count: 43
  name: 4chan Api Post Example
  slug: 4chan-api-post-example
- key_count: 1
  name: 4chan Api Thread Response Example
  slug: 4chan-api-thread-response-example
- key_count: 3
  name: 4chan Api Threadlist Entry Example
  slug: 4chan-api-threadlist-entry-example
- key_count: 2
  name: 4chan Api Threadlist Page Example
  slug: 4chan-api-threadlist-page-example
image: https://s.4cdn.org/image/fp/logo-transparent.png
json_schemas:
- name: ArchiveResponse
  property_count: 0
  slug: 4chan-api-archive-response
- name: Board
  property_count: 29
  slug: 4chan-api-board
- name: BoardsResponse
  property_count: 1
  slug: 4chan-api-boards-response
- name: CatalogPage
  property_count: 2
  slug: 4chan-api-catalog-page
- name: CatalogResponse
  property_count: 0
  slug: 4chan-api-catalog-response
- name: Cooldowns
  property_count: 3
  slug: 4chan-api-cooldowns
- name: IndexPageResponse
  property_count: 1
  slug: 4chan-api-index-page-response
- name: IndexPageThread
  property_count: 1
  slug: 4chan-api-index-page-thread
- name: Post
  property_count: 43
  slug: 4chan-api-post
- name: ThreadResponse
  property_count: 1
  slug: 4chan-api-thread-response
- name: ThreadlistEntry
  property_count: 3
  slug: 4chan-api-threadlist-entry
- name: ThreadlistPage
  property_count: 2
  slug: 4chan-api-threadlist-page
- name: ThreadlistResponse
  property_count: 0
  slug: 4chan-api-threadlist-response
json_structures:
- name: 4chan Api Archive Response Structure
  property_count: 0
  slug: 4chan-api-archive-response-structure
- name: 4chan Api Board Structure
  property_count: 29
  slug: 4chan-api-board-structure
- name: 4chan Api Boards Response Structure
  property_count: 1
  slug: 4chan-api-boards-response-structure
- name: 4chan Api Catalog Page Structure
  property_count: 2
  slug: 4chan-api-catalog-page-structure
- name: 4chan Api Catalog Response Structure
  property_count: 0
  slug: 4chan-api-catalog-response-structure
- name: 4chan Api Cooldowns Structure
  property_count: 3
  slug: 4chan-api-cooldowns-structure
- name: 4chan Api Index Page Response Structure
  property_count: 1
  slug: 4chan-api-index-page-response-structure
- name: 4chan Api Index Page Thread Structure
  property_count: 1
  slug: 4chan-api-index-page-thread-structure
- name: 4chan Api Post Structure
  property_count: 43
  slug: 4chan-api-post-structure
- name: 4chan Api Thread Response Structure
  property_count: 1
  slug: 4chan-api-thread-response-structure
- name: 4chan Api Threadlist Entry Structure
  property_count: 3
  slug: 4chan-api-threadlist-entry-structure
- name: 4chan Api Threadlist Page Structure
  property_count: 2
  slug: 4chan-api-threadlist-page-structure
- name: 4chan Api Threadlist Response Structure
  property_count: 0
  slug: 4chan-api-threadlist-response-structure
jsonld:
- class_count: 10
  name: 4Chan Context
  property_count: 76
  slug: 4chan-context
layout: provider
modified: '2026-05-28'
name: 4chan
nav: Providers
network: true
overview: '4chan is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Archive API, Boards API, Catalog API, and 3 more. Tagged areas include Social, Bulletin Board, Imageboard, Read Only, and JSON.


  The 4chan catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  4chan''s developer surface includes documentation, tooling, and 23 more developer resources.'
plans:
- name: 4chan Plans Pricing
  plan_count: 2
  slug: 4chan-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: 4chan Rate Limits
  slug: 4chan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 4chan — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: 4chan-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: 4chan API Rules
  rule_count: 45
  severity_counts:
    error: 14
    hint: 0
    info: 8
    warn: 23
  slug: 4chan-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 31.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 27.3
    contract_quality: 24.6
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 21.4
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/4chan/4chan-2026-06-20T162723.png
security:
- kind: domain-security
  name: 4chan Domain Security
  slug: 4chan-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 4chan Vulnerability Disclosure
  slug: 4chan-vulnerability-disclosure
  summary_line: Hackerone
slug: 4chan
tags:
- Social
- Bulletin Board
- Imageboard
- Read Only
- JSON
- Public APIs
- Community
website: https://www.4chan.org
---
