---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 121
  human_in_the_loop: 0
  name: Text In Church Agentic Access
  operation_count: 213
  slug: text-in-church-agentic-access
  summary_line: 213 operations · 121 acting
api_count: 1
apis:
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Your church account, its settings, custom variables, usage counts, and plan usage.
  name: Text In Church Account API
  slug: text-in-church-account-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: 'Billing-related information: billing history, invoices, overages, products, and upgrade options.'
  name: Text In Church Billing API
  slug: text-in-church-billing-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: 'Calling: calls, callers, caller teams, call hours, voicemail, and the digital receptionist.'
  name: Text In Church Calling API
  slug: text-in-church-calling-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Connect cards, questions, collections, and submissions.
  name: Text In Church Connect Cards API
  slug: text-in-church-connect-cards-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Text message conversations that ask people a series of questions, such as polls and sign-ups, and save their answers.
  name: Text In Church Data Capture API
  slug: text-in-church-data-capture-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Read-only lists of allowed values used by other endpoints.
  name: Text In Church Enum API
  slug: text-in-church-enum-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Groups and group membership.
  name: Text In Church Groups API
  slug: text-in-church-groups-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Integration sync logs and retries.
  name: Text In Church Integrations API
  slug: text-in-church-integrations-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Text and email messages, delivery receipts, conversation history, message content, message filters, and keywords.
  name: Text In Church Messaging API
  slug: text-in-church-messaging-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Video pages.
  name: Text In Church Pages API
  slug: text-in-church-pages-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Contacts (people), households, comments, custom fields, contact logs, external identifiers, opt-outs, tags, and people reports.
  name: Text In Church People API
  slug: text-in-church-people-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Phone numbers (connections) used to send and receive messages and calls.
  name: Text In Church Phone Numbers API
  slug: text-in-church-phone-numbers-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Tasks assigned to users and their subscribers.
  name: Text In Church Tasks API
  slug: text-in-church-tasks-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Files, media, link redirects, notifications, and categories.
  name: Text In Church Tools API
  slug: text-in-church-tools-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Users on the account, their permissions, access modules, and incoming email assignments.
  name: Text In Church Users API
  slug: text-in-church-users-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Webhook subscriptions, available events, and delivery logs.
  name: Text In Church Webhooks API
  slug: text-in-church-webhooks-api
- baseURL: https://api.textinchurch.com/API/1_0
  baseurl_source: declared
  description: Automated workflows, their steps, triggers, scheduled runs, and reports.
  name: Text In Church Workflows API
  slug: text-in-church-workflows-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/text-in-church/capabilities/text-in-church-capability-edges.yml
  title: Text In Church Business Capability Map
  type: CapabilityMap
  url: capabilities/text-in-church-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/text-in-church/agentic-access/text-in-church-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/text-in-church-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/text-in-church/rules/text-in-church-rules.yml
  title: ''
  type: Spectral
  url: rules/text-in-church-rules.yml
- group: design
  href: https://artifacts.apis.io/text-in-church/vocabulary/text-in-church-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/text-in-church-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/text-in-church/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/text-in-church/conventions/text-in-church-conventions.yml
  title: ''
  type: Conventions
  url: conventions/text-in-church-conventions.yml
- group: auth
  href: https://artifacts.apis.io/text-in-church/authentication/text-in-church-authentication.yml
  title: ''
  type: Authentication
  url: authentication/text-in-church-authentication.yml
- group: design
  href: https://artifacts.apis.io/text-in-church/conformance/text-in-church-conformance.yml
  title: ''
  type: Conformance
  url: conformance/text-in-church-conformance.yml
- group: agent
  href: https://artifacts.apis.io/text-in-church/llms/text-in-church-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/text-in-church-llms.txt
- group: auth
  href: https://artifacts.apis.io/text-in-church/well-known/text-in-church-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/text-in-church-help-security.txt
- group: auth
  href: https://artifacts.apis.io/text-in-church/well-known/text-in-church-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/text-in-church-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/text-in-church/well-known/text-in-church-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/text-in-church-well-known.yml
- group: other
  href: https://artifacts.apis.io/text-in-church/hosts/text-in-church-hosts.yml
  title: ''
  type: Hosts
  url: hosts/text-in-church-hosts.yml
- group: other
  href: https://artifacts.apis.io/text-in-church/vendors/text-in-church-vendors.yml
  title: ''
  type: Vendors
  url: vendors/text-in-church-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://textinchurch.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.textinchurch.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://textinchurch.com/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.textinchurch.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.textinchurch.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/textinchurch
- group: auth
  href: https://artifacts.apis.io/text-in-church/security/text-in-church-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/text-in-church-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://textinchurch.com/
- group: company
  title: ''
  type: Blog
  url: https://textinchurch.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://textinchurch.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://textinchurch.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.textinchurch.com/en/
created: '2026-11-16'
description: Text In Church provides a communication platform for churches, enabling two-way texting, automated workflows, digital connect cards, calling, video messaging, and integrations with tools like Planning Center and Zapier. It helps congregations engage members, automate follow‑up, and manage outreach across multiple campuses, offering free resources, support, and a blog for best practices.
image: https://pub-b43b088dbd7a47f59c5578470ec857d5.r2.dev/Text%20In%20Church%20Home%20page%20Thumbnail.png
layout: provider
modified: '2026-11-16'
name: Text In Church
nav: Providers
network: true
overview: 'Text In Church publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Billing API, Calling API, and 14 more. Tagged areas include Company, Communications, Church, Messaging, and Automation.


  The Text In Church catalog on APIs.io includes 1 Spectral governance ruleset.


  Text In Church''s developer surface includes authentication, API reference, getting-started guide, engineering blog, documentation, pricing, and 20 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Text In Church API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: text-in-church-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 54.8
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Text In Church Authentication
  slug: text-in-church-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Text In Church Domain Security
  slug: text-in-church-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: text-in-church-create-or-update-user
  slug: text-in-church-create-or-update-user
  url: https://artifacts.apis.io/text-in-church/skills/text-in-church-create-or-update-user.md
- name: text-in-church-get-account-usage
  slug: text-in-church-get-account-usage
  url: https://artifacts.apis.io/text-in-church/skills/text-in-church-get-account-usage.md
- name: text-in-church-manage-contact
  slug: text-in-church-manage-contact
  url: https://artifacts.apis.io/text-in-church/skills/text-in-church-manage-contact.md
- name: text-in-church-manage-webhook-subscriptions
  slug: text-in-church-manage-webhook-subscriptions
  url: https://artifacts.apis.io/text-in-church/skills/text-in-church-manage-webhook-subscriptions.md
- name: text-in-church-retry-integration-log
  slug: text-in-church-retry-integration-log
  url: https://artifacts.apis.io/text-in-church/skills/text-in-church-retry-integration-log.md
slug: text-in-church
tags:
- Company
- Communications
- Church
- Messaging
- Automation
website: https://textinchurch.com/
---
