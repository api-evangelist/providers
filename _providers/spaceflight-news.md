---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Spaceflight News Agentic Access
  operation_count: 7
  slug: spaceflight-news-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Sister API by The Space Devs, used by SNAPI to relate news articles to specific launches and events. Provides upcoming/previous launch data, events, agencies, astronauts, expeditions, spacecraft, laun
  name: Launch Library 2 API
  slug: launch-library-2-api
- baseURL: https://api.spaceflightnewsapi.net/v4
  baseurl_source: declared
  conformant_ops: 0
  description: News articles aggregated from 40+ spaceflight news sites.
  name: Spaceflight News Articles API
  slug: spaceflight-news-articles-api
- baseURL: https://api.spaceflightnewsapi.net/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Blog posts and longform commentary from spaceflight publishers.
  name: Spaceflight News Blogs API
  slug: spaceflight-news-blogs-api
- baseURL: https://api.spaceflightnewsapi.net/v4
  baseurl_source: declared
  conformant_ops: 1
  description: API metadata, version, and the list of currently imported news sites.
  name: Spaceflight News Info API
  slug: spaceflight-news-info-api
- baseURL: https://api.spaceflightnewsapi.net/v4
  baseurl_source: declared
  conformant_ops: 1
  description: Official mission, program, and agency reports.
  name: Spaceflight News Reports API
  slug: spaceflight-news-reports-api
artifact_total: 49
collections:
- collection_type: open
  name: Spaceflight News Articles API
  slug: open-spaceflight-news-articles-api
- collection_type: open
  name: Spaceflight News Articles Blogs API
  slug: open-spaceflight-news-blogs-api
- collection_type: open
  name: Spaceflight News Articles Info API
  slug: open-spaceflight-news-info-api
- collection_type: open
  name: Spaceflight News Articles Reports API
  slug: open-spaceflight-news-reports-api
- collection_type: open
  name: Spaceflight News API
  slug: open-spaceflight-news
common:
- group: design
  href: https://artifacts.apis.io/spaceflight-news/rules/spaceflight-news-rules.yml
  title: ''
  type: Spectral
  url: rules/spaceflight-news-rules.yml
- group: design
  href: https://artifacts.apis.io/spaceflight-news/rules/spaceflight-news-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/spaceflight-news-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/spaceflight-news/data-model/spaceflight-news-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spaceflight-news-data-model.yml
- group: design
  href: https://artifacts.apis.io/spaceflight-news/errors/spaceflight-news-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spaceflight-news-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spaceflight-news/conformance/spaceflight-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spaceflight-news-conformance.yml
- group: other
  href: https://artifacts.apis.io/spaceflight-news/hosts/spaceflight-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spaceflight-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/spaceflight-news/vendors/spaceflight-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spaceflight-news-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.spaceflightnewsapi.net/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.spaceflightnewsapi.net/v4/docs
- group: company
  title: ''
  type: BlogRSS
  url: https://spaceflightnewsapi.net/blog/rss.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/TheSpaceDevs/spaceflightnewsapi/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/TheSpaceDevs/spaceflightnewsapi/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/spaceflight-news/agentic-access/spaceflight-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spaceflight-news-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spaceflight-news/security/spaceflight-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spaceflight-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spaceflightnewsapi.net
- group: docs
  title: ''
  type: Documentation
  url: https://api.spaceflightnewsapi.net/v4/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spaceflightnewsapi.net/users/
- group: other
  title: ''
  type: Repository
  url: https://github.com/TheSpaceDevs/spaceflightnewsapi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheSpaceDevs
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/TheSpaceDevs/spaceflightnewsapi/blob/main/LICENSE
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/TheSpaceDevs/spaceflightnewsapi/releases
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/p7ntkNA
- group: other
  title: Patreon (Funding)
  type: Patreon
  url: https://www.patreon.com/TheSpaceDevs
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: learn
  title: TheSpaceDevs Tutorials & FAQs
  type: Tutorials
  url: https://github.com/TheSpaceDevs/Tutorials
- group: operate
  title: SNAPI FAQ
  type: FAQ
  url: https://github.com/TheSpaceDevs/Tutorials/blob/main/faqs/faq_SNAPI.md
- group: operate
  title: TSD FAQ
  type: FAQ
  url: https://github.com/TheSpaceDevs/Tutorials/blob/main/faqs/faq_TSD.md
- group: build
  title: Launch Library MCP Server
  type: Tools
  url: https://github.com/TheSpaceDevs/launch-library-mcp
- group: build
  title: SNAPI Website (snapiwebsite)
  type: Tools
  url: https://github.com/TheSpaceDevs/snapiwebsite
- group: build
  title: Serpy (Serialization Library)
  type: Tools
  url: https://github.com/TheSpaceDevs/serpy
- group: design
  href: https://artifacts.apis.io/spaceflight-news/rules/spaceflight-news-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spaceflight-news-rules.yml
- group: design
  href: https://artifacts.apis.io/spaceflight-news/vocabulary/spaceflight-news-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spaceflight-news-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spaceflight-news/json-ld/spaceflight-news-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spaceflight-news-context.jsonld
coverage:
  checked: '2026-12-11'
  detail: Home page renders via Docusaurus JS, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://spaceflightnewsapi.net
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: The Spaceflight News API (SNAPI) by The Space Devs (TSD) is the most complete and up-to-date open spaceflight news API. It aggregates articles, blogs, and reports from 40+ news sites (NASA, ESA, SpaceX, Spaceflight Now, SpaceNews, Ars Technica, Reuters, and more) and exposes them through a public REST API (and a GraphQL endpoint). The project is open source under AGPL-3.0, runs on community Patreon funding, and is integrated with the Launch Library 2 API so any article can be linked to a specific launch or event.
examples:
- key_count: 12
  name: Spaceflight News Article Example
  slug: spaceflight-news-article-example
- key_count: 2
  name: Spaceflight News Author Example
  slug: spaceflight-news-author-example
- key_count: 12
  name: Spaceflight News Blog Example
  slug: spaceflight-news-blog-example
- key_count: 2
  name: Spaceflight News Event Example
  slug: spaceflight-news-event-example
- key_count: 2
  name: Spaceflight News Info Example
  slug: spaceflight-news-info-example
- key_count: 2
  name: Spaceflight News Launch Example
  slug: spaceflight-news-launch-example
- key_count: 4
  name: Spaceflight News Paginated Article List Example
  slug: spaceflight-news-paginated-article-list-example
- key_count: 4
  name: Spaceflight News Paginated Blog List Example
  slug: spaceflight-news-paginated-blog-list-example
- key_count: 4
  name: Spaceflight News Paginated Report List Example
  slug: spaceflight-news-paginated-report-list-example
- key_count: 9
  name: Spaceflight News Report Example
  slug: spaceflight-news-report-example
- key_count: 6
  name: Spaceflight News Socials Example
  slug: spaceflight-news-socials-example
graphqls:
- description: REST API providing access to aggregated spaceflight news articles, blog posts, and official mission reports from 40+ news sites. Supports rich filtering (full-text search, news-site filters, date rang
  name: Spaceflight News GraphQL API
  slug: spaceflight-news-graphql
image: https://raw.githubusercontent.com/TheSpaceDevs/spaceflightnewsapi/main/.github/profile/assets/snapi_poster.png
json_schemas:
- name: Article
  property_count: 12
  slug: spaceflight-news-article
- name: Author
  property_count: 2
  slug: spaceflight-news-author
- name: Blog
  property_count: 12
  slug: spaceflight-news-blog
- name: Event
  property_count: 2
  slug: spaceflight-news-event
- name: Info
  property_count: 2
  slug: spaceflight-news-info
- name: Launch
  property_count: 2
  slug: spaceflight-news-launch
- name: PaginatedArticleList
  property_count: 4
  slug: spaceflight-news-paginated-article-list
- name: PaginatedBlogList
  property_count: 4
  slug: spaceflight-news-paginated-blog-list
- name: PaginatedReportList
  property_count: 4
  slug: spaceflight-news-paginated-report-list
- name: Report
  property_count: 9
  slug: spaceflight-news-report
- name: Socials
  property_count: 6
  slug: spaceflight-news-socials
json_structures:
- name: Spaceflight News Article Structure
  property_count: 12
  slug: spaceflight-news-article-structure
- name: Spaceflight News Author Structure
  property_count: 2
  slug: spaceflight-news-author-structure
- name: Spaceflight News Blog Structure
  property_count: 12
  slug: spaceflight-news-blog-structure
- name: Spaceflight News Event Structure
  property_count: 2
  slug: spaceflight-news-event-structure
- name: Spaceflight News Info Structure
  property_count: 2
  slug: spaceflight-news-info-structure
- name: Spaceflight News Launch Structure
  property_count: 2
  slug: spaceflight-news-launch-structure
- name: Spaceflight News Paginated Article List Structure
  property_count: 4
  slug: spaceflight-news-paginated-article-list-structure
- name: Spaceflight News Paginated Blog List Structure
  property_count: 4
  slug: spaceflight-news-paginated-blog-list-structure
- name: Spaceflight News Paginated Report List Structure
  property_count: 4
  slug: spaceflight-news-paginated-report-list-structure
- name: Spaceflight News Report Structure
  property_count: 9
  slug: spaceflight-news-report-structure
- name: Spaceflight News Socials Structure
  property_count: 6
  slug: spaceflight-news-socials-structure
jsonld:
- class_count: 11
  name: Spaceflight News Context
  property_count: 29
  slug: spaceflight-news-context
layout: provider
modified: '2026-10-06'
name: Spaceflight News
nav: Providers
network: true
overview: 'Spaceflight News publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Articles API, Blogs API, Info API, and 2 more. Tagged areas include News, Space, Spaceflight, Aerospace, and Open Source.


  The Spaceflight News catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spaceflight News'' developer surface includes engineering blog, API reference, documentation, changelog, FAQ, tooling, and 27 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spaceflight News — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spaceflight-news-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Spaceflight News API Rules
  rule_count: 41
  severity_counts:
    error: 10
    hint: 0
    info: 7
    warn: 24
  slug: spaceflight-news-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 34.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.69
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 34.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 54.2
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 20.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/spaceflight-news/spaceflight-news-2026-06-20T194233.png
security:
- kind: domain-security
  name: Spaceflight News Domain Security
  slug: spaceflight-news-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spaceflight-news
tags:
- News
- Space
- Spaceflight
- Aerospace
- Open Source
- Launches
- Public APIs
website: https://spaceflightnewsapi.net
---
