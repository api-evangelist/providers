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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: SimBox Agentic Access
  operation_count: 59
  slug: simbox-app-agentic-access
  summary_line: 59 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: Credits, limits, and which key is asking.
  name: SimBox Account API
  slug: simbox-app-account-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: The account-wide never-send list. Every send is already filtered against it; this is how an integration writes to it.
  name: SimBox Blacklist API
  slug: simbox-app-blacklist-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: A send as a unit — pause it, stop it, or re-time it before it fires.
  name: SimBox Campaigns API
  slug: simbox-app-campaigns-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: Lists and the people on them. Unsubscribe is a state, not a deletion.
  name: SimBox Contacts API
  slug: simbox-app-contacts-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: 'The handsets doing the sending. Read-only: a device arrives by pairing the app, never through this API.'
  name: SimBox Devices API
  slug: simbox-app-devices-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: The Events API from SimBox, for events.
  name: SimBox Events API
  slug: simbox-app-events-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: Send, and read back what happened.
  name: SimBox Messages API
  slug: simbox-app-messages-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: The Meta API from SimBox, for meta.
  name: SimBox Meta API
  slug: simbox-app-meta-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: The message bodies the customer wrote in the panel, so an integration does not ask them to write the same text twice.
  name: SimBox Templates API
  slug: simbox-app-templates-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: Dial a network code on a handset and read the answer.
  name: SimBox USSD API
  slug: simbox-app-ussd-api
- baseURL: https://app.simbox.app/api/v1
  baseurl_source: declared
  description: Manage your own endpoints. The events they receive are in the `webhooks` section of this document.
  name: SimBox Webhooks API
  slug: simbox-app-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Simbox App Webhooks
  slug: simbox-app-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/simbox-app/agentic-access/simbox-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simbox-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/simbox-app/rules/simbox-app-rules.yml
  title: ''
  type: Spectral
  url: rules/simbox-app-rules.yml
- group: design
  href: https://artifacts.apis.io/simbox-app/json-ld/simbox-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simbox-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/simbox-app/vocabulary/simbox-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simbox-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simbox-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simbox-app/asyncapi/simbox-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simbox-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/simbox-app/data-model/simbox-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simbox-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/simbox-app/conventions/simbox-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/simbox-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/simbox-app/conventions/simbox-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simbox-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/simbox-app/errors/simbox-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simbox-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simbox-app/conformance/simbox-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simbox-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simbox-app/llms/simbox-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simbox-app-llms.txt
- group: other
  href: https://artifacts.apis.io/simbox-app/hosts/simbox-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simbox-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/simbox-app/vendors/simbox-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simbox-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/simbox-app/authentication/simbox-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simbox-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simbox-app/security/simbox-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simbox-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/simbox-app/security/simbox-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simbox-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simbox.app
- group: docs
  title: ''
  type: Documentation
  url: https://simbox.app/docs/getting-started
created: '2026-12-23'
description: SimBox provides an Android‑based SMS gateway platform that lets businesses turn Android phones into programmable SMS hubs. Through a RESTful API and webhooks, users can send OTPs, alerts, and two‑way messages using SIMs they control, manage delivery via a dashboard, and scale from a free tier to paid plans. The service is offered by Secuno LLC and supports worldwide messaging with detailed analytics and compliance features.
image: https://simbox.app/og-image.png
json_schemas:
- name: Account
  property_count: 9
  slug: simbox-app-account
- name: Campaign
  property_count: 18
  slug: simbox-app-campaign
- name: Message
  property_count: 26
  slug: simbox-app-message
- name: Preferences
  property_count: 6
  slug: simbox-app-preferences
- name: Subscription
  property_count: 10
  slug: simbox-app-subscription
- name: Webhook
  property_count: 13
  slug: simbox-app-webhook
jsonld:
- class_count: 36
  name: Simbox App Context
  property_count: 140
  slug: simbox-app-context
layout: provider
modified: '2026-12-23'
name: SimBox
nav: Providers
network: true
overview: 'SimBox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Blacklist API, Campaigns API, and 8 more. Tagged areas include SMS, Android, Gateways, and Messaging.


  The SimBox catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SimBox''s developer surface includes authentication, documentation, and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: SimBox API Rules
  rule_count: 68
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 14
  slug: simbox-app-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 20.4
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 34.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.41
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 22.7
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: SimBox Authentication
  slug: simbox-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SimBox Domain Security
  slug: simbox-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SimBox Trust Center
  slug: simbox-app-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: simbox-app-account-overview
  slug: simbox-app-account-overview
  url: https://artifacts.apis.io/simbox-app/skills/simbox-app-account-overview.md
- name: simbox-app-create-and-test-webhook
  slug: simbox-app-create-and-test-webhook
  url: https://artifacts.apis.io/simbox-app/skills/simbox-app-create-and-test-webhook.md
- name: simbox-app-pair-device
  slug: simbox-app-pair-device
  url: https://artifacts.apis.io/simbox-app/skills/simbox-app-pair-device.md
- name: simbox-app-send-message
  slug: simbox-app-send-message
  url: https://artifacts.apis.io/simbox-app/skills/simbox-app-send-message.md
slug: simbox-app
tags:
- SMS
- Android
- Gateways
- Messaging
website: https://simbox.app
---
