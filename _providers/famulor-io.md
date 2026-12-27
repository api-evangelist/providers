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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 4
  name: Famulor Agentic Access
  operation_count: 85
  slug: famulor-io-agentic-access
  summary_line: 85 operations · 50 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Account-Informationen, Guthaben und einzelne Calls.
  name: Famulor Account API
  slug: famulor-io-account-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Chat-Konversationen für Web-Widget und Chatbot-Kanäle.
  name: Famulor AI Chatbot API
  slug: famulor-io-ai-chatbot-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: KI-generierte Antwortvorschläge für Konversationen.
  name: Famulor AI Replies API
  slug: famulor-io-ai-replies-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: AI-Assistenten anlegen, konfigurieren und Metadaten abrufen.
  name: Famulor Assistants API
  slug: famulor-io-assistants-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Automations-Flows, Templates und Runs.
  name: Famulor Automations API
  slug: famulor-io-automations-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Anrufe starten, auflisten und löschen.
  name: Famulor Calls API
  slug: famulor-io-calls-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Outbound-Kampagnen verwalten und steuern.
  name: Famulor Campaigns API
  slug: famulor-io-campaigns-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Konversationen auflisten und die KI pro Konversation steuern.
  name: Famulor Conversations API
  slug: famulor-io-conversations-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Ordner zur Organisation von Assistenten.
  name: Famulor Folders API
  slug: famulor-io-folders-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Wissensdatenbanken und deren Dokumente.
  name: Famulor Knowledge Bases API
  slug: famulor-io-knowledge-bases-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Labels für Leads und Konversationen.
  name: Famulor Labels API
  slug: famulor-io-labels-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Leads anlegen, aktualisieren und auflisten.
  name: Famulor Leads API
  slug: famulor-io-leads-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Mid-Call-Aktionen, die der Assistent während eines Gesprächs auslöst.
  name: Famulor Mid-Call Tools API
  slug: famulor-io-mid-call-tools-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Rufnummern suchen, kaufen, konfigurieren und freigeben.
  name: Famulor Phone Numbers API
  slug: famulor-io-phone-numbers-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Eigene SIP-Trunks anbinden und verwalten.
  name: Famulor SIP Trunks API
  slug: famulor-io-sip-trunks-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: SMS-Versand.
  name: Famulor SMS API
  slug: famulor-io-sms-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: Ereignis-Callbacks, die Famulor an deine URL sendet.
  name: Famulor Webhooks API
  slug: famulor-io-webhooks-api
- baseURL: https://app.famulor.de/api
  baseurl_source: declared
  description: WhatsApp-Sender, Templates und Nachrichtenversand.
  name: Famulor Whats App API
  slug: famulor-io-whats-app-api
artifact_total: 26
asyncapis:
- description: ''
  name: Famulor Io Webhooks
  slug: famulor-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/famulor-io/capabilities/famulor-io-capability-edges.yml
  title: Famulor Business Capability Map
  type: CapabilityMap
  url: capabilities/famulor-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/famulor-io/agentic-access/famulor-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/famulor-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/famulor-io/plans/famulor-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/famulor-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/famulor-io/rules/famulor-io-rules.yml
  title: ''
  type: Spectral
  url: rules/famulor-io-rules.yml
- group: design
  href: https://artifacts.apis.io/famulor-io/json-ld/famulor-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/famulor-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/famulor-io/vocabulary/famulor-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/famulor-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/famulor-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/famulor-io/asyncapi/famulor-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/famulor-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/famulor-io/data-model/famulor-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/famulor-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/famulor-io/cli/famulor-io-cli.yml
  title: ''
  type: CLI
  url: cli/famulor-io-cli.yml
- group: design
  href: https://artifacts.apis.io/famulor-io/errors/famulor-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/famulor-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/famulor-io/conformance/famulor-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/famulor-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/famulor-io/llms/famulor-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/famulor-io-llms.txt
- group: other
  href: https://artifacts.apis.io/famulor-io/a2a/famulor-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/famulor-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/famulor-io/well-known/famulor-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/famulor-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/famulor-io/hosts/famulor-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/famulor-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/famulor-io/vendors/famulor-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/famulor-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/famulor-io/packages/famulor-io-packages.yml
  title: ''
  type: Packages
  url: packages/famulor-io-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.famulor.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.famulor.io/
- group: build
  title: ''
  type: SDKs
  url: https://www.famulor.io/feature/sdk
- group: start
  title: ''
  type: Login
  url: https://app.famulor.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.famulor.io/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.famulor.io/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.famulor.io/platform/developer
- group: auth
  href: https://artifacts.apis.io/famulor-io/authentication/famulor-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/famulor-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/famulor-io/security/famulor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/famulor-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.famulor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.famulor.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.famulor.io/
- group: company
  title: ''
  type: Blog
  url: https://www.famulor.io/feed
- group: commercial
  title: ''
  type: Pricing
  url: https://www.famulor.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.famulor.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.famulor.io/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://famulor.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.famulor.io/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://famulor.io/openapi.json
  - status: 401
    url: https://app.famulor.io/mcp
  - status: 401
    url: https://community.famulor.io/mcp
  - status: 200
    url: https://famulor.io/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Famulor provides an AI voice agent platform for calls and WhatsApp, offering automated call answering, appointment booking, and follow‑up messaging. The service is GDPR‑ready, hosted in the EU, and targets businesses seeking no‑code telephony solutions across multiple languages. It aims to replace traditional answering services with intelligent, scalable voice bots.
image: https://www.famulor.io/api/og?title=AI+Voice+Agent+Platform+for+Calls+%26+WhatsApp&description=Famulor+is+the+AI+voice+agent+platform+that+answers+calls%2C+books+appointments+and+follows+up+on+WhatsApp.+GDPR-ready%2C+EU+hosting.+Start+free.&tags=No-Code+Builder%2CInbound+%26+Outbound%2C120+Languages&locale=en
jsonld:
- class_count: 2
  name: Famulor Io Context
  property_count: 3
  slug: famulor-io-context
layout: provider
modified: '2026-11-07'
name: Famulor
nav: Providers
network: true
overview: 'Famulor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, AI Chatbot API, AI Replies API, and 15 more. Tagged areas include Artificial Intelligence, Voice, Telephony, No-Code, and GDPR.


  The Famulor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Famulor''s developer surface includes CLI, support, getting-started guide, changelog, API reference, authentication, documentation, and 29 more developer resources.'
plans:
- name: Famulor Plans Pricing
  plan_count: 3
  slug: famulor-io-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Famulor API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 4
  slug: famulor-io-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 73.8
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Famulor Authentication
  slug: famulor-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Famulor Domain Security
  slug: famulor-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: famulor-io-assistants-skill
  slug: famulor-io-assistants-skill
  url: https://artifacts.apis.io/famulor-io/skills/famulor-io-assistants-skill.md
slug: famulor-io
tags:
- Artificial Intelligence
- Voice
- Telephony
- No-Code
- GDPR
website: https://www.famulor.io/
---
