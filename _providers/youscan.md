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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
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
  score: 34.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.youscan.io/api/external
  baseurl_source: declared
  description: The Data Import API allows you to import mentions from external sources into YouScan topics. This feature enables you to bring historical data or mentions from sources not natively supported by YouSca
  name: YouScan Data Import API
  phrasing_intents:
  - id: createImport
    intent: Import mentions into a topic
    question: How do I bulk import mentions into a topic?
  - id: listImports
    intent: List data imports into a topic
    question: Which data imports have I run into a topic?
  - id: getImportStatus
    intent: Check a data import's status
    question: Has my data import finished?
  - id: abortImport
    intent: Abort a running data import
    question: Can I stop an import that's still running?
  - id: getImportErrors
    intent: List errors from a data import
    question: Which mentions failed to import in a batch?
  phrasing_ops: 5
  slug: youscan-data-import-api
- baseURL: https://api.youscan.io/api/external
  baseurl_source: declared
  description: Manage historical data collection for a topic. Starting a collection can return `400` if a collection is already running, if the date range is invalid, or if the requested depth exceeds your plan's hi
  name: YouScan History API
  phrasing_intents:
  - id: getHistoryDetails
    intent: Check a topic's historical collection progress
    question: Has the historical data collection for my topic finished?
  - id: collectHistory
    intent: Start historical data collection for a topic
    question: How do I pull historical mentions for a topic over a date range?
  - id: stopHistoryCollection
    intent: Stop a running historical collection job
    question: How do I stop a historical collection job that is still running?
  phrasing_ops: 3
  slug: youscan-history-api
- baseURL: https://api.youscan.io/api/external
  baseurl_source: declared
  description: 'Retrieve and update mentions collected in a topic. ### How to effectively retrieve large sets of mentions Common scenarios are: * Load all the mentions from a given topic for a given period * Periodic'
  name: YouScan Mentions API
  phrasing_intents:
  - id: listMentions
    intent: List mentions in a topic
    question: How do I pull every mention that matches a keyword in a topic?
  - id: getMentionsByIds
    intent: Get mentions by ID (GET)
    question: Can I fetch mentions by their IDs using a GET request?
  - id: getMentionsByIdsPost
    intent: Get mentions by ID (POST)
    question: Is there a POST version of the mention-by-ID lookup for long lists of IDs?
  - id: bulkUpdateMentions
    intent: Bulk update mentions
    question: How do I tag or mark many mentions as spam in one request?
  phrasing_ops: 4
  slug: youscan-mentions-api
- baseURL: https://api.youscan.io/api/external
  baseurl_source: declared
  description: Spaces available to the authenticated user and categories configured in them.
  name: YouScan Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List listening spaces
    question: Which listening spaces do I have access to?
  - id: listSpaceCategories
    intent: List categories in a space
    question: What categories are set up in one of my spaces?
  phrasing_ops: 2
  slug: youscan-spaces-api
- baseURL: https://api.youscan.io/api/external
  baseurl_source: declared
  description: 'Aggregated statistics for mentions of a topic. ### Dates `from` and `to` are dates (`yyyy-MM-dd`); `to` is inclusive. Day boundaries are computed in the API key owner''s time zone (see *Dates and time '
  name: YouScan Statistics API
  phrasing_intents:
  - id: getSentimentsStatistics
    intent: Get sentiment distribution for a topic
    question: What share of mentions about a topic are positive versus negative?
  - id: getTagsStatistics
    intent: Get tag distribution for a topic
    question: Which tags are most frequently used in mentions about a topic?
  - id: getWordsStatistics
    intent: Get the top words mentioned with a topic
    question: What are the most common words mentioned alongside a topic?
  - id: getCountriesStatistics
    intent: Get mentions by country for a topic
    question: Which countries mention a topic most, and how engaged are they?
  - id: getCitiesStatistics
    intent: Get mentions by city for a topic
    question: Which cities mention a topic most, and how does sentiment vary?
  - id: getRegionsSentimentsStatistics
    intent: Get sentiment by region for a topic
    question: How does sentiment about a topic vary by region?
  - id: getSourcesSentimentsStatistics
    intent: Get sentiment by source for a topic
    question: Which sources mention a topic most, and what is their sentiment?
  - id: getRegionsSourcesSentimentsStatistics
    intent: Get sentiment by source within each region for a topic
    question: Which sources drive sentiment in each region for a topic?
  phrasing_ops: 13
  slug: youscan-statistics-api
- baseURL: https://api.youscan.io/api/external
  baseurl_source: declared
  description: Manage tags created in your topic.
  name: YouScan Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags in a topic
    question: What tags have I created in a topic?
  - id: createTag
    intent: Create a tag in a topic
    question: How do I create a new label in a topic?
  phrasing_ops: 2
  slug: youscan-tags-api
- baseURL: https://api.youscan.io/api/external
  baseurl_source: declared
  description: 'Create and manage topics — the monitoring entities that collect mentions matching your queries. ### Topic query structure A topic query consists of a `textQuery` and/or `viQuery` (at least one is requ'
  name: YouScan Topics API
  phrasing_intents:
  - id: listTopics
    intent: List topics
    question: What topics am I monitoring for mentions?
  - id: createTopic
    intent: Create a topic for monitoring
    question: How do I start monitoring mentions for a brand or keyword?
  - id: previewTopic
    intent: Preview a topic's monthly mentions
    question: How many mentions would a topic get each month before I create it?
  - id: updateTopicQuery
    intent: Change an existing topic's query
    question: How do I change the keywords a topic monitors?
  - id: deleteTopic
    intent: Delete a topic and its data
    question: How do I stop monitoring a topic and delete all its data?
  phrasing_ops: 5
  slug: youscan-topics-api
- baseURL: https://api.youscan.io/api/external
  baseurl_source: declared
  description: Webhooks push new mentions to your own server in real time, so you don't have to poll the API. Every time a new mention is found and saved to a topic, YouScan sends an HTTP `POST` with the mention pay
  name: YouScan Webhook API
  phrasing_intents:
  - id: mentionFoundWebhook
    intent: Receive a new mention found for a topic
    question: How do I get notified when a new mention is found for a topic?
  phrasing_ops: 1
  slug: youscan-webhook-api
artifact_total: 28
asyncapis:
- description: ''
  name: Youscan Mentions Webhooks
  slug: youscan-mentions-webhooks
collections:
- collection_type: open
  name: YouScan Data Import API
  slug: open-youscan-data-import-api
- collection_type: open
  name: YouScan Data Import History API
  slug: open-youscan-history-api
- collection_type: open
  name: YouScan Data Import Mentions API
  slug: open-youscan-mentions-api
- collection_type: open
  name: YouScan Data Import Spaces API
  slug: open-youscan-spaces-api
- collection_type: open
  name: YouScan Data Import Statistics API
  slug: open-youscan-statistics-api
- collection_type: open
  name: YouScan Data Import Tags API
  slug: open-youscan-tags-api
- collection_type: open
  name: YouScan Data Import Topics API
  slug: open-youscan-topics-api
- collection_type: open
  name: YouScan Data Import Webhook API
  slug: open-youscan-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/youscan/capabilities/youscan-capability-edges.yml
  title: YouScan Business Capability Map
  type: CapabilityMap
  url: capabilities/youscan-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/youscan/security/youscan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/youscan-trust-center.yml
- group: other
  href: https://artifacts.apis.io/youscan/overlays/youscan-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/youscan-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://youscan.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.youscan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.youscan.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.youscan.io/api/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.youscan.io
- group: operate
  title: ''
  type: Support
  url: https://help.youscan.io/en/collections/76280-integrations-and-api
- group: company
  title: ''
  type: Blog
  url: https://youscan.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://youscan.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.youscan.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://youscan.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://youscan.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/youscan
- group: operate
  href: https://artifacts.apis.io/youscan/lifecycle/youscan-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/youscan-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/youscan/lifecycle/youscan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/youscan-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/youscan/changelog/youscan-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/youscan-changelog.yml
- group: design
  href: https://artifacts.apis.io/youscan/asyncapi/youscan-mentions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/youscan-mentions-webhooks.yml
- group: design
  href: https://artifacts.apis.io/youscan/conventions/youscan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/youscan-conventions.yml
- group: design
  href: https://artifacts.apis.io/youscan/errors/youscan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/youscan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/youscan/conformance/youscan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/youscan-conformance.yml
- group: design
  href: https://artifacts.apis.io/youscan/data-model/youscan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/youscan-data-model.yml
- group: auth
  href: https://artifacts.apis.io/youscan/authentication/youscan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/youscan-authentication.yml
- group: auth
  href: https://artifacts.apis.io/youscan/security/youscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youscan-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/youscan/mcp/youscan-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/youscan-mcp.yml
- group: build
  href: https://artifacts.apis.io/youscan/packages/youscan-packages.yml
  title: ''
  type: Packages
  url: packages/youscan-packages.yml
- group: agent
  href: https://artifacts.apis.io/youscan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.youscan.io/en/articles/2754452-how-to-use-youscan-api
- group: auth
  href: https://artifacts.apis.io/youscan/security/youscan-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/youscan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/youscan/security/youscan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/youscan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/youscan/security/youscan-trust-center.yml
  title: ''
  type: Compliance
  url: security/youscan-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/youscan/plans/youscan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/youscan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/youscan/rate-limits/youscan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/youscan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/youscan/terms/youscan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/youscan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/youscan/privacy/youscan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/youscan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/youscan/eligibility/youscan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/youscan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/youscan/ai-preferences/youscan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/youscan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/youscan/data-license/youscan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/youscan-data-license.yml
created: '2026-07-17'
description: YouScan is an AI-powered social media listening and consumer-intelligence platform that monitors mentions, conversations, and images across social networks, news, blogs, forums, and review sites. It provides sentiment analysis, trend and topic detection, visual insights via image recognition, and an AI Insights Copilot for querying data in natural language. YouScan exposes a REST API (documented with an OpenAPI 3.1 specification) to manage monitoring topics, retrieve and stream mentions, manage tags, run data imports, and query statistics, plus outbound webhooks that push new mentions to subscriber endpoints in real time.
finops:
- has_sources: true
  method: derived
  name: YouScan Finops
  primary_unit: month, billed annually
  service_category: ''
  slug: youscan-finops
  template: false
image: https://youscan.io/favicon.ico
layout: provider
modified: '2026-08-13'
name: YouScan
nav: Providers
network: true
overview: 'YouScan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Data Import API, History API, Mentions API, and 5 more. Tagged areas include Company, Social Media Listening, Social Intelligence, Consumer Insights, and Sentiment Analysis.


  The YouScan catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  YouScan''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, changelog, and 32 more developer resources.'
plans:
- name: YouScan Plans Pricing
  plan_count: 2
  slug: youscan-plans-pricing
- name: YouScan Price Estimates
  plan_count: 0
  slug: youscan-price-estimates
random_paper: 10
rate_limits:
- limit_count: 2
  name: YouScan Rate Limits
  slug: youscan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: YouScan API Rules
  rule_count: 72
  severity_counts:
    error: 60
    hint: 0
    info: 5
    warn: 7
  slug: youscan-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.32
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 68.4
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 62.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/youscan/youscan-2026-08-17T080440.png
security:
- kind: authentication
  name: YouScan Authentication
  slug: youscan-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: YouScan Domain Security
  slug: youscan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: YouScan Vulnerability Disclosure
  slug: youscan-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: YouScan Trust Center
  slug: youscan-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, GDPR
skill_count: 2
skills:
- name: youscan-import-mentions
  slug: youscan-import-mentions
  url: https://artifacts.apis.io/youscan/skills/youscan-import-mentions.md
- name: youscan-monitor-mentions
  slug: youscan-monitor-mentions
  url: https://artifacts.apis.io/youscan/skills/youscan-monitor-mentions.md
slug: youscan
tags:
- Company
- Social Media Listening
- Social Intelligence
- Consumer Insights
- Sentiment Analysis
- Media Monitoring
- Analytics
- Artificial Intelligence
website: https://youscan.io
---
