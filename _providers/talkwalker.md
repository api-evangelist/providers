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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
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
  score: 27.2
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Image API API from Talkwalker — 1 operation(s) for image api.
  name: Talkwalker Image API
  phrasing_intents:
  - id: getApiV2DetectImagesByModel
    intent: Detect logos, objects or scenes in an image from a URL
    question: How do I detect logos in an image when I only have its URL?
  - id: postApiV2DetectImagesByModel
    intent: Detect logos, objects or scenes in an uploaded image
    question: How do I detect objects or scenes in an image I upload?
  phrasing_ops: 2
  slug: talkwalker-image-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Modify documents API API from Talkwalker — 4 operation(s) for modify documents api.
  name: Talkwalker Modify documents API
  phrasing_intents:
  - id: postApiV2DocsPByProjectId
    intent: Modify many documents in a project
    question: How do I update a batch of documents across a whole project?
  - id: postApiV2DocsPByProjectIdByAction
    intent: Create, update, upsert, delete or undelete a document
    question: How do I create a single document in a project?
  - id: postApiV2DocsPByProjectIdDByDatasetIdByAction
    intent: Create, update, upsert, delete or undelete a review
    question: How do I create a review in a dataset?
  - id: postApiV2DocsPByProjectIdDByDatasetId
    intent: Modify many reviews in a dataset
    question: How do I update a batch of reviews in a dataset?
  phrasing_ops: 4
  slug: talkwalker-modify-documents-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Resources API API from Talkwalker — 8 operation(s) for resources api.
  name: Talkwalker Resources API
  phrasing_intents:
  - id: getApiV2TalkwalkerPByProjectIdResources
    intent: List data retrieval settings in a project
    question: What data sources and filters are set up in my Talkwalker project?
  - id: getApiV2TalkwalkerPByProjectIdTags
    intent: List custom tags in a project
    question: Which custom tags are defined in my project?
  - id: getApiV2TalkwalkerPByProjectIdViews
    intent: List dashboards, reports and alerts in a project
    question: What dashboards, reports and alerts are in my project?
  - id: getApiV2TalkwalkerPByProjectIdCustomMetricsList
    intent: List custom metrics in a project
    question: Which custom metrics exist in my project?
  - id: postApiV2TalkwalkerPByProjectIdCustomMetricsAdd
    intent: Add a custom metric to a project
    question: How do I add a new custom metric to a project?
  - id: postApiV2TalkwalkerPByProjectIdCustomMetricsUpdate
    intent: Update a custom metric in a project
    question: Can I rename or change the type of an existing custom metric?
  - id: deleteApiV2TalkwalkerPByProjectIdCustomMetricsMByMetricName
    intent: Delete a custom metric from a project
    question: How do I delete one custom metric from a project?
  - id: postApiV2TalkwalkerPByProjectIdCustomMetricsDelete
    intent: Delete several custom metrics from a project
    question: Can I delete multiple custom metrics from a project at once?
  phrasing_ops: 8
  slug: talkwalker-resources-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Search API API from Talkwalker — 3 operation(s) for search api.
  name: Talkwalker Search API
  phrasing_intents:
  - id: getApiV1SearchInfo
    intent: List projects linked to my API key
    question: Which Talkwalker projects can my API subscription access?
  - id: getApiV1SearchPByProjectIdResults
    intent: Search documents in a Talkwalker project
    question: How do I pull up to 10,000 posts from one Talkwalker project?
  - id: getApiV1SearchResults
    intent: Search the global index for recent posts
    question: Can I search the global index for posts from the last 30 days?
  phrasing_ops: 3
  slug: talkwalker-search-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Search API > Histogram API API from Talkwalker — 3 operation(s) for search api > histogram api.
  name: Talkwalker Search API > Histogram API
  phrasing_intents:
  - id: getApiV1SearchHistogramByType
    intent: Get a global histogram for a search query
    question: How has the number of results for a search query changed over time across the whole index?
  - id: getApiV1SearchPByProjectIdHistogramByType
    intent: Get a project histogram for a search query
    question: How has a search query performed over time in my Talkwalker project?
  - id: getApiV1SearchPByProjectIdHistogramTopInfluencers
    intent: Get top influencers in a project
    question: Who are the top influencers on a search query in my project?
  phrasing_ops: 3
  slug: talkwalker-search-api-histogram-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Source panels API API from Talkwalker — 3 operation(s) for source panels api.
  name: Talkwalker Source panels API
  phrasing_intents:
  - id: postApiV2TalkwalkerPByProjectIdSourcePanelsAdd
    intent: Add sources, authors or URLs to a panel
    question: How do I add a website or author to a Talkwalker panel?
  - id: getApiV2TalkwalkerPByProjectIdSourcePanelsList
    intent: List panels and their members
    question: Which sources, authors and URLs are in each panel of my project?
  - id: postApiV2TalkwalkerPByProjectIdSourcePanelsGroupsAdd
    intent: Create a group of panels
    question: How do I group several panels together?
  phrasing_ops: 3
  slug: talkwalker-source-panels-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Status API API from Talkwalker — 1 operation(s) for status api.
  name: Talkwalker Status API
  phrasing_intents:
  - id: getApiV1StatusCredits
    intent: Check remaining status credits
    question: How many status credits are left on my account?
  phrasing_ops: 1
  slug: talkwalker-status-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Streaming API API from Talkwalker — 4 operation(s) for streaming api.
  name: Talkwalker Streaming API
  phrasing_intents:
  - id: getApiV3StreamInfo
    intent: List streams and collectors
    question: Which streams and collectors are in my API subscription?
  - id: getApiV3StreamPByProjectIdResults
    intent: Listen to a project's stream
    question: How do I stream results from a Talkwalker project?
  - id: postApiV3StreamPByProjectIdResults
    intent: Listen on a project's stream
    question: Can I stream results for a whole Talkwalker project?
  - id: deleteApiV3StreamSByStreamId
    intent: Delete a stream
    question: How do I delete a saved stream?
  - id: getApiV3StreamSByStreamId
    intent: Get a stream definition
    question: What is the definition of a saved stream?
  - id: putApiV3StreamSByStreamId
    intent: Create or replace a stream
    question: How do I create a new saved stream?
  - id: getApiV3StreamSByStreamIdResults
    intent: Listen to a saved stream
    question: How do I stream the results of a saved stream?
  - id: postApiV3StreamSByStreamIdResults
    intent: Listen on a saved stream
    question: How do I stream results from a saved stream?
  phrasing_ops: 8
  slug: talkwalker-streaming-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Streaming API > Collector API API from Talkwalker — 4 operation(s) for streaming api > collector api.
  name: Talkwalker Streaming API > Collector API
  phrasing_intents:
  - id: deleteApiV3StreamCByCollectorId
    intent: Delete a streaming collector
    question: How do I delete a collector I no longer need?
  - id: getApiV3StreamCByCollectorId
    intent: Get a streaming collector
    question: What is the definition of a streaming collector?
  - id: putApiV3StreamCByCollectorId
    intent: Create or replace a streaming collector
    question: How do I create a new collector for streaming results?
  - id: postApiV3StreamCByCollectorIdPause
    intent: Pause a streaming collector
    question: Can I pause a collector so it stops streaming?
  - id: getApiV3StreamCByCollectorIdResults
    intent: Read a streaming collector's results
    question: How do I read the results a collector has streamed?
  - id: postApiV3StreamCByCollectorIdResume
    intent: Resume a streaming collector
    question: How do I restart a collector that was paused?
  phrasing_ops: 6
  slug: talkwalker-streaming-api-collector-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Streaming API > Task API API from Talkwalker — 5 operation(s) for streaming api > task api.
  name: Talkwalker Streaming API > Task API
  phrasing_intents:
  - id: postApiV3StreamExport
    intent: Export all streaming data
    question: How do I export all streaming data from Talkwalker?
  - id: postApiV3StreamPByProjectIdExport
    intent: Export streaming data for a project
    question: Can I export streaming data for one project?
  - id: postApiV3StreamSByStreamIdExport
    intent: Export data from a stream definition
    question: Can I export data based on a saved stream definition?
  - id: getApiV3TasksExport
    intent: List recent stream export tasks
    question: Which recent stream export tasks have I run?
  - id: deleteApiV3TasksExportByTaskId
    intent: Abort a stream export task
    question: Can I stop a stream export that is still running?
  - id: getApiV3TasksExportByTaskId
    intent: Check a stream export task
    question: Has my stream export finished?
  phrasing_ops: 6
  slug: talkwalker-streaming-api-task-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Summary API API from Talkwalker — 2 operation(s) for summary api.
  name: Talkwalker Summary API
  phrasing_intents:
  - id: getApiV1SearchSummary
    intent: Get an AI summary of the top 1000 results
    question: Can I get an AI summary of the most engaging results matching a keyword?
  - id: getApiV1SearchP<projectId>Summary
    intent: Get an AI summary from a project
    question: Can I get an AI summary of a Talkwalker project's results?
  phrasing_ops: 2
  slug: talkwalker-summary-api-api
- baseURL: https://api.talkwalker.com
  baseurl_source: declared
  description: The Topic API API from Talkwalker — 4 operation(s) for topic api.
  name: Talkwalker Topic API
  phrasing_intents:
  - id: postApiV2TalkwalkerPByProjectIdTopicsDelete
    intent: Delete a batch of topics
    question: How do I remove several topics from a Talkwalker project at once?
  - id: postApiV2TalkwalkerPByProjectIdTopicsImport
    intent: Create or update a batch of topics
    question: How do I bulk create or update topics and custom filters in a project?
  - id: getApiV2TalkwalkerPByProjectIdTopicsList
    intent: List topics and custom filters
    question: What topics and custom filters exist in my project?
  - id: getApiV2TalkwalkerPByProjectIdTopicsListByTopicId
    intent: Get one topic's definition
    question: What does a specific topic or custom filter include?
  phrasing_ops: 4
  slug: talkwalker-topic-api-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/talkwalker/capabilities/talkwalker-capability-edges.yml
  title: Talkwalker Business Capability Map
  type: CapabilityMap
  url: capabilities/talkwalker-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/talkwalker/overlays/talkwalker-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkwalker-search-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/talkwalker/skills/talkwalker-export-project-mentions.md
  title: ''
  type: AgentSkill
  url: skills/talkwalker-export-project-mentions.md
- group: other
  href: https://artifacts.apis.io/talkwalker/overlays/talkwalker-streaming-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkwalker-streaming-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/talkwalker/skills/talkwalker-stream-and-resume.md
  title: ''
  type: AgentSkill
  url: skills/talkwalker-stream-and-resume.md
- group: other
  href: https://artifacts.apis.io/talkwalker/overlays/talkwalker-histogram-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkwalker-histogram-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/talkwalker/skills/talkwalker-reproduce-dashboard-widgets.md
  title: ''
  type: AgentSkill
  url: skills/talkwalker-reproduce-dashboard-widgets.md
- group: other
  href: https://artifacts.apis.io/talkwalker/overlays/talkwalker-resources-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkwalker-resources-overlay.yaml
- group: other
  href: https://artifacts.apis.io/talkwalker/overlays/talkwalker-documents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkwalker-documents-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/talkwalker/skills/talkwalker-import-documents.md
  title: ''
  type: AgentSkill
  url: skills/talkwalker-import-documents.md
- group: other
  href: https://artifacts.apis.io/talkwalker/overlays/talkwalker-image-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkwalker-image-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/talkwalker/authentication/talkwalker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talkwalker-authentication.yml
- group: auth
  href: https://artifacts.apis.io/talkwalker/security/talkwalker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkwalker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.talkwalker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.talkwalker.com/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/talkwalker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/talkwalker
- group: company
  title: ''
  type: Blog
  url: https://www.talkwalker.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.talkwalker.com/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/Talkwalker
- group: commercial
  href: https://artifacts.apis.io/talkwalker/plans/talkwalker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talkwalker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/talkwalker/rate-limits/talkwalker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/talkwalker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/talkwalker/finops/talkwalker-finops.yml
  title: ''
  type: FinOps
  url: finops/talkwalker-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.talkwalker.com/api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.talkwalker.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.talkwalker.com/docs/getting-started/access-token
- group: operate
  title: ''
  type: Support
  url: https://www.talkwalker.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talkwalker.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talkwalker.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.talkwalker.com/
- group: design
  href: https://artifacts.apis.io/talkwalker/conventions/talkwalker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/talkwalker-conventions.yml
- group: design
  href: https://artifacts.apis.io/talkwalker/errors/talkwalker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talkwalker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talkwalker/lifecycle/talkwalker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/talkwalker-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/talkwalker/conformance/talkwalker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talkwalker-conformance.yml
- group: design
  href: https://artifacts.apis.io/talkwalker/data-model/talkwalker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talkwalker-data-model.yml
- group: start
  href: https://artifacts.apis.io/talkwalker/sandbox/talkwalker-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/talkwalker-sandbox.yml
- group: build
  href: https://artifacts.apis.io/talkwalker/packages/talkwalker-packages.yml
  title: ''
  type: Packages
  url: packages/talkwalker-packages.yml
- group: agent
  href: https://artifacts.apis.io/talkwalker/mcp/talkwalker-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/talkwalker-mcp.yml
- group: agent
  href: https://artifacts.apis.io/talkwalker/llms/talkwalker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talkwalker-llms.txt
- group: agent
  href: https://artifacts.apis.io/talkwalker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/talkwalker/terms/talkwalker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/talkwalker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/talkwalker/eligibility/talkwalker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/talkwalker-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/talkwalker/data-license/talkwalker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/talkwalker-data-license.yml
created: '2026-06-13'
description: Talkwalker is a social media analytics and listening platform that provides REST APIs for tracking brand mentions, analyzing sentiment, measuring campaign performance, and monitoring competitors across 150 million websites and 10+ social networks. The API suite covers search, streaming, histograms, document management, image detection, topic management, and custom metrics.
finops:
- has_sources: true
  method: derived
  name: Talkwalker Finops
  primary_unit: ''
  service_category: ''
  slug: talkwalker-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/talkwalker.png
layout: provider
modified: '2026-08-13'
name: Talkwalker
nav: Providers
network: true
overview: 'Talkwalker publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Image API, Modify documents API, Resources API, and 9 more. Tagged areas include Social Media Analytics, Social Listening, Brand Monitoring, Sentiment Analysis, and Media Monitoring.


  The Talkwalker catalog on APIs.io includes 1 Spectral governance ruleset.


  Talkwalker''s developer surface includes authentication, documentation, engineering blog, pricing, API reference, getting-started guide, support, and 36 more developer resources.'
plans:
- name: Talkwalker Plans Pricing
  plan_count: 3
  slug: talkwalker-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 9
  name: Talkwalker Rate Limits
  slug: talkwalker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Talkwalker API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 9
  slug: talkwalker-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.75
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 64.5
    discoverability: 71.4
    operational_transparency: 40.5
  previous_composite: 51.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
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
    score: 22.2
screenshot: https://apis.io/screenshots/talkwalker/talkwalker-2026-06-20T194908.png
security:
- kind: authentication
  name: Talkwalker Authentication
  slug: talkwalker-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Talkwalker Domain Security
  slug: talkwalker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Export brand mentions from a Talkwalker project
  slug: talkwalker-export-project-mentions
  url: https://artifacts.apis.io/talkwalker/skills/talkwalker-export-project-mentions.md
- name: Import your own documents and custom metrics into a Talkwalker project
  slug: talkwalker-import-documents
  url: https://artifacts.apis.io/talkwalker/skills/talkwalker-import-documents.md
- name: Reproduce Talkwalker dashboard widgets with the Histogram API
  slug: talkwalker-reproduce-dashboard-widgets
  url: https://artifacts.apis.io/talkwalker/skills/talkwalker-reproduce-dashboard-widgets.md
- name: Monitor mentions in real time with a resumable Talkwalker collector
  slug: talkwalker-stream-and-resume
  url: https://artifacts.apis.io/talkwalker/skills/talkwalker-stream-and-resume.md
slug: talkwalker
tags:
- Social Media Analytics
- Social Listening
- Brand Monitoring
- Sentiment Analysis
- Media Monitoring
- Campaign Analytics
website: https://www.talkwalker.com/
---
