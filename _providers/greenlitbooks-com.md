---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Greenlit Books Agentic Access
  operation_count: 22
  slug: greenlitbooks-com-agentic-access
  summary_line: 22 operations
api_count: 2
apis:
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Books API from Greenlit Books — 2 operation(s) for books.
  name: Greenlit Books Books API
  slug: greenlitbooks-com-books-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Catalog API from Greenlit Books — 1 operation(s) for catalog.
  name: Greenlit Books Catalog API
  slug: greenlitbooks-com-catalog-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Cite API from Greenlit Books — 1 operation(s) for cite.
  name: Greenlit Books Cite API
  slug: greenlitbooks-com-cite-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Claims API from Greenlit Books — 2 operation(s) for claims.
  name: Greenlit Books Claims API
  slug: greenlitbooks-com-claims-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Concepts API from Greenlit Books — 1 operation(s) for concepts.
  name: Greenlit Books Concepts API
  slug: greenlitbooks-com-concepts-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Greenlit Books API API from Greenlit Books — 1 operation(s) for greenlit books api.
  name: Greenlit Books Greenlit Books API
  slug: greenlitbooks-com-greenlit-books-api-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Pages API from Greenlit Books — 2 operation(s) for pages.
  name: Greenlit Books Pages API
  slug: greenlitbooks-com-pages-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Search API from Greenlit Books — 1 operation(s) for search.
  name: Greenlit Books Search API
  slug: greenlitbooks-com-search-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Series API from Greenlit Books — 2 operation(s) for series.
  name: Greenlit Books Series API
  slug: greenlitbooks-com-series-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Terms API from Greenlit Books — 2 operation(s) for terms.
  name: Greenlit Books Terms API
  slug: greenlitbooks-com-terms-api
- baseURL: https://greenlitbooks.com/api/v1
  baseurl_source: declared
  description: The Topics API from Greenlit Books — 1 operation(s) for topics.
  name: Greenlit Books Topics API
  slug: greenlitbooks-com-topics-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/greenlitbooks-com/capabilities/greenlitbooks-com-capability-edges.yml
  title: Greenlit Books Business Capability Map
  type: CapabilityMap
  url: capabilities/greenlitbooks-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/greenlitbooks-com/agentic-access/greenlitbooks-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/greenlitbooks-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/greenlitbooks-com/plans/greenlitbooks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greenlitbooks-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/greenlitbooks-com/rules/greenlitbooks-com-rules.yml
  title: ''
  type: Spectral
  url: rules/greenlitbooks-com-rules.yml
- group: design
  href: https://artifacts.apis.io/greenlitbooks-com/json-ld/greenlitbooks-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/greenlitbooks-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/greenlitbooks-com/vocabulary/greenlitbooks-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/greenlitbooks-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/greenlitbooks-com/data-model/greenlitbooks-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/greenlitbooks-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/greenlitbooks-com/changelog/greenlitbooks-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/greenlitbooks-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/greenlitbooks-com/errors/greenlitbooks-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/greenlitbooks-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/greenlitbooks-com/conformance/greenlitbooks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greenlitbooks-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/greenlitbooks-com/llms/greenlitbooks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greenlitbooks-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/greenlitbooks-com/well-known/greenlitbooks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greenlitbooks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/greenlitbooks-com/hosts/greenlitbooks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenlitbooks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/greenlitbooks-com/vendors/greenlitbooks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greenlitbooks-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greenlitbooks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greenlitbooks.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://greenlitbooks.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://greenlitbooks.com/guides/grok-bot-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://greenlitbooks.com/developers
- group: auth
  href: https://artifacts.apis.io/greenlitbooks-com/security/greenlitbooks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenlitbooks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greenlitbooks.com/
created: '2026-11-10'
description: Greenlit Books is an independent publisher of practical AI books for operators, engineers, and leaders. They provide hands‑on guides on building, governing, and understanding AI systems, with titles available free on Kindle Unlimited and for purchase. The company emphasizes checkable claims and real‑world applicability, targeting technical audiences seeking actionable knowledge.
image: https://greenlitbooks.com/opengraph-image?a2e41f8fac6c6cb0
json_schemas:
- name: BookDetail
  property_count: 7
  slug: greenlitbooks-com-book-detail
- name: Book
  property_count: 20
  slug: greenlitbooks-com-book
- name: ClaimSearchResult
  property_count: 6
  slug: greenlitbooks-com-claim-search-result
- name: SearchResult
  property_count: 3
  slug: greenlitbooks-com-search-result
- name: Term
  property_count: 16
  slug: greenlitbooks-com-term
- name: Topic
  property_count: 7
  slug: greenlitbooks-com-topic
jsonld:
- class_count: 18
  name: Greenlitbooks Com Context
  property_count: 96
  slug: greenlitbooks-com-context
layout: provider
modified: '2026-11-10'
name: Greenlit Books
nav: Providers
network: true
overview: 'Greenlit Books publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Books API, Catalog API, Cite API, and 8 more. Tagged areas include Publishing, Artificial Intelligence, Books, Technical, and Education.


  The Greenlit Books catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Greenlit Books'' developer surface includes changelog, documentation, getting-started guide, API reference, and 17 more developer resources.'
plans:
- name: Greenlit Books Plans Pricing
  plan_count: 3
  slug: greenlitbooks-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Greenlit Books API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: greenlitbooks-com-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    base: 44.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 27.9
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/greenlitbooks-com/greenlitbooks-com-2026-12-08T213240.png
security:
- kind: domain-security
  name: Greenlit Books Domain Security
  slug: greenlitbooks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: greenlitbooks-com
tags:
- Publishing
- Artificial Intelligence
- Books
- Technical
- Education
- Company
website: https://greenlitbooks.com/
---
