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
  band: agent-native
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
    dry_run_mode: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 0
  name: Notifly Agentic Access
  operation_count: 126
  slug: notifly-io-agentic-access
  summary_line: 126 operations · 87 acting
api_count: 1
apis:
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: Agents are conversational assistants that receive inbound messages from connected channels and respond through a custom code bridge or a managed runtime provider.
  name: Notifly Agents API
  slug: notifly-io-agents-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: The Channel Connections API from Notifly — 2 operation(s) for channel connections.
  name: Notifly Channel Connections API
  slug: notifly-io-channel-connections-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: The Channel Endpoints API from Notifly — 2 operation(s) for channel endpoints.
  name: Notifly Channel Endpoints API
  slug: notifly-io-channel-endpoints-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: Contexts describe the tenant, workspace or app a notification belongs to. A context is identified by its type and id and can carry custom data that workflows read when they render.
  name: Notifly Contexts API
  slug: notifly-io-contexts-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: Environment variables hold named values and secrets that workflows read as env variables. Each variable has a separate value for every environment, and secret values are masked on read.
  name: Notifly Environment Variables API
  slug: notifly-io-environment-variables-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: Environments allow you to manage different stages of your application development lifecycle. Each environment has its own set of API keys and configurations, enabling you to separate development, stag
  name: Notifly Environments API
  slug: notifly-io-environments-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: Events represent a change in state of a subscriber. They are used to trigger workflows, and enable you to send notifications to subscribers based on their actions.
  name: Notifly Events API
  slug: notifly-io-events-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: With the help of the Integration Store, you can easily integrate your favorite delivery provider. During the runtime of the API, the Integrations Store is responsible for storing the configurations of
  name: Notifly Integrations API
  slug: notifly-io-integrations-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: Layouts are reusable wrappers for your email notifications.
  name: Notifly Layouts API
  slug: notifly-io-layouts-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: 'A message in Notifly represents a notification delivered to a recipient on a particular channel. Messages contain information about the request that triggered its delivery, a view of the data sent to '
  name: Notifly Messages API
  slug: notifly-io-messages-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: The Notifications API from Notifly — 2 operation(s) for notifications.
  name: Notifly Notifications API
  slug: notifly-io-notifications-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: A subscriber in Notifly represents someone who should receive a message. A subscriber's profile information contains important attributes about the subscriber that will be used in messages (name, emai
  name: Notifly Subscribers API
  slug: notifly-io-subscribers-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: Topics are a way to group subscribers together so that they can be notified of events at once. A topic is identified by a custom key. This can be helpful for things like sending out marketing emails o
  name: Notifly Topics API
  slug: notifly-io-topics-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: The Webhooks API from Notifly — 0 operation(s) for webhooks.
  name: Notifly Webhooks API
  slug: notifly-io-webhooks-api
- baseURL: https://api.notifly.io
  baseurl_source: declared
  description: All notifications are sent via a workflow. Each workflow acts as a container for the logic and blueprint that are associated with a type of notification in your system.
  name: Notifly Workflows API
  slug: notifly-io-workflows-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/notifly-io/capabilities/notifly-io-capability-edges.yml
  title: Notifly Business Capability Map
  type: CapabilityMap
  url: capabilities/notifly-io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/notifly-io/well-known/notifly-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/notifly-io-security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://notifly.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://notifly.io/docs/api-reference
- group: agent
  href: https://artifacts.apis.io/notifly-io/agentic-access/notifly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notifly-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/notifly-io/plans/notifly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notifly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/notifly-io/rules/notifly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/notifly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/notifly-io/json-ld/notifly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notifly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/notifly-io/vocabulary/notifly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notifly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/notifly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/notifly-io/data-model/notifly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notifly-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/notifly-io/conventions/notifly-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/notifly-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/notifly-io/conventions/notifly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notifly-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/notifly-io/security/notifly-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/notifly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/notifly-io/authentication/notifly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notifly-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/notifly-io/errors/notifly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/notifly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/notifly-io/conformance/notifly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notifly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notifly-io/llms/notifly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notifly-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/notifly-io/well-known/notifly-io-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/notifly-io-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/notifly-io/well-known/notifly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notifly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/notifly-io/hosts/notifly-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notifly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/notifly-io/vendors/notifly-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notifly-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.notifly.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://notifly.io/changelog
- group: auth
  href: https://artifacts.apis.io/notifly-io/security/notifly-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/notifly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/notifly-io/security/notifly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notifly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notifly.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://notifly.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://notifly.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://notifly.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://notifly.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notifly.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notifly.io/privacy
created: '2026-11-19'
description: Notifly provides a hosted notification infrastructure platform offering email, SMS, push, in‑app and chat notifications through a single API. It supports workflow automation, digest engines, and multi‑channel routing for product teams, with free tier limits of 10,000 events per month. Built on the open‑source Novu engine and operated by Devino, Notifly emphasizes security features like RBAC, MFA, and audit logs, and integrates with over 70 providers. The service includes a visual workflow editor, AI‑ready MCP server, and extensive SDKs, aiming to simplify notification delivery across channels.
image: https://notifly.io/opengraph-image
json_schemas:
- name: GenerateChatOauthUrlRequestDto
  property_count: 9
  slug: notifly-io-generate-chat-oauth-url-request-dto
- name: GetChannelEndpointResponseDto
  property_count: 11
  slug: notifly-io-get-channel-endpoint-response-dto
- name: IntegrationResponseDto
  property_count: 17
  slug: notifly-io-integration-response-dto
- name: MessageResponseDto
  property_count: 35
  slug: notifly-io-message-response-dto
- name: TriggerEventRequestDto
  property_count: 10
  slug: notifly-io-trigger-event-request-dto
- name: WorkflowResponseDto
  property_count: 24
  slug: notifly-io-workflow-response-dto
jsonld:
- class_count: 120
  name: Notifly Io Context
  property_count: 315
  slug: notifly-io-context
layout: provider
modified: '2026-11-19'
name: Notifly
nav: Providers
network: true
overview: 'Notifly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents API, Channel Connections API, Channel Endpoints API, and 12 more. Tagged areas include Notification, Messaging, Multi-Channel, and Software-as-a-Service.


  The Notifly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Notifly''s developer surface includes getting-started guide, API reference, authentication, changelog, documentation, pricing, support, and 26 more developer resources.'
plans:
- name: Notifly Plans Pricing
  plan_count: 4
  slug: notifly-io-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Notifly API Rules
  rule_count: 70
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 12
  slug: notifly-io-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.63
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Notifly Authentication
  slug: notifly-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Notifly Domain Security
  slug: notifly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Notifly Vulnerability Disclosure
  slug: notifly-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: notifly-io-create-and-retrieve-agent
  slug: notifly-io-create-and-retrieve-agent
  url: https://artifacts.apis.io/notifly-io/skills/notifly-io-create-and-retrieve-agent.md
- name: notifly-io-create-and-sync-workflow
  slug: notifly-io-create-and-sync-workflow
  url: https://artifacts.apis.io/notifly-io/skills/notifly-io-create-and-sync-workflow.md
- name: notifly-io-create-subscriber-and-set-preferences
  slug: notifly-io-create-subscriber-and-set-preferences
  url: https://artifacts.apis.io/notifly-io/skills/notifly-io-create-subscriber-and-set-preferences.md
- name: notifly-io-create-topic-with-subscriptions
  slug: notifly-io-create-topic-with-subscriptions
  url: https://artifacts.apis.io/notifly-io/skills/notifly-io-create-topic-with-subscriptions.md
- name: notifly-io-trigger-event
  slug: notifly-io-trigger-event
  url: https://artifacts.apis.io/notifly-io/skills/notifly-io-trigger-event.md
slug: notifly-io
tags:
- Notification
- Messaging
- Multi-Channel
- Software-as-a-Service
website: https://notifly.io/
---
