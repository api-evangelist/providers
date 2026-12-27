---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: AgentQL Agentic Access
  operation_count: 11
  slug: agentql-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- description: Create and manage remote Chrome browser sessions with Chrome DevTools Protocol (CDP) access for authenticated web automation, stealth browsing, and complex multi-step interactions.
  name: AgentQL Remote Browser Sessions API
  slug: remote-browser-api
- description: Extract structured data from PDF documents and images (JPEG, PNG) using AgentQL query language or natural language prompts. Useful for processing invoices, reports, and other document formats.
  name: AgentQL Query Document API
  slug: query-document-api
- baseURL: https://api.agentql.com
  baseurl_source: declared
  description: Extract structured data from web pages using AgentQL queries
  name: AgentQL Query Data API
  slug: agentql-query-data-api
- baseURL: https://api.agentql.com
  baseurl_source: declared
  description: Extract structured data from PDF and image documents
  name: AgentQL Query Document API
  slug: agentql-query-document-api
- baseURL: https://api.agentql.com
  baseurl_source: declared
  description: Manage remote Chrome browser sessions with CDP access
  name: AgentQL Remote Browser API
  slug: agentql-remote-browser-api
- baseURL: https://api.agentql.com
  baseurl_source: declared
  description: The AgentQL REST API API from AgentQL — 4 operation(s) for agentql rest api.
  name: AgentQL AgentQL REST API
  slug: agentql-agentql-rest-api-api
- baseURL: https://api.agentql.com
  baseurl_source: declared
  description: The AgentQL Tetra (Remote Chrome Browser) API from AgentQL — 4 operation(s) for agentql tetra (remote chrome browser).
  name: AgentQL AgentQL Tetra (Remote Chrome Browser) API
  slug: agentql-agentql-tetra-remote-chrome-browser-api
artifact_total: 67
collections:
- collection_type: postman
  name: AgentQL Query Data API
  slug: postman-agentql-query-data-api
- collection_type: postman
  name: AgentQL Query Data Query Document API
  slug: postman-agentql-query-document-api
- collection_type: postman
  name: AgentQL Query Data Remote Browser API
  slug: postman-agentql-remote-browser-api
- collection_type: open
  name: AgentQL Query Data API
  slug: open-agentql-query-data-api
- collection_type: open
  name: AgentQL Query Data Query Document API
  slug: open-agentql-query-document-api
- collection_type: open
  name: AgentQL Query Data Remote Browser API
  slug: open-agentql-remote-browser-api
common:
- group: design
  href: https://artifacts.apis.io/agentql/rules/agentql-rules.yml
  title: ''
  type: Spectral
  url: rules/agentql-rules.yml
- group: design
  href: https://artifacts.apis.io/agentql/rules/agentql-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agentql-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agentql/json-ld/agentql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentql-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentql/vocabulary/agentql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentql-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentql/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentql/data-model/agentql-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentql-data-model.yml
- group: operate
  href: https://artifacts.apis.io/agentql/changelog/agentql-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentql-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentql/errors/agentql-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentql-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentql/conformance/agentql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentql-conformance.yml
- group: other
  href: https://artifacts.apis.io/agentql/hosts/agentql-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentql-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentql/integrations/agentql-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentql-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentql/vendors/agentql-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentql-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentql/packages/agentql-packages.yml
  title: ''
  type: Packages
  url: packages/agentql-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agentql.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentql.com/legal/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.agentql.com/release-notes
- group: operate
  href: https://artifacts.apis.io/agentql/rate-limits/agentql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentql/finops/agentql-finops.yml
  title: ''
  type: FinOps
  url: finops/agentql-finops.yml
- group: commercial
  href: https://artifacts.apis.io/agentql/plans/agentql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentql-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentql.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/agentql/overview
- group: agent
  href: https://artifacts.apis.io/agentql/agentic-access/agentql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentql-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agentql/security/agentql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentql-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agentql/authentication/agentql-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentql-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.agentql.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentql.com/home
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentql.com/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agentql.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.agentql.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.agentql.com/support
- group: start
  title: ''
  type: Console
  url: https://dev.agentql.com/playground
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/agentql/
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/agentql
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tinyfish-io
- group: build
  title: ''
  type: Integrations
  url: https://www.agentql.com/integrations
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/tinyfish-io/agentql-mcp
created: '2025-08-19'
description: AgentQL connects LLMs and AI agents to the entire web through a specialized query language, REST API, and Python/JavaScript SDKs. It enables web scraping, data extraction, and browser automation using natural language queries that are self-healing — adapting automatically to page layout changes. AgentQL supports structured data extraction from web pages, PDF documents, and images, and integrates with LangChain, LlamaIndex, MCP, Zapier, and Google ADK.
examples:
- key_count: 3
  name: AgentQL Create Session Response Example
  slug: agentql-create-session-response-example
- key_count: 3
  name: AgentQL Query Data Request Example
  slug: agentql-query-data-request-example
features:
- description: A specialized query language that uses natural language to locate and extract web elements without requiring XPath, CSS selectors, or regex.
  name: Natural Language Query Language
- description: AI-powered queries automatically adapt to page layout changes, eliminating brittle scrapers that break on site updates.
  name: Self-Healing Queries
- description: Browserless data extraction from public URLs via a REST API requiring only an API key and query parameters.
  name: REST API
- description: Extract structured data from PDF documents, JPEG, and PNG images using the same query language as web extraction.
  name: PDF and Image Parsing
- description: Managed Chrome browser sessions with CDP access for authenticated browsing, stealth mode, and complex multi-step web automation.
  name: Remote Browser Sessions
- description: Python and JavaScript SDKs extend Playwright with AgentQL query capabilities for AI-powered browser automation.
  name: Playwright Integration
- description: Chrome extension for real-time query testing and optimization during development.
  name: Browser Debugger Extension
finops:
- has_sources: true
  method: derived
  name: AgentQL Finops
  primary_unit: subscription
  service_category: ''
  slug: agentql-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agentql.png
integrations:
- description: Integrate AgentQL web extraction into LangChain agent and chain workflows.
  name: LangChain
- description: Use AgentQL as a data ingestion source for LlamaIndex-powered RAG and agent applications.
  name: LlamaIndex
- description: Expose AgentQL capabilities as MCP tools accessible to any MCP-compatible AI agent.
  name: MCP (Model Context Protocol)
- description: Connect AgentQL web extraction to thousands of apps via Zapier automation workflows.
  name: Zapier
- description: Integrate AgentQL with Google Agent Development Kit for Gemini-based agent web access.
  name: Google ADK
- description: Use AgentQL in Langflow visual AI workflow pipelines for web data extraction.
  name: Langflow
- description: Extend Playwright browser automation with AgentQL AI-powered element querying and data extraction.
  name: Playwright
json_schemas:
- name: BrowserRequest
  property_count: 11
  slug: agentql-browser-request
- name: BrowserSession
  property_count: 3
  slug: agentql-browser-session
- name: CreateSessionRequest
  property_count: 4
  slug: agentql-create-session-request
- name: CreateSessionResponse
  property_count: 3
  slug: agentql-create-session-response
- name: QueryDataRequest
  property_count: 5
  slug: agentql-query-data-request
- name: QueryDataResponse
  property_count: 2
  slug: agentql-query-data-response
- name: QueryDocumentRequest
  property_count: 3
  slug: agentql-query-document-request
- name: QueryParams
  property_count: 5
  slug: agentql-query-params
- name: ResponseMetadata
  property_count: 2
  slug: agentql-response-metadata
- name: RestQueryResponse
  property_count: 2
  slug: agentql-rest-query-response
- name: RestWebPageQueryRequest
  property_count: 5
  slug: agentql-rest-web-page-query-request
- name: TelemetryListResponse
  property_count: 6
  slug: agentql-telemetry-list-response
- name: UsageResponse
  property_count: 2
  slug: agentql-usage-response
json_structures:
- name: AgentQL Create Session Request Structure
  property_count: 4
  slug: agentql-create-session-request-structure
- name: AgentQL Create Session Response Structure
  property_count: 3
  slug: agentql-create-session-response-structure
- name: AgentQL Query Data Request Structure
  property_count: 5
  slug: agentql-query-data-request-structure
- name: AgentQL Query Data Response Structure
  property_count: 2
  slug: agentql-query-data-response-structure
- name: AgentQL Query Document Request Structure
  property_count: 3
  slug: agentql-query-document-request-structure
- name: AgentQL Query Params Structure
  property_count: 5
  slug: agentql-query-params-structure
- name: AgentQL Response Metadata Structure
  property_count: 2
  slug: agentql-response-metadata-structure
jsonld:
- class_count: 5
  name: Agentql Context
  property_count: 16
  slug: agentql-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: AgentQL
nav: Providers
network: true
overview: 'AgentQL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Query Data API, Query Document API, Remote Browser API, and 4 more. Tagged areas include Agents, Artificial Intelligence, Web Scraping, Data Extraction, and Browser Automation.


  The AgentQL catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AgentQL''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: AgentQL Plans Pricing
  plan_count: 4
  slug: agentql-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: AgentQL Rate Limits
  slug: agentql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AgentQL — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: agentql-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: AgentQL API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 1
  slug: agentql-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.51
  coverage:
    artifact_dirs: 37
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.1
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 54.1
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 66.7
      derived: 2
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentql/agentql-2026-06-20T170057.png
security:
- kind: authentication
  name: AgentQL Authentication
  slug: agentql-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AgentQL Domain Security
  slug: agentql-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: agentql-create-session-and-check-usage
  slug: agentql-create-session-and-check-usage
  url: https://artifacts.apis.io/agentql/skills/agentql-create-session-and-check-usage.md
- name: agentql-query-and-usage
  slug: agentql-query-and-usage
  url: https://artifacts.apis.io/agentql/skills/agentql-query-and-usage.md
slug: agentql
tags:
- Agents
- Artificial Intelligence
- Web Scraping
- Data Extraction
- Browser Automation
- REST API
use_cases:
- description: Extract product names, prices, and availability from e-commerce sites for competitive intelligence and price tracking.
  name: E-Commerce Price Monitoring
- description: Collect job listings, requirements, and company information from multiple job boards into a unified dataset.
  name: Job Board Aggregation
- description: Extract posts, metrics, and profile data from social media platforms for analysis and reporting.
  name: Social Media Content Harvesting
- description: Parse invoices, contracts, and reports in PDF format to extract structured data for downstream processing.
  name: Document Data Extraction
- description: Enable AI agents to access and extract data from any website as part of automated research and task completion workflows.
  name: AI Agent Web Access
- description: Automate the collection of contact information, company data, and other business intelligence from public web sources.
  name: Lead Generation
website: https://www.agentql.com/
---
