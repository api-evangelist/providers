---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DaoSearch Agentic Access
  operation_count: 21
  slug: daosearch-io-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- description: 'Remote MCP connector (Streamable HTTP) that exposes the DaoSearch catalogue as tools for Claude, ChatGPT, Claude Code, Cursor and other clients: search and browse books, read reviews and trends, ranki'
  name: DaoSearch MCP Server
  slug: daosearch-mcp
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Booklists API from DaoSearch, for booklists.
  name: DaoSearch Booklists API
  slug: daosearch-io-booklists-api
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Books API from DaoSearch, for books.
  name: DaoSearch Books API
  slug: daosearch-io-books-api
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Genres API from DaoSearch, for genres.
  name: DaoSearch Genres API
  slug: daosearch-io-genres-api
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Limits API from DaoSearch, for limits.
  name: DaoSearch Limits API
  slug: daosearch-io-limits-api
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Me API from DaoSearch, for me.
  name: DaoSearch Me API
  slug: daosearch-io-me-api
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Rankings API from DaoSearch, for rankings.
  name: DaoSearch Rankings API
  slug: daosearch-io-rankings-api
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Search API from DaoSearch, for search.
  name: DaoSearch Search API
  slug: daosearch-io-search-api
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Sources API from DaoSearch, for sources.
  name: DaoSearch Sources API
  slug: daosearch-io-sources-api
- baseURL: https://daosearch.io/api/v1
  baseurl_source: declared
  description: The Tags API from DaoSearch, for tags.
  name: DaoSearch Tags API
  slug: daosearch-io-tags-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/daosearch-io/agentic-access/daosearch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/daosearch-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/daosearch-io/rate-limits/daosearch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daosearch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daosearch-io/plans/daosearch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daosearch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/daosearch-io/rules/daosearch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/daosearch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/daosearch-io/json-ld/daosearch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/daosearch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/daosearch-io/vocabulary/daosearch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/daosearch-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/daosearch-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/daosearch-io/data-model/daosearch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/daosearch-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/daosearch-io/changelog/daosearch-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daosearch-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/daosearch-io/conventions/daosearch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/daosearch-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/daosearch-io/scopes/daosearch-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/daosearch-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://daosearch.io/developers#versioning
- group: design
  href: https://artifacts.apis.io/daosearch-io/lifecycle/daosearch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/daosearch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daosearch-io/errors/daosearch-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/daosearch-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/daosearch-io/errors/daosearch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daosearch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daosearch-io/conformance/daosearch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daosearch-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/daosearch-io/overlays/daosearch-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/daosearch-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/daosearch-io/llms/daosearch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daosearch-io-llms.txt
- group: build
  href: https://artifacts.apis.io/daosearch-io/mcp/daosearch-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/daosearch-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/daosearch-io/mcp/daosearch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/daosearch-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/daosearch-io/well-known/daosearch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daosearch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/daosearch-io/hosts/daosearch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/daosearch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/daosearch-io/integrations/daosearch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/daosearch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/daosearch-io/vendors/daosearch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/daosearch-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/daosearch-io/authentication/daosearch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daosearch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daosearch-io/security/daosearch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daosearch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daosearch.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://daosearch.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://daosearch.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://daosearch.io/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://daosearch.io/developers#quickstart
- group: company
  title: ''
  type: Blog
  url: https://daosearch.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://daosearch.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.daosearch.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daosearch.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daosearch.io/terms
- group: operate
  title: ''
  type: Support
  url: https://daosearch.io/developers#contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://daosearch.io/privacy
created: '2026-12-24'
description: DaoSearch is an English-language discovery catalogue of Chinese web novels drawn from eleven Chinese reading platforms (Qidian, Fanqie, JJWXC, Faloo, Qimao, Zongheng, 17K, SFACG, Ciweimao, Changpei and Shuqi). It shows each book's title, author, synopsis, genres, tags and the source's own figures in English beside the original Chinese, with ranking boards and reader-made booklists, and links every book to the site that publishes it. Developers get a free, read-only JSON API over the same data, described by a published OpenAPI 3.1 document and keyed per account, and AI assistants can use DaoSearch as a remote MCP connector signed in with OAuth.
image: https://daosearch.io/android-chrome-512x512.png?v=4
json_schemas:
- name: BookDetails
  property_count: 18
  slug: daosearch-io-book-details
- name: Book
  property_count: 41
  slug: daosearch-io-book
- name: BookSummary
  property_count: 13
  slug: daosearch-io-book-summary
- name: BooklistPage
  property_count: 14
  slug: daosearch-io-booklist-page
- name: Booklist
  property_count: 12
  slug: daosearch-io-booklist
- name: SourceInfo
  property_count: 13
  slug: daosearch-io-source-info
jsonld:
- class_count: 67
  name: Daosearch Io Context
  property_count: 233
  slug: daosearch-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at daosearch.io requiring OAuth; 20 tools listed.
  name: DaoSearch MCP Server
  slug: daosearch-mcp-server
modified: '2026-12-24'
name: DaoSearch
nav: Providers
network: true
overview: 'DaoSearch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Booklists API, Books API, Genres API, and 7 more. Tagged areas include Company, Books, Web Novels, Chinese Literature, and Search.


  The DaoSearch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DaoSearch''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 31 more developer resources.'
plans:
- name: DaoSearch Plans Pricing
  plan_count: 1
  slug: daosearch-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: DaoSearch Rate Limits
  slug: daosearch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: DaoSearch API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: daosearch-io-rules
scopes:
- name: DaoSearch Scopes
  scope_count: 2
  slug: daosearch-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    base: 57.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.68
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 83.5
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: DaoSearch Authentication
  slug: daosearch-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: DaoSearch Domain Security
  slug: daosearch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: daosearch-io-explore-rankings-and-booklists
  slug: daosearch-io-explore-rankings-and-booklists
  url: https://artifacts.apis.io/daosearch-io/skills/daosearch-io-explore-rankings-and-booklists.md
- name: daosearch-io-look-up-a-book
  slug: daosearch-io-look-up-a-book
  url: https://artifacts.apis.io/daosearch-io/skills/daosearch-io-look-up-a-book.md
- name: daosearch-io-track-books-daily
  slug: daosearch-io-track-books-daily
  url: https://artifacts.apis.io/daosearch-io/skills/daosearch-io-track-books-daily.md
slug: daosearch-io
tags:
- Company
- Books
- Web Novels
- Chinese Literature
- Search
- Rankings
- Catalog
- MCP
- Read Only
- Publishing
website: https://daosearch.io/
---
