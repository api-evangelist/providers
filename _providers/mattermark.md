---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mattermark Agentic Access
  operation_count: 11
  slug: mattermark-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: 'GraphQL access to the Mattermark dataset using the Mattermark Search Filter Language (MSFL) for complex company and investor queries. Read-only: the published schema declares 57 types under a single R'
  name: Mattermark GraphQL API
  slug: mattermark-graphql-api
- baseURL: https://api.mattermark.com/
  baseurl_source: declared
  description: The Companies API from Mattermark — 5 operation(s) for companies.
  name: Mattermark Companies API
  phrasing_intents:
  - id: get_companies
    intent: Search companies by name, domain or industry
    question: Which companies have a Mattermark score above 70?
  - id: get_company
    intent: Get a company's profile
    question: What is the Mattermark score and momentum of a company?
  - id: get_company_stories
    intent: Get news articles about a company
    question: What news is being published about a company?
  - id: get_similar_companies
    intent: Find companies similar to one
    question: Which companies are most similar to a given company?
  - id: get_company_personnel
    intent: Get key people at a company
    question: Who are the key personnel at a company?
  phrasing_ops: 5
  slug: mattermark-companies-api
- baseURL: https://api.mattermark.com/
  baseurl_source: declared
  description: The Complex Queries API from Mattermark — 1 operation(s) for complex queries.
  name: Mattermark Complex Queries API
  phrasing_intents:
  - id: query_investors
    intent: Run a complex investor query
    question: How do I find investors matching a complex filter?
  phrasing_ops: 1
  slug: mattermark-complex-queries-api
- baseURL: https://api.mattermark.com/
  baseurl_source: declared
  description: The Funding Events API from Mattermark — 1 operation(s) for funding events.
  name: Mattermark Funding Events API
  phrasing_intents:
  - id: searchFunding
    intent: List funding events
    question: Which companies raised a certain amount of funding?
  phrasing_ops: 1
  slug: mattermark-funding-events-api
- baseURL: https://api.mattermark.com/
  baseurl_source: declared
  description: The Investors API from Mattermark — 2 operation(s) for investors.
  name: Mattermark Investors API
  phrasing_intents:
  - id: get_investor
    intent: Get an investor's profile and portfolio stats
    question: How big is a particular investor's portfolio?
  - id: get_investor_portfolio
    intent: List an investor's portfolio companies
    question: Which companies does a given investor hold?
  phrasing_ops: 2
  slug: mattermark-investors-api
- baseURL: https://api.mattermark.com/
  baseurl_source: declared
  description: The Search API from Mattermark — 1 operation(s) for search.
  name: Mattermark Search API
  phrasing_intents:
  - id: search
    intent: Search for companies or investors
    question: How do I find a company or investor by name or domain?
  phrasing_ops: 1
  slug: mattermark-search-api
- baseURL: https://api.mattermark.com/
  baseurl_source: declared
  description: The Utilities API from Mattermark — 1 operation(s) for utilities.
  name: Mattermark Utilities API
  phrasing_intents:
  - id: quota
    intent: Check how many API requests remain
    question: How many API requests do I have left before my quota resets?
  phrasing_ops: 1
  slug: mattermark-utilities-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/mattermark/capabilities/mattermark-capability-edges.yml
  title: Mattermark Business Capability Map
  type: CapabilityMap
  url: capabilities/mattermark-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mattermark/agentic-access/mattermark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mattermark-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://mattermark.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mattermark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mattermark.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.mattermark.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mattermark.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mattermark.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mattermark.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mattermark.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://mattermark.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mattermark
- group: agent
  href: https://artifacts.apis.io/mattermark/llms/mattermark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mattermark-llms.txt
- group: auth
  href: https://artifacts.apis.io/mattermark/authentication/mattermark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mattermark-authentication.yml
- group: design
  href: https://artifacts.apis.io/mattermark/conventions/mattermark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mattermark-conventions.yml
- group: design
  href: https://artifacts.apis.io/mattermark/errors/mattermark-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mattermark-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/mattermark/rate-limits/mattermark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mattermark-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mattermark/lifecycle/mattermark-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mattermark-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mattermark/changelog/mattermark-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mattermark-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mattermark/mcp/mattermark-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mattermark-mcp.yml
- group: build
  href: https://artifacts.apis.io/mattermark/mcp/mattermark-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mattermark-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/mattermark/packages/mattermark-packages.yml
  title: ''
  type: Packages
  url: packages/mattermark-packages.yml
- group: design
  href: https://artifacts.apis.io/mattermark/conformance/mattermark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mattermark-conformance.yml
- group: design
  href: https://artifacts.apis.io/mattermark/data-model/mattermark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mattermark-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mattermark/security/mattermark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mattermark-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/mattermark/openapi/_original/mattermark-rest-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/mattermark-rest-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/mattermark/graphql/mattermark.graphql
  title: ''
  type: GraphQL
  url: graphql/mattermark.graphql
- group: other
  href: https://artifacts.apis.io/mattermark/overlays/mattermark-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mattermark-rest-api-overlay.yaml
- group: start
  href: https://artifacts.apis.io/mattermark/sandbox/mattermark-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mattermark-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/mattermark/plans/mattermark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mattermark-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mattermark/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/mattermark/terms/mattermark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mattermark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mattermark/privacy/mattermark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mattermark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mattermark/eligibility/mattermark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mattermark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mattermark/ai-preferences/mattermark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mattermark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mattermark/data-license/mattermark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mattermark-data-license.yml
created: '2026-07-17'
description: Mattermark is a business-intelligence platform for data-driven deal making, providing profiles on roughly four million companies and twenty million key contacts along with their investors, funding events, and news. Relaunched as an independent company, Mattermark exposes its dataset through a REST API (api.mattermark.com) and a GraphQL API (eapi.mattermark.com), both authenticated with a Bearer API key and queryable with the Mattermark Search Filter Language (MSFL). Originally an a16z / Slow Ventures / Version One Ventures-backed startup, it is tracked in the API Evangelist network as a company profile.
finops:
- has_sources: true
  method: derived
  name: Mattermark Finops
  primary_unit: user
  service_category: ''
  slug: mattermark-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mattermark.png
layout: provider
modified: '2026-09-16'
name: Mattermark
nav: Providers
network: true
overview: 'Mattermark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Companies API, Complex Queries API, Funding Events API, and 4 more. Tagged areas include Company, Business Intelligence, Company Data, Investor, and Funding.


  The Mattermark catalog on APIs.io includes 1 Spectral governance ruleset.


  Mattermark''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, authentication, changelog, and 29 more developer resources.'
plans:
- name: Mattermark Plans Pricing
  plan_count: 4
  slug: mattermark-plans-pricing
- name: Mattermark Price Estimates
  plan_count: 0
  slug: mattermark-price-estimates
random_paper: 0
rate_limits:
- limit_count: 0
  name: Mattermark Rate Limits
  slug: mattermark-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Mattermark API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: mattermark-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.07
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mattermark/mattermark-2026-07-25T230426.png
security:
- kind: authentication
  name: Mattermark Authentication
  slug: mattermark-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Mattermark Domain Security
  slug: mattermark-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: Look up a company and enrich it from Mattermark
  slug: mattermark-company-lookup-and-enrich
  url: https://artifacts.apis.io/mattermark/skills/mattermark-company-lookup-and-enrich.md
- name: Analyse an investor's portfolio and funding activity with Mattermark
  slug: mattermark-investor-portfolio-and-funding
  url: https://artifacts.apis.io/mattermark/skills/mattermark-investor-portfolio-and-funding.md
slug: mattermark
tags:
- Company
- Business Intelligence
- Company Data
- Investor
- Funding
- Sales Intelligence
- Market Research
website: https://mattermark.com
---
