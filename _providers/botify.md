---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server at mcp.botify.com, advertised via RFC 9728 protected-resource metadata as "Botify Agents MCP" with the single scope mcp_read_write. Authorization is delegated to a
  name: Botify Agents MCP
  slug: botify-agents-mcp
- baseURL: https://api.botify.com/v1
  baseurl_source: declared
  description: The Analysis API from Botify — 30 operation(s) for analysis.
  name: Botify Analysis API
  phrasing_intents:
  - id: getAnalysisSummary
    intent: Get an analysis's summary
    question: What does a Botify analysis contain overall?
  - id: getCrawlStatistics
    intent: Get global crawl statistics for an analysis
    question: What are the global crawl statistics for an analysis?
  - id: getCrawlStatisticsByFrequency
    intent: Get crawl statistics by time frequency
    question: How did crawl statistics trend over time in an analysis?
  - id: getCrawlStatisticsUrls
    intent: List crawled URLs for an analysis
    question: Which URLs were crawled most recently in an analysis?
  - id: getGanalyticsOrphanURLs
    intent: List URLs found in Google Analytics but not crawled
    question: Which URLs generated visits in Google Analytics but were never crawled?
  - id: getLinksPercentiles
    intent: Get inlink percentiles for an analysis
    question: What are the inlink percentiles for an analysis?
  - id: getPageRankLost
    intent: Show lost PageRank for an analysis
    question: How much PageRank has an analysis lost?
  - id: getSitemapsReport
    intent: Get sitemap findings for an analysis
    question: What sitemaps were found for an analysis?
  phrasing_ops: 32
  slug: botify-analysis-api
- baseURL: https://api.botify.com/v1
  baseurl_source: declared
  description: The Collections API from Botify — 2 operation(s) for collections.
  name: Botify Collections API
  phrasing_intents:
  - id: getProjectCollections
    intent: List a project's collections
    question: What collections exist in my Botify project?
  - id: getCollectionDetail
    intent: Get a collection's detail
    question: What are the details of one collection?
  phrasing_ops: 2
  slug: botify-collections-api
- baseURL: https://api.botify.com/v1
  baseurl_source: declared
  description: The Job API from Botify — 2 operation(s) for job.
  name: Botify Job API
  phrasing_intents:
  - id: getJobs
    intent: List crawl jobs
    question: Which crawl jobs have I run?
  - id: createJob
    intent: Start a crawl job
    question: How do I start a crawl of a website?
  - id: getJob
    intent: Get a crawl job
    question: What is the status of one crawl job?
  phrasing_ops: 3
  slug: botify-job-api
- baseURL: https://api.botify.com/v1
  baseurl_source: declared
  description: The KeywordsGroups API from Botify — 1 operation(s) for keywordsgroups.
  name: Botify Keywords Groups API
  phrasing_intents:
  - id: cloneValuesList
    intent: Copy a project's keyword groups to another project
    question: How do I copy keyword groups from one project to another?
  phrasing_ops: 1
  slug: botify-keywordsgroups-api
- baseURL: https://api.botify.com/v1
  baseurl_source: declared
  description: The Project API from Botify — 9 operation(s) for project.
  name: Botify Project API
  phrasing_intents:
  - id: getProjectAnalyses
    intent: List a project's analyses
    question: What analyses have been run on my project?
  - id: testUrlRewritingRules
    intent: Test URL rewriting rules
    question: Can I preview how my URL rewriting rules would change a URL?
  - id: getSavedFilters
    intent: List a project's saved filters
    question: Which saved filters exist in my project?
  - id: getSavedFilter
    intent: Get one saved filter
    question: What does a specific saved filter in my project contain?
  - id: getProjectUrlsAggs
    intent: Aggregate URLs across a project's analyses
    question: Can I get aggregated URL metrics across all analyses in a project?
  - id: getProjectAnalysesLight
    intent: List a project's analyses (light)
    question: Can I get a lightweight list of a project's analyses?
  - id: projectQuery
    intent: Query a project's collections
    question: Can I query a project's collections for a date range?
  - id: getSavedExplorers
    intent: List a project's saved explorers
    question: Which saved explorers are in my project?
  phrasing_ops: 9
  slug: botify-project-api
- baseURL: https://api.botify.com/v1
  baseurl_source: declared
  description: The ProjectQuery API from Botify — 1 operation(s) for projectquery.
  name: Botify Project Query API
  phrasing_intents:
  - id: getAccountSavedFilters
    intent: List account-level saved filters
    question: Which saved filters have I saved at the account level?
  phrasing_ops: 1
  slug: botify-projectquery-api
- baseURL: https://api.botify.com/v1
  baseurl_source: declared
  description: The User API from Botify — 1 operation(s) for user.
  name: Botify User API
  phrasing_intents:
  - id: getUserProjects
    intent: List a user's active projects
    question: Which active projects does a user have?
  phrasing_ops: 1
  slug: botify-user-api
- baseURL: https://mcp.botify.com/
  baseurl_source: declared
  description: The Data Source API from Botify — 1 operation(s) for data source.
  name: Botify Data Source API
  phrasing_intents:
  - id: getDatasourcesSummaryByProjects
    intent: Summarize data sources across projects
    question: Which data sources does a user have across their projects?
  phrasing_ops: 1
  slug: botify-data-source-api
artifact_total: 28
collections:
- collection_type: open
  name: Botify Analysis API
  slug: open-botify-analysis-api
- collection_type: open
  name: Botify Collections API
  slug: open-botify-collections-api
- collection_type: open
  name: Botify Datasource API
  slug: open-botify-datasource-api
- collection_type: open
  name: Botify Job API
  slug: open-botify-job-api
- collection_type: open
  name: Botify Keywords Groups API
  slug: open-botify-keywordsgroups-api
- collection_type: open
  name: Botify Project API
  slug: open-botify-project-api
- collection_type: open
  name: Botify Project Query API
  slug: open-botify-projectquery-api
- collection_type: open
  name: Botify User API
  slug: open-botify-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/botify/plans/botify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/botify-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/botify/capabilities/botify-capability-edges.yml
  title: Botify Business Capability Map
  type: CapabilityMap
  url: capabilities/botify-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/botify/overlays/botify-api-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/botify-api-swagger-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.botify.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.botify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.botify.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.botify.com/reference/getalluserprojects-1
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.botify.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.botify.com/
- group: company
  title: ''
  type: Blog
  url: https://www.botify.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/botify-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.botify.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.botify.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.botify.com/privacy-and-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.botify.com/privacy-and-terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.botify.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.botify.com/changelog
- group: build
  href: https://artifacts.apis.io/botify/packages/botify-packages.yml
  title: ''
  type: Packages
  url: packages/botify-packages.yml
- group: build
  href: https://artifacts.apis.io/botify/packages/botify-packages.yml
  title: ''
  type: SDKs
  url: packages/botify-packages.yml
- group: agent
  href: https://artifacts.apis.io/botify/llms/botify-llms.txt
  title: ''
  type: LLMSTxt
  url: llms/botify-llms.txt
- group: agent
  href: https://artifacts.apis.io/botify/well-known/botify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/botify-well-known.yml
- group: design
  href: https://artifacts.apis.io/botify/lifecycle/botify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/botify-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/botify/conformance/botify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/botify-conformance.yml
- group: auth
  href: https://artifacts.apis.io/botify/conformance/botify-conformance.yml
  title: ''
  type: Compliance
  url: conformance/botify-conformance.yml
- group: auth
  href: https://artifacts.apis.io/botify/security/botify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botify-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/botify/changelog/botify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/botify-changelog.yml
- group: agent
  href: https://artifacts.apis.io/botify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/botify/skills/botify-query-seo-data.md
  title: ''
  type: AgentSkill
  url: skills/botify-query-seo-data.md
- group: agent
  href: https://artifacts.apis.io/botify/skills/botify-export-seo-data.md
  title: ''
  type: AgentSkill
  url: skills/botify-export-seo-data.md
- group: agent
  href: https://artifacts.apis.io/botify/skills/botify-run-and-monitor-a-crawl.md
  title: ''
  type: AgentSkill
  url: skills/botify-run-and-monitor-a-crawl.md
- group: agent
  href: https://artifacts.apis.io/botify/skills/botify-audit-sitemaps-and-orphans.md
  title: ''
  type: AgentSkill
  url: skills/botify-audit-sitemaps-and-orphans.md
- group: commercial
  href: https://artifacts.apis.io/botify/terms/botify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/botify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/botify/privacy/botify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/botify-privacy-policy.yml
created: '2026-08-08'
description: Botify is an enterprise organic-search and AI-search visibility platform that crawls a brand's website, ingests its server logs, and joins that with Google Search Console, analytics and third-party data to produce thousands of SEO metrics across its SiteCrawler, LogAnalyzer, RealKeywords, ActionBoard, AlertPanel, SpeedWorkers, PageWorkers and EngagementAnalytics products. All of that data is reachable programmatically through the Botify REST API at api.botify.com/v1, which is documented with Swagger/OpenAPI and driven by BQL (Botify Query Language), a JSON DSL used both for interactive queries (up to 2,000 rows per call) and for large export jobs delivered to direct download, AWS S3, AWS Redshift, Google Cloud Storage or Google BigQuery. Botify also operates a hosted, OAuth-protected MCP server ("Botify Agents MCP") at mcp.botify.com so agents can work with Botify data alongside the company's own AI agents.
finops:
- has_sources: true
  method: derived
  name: Botify Finops
  primary_unit: ''
  service_category: ''
  slug: botify-finops
  template: true
image: https://cdn.prod.website-files.com/6639e9e213b495098391c3d1/67bcce304f73f509e3630134_Ai%20Search%20Visibility-Featured%20Image%20(1).jpg
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server operated by Botify, announced alongside its AI agents so teams can pull Botify SEO/AI-search data into external agent tooling and bring their own agents into the B
  name: Botify Agents MCP
  slug: botify-agents-mcp
modified: '2026-08-08'
name: Botify
nav: Providers
network: true
overview: 'Botify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analysis API, Collections API, Job API, and 6 more. Tagged areas include SEO, Organic search, Web Crawling, Log Analysis, and Search Console.


  The Botify catalog on APIs.io includes 1 Spectral governance ruleset.


  Botify''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Botify Plans Pricing
  plan_count: 0
  slug: botify-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Botify API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: botify-rules
scopes:
- name: Botify Scopes
  scope_count: 1
  slug: botify-scopes
  summary_line: 1 scope · authorization_code
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.69
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 12.5
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/botify/botify-2026-08-17T080653.png
security:
- kind: authentication
  name: Botify Authentication
  slug: botify-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Botify Domain Security
  slug: botify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: botify-audit-sitemaps-and-orphans
  slug: botify-audit-sitemaps-and-orphans
  url: https://artifacts.apis.io/botify/skills/botify-audit-sitemaps-and-orphans.md
- name: botify-export-seo-data
  slug: botify-export-seo-data
  url: https://artifacts.apis.io/botify/skills/botify-export-seo-data.md
- name: botify-query-seo-data
  slug: botify-query-seo-data
  url: https://artifacts.apis.io/botify/skills/botify-query-seo-data.md
- name: botify-run-and-monitor-a-crawl
  slug: botify-run-and-monitor-a-crawl
  url: https://artifacts.apis.io/botify/skills/botify-run-and-monitor-a-crawl.md
slug: botify
tags:
- SEO
- Organic search
- Web Crawling
- Log Analysis
- Search Console
- Marketing Analytics
- AI Search
- Data Export
- MCP
- Agent-Native
website: https://www.botify.com/
---
