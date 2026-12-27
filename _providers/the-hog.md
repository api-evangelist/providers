---
access_model:
  confidence: high
  label: Waitlist (beta launch full)
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://thehog.ai/pricing
  - authentication
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: The Hog Agentic Access
  operation_count: 52
  slug: the-hog-agentic-access
  summary_line: 52 operations · 12 acting
api_count: 1
apis:
- baseURL: https://developer.thehog.ai
  baseurl_source: declared
  description: The Company Search API from The Hog — 1 operation(s) for company search.
  name: The Hog Company Search API
  phrasing_intents:
  - id: searchCompanies
    intent: Search for companies
    question: How do I find a company by name or domain?
  phrasing_ops: 1
  slug: the-hog-company-search-api
- baseURL: https://developer.thehog.ai
  baseurl_source: declared
  description: The Deep Research API from The Hog — 1 operation(s) for deep research.
  name: The Hog Deep Research API
  phrasing_intents:
  - id: startDeepResearch
    intent: Start a deep research job
    question: How do I ask The Hog to research a prompt and return structured data?
  phrasing_ops: 1
  slug: the-hog-deep-research-api
- baseURL: https://developer.thehog.ai
  baseurl_source: declared
  description: The Enrichments API from The Hog — 2 operation(s) for enrichments.
  name: The Hog Enrichments API
  phrasing_intents:
  - id: submitEnrichment
    intent: Enrich a contact or batch of contacts
    question: How do I verify a person's email or phone with a signal?
  - id: getEnrichment
    intent: Check an enrichment request
    question: Has my contact enrichment finished?
  phrasing_ops: 2
  slug: the-hog-enrichments-api
- baseURL: https://developer.thehog.ai
  baseurl_source: declared
  description: The Monitors API from The Hog — 4 operation(s) for monitors.
  name: The Hog Monitors API
  phrasing_intents:
  - id: createMonitor
    intent: Create a recurring monitor
    question: How do I set up a monitor that runs on a schedule and saves matching events?
  - id: listMonitors
    intent: List monitors
    question: Which monitors are set up for my organization?
  - id: updateMonitor
    intent: Update a monitor
    question: Can I change a monitor's schedule or pause it?
  - id: deleteMonitor
    intent: Delete a monitor
    question: How do I remove a monitor I no longer need?
  - id: getMonitor
    intent: Get a monitor
    question: What configuration does a specific monitor have?
  - id: runMonitorNow
    intent: Run a monitor immediately
    question: Can I trigger a monitor run right now instead of waiting for its schedule?
  - id: listMonitorEvents
    intent: List events found by a monitor
    question: What events has a monitor found?
  phrasing_ops: 7
  slug: the-hog-monitors-api
- baseURL: https://developer.thehog.ai
  baseurl_source: declared
  description: The Operations API from The Hog — 2 operation(s) for operations.
  name: The Hog Operations API
  phrasing_intents:
  - id: listOperations
    intent: List my recent background operations
    question: What background operations have I run recently in The Hog?
  - id: getOperation
    intent: Check a background operation's status
    question: Has my background operation finished yet?
  phrasing_ops: 2
  slug: the-hog-operations-api
- baseURL: https://developer.thehog.ai
  baseurl_source: declared
  description: The People Search API from The Hog — 2 operation(s) for people search.
  name: The Hog People Search API
  phrasing_intents:
  - id: estimatePeopleSearch
    intent: Estimate credits for a people search
    question: How many credits will a people search cost before I run it?
  - id: searchPeople
    intent: Search people and signals
    question: How do I find people matching a name and company?
  phrasing_ops: 2
  slug: the-hog-people-search-api
- baseURL: https://developer.thehog.ai
  baseurl_source: declared
  description: The Scrapers API from The Hog — 34 operation(s) for scrapers.
  name: The Hog Scrapers API
  phrasing_intents:
  - id: detectImageDeepfake
    intent: Detect deepfakes in an image
    question: Can I check whether a photo has been manipulated with face-swapping deepfake software?
  - id: findLinkedInCompanies
    intent: Find LinkedIn company URLs from domains
    question: How do I get the LinkedIn company page URL for a website domain?
  - id: getLinkedInProfile
    intent: Get public LinkedIn profile details
    question: What public profile details can I fetch for a LinkedIn username?
  - id: getLinkedInCompany
    intent: Get public LinkedIn company details
    question: What public company details can I fetch for a LinkedIn slug?
  - id: listLinkedInCompanyPosts
    intent: List recent posts from a company page
    question: What has a company posted recently on LinkedIn?
  - id: listLinkedInProfilePosts
    intent: Queue a profile posts scrape
    question: How do I scrape the posts a public LinkedIn profile has made?
  - id: searchLinkedInKeywordPosts
    intent: Search LinkedIn posts by keyword
    question: Can I search public LinkedIn posts for a keyword?
  - id: listLinkedInPostReactions
    intent: List reactions on LinkedIn posts
    question: Who has reacted to a set of LinkedIn posts?
  phrasing_ops: 34
  slug: the-hog-scrapers-api
- baseURL: https://developer.thehog.ai
  baseurl_source: declared
  description: The Search API from The Hog — 2 operation(s) for search.
  name: The Hog Search API
  phrasing_intents:
  - id: submitSearch
    intent: Run a web or social search
    question: How do I search the web and social media for a keyword?
  - id: listSearches
    intent: List past searches
    question: What searches has my organization run before?
  - id: getSearchResult
    intent: Get a completed search result
    question: Has my search finished, and what did it find?
  phrasing_ops: 3
  slug: the-hog-search-api
artifact_total: 32
collections:
- collection_type: open
  name: The Hog Company Search API
  slug: open-the-hog-company-search-api
- collection_type: open
  name: The Hog Company Search Deep Research API
  slug: open-the-hog-deep-research-api
- collection_type: open
  name: The Hog Company Search Enrichments API
  slug: open-the-hog-enrichments-api
- collection_type: open
  name: The Hog Company Search Monitors API
  slug: open-the-hog-monitors-api
- collection_type: open
  name: The Hog Company Search Operations API
  slug: open-the-hog-operations-api
- collection_type: open
  name: The Hog Company Search People Search API
  slug: open-the-hog-people-search-api
- collection_type: open
  name: The Hog Company Search Scrapers API
  slug: open-the-hog-scrapers-api
- collection_type: open
  name: The Hog Company Search API
  slug: open-the-hog-search-api
common:
- group: other
  href: https://artifacts.apis.io/the-hog/capabilities/the-hog-capability-edges.yml
  title: The Hog Business Capability Map
  type: CapabilityMap
  url: capabilities/the-hog-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://thehog.ai/
- group: other
  href: https://artifacts.apis.io/the-hog/overlays/the-hog-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/the-hog-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.thehog.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thehog.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.thehog.ai/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.thehog.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://thehog.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://thehog.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.thehog.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thehog.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thehog.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/The-Hog
- group: auth
  href: https://artifacts.apis.io/the-hog/authentication/the-hog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-hog-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-hog/conventions/the-hog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-hog-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-hog/conventions/the-hog-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/the-hog-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-hog/errors/the-hog-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-hog-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/the-hog/rate-limits/the-hog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-hog-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/the-hog/mcp/the-hog-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-hog-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-hog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/the-hog/packages/the-hog-packages.yml
  title: ''
  type: Packages
  url: packages/the-hog-packages.yml
- group: agent
  href: https://artifacts.apis.io/the-hog/well-known/the-hog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-hog-well-known.yml
- group: design
  href: https://artifacts.apis.io/the-hog/lifecycle/the-hog-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-hog-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/the-hog/conformance/the-hog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-hog-conformance.yml
- group: design
  href: https://artifacts.apis.io/the-hog/data-model/the-hog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-hog-data-model.yml
- group: agent
  href: https://artifacts.apis.io/the-hog/llms/the-hog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-hog-llms.txt
- group: auth
  href: https://artifacts.apis.io/the-hog/security/the-hog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-hog-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/the-hog/agentic-access/the-hog-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-hog-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/the-hog/a2a/the-hog-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/the-hog-a2a.yml
- group: build
  href: https://artifacts.apis.io/the-hog/mcp/the-hog-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/the-hog-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/the-hog/plans/the-hog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-hog-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/the-hog/scopes/the-hog-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/the-hog-scopes.yml
- group: build
  href: https://artifacts.apis.io/the-hog/cli/the-hog-cli.yml
  title: ''
  type: CLI
  url: cli/the-hog-cli.yml
- group: build
  href: https://artifacts.apis.io/the-hog/packages/the-hog-packages.yml
  title: ''
  type: SDKs
  url: packages/the-hog-packages.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@thehog.ai
- group: commercial
  href: https://artifacts.apis.io/the-hog/terms/the-hog-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-hog-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-hog/privacy/the-hog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-hog-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-hog/eligibility/the-hog-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-hog-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/the-hog/the-hog-cli
created: '2026-07-17'
description: The Hog is a real-time web intelligence API for AI agents and go-to-market teams, founded in 2025 (Y Combinator F25) by Hudson Liao and Paulo Nascimento in San Francisco. One credit-based REST API unifies company and people search, contact enrichment, LLM-powered deep research, multi-platform web and social scraping (LinkedIn, X, Reddit, Instagram, TikTok, YouTube, Facebook), SEO intelligence, and recurring signal monitors. Fast calls return synchronously; long-running jobs run asynchronously with polling, organization-scoped idempotency keys, cursor pagination, request-id tracing, and a consistent JSON error envelope. A hosted OAuth MCP server and a local stdio MCP package expose the same capabilities to agents.
finops:
- has_sources: true
  method: derived
  name: The Hog Finops
  primary_unit: 1k calls
  service_category: ''
  slug: the-hog-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-hog.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.thehog.ai.
  name: The Hog
  slug: the-hog
modified: '2026-08-14'
name: The Hog
nav: Providers
network: true
overview: 'The Hog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Company Search API, Deep Research API, Enrichments API, and 5 more. Tagged areas include Company, GTM Intelligence, Sales Intelligence, Data Enrichment, and Web Scraping.


  The The Hog catalog on APIs.io includes 1 Spectral governance ruleset.


  The Hog''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 32 more developer resources.'
plans:
- name: The Hog Plans Pricing
  plan_count: 13
  slug: the-hog-plans-pricing
- name: The Hog Price Estimates
  plan_count: 0
  slug: the-hog-price-estimates
random_paper: 4
rate_limits:
- limit_count: 2
  name: The Hog Rate Limits
  slug: the-hog-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: The Hog API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 5
  slug: the-hog-rules
scopes:
- name: The Hog Scopes
  scope_count: 7
  slug: the-hog-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.93
  coverage:
    artifact_dirs: 39
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 56.7
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/the-hog/the-hog-2026-08-17T082336.png
security:
- kind: authentication
  name: The Hog Authentication
  slug: the-hog-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: The Hog Domain Security
  slug: the-hog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: Build a prospect list with The Hog
  slug: the-hog-build-prospect-list
  url: https://artifacts.apis.io/the-hog/skills/the-hog-build-prospect-list.md
- name: thehog-cli
  slug: the-hog-cli-provider-skill
  url: https://artifacts.apis.io/the-hog/skills/the-hog-cli-provider-skill.md
- name: Run structured deep research with The Hog
  slug: the-hog-deep-research
  url: https://artifacts.apis.io/the-hog/skills/the-hog-deep-research.md
- name: Scrape and extract web data with The Hog
  slug: the-hog-scrape-and-extract
  url: https://artifacts.apis.io/the-hog/skills/the-hog-scrape-and-extract.md
- name: Monitor social signals with The Hog
  slug: the-hog-social-monitoring
  url: https://artifacts.apis.io/the-hog/skills/the-hog-social-monitoring.md
- name: Thehog
  slug: the-hog-thehog-provider-skill
  url: https://artifacts.apis.io/the-hog/skills/the-hog-thehog-provider-skill.md
slug: the-hog
tags:
- Company
- GTM Intelligence
- Sales Intelligence
- Data Enrichment
- Web Scraping
- People Data
- Company Data
- Deep Research
- Social Monitoring
- MCP
- AI Agents
- Y Combinator
- A2A
website: https://thehog.ai/
---
