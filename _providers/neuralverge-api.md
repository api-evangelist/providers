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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: NeuralVerge API Agentic Access
  operation_count: 21
  slug: neuralverge-api-agentic-access
  summary_line: 21 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.neuralverge.ai
  baseurl_source: declared
  description: Reusable saved agents executed through the API.
  name: NeuralVerge API AI Agents API
  phrasing_intents:
  - id: postFunctionsV1RunAgent
    intent: Run a saved agent
    question: How do I kick off a saved agent with my own instructions?
  phrasing_ops: 1
  slug: neuralverge-api-ai-agents-api
- baseURL: https://api.neuralverge.ai
  baseurl_source: declared
  description: Schema-driven extraction workflows.
  name: NeuralVerge API AI Extract API
  phrasing_intents:
  - id: postFunctionsV1RunExtract
    intent: Extract structured data from a web page
    question: How do I pull structured data out of a web page with instructions?
  phrasing_ops: 1
  slug: neuralverge-api-ai-extract-api
- baseURL: https://api.neuralverge.ai
  baseurl_source: declared
  description: Research workflows and session tracking.
  name: NeuralVerge API AI Research API
  phrasing_intents:
  - id: postFunctionsV1RunResearch
    intent: Start a research session
    question: How do I kick off a full research workflow with my instructions?
  - id: getFunctionsV1GetSessionStatus
    intent: Check a research session's status
    question: Has my research session finished and what was the result?
  phrasing_ops: 2
  slug: neuralverge-api-ai-research-api
- baseURL: https://api.neuralverge.ai
  baseurl_source: declared
  description: Focused provider lookups for LinkedIn, email, phone, company, and Amazon data.
  name: NeuralVerge API Data Sources API
  phrasing_intents:
  - id: postFunctionsV1RunLinkedinEmail
    intent: Look up a LinkedIn profile's email
    question: How do I get the email address of someone on LinkedIn from their profile URL?
  - id: postFunctionsV1RunLinkedinDomain
    intent: Find a LinkedIn profile by company and name
    question: How do I find a person's LinkedIn profile when I know their full name and the company they work for?
  - id: postFunctionsV1RunLinkedinCompanySearch
    intent: Search LinkedIn companies
    question: How do I find companies on LinkedIn matching a keyword?
  - id: postFunctionsV1RunLinkedinPeopleSearch
    intent: Search LinkedIn people
    question: How do I find a person on LinkedIn by keyword and job title?
  - id: postFunctionsV1RunLinkedinCompanyEmployee
    intent: Find employees at several companies
    question: How do I find people who work at a set of companies using LinkedIn filters?
  - id: postFunctionsV1RunEmailEnrichment
    intent: Enrich an email address with profile data
    question: How do I get profile data for an email address I already know?
  - id: postFunctionsV1RunEmailValidation
    intent: Validate an email address
    question: How do I check whether an email address is deliverable?
  - id: postFunctionsV1RunEmailFinder
    intent: Find a professional email by name and domain
    question: How do I find a professional email address from a person's first and last name and company domain?
  phrasing_ops: 16
  slug: neuralverge-api-data-sources-api
- baseURL: https://api.neuralverge.ai
  baseurl_source: declared
  description: Fast, synchronous web search with no session or polling.
  name: NeuralVerge API Search API
  phrasing_intents:
  - id: postFunctionsV1RunSearch
    intent: Run a web search and return results
    question: How do I run a web search from my AI agent and get structured results back?
  phrasing_ops: 1
  slug: neuralverge-api-search-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/neuralverge-api/capabilities/neuralverge-api-capability-edges.yml
  title: NeuralVerge API Business Capability Map
  type: CapabilityMap
  url: capabilities/neuralverge-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/neuralverge-api/mcp/neuralverge-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neuralverge-api-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://neuralverge.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://neuralverge.ai/documentation/api
- group: company
  title: ''
  type: Blog
  url: https://neuralverge.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://neuralverge.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.neuralverge.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neuralverge.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neuralverge.ai/privacy-center
- group: other
  href: https://artifacts.apis.io/neuralverge-api/a2a/neuralverge-api-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/neuralverge-api-a2a.yml
- group: agent
  href: https://artifacts.apis.io/neuralverge-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/neuralverge-api/agentic-access/neuralverge-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neuralverge-api-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/neuralverge-api/conventions/neuralverge-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neuralverge-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/neuralverge-api/errors/neuralverge-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neuralverge-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neuralverge-api/lifecycle/neuralverge-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neuralverge-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neuralverge-api/conformance/neuralverge-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neuralverge-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/neuralverge-api/data-model/neuralverge-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neuralverge-api-data-model.yml
- group: other
  href: https://artifacts.apis.io/neuralverge-api/overlays/neuralverge-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neuralverge-api-openapi-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/neuralverge-api/rate-limits/neuralverge-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neuralverge-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neuralverge-api/plans/neuralverge-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neuralverge-api-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/neuralverge-api/security/neuralverge-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuralverge-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neuralverge-api/authentication/neuralverge-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neuralverge-api-authentication.yml
- group: build
  href: https://artifacts.apis.io/neuralverge-api/mcp/neuralverge-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/neuralverge-api-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/neuralverge-api/terms/neuralverge-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neuralverge-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neuralverge-api/privacy/neuralverge-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neuralverge-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neuralverge-api/eligibility/neuralverge-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neuralverge-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/neuralverge-api/data-license/neuralverge-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neuralverge-api-data-license.yml
created: '2026-09-18'
description: AI research, web extraction, search, and data enrichment platform exposing a REST API, a public OpenAPI contract, an llms.txt docs index, and a hosted remote MCP server. Capabilities include multi-step AI Research, schema-driven AI Extract, reusable AI Agents workflows, synchronous Search, and 29 data sources spanning company intelligence, corporate registries, contact enrichment, email/phone lookup, and LinkedIn data.
finops:
- has_sources: true
  method: derived
  name: NeuralVerge API Finops
  primary_unit: points
  service_category: ''
  slug: neuralverge-api-finops
  template: false
image: https://neuralverge.ai/opengraph-image
layout: provider
mcp_servers:
- description: NeuralVerge exposes its full REST API as a remote Model Context Protocol server over the Streamable HTTP transport. The server is stateless (each request handled independently) and every tool is a thi
  name: NeuralVerge API MCP Server
  slug: neuralverge
modified: '2026-09-18'
name: NeuralVerge API
nav: Providers
network: true
overview: 'NeuralVerge API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AI Agents API, AI Extract API, AI Research API, and 2 more. Tagged areas include Company Data, People Data, Contact Enrichment, Email Finder, and Email Verification.


  The NeuralVerge API catalog on APIs.io includes 1 Spectral governance ruleset.


  NeuralVerge API''s developer surface includes engineering blog, pricing, signup flow, authentication, and 23 more developer resources.'
plans:
- name: NeuralVerge API Plans Pricing
  plan_count: 6
  slug: neuralverge-api-plans-pricing
- name: NeuralVerge API Price Estimates
  plan_count: 0
  slug: neuralverge-api-price-estimates
random_paper: 23
rate_limits:
- limit_count: 5
  name: NeuralVerge API Rate Limits
  slug: neuralverge-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NeuralVerge API API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: neuralverge-api-rules
score:
  band: developing
  composite: 49.9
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
    base: 49.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.92
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 46.5
    discoverability: 70.0
    operational_transparency: 28.6
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/neuralverge-api/neuralverge-api-2026-10-11T111527.png
security:
- kind: authentication
  name: NeuralVerge API Authentication
  slug: neuralverge-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NeuralVerge API Domain Security
  slug: neuralverge-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: neural
  slug: neuralverge-api-neural
  url: https://artifacts.apis.io/neuralverge-api/skills/neuralverge-api-neural.md
slug: neuralverge-api
tags:
- Company Data
- People Data
- Contact Enrichment
- Email Finder
- Email Verification
- Phone Lookup
- corporate registries
- KYB / compliance
- Web Extraction
- Deep Research
- Web Search
- LinkedIn data
- MCP
- AI Agents
- A2A
- Data Enrichment
website: https://neuralverge.ai/
---
