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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ScrapingAnt Agentic Access
  operation_count: 7
  slug: scrapingant-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 2
apis:
- description: ScrapingAnt is a web scraping API service that handles proxy rotation, headless browsers, and CAPTCHA solving for reliable web data extraction.
  name: ScrapingAnt
  slug: scrapingant
- baseURL: https://api.scrapingant.com
  baseurl_source: declared
  description: The ScrapingAnt web scraping endpoint. GET/POST/PUT/PATCH/DELETE /v2/general renders a target URL in headless Chrome behind rotating proxies and returns the page HTML; a non-GET method is proxied thro
  name: ScrapingAnt Scraping API
  phrasing_intents:
  - id: scrape
    intent: Scrape a web page
    question: How do I scrape a website that uses JavaScript?
  phrasing_ops: 1
  slug: scrapingant-scraping-api
- baseURL: https://api.scrapingant.com
  baseurl_source: declared
  description: Account credit metering for ScrapingAnt. GET /v2/usage returns the current plan name, subscription period, total plan credits and remaining credits - the only way to observe budget on an API that publ
  name: ScrapingAnt Usage API
  phrasing_intents:
  - id: scrapingant_usage_v2_usage_get
    intent: Check API credit usage
    question: How many API credits have I used so far?
  phrasing_ops: 1
  slug: scrapingant-usage-api
- description: First-party hosted remote MCP server at https://api.scrapingant.com/mcp/ exposing get_web_page_html, get_web_page_markdown and get_web_page_text to MCP clients over streamable HTTP, authenticated with
  name: ScrapingAnt MCP Server
  slug: scrapingant-mcp-server
- baseURL: https://api.scrapingant.com
  baseurl_source: contract
  description: The General API from ScrapingAnt — 1 operation(s) for general.
  name: ScrapingAnt General API
  phrasing_intents:
  - id: scrapingant_general_request_v2_general_post
    intent: POST to the general endpoint
    question: Can I POST a request to a URL through the general endpoint?
  - id: getV2General
    intent: Scrape a page with the general endpoint
    question: How do I scrape a website's HTML with the general endpoint?
  - id: putV2General
    intent: PUT a request to the general endpoint
    question: Can I send a PUT request to a URL through the general endpoint?
  - id: patchV2General
    intent: PATCH a request via the general endpoint
    question: Can I PATCH a request to a URL through the general endpoint?
  - id: deleteV2General
    intent: DELETE a request via the general endpoint
    question: Can I DELETE a request to a URL through the general endpoint?
  phrasing_ops: 5
  slug: scrapingant-general-api
artifact_total: 19
collections:
- collection_type: open
  name: ScrapingAnt Scraping API
  slug: open-scrapingant-scraping-api
- collection_type: open
  name: ScrapingAnt
  slug: open-scrapingant
common:
- group: agent
  href: https://artifacts.apis.io/scrapingant/agentic-access/scrapingant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapingant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scrapingant/security/scrapingant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapingant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scrapingant/authentication/scrapingant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapingant-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ScrapingAnt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scrapingant
- group: company
  title: ''
  type: Website
  url: https://scrapingant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scrapingant.com/
- group: company
  title: ''
  type: Blog
  url: https://scrapingant.com/blog/rss.xml
- group: build
  href: https://artifacts.apis.io/scrapingant/packages/scrapingant-packages.yml
  title: ''
  type: Packages
  url: packages/scrapingant-packages.yml
- group: build
  href: https://artifacts.apis.io/scrapingant/packages/scrapingant-packages.yml
  title: ''
  type: SDKs
  url: packages/scrapingant-packages.yml
- group: agent
  href: https://artifacts.apis.io/scrapingant/mcp/scrapingant-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrapingant-mcp.yml
- group: build
  href: https://artifacts.apis.io/scrapingant/mcp/scrapingant-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/scrapingant-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scrapingant/llms/scrapingant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapingant-llms.txt
- group: other
  href: https://artifacts.apis.io/scrapingant/overlays/scrapingant-scraping-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scrapingant-scraping-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/scrapingant/conformance/scrapingant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapingant-conformance.yml
- group: design
  href: https://artifacts.apis.io/scrapingant/errors/scrapingant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapingant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapingant/lifecycle/scrapingant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scrapingant-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scrapingant/conventions/scrapingant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scrapingant-conventions.yml
- group: design
  href: https://artifacts.apis.io/scrapingant/data-model/scrapingant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapingant-data-model.yml
- group: agent
  href: https://artifacts.apis.io/scrapingant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/scrapingant/plans/scrapingant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapingant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scrapingant/rate-limits/scrapingant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrapingant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrapingant/finops/scrapingant-finops.yml
  title: ''
  type: FinOps
  url: finops/scrapingant-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.scrapingant.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.scrapingant.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scrapingant.com/api-basics
- group: commercial
  title: ''
  type: Pricing
  url: https://scrapingant.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.scrapingant.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.scrapingant.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapingant.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapingant.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://scrapingant.com/#contact
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ScrapingAnt
- group: commercial
  href: https://artifacts.apis.io/scrapingant/terms/scrapingant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scrapingant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scrapingant/privacy/scrapingant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scrapingant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scrapingant/eligibility/scrapingant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scrapingant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scrapingant/ai-preferences/scrapingant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scrapingant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scrapingant/data-license/scrapingant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scrapingant-data-license.yml
created: '2026-03-29'
description: ScrapingAnt is a web-data infrastructure platform operated by DATAANT that puts headless Chrome rendering, a rotating pool of 3M+ residential and datacenter proxies, CAPTCHA avoidance and AI-powered extraction behind a single HTTP API. One request returns a fully JavaScript-rendered page as raw HTML, as LLM-ready Markdown, as an extended JSON envelope carrying cookies, headers, XHRs and iframes, or as structured JSON described in plain English. A hosted, remote MCP server exposes three of those formats as native tools to Claude, Cursor, Windsurf, Cline and VS Code, so an AI agent gets live web access without running a browser locally. Billing is metered in API credits with a permanently free 10,000-credit monthly tier; standalone rotating proxies are sold separately by bandwidth.
finops:
- has_sources: true
  method: derived
  name: ScrapingAnt Finops
  primary_unit: credits
  service_category: ''
  slug: scrapingant-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scrapingant.png
layout: provider
mcp_servers:
- description: ScrapingAnt operates a first-party hosted MCP server that gives an AI agent live web access through the same headless-Chrome cluster and rotating proxy pool that backs the /v2/general REST endpoint. T
  name: ScrapingAnt MCP Server
  slug: scrapingant-mcp-server
modified: '2026-08-29'
name: ScrapingAnt
nav: Providers
network: true
overview: 'ScrapingAnt publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Scraping API, Usage API, General API, and 2 more. Tagged areas include Data Extraction, Proxies, Web Scraping, Browser Automation, and AI Agents.


  The ScrapingAnt catalog on APIs.io includes 1 Spectral governance ruleset.


  ScrapingAnt''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, pricing, signup flow, and 31 more developer resources.'
plans:
- name: ScrapingAnt Plans Pricing
  plan_count: 6
  slug: scrapingant-plans-pricing
- name: ScrapingAnt Price Estimates
  plan_count: 0
  slug: scrapingant-price-estimates
random_paper: 18
rate_limits:
- limit_count: 7
  name: ScrapingAnt Rate Limits
  slug: scrapingant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ScrapingAnt API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: scrapingant-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.49
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 57.2
    developer_ergonomics: 62.2
    discoverability: 68.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scrapingant/scrapingant-2026-06-20T193558.png
security:
- kind: authentication
  name: ScrapingAnt Authentication
  slug: scrapingant-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ScrapingAnt Domain Security
  slug: scrapingant-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: scrapingant-page-to-markdown-for-llm
  slug: scrapingant-page-to-markdown-for-llm
  url: https://artifacts.apis.io/scrapingant/skills/scrapingant-page-to-markdown-for-llm.md
- name: scrapingant-scrape-a-page
  slug: scrapingant-scrape-a-page
  url: https://artifacts.apis.io/scrapingant/skills/scrapingant-scrape-a-page.md
- name: scrapingant-track-credit-budget
  slug: scrapingant-track-credit-budget
  url: https://artifacts.apis.io/scrapingant/skills/scrapingant-track-credit-budget.md
slug: scrapingant
tags:
- Data Extraction
- Proxies
- Web Scraping
- Browser Automation
- AI Agents
- MCP
- LLM
- Data Collection
- Web Data
website: https://scrapingant.com/
---
