---
access_model:
  confidence: high
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://www.toksta.com/#pricing
  - https://help.toksta.com/public-api/pricing-and-plans
  - https://help.toksta.com/public-api/authentication
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server exposing 18 Toksta tools — campaigns, creator discovery, lists, enrichment, content-fit and audience-fit analysis, and job control — to Claude and ChatGPT c
  name: Toksta MCP Server
  slug: toksta-mcp-server
- baseURL: https://api.toksta.com
  baseurl_source: declared
  description: The Account API from toksta — 1 operation(s) for account.
  name: toksta Account API
  phrasing_intents:
  - id: getAccountUsage
    intent: Get usage and credit summary for the billing month
    question: How many credits have I used this billing month?
  phrasing_ops: 1
  slug: toksta-account-api
- baseURL: https://api.toksta.com
  baseurl_source: declared
  description: The Analysis API from toksta — 6 operation(s) for analysis.
  name: toksta Analysis API
  phrasing_intents:
  - id: startContentMatch
    intent: Start a LinkedIn content-fit analysis
    question: How do I measure how well a creator's content fits a topic?
  - id: startAudienceMatch
    intent: Start a LinkedIn audience-fit analysis
    question: How do I find creators whose audience matches my target?
  - id: getContentMatchResults
    intent: Get content-fit analysis results
    question: What content-fit scores did my analysis return?
  - id: getContentMatchPosts
    intent: Get the matched posts for content-fit
    question: Which posts did the content-fit analysis find for each creator?
  - id: getAudienceMatchResults
    intent: Get audience-fit analysis results
    question: What audience-fit scores did my analysis return?
  - id: getAudienceMatchDetails
    intent: Get detailed audience-fit breakdowns
    question: Who are the top engagers in a creator's audience?
  phrasing_ops: 6
  slug: toksta-analysis-api
- baseURL: https://api.toksta.com
  baseurl_source: declared
  description: The Campaigns API from toksta — 2 operation(s) for campaigns.
  name: toksta Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List my campaigns
    question: Which campaigns have I created?
  - id: createCampaign
    intent: Create a campaign
    question: How do I create a campaign to target creators by keyword and audience?
  - id: getCampaign
    intent: Get a campaign
    question: What are the details of one campaign?
  phrasing_ops: 3
  slug: toksta-campaigns-api
- baseURL: https://api.toksta.com
  baseurl_source: declared
  description: The Creator Lists API from toksta — 2 operation(s) for creator lists.
  name: toksta Creator Lists API
  phrasing_intents:
  - id: listCreatorLists
    intent: List my creator lists
    question: Which creator lists have I saved?
  - id: createCreatorList
    intent: Create a creator list
    question: How do I save a list of creators to a new list?
  - id: saveCreatorsToList
    intent: Add creators to an existing list
    question: How do I add creators to a list I already made?
  phrasing_ops: 3
  slug: toksta-creator-lists-api
- baseURL: https://api.toksta.com
  baseurl_source: declared
  description: The Creators API from toksta — 4 operation(s) for creators.
  name: toksta Creators API
  phrasing_intents:
  - id: searchCreators
    intent: Search public creators by keyword
    question: How do I find public creators matching a keyword?
  - id: discoverySearchCreators
    intent: Rank creators by keyword relevance
    question: How do I find the most relevant LinkedIn creators for a keyword?
  - id: findThoughtLeaders
    intent: Find thought leaders for a topic
    question: How do I find thought leaders on a topic with at least five keywords?
  - id: getCreator
    intent: Get a public creator's profile
    question: How do I fetch one public creator's profile and metrics?
  phrasing_ops: 4
  slug: toksta-creators-api
- baseURL: https://api.toksta.com
  baseurl_source: declared
  description: The Enrichment API from toksta — 2 operation(s) for enrichment.
  name: toksta Enrichment API
  phrasing_intents:
  - id: startCreatorEnrichment
    intent: Start enriching a creator's profile
    question: How do I pull LinkedIn profile data for a set of creators?
  - id: getEnrichmentResults
    intent: Get enriched creator profile results
    question: Where do I fetch the enriched profile data for creators I started?
  phrasing_ops: 2
  slug: toksta-enrichment-api
- baseURL: https://api.toksta.com
  baseurl_source: declared
  description: The Evidence API from toksta — 1 operation(s) for evidence.
  name: toksta Evidence API
  phrasing_intents:
  - id: getSearchResultPosts
    intent: Get the posts behind keyword search results
    question: Which LinkedIn posts back the keyword evidence for a creator selection?
  phrasing_ops: 1
  slug: toksta-evidence-api
- baseURL: https://api.toksta.com
  baseurl_source: declared
  description: The Jobs API from toksta — 4 operation(s) for jobs.
  name: toksta Jobs API
  phrasing_intents:
  - id: getJobStatus
    intent: Check a discovery job's status
    question: Has my creator-discovery job finished yet?
  - id: getJobResults
    intent: Fetch one discovery job's results
    question: How do I get the full result of a single discovery job?
  - id: getBulkJobResults
    intent: Fetch results for several discovery jobs at once
    question: How do I fetch the results of several creator-discovery jobs in one request?
  - id: cancelJob
    intent: Cancel a running discovery job
    question: How do I stop a discovery job that's still running?
  phrasing_ops: 4
  slug: toksta-jobs-api
- baseURL: https://api.toksta.com
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from toksta — 4 operation(s) for system.
  name: toksta System API
  phrasing_intents:
  - id: getHealth
    intent: Check the service is up
    question: Is the Toksta service up right now?
  - id: getReady
    intent: Check the service is ready
    question: Is the service ready to accept my requests?
  - id: getVersion
    intent: Get the service version
    question: Which version of the service is running?
  - id: getV1
    intent: List v1 endpoint metadata
    question: What endpoints does the v1 API expose?
  phrasing_ops: 4
  slug: toksta-system-api
artifact_total: 23
collections:
- collection_type: open
  name: Toksta Public API
  slug: open-toksta-public-api
common:
- group: other
  href: https://artifacts.apis.io/toksta/overlays/toksta-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/toksta-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.toksta.com
- group: company
  title: ''
  type: Blog
  url: https://www.toksta.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://hub.toksta.com/signup
- group: start
  title: ''
  type: Login
  url: https://hub.toksta.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.toksta.com/public-api/toksta-public-api
- group: docs
  title: ''
  type: Documentation
  url: https://help.toksta.com/public-api/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://help.toksta.com/public-api/toksta-public-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.toksta.com/public-api/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.toksta.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.toksta.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.toksta.com/#pricing
- group: agent
  href: https://artifacts.apis.io/toksta/mcp/toksta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/toksta-mcp.yml
- group: agent
  href: https://artifacts.apis.io/toksta/llms/toksta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toksta-llms.txt
- group: agent
  href: https://artifacts.apis.io/toksta/well-known/toksta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toksta-well-known.yml
- group: auth
  href: https://artifacts.apis.io/toksta/authentication/toksta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toksta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/toksta/scopes/toksta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/toksta-scopes.yml
- group: design
  href: https://artifacts.apis.io/toksta/conventions/toksta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toksta-conventions.yml
- group: design
  href: https://artifacts.apis.io/toksta/errors/toksta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toksta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toksta/data-model/toksta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toksta-data-model.yml
- group: operate
  href: https://artifacts.apis.io/toksta/rate-limits/toksta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toksta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toksta/plans/toksta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toksta-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toksta/lifecycle/toksta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/toksta-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/toksta/conformance/toksta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toksta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toksta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/toksta/security/toksta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toksta-domain-security.yml
created: '2026-07-17'
description: 'Toksta is a B2B influencer marketing intelligence platform that uses AI agents to research, filter, and match creators at scale for enterprise brands. It runs a vetted B2B creator database with LinkedIn and YouTube influencer search, automated relevance scoring (AI Match), granular vetting benchmarks (Deep Metrics), campaign management, brand monitoring, and reporting. Toksta ships two machine surfaces: the Toksta Public API v1 at api.toksta.com — a credit-metered REST API with a published OpenAPI 3.0.3 document and Swagger UI, covering creator search and discovery, enrichment, content-match and audience-match analysis jobs, post evidence, campaigns, creator lists and account usage — and a hosted, OAuth-protected MCP server at mcp.toksta.com exposing 18 tools to Claude and ChatGPT custom connectors. Async work is polling-only; there are no webhooks in v1. Toksta is a portfolio company of Seedcamp.'
finops:
- has_sources: true
  method: derived
  name: toksta Finops
  primary_unit: workspace
  service_category: ''
  slug: toksta-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toksta.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.toksta.com over HTTP requiring OAuth; 18 tools listed.
  name: toksta MCP Server
  slug: toksta-mcp
modified: '2026-08-13'
name: toksta
nav: Providers
network: true
overview: 'toksta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Analysis API, Campaigns API, and 7 more. Tagged areas include Company, Influencer Marketing, Marketing, B2B, and Creator Discovery.


  The toksta catalog on APIs.io includes 1 Spectral governance ruleset.


  toksta''s developer surface includes engineering blog, signup flow, documentation, API reference, getting-started guide, support, pricing, and 19 more developer resources.'
plans:
- name: toksta Plans Pricing
  plan_count: 5
  slug: toksta-plans-pricing
- name: toksta Price Estimates
  plan_count: 0
  slug: toksta-price-estimates
random_paper: 22
rate_limits:
- limit_count: 5
  name: toksta Rate Limits
  slug: toksta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: toksta API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 8
    warn: 7
  slug: toksta-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.26
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 53.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 47.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/toksta/toksta-2026-08-17T082400.png
security:
- kind: authentication
  name: toksta Authentication
  slug: toksta-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: toksta Domain Security
  slug: toksta-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: Discover and shortlist B2B creators
  slug: toksta-discover-and-shortlist-creators
  url: https://artifacts.apis.io/toksta/skills/toksta-discover-and-shortlist-creators.md
- name: Enrich creators and read the bill
  slug: toksta-enrich-creators
  url: https://artifacts.apis.io/toksta/skills/toksta-enrich-creators.md
- name: Run a thought-leader discovery job
  slug: toksta-run-a-thought-leader-discovery-job
  url: https://artifacts.apis.io/toksta/skills/toksta-run-a-thought-leader-discovery-job.md
- name: Score creator fit for a campaign
  slug: toksta-score-creator-fit-for-a-campaign
  url: https://artifacts.apis.io/toksta/skills/toksta-score-creator-fit-for-a-campaign.md
slug: toksta
tags:
- Company
- Influencer Marketing
- Marketing
- B2B
- Creator Discovery
- AI Agents
- LinkedIn
- YouTube
- Software-as-a-Service
- Creator Data
- MCP
- Brand Monitoring
website: https://www.toksta.com
---
