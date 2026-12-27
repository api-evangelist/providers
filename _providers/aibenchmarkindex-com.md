---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 90
  human_in_the_loop: 5
  name: AI Benchmark Index Agentic Access
  operation_count: 144
  slug: aibenchmarkindex-com-agentic-access
  summary_line: 144 operations · 90 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://aibenchmarkindex.com/api/v1
  baseurl_source: declared
  description: The Admin API from AI Benchmark Index — 95 operation(s) for admin.
  name: AI Benchmark Index Admin API
  slug: aibenchmarkindex-com-admin-api
- baseURL: https://aibenchmarkindex.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Categories API from AI Benchmark Index — 1 operation(s) for categories.
  name: AI Benchmark Index Categories API
  slug: aibenchmarkindex-com-categories-api
- baseURL: https://aibenchmarkindex.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Listings API from AI Benchmark Index — 2 operation(s) for listings.
  name: AI Benchmark Index Listings API
  slug: aibenchmarkindex-com-listings-api
- baseURL: https://aibenchmarkindex.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Places API from AI Benchmark Index — 1 operation(s) for places.
  name: AI Benchmark Index Places API
  slug: aibenchmarkindex-com-places-api
- baseURL: https://aibenchmarkindex.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Product Categories API from AI Benchmark Index — 1 operation(s) for product categories.
  name: AI Benchmark Index Product Categories API
  slug: aibenchmarkindex-com-product-categories-api
- baseURL: https://aibenchmarkindex.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Products API from AI Benchmark Index — 2 operation(s) for products.
  name: AI Benchmark Index Products API
  slug: aibenchmarkindex-com-products-api
- baseURL: https://aibenchmarkindex.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Sources API from AI Benchmark Index — 1 operation(s) for sources.
  name: AI Benchmark Index Sources API
  slug: aibenchmarkindex-com-sources-api
- baseURL: https://aibenchmarkindex.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from AI Benchmark Index — 1 operation(s) for stats.
  name: AI Benchmark Index Stats API
  slug: aibenchmarkindex-com-stats-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/aibenchmarkindex-com/agentic-access/aibenchmarkindex-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aibenchmarkindex-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aibenchmarkindex-com/rules/aibenchmarkindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aibenchmarkindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aibenchmarkindex-com/json-ld/aibenchmarkindex-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aibenchmarkindex-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/aibenchmarkindex-com/vocabulary/aibenchmarkindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aibenchmarkindex-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aibenchmarkindex-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aibenchmarkindex-com/data-model/aibenchmarkindex-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aibenchmarkindex-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/aibenchmarkindex-com/security/aibenchmarkindex-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aibenchmarkindex-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/aibenchmarkindex-com/errors/aibenchmarkindex-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aibenchmarkindex-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aibenchmarkindex-com/conformance/aibenchmarkindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aibenchmarkindex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aibenchmarkindex-com/llms/aibenchmarkindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aibenchmarkindex-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aibenchmarkindex-com/a2a/aibenchmarkindex-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aibenchmarkindex-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/aibenchmarkindex-com/mcp/aibenchmarkindex-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aibenchmarkindex-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aibenchmarkindex-com/mcp/aibenchmarkindex-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aibenchmarkindex-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aibenchmarkindex-com/well-known/aibenchmarkindex-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aibenchmarkindex-com-security.txt
- group: agent
  href: https://artifacts.apis.io/aibenchmarkindex-com/well-known/aibenchmarkindex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aibenchmarkindex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aibenchmarkindex-com/hosts/aibenchmarkindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aibenchmarkindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aibenchmarkindex-com/vendors/aibenchmarkindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aibenchmarkindex-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://aibenchmarkindex.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aibenchmarkindex.com/developers
- group: auth
  href: https://artifacts.apis.io/aibenchmarkindex-com/security/aibenchmarkindex-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aibenchmarkindex-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aibenchmarkindex-com/security/aibenchmarkindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aibenchmarkindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aibenchmarkindex.com/
- group: docs
  title: ''
  type: APIReference
  url: https://aibenchmarkindex.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://aibenchmarkindex.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://aibenchmarkindex.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aibenchmarkindex.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aibenchmarkindex.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://aibenchmarkindex.com/guides/how-to-choose-an-ai-benchmark.md
- group: commercial
  href: https://artifacts.apis.io/aibenchmarkindex-com/terms/aibenchmarkindex-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aibenchmarkindex-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aibenchmarkindex-com/privacy/aibenchmarkindex-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aibenchmarkindex-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aibenchmarkindex-com/eligibility/aibenchmarkindex-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aibenchmarkindex-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aibenchmarkindex-com/data-license/aibenchmarkindex-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aibenchmarkindex-com-data-license.yml
created: '2026-11-01'
description: AI Benchmark Index provides an open, searchable catalog of AI benchmarks. It lists 270 benchmarks, allowing comparison of data licenses, scoring methods, and reported results. Users can explore benchmarks by region, access guides on selecting appropriate benchmarks, and view pricing and support information.
image: https://aibenchmarkindex.com/og
json_schemas:
- name: CategoryNode
  property_count: 5
  slug: aibenchmarkindex-com-category-node
- name: ListingItem
  property_count: 15
  slug: aibenchmarkindex-com-listing-item
- name: Listing
  property_count: 27
  slug: aibenchmarkindex-com-listing
- name: Meta
  property_count: 2
  slug: aibenchmarkindex-com-meta
- name: Page
  property_count: 5
  slug: aibenchmarkindex-com-page
- name: PlaceNode
  property_count: 7
  slug: aibenchmarkindex-com-place-node
- name: ProductCategory
  property_count: 7
  slug: aibenchmarkindex-com-product-category
- name: Product
  property_count: 19
  slug: aibenchmarkindex-com-product
- name: Source
  property_count: 6
  slug: aibenchmarkindex-com-source
- name: Stats
  property_count: 7
  slug: aibenchmarkindex-com-stats
jsonld:
- class_count: 11
  name: Aibenchmarkindex Com Context
  property_count: 65
  slug: aibenchmarkindex-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at aibenchmarkindex.com.
  name: AI Benchmark Index MCP Server
  slug: aibenchmarkindex-com-mcp-yml
modified: '2026-11-01'
name: AI Benchmark Index
nav: Providers
network: true
overview: 'AI Benchmark Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Admin API, Categories API, Listings API, and 5 more. Tagged areas include Artificial Intelligence, Benchmarks, Data, Open, and Searchable.


  The AI Benchmark Index catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Benchmark Index''s developer surface includes documentation, API reference, pricing, support, getting-started guide, and 27 more developer resources.'
plans:
- name: AI Benchmark Index Plans Pricing
  plan_count: 0
  slug: aibenchmarkindex-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: AI Benchmark Index Rate Limits
  slug: aibenchmarkindex-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: AI Benchmark Index API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: aibenchmarkindex-com-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 45.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.5
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 63.4
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/aibenchmarkindex-com/aibenchmarkindex-com-2026-12-08T092055.png
security:
- kind: authentication
  name: AI Benchmark Index Authentication
  slug: aibenchmarkindex-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AI Benchmark Index Domain Security
  slug: aibenchmarkindex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Benchmark Index Vulnerability Disclosure
  slug: aibenchmarkindex-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: get-listing
  slug: aibenchmarkindex-com-get-listing
  url: https://artifacts.apis.io/aibenchmarkindex-com/skills/aibenchmarkindex-com-get-listing.md
- name: get-stats
  slug: aibenchmarkindex-com-get-stats
  url: https://artifacts.apis.io/aibenchmarkindex-com/skills/aibenchmarkindex-com-get-stats.md
- name: list-categories
  slug: aibenchmarkindex-com-list-categories
  url: https://artifacts.apis.io/aibenchmarkindex-com/skills/aibenchmarkindex-com-list-categories.md
- name: list-places
  slug: aibenchmarkindex-com-list-places
  url: https://artifacts.apis.io/aibenchmarkindex-com/skills/aibenchmarkindex-com-list-places.md
- name: list-sources
  slug: aibenchmarkindex-com-list-sources
  url: https://artifacts.apis.io/aibenchmarkindex-com/skills/aibenchmarkindex-com-list-sources.md
- name: search-listings
  slug: aibenchmarkindex-com-search-listings
  url: https://artifacts.apis.io/aibenchmarkindex-com/skills/aibenchmarkindex-com-search-listings.md
slug: aibenchmarkindex-com
tags:
- Artificial Intelligence
- Benchmarks
- Data
- Open
- Searchable
- Index
website: https://aibenchmarkindex.com/
---
