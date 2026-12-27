---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Reflecto Agentic Access
  operation_count: 10
  slug: reflecto-dev-agentic-access
  summary_line: 10 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.reflecto.dev
  baseurl_source: declared
  description: The Devices API from Reflecto — 1 operation(s) for devices.
  name: Reflecto Devices API
  slug: reflecto-dev-devices-api
- baseURL: https://api.reflecto.dev
  baseurl_source: declared
  description: The Interactions API from Reflecto — 2 operation(s) for interactions.
  name: Reflecto Interactions API
  slug: reflecto-dev-interactions-api
- baseURL: https://api.reflecto.dev
  baseurl_source: declared
  description: 'Drop-in replacement for `POST https://api.pushover.net/1/messages.json`. Field names, request shape, and response shape mirror Pushover''s so existing senders can migrate by changing a single URL. See '
  name: Reflecto Pushover compatibility API
  slug: reflecto-dev-pushover-compatibility-api
- baseURL: https://api.reflecto.dev
  baseurl_source: declared
  description: The Reminders API from Reflecto — 2 operation(s) for reminders.
  name: Reflecto Reminders API
  slug: reflecto-dev-reminders-api
- baseURL: https://api.reflecto.dev
  baseurl_source: declared
  description: Push notifications to one or all of your paired devices.
  name: Reflecto Send API
  slug: reflecto-dev-send-api
- baseURL: https://api.reflecto.dev
  baseurl_source: declared
  description: The SMS (assistant) API from Reflecto — 2 operation(s) for sms (assistant).
  name: Reflecto SMS (assistant) API
  slug: reflecto-dev-sms-assistant-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/reflecto-dev/capabilities/reflecto-dev-capability-edges.yml
  title: Reflecto Business Capability Map
  type: CapabilityMap
  url: capabilities/reflecto-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reflecto-dev/agentic-access/reflecto-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reflecto-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/reflecto-dev/rate-limits/reflecto-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reflecto-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/reflecto-dev/rules/reflecto-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/reflecto-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/reflecto-dev/json-ld/reflecto-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reflecto-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/reflecto-dev/vocabulary/reflecto-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reflecto-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reflecto-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reflecto-dev/data-model/reflecto-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reflecto-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/reflecto-dev/cli/reflecto-dev-cli.yml
  title: ''
  type: CLI
  url: cli/reflecto-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/reflecto-dev/conventions/reflecto-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reflecto-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/reflecto-dev/conventions/reflecto-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reflecto-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reflecto-dev/authentication/reflecto-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reflecto-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/reflecto-dev/errors/reflecto-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reflecto-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reflecto-dev/conformance/reflecto-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reflecto-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reflecto-dev/llms/reflecto-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reflecto-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/reflecto-dev/a2a/reflecto-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reflecto-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/reflecto-dev/well-known/reflecto-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reflecto-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/reflecto-dev/hosts/reflecto-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reflecto-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/reflecto-dev/vendors/reflecto-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reflecto-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reflecto-dev/security/reflecto-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reflecto-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reflecto.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reflecto.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reflecto.dev/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reflecto.dev/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://reflecto.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reflecto.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reflecto.dev/terms
created: '2026-11-22'
description: Reflecto provides a privacy‑first bridge that syncs notifications, clipboard contents, and files between Android phones, browsers, and desktop clients. All data is end‑to‑end encrypted; the server never sees plaintext. Users can send notifications to paired devices via a simple HTTPS API, mirroring services like Pushbullet while keeping control of their data. The platform includes Chrome, Firefox, Edge extensions, a web app, and a command‑line tool, all designed for secure, real‑time cross‑device communication.
image: https://reflecto.dev/og-image.png?v=2
json_schemas:
- name: CreateReminderResponse
  property_count: 3
  slug: reflecto-dev-create-reminder-response
- name: PushoverRequest
  property_count: 11
  slug: reflecto-dev-pushover-request
- name: RingResponse
  property_count: 2
  slug: reflecto-dev-ring-response
- name: SendRequest
  property_count: 10
  slug: reflecto-dev-send-request
- name: SmsAgentSendResponse
  property_count: 3
  slug: reflecto-dev-sms-agent-send-response
- name: SmsContactQueryResponse
  property_count: 2
  slug: reflecto-dev-sms-contact-query-response
jsonld:
- class_count: 18
  name: Reflecto Dev Context
  property_count: 38
  slug: reflecto-dev-context
layout: provider
modified: '2026-11-22'
name: Reflecto
nav: Providers
network: true
overview: 'Reflecto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Devices API, Interactions API, Pushover compatibility API, and 3 more. Tagged areas include Company, Notification, Encryption, Cross-Device, and Open Source.


  The Reflecto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reflecto''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, and 21 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 2
  name: Reflecto Rate Limits
  slug: reflecto-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Reflecto API Rules
  rule_count: 73
  severity_counts:
    error: 69
    hint: 0
    info: 3
    warn: 1
  slug: reflecto-dev-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.37
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Reflecto Authentication
  slug: reflecto-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Reflecto Domain Security
  slug: reflecto-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: reflecto-dev-interaction-query
  slug: reflecto-dev-interaction-query
  url: https://artifacts.apis.io/reflecto-dev/skills/reflecto-dev-interaction-query.md
- name: reflecto-dev-reminders
  slug: reflecto-dev-reminders
  url: https://artifacts.apis.io/reflecto-dev/skills/reflecto-dev-reminders.md
slug: reflecto-dev
tags:
- Company
- Notification
- Encryption
- Cross-Device
- Open Source
website: https://reflecto.dev/
---
