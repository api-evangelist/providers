---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Samora AI Agentic Access
  operation_count: 17
  slug: samora-ai-agentic-access
  summary_line: 17 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.samora.ai
  baseurl_source: declared
  description: Trigger and retrieve individual outbound calls.
  name: Samora AI Calls API
  slug: samora-ai-calls-api
- baseURL: https://api.samora.ai
  baseurl_source: declared
  description: Create and manage outbound calling campaigns and their scheduled recipients.
  name: Samora AI Campaigns API
  slug: samora-ai-campaigns-api
- baseURL: https://api.samora.ai
  baseurl_source: declared
  description: Subscribe to real-time call events.
  name: Samora AI Webhooks API
  slug: samora-ai-webhooks-api
artifact_total: 14
asyncapis:
- description: Real-time call events delivered by Samora AI to a subscriber-provided HTTPS endpoint. Subscriptions are managed via the REST /v2/webhooks operations; each subscription returns a signing secret used to
  name: Samora AI Webhooks
  slug: samora-ai-webhooks-asyncapi
collections:
- collection_type: open
  name: Samora AI Calls API
  slug: open-samora-ai-calls-api
- collection_type: open
  name: Samora AI Calls Campaigns API
  slug: open-samora-ai-campaigns-api
- collection_type: open
  name: Samora AI Calls Webhooks API
  slug: open-samora-ai-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://samora.ai/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.samora.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.samora.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.samora.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.samora.ai
- group: company
  title: ''
  type: Website
  url: https://samora.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.samora.ai/login
- group: start
  title: ''
  type: Login
  url: https://app.samora.ai/login
- group: operate
  title: ''
  type: Support
  url: https://cal.com/team/samora/quick-chat
- group: docs
  href: https://artifacts.apis.io/samora-ai/openapi/_original/samora-ai-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/samora-ai-openapi.yml
- group: auth
  href: https://artifacts.apis.io/samora-ai/authentication/samora-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/samora-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/samora-ai/agentic-access/samora-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/samora-ai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/samora-ai/mcp/samora-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/samora-ai-mcp.yml
- group: docs
  href: https://artifacts.apis.io/samora-ai/asyncapi/samora-ai-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/samora-ai-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/samora-ai/asyncapi/samora-ai-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/samora-ai-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/samora-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/samora-ai/conventions/samora-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/samora-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/samora-ai/errors/samora-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/samora-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/samora-ai/lifecycle/samora-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/samora-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/samora-ai/conformance/samora-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samora-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/samora-ai/data-model/samora-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/samora-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/samora-ai/well-known/samora-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samora-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/samora-ai/overlays/samora-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/samora-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/samora-ai/llms/samora-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samora-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/samora-ai/security/samora-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samora-ai-domain-security.yml
created: '2026-07-17'
description: Samora AI is a Y Combinator (W2026) company building multilingual voice agents that automate high-volume inbound and outbound calling for financial services, recruitment, healthcare, and government. Its agents handle natural conversation across 20+ languages with interruption handling, code-switching, and escalation to human operators, plus omnichannel support (voice, WhatsApp, SMS, email) and CRM integration. Samora exposes a server-to-server REST API to trigger outbound calls, manage outbound calling campaigns and their scheduled recipients, and subscribe to real-time call events through signed webhooks. Authentication is an organization API key sent in the X-API-Key header; the base URL is https://api.samora.ai and the developer documentation is at https://docs.samora.ai.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/samora-ai.png
layout: provider
modified: '2026-10-06'
name: Samora AI
nav: Providers
network: true
overview: 'Samora AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Calls API, Campaigns API, and Webhooks API. Tagged areas include Company, Voice Agents, Conversational AI, Voice AI, and Telephony.


  The Samora AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Samora AI''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, authentication, and 18 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Samora AI API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: samora-ai-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 17.9
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 26.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/samora-ai/samora-ai-2026-09-02T154344.png
security:
- kind: authentication
  name: Samora AI Authentication
  slug: samora-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Samora AI Domain Security
  slug: samora-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Place and track an outbound Samora AI voice call
  slug: samora-ai-outbound-call
  url: https://artifacts.apis.io/samora-ai/skills/samora-ai-outbound-call.md
- name: Run a Samora AI outbound calling campaign
  slug: samora-ai-run-campaign
  url: https://artifacts.apis.io/samora-ai/skills/samora-ai-run-campaign.md
- name: Subscribe to Samora AI call webhooks
  slug: samora-ai-subscribe-webhooks
  url: https://artifacts.apis.io/samora-ai/skills/samora-ai-subscribe-webhooks.md
slug: samora-ai
tags:
- Company
- Voice Agents
- Conversational AI
- Voice AI
- Telephony
- Customer Communication
- Contact Center
- Campaigns
- Webhook
website: https://samora.ai
---
