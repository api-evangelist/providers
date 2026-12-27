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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: send0 Agentic Access
  operation_count: 38
  slug: send0-dev-agentic-access
  summary_line: 38 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.send0.dev
  baseurl_source: declared
  description: The API keys API from send0 — 2 operation(s) for api keys.
  name: send0 API keys API
  slug: send0-dev-api-keys-api
- baseURL: https://api.send0.dev
  baseurl_source: declared
  description: The Drafts API from send0 — 5 operation(s) for drafts.
  name: send0 Drafts API
  slug: send0-dev-drafts-api
- baseURL: https://api.send0.dev
  baseurl_source: declared
  description: The Events API from send0 — 1 operation(s) for events.
  name: send0 Events API
  slug: send0-dev-events-api
- baseURL: https://api.send0.dev
  baseurl_source: declared
  description: The Inboxes API from send0 — 2 operation(s) for inboxes.
  name: send0 Inboxes API
  slug: send0-dev-inboxes-api
- baseURL: https://api.send0.dev
  baseurl_source: declared
  description: The Messages API from send0 — 9 operation(s) for messages.
  name: send0 Messages API
  slug: send0-dev-messages-api
- baseURL: https://api.send0.dev
  baseurl_source: declared
  description: The Threads API from send0 — 2 operation(s) for threads.
  name: send0 Threads API
  slug: send0-dev-threads-api
- baseURL: https://api.send0.dev
  baseurl_source: declared
  description: The Usage API from send0 — 2 operation(s) for usage.
  name: send0 Usage API
  slug: send0-dev-usage-api
- baseURL: https://api.send0.dev
  baseurl_source: declared
  description: The Webhooks API from send0 — 6 operation(s) for webhooks.
  name: send0 Webhooks API
  slug: send0-dev-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Send0 Dev Webhooks
  slug: send0-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/send0-dev/capabilities/send0-dev-capability-edges.yml
  title: send0 Business Capability Map
  type: CapabilityMap
  url: capabilities/send0-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/send0-dev/agentic-access/send0-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/send0-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/send0-dev/rules/send0-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/send0-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/send0-dev/json-ld/send0-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/send0-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/send0-dev/vocabulary/send0-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/send0-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/send0-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/send0-dev/asyncapi/send0-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/send0-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/send0-dev/data-model/send0-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/send0-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/send0-dev/cli/send0-dev-cli.yml
  title: ''
  type: CLI
  url: cli/send0-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/send0-dev/conventions/send0-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/send0-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/send0-dev/conventions/send0-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/send0-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/send0-dev/errors/send0-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/send0-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/send0-dev/conformance/send0-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/send0-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/send0-dev/hosts/send0-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/send0-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/send0-dev/vendors/send0-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/send0-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/send0-dev/packages/send0-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/send0-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/send0-dev/packages/send0-dev-packages.yml
  title: ''
  type: Packages
  url: packages/send0-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://send0.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://send0.dev/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://send0.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/send0-dev/send0-v2/releases/tag/v0.2.0
- group: start
  title: ''
  type: GettingStarted
  url: https://send0.dev/docs/quickstart/typescript
- group: docs
  title: ''
  type: APIReference
  url: https://send0.dev/docs/reference/api
- group: auth
  href: https://artifacts.apis.io/send0-dev/authentication/send0-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/send0-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/send0-dev/security/send0-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/send0-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://send0.dev/
created: '2026-11-24'
description: Send0 provides an email infrastructure API designed for AI agents. It offers a simple, open‑source email API that can send, receive, and thread messages, with webhook support for every plan. Users can self‑host the service or use the cloud offering, enabling agents to obtain an email address with a single API call and integrate email handling into automated workflows.
image: https://send0.dev/og.png
json_schemas:
- name: DeletedInbox
  property_count: 15
  slug: send0-dev-deleted-inbox
- name: Draft
  property_count: 15
  slug: send0-dev-draft
- name: Inbox
  property_count: 14
  slug: send0-dev-inbox
- name: Message
  property_count: 27
  slug: send0-dev-message
- name: ThreadWithMessages
  property_count: 11
  slug: send0-dev-thread-with-messages
- name: Usage
  property_count: 5
  slug: send0-dev-usage
jsonld:
- class_count: 29
  name: Send0 Dev Context
  property_count: 86
  slug: send0-dev-context
layout: provider
modified: '2026-11-24'
name: send0
nav: Providers
network: true
overview: 'send0 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API keys API, Drafts API, Events API, and 5 more. Tagged areas include Email, Artificial Intelligence, Open Source, and Communications.


  The send0 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  send0''s developer surface includes CLI, documentation, changelog, getting-started guide, API reference, authentication, and 20 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: send0 API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 6
  slug: send0-dev-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.07
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 57.6
    discoverability: 57.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: send0 Authentication
  slug: send0-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: send0 Domain Security
  slug: send0-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: send0-dev-create-and-test-webhook
  slug: send0-dev-create-and-test-webhook
  url: https://artifacts.apis.io/send0-dev/skills/send0-dev-create-and-test-webhook.md
- name: send0-dev-create-inbox
  slug: send0-dev-create-inbox
  url: https://artifacts.apis.io/send0-dev/skills/send0-dev-create-inbox.md
- name: send0-dev-manage-api-keys
  slug: send0-dev-manage-api-keys
  url: https://artifacts.apis.io/send0-dev/skills/send0-dev-manage-api-keys.md
- name: send0-dev-send-and-list-messages
  slug: send0-dev-send-and-list-messages
  url: https://artifacts.apis.io/send0-dev/skills/send0-dev-send-and-list-messages.md
- name: send0-dev-send-draft
  slug: send0-dev-send-draft
  url: https://artifacts.apis.io/send0-dev/skills/send0-dev-send-draft.md
slug: send0-dev
tags:
- Email
- Artificial Intelligence
- Open Source
- Communications
website: https://send0.dev/
---
