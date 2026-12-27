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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Sumvid Agentic Access
  operation_count: 71
  slug: sumvid-app-agentic-access
  summary_line: 71 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The account API from Sumvid, for account.
  name: Sumvid Account API
  slug: sumvid-app-account-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The Admin API from Sumvid, for admin.
  name: Sumvid Admin API
  slug: sumvid-app-admin-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: Pay-per-call, synchronous endpoints for autonomous agents. No account or API key — payment is via the x402 protocol (HTTP 402 + USDC on Base). The summary/transcript is returned inline; a failed reque
  name: Sumvid Agent API
  slug: sumvid-app-agent-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The Billing API from Sumvid, for billing.
  name: Sumvid Billing API
  slug: sumvid-app-billing-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The Email API from Sumvid, for email.
  name: Sumvid Email API
  slug: sumvid-app-email-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The events API from Sumvid, for events.
  name: Sumvid Events API
  slug: sumvid-app-events-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The Feedback API from Sumvid, for feedback.
  name: Sumvid Feedback API
  slug: sumvid-app-feedback-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: Liveness / dependency checks.
  name: Sumvid Health API
  slug: sumvid-app-health-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The Jobs API from Sumvid, for jobs.
  name: Sumvid Jobs API
  slug: sumvid-app-jobs-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The public-videos API from Sumvid, for public-videos.
  name: Sumvid Public Videos API
  slug: sumvid-app-public-videos-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: Admin view of in-flight jobs.
  name: Sumvid Queue API
  slug: sumvid-app-queue-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: Public, aggregate usage stats. Served internal-only (not routed publicly via Caddy) and cached ~1h in-process; the frontend fetches these server-side with hourly ISR for the /statistics page.
  name: Sumvid Statistics API
  slug: sumvid-app-statistics-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: Enqueue and poll summarization jobs.
  name: Sumvid Summarize API
  slug: sumvid-app-summarize-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: 'Anonymous, capped trial: one real summary per IP per day, no account required. Cache hits are free.'
  name: Sumvid Trial API
  slug: sumvid-app-trial-api
- baseURL: https://api.sumvid.app
  baseurl_source: declared
  description: The Videos API from Sumvid, for videos.
  name: Sumvid Videos API
  slug: sumvid-app-videos-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/sumvid-app/capabilities/sumvid-app-capability-edges.yml
  title: Sumvid Business Capability Map
  type: CapabilityMap
  url: capabilities/sumvid-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sumvid-app/agentic-access/sumvid-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sumvid-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sumvid-app/plans/sumvid-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sumvid-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sumvid-app/rules/sumvid-app-rules.yml
  title: ''
  type: Spectral
  url: rules/sumvid-app-rules.yml
- group: design
  href: https://artifacts.apis.io/sumvid-app/json-ld/sumvid-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sumvid-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/sumvid-app/vocabulary/sumvid-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sumvid-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sumvid-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sumvid-app/data-model/sumvid-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sumvid-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sumvid-app/changelog/sumvid-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sumvid-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/sumvid-app/errors/sumvid-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sumvid-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sumvid-app/conformance/sumvid-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sumvid-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sumvid-app/llms/sumvid-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumvid-app-llms.txt
- group: other
  href: https://artifacts.apis.io/sumvid-app/hosts/sumvid-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sumvid-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/sumvid-app/vendors/sumvid-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sumvid-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sumvid.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sumvid.app/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://sumvid.app/changelog
- group: auth
  href: https://artifacts.apis.io/sumvid-app/authentication/sumvid-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sumvid-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sumvid-app/security/sumvid-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumvid-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sumvid.app/
- group: docs
  title: ''
  type: Documentation
  url: https://sumvid.app/tools
- group: commercial
  title: ''
  type: Pricing
  url: https://sumvid.app/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://sumvid.app/youtube-summary-api
created: '2026-11-25'
description: Sumvid provides an AI-powered service that generates concise, multilingual summaries of YouTube videos. Users paste a YouTube link and receive a clean, scannable summary in their chosen language, with free credits to start. The platform supports multiple languages and aims to help users quickly understand video content without watching the full video.
image: https://sumvid.app/opengraph-image?b0435d6de059bc12
json_schemas:
- name: AgentSummaryResponse
  property_count: 9
  slug: sumvid-app-agent-summary-response
- name: HistoryRecord
  property_count: 19
  slug: sumvid-app-history-record
- name: JobStatusResponse
  property_count: 18
  slug: sumvid-app-job-status-response
- name: PublicVideoSummary
  property_count: 19
  slug: sumvid-app-public-video-summary
- name: SummaryRecord
  property_count: 13
  slug: sumvid-app-summary-record
- name: TrialConfigResponse
  property_count: 5
  slug: sumvid-app-trial-config-response
jsonld:
- class_count: 95
  name: Sumvid App Context
  property_count: 239
  slug: sumvid-app-context
layout: provider
modified: '2026-11-25'
name: Sumvid
nav: Providers
network: true
overview: 'Sumvid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Admin API, Agent API, and 12 more. Tagged areas include Artificial Intelligence, Video Summarization, Multilingual, Software-as-a-Service, and Productivity.


  The Sumvid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sumvid''s developer surface includes changelog, authentication, documentation, pricing, API reference, and 18 more developer resources.'
plans:
- name: Sumvid Plans Pricing
  plan_count: 6
  slug: sumvid-app-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Sumvid API Rules
  rule_count: 45
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 7
  slug: sumvid-app-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.88
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sumvid Authentication
  slug: sumvid-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sumvid Domain Security
  slug: sumvid-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: sumvid-app-grant-comp
  slug: sumvid-app-grant-comp
  url: https://artifacts.apis.io/sumvid-app/skills/sumvid-app-grant-comp.md
- name: sumvid-app-update-email-preferences
  slug: sumvid-app-update-email-preferences
  url: https://artifacts.apis.io/sumvid-app/skills/sumvid-app-update-email-preferences.md
slug: sumvid-app
tags:
- Artificial Intelligence
- Video Summarization
- Multilingual
- Software-as-a-Service
- Productivity
website: https://sumvid.app/
---
