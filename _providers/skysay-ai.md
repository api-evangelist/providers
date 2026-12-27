---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 148
  human_in_the_loop: 15
  name: Skysay Agentic Access
  operation_count: 267
  slug: skysay-ai-agentic-access
  summary_line: 267 operations · 148 acting · 15 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Workspace, API keys, capabilities and audit.
  name: Skysay Account API
  slug: skysay-ai-account-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Voice agents, their workflows, voice stack, simulations and webhook endpoints.
  name: Skysay Agents API
  slug: skysay-ai-agents-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Wallet, usage, invoices and pricing.
  name: Skysay Billing API
  slug: skysay-ai-billing-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Placing, reading and controlling calls, with their recordings and transcripts.
  name: Skysay Calls API
  slug: skysay-ai-calls-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Outbound campaigns, contact lists and the do-not-call register.
  name: Skysay Campaigns API
  slug: skysay-ai-campaigns-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Integrations, calendars and hosted AI provider credentials.
  name: Skysay Integrations API
  slug: skysay-ai-integrations-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Knowledge bases and their documents.
  name: Skysay Knowledge API
  slug: skysay-ai-knowledge-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: The hosted Model Context Protocol endpoints.
  name: Skysay MCP API
  slug: skysay-ai-mcp-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: SMS messages and conversations.
  name: Skysay Messages API
  slug: skysay-ai-messages-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: 'Phone numbers: search, request, import and their number rules.'
  name: Skysay Numbers API
  slug: skysay-ai-numbers-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Self-hosted gateways and customer phone servers.
  name: Skysay Self Hosting API
  slug: skysay-ai-self-hosting-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: Paid standalone synthesis of text into audio.
  name: Skysay Text to speech API
  slug: skysay-ai-text-to-speech-api
- baseURL: https://api.skysay.ai
  baseurl_source: declared
  description: End-user identity verification and number registration requirements.
  name: Skysay Verification API
  slug: skysay-ai-verification-api
artifact_total: 30
asyncapis:
- description: ''
  name: Skysay Ai Webhooks
  slug: skysay-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/skysay-ai/capabilities/skysay-ai-capability-edges.yml
  title: Skysay Business Capability Map
  type: CapabilityMap
  url: capabilities/skysay-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skysay-ai/agentic-access/skysay-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skysay-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/skysay-ai/plans/skysay-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skysay-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skysay-ai/rules/skysay-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/skysay-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/skysay-ai/json-ld/skysay-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skysay-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/skysay-ai/vocabulary/skysay-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skysay-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skysay-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skysay-ai/asyncapi/skysay-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/skysay-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/skysay-ai/data-model/skysay-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skysay-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/skysay-ai/changelog/skysay-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skysay-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/skysay-ai/conventions/skysay-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/skysay-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/skysay-ai/conventions/skysay-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skysay-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://skysay.ai/privacy#security
- group: auth
  href: https://artifacts.apis.io/skysay-ai/authentication/skysay-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skysay-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/skysay-ai/errors/skysay-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skysay-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skysay-ai/conformance/skysay-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skysay-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skysay-ai/llms/skysay-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skysay-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/skysay-ai/well-known/skysay-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skysay-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/skysay-ai/well-known/skysay-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skysay-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/skysay-ai/hosts/skysay-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skysay-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/skysay-ai/vendors/skysay-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skysay-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/skysay-ai/packages/skysay-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/skysay-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/skysay-ai/packages/skysay-ai-packages.yml
  title: ''
  type: Packages
  url: packages/skysay-ai-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skysay-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://skysay.ai/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://skysay.ai/solutions/customer-onboarding
- group: auth
  href: https://artifacts.apis.io/skysay-ai/security/skysay-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skysay-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skysay-ai/security/skysay-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skysay-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skysay.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://skysay.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://skysay.ai/docs/rest-endpoints
- group: commercial
  title: ''
  type: Pricing
  url: https://skysay.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skysay.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skysay.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://skysay.ai/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://skysay.ai/openapi.json
  - status: null
    url: https://api.skysay.ai/openapi.json
  - status: 401
    url: https://api.skysay.ai/mcp
  - status: 200
    url: https://skysay.ai/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Skysay provides telephony services for AI agents, offering phone numbers, call handling, SMS, and real‑time audio streams. Developers can integrate via a REST API, MCP tools, or SDKs to give AI assistants a phone line, automate outbound campaigns, appointment reminders, payment reminders, debt collection, and industry‑specific solutions. The platform supports self‑hosted gateways, GDPR compliance, and transparent billing, enabling AI‑driven customer interactions at scale.
image: https://skysay.ai/brand/social/skysay-og.png
json_schemas:
- name: Agent
  property_count: 24
  slug: skysay-ai-agent
- name: AgentUpdate
  property_count: 16
  slug: skysay-ai-agent-update
- name: AgentVoiceStackUpdate
  property_count: 28
  slug: skysay-ai-agent-voice-stack-update
- name: OutboundCall
  property_count: 18
  slug: skysay-ai-outbound-call
- name: SipConnection
  property_count: 17
  slug: skysay-ai-sip-connection
- name: VoicePreviewRequest
  property_count: 11
  slug: skysay-ai-voice-preview-request
jsonld:
- class_count: 120
  name: Skysay Ai Context
  property_count: 485
  slug: skysay-ai-context
layout: provider
modified: '2026-11-24'
name: Skysay
nav: Providers
network: true
overview: 'Skysay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Agents API, Billing API, and 10 more. Tagged areas include Telephony, Artificial Intelligence, Voice, Software-as-a-Service, and Communications.


  The Skysay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Skysay''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: Skysay Plans Pricing
  plan_count: 1
  slug: skysay-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Skysay API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 12
  slug: skysay-ai-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Skysay Authentication
  slug: skysay-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Skysay Domain Security
  slug: skysay-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Skysay Vulnerability Disclosure
  slug: skysay-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: skysay-ai-billing-topup
  slug: skysay-ai-billing-topup
  url: https://artifacts.apis.io/skysay-ai/skills/skysay-ai-billing-topup.md
- name: skysay-ai-place-call-and-get-summary
  slug: skysay-ai-place-call-and-get-summary
  url: https://artifacts.apis.io/skysay-ai/skills/skysay-ai-place-call-and-get-summary.md
- name: skysay-ai-send-message-and-check-delivery
  slug: skysay-ai-send-message-and-check-delivery
  url: https://artifacts.apis.io/skysay-ai/skills/skysay-ai-send-message-and-check-delivery.md
slug: skysay-ai
tags:
- Telephony
- Artificial Intelligence
- Voice
- Software-as-a-Service
- Communications
website: https://skysay.ai/
---
