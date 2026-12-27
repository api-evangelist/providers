---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The API Stack Directory is a searchable catalog of 213+ API tools and services organized into 50+ categories. Each listing includes descriptions, features, pricing, screenshots, and external links to '
  name: API Stack Directory
  slug: api-stack-directory
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/api-stack/plans/api-stack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-stack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/api-stack/rate-limits/api-stack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-stack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api-stack/finops/api-stack-finops.yml
  title: ''
  type: FinOps
  url: finops/api-stack-finops.yml
- group: auth
  href: https://artifacts.apis.io/api-stack/security/api-stack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-stack-domain-security.yml
- group: design
  href: https://artifacts.apis.io/api-stack/conformance/api-stack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-stack-conformance.yml
- group: agent
  href: https://artifacts.apis.io/api-stack/well-known/api-stack-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/api-stack-well-known.yml
- group: build
  href: https://artifacts.apis.io/api-stack/packages/api-stack-packages.yml
  title: ''
  type: Packages
  url: packages/api-stack-packages.yml
- group: agent
  href: https://artifacts.apis.io/api-stack/llms/api-stack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-stack-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compliance.apideck.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.apistack.io/partner/request
- group: start
  title: ''
  type: Login
  url: https://www.apistack.io/partner/login
- group: company
  title: ''
  type: Website
  url: https://www.apistack.io/
- group: other
  title: ''
  type: Categories
  url: https://www.apistack.io/categories/all
- group: other
  title: ''
  type: APIGateways
  url: https://www.apistack.io/category/api-gateways
- group: other
  title: ''
  type: APIManagement
  url: https://www.apistack.io/category/api-management
- group: other
  title: ''
  type: APIDesign
  url: https://www.apistack.io/category/api-design
- group: auth
  title: ''
  type: APIAuthentication
  url: https://www.apistack.io/category/api-authentication
- group: docs
  title: ''
  type: DeveloperDocumentationCategory
  url: https://www.apistack.io/category/developer-documentation
- group: other
  title: ''
  type: APIDirectories
  url: https://www.apistack.io/category/directories
- group: docs
  title: ''
  type: APISpecifications
  url: https://www.apistack.io/category/api-specifications
- group: other
  href: https://artifacts.apis.io/api-stack/privacy/api-stack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/api-stack-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: apistack.io is a 213-listing directory website with no developer surface of its own — /docs, /api-docs and /pricing all return 404, the 268-URL sitemap contains no developer, reference or pricing page, and no /.well-known/ document is served; the one machine-readable endpoint on the host, /api/graphql, is the Apideck Ecosystem platform backend that apistack.io runs on as a tenant (its schema is Marketplace/Listing/Partner plus Unify/Vault/Connection types), is disallowed in robots.txt, and is therefore catalogued under Apideck rather than credited to API Stack.
  evidence:
  - status: 404
    url: https://www.apistack.io/docs
  - status: 404
    url: https://www.apistack.io/api-docs
  - status: 404
    url: https://www.apistack.io/pricing
  - status: 404
    url: https://www.apistack.io/.well-known/api-catalog
  - status: 200
    url: https://www.apistack.io/sitemap.xml
  - status: 200
    url: https://www.apistack.io/api/graphql
  reason: no-developer-program
  state: none
created: '2025-01-08'
description: 'API Stack is a free, public directory and discovery platform for third-party API tooling, built and operated by Apideck B.V. as a tenant of its own Apideck Ecosystem marketplace platform. It catalogs 213 API tools and services across 46 published category pages spanning the whole API lifecycle: gateways, management, design, authentication, developer portals, documentation, specifications, testing, mocking, security, monitoring, analytics, billing, frameworks, linters and directories, with per-tool listing pages carrying descriptions, screenshots and outbound links so developers can shortlist and compare tooling. API Stack is a discovery surface rather than an API product: it publishes no developer portal, API reference, machine-readable contract, SDK, pricing page or terms of service of its own, and sits alongside Apideck''s API Tracker, Open Banking Tracker and SaaS Blocks properties.'
features:
- description: Comprehensive listing of API tools and services across 50+ categories with descriptions, features, and pricing.
  name: 213+ Tools Catalog
- description: Organized categories for browsing by API lifecycle stage including design, development, testing, security, and monitoring.
  name: Category Browsing
- description: Full-text search to find specific API tools matching developer requirements.
  name: Search and Discovery
- description: Detailed listing pages with features, pricing, and screenshots to help compare similar tools.
  name: Tool Comparison
- description: Built and maintained by Apideck as part of the broader API ecosystem alongside API Tracker and Open Banking Tracker.
  name: Powered by Apideck
finops:
- has_sources: false
  method: generated
  name: API Stack Finops
  primary_unit: request
  service_category: API
  slug: api-stack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api-stack.png
layout: provider
modified: '2026-09-02'
name: API Stack
nav: Providers
network: true
overview: 'API Stack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Design, API Directory, API Gateways, API Management, and API Monitoring.


  API Stack''s developer surface includes signup flow and 20 more developer resources.'
plans:
- name: API Stack Plans Pricing
  plan_count: 0
  slug: api-stack-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: API Stack Rate Limits
  slug: api-stack-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 12.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/api-stack/api-stack-2026-06-20T172221.png
security:
- kind: domain-security
  name: API Stack Domain Security
  slug: api-stack-domain-security
  summary_line: TLSv1.3 · HSTS
slug: api-stack
tags:
- API Design
- API Directory
- API Gateways
- API Management
- API Monitoring
- API Security
- API Testing
- API Tools
- Apideck
- Developer Tools
- Directory
- Discovery
use_cases:
- description: Developers and architects find and evaluate API tools across all stages of the API lifecycle.
  name: API Tooling Discovery
- description: Compare API gateway options from open source to enterprise to find the right solution for infrastructure needs.
  name: API Gateway Selection
- description: Discover API security testing, authentication, and monitoring tools for securing API programs.
  name: API Security Tool Research
- description: Explore API design tools, editors, and specification validators to improve API development workflows.
  name: API Design Tool Evaluation
- description: Research developer portal platforms and documentation tools for publishing API programs.
  name: Developer Portal Platforms
website: https://www.apistack.io/
---
