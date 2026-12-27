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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Extensis Agentic Access
  operation_count: 4
  slug: extensis-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://doc.extensis.com/api/portfolio/rest/index.html
  baseurl_source: declared
  description: The Assets API from Extensis — 2 operation(s) for assets.
  name: Extensis Assets API
  slug: extensis-assets-api
- baseURL: https://doc.extensis.com/api/portfolio/rest/index.html
  baseurl_source: declared
  description: The Catalogs API from Extensis — 1 operation(s) for catalogs.
  name: Extensis Catalogs API
  slug: extensis-catalogs-api
- baseURL: https://doc.extensis.com/api/portfolio/rest/index.html
  baseurl_source: declared
  description: The Search API from Extensis — 1 operation(s) for search.
  name: Extensis Search API
  slug: extensis-search-api
artifact_total: 22
collections:
- collection_type: open
  name: Extensis Portfolio Assets API
  slug: open-extensis-assets-api
- collection_type: open
  name: Extensis Portfolio Assets Catalogs API
  slug: open-extensis-catalogs-api
- collection_type: open
  name: Extensis Portfolio Assets Search API
  slug: open-extensis-search-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/wags/PortfolioRestToken/issues
- group: agent
  href: https://artifacts.apis.io/extensis/agentic-access/extensis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/extensis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/extensis/security/extensis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/extensis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/extensis/security/extensis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extensis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/extensis/authentication/extensis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extensis-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.extensis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.extensis.com/support/developers
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/wags
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/extensis/
- group: company
  title: ''
  type: Blog
  url: https://www.extensis.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.extensis.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.extensis.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/extensis
- group: company
  title: ''
  type: Newsroom
  url: https://www.extensis.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.extensis.com/help-and-support
- group: commercial
  href: https://artifacts.apis.io/extensis/plans/extensis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extensis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/extensis/rate-limits/extensis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/extensis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/extensis/finops/extensis-finops.yml
  title: ''
  type: FinOps
  url: finops/extensis-finops.yml
created: 2026-06-13
description: Digital asset and font management platform with a REST API for organizing and distributing creative assets, managing font licenses, and integrating with design workflows
examples:
- key_count: 4
  name: Get Asset Response
  slug: get-asset-response
- key_count: 1
  name: List Catalogs Response
  slug: list-catalogs-response
- key_count: 4
  name: Search Assets Request
  slug: search-assets-request
- key_count: 1
  name: Search Assets Response
  slug: search-assets-response
finops:
- has_sources: false
  method: generated
  name: Extensis Finops
  primary_unit: ''
  service_category: ''
  slug: extensis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/extensis.png
json_schemas:
- name: Asset
  property_count: 4
  slug: asset
- name: Catalog
  property_count: 2
  slug: catalog
- name: ErrorResponse
  property_count: 3
  slug: error-response
jsonld:
- class_count: 9
  name: Extensis Context
  property_count: 9
  slug: extensis-context
layout: provider
modified: '2026-06-13'
name: Extensis
nav: Providers
network: true
overview: 'Extensis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Assets API, Catalogs API, and Search API. Tagged areas include Digital Asset Management, Font Management, Creative Assets, Font Licensing, and Design Workflows.


  The Extensis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Extensis'' developer surface includes authentication, documentation, engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: Extensis Plans Pricing
  plan_count: 3
  slug: extensis-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Extensis Rate Limits
  slug: extensis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Extensis — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: extensis-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 31.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 53.9
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/extensis/extensis-2026-06-20T180946.png
security:
- kind: authentication
  name: Extensis Authentication
  slug: extensis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Extensis Domain Security
  slug: extensis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Extensis Trust Center
  slug: extensis-trust-center
  summary_line: SOC 2, ISO 27001
slug: extensis
tags:
- Digital Asset Management
- Font Management
- Creative Assets
- Font Licensing
- Design Workflows
website: https://www.extensis.com/
---
