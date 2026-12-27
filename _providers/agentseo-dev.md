---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: AgentSEO Agentic Access
  operation_count: 58
  slug: agentseo-dev-agentic-access
  summary_line: 58 operations · 51 acting
api_count: 2
apis:
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Ai Overview API from agentseo-dev — 1 operation(s) for ai overview.
  name: agentseo-dev Ai Overview API
  phrasing_intents:
  - id: postAiOverviewExtract
    intent: Extract an AI overview for a keyword
    question: Can AI pull a keyword overview with its own citations?
  phrasing_ops: 1
  slug: agentseo-dev-ai-overview-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Ai Visibility API from agentseo-dev — 1 operation(s) for ai visibility.
  name: agentseo-dev Ai Visibility API
  phrasing_intents:
  - id: postAiVisibilityPromptSet
    intent: Build an AI visibility prompt set
    question: How do I build a prompt set for AI visibility across platforms and competitors?
  phrasing_ops: 1
  slug: agentseo-dev-ai-visibility-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Analyze API from agentseo-dev — 1 operation(s) for analyze.
  name: agentseo-dev Analyze API
  phrasing_intents:
  - id: postAnalyzeSerp
    intent: Analyze a keyword's SERP
    question: How do I analyze the Google SERP for a keyword?
  phrasing_ops: 1
  slug: agentseo-dev-analyze-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Audit API from agentseo-dev — 2 operation(s) for audit.
  name: agentseo-dev Audit API
  phrasing_intents:
  - id: postAuditLocal
    intent: Audit a local business listing
    question: How do I audit a single Google Maps listing for a business name and location?
  - id: postAuditLocalBatch
    intent: Audit many local listings at once
    question: How do I audit a whole list of local business listings in one request?
  phrasing_ops: 2
  slug: agentseo-dev-audit-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Backlinks API from agentseo-dev — 9 operation(s) for backlinks.
  name: agentseo-dev Backlinks API
  phrasing_intents:
  - id: postBacklinksSummary
    intent: Summarize backlink authority and spam risk for a URL
    question: How strong is my backlink profile and how many referring domains do I have?
  - id: postBacklinksList
    intent: List actionable backlinks for repair or outreach
    question: Which of my backlinks point to a 404 page and need fixing?
  - id: postBacklinksAnchors
    intent: Analyze anchor text patterns for a URL
    question: Which anchor text patterns on my site look risky or generic?
  - id: postBacklinksReferringDomains
    intent: Analyze referring domains of a target
    question: Which referring domains point to a page, and how many backlinks does each have?
  - id: postBacklinksDomainPages
    intent: Analyze backlink-bearing pages on a domain
    question: Which pages on my domain have the most backlinks and are worth refreshing?
  - id: postBacklinksCompetitors
    intent: Find backlink-profile competitors
    question: Who are my top backlink-profile competitors with the most overlapping referring domains?
  - id: postBacklinksNewLostTimeseries
    intent: Track new and lost backlinks over time
    question: How has my backlink profile grown or shrunk over the last quarter?
  - id: postBacklinksPageIntersection
    intent: Find source pages linking to competitors but not me
    question: Which pages link to my competitors but not to my site?
  phrasing_ops: 9
  slug: agentseo-dev-backlinks-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Content API from agentseo-dev — 14 operation(s) for content.
  name: agentseo-dev Content API
  phrasing_intents:
  - id: postContentGap
    intent: Find content gaps for a keyword
    question: What content is missing on my site for a given keyword?
  - id: postContentRefreshBrief
    intent: Create a refresh plan for an existing page
    question: How do I get a fresh content plan for a page that already ranks?
  - id: postContentSerpOutline
    intent: Outline a page from live SERP intent
    question: What should a page on a keyword cover, based on the live SERP?
  - id: postContentBrief
    intent: Create a production content brief
    question: How do I turn a keyword into a production-ready brief for writers?
  - id: postContentDraftQa
    intent: QA a draft against live SERP expectations
    question: Does my draft match what the live SERP expects for a keyword?
  - id: postContentSchemaPlan
    intent: Plan JSON-LD schema for a page
    question: Can I plan structured data for a page without calling a paid provider?
  - id: postContentInternalLinks
    intent: Find internal link opportunities
    question: Which pages on my site should I link to from a source page?
  - id: postContentTitleMeta
    intent: Generate SEO titles and meta descriptions
    question: What SEO title and meta description should a page have for a keyword?
  phrasing_ops: 14
  slug: agentseo-dev-content-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Content Decay API from agentseo-dev — 1 operation(s) for content decay.
  name: agentseo-dev Content Decay API
  phrasing_intents:
  - id: postContentDecayDetect
    intent: Detect content decay for a page
    question: How do I check whether a page's content has decayed over time?
  phrasing_ops: 1
  slug: agentseo-dev-content-decay-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Domain API from agentseo-dev — 5 operation(s) for domain.
  name: agentseo-dev Domain API
  phrasing_intents:
  - id: postDomainRankedKeywords
    intent: Find keywords a domain ranks for
    question: Which keywords is my domain currently ranking for?
  - id: postDomainRelevantPages
    intent: Find traffic-carrying pages on a domain
    question: Which pages on my site carry the most traffic?
  - id: postDomainCompetitors
    intent: Discover a domain's search competitors
    question: Who are my main competitors in a given market?
  - id: postDomainIntersection
    intent: Compare two domains keyword by keyword
    question: Which keywords do two domains share?
  - id: postDomainTrafficEstimate
    intent: Estimate search traffic across domains
    question: How much search traffic do several domains get?
  phrasing_ops: 5
  slug: agentseo-dev-domain-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Extract API from agentseo-dev — 1 operation(s) for extract.
  name: agentseo-dev Extract API
  phrasing_intents:
  - id: postExtract
    intent: Extract structured SEO content from a URL
    question: How do I pull the main content and metadata out of a web page for SEO analysis?
  phrasing_ops: 1
  slug: agentseo-dev-extract-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Jobs API from agentseo-dev — 2 operation(s) for jobs.
  name: agentseo-dev Jobs API
  phrasing_intents:
  - id: getJobsById
    intent: Check a job's status
    question: Has my SEO job finished yet?
  - id: getJobsByIdEvents
    intent: Stream a job's status updates
    question: Can I stream the progress of a job as it runs?
  phrasing_ops: 2
  slug: agentseo-dev-jobs-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Keyword Cluster API from agentseo-dev — 1 operation(s) for keyword cluster.
  name: agentseo-dev Keyword Cluster API
  phrasing_intents:
  - id: postKeywordClusterBuild
    intent: Build keyword clusters from a list of keywords
    question: How do I group a list of keywords into keyword clusters?
  phrasing_ops: 1
  slug: agentseo-dev-keyword-cluster-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Keyword Ideas API from agentseo-dev — 1 operation(s) for keyword ideas.
  name: agentseo-dev Keyword Ideas API
  phrasing_intents:
  - id: postKeywordIdeasSuggest
    intent: Expand a seed keyword into long-tail ideas
    question: How do I get long-tail keyword ideas from one seed keyword?
  phrasing_ops: 1
  slug: agentseo-dev-keyword-ideas-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Keyword Metrics API from agentseo-dev — 1 operation(s) for keyword metrics.
  name: agentseo-dev Keyword Metrics API
  phrasing_intents:
  - id: postKeywordMetricsOverview
    intent: Score keywords with search metrics and page priority
    question: How do I score a list of keywords for search volume and page priority?
  phrasing_ops: 1
  slug: agentseo-dev-keyword-metrics-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Llm Mentions API from agentseo-dev — 1 operation(s) for llm mentions.
  name: agentseo-dev Llm Mentions API
  phrasing_intents:
  - id: postLlmMentionsTrack
    intent: Track LLM mentions of a brand
    question: How do I get LLMs to mention my brand in their outputs?
  phrasing_ops: 1
  slug: agentseo-dev-llm-mentions-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Local Visibility API from agentseo-dev — 1 operation(s) for local visibility.
  name: agentseo-dev Local Visibility API
  phrasing_intents:
  - id: postLocalVisibilityTrack
    intent: Track local visibility for keywords
    question: How do I track a business's local search visibility for keywords?
  phrasing_ops: 1
  slug: agentseo-dev-local-visibility-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Opportunities API from agentseo-dev — 2 operation(s) for opportunities.
  name: agentseo-dev Opportunities API
  phrasing_intents:
  - id: postOpportunitiesFind
    intent: Find keyword and page SEO opportunities
    question: What SEO opportunities exist for a domain or URL?
  - id: postOpportunitiesBrief
    intent: Generate an implementation brief for an opportunity
    question: How do I turn a keyword opportunity into an implementation brief?
  phrasing_ops: 2
  slug: agentseo-dev-opportunities-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Page API from agentseo-dev — 1 operation(s) for page.
  name: agentseo-dev Page API
  phrasing_intents:
  - id: postPageCroQa
    intent: Audit a landing page for CRO and CTA quality
    question: How do I audit a landing page's value proposition and CTA strength?
  phrasing_ops: 1
  slug: agentseo-dev-page-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Pages API from agentseo-dev — 1 operation(s) for pages.
  name: agentseo-dev Pages API
  phrasing_intents:
  - id: postPagesIntersection
    intent: Compare ranking pages for keyword overlap
    question: Which keywords do my pages and a competitor's pages share?
  phrasing_ops: 1
  slug: agentseo-dev-pages-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Rank API from agentseo-dev — 1 operation(s) for rank.
  name: agentseo-dev Rank API
  phrasing_intents:
  - id: postRankTrack
    intent: Queue a keyword for rank tracking
    question: How do I start tracking a keyword's position for my site?
  - id: getRankTrack
    intent: Get ranking history for a keyword
    question: On what positions has a keyword ranked over time?
  phrasing_ops: 2
  slug: agentseo-dev-rank-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Search API from agentseo-dev — 1 operation(s) for search.
  name: agentseo-dev Search API
  phrasing_intents:
  - id: postSearch
    intent: Run a structured web search
    question: How do I search the web with precise geo-targeting for a competitor?
  phrasing_ops: 1
  slug: agentseo-dev-search-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Serp API from agentseo-dev — 1 operation(s) for serp.
  name: agentseo-dev Serp API
  phrasing_intents:
  - id: postSerpVolatility
    intent: Compare SERP snapshots for volatility
    question: How do I detect rank movement between two SERP snapshots?
  phrasing_ops: 1
  slug: agentseo-dev-serp-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Site API from agentseo-dev — 1 operation(s) for site.
  name: agentseo-dev Site API
  phrasing_intents:
  - id: postSiteSitemapAudit
    intent: Audit a sitemap for orphans and indexability issues
    question: How do I find orphaned pages in a sitemap?
  phrasing_ops: 1
  slug: agentseo-dev-site-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Social API from agentseo-dev — 1 operation(s) for social.
  name: agentseo-dev Social API
  phrasing_intents:
  - id: postSocialListen
    intent: Listen for social discussion about a topic
    question: How do I start a social listening job for a brand or topic?
  phrasing_ops: 1
  slug: agentseo-dev-social-api
- baseURL: https://www.agentseo.dev/api/v1
  baseurl_source: declared
  description: The Webhooks API from agentseo-dev — 4 operation(s) for webhooks.
  name: agentseo-dev Webhooks API
  phrasing_intents:
  - id: getWebhooksEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are registered?
  - id: postWebhooksEndpoints
    intent: Create a webhook endpoint
    question: How do I get webhook notifications sent to my server?
  - id: patchWebhooksEndpointsById
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: deleteWebhooksEndpointsById
    intent: Delete a webhook endpoint
    question: How do I stop webhook notifications to a URL?
  - id: getWebhooksDeliveries
    intent: List webhook deliveries
    question: Which webhook deliveries failed?
  - id: postWebhooksDeliveriesByIdRetry
    intent: Retry a webhook delivery
    question: A webhook delivery failed; can I resend it?
  phrasing_ops: 6
  slug: agentseo-dev-webhooks-api
artifact_total: 92
asyncapis:
- description: ''
  name: Agentseo Dev Webhooks
  slug: agentseo-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/agentseo-dev/capabilities/agentseo-dev-capability-edges.yml
  title: AgentSEO Business Capability Map
  type: CapabilityMap
  url: capabilities/agentseo-dev-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/agentseo-dev/overlays/agentseo-dev-ai-overview-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentseo-dev-ai-overview-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/agentseo-dev/integrations/agentseo-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agentseo-dev-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/agentseo-dev/asyncapi/agentseo-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentseo-dev-webhooks.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.agentseo.dev/docs/api-reference
- group: agent
  href: https://artifacts.apis.io/agentseo-dev/agentic-access/agentseo-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentseo-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentseo-dev/rate-limits/agentseo-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentseo-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentseo-dev/plans/agentseo-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentseo-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentseo-dev/rules/agentseo-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agentseo-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agentseo-dev/json-ld/agentseo-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentseo-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentseo-dev/vocabulary/agentseo-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentseo-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentseo-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentseo-dev/data-model/agentseo-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentseo-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/agentseo-dev/changelog/agentseo-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentseo-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/agentseo-dev/authentication/agentseo-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentseo-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentseo-dev/lifecycle/agentseo-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentseo-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentseo-dev/errors/agentseo-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentseo-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentseo-dev/conformance/agentseo-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentseo-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentseo-dev/llms/agentseo-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentseo-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/agentseo-dev/a2a/agentseo-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentseo-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentseo-dev/mcp/agentseo-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentseo-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentseo-dev/well-known/agentseo-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentseo-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentseo-dev/hosts/agentseo-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentseo-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentseo-dev/vendors/agentseo-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentseo-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentseo-dev/packages/agentseo-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/agentseo-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/agentseo-dev/packages/agentseo-dev-packages.yml
  title: ''
  type: Packages
  url: packages/agentseo-dev-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.agentseo.dev/status
- group: start
  title: ''
  type: SignUp
  url: https://www.agentseo.dev/sign-up
- group: start
  title: ''
  type: Sandbox
  url: https://www.agentseo.dev/dashboard/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.agentseo.dev/blog/paths/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.agentseo.dev/docs/changelog
- group: auth
  href: https://artifacts.apis.io/agentseo-dev/security/agentseo-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentseo-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentseo.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.agentseo.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://www.agentseo.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://www.agentseo.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgentSEO-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agentseo.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agentseo.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentseo.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/agentseo-dev/terms/agentseo-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentseo-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentseo-dev/privacy/agentseo-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentseo-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentseo-dev/eligibility/agentseo-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentseo-dev-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentseo-dev/agentseo-claude-seo
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentseo.dev/.well-known/agent-skills/index.json
created: '2026-10-30'
description: AgentSEO provides a token‑optimized SEO API designed for AI agents, developers, and automation workflows. Through its REST endpoints and MCP server, it delivers compact SERP evidence for rank tracking, keyword research, content gap analysis, local search visibility, and AI‑driven search visibility workflows. The platform offers self‑service signup with API‑key authentication, a free introductory credit allotment, and scalable paid plans for ongoing usage. It aims to empower intelligent agents to integrate SEO data directly into applications and services.
image: https://www.agentseo.dev/og-image.png
json_schemas:
- name: AiOverviewParams
  property_count: 5
  slug: agentseo-dev-ai-overview-params
- name: AiOverviewResponse
  property_count: 10
  slug: agentseo-dev-ai-overview-response
- name: AiVisibilityPromptSetParams
  property_count: 14
  slug: agentseo-dev-ai-visibility-prompt-set-params
- name: AnalyzeSerpParams
  property_count: 5
  slug: agentseo-dev-analyze-serp-params
- name: AnalyzeSerpResponse
  property_count: 6
  slug: agentseo-dev-analyze-serp-response
- name: BacklinksOpportunityFinderParams
  property_count: 10
  slug: agentseo-dev-backlinks-opportunity-finder-params
- name: BacklinksPageIntersectionParams
  property_count: 17
  slug: agentseo-dev-backlinks-page-intersection-params
- name: ContentActionPlanParams
  property_count: 7
  slug: agentseo-dev-content-action-plan-params
- name: ContentDecayParams
  property_count: 4
  slug: agentseo-dev-content-decay-params
- name: ContentDecayResponse
  property_count: 12
  slug: agentseo-dev-content-decay-response
- name: DomainCompetitorsParams
  property_count: 8
  slug: agentseo-dev-domain-competitors-params
- name: DomainIntersectionParams
  property_count: 9
  slug: agentseo-dev-domain-intersection-params
- name: DomainRankedKeywordsParams
  property_count: 9
  slug: agentseo-dev-domain-ranked-keywords-params
- name: DomainRelevantPagesParams
  property_count: 8
  slug: agentseo-dev-domain-relevant-pages-params
- name: DomainTrafficEstimateParams
  property_count: 8
  slug: agentseo-dev-domain-traffic-estimate-params
- name: ExtractParams
  property_count: 3
  slug: agentseo-dev-extract-params
- name: ExtractResponse
  property_count: 7
  slug: agentseo-dev-extract-response
- name: JobStatusEnvelope
  property_count: 15
  slug: agentseo-dev-job-status-envelope
- name: KeywordClusterParams
  property_count: 1
  slug: agentseo-dev-keyword-cluster-params
- name: KeywordClusterResponse
  property_count: 5
  slug: agentseo-dev-keyword-cluster-response
- name: KeywordIdeasParams
  property_count: 9
  slug: agentseo-dev-keyword-ideas-params
- name: KeywordIdeasResponse
  property_count: 5
  slug: agentseo-dev-keyword-ideas-response
- name: KeywordMetricsParams
  property_count: 6
  slug: agentseo-dev-keyword-metrics-params
- name: KeywordMetricsResponse
  property_count: 4
  slug: agentseo-dev-keyword-metrics-response
- name: LlmMentionsParams
  property_count: 4
  slug: agentseo-dev-llm-mentions-params
- name: LlmMentionsResponse
  property_count: 8
  slug: agentseo-dev-llm-mentions-response
- name: LocalAuditParams
  property_count: 3
  slug: agentseo-dev-local-audit-params
- name: LocalAuditResponse
  property_count: 9
  slug: agentseo-dev-local-audit-response
- name: LocalVisibilityParams
  property_count: 5
  slug: agentseo-dev-local-visibility-params
- name: LocalVisibilityResponse
  property_count: 7
  slug: agentseo-dev-local-visibility-response
- name: OpportunitiesFindParams
  property_count: 8
  slug: agentseo-dev-opportunities-find-params
- name: OpportunitiesFindResponse
  property_count: 5
  slug: agentseo-dev-opportunities-find-response
- name: OpportunityBriefParams
  property_count: 9
  slug: agentseo-dev-opportunity-brief-params
- name: OpportunityBriefResponse
  property_count: 9
  slug: agentseo-dev-opportunity-brief-response
- name: PageCroQaParams
  property_count: 9
  slug: agentseo-dev-page-cro-qa-params
- name: PageCroQaResponse
  property_count: 4
  slug: agentseo-dev-page-cro-qa-response
- name: PageIntersectionParams
  property_count: 16
  slug: agentseo-dev-page-intersection-params
- name: ProgrammaticTemplateParams
  property_count: 16
  slug: agentseo-dev-programmatic-template-params
- name: QueuedJobResponse
  property_count: 6
  slug: agentseo-dev-queued-job-response
- name: RankHistoryResponse
  property_count: 5
  slug: agentseo-dev-rank-history-response
- name: RankTrackParams
  property_count: 4
  slug: agentseo-dev-rank-track-params
- name: RankTrackResponse
  property_count: 5
  slug: agentseo-dev-rank-track-response
- name: SearchParams
  property_count: 7
  slug: agentseo-dev-search-params
- name: SearchResponse
  property_count: 6
  slug: agentseo-dev-search-response
- name: SerpVolatilityParams
  property_count: 7
  slug: agentseo-dev-serp-volatility-params
- name: SerpVolatilityResponse
  property_count: 5
  slug: agentseo-dev-serp-volatility-response
- name: SiteSitemapAuditParams
  property_count: 7
  slug: agentseo-dev-site-sitemap-audit-params
- name: SiteSitemapAuditResponse
  property_count: 4
  slug: agentseo-dev-site-sitemap-audit-response
- name: SocialListenParams
  property_count: 3
  slug: agentseo-dev-social-listen-params
- name: SocialListenResponse
  property_count: 4
  slug: agentseo-dev-social-listen-response
- name: SyncPendingResponse
  property_count: 5
  slug: agentseo-dev-sync-pending-response
- name: WebhookDelivery
  property_count: 18
  slug: agentseo-dev-webhook-delivery
- name: WebhookEndpointCreateRequest
  property_count: 3
  slug: agentseo-dev-webhook-endpoint-create-request
- name: WebhookEndpointCreateResponse
  property_count: 11
  slug: agentseo-dev-webhook-endpoint-create-response
- name: WebhookEndpoint
  property_count: 10
  slug: agentseo-dev-webhook-endpoint
- name: WebhookEndpointUpdateRequest
  property_count: 4
  slug: agentseo-dev-webhook-endpoint-update-request
jsonld:
- class_count: 117
  name: Agentseo Dev Context
  property_count: 324
  slug: agentseo-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.agentseo.dev requiring an API key.
  name: AgentSEO MCP Server
  slug: agentseo-dev-mcp-yml
modified: '2026-10-30'
name: AgentSEO
nav: Providers
network: true
overview: 'AgentSEO publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including agentseo-dev Ai Overview API, agentseo-dev Ai Visibility API, agentseo-dev Analyze API, and 21 more. Tagged areas include SEO, Artificial Intelligence, Search, Developer Tools, and Automation.


  The AgentSEO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AgentSEO''s developer surface includes API reference, changelog, authentication, signup flow, sandbox, documentation, support, and 38 more developer resources.'
plans:
- name: AgentSEO Plans Pricing
  plan_count: 2
  slug: agentseo-dev-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 8
  name: AgentSEO Rate Limits
  slug: agentseo-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: AgentSEO API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 11
  slug: agentseo-dev-rules
score:
  band: strong
  composite: 63.2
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
    base: 63.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.25
  coverage:
    artifact_dirs: 44
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 67.9
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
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
screenshot: https://apis.io/screenshots/agentseo-dev/agentseo-dev-2026-11-03T120411.png
security:
- kind: authentication
  name: AgentSEO Authentication
  slug: agentseo-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AgentSEO Domain Security
  slug: agentseo-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: agentseo-dev-domain-analysis
  slug: agentseo-dev-domain-analysis
  url: https://artifacts.apis.io/agentseo-dev/skills/agentseo-dev-domain-analysis.md
- name: agentseo-dev-manage-webhook-endpoint
  slug: agentseo-dev-manage-webhook-endpoint
  url: https://artifacts.apis.io/agentseo-dev/skills/agentseo-dev-manage-webhook-endpoint.md
- name: agentseo-dev-opportunity-workflow
  slug: agentseo-dev-opportunity-workflow
  url: https://artifacts.apis.io/agentseo-dev/skills/agentseo-dev-opportunity-workflow.md
slug: agentseo-dev
tags:
- SEO
- Artificial Intelligence
- Search
- Developer Tools
- Automation
website: https://agentseo.dev/
---
