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
    agent_card: near-conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Tavily Agentic Access
  operation_count: 5
  slug: tavily-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- description: The Tavily Web API offers a unified set of endpoints for AI agents to search the web, extract page content, crawl sites, map sitemaps, and run AI research tasks. Endpoints are REST-based and authentic
  name: Tavily Web API
  slug: web-api
- baseURL: https://api.tavily.com
  baseurl_source: declared
  description: The Crawl API from Tavily — 1 operation(s) for crawl.
  name: Tavily Crawl API
  phrasing_intents:
  - id: crawl
    intent: Crawl a website with natural-language instructions
    question: How do I crawl a whole website with a natural language prompt?
  phrasing_ops: 1
  slug: tavily-crawl-api
- baseURL: https://api.tavily.com
  baseurl_source: declared
  description: The Extract API from Tavily — 1 operation(s) for extract.
  name: Tavily Extract API
  phrasing_intents:
  - id: extract
    intent: Extract clean text and metadata from URLs
    question: How do I pull readable text and metadata out of a web page?
  phrasing_ops: 1
  slug: tavily-extract-api
- baseURL: https://api.tavily.com
  baseurl_source: declared
  description: The Map API from Tavily — 1 operation(s) for map.
  name: Tavily Map API
  phrasing_intents:
  - id: map
    intent: Map a website's structure
    question: How do I get a structured map of a site's pages and links?
  phrasing_ops: 1
  slug: tavily-map-api
- baseURL: https://api.tavily.com
  baseurl_source: declared
  description: The Research API from Tavily — 1 operation(s) for research.
  name: Tavily Research API
  phrasing_intents:
  - id: research
    intent: Run an AI research task over the web
    question: How do I get an AI agent to research a topic across the web and cite sources?
  phrasing_ops: 1
  slug: tavily-research-api
- baseURL: https://api.tavily.com
  baseurl_source: declared
  description: The Search API from Tavily — 1 operation(s) for search.
  name: Tavily Search API
  phrasing_intents:
  - id: search
    intent: Search the web in real time
    question: How do I run a live web search from my agent?
  phrasing_ops: 1
  slug: tavily-search-api
artifact_total: 22
collections:
- collection_type: open
  name: Tavily Web Crawl API
  slug: open-tavily-crawl-api
- collection_type: open
  name: Tavily Web Crawl Extract API
  slug: open-tavily-extract-api
- collection_type: open
  name: Tavily Web Crawl Map API
  slug: open-tavily-map-api
- collection_type: open
  name: Tavily Web Crawl Research API
  slug: open-tavily-research-api
- collection_type: open
  name: Tavily Web Crawl Search API
  slug: open-tavily-search-api
- collection_type: open
  name: Tavily Web API
  slug: open-tavily
common:
- group: agent
  href: https://artifacts.apis.io/tavily/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tavily/rules/tavily-rules.yml
  title: ''
  type: Spectral
  url: rules/tavily-rules.yml
- group: design
  href: https://artifacts.apis.io/tavily/vocabulary/tavily-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tavily-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tavily/conformance/tavily-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tavily-conformance.yml
- group: other
  href: https://artifacts.apis.io/tavily/overlays/tavily-crawl-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tavily-crawl-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tavily/llms/tavily-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tavily-llms.txt
- group: agent
  href: https://artifacts.apis.io/tavily/mcp/tavily-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tavily-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tavily/well-known/tavily-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tavily-well-known.yml
- group: other
  href: https://artifacts.apis.io/tavily/hosts/tavily-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tavily-hosts.yml
- group: build
  href: https://artifacts.apis.io/tavily/integrations/tavily-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tavily-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tavily/vendors/tavily-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tavily-vendors.yml
- group: build
  href: https://artifacts.apis.io/tavily/packages/tavily-packages.yml
  title: ''
  type: Packages
  url: packages/tavily-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tavily.com/
- group: start
  title: ''
  type: Sandbox
  url: https://app.tavily.com/playground
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tavily.com/agents
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tavily.com\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tavily.com/changelog
- group: other
  href: https://artifacts.apis.io/tavily/capabilities/tavily-capability-edges.yml
  title: Tavily Business Capability Map
  type: CapabilityMap
  url: capabilities/tavily-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tavily/plans/tavily-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tavily-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tavily/rate-limits/tavily-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tavily-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tavily/finops/tavily-finops.yml
  title: ''
  type: FinOps
  url: finops/tavily-finops.yml
- group: other
  href: https://artifacts.apis.io/tavily/a2a/tavily-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/tavily-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tavily/agentic-access/tavily-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tavily-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tavily/security/tavily-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tavily-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tavily/security/tavily-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tavily-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tavily/authentication/tavily-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tavily-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tavily.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tavily.com
- group: company
  title: ''
  type: Blog
  url: https://blog.tavily.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tavily-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tavily.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tavily.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tavily.com/privacy
- group: operate
  title: ''
  type: Community
  url: https://community.tavily.com
- group: other
  title: ''
  type: X
  url: https://x.com/tavilyai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tavily
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@tavilyai
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.tavily.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: mailto:support@tavily.com
- group: commercial
  href: https://artifacts.apis.io/tavily/terms/tavily-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tavily-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tavily/privacy/tavily-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tavily-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tavily/compliance/tavily-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tavily-compliance.yml
- group: other
  href: https://artifacts.apis.io/tavily/eligibility/tavily-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tavily-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tavily/ai-preferences/tavily-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tavily-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tavily/data-license/tavily-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tavily-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tavily-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tavily-ai/tavily-hermes-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tavily-ai/nemo-helix-tavily
created: '2026-05-23'
description: Tavily is a web access API platform optimized for LLMs and AI agents. It exposes a unified REST surface for real-time web search, page content extraction, site crawling, sitemap mapping, and AI-driven research tasks. The platform emphasizes low-latency search with a 180ms p50 on the search endpoint, a 99.99% uptime SLA, and built-in content validation safeguards. Tavily ships Python and JavaScript SDKs and integrates cleanly with major agent frameworks and LLM providers such as OpenAI, Anthropic, and Groq. Used by more than a million developers, it is trusted by enterprise customers including Databricks, IBM, JetBrains, MongoDB, and AWS.
finops:
- has_sources: true
  method: derived
  name: Tavily Finops
  primary_unit: credit
  service_category: ''
  slug: tavily-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tavily.com over HTTP.
  name: Tavily MCP Server
  slug: tavily
modified: '2026-05-23'
name: Tavily
nav: Providers
network: true
overview: 'Tavily publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Crawl API, Extract API, Map API, and 3 more. Tagged areas include Search, Web Search, AI Agents, LLM, and Extract.


  The Tavily catalog on APIs.io includes 1 Spectral governance ruleset.


  Tavily''s developer surface includes sandbox, getting-started guide, API reference, authentication, documentation, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: Tavily Plans Pricing
  plan_count: 4
  slug: tavily-plans-pricing
- name: Tavily Price Estimates
  plan_count: 0
  slug: tavily-price-estimates
random_paper: 25
rate_limits:
- limit_count: 2
  name: Tavily Rate Limits
  slug: tavily-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Tavily API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: tavily-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.86
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tavily/tavily-2026-06-20T194930.png
security:
- kind: authentication
  name: Tavily Authentication
  slug: tavily-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tavily Domain Security
  slug: tavily-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tavily Trust Center
  slug: tavily-trust-center
  summary_line: trust center published
slug: tavily
tags:
- Search
- Web Search
- AI Agents
- LLM
- Extract
- Crawl
- Sitemap
- Research
- REST
- LangChain
- LlamaIndex
- Real-Time
- A2A
website: https://www.tavily.com
---
