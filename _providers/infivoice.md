---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: InfiVoice Agentic Access
  operation_count: 33
  slug: infivoice-agentic-access
  summary_line: 33 operations · 16 acting
api_count: 1
apis:
- baseURL: https://infivoice.com/api/v1
  baseurl_source: declared
  description: Agents are your AI-powered conversational assistants. They handle voice interactions using advanced conversation flows. **Agent Types:** | Type | Description | |------|-------------| | `flow` | Visual
  name: InfiVoice Agents API
  slug: infivoice-agents-api
- baseURL: https://infivoice.com/api/v1
  baseurl_source: declared
  description: Access aggregated statistics and insights about your calling activity. Use this data to optimize campaigns and measure ROI. **Available Metrics:** - Total calls and minutes - Answer rates and outcomes
  name: InfiVoice Analytics API
  slug: infivoice-analytics-api
- baseURL: https://infivoice.com/api/v1
  baseurl_source: declared
  description: The Calls API allows you to trigger outbound calls, monitor active calls, and retrieve call history with transcripts and recordings. **Common Use Cases:** - Trigger individual calls to leads - Check c
  name: InfiVoice Calls API
  slug: infivoice-calls-api
- baseURL: https://infivoice.com/api/v1
  baseurl_source: declared
  description: 'Campaigns enable you to call multiple contacts automatically using a single AI agent. Perfect for outreach, reminders, and surveys. **Campaign Lifecycle:** 1. Create a campaign (status: `draft`) 2. Ad'
  name: InfiVoice Campaigns API
  slug: infivoice-campaigns-api
- baseURL: https://infivoice.com/api/v1
  baseurl_source: declared
  description: Manage your leads and contacts with full CRUD operations. Contacts can be enriched with AI-generated summaries and sentiment analysis after calls. **Features:** - Store custom fields for personalizati
  name: InfiVoice Contacts API
  slug: infivoice-contacts-api
- baseURL: https://infivoice.com/api/v1
  baseurl_source: declared
  description: Monitor your credit balance and usage history. Credits are consumed during calls at a rate of 1 credit per minute. **Understanding Credits:** - Credits are deducted in real-time during calls - Partial
  name: InfiVoice Credits API
  slug: infivoice-credits-api
- baseURL: https://infivoice.com/api/v1
  baseurl_source: declared
  description: InfiVoice provides a powerful REST API for automating AI-powered voice calls. Whether you're building customer outreach, appointment reminders, lead qualification, or interactive voice applications, o
  name: InfiVoice Introduction API
  slug: infivoice-introduction-api
- baseURL: https://infivoice.com/api/v1
  baseurl_source: declared
  description: Webhooks deliver real-time notifications to your server when events occur. Use them to sync data, trigger workflows, or build integrations. **Supported Events:** - `call.started` — Call initiated - `c
  name: InfiVoice Webhooks API
  slug: infivoice-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Infivoice Webhooks
  slug: infivoice-webhooks
common:
- group: other
  href: https://artifacts.apis.io/infivoice/capabilities/infivoice-capability-edges.yml
  title: InfiVoice Business Capability Map
  type: CapabilityMap
  url: capabilities/infivoice-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/infivoice/agentic-access/infivoice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infivoice-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/infivoice/plans/infivoice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infivoice-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infivoice/rules/infivoice-rules.yml
  title: ''
  type: Spectral
  url: rules/infivoice-rules.yml
- group: design
  href: https://artifacts.apis.io/infivoice/json-ld/infivoice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infivoice-context.jsonld
- group: design
  href: https://artifacts.apis.io/infivoice/vocabulary/infivoice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infivoice-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/infivoice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infivoice/asyncapi/infivoice-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/infivoice-webhooks.yml
- group: design
  href: https://artifacts.apis.io/infivoice/data-model/infivoice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infivoice-data-model.yml
- group: design
  href: https://artifacts.apis.io/infivoice/errors/infivoice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infivoice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infivoice/conformance/infivoice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infivoice-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infivoice/llms/infivoice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infivoice-llms.txt
- group: other
  href: https://artifacts.apis.io/infivoice/hosts/infivoice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infivoice-hosts.yml
- group: auth
  href: https://artifacts.apis.io/infivoice/authentication/infivoice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infivoice-authentication.yml
- group: auth
  href: https://artifacts.apis.io/infivoice/security/infivoice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infivoice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infivoice.com
- group: docs
  title: ''
  type: Documentation
  url: https://infivoice.com/api/docs
- group: company
  title: ''
  type: Blog
  url: https://infivoice.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://infivoice.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://infivoice.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infovoice.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infovoice.com/privacy
created: '2026-11-12'
description: InfiVoice provides AI‑powered voice agents that can handle inbound and outbound business calls, automate scheduling, lead qualification, and customer support. The platform offers a no‑code builder, multi‑language support, and integrations with popular tools, enabling companies to deploy scalable, human‑like voice assistants across 100+ countries. Features include real‑time voice routing, sentiment analysis, and RAG‑based knowledge bases to deliver personalized interactions 24/7.
image: https://infivoice.com/favicon-192x192.png
json_schemas:
- name: AnalyticsSummaryResponse
  property_count: 3
  slug: infivoice-analytics-summary-response
- name: CampaignAnalyticsResponse
  property_count: 3
  slug: infivoice-campaign-analytics-response
- name: CreateCampaignRequest
  property_count: 11
  slug: infivoice-create-campaign-request
- name: CreateWebhookRequest
  property_count: 4
  slug: infivoice-create-webhook-request
- name: CreditUsageResponse
  property_count: 3
  slug: infivoice-credit-usage-response
- name: TriggerCallRequest
  property_count: 6
  slug: infivoice-trigger-call-request
jsonld:
- class_count: 42
  name: Infivoice Context
  property_count: 59
  slug: infivoice-context
layout: provider
modified: '2026-11-12'
name: InfiVoice
nav: Providers
network: true
overview: 'InfiVoice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agents API, Analytics API, Calls API, and 5 more. Tagged areas include Company, Artificial Intelligence, Voice, Automation, and Software-as-a-Service.


  The InfiVoice catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  InfiVoice''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: InfiVoice Plans Pricing
  plan_count: 2
  slug: infivoice-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: InfiVoice API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 6
  slug: infivoice-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.3
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/infivoice/infivoice-2026-12-08T220500.png
security:
- kind: authentication
  name: InfiVoice Authentication
  slug: infivoice-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: InfiVoice Domain Security
  slug: infivoice-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: health-check
  slug: infivoice-health
  url: https://artifacts.apis.io/infivoice/skills/infivoice-health.md
slug: infivoice
tags:
- Company
- Artificial Intelligence
- Voice
- Automation
- Software-as-a-Service
website: https://infivoice.com
---
