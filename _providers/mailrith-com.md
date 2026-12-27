---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: Mailrith Agentic Access
  operation_count: 117
  slug: mailrith-com-agentic-access
  summary_line: 117 operations · 55 acting
api_count: 1
apis:
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Run bounded aggregate delivery and engagement reports.
  name: Mailrith Analytics API
  slug: mailrith-com-analytics-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Create and manage automation definitions and lifecycle state.
  name: Mailrith Automations API
  slug: mailrith-com-automations-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Create, schedule, test, send, and inspect one-off broadcasts.
  name: Mailrith Broadcasts API
  slug: mailrith-com-broadcasts-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Read and manage the typed custom-field schema available to the authenticated workspace.
  name: Mailrith Custom Fields API
  slug: mailrith-com-custom-fields-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Inspect bounded workflow and delivery diagnostics.
  name: Mailrith Diagnostics API
  slug: mailrith-com-diagnostics-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Create and manage reusable email templates for the authenticated workspace.
  name: Mailrith Email Templates API
  slug: mailrith-com-email-templates-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Read and manage embeddable form definitions and presentation settings.
  name: Mailrith Forms API
  slug: mailrith-com-forms-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Create and inspect asynchronous subscriber import and export jobs.
  name: Mailrith Jobs API
  slug: mailrith-com-jobs-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Read and manage hosted landing pages, page definitions, and public URLs.
  name: Mailrith Landing Pages API
  slug: mailrith-com-landing-pages-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Create and manage magic links used in broadcasts, sequences, and automations.
  name: Mailrith Magic Links API
  slug: mailrith-com-magic-links-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Version metadata, discovery URLs, capability discovery, and the machine-readable OpenAPI document.
  name: Mailrith Platform API
  slug: mailrith-com-platform-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Read saved segments and preview dynamic segment definitions.
  name: Mailrith Segments API
  slug: mailrith-com-segments-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Read enabled sender names and email addresses without exposing provider credentials.
  name: Mailrith Sender Identities API
  slug: mailrith-com-sender-identities-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Create and manage email sequences, sequence status, and delivery configuration.
  name: Mailrith Sequences API
  slug: mailrith-com-sequences-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: The Starting Points API from Mailrith — 6 operation(s) for starting points.
  name: Mailrith Starting Points API
  slug: mailrith-com-starting-points-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Create or upsert subscribers and list subscriber records in a workspace.
  name: Mailrith Subscribers API
  slug: mailrith-com-subscribers-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Read and create subscriber tags used for targeting, automation, and imports.
  name: Mailrith Tags API
  slug: mailrith-com-tags-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: The Webhook Subscriptions API from Mailrith — 1 operation(s) for webhook subscriptions.
  name: Mailrith Webhook Subscriptions API
  slug: mailrith-com-webhook-subscriptions-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Create and manage outbound webhook subscriptions for Mailrith events and signed event delivery.
  name: Mailrith Webhooks API
  slug: mailrith-com-webhooks-api
- baseURL: https://api.mailrith.com
  baseurl_source: declared
  description: Read the current authenticated workspace profile and execution context.
  name: Mailrith Workspace API
  slug: mailrith-com-workspace-api
artifact_total: 35
asyncapis:
- description: ''
  name: Mailrith Com Webhooks
  slug: mailrith-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mailrith-com/capabilities/mailrith-com-capability-edges.yml
  title: Mailrith Business Capability Map
  type: CapabilityMap
  url: capabilities/mailrith-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailrith-com/agentic-access/mailrith-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailrith-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailrith-com/plans/mailrith-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailrith-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/rules/mailrith-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailrith-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/json-ld/mailrith-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailrith-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailrith-com/vocabulary/mailrith-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailrith-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/asyncapi/mailrith-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailrith-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/data-model/mailrith-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailrith-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/conventions/mailrith-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailrith-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/conventions/mailrith-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailrith-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailrith-com/authentication/mailrith-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailrith-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/lifecycle/mailrith-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailrith-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/errors/mailrith-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailrith-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailrith-com/conformance/mailrith-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailrith-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailrith-com/llms/mailrith-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailrith-com-llms.txt
- group: build
  href: https://artifacts.apis.io/mailrith-com/mcp/mailrith-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mailrith-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mailrith-com/mcp/mailrith-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailrith-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mailrith-com/well-known/mailrith-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailrith-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailrith-com/hosts/mailrith-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailrith-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailrith-com/vendors/mailrith-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailrith-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mailrith.com/security
- group: auth
  href: https://artifacts.apis.io/mailrith-com/security/mailrith-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailrith-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailrith-com/security/mailrith-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailrith-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailrith.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mailrith.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mailrith.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mailrith.com/developers/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://mailrith.com/developers/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://mailrith.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailrith.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailrith.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.mailrith.com
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mailrith.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mailrith.com/.well-known/skills/index.json
created: '2026-11-18'
description: Mailrith is an affordable email marketing automation platform that helps businesses grow their subscriber lists and engage customers through visual automations, AI‑generated content, and unlimited subscriber plans. It offers features such as unlimited subscribers, visual workflow builder, team management, and integrations, targeting marketers, agencies, and developers looking for cost‑effective email solutions.
image: https://mailrith.com/og/index.png
json_schemas:
- name: Broadcast
  property_count: 29
  slug: mailrith-com-broadcast
- name: BroadcastSendPreflight
  property_count: 16
  slug: mailrith-com-broadcast-send-preflight
- name: BroadcastSendProgress
  property_count: 23
  slug: mailrith-com-broadcast-send-progress
- name: BroadcastUpsertRequest
  property_count: 13
  slug: mailrith-com-broadcast-upsert-request
- name: Capabilities
  property_count: 12
  slug: mailrith-com-capabilities
- name: Sequence
  property_count: 26
  slug: mailrith-com-sequence
jsonld:
- class_count: 120
  name: Mailrith Com Context
  property_count: 451
  slug: mailrith-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.mailrith.com requiring an API key.
  name: Mailrith MCP Server
  slug: mailrith-com-mcp-yml
modified: '2026-11-18'
name: Mailrith
nav: Providers
network: true
overview: 'Mailrith publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Analytics API, Automations API, Broadcasts API, and 17 more. Tagged areas include Email Marketing, Automation, Software-as-a-Service, Marketing, and Platform.


  The Mailrith catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mailrith''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 28 more developer resources.'
plans:
- name: Mailrith Plans Pricing
  plan_count: 11
  slug: mailrith-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Mailrith API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 11
  slug: mailrith-com-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.59
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 16.7
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/mailrith-com/mailrith-com-2026-12-08T225810.png
security:
- kind: authentication
  name: Mailrith Authentication
  slug: mailrith-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mailrith Domain Security
  slug: mailrith-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mailrith Vulnerability Disclosure
  slug: mailrith-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: mailrith-com
tags:
- Email Marketing
- Automation
- Software-as-a-Service
- Marketing
- Platform
website: https://mailrith.com/
---
