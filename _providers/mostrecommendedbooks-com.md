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
  band: agent-native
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Most Recommended Books Agentic Access
  operation_count: 7
  slug: mostrecommendedbooks-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://mostrecommendedbooks.com
  baseurl_source: declared
  description: Book search and "who recommends this book?"
  name: Most Recommended Books Books API
  slug: mostrecommendedbooks-com-books-api
- baseURL: https://mostrecommendedbooks.com
  baseurl_source: declared
  description: Consensus best-of lists
  name: Most Recommended Books Lists API
  slug: mostrecommendedbooks-com-lists-api
- baseURL: https://mostrecommendedbooks.com
  baseurl_source: declared
  description: What a specific person recommends
  name: Most Recommended Books People API
  slug: mostrecommendedbooks-com-people-api
- baseURL: https://mostrecommendedbooks.com
  baseurl_source: declared
  description: Series reading orders
  name: Most Recommended Books Series API
  slug: mostrecommendedbooks-com-series-api
- baseURL: https://mostrecommendedbooks.com
  baseurl_source: declared
  description: One-page book summaries
  name: Most Recommended Books Summaries API
  slug: mostrecommendedbooks-com-summaries-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/mostrecommendedbooks-com/agentic-access/mostrecommendedbooks-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mostrecommendedbooks-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mostrecommendedbooks-com/rules/mostrecommendedbooks-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mostrecommendedbooks-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mostrecommendedbooks-com/json-ld/mostrecommendedbooks-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mostrecommendedbooks-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mostrecommendedbooks-com/vocabulary/mostrecommendedbooks-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mostrecommendedbooks-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mostrecommendedbooks-com/data-model/mostrecommendedbooks-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mostrecommendedbooks-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mostrecommendedbooks-com/errors/mostrecommendedbooks-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mostrecommendedbooks-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mostrecommendedbooks-com/conformance/mostrecommendedbooks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mostrecommendedbooks-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mostrecommendedbooks-com/llms/mostrecommendedbooks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mostrecommendedbooks-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mostrecommendedbooks-com/well-known/mostrecommendedbooks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mostrecommendedbooks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mostrecommendedbooks-com/hosts/mostrecommendedbooks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mostrecommendedbooks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mostrecommendedbooks-com/vendors/mostrecommendedbooks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mostrecommendedbooks-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mostrecommendedbooks.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mostrecommendedbooks.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://mostrecommendedbooks.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://mostrecommendedbooks.com/developers
- group: auth
  href: https://artifacts.apis.io/mostrecommendedbooks-com/security/mostrecommendedbooks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mostrecommendedbooks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mostrecommendedbooks.com/
created: '2026-11-18'
description: Most Recommended Books aggregates curated book recommendations, reading lists, series orders, and free summaries from experts and famous personalities. The platform offers a single place to discover, explore, and enjoy literature across genres, providing detailed lists, expert insights, and free summaries to help readers find their next great read.
image: https://mostrecommendedbooks.com/og-default.webp
json_schemas:
- name: BookRecommendersResponse
  property_count: 5
  slug: mostrecommendedbooks-com-book-recommenders-response
- name: ListResponse
  property_count: 6
  slug: mostrecommendedbooks-com-list-response
- name: ListsIndexResponse
  property_count: 4
  slug: mostrecommendedbooks-com-lists-index-response
- name: PersonRecommendationsResponse
  property_count: 6
  slug: mostrecommendedbooks-com-person-recommendations-response
- name: SeriesReadingOrderResponse
  property_count: 6
  slug: mostrecommendedbooks-com-series-reading-order-response
- name: SummaryResponse
  property_count: 7
  slug: mostrecommendedbooks-com-summary-response
jsonld:
- class_count: 4
  name: Mostrecommendedbooks Com Context
  property_count: 15
  slug: mostrecommendedbooks-com-context
layout: provider
modified: '2026-11-18'
name: Most Recommended Books
nav: Providers
network: true
overview: 'Most Recommended Books publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Books API, Lists API, People API, and 2 more. Tagged areas include Book, Recommendations, Reading Lists, Summary, and Literature.


  The Most Recommended Books catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Most Recommended Books'' developer surface includes engineering blog, API reference, and 15 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Most Recommended Books API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: mostrecommendedbooks-com-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 36.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.1
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Most Recommended Books Domain Security
  slug: mostrecommendedbooks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mostrecommendedbooks-com
tags:
- Book
- Recommendations
- Reading Lists
- Summary
- Literature
- Company
website: https://mostrecommendedbooks.com/
---
