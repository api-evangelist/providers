---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: CiteLadder Agentic Access
  operation_count: 58
  slug: citeladder-com-agentic-access
  summary_line: 58 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder actions endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing actions data in a CiteLadder AI visibility project.
  name: CiteLadder Actions API
  slug: citeladder-com-actions-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder ai traffic endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing ai traffic data in a CiteLadder AI visibility project.
  name: CiteLadder AI Traffic API
  slug: citeladder-com-ai-traffic-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder audit schedules endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing audit schedules data in a CiteLadder AI visibility project.
  name: CiteLadder Audit Schedules API
  slug: citeladder-com-audit-schedules-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder audits endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing audits data in a CiteLadder AI visibility project.
  name: CiteLadder Audits API
  slug: citeladder-com-audits-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder business map endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing business map data in a CiteLadder AI visibility project.
  name: CiteLadder Business Map API
  slug: citeladder-com-business-map-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder competitor suggestions endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing competitor suggestions data in a CiteLadder AI visibility
  name: CiteLadder Competitor Suggestions API
  slug: citeladder-com-competitor-suggestions-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder competitors endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing competitors data in a CiteLadder AI visibility project.
  name: CiteLadder Competitors API
  slug: citeladder-com-competitors-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder markets endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing markets data in a CiteLadder AI visibility project.
  name: CiteLadder Markets API
  slug: citeladder-com-markets-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder performance endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing performance data in a CiteLadder AI visibility project.
  name: CiteLadder Performance API
  slug: citeladder-com-performance-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder projects endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing projects data in a CiteLadder AI visibility project.
  name: CiteLadder Projects API
  slug: citeladder-com-projects-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder prompt sets endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing prompt sets data in a CiteLadder AI visibility project.
  name: CiteLadder Prompt Sets API
  slug: citeladder-com-prompt-sets-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder prompts endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing prompts data in a CiteLadder AI visibility project.
  name: CiteLadder Prompts API
  slug: citeladder-com-prompts-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder search intelligence endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing search intelligence data in a CiteLadder AI visibility proje
  name: CiteLadder Search Intelligence API
  slug: citeladder-com-search-intelligence-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder site crawls endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing site crawls data in a CiteLadder AI visibility project.
  name: CiteLadder Site Crawls API
  slug: citeladder-com-site-crawls-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder site health endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing site health data in a CiteLadder AI visibility project.
  name: CiteLadder Site Health API
  slug: citeladder-com-site-health-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder topics endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing topics data in a CiteLadder AI visibility project.
  name: CiteLadder Topics API
  slug: citeladder-com-topics-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder visibility endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing visibility data in a CiteLadder AI visibility project.
  name: CiteLadder Visibility API
  slug: citeladder-com-visibility-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder rank tracking endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing rank tracking data in a CiteLadder AI visibility project.
  name: CiteLadder Rank Tracking API
  slug: citeladder-com-rank-tracking-api
- baseURL: https://api.citeladder.com
  baseurl_source: declared
  description: The CiteLadder urls endpoints of the CiteLadder REST API (v1), authenticated with a bearer API key, for reading and managing urls data in a CiteLadder AI visibility project.
  name: CiteLadder URLs API
  slug: citeladder-com-urls-api
- description: 'The official CiteLadder remote MCP server (streamable HTTP), listed in the official MCP registry as com.citeladder/citeladder. It gives AI clients read-only tools over CiteLadder projects, visibility '
  name: CiteLadder MCP Server
  slug: citeladder-com-mcp
artifact_total: 65
common:
- group: operate
  href: https://artifacts.apis.io/citeladder-com/rate-limits/citeladder-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citeladder-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citeladder-com/plans/citeladder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citeladder-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/citeladder-com/security/citeladder-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/citeladder-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/citeladder-com/errors/citeladder-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/citeladder-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/citeladder-com/errors/citeladder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citeladder-com-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/citeladder-com/well-known/citeladder-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citeladder-com-security.txt
- group: build
  href: https://artifacts.apis.io/citeladder-com/integrations/citeladder-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/citeladder-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/citeladder-com/security/citeladder-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citeladder-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/citeladder-com/capabilities/citeladder-com-capability-edges.yml
  title: CiteLadder Business Capability Map
  type: X-CapabilityMap
  url: capabilities/citeladder-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/citeladder-com/agentic-access/citeladder-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citeladder-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/citeladder-com/rules/citeladder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/citeladder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/citeladder-com/json-ld/citeladder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citeladder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/citeladder-com/vocabulary/citeladder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citeladder-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/citeladder-com/data-model/citeladder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citeladder-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/citeladder-com/changelog/citeladder-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/citeladder-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/citeladder-com/conventions/citeladder-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/citeladder-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/citeladder-com/conventions/citeladder-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citeladder-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/citeladder-com/authentication/citeladder-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citeladder-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/citeladder-com/conformance/citeladder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citeladder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citeladder-com/llms/citeladder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citeladder-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/citeladder-com/well-known/citeladder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citeladder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/citeladder-com/hosts/citeladder-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/citeladder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/citeladder-com/vendors/citeladder-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/citeladder-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.citeladder.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.citeladder.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.citeladder.com/quickstart/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.citeladder.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.citeladder.com/api/reference/
- group: auth
  href: https://artifacts.apis.io/citeladder-com/security/citeladder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citeladder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citeladder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://citeladder.com/platform/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://citeladder.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://citeladder.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citeladder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citeladder.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://citeladder.com/contact
- group: commercial
  href: https://artifacts.apis.io/citeladder-com/terms/citeladder-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citeladder-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citeladder-com/privacy/citeladder-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citeladder-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citeladder-com/eligibility/citeladder-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citeladder-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citeladder-com/ai-preferences/citeladder-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citeladder-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/citeladder-com/data-license/citeladder-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citeladder-com-data-license.yml
created: '2026-11-03'
description: CiteLadder provides AI visibility and search intelligence software that tracks how large language models like ChatGPT, Gemini, Claude, and Google AI cite and mention your brand across the web. The platform offers citation tracking, brand mention analytics, and actionable insights to improve AI-driven search visibility and optimize content strategy. Operated by Cube27 IT Private Limited, CiteLadder helps businesses monitor and enhance their presence in AI-generated search results.
image: https://citeladder.com/social/citeladder.png
json_schemas:
- name: ActionDetail
  property_count: 21
  slug: citeladder-com-action-detail
- name: AiTrafficOverview
  property_count: 3
  slug: citeladder-com-ai-traffic-overview
- name: AiTrafficPages
  property_count: 5
  slug: citeladder-com-ai-traffic-pages
- name: AuditEstimate
  property_count: 11
  slug: citeladder-com-audit-estimate
- name: AuditScheduleCadence
  property_count: 0
  slug: citeladder-com-audit-schedule-cadence
- name: AuditSchedule
  property_count: 20
  slug: citeladder-com-audit-schedule
- name: BenchmarkMode
  property_count: 0
  slug: citeladder-com-benchmark-mode
- name: BusinessMap
  property_count: 2
  slug: citeladder-com-business-map
- name: BuyerStage
  property_count: 0
  slug: citeladder-com-buyer-stage
- name: Competitor
  property_count: 6
  slug: citeladder-com-competitor
- name: CrawlCoverageResponse
  property_count: 3
  slug: citeladder-com-crawl-coverage-response
- name: LogicalEngine
  property_count: 0
  slug: citeladder-com-logical-engine
- name: ObservedCompetitor
  property_count: 13
  slug: citeladder-com-observed-competitor
- name: PagesPage
  property_count: 3
  slug: citeladder-com-pages-page
- name: PerceptionResponse
  property_count: 14
  slug: citeladder-com-perception-response
- name: PerformanceMetrics
  property_count: 4
  slug: citeladder-com-performance-metrics
- name: PerformanceWindow
  property_count: 6
  slug: citeladder-com-performance-window
- name: Project
  property_count: 19
  slug: citeladder-com-project
- name: PromptCandidateReviewResponse
  property_count: 4
  slug: citeladder-com-prompt-candidate-review-response
- name: PromptCandidate
  property_count: 14
  slug: citeladder-com-prompt-candidate
- name: PromptCohort
  property_count: 0
  slug: citeladder-com-prompt-cohort
- name: PromptGenerateResponse
  property_count: 9
  slug: citeladder-com-prompt-generate-response
- name: PromptIntentDetail
  property_count: 0
  slug: citeladder-com-prompt-intent-detail
- name: PromptIntent
  property_count: 0
  slug: citeladder-com-prompt-intent
- name: PromptMetricItem
  property_count: 34
  slug: citeladder-com-prompt-metric-item
- name: Prompt
  property_count: 17
  slug: citeladder-com-prompt
- name: PromptSet
  property_count: 8
  slug: citeladder-com-prompt-set
- name: PromptStatus
  property_count: 0
  slug: citeladder-com-prompt-status
- name: SearchDatasetPage
  property_count: 3
  slug: citeladder-com-search-dataset-page
- name: SearchRun
  property_count: 24
  slug: citeladder-com-search-run
- name: SiteHealthDashboard
  property_count: 7
  slug: citeladder-com-site-health-dashboard
- name: SiteIssuesPage
  property_count: 4
  slug: citeladder-com-site-issues-page
- name: Topic
  property_count: 9
  slug: citeladder-com-topic
- name: UrlActions
  property_count: 5
  slug: citeladder-com-url-actions
- name: VisibilityAdsResponse
  property_count: 13
  slug: citeladder-com-visibility-ads-response
- name: VisibilitySources
  property_count: 11
  slug: citeladder-com-visibility-sources
jsonld:
- class_count: 108
  name: Citeladder Com Context
  property_count: 512
  slug: citeladder-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.citeladder.com requiring OAuth; 44 tools listed.
  name: CiteLadder MCP Server
  slug: citeladder-mcp-server
modified: '2026-12-19'
name: CiteLadder
nav: Providers
network: true
overview: 'CiteLadder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Actions API, AI Traffic API, Audit Schedules API, and 17 more. Tagged areas include Artificial Intelligence, Visibility, Search, Citations, and Analytics.


  The CiteLadder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CiteLadder''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 34 more developer resources.'
plans:
- name: CiteLadder Plans Pricing
  plan_count: 3
  slug: citeladder-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: CiteLadder Rate Limits
  slug: citeladder-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: CiteLadder API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: citeladder-com-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.39
  coverage:
    artifact_dirs: 32
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.3
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CiteLadder Authentication
  slug: citeladder-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CiteLadder Domain Security
  slug: citeladder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CiteLadder Vulnerability Disclosure
  slug: citeladder-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: citeladder-com
tags:
- Artificial Intelligence
- Visibility
- Search
- Citations
- Analytics
website: https://citeladder.com/
---
