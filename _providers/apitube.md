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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.apitube.io
  baseurl_source: declared
  description: News search and retrieval — everything, top headlines, trends, companies, journalists, fact-checks and taxonomy suggestion. 26 operations, API key by header or query.
  name: APITube News API
  phrasing_intents:
  - id: getEverything
    intent: Search all news articles
    question: Can I find all news articles that mention a company and its sentiment?
  - id: postV1NewsEverything
    intent: Search news articles with a plain-language prompt
    question: Can I ask for news articles in plain English instead of filters?
  - id: getTopHeadlines
    intent: Get the most prominent headlines
    question: What are the most prominent headlines right now?
  - id: postV1NewsTopHeadlines
    intent: Get top headlines from high-authority sources
    question: What are the top headlines from high-authority news sources right now?
  - id: getTrends
    intent: Get trending topics and entities (GET)
    question: What topics are trending right now across news articles?
  - id: postV1NewsTrends
    intent: Get trending topics and entities (POST)
    question: Which sources, industries or entities are trending most in the news?
  - id: postV1NewsRaw
    intent: Get raw articles before parsing
    question: Can I get the raw, unparsed articles straight from discovery before enrichment?
  - id: postV1NewsLocal
    intent: Get local news around a point
    question: What local news is happening within a radius of a latitude and longitude?
  phrasing_ops: 15
  slug: apitube-news-api
- baseURL: https://api.apitube.io
  baseurl_source: declared
  description: API key balance and subscription plan information.
  name: APITube Account API
  phrasing_intents:
  - id: getBalance
    intent: Get my API usage and quota
    question: How much of my API quota is left?
  phrasing_ops: 1
  slug: apitube-account-api
- baseURL: https://api.apitube.io
  baseurl_source: declared
  description: Verify factual claims against the live news corpus (retrieval-augmented). Returns per-claim verdicts on an 8-level scale with confidence, explanation, and supporting evidence.
  name: APITube Fact Check API
  phrasing_intents:
  - id: postV1FactCheck
    intent: Fact-check a claim or article
    question: Is this claim in a news article true?
  phrasing_ops: 1
  slug: apitube-fact-check-api
- baseURL: https://api.apitube.io
  baseurl_source: declared
  description: The Reference API from APITube — 7 operation(s) for reference.
  name: APITube Reference API
  phrasing_intents:
  - id: getV1NewsEventTypes
    intent: List news event types and categories
    question: What event types and categories can I filter news by?
  - id: getV1People
    intent: Search people profiles
    question: How do I find a politician or executive by name?
  - id: getV1PeopleById
    intent: Get a person's profile
    question: What does the Wikidata profile say about a specific person?
  - id: getV1Companies
    intent: Search companies and brands
    question: How do I find a company by name?
  - id: getV1CompaniesById
    intent: Get a company's profile
    question: What are the headquarters and key people of a company?
  - id: getV1Journalists
    intent: Search journalists
    question: How do I find a journalist by name?
  - id: getV1JournalistsById
    intent: Get a journalist's profile
    question: What outlets does a journalist publish under?
  phrasing_ops: 7
  slug: apitube-reference-api
- baseURL: https://api.apitube.io
  baseurl_source: declared
  description: Autocomplete and typeahead suggestions for entities.
  name: APITube Suggest API
  phrasing_intents:
  - id: getV1SuggestEntities
    intent: Autocomplete entity names
    question: How do I suggest company or person names as a user types?
  - id: getV1SuggestCategories
    intent: Autocomplete news categories
    question: Which news categories match a given prefix?
  - id: getV1SuggestTopics
    intent: Autocomplete news topics
    question: What topics come up when I type a few letters?
  - id: getV1SuggestIndustries
    intent: Autocomplete industries
    question: Which industries match a given prefix?
  phrasing_ops: 4
  slug: apitube-suggest-api
- baseURL: https://api.apitube.io
  baseurl_source: declared
  description: Health checks and service status.
  name: APITube System API
  phrasing_intents:
  - id: getPing
    intent: Check the news server is running
    question: Is the APITube news server up and responding?
  phrasing_ops: 1
  slug: apitube-system-api
- baseURL: https://api.apitube.io
  baseurl_source: declared
  description: Helper endpoints for building queries
  name: APITube Utilities API
  phrasing_intents:
  - id: suggestEntities
    intent: Autocomplete an entity name to an ID
    question: How do I resolve a person's name to its entity ID?
  phrasing_ops: 1
  slug: apitube-utilities-api
artifact_total: 18
asyncapis:
- description: ''
  name: Apitube Webhooks
  slug: apitube-webhooks
common:
- group: other
  href: https://artifacts.apis.io/apitube/capabilities/apitube-capability-edges.yml
  title: APITube Business Capability Map
  type: CapabilityMap
  url: capabilities/apitube-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/apitube/security/apitube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apitube-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apitube/authentication/apitube-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apitube-authentication.yml
- group: other
  href: https://artifacts.apis.io/apitube/well-known/apitube-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/apitube-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/apitube/llms/apitube-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apitube-llms.txt
- group: agent
  href: https://artifacts.apis.io/apitube/mcp/apitube-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apitube-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://apitube.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apitube.io
- group: agent
  href: https://artifacts.apis.io/apitube/well-known/apitube-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apitube-well-known.yml
- group: build
  href: https://artifacts.apis.io/apitube/packages/apitube-packages.yml
  title: ''
  type: Packages
  url: packages/apitube-packages.yml
- group: build
  href: https://artifacts.apis.io/apitube/packages/apitube-packages.yml
  title: ''
  type: SDKs
  url: packages/apitube-packages.yml
- group: agent
  href: https://artifacts.apis.io/apitube/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/apitube/rate-limits/apitube-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apitube-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apitube/plans/apitube-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apitube-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apitube/errors/apitube-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apitube-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apitube/lifecycle/apitube-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apitube-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apitube.io/
- group: operate
  href: https://artifacts.apis.io/apitube/changelog/apitube-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apitube-changelog.yml
- group: design
  href: https://artifacts.apis.io/apitube/asyncapi/apitube-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apitube-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apitube/conventions/apitube-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apitube-conventions.yml
- group: design
  href: https://artifacts.apis.io/apitube/conformance/apitube-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apitube-conformance.yml
- group: start
  href: https://artifacts.apis.io/apitube/sandbox/apitube-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apitube-sandbox.yml
- group: design
  href: https://artifacts.apis.io/apitube/data-model/apitube-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apitube-data-model.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/apitube/apitube/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://apitube.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apitube.io/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apitube.io/terms/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://apitube.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apitube
- group: operate
  title: ''
  type: Support
  url: https://apitube.io/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://apitube.io/product/news-api/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://apitube.io/#sign-up
- group: commercial
  href: https://artifacts.apis.io/apitube/terms/apitube-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apitube-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apitube/privacy/apitube-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apitube-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apitube/eligibility/apitube-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apitube-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apitube/data-license/apitube-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apitube-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apitube/news-api-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apitube.io/.well-known/agent-skills/index.json
created: '2026-08-21'
description: APITube is a news data API providing search and retrieval across news articles, top headlines, trends, companies, journalists, and fact-checks, with taxonomy resolution for entities, topics and locations. The public contract is an OpenAPI 3.1 document of 26 operations served from api.apitube.io, authenticated with an API key by header or query parameter. APITube also operates a first-party MCP server at mcp.apitube.io over streamable HTTP, whose tool list is readable anonymously, and publishes an RFC 9727 api-catalog linkset at the apex that names the specification, the documentation, the llms.txt and the MCP server card.
finops:
- has_sources: true
  method: derived
  name: APITube Finops
  primary_unit: api request
  service_category: ''
  slug: apitube-finops
  template: false
layout: provider
mcp_servers:
- description: Search and filter global news articles by language, category, sentiment, entities, media and more.
  name: APITube MCP Server
  slug: apitube-mcp-server-card-json
- description: First-party hosted MCP server for the APITube News API. Streamable HTTP JSON-RPC at https://mcp.apitube.io/ — no package to install. Two tools (search_news, suggest) and four ready-made prompts (monit
  name: APITube News MCP-Server
  slug: apitube-news-mcp-server
modified: '2026-09-03'
name: APITube
nav: Providers
network: true
overview: 'APITube publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including News API, Account API, Fact Check API, and 4 more. Tagged areas include News, Media Monitoring, News API, Fact Check, and Journalists.


  The APITube catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  APITube''s developer surface includes authentication, changelog, sandbox, pricing, engineering blog, support, getting-started guide, and 31 more developer resources.'
plans:
- name: APITube Plans Pricing
  plan_count: 8
  slug: apitube-plans-pricing
- name: APITube Price Estimates
  plan_count: 0
  slug: apitube-price-estimates
random_paper: 26
rate_limits:
- limit_count: 8
  name: APITube Rate Limits
  slug: apitube-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: APITube API Rules
  rule_count: 68
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 7
  slug: apitube-rules
score:
  band: strong
  composite: 64.5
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
    base: 64.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.51
  coverage:
    artifact_dirs: 38
    catalog_earned: 66.5
    catalog_earned_first_party: 24.0
    catalog_gap: 48.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 75.5
    contract_governance: 18.2
    contract_quality: 65.4
    developer_ergonomics: 79.1
    discoverability: 71.7
    operational_transparency: 61.9
  previous_composite: 64.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/apitube/apitube-2026-09-02T144120.png
security:
- kind: authentication
  name: APITube Authentication
  slug: apitube-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: APITube Domain Security
  slug: apitube-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: apitube-news-api
  slug: apitube-news-api-skill
  url: https://artifacts.apis.io/apitube/skills/apitube-news-api-skill.md
slug: apitube
tags:
- News
- Media Monitoring
- News API
- Fact Check
- Journalists
website: https://apitube.io
---
