---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Fumadocs Agentic Access
  operation_count: 8
  slug: fumadocs-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 2
apis:
- description: Fumadocs is an open-source documentation framework built on Next.js and React for creating fast, modern developer documentation sites. It provides a full stack of composable packages including fumadoc
  name: Fumadocs
  slug: fumadocs
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: HTTP proxy endpoints that forward requests to external API servers on behalf of the browser-based OpenAPI playground to avoid CORS issues.
  name: Fumadocs Proxy API
  slug: fumadocs-proxy-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Search endpoints for querying documentation content. Results include pages, headings, and text segments ranked by relevance.
  name: Fumadocs Search API
  slug: fumadocs-search-api
artifact_total: 18
collections:
- collection_type: open
  name: Fumadocs OpenAPI Proxy API
  slug: open-fumadocs-openapi-proxy
- collection_type: open
  name: Fumadocs OpenAPI Proxy API
  slug: open-fumadocs-proxy-api
- collection_type: open
  name: Fumadocs OpenAPI Proxy Search API
  slug: open-fumadocs-search-api
- collection_type: open
  name: Fumadocs Search API
  slug: open-fumadocs-search
common:
- group: commercial
  href: https://artifacts.apis.io/fumadocs/plans/fumadocs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fumadocs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fumadocs/rate-limits/fumadocs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fumadocs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fumadocs/finops/fumadocs-finops.yml
  title: ''
  type: FinOps
  url: finops/fumadocs-finops.yml
- group: agent
  href: https://artifacts.apis.io/fumadocs/agentic-access/fumadocs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fumadocs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fumadocs/security/fumadocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fumadocs-domain-security.yml
- group: company
  title: Fumadocs
  type: Website
  url: https://fumadocs.dev
- group: docs
  title: Fumadocs Documentation
  type: Documentation
  url: https://fumadocs.dev/docs
- group: build
  title: Fumadocs GitHub Repository
  type: GitHub
  url: https://github.com/fuma-nama/fumadocs
- group: docs
  title: Fumadocs UI Components
  type: Documentation
  url: https://fumadocs.dev/docs/ui/components
- group: docs
  title: Fumadocs Search Documentation
  type: Documentation
  url: https://fumadocs.dev/docs/headless/search/orama
- group: docs
  title: Fumadocs OpenAPI Documentation
  type: Documentation
  url: https://fumadocs.dev/docs/ui/openapi
- group: other
  title: fumadocs-core on npm
  type: Distribution
  url: https://www.npmjs.com/package/fumadocs-core
- group: other
  title: fumadocs-ui on npm
  type: Distribution
  url: https://www.npmjs.com/package/fumadocs-ui
- group: other
  title: fumadocs-openapi on npm
  type: Distribution
  url: https://www.npmjs.com/package/fumadocs-openapi
- group: commercial
  title: Fumadocs License (MIT)
  type: License
  url: https://github.com/fuma-nama/fumadocs/blob/main/LICENSE
- group: docs
  href: https://artifacts.apis.io/fumadocs/json-schema/fumadocs-page-tree-schema.json
  title: Fumadocs Page Tree Schema
  type: JSONSchema
  url: json-schema/fumadocs-page-tree-schema.json
- group: docs
  href: https://artifacts.apis.io/fumadocs/json-schema/fumadocs-page-schema.json
  title: Fumadocs Page Frontmatter Schema
  type: JSONSchema
  url: json-schema/fumadocs-page-schema.json
- group: docs
  href: https://artifacts.apis.io/fumadocs/json-schema/fumadocs-meta-schema.json
  title: Fumadocs Meta Schema
  type: JSONSchema
  url: json-schema/fumadocs-meta-schema.json
- group: design
  href: https://artifacts.apis.io/fumadocs/json-ld/fumadocs-context.jsonld
  title: Fumadocs JSON-LD Context
  type: JSONLD
  url: json-ld/fumadocs-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://fumadocs.dev/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/fumadocs/data-license/fumadocs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fumadocs-data-license.yml
created: '2026-03-18'
description: Fumadocs is a modern documentation framework built on Next.js for building developer documentation sites. It provides a complete set of composable packages for content loading, navigation tree generation, full-text search, UI components, and interactive API reference generation from OpenAPI specifications.
finops:
- has_sources: true
  method: generated
  name: Fumadocs Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: fumadocs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fumadocs.png
json_schemas:
- name: Fumadocs Meta
  property_count: 7
  slug: fumadocs-meta
- name: Fumadocs Page
  property_count: 5
  slug: fumadocs-page
- name: Fumadocs Page Tree
  property_count: 4
  slug: fumadocs-page-tree
- name: Fumadocs Search Result
  property_count: 5
  slug: fumadocs-search-result
jsonld:
- class_count: 0
  name: Fumadocs Context
  property_count: 7
  slug: fumadocs-context
layout: provider
modified: '2026-05-19'
name: Fumadocs
nav: Providers
network: true
overview: 'Fumadocs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Proxy API, Search API, and 1 more. Tagged areas include Documentation, Framework, Next.js, and React.


  The Fumadocs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fumadocs'' developer surface includes documentation, GitHub presence, engineering blog, and 18 more developer resources.'
plans:
- name: Fumadocs Plans Pricing
  plan_count: 1
  slug: fumadocs-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Fumadocs Rate Limits
  slug: fumadocs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Fumadocs — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: fumadocs-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.7
    catalog_earned_first_party: 0.0
    catalog_gap: 70.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 62.7
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 25.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fumadocs/fumadocs-2026-06-20T181650.png
security:
- kind: domain-security
  name: Fumadocs Domain Security
  slug: fumadocs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fumadocs
tags:
- Documentation
- Framework
- Next.js
- React
website: https://fumadocs.dev
---
