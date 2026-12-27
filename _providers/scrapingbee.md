---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ScrapingBee Agentic Access
  operation_count: 3
  slug: scrapingbee-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: The Google Search API returns structured JSON SERP data covering organic results, knowledge graph, featured snippets, related searches, news, maps, image results, and ads. Supports search_type (web, n
  name: ScrapingBee Google Search API
  slug: google-search-api
- description: The Data Extraction API layers structured-data extraction rules on top of HTML API calls so callers receive parsed JSON instead of raw HTML. Supports CSS selectors, XPath expressions, nested objects a
  name: ScrapingBee Data Extraction API
  slug: data-extraction-api
- description: The AI Web Scraping API leverages LLM-driven extraction to lift content from web pages by expressing what you need in plain English via the ai_query parameter, with no CSS selectors, XPath, or parsing
  name: ScrapingBee AI Web Scraping API
  slug: ai-extraction-api
- description: The Screenshot API captures full-page or viewport screenshots of any URL using headless Chrome, with control over viewport size, full_page rendering, image format, and combination with JavaScript scen
  name: ScrapingBee Screenshot API
  slug: screenshot-api
- baseURL: https://app.scrapingbee.com/api/v1
  baseurl_source: declared
  description: Structured Google SERP results (web, news, maps, images).
  name: ScrapingBee Google Search API
  phrasing_intents:
  - id: googleSearch
    intent: Run a Google search and get structured results
    question: How do I get Google's organic results, featured snippets and ads in JSON?
  phrasing_ops: 1
  slug: scrapingbee-google-search-api-api
- baseURL: https://app.scrapingbee.com/api/v1
  baseurl_source: declared
  description: Headless-browser scraping with proxy rotation, screenshots, and AI extraction.
  name: ScrapingBee HTML API
  phrasing_intents:
  - id: scrape
    intent: Scrape a URL and return HTML or a screenshot
    question: How do I scrape a JavaScript-heavy page with a headless browser?
  - id: scrapePost
    intent: Scrape a URL with a POST body
    question: Can I send form-encoded or JSON data along when scraping a URL?
  phrasing_ops: 2
  slug: scrapingbee-html-api-api
artifact_total: 23
collections:
- collection_type: postman
  name: ScrapingBee Google Search API API
  slug: postman-scrapingbee-google-search-api-api
- collection_type: postman
  name: ScrapingBee Google Search API HTML API API
  slug: postman-scrapingbee-html-api-api
- collection_type: open
  name: ScrapingBee Google Search API API
  slug: open-scrapingbee-google-search-api-api
- collection_type: open
  name: ScrapingBee Google Search API HTML API API
  slug: open-scrapingbee-html-api-api
- collection_type: open
  name: ScrapingBee API
  slug: open-scrapingbee
common:
- group: design
  href: https://artifacts.apis.io/scrapingbee/rules/scrapingbee-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapingbee-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapingbee/json-ld/scrapingbee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapingbee-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapingbee/vocabulary/scrapingbee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapingbee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scrapingbee/data-model/scrapingbee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapingbee-data-model.yml
- group: build
  href: https://artifacts.apis.io/scrapingbee/cli/scrapingbee-cli.yml
  title: ''
  type: CLI
  url: cli/scrapingbee-cli.yml
- group: design
  href: https://artifacts.apis.io/scrapingbee/errors/scrapingbee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapingbee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapingbee/conformance/scrapingbee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapingbee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapingbee/llms/scrapingbee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapingbee-llms.txt
- group: agent
  href: https://artifacts.apis.io/scrapingbee/well-known/scrapingbee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrapingbee-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrapingbee/hosts/scrapingbee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapingbee-hosts.yml
- group: build
  href: https://artifacts.apis.io/scrapingbee/integrations/scrapingbee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/scrapingbee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scrapingbee/vendors/scrapingbee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrapingbee-vendors.yml
- group: build
  href: https://artifacts.apis.io/scrapingbee/packages/scrapingbee-packages.yml
  title: ''
  type: SDKs
  url: packages/scrapingbee-packages.yml
- group: build
  href: https://artifacts.apis.io/scrapingbee/packages/scrapingbee-packages.yml
  title: ''
  type: Packages
  url: packages/scrapingbee-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.scrapingbee.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scrapingbee.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/scrapingbee/overview
- group: agent
  href: https://artifacts.apis.io/scrapingbee/agentic-access/scrapingbee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapingbee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scrapingbee/security/scrapingbee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapingbee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scrapingbee/authentication/scrapingbee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapingbee-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.scrapingbee.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.scrapingbee.com/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.scrapingbee.com/documentation/#quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scrapingbee.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.scrapingbee.com/blog/
- group: start
  title: ''
  type: Signup
  url: https://app.scrapingbee.com/account/register
- group: start
  title: ''
  type: Login
  url: https://app.scrapingbee.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://help.scrapingbee.com
- group: operate
  title: ''
  type: Status
  url: https://status.scrapingbee.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scrapingbee.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scrapingbee.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ScrapingBee
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scrapingbee
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/ScrapingBee/scrapingbee-python
- group: build
  title: ''
  type: NodeSDK
  url: https://github.com/ScrapingBee/scrapingbee-node
- group: build
  title: ''
  type: CLI
  url: https://github.com/ScrapingBee/scrapingbee-cli
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/api-evangelist/scraping/documentation/ygpc6xm/scrapingbee
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/ScrapingBee/mcp-server
- group: build
  title: ''
  type: Integrations
  url: https://github.com/ScrapingBee/scrapingbee-n8n
- group: build
  title: ''
  type: Integrations
  url: https://github.com/ScrapingBee/scrapy-scrapingbee
- group: build
  title: ''
  type: Integrations
  url: https://github.com/ScrapingBee/langchain-scrapingbee
- group: commercial
  href: https://artifacts.apis.io/scrapingbee/plans/scrapingbee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapingbee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scrapingbee/rate-limits/scrapingbee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrapingbee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrapingbee/finops/scrapingbee-finops.yml
  title: ''
  type: FinOps
  url: finops/scrapingbee-finops.yml
- group: commercial
  href: https://artifacts.apis.io/scrapingbee/terms/scrapingbee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scrapingbee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scrapingbee/privacy/scrapingbee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scrapingbee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scrapingbee/eligibility/scrapingbee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scrapingbee-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/scrapingbee/data-license/scrapingbee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scrapingbee-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: ScrapingBee provides only HTML documentation without a published OpenAPI or other machine-readable spec.
  evidence:
  - status: 200
    url: https://www.scrapingbee.com/documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-26'
description: ScrapingBee is a France-based web scraping API that handles headless browsers, proxy rotation, anti-bot defenses, and CAPTCHA solving so developers can extract data from any website with a single API call. The platform exposes a unified HTML scraping endpoint alongside dedicated APIs for Google Search, Amazon, Walmart, YouTube, and ChatGPT, with JavaScript rendering, AI-powered data extraction, screenshots, and an MCP server for agentic workflows. It provides extensive documentation, pricing transparency, and a developer portal, supporting both free and paid tiers for scalable web data extraction.
finops:
- has_sources: true
  method: derived
  name: ScrapingBee Finops
  primary_unit: api credits
  service_category: ''
  slug: scrapingbee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scrapingbee.png
json_schemas:
- name: GoogleSerpResponse
  property_count: 10
  slug: scrapingbee-google-serp-response
- name: JsonResponse
  property_count: 5
  slug: scrapingbee-json-response
jsonld:
- class_count: 3
  name: Scrapingbee Context
  property_count: 21
  slug: scrapingbee-context
layout: provider
mcp_servers:
- description: ''
  name: ScrapingBee MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: ScrapingBee
nav: Providers
network: true
overview: 'ScrapingBee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Google Search API, HTML API, and 4 more. Tagged areas include AI Extraction, Anti-Bot, Data Aggregation, Data Extraction, and Browser Automation.


  The ScrapingBee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScrapingBee''s developer surface includes CLI, authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, and 41 more developer resources.'
plans:
- name: ScrapingBee Plans Pricing
  plan_count: 10
  slug: scrapingbee-plans-pricing
- name: ScrapingBee Price Estimates
  plan_count: 0
  slug: scrapingbee-price-estimates
random_paper: 35
rate_limits:
- limit_count: 5
  name: ScrapingBee Rate Limits
  slug: scrapingbee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ScrapingBee API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: scrapingbee-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.38
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.2
    catalog_earned_first_party: 12.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scrapingbee/scrapingbee-2026-06-20T193558.png
security:
- kind: authentication
  name: ScrapingBee Authentication
  slug: scrapingbee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ScrapingBee Domain Security
  slug: scrapingbee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scrapingbee
tags:
- AI Extraction
- Anti-Bot
- Data Aggregation
- Data Extraction
- Browser Automation
- JavaScript Rendering
- Proxy Rotation
- Screenshots
- Search Engines
- Web Scraping
website: https://www.scrapingbee.com
---
