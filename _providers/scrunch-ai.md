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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Scrunch AI Agentic Access
  operation_count: 44
  slug: scrunch-ai-agentic-access
  summary_line: 44 operations · 20 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The agent-traffic API from Scrunch AI — 1 operation(s) for agent-traffic.
  name: Scrunch AI Agent Traffic API
  phrasing_intents:
  - id: getAgentTraffic
    intent: Get aggregated bot and AI agent traffic
    question: How much bot and AI agent traffic has my site received?
  phrasing_ops: 1
  slug: scrunch-ai-agent-traffic-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The ai-referrals API from Scrunch AI — 3 operation(s) for ai-referrals.
  name: Scrunch AI AI Referrals API
  phrasing_intents:
  - id: disableAiReferralsConnection
    intent: Soft-disable an AI Referrals connection
    question: How do I stop one of my AI Referrals connections from receiving events?
  - id: listAiReferralsConnections
    intent: List AI Referrals push connections
    question: Which AI Referrals push connections exist for my brand?
  - id: registerAiReferralsConnection
    intent: Register an AI Referrals push connection
    question: How do I start pushing AI referral events for a website?
  - id: pushAiReferralsEvents
    intent: Push AI referral events
    question: How do I send daily AI referral events to a registered connection?
  phrasing_ops: 4
  slug: scrunch-ai-ai-referrals-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The axp-render API from Scrunch AI — 1 operation(s) for axp-render.
  name: Scrunch AI Axp Render API
  phrasing_intents:
  - id: bulkRenderOptimizedPages
    intent: Queue optimized page renders for a site
    question: How do I render a batch of paths as optimized AXP pages?
  phrasing_ops: 1
  slug: scrunch-ai-axp-render-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The Brands API from Scrunch AI — 6 operation(s) for brands.
  name: Scrunch AI Brands API
  phrasing_intents:
  - id: archiveCompetitor
    intent: Archive a brand's competitor
    question: How do I remove a competitor from a brand?
  - id: getCompetitor
    intent: Get one competitor of a brand
    question: How do I look up a single competitor for a brand?
  - id: updateCompetitor
    intent: Update a brand's competitor
    question: How do I rename a competitor on a brand?
  - id: archivePersona
    intent: Archive a brand's persona
    question: How do I remove a persona from a brand?
  - id: getPersona
    intent: Get one persona of a brand
    question: How do I look up a single persona for a brand?
  - id: updatePersona
    intent: Update a brand's persona
    question: How do I rename a persona on a brand?
  - id: createBrand
    intent: Create a brand
    question: How do I add a new brand?
  - id: listBrands
    intent: List brands
    question: Which brands are available?
  phrasing_ops: 15
  slug: scrunch-ai-brands-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The orchestration API from Scrunch AI — 2 operation(s) for orchestration.
  name: Scrunch AI Orchestration API
  phrasing_intents:
  - id: createOptimizeAndDeployPipeline
    intent: Audit, optimize and deploy a brand's pages
    question: How do I audit a brand's pages and push the optimized version live?
  - id: getOptimizeAndDeployStatus
    intent: Check an optimize-and-deploy pipeline's status
    question: Has my optimize-and-deploy pipeline finished yet?
  phrasing_ops: 2
  slug: scrunch-ai-orchestration-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The Page Audits API from Scrunch AI — 2 operation(s) for page audits.
  name: Scrunch AI Page Audits API
  phrasing_intents:
  - id: createPageAudits
    intent: Audit a list of URLs
    question: How do I audit several URLs for a brand?
  - id: listPageAudits
    intent: List a brand's page audits
    question: Which pages have been audited for a brand?
  - id: getPageAudit
    intent: Get one page audit
    question: What did a single page audit find?
  phrasing_ops: 3
  slug: scrunch-ai-page-audits-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The Prompts API from Scrunch AI — 2 operation(s) for prompts.
  name: Scrunch AI Prompts API
  phrasing_intents:
  - id: archivePrompt
    intent: Archive a prompt
    question: How do I soft delete a prompt so it stops being tracked but its history stays?
  - id: getPrompt
    intent: Get a prompt by ID
    question: How do I fetch a single prompt by its ID along with its platforms, tags and topics?
  - id: createPrompt
    intent: Create a prompt with variants
    question: How do I create a prompt that gets variants on each AI platform?
  - id: listPrompts
    intent: List active prompts for a brand
    question: Which active prompts are configured for AI visibility tracking on my brand?
  phrasing_ops: 4
  slug: scrunch-ai-prompts-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The Query API from Scrunch AI — 1 operation(s) for query.
  name: Scrunch AI Query API
  phrasing_intents:
  - id: query
    intent: Query aggregated observation data
    question: How do I get aggregated observation data for a brand across dimensions and metrics?
  phrasing_ops: 1
  slug: scrunch-ai-query-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The Responses API from Scrunch AI — 1 operation(s) for responses.
  name: Scrunch AI Responses API
  phrasing_intents:
  - id: listResponses
    intent: List AI responses with evaluation data
    question: Can I see every AI response a brand got, with its evaluation and citations?
  phrasing_ops: 1
  slug: scrunch-ai-responses-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The sitemap API from Scrunch AI — 4 operation(s) for sitemap.
  name: Scrunch AI Sitemap API
  phrasing_intents:
  - id: exportSitemapPages
    intent: Export sitemap pages as CSV or XLSX
    question: How do I download every page in a sitemap as a CSV or Excel file?
  - id: getSitemapPageMetrics
    intent: Get time-series metrics for one sitemap page
    question: How has a single page performed over time in citations, AI referrals and agent traffic?
  - id: getSitemapPage
    intent: Get details of one sitemap page
    question: What is the title, description and audit score of a specific sitemap page?
  - id: listSitemapPages
    intent: List pages in a sitemap
    question: Which pages did the sitemap crawler discover for my brand?
  phrasing_ops: 4
  slug: scrunch-ai-sitemap-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The Signals API from Scrunch AI — 6 operation(s) exposing Scrunch's nightly detection sweep as a queryable feed of statistically-tested level changes and trends in AI visibility metrics (presence_rate
  name: Scrunch AI Signals API
  phrasing_intents:
  - id: listSignals
    intent: List AI-visibility signals for a brand
    question: What level changes or trends has my brand seen in AI visibility?
  - id: listSignalAnchors
    intent: List dates with user-facing signals
    question: On which dates were user-facing signals detected?
  - id: listSignalReactions
    intent: List reactions on signals
    question: What have my teammates marked as useful on our signals?
  - id: getSignal
    intent: Get one signal by ID
    question: What does a specific signal say happened and why it matters?
  - id: setSignalReaction
    intent: React to a signal
    question: How do I mark a signal as useful or dismissed?
  - id: clearSignalReaction
    intent: Clear my reaction to a signal
    question: How do I remove my reaction on a signal?
  phrasing_ops: 6
  slug: scrunch-ai-signals-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The Collections API from Scrunch AI — 1 operation(s) for collections.
  name: Scrunch AI Collections API
  phrasing_intents:
  - id: createCollection
    intent: Trigger on-demand collection for a prompt
    question: How do I collect responses to a prompt across several AI platforms at once?
  phrasing_ops: 1
  slug: scrunch-ai-collections-api
- baseURL: https://api.scrunchai.com/v1
  baseurl_source: declared
  description: The Scrunch Data API API from Scrunch AI — 1 operation(s) for scrunch data api.
  name: Scrunch AI Scrunch Data API
  phrasing_intents:
  - id: root__get
    intent: Get the Scrunch Data API root
    question: What does the Scrunch Data API root return?
  phrasing_ops: 1
  slug: scrunch-ai-scrunch-data-api-api
arazzos:
- description: Create a brand, add a competitor and persona, seed a tracking prompt, and verify the prompt library.
  name: Scrunch - Onboard a brand and seed tracking
  slug: scrunch-ai-onboard-and-track
- description: Submit pages to the Optimize-and-Deploy pipeline and poll for completion.
  name: Scrunch - Optimize and deploy pages, then poll
  slug: scrunch-ai-optimize-and-deploy
- description: List brands, pick one, and pull aggregated AI visibility metrics for it.
  name: Scrunch - Resolve a brand and query AI visibility
  slug: scrunch-ai-query-visibility
artifact_total: 44
asyncapis:
- description: ''
  name: Scrunch Ai Webhooks
  slug: scrunch-ai-webhooks
collections:
- collection_type: open
  name: Scrunch Data agent-traffic API
  slug: open-scrunch-ai-agent-traffic-api
- collection_type: open
  name: Scrunch Data agent-traffic ai-referrals API
  slug: open-scrunch-ai-ai-referrals-api
- collection_type: open
  name: Scrunch Data agent-traffic axp-render API
  slug: open-scrunch-ai-axp-render-api
- collection_type: open
  name: Scrunch Data agent-traffic Brands API
  slug: open-scrunch-ai-brands-api
- collection_type: open
  name: Scrunch Data agent-traffic orchestration API
  slug: open-scrunch-ai-orchestration-api
- collection_type: open
  name: Scrunch Data agent-traffic Page Audits API
  slug: open-scrunch-ai-page-audits-api
- collection_type: open
  name: Scrunch Data agent-traffic Prompts API
  slug: open-scrunch-ai-prompts-api
- collection_type: open
  name: Scrunch Data agent-traffic Query API
  slug: open-scrunch-ai-query-api
- collection_type: open
  name: Scrunch Data agent-traffic Responses API
  slug: open-scrunch-ai-responses-api
- collection_type: open
  name: Scrunch Data Signals API
  slug: open-scrunch-ai-signals-api
- collection_type: open
  name: Scrunch Data agent-traffic sitemap API
  slug: open-scrunch-ai-sitemap-api
common:
- group: other
  href: https://artifacts.apis.io/scrunch-ai/capabilities/scrunch-ai-capability-edges.yml
  title: Scrunch AI Business Capability Map
  type: CapabilityMap
  url: capabilities/scrunch-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/scrunch-ai/overlays/scrunch-ai-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scrunch-ai-data-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/scrunch-ai/overlays/scrunch-ai-signals-api-overlay.yaml
  title: Signals API enhancements
  type: Overlay
  url: overlays/scrunch-ai-signals-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://scrunch.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.scrunch.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.scrunch.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.scrunch.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.scrunch.com/getting-started/quickstart-query
- group: auth
  href: https://artifacts.apis.io/scrunch-ai/authentication/scrunch-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrunch-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scrunch-ai/scopes/scrunch-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scrunch-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/errors/scrunch-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrunch-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/conventions/scrunch-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scrunch-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/data-model/scrunch-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrunch-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/conformance/scrunch-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrunch-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/lifecycle/scrunch-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scrunch-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scrunchai.com
- group: agent
  href: https://artifacts.apis.io/scrunch-ai/llms/scrunch-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrunch-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/scrunch-ai/mcp/scrunch-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrunch-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/scrunch-ai/mcp/scrunch-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/scrunch-ai-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/scrunch-ai/examples/scrunch-ai-examples.yml
  title: ''
  type: Examples
  url: examples/scrunch-ai-examples.yml
- group: commercial
  href: https://artifacts.apis.io/scrunch-ai/plans/scrunch-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrunch-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scrunch-ai/rate-limits/scrunch-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrunch-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/components/scrunch-ai-components.yml
  title: ''
  type: Components
  url: components/scrunch-ai-components.yml
- group: auth
  href: https://artifacts.apis.io/scrunch-ai/security/scrunch-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scrunch-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.scrunchai.com/
- group: design
  href: https://artifacts.apis.io/scrunch-ai/asyncapi/scrunch-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scrunch-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/scrunch-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/arazzo/scrunch-ai-onboard-and-track.yml
  title: Onboard a brand and seed tracking
  type: Arazzo
  url: arazzo/scrunch-ai-onboard-and-track.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/arazzo/scrunch-ai-query-visibility.yml
  title: Resolve a brand and query AI visibility
  type: Arazzo
  url: arazzo/scrunch-ai-query-visibility.yml
- group: design
  href: https://artifacts.apis.io/scrunch-ai/arazzo/scrunch-ai-optimize-and-deploy.yml
  title: Optimize and deploy pages, then poll
  type: Arazzo
  url: arazzo/scrunch-ai-optimize-and-deploy.yml
- group: agent
  href: https://artifacts.apis.io/scrunch-ai/agentic-access/scrunch-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrunch-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scrunch-ai/security/scrunch-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrunch-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scrunch-ai
- group: company
  title: ''
  type: Blog
  url: https://scrunch.com/blog
- group: operate
  title: ''
  type: Support
  url: https://scrunch.com/faqs
- group: commercial
  title: ''
  type: Pricing
  url: https://scrunch.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.scrunchai.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.scrunchai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrunch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrunch.com/privacy
- group: commercial
  href: https://artifacts.apis.io/scrunch-ai/terms/scrunch-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scrunch-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scrunch-ai/privacy/scrunch-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scrunch-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scrunch-ai/compliance/scrunch-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scrunch-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/scrunch-ai/eligibility/scrunch-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scrunch-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scrunch-ai/ai-preferences/scrunch-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scrunch-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scrunch-ai/data-license/scrunch-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scrunch-ai-data-license.yml
created: '2026-07-17'
description: 'Scrunch AI (scrunch.com) is an AI customer experience platform for AI search visibility and optimization - often called Answer Engine Optimization (AEO/GEO). It monitors and optimizes how a brand shows up across AI assistants and answer engines (ChatGPT, Perplexity, Claude, Gemini, Google AI Overviews, Copilot): tracking brand presence, position, sentiment, citations, and competitor share of voice; measuring AI bot and agent crawl traffic; auditing pages for AI search readiness; and running an Optimize-and-Deploy pipeline that audits, optimizes, and publishes machine-readable page versions through its Agent Experience Platform (AXP). Scrunch exposes a REST Data API (api.scrunchai.com/v1, Bearer API keys with query/configure/create-brand scopes), a hosted MCP server ("Scrunchie") for Claude, ChatGPT, Cursor and other clients, and Looker Studio / Data Studio connectors. The Data API also exposes a Signals surface - a nightly detection sweep of statistically-tested level changes
  and trends, with stable signal fingerprints and team reactions. Backed by Homebrew and Mayfield; acquired by Sitecore in June 2026 and operating as a standalone platform.'
finops:
- has_sources: true
  method: derived
  name: Scrunch AI Finops
  primary_unit: subscription
  service_category: ''
  slug: scrunch-ai-finops
  template: false
image: https://cdn.sanity.io/images/3lyosn52/production/3846d0bcd45fb4d64491c6d548d181d696aaa339-1200x753.png?rect=0,62,1200,630&w=1200&h=630&q=75&fit=crop&auto=format
layout: provider
mcp_servers:
- description: Remote MCP server at app.scrunchai.com over streamable HTTP; 33 tools listed.
  name: Scrunch AI MCP Server
  slug: scrunch
modified: '2026-08-13'
name: Scrunch AI
nav: Providers
network: true
overview: 'Scrunch AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent Traffic API, AI Referrals API, Axp Render API, and 10 more. Tagged areas include Company, Artificial Intelligence, AI Search, Answer Engine Optimization, and Generative Engine Optimization.


  The Scrunch AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Scrunch AI''s developer surface includes documentation, API reference, getting-started guide, authentication, code examples, engineering blog, support, and 39 more developer resources.'
plans:
- name: Scrunch AI Plans Pricing
  plan_count: 2
  slug: scrunch-ai-plans-pricing
- name: Scrunch AI Price Estimates
  plan_count: 0
  slug: scrunch-ai-price-estimates
random_paper: 5
rate_limits:
- limit_count: 0
  name: Scrunch AI Rate Limits
  slug: scrunch-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Scrunch AI API Rules
  rule_count: 54
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 16
  slug: scrunch-ai-rules
scopes:
- name: Scrunch AI Scopes
  scope_count: 3
  slug: scrunch-ai-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 15.1
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.01
  coverage:
    artifact_dirs: 43
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 65.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 76.9
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/scrunch-ai/scrunch-ai-2026-08-17T081741.png
security:
- kind: authentication
  name: Scrunch AI Authentication
  slug: scrunch-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Scrunch AI Domain Security
  slug: scrunch-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Scrunch AI Trust Center
  slug: scrunch-ai-trust-center
  summary_line: SOC 2 Type II
skill_count: 5
skills:
- name: Ingest AI agent traffic and referrals into Scrunch
  slug: scrunch-ai-agent-traffic-ingestion
  url: https://artifacts.apis.io/scrunch-ai/skills/scrunch-ai-agent-traffic-ingestion.md
- name: Onboard a brand in Scrunch AI
  slug: scrunch-ai-onboard-brand
  url: https://artifacts.apis.io/scrunch-ai/skills/scrunch-ai-onboard-brand.md
- name: Run the Scrunch Optimize-and-Deploy pipeline
  slug: scrunch-ai-optimize-and-deploy
  url: https://artifacts.apis.io/scrunch-ai/skills/scrunch-ai-optimize-and-deploy.md
- name: Query Scrunch AI visibility metrics
  slug: scrunch-ai-query-visibility
  url: https://artifacts.apis.io/scrunch-ai/skills/scrunch-ai-query-visibility.md
- name: Triage Scrunch AI visibility signals
  slug: scrunch-ai-triage-signals
  url: https://artifacts.apis.io/scrunch-ai/skills/scrunch-ai-triage-signals.md
slug: scrunch-ai
tags:
- Company
- Artificial Intelligence
- AI Search
- Answer Engine Optimization
- Generative Engine Optimization
- Brand Visibility
- Analytics
- SEO
- Agent Experience
- MCP
website: https://scrunch.com
---
