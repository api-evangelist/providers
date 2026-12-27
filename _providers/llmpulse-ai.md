---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 2
  name: LLM Pulse Agentic Access
  operation_count: 160
  slug: llmpulse-ai-agentic-access
  summary_line: 160 operations · 55 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'Plan, subscription window, quota consumption and API rate limits for the authenticated account. Read it before spending quota so an integration can see its remaining budget instead of discovering the '
  name: LLM Pulse Account API
  slug: llmpulse-ai-account-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'What AI sends to your site: referral traffic from AI assistants measured by the connected web analytics provider, and AI crawler traffic hitting your origin server. Scale plan and above.'
  name: LLM Pulse AI & Agent Traffic API
  slug: llmpulse-ai-ai-agent-traffic-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Aggregate AI Model Insights report endpoints (summary, position distribution, AI Overview results). All place each answer on the day it was created (Europe/Madrid time), as the app does, and share a s
  name: LLM Pulse AI Model Insights API
  slug: llmpulse-ai-ai-model-insights-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Mark a date on the project timeline (a campaign launch, a site migration) so charts show what happened when.
  name: LLM Pulse Annotations API
  slug: llmpulse-ai-annotations-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: The AI responses behind every metric, with their full text, mentions, citations and sentiment analysis.
  name: LLM Pulse Answers API
  slug: llmpulse-ai-answers-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'The API keys of the user the calling key belongs to: list them, create a key limited to some of the account projects (for example one per customer project) and revoke one. Needs an account-wide read a'
  name: LLM Pulse API Keys API
  slug: llmpulse-ai-api-keys-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Collections (labelled Tags in the app) group prompts by topic, funnel stage or campaign so metrics can be filtered by them.
  name: LLM Pulse Collections & Tags API
  slug: llmpulse-ai-collections-tags-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: The brands tracked alongside your own. Competitor ids are the actor_id values the metrics endpoints report against.
  name: LLM Pulse Competitors API
  slug: llmpulse-ai-competitors-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'The custom reports built under Reports > Custom Reports: list them, read one with the data of every widget as its page shows it, and email it to its recipients now. Scale plan and above.'
  name: LLM Pulse Custom Reports API
  slug: llmpulse-ai-custom-reports-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'Audits re-run one technical GEO check type on a domain or URL, once or weekly/monthly. Each run is kept: compare runs check by check, follow issues across runs (new, fixed, regressed), accept known is'
  name: LLM Pulse GEO Audits API
  slug: llmpulse-ai-geo-audits-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: AI-powered GEO Writer tasks (formerly Content Intelligence). Tasks are processed asynchronously, so create one and poll it until it completes. A finished article or update can be sent to the project's
  name: LLM Pulse GEO Writer API
  slug: llmpulse-ai-geo-writer-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Health check that validates an API key and, optionally, access to a project.
  name: LLM Pulse Health API
  slug: llmpulse-ai-health-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Model Context Protocol endpoint for AI clients (Claude, ChatGPT, Cursor and other MCP-compatible assistants).
  name: LLM Pulse MCP API
  slug: llmpulse-ai-mcp-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'The raw records behind the visibility metrics: one row per brand mention or per cited URL, for the project brand, for competitors, or for both in a single stream.'
  name: LLM Pulse Mentions & Citations API
  slug: llmpulse-ai-mentions-citations-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'Aggregated visibility, share of voice, citation and position data for the project and its competitors: time series, period summary, per-prompt summary, Share of Voice and top cited sources.'
  name: LLM Pulse Metrics API
  slug: llmpulse-ai-metrics-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'OAuth 2.1 authorization for MCP clients: discovery metadata, dynamic client registration, authorization, token exchange and JWKS.'
  name: LLM Pulse OAuth 2.1 API
  slug: llmpulse-ai-oauth-2-1-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'Which of your own channels and which community conversations AI answers cite: YouTube, Instagram, Facebook, TikTok, LinkedIn, app-store listings and Reddit, with each tab''s summary, the answers behind'
  name: LLM Pulse Owned Media & Communities API
  slug: llmpulse-ai-owned-media-communities-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: A project is one tracked brand. List and read projects, see which AI models and locales have data, create a project in one call or through the multi-step draft wizard, update its profile, or delete it
  name: LLM Pulse Projects API
  slug: llmpulse-ai-projects-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: The questions executed against the AI models every week, and the execution records each run produces.
  name: LLM Pulse Prompts API
  slug: llmpulse-ai-prompts-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Recommendation runs that power the in-app Recommendations page, the endpoint that launches a new one, and the one that completes, archives or restores an item.
  name: LLM Pulse Recommendations API
  slug: llmpulse-ai-recommendations-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'Multi-model analyst reports: the monthly reputation scoring of your brand against its competitors, and the custom AI studies you define over any subjects and dimensions. Requires reputation monitoring'
  name: LLM Pulse Reputation & Studies API
  slug: llmpulse-ai-reputation-studies-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'Google Search Console performance data (impressions, clicks, CTR, average position) for projects with a connected GSC property: headline totals, time series, top queries and top pages. Growth plan and'
  name: LLM Pulse Search Console API
  slug: llmpulse-ai-search-console-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Sentiment records with their comments, topics and scores, plus the category catalog used to label them.
  name: LLM Pulse Sentiments API
  slug: llmpulse-ai-sentiments-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'Commercial surfaces inside AI answers: the product cards models return, the paid placements that run alongside them, and the local businesses they list for prompts with local intent. Shopping and ads '
  name: LLM Pulse Shopping & Ads API
  slug: llmpulse-ai-shopping-ads-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Every URL extracted from AI responses, plus grouped URL, domain and host views, page-cache metadata, mention evidence inside cited pages, occurrences and sanitized cached content.
  name: LLM Pulse Sources & Citation Intelligence API
  slug: llmpulse-ai-sources-citation-intelligence-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'The endpoints behind the LLM Pulse app for Shopify: match a store to its project, push the orders AI assistants referred to the store and read them back, and turn catalog products into buyer prompts t'
  name: LLM Pulse Store Integrations API
  slug: llmpulse-ai-store-integrations-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'The account team: list members and pending invitations, invite someone by email with their projects and access, revoke an invitation or remove a member, with the same rules as the Team Members setting'
  name: LLM Pulse Team API
  slug: llmpulse-ai-team-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: Run the technical GEO analysis bundle, then list, poll and retrieve each completed report.
  name: LLM Pulse Technical GEO Reports API
  slug: llmpulse-ai-technical-geo-reports-api
- baseURL: https://api.llmpulse.ai/api/v1
  baseurl_source: declared
  description: 'Outbound event notifications: subscribe an HTTPS URL to project events and receive HMAC-signed deliveries with no polling. Scale plan and above.'
  name: LLM Pulse Webhooks API
  slug: llmpulse-ai-webhooks-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/llmpulse-ai/capabilities/llmpulse-ai-capability-edges.yml
  title: LLM Pulse Business Capability Map
  type: CapabilityMap
  url: capabilities/llmpulse-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/llmpulse-ai/agentic-access/llmpulse-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llmpulse-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/llmpulse-ai/plans/llmpulse-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llmpulse-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/llmpulse-ai/rules/llmpulse-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/llmpulse-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/llmpulse-ai/json-ld/llmpulse-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/llmpulse-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/llmpulse-ai/vocabulary/llmpulse-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llmpulse-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/llmpulse-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/llmpulse-ai/data-model/llmpulse-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/llmpulse-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/llmpulse-ai/changelog/llmpulse-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/llmpulse-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/llmpulse-ai/errors/llmpulse-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/llmpulse-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/llmpulse-ai/conformance/llmpulse-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/llmpulse-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/llmpulse-ai/llms/llmpulse-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llmpulse-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/llmpulse-ai/well-known/llmpulse-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/llmpulse-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/llmpulse-ai/well-known/llmpulse-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/llmpulse-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/llmpulse-ai/well-known/llmpulse-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/llmpulse-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/llmpulse-ai/hosts/llmpulse-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llmpulse-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/llmpulse-ai/vendors/llmpulse-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llmpulse-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://llmpulse.ai/api-docs/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llmpulse.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://llmpulse.ai/help-center
- group: auth
  title: ''
  type: Security
  url: https://llmpulse.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llmpulse.ai/privacy
- group: other
  title: ''
  type: Leadership
  url: https://llmpulse.ai/api-docs/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LLM-Pulse
- group: start
  title: ''
  type: GettingStarted
  url: https://llmpulse.ai/blog/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://llmpulse.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://llmpulse.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://llmpulse.ai/api-docs
- group: auth
  href: https://artifacts.apis.io/llmpulse-ai/scopes/llmpulse-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/llmpulse-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/llmpulse-ai/authentication/llmpulse-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llmpulse-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/llmpulse-ai/security/llmpulse-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/llmpulse-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/llmpulse-ai/security/llmpulse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llmpulse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llmpulse.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/llm-pulse/llmpulse-tracking-strategy-builder
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://llmpulse.ai/.well-known/agent-skills/index.json
created: '2026-11-17'
description: LLM Pulse is an all‑in‑one AI search visibility platform that tracks brand mentions, citations, sentiment and share of voice across AI search engines such as ChatGPT, Perplexia, Gemini and Google AI. It helps businesses monitor their reputation and discover AI‑generated content about their products.
image: https://llmpulse.ai/assets/og-default-719aa089.png
json_schemas:
- name: AiModelInsightsSummaryResponse
  property_count: 7
  slug: llmpulse-ai-ai-model-insights-summary-response
- name: LlmsTxtTechnicalGeoReport
  property_count: 18
  slug: llmpulse-ai-llms-txt-technical-geo-report
- name: OwnedMediaSummaryResponse
  property_count: 21
  slug: llmpulse-ai-owned-media-summary-response
- name: ProjectCreateRequest
  property_count: 24
  slug: llmpulse-ai-project-create-request
- name: ProjectDetails
  property_count: 33
  slug: llmpulse-ai-project-details
- name: SovResponse
  property_count: 12
  slug: llmpulse-ai-sov-response
jsonld:
- class_count: 120
  name: Llmpulse Ai Context
  property_count: 415
  slug: llmpulse-ai-context
layout: provider
modified: '2026-11-17'
name: LLM Pulse
nav: Providers
network: true
overview: 'LLM Pulse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Account API, AI & Agent Traffic API, AI Model Insights API, and 26 more. Tagged areas include AI Search Visibility, Prompt Tracking, Agent Analytics, AI Traffic, and SEO.


  The LLM Pulse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LLM Pulse''s developer surface includes changelog, support, getting-started guide, engineering blog, API reference, authentication, and 29 more developer resources.'
plans:
- name: LLM Pulse Plans Pricing
  plan_count: 7
  slug: llmpulse-ai-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: LLM Pulse API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 10
  slug: llmpulse-ai-rules
scopes:
- name: LLM Pulse Scopes
  scope_count: 2
  slug: llmpulse-ai-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 15.1
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 39.0
    discoverability: 85.7
    operational_transparency: 35.7
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/llmpulse-ai/llmpulse-ai-2026-12-08T225041.png
security:
- kind: authentication
  name: LLM Pulse Authentication
  slug: llmpulse-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: LLM Pulse Domain Security
  slug: llmpulse-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LLM Pulse Vulnerability Disclosure
  slug: llmpulse-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: llmpulse-ai-assign-tags-to-prompts
  slug: llmpulse-ai-assign-tags-to-prompts
  url: https://artifacts.apis.io/llmpulse-ai/skills/llmpulse-ai-assign-tags-to-prompts.md
- name: llmpulse-ai-create-project-from-draft
  slug: llmpulse-ai-create-project-from-draft
  url: https://artifacts.apis.io/llmpulse-ai/skills/llmpulse-ai-create-project-from-draft.md
- name: llmpulse-ai-manage-webhooks
  slug: llmpulse-ai-manage-webhooks
  url: https://artifacts.apis.io/llmpulse-ai/skills/llmpulse-ai-manage-webhooks.md
- name: llmpulse-ai-run-geo-audit
  slug: llmpulse-ai-run-geo-audit
  url: https://artifacts.apis.io/llmpulse-ai/skills/llmpulse-ai-run-geo-audit.md
slug: llmpulse-ai
tags:
- AI Search Visibility
- Prompt Tracking
- Agent Analytics
- AI Traffic
- SEO
- PR
- E-Commerce
website: https://llmpulse.ai/
---
