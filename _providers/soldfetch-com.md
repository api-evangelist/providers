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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: soldfetch-com Agentic Access
  operation_count: 13
  slug: soldfetch-com-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://soldfetch.com
  baseurl_source: declared
  description: The Bulk Search API from soldfetch-com — 1 operation(s) for bulk search.
  name: soldfetch-com Bulk Search API
  phrasing_intents:
  - id: postApiBulkSearch
    intent: Stream keyword searches over SSE
    question: Can I stream eBay sold results for keywords over server-sent events?
  phrasing_ops: 1
  slug: soldfetch-com-bulk-search-api
- baseURL: https://soldfetch.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Capabilities API from soldfetch-com — 1 operation(s) for capabilities.
  name: soldfetch-com Capabilities API
  phrasing_intents:
  - id: getV1Capabilities
    intent: Check the data gate and limits
    question: Which eBay sites are currently enabled for data?
  phrasing_ops: 1
  slug: soldfetch-com-capabilities-api
- baseURL: https://soldfetch.com
  baseurl_source: declared
  description: The Item API from soldfetch-com — 1 operation(s) for item.
  name: soldfetch-com Item API
  phrasing_intents:
  - id: product
    intent: Get details for one eBay item
    question: What does SoldFetch return for a single eBay item?
  phrasing_ops: 1
  slug: soldfetch-com-item-api
- baseURL: https://soldfetch.com
  baseurl_source: declared
  description: The Public API from soldfetch-com — 1 operation(s) for public.
  name: soldfetch-com Public API
  phrasing_intents:
  - id: searchAlias0
    intent: Search sold eBay listings
    question: How do I find sold eBay listings for a keyword?
  phrasing_ops: 1
  slug: soldfetch-com-public-api
- baseURL: https://soldfetch.com
  baseurl_source: declared
  description: The Rapidapi API from soldfetch-com — 1 operation(s) for rapidapi.
  name: soldfetch-com Rapidapi API
  phrasing_intents:
  - id: searchAlias1
    intent: Scrape sold eBay listings
    question: How do I find sold eBay items matching a keyword?
  phrasing_ops: 1
  slug: soldfetch-com-rapidapi-api
- baseURL: https://soldfetch.com
  baseurl_source: declared
  description: The Requests API from soldfetch-com — 1 operation(s) for requests.
  name: soldfetch-com Requests API
  phrasing_intents:
  - id: getRequests
    intent: List my eBay request history
    question: What eBay requests have I sent recently?
  phrasing_ops: 1
  slug: soldfetch-com-requests-api
- baseURL: https://soldfetch.com
  baseurl_source: declared
  description: The Scrape API from soldfetch-com — 6 operation(s) for scrape.
  name: soldfetch-com Scrape API
  phrasing_intents:
  - id: search
    intent: Search sold eBay listings by keyword
    question: How do I find sold listings for a keyword on eBay?
  - id: category
    intent: Search sold listings in a category
    question: Can I scrape sold listings from a specific eBay category?
  - id: postV1ScrapeMax
    intent: Start a bounded eBay sold listing search job
    question: How do I kick off a large eBay sold listing search that pages through many results?
  - id: getV1ScrapeMaxResultsByJobId
    intent: Check a sold listing search job's status and results
    question: Has my eBay sold listing search job finished yet?
  - id: deleteV1ScrapeMaxByJobId
    intent: Cancel a sold listing search job
    question: Can I stop an eBay sold listing search job I started?
  - id: getV1ScrapeMaxByJobIdDownloadCsv
    intent: Download a sold listing search job as CSV
    question: How do I export the results of an eBay sold listing search as a CSV?
  phrasing_ops: 6
  slug: soldfetch-com-scrape-api
- baseURL: https://soldfetch.com
  baseurl_source: declared
  description: The Usage API from soldfetch-com — 1 operation(s) for usage.
  name: soldfetch-com Usage API
  phrasing_intents:
  - id: getUsage
    intent: Check my plan and quota
    question: How many usage requests do I have left on my plan?
  phrasing_ops: 1
  slug: soldfetch-com-usage-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/soldfetch-com/capabilities/soldfetch-com-capability-edges.yml
  title: soldfetch-com Business Capability Map
  type: CapabilityMap
  url: capabilities/soldfetch-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soldfetch-com/agentic-access/soldfetch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soldfetch-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/soldfetch-com/rate-limits/soldfetch-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soldfetch-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soldfetch-com/plans/soldfetch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soldfetch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/soldfetch-com/rules/soldfetch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/soldfetch-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/soldfetch-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soldfetch-com/conventions/soldfetch-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soldfetch-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/soldfetch-com/authentication/soldfetch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soldfetch-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/soldfetch-com/errors/soldfetch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soldfetch-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soldfetch-com/conformance/soldfetch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soldfetch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soldfetch-com/llms/soldfetch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soldfetch-com-llms.txt
- group: other
  href: https://artifacts.apis.io/soldfetch-com/a2a/soldfetch-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/soldfetch-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/soldfetch-com/mcp/soldfetch-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/soldfetch-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/soldfetch-com/mcp/soldfetch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soldfetch-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soldfetch-com/well-known/soldfetch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soldfetch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/soldfetch-com/hosts/soldfetch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soldfetch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/soldfetch-com/vendors/soldfetch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soldfetch-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://soldfetch.com/status
- group: start
  title: ''
  type: GettingStarted
  url: https://soldfetch.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/soldfetch-com/security/soldfetch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soldfetch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soldfetch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://soldfetch.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://soldfetch.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://soldfetch.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soldfetch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soldfetch.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://soldfetch.com/contact
- group: commercial
  href: https://artifacts.apis.io/soldfetch-com/terms/soldfetch-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soldfetch-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soldfetch-com/privacy/soldfetch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soldfetch-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/soldfetch-com/eligibility/soldfetch-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soldfetch-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/soldfetch-com/ai-preferences/soldfetch-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/soldfetch-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/soldfetch-com/data-license/soldfetch-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soldfetch-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.soldfetch.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.soldfetch.com/.well-known/skills/index.json
created: '2026-10-31'
description: SoldFetch offers an eBay Sold Listings & Pricing API that returns up to 200 sold listings per request, including displayed prices, item details, and seller information. Designed for resellers, developers, and enterprises, the service provides free and paid plans, comprehensive documentation, pricing details, and contact support. It enables integration of eBay historical sales data into applications and AI agents.
finops:
- has_sources: true
  method: derived
  name: soldfetch-com Finops
  primary_unit: subscription
  service_category: ''
  slug: soldfetch-com-finops
  template: false
image: https://soldfetch.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at soldfetch.com.
  name: soldfetch-com MCP Server
  slug: soldfetch-com-mcp-yml
modified: '2026-10-31'
name: soldfetch-com
nav: Providers
network: true
overview: 'soldfetch-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bulk Search API, Capabilities API, Item API, and 5 more. Tagged areas include Company, eBay, Listings, Pricing, and Reseller.


  The soldfetch-com catalog on APIs.io includes 1 Spectral governance ruleset.


  soldfetch-com''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: soldfetch-com Plans Pricing
  plan_count: 4
  slug: soldfetch-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: soldfetch-com Rate Limits
  slug: soldfetch-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: soldfetch-com API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 4
    warn: 1
  slug: soldfetch-com-rules
score:
  band: developing
  composite: 51.4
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
    base: 51.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.38
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 53.6
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/soldfetch-com/soldfetch-com-2026-11-03T143513.png
security:
- kind: authentication
  name: soldfetch-com Authentication
  slug: soldfetch-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: soldfetch-com Domain Security
  slug: soldfetch-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: soldfetch
  slug: soldfetch-com-soldfetch
  url: https://artifacts.apis.io/soldfetch-com/skills/soldfetch-com-soldfetch.md
slug: soldfetch-com
tags:
- Company
- eBay
- Listings
- Pricing
- Reseller
website: https://soldfetch.com/
---
