---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.amazonscraperapi.com
  baseurl_source: declared
  description: The Amazon API from Amazon Scraper API — 3 operation(s) for amazon.
  name: Amazon Scraper API Amazon API
  phrasing_intents:
  - id: getProduct
    intent: Get structured data for one Amazon product
    question: Can I pull the structured product details for a single ASIN?
  - id: getSearch
    intent: Get Amazon search results for a keyword
    question: What are the top Amazon search results for a keyword?
  - id: createBatch
    intent: Submit a batch of Amazon jobs
    question: Can I submit many product and search jobs at once?
  phrasing_ops: 3
  slug: amazon-scraper-api-amazon-api
artifact_total: 12
asyncapis:
- description: ''
  name: Amazon Scraper Api Webhooks
  slug: amazon-scraper-api-webhooks
common:
- group: other
  href: https://artifacts.apis.io/amazon-scraper-api/capabilities/amazon-scraper-api-capability-edges.yml
  title: Amazon Scraper API Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-scraper-api-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://amazonscraperapi.com
- group: auth
  href: https://artifacts.apis.io/amazon-scraper-api/security/amazon-scraper-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-scraper-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-scraper-api/authentication/amazon-scraper-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-scraper-api-authentication.yml
- group: build
  href: https://artifacts.apis.io/amazon-scraper-api/packages/amazon-scraper-api-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-scraper-api-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-scraper-api/packages/amazon-scraper-api-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-scraper-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-scraper-api/well-known/amazon-scraper-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-scraper-api-well-known.yml
- group: agent
  href: https://artifacts.apis.io/amazon-scraper-api/mcp/amazon-scraper-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-scraper-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/amazon-scraper-api/mcp/amazon-scraper-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-scraper-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-scraper-api/llms/amazon-scraper-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-scraper-api-llms.txt
- group: other
  href: https://artifacts.apis.io/amazon-scraper-api/overlays/amazon-scraper-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-scraper-api-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-scraper-api/conformance/amazon-scraper-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-scraper-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-scraper-api/errors/amazon-scraper-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-scraper-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-scraper-api/lifecycle/amazon-scraper-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-scraper-api-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://amazonscraperapi.com/docs/changelog
- group: design
  href: https://artifacts.apis.io/amazon-scraper-api/conventions/amazon-scraper-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-scraper-api-conventions.yml
- group: operate
  href: https://artifacts.apis.io/amazon-scraper-api/changelog/amazon-scraper-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-scraper-api-changelog.yml
- group: build
  href: https://artifacts.apis.io/amazon-scraper-api/cli/amazon-scraper-api-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-scraper-api-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-scraper-api/data-model/amazon-scraper-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-scraper-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-scraper-api/asyncapi/amazon-scraper-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/amazon-scraper-api-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/amazon-scraper-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/amazon-scraper-api/rate-limits/amazon-scraper-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-scraper-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-scraper-api/plans/amazon-scraper-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-scraper-api-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.amazonscraperapi.com
- group: docs
  title: ''
  type: APIReference
  url: https://amazonscraperapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://amazonscraperapi.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:info@amazonscraperapi.com
- group: company
  title: ''
  type: Blog
  url: https://amazonscraperapi.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChocoData-com
- group: commercial
  title: ''
  type: Pricing
  url: https://amazonscraperapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.amazonscraperapi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amazonscraperapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amazonscraperapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/amazon-scraper-api/terms/amazon-scraper-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-scraper-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-scraper-api/privacy/amazon-scraper-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-scraper-api-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/amazon-scraper-api/deprecation/amazon-scraper-api-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/amazon-scraper-api-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-scraper-api/data-license/amazon-scraper-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-scraper-api-data-license.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://amazonscraperapi.com/status
created: '2026-07-16'
description: REST/JSON API for extracting structured Amazon product, search, and batch data across 20 marketplaces, with key-based authentication, official SDKs, a CLI, and a local MCP server. Operated independently under the ChocoData namespace; not affiliated with Amazon.com, Inc.
finops:
- has_sources: true
  method: derived
  name: Amazon Scraper API Finops
  primary_unit: requests
  service_category: ''
  slug: amazon-scraper-api-finops
  template: false
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 4 tools listed.
  name: Amazon Scraper API MCP Server
  slug: amazonscraperapi
modified: '2026-09-03'
name: Amazon Scraper API
nav: Providers
network: true
overview: 'Amazon Scraper API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Amazon API. Tagged areas include Web Scraping, Data Extraction, E-Commerce Data, Amazon, and marketplace data.


  The Amazon Scraper API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Amazon Scraper API''s developer surface includes authentication, changelog, CLI, API reference, getting-started guide, support, engineering blog, and 31 more developer resources.'
plans:
- name: Amazon Scraper API Plans Pricing
  plan_count: 5
  slug: amazon-scraper-api-plans-pricing
- name: Amazon Scraper API Price Estimates
  plan_count: 0
  slug: amazon-scraper-api-price-estimates
random_paper: 2
rate_limits:
- limit_count: 4
  name: Amazon Scraper API Rate Limits
  slug: amazon-scraper-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Amazon Scraper API API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: amazon-scraper-api-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.2
  coverage:
    artifact_dirs: 37
    catalog_earned: 66.5
    catalog_earned_first_party: 24.0
    catalog_gap: 48.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 60.4
    developer_ergonomics: 79.1
    discoverability: 68.3
    operational_transparency: 81.0
  previous_composite: 66.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-scraper-api/amazon-scraper-api-2026-07-25T200010.png
security:
- kind: authentication
  name: Amazon Scraper API Authentication
  slug: amazon-scraper-api-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Amazon Scraper API Domain Security
  slug: amazon-scraper-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: scrape-amazon-product
  slug: amazon-scraper-api-scrape-amazon-product
  url: https://artifacts.apis.io/amazon-scraper-api/skills/amazon-scraper-api-scrape-amazon-product.md
- name: scrape-amazon-search-results
  slug: amazon-scraper-api-scrape-amazon-search-results
  url: https://artifacts.apis.io/amazon-scraper-api/skills/amazon-scraper-api-scrape-amazon-search-results.md
slug: amazon-scraper-api
tags:
- Web Scraping
- Data Extraction
- E-Commerce Data
- Amazon
- marketplace data
- Product Intelligence
- Price Monitoring
- Competitor Research
- MCP
- Agent Tooling
website: https://amazonscraperapi.com
---
