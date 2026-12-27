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
  - sandbox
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: prro-cloud Agentic Access
  operation_count: 22
  slug: prro-cloud-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- baseURL: https://prro.cloud/api
  baseurl_source: declared
  description: The billing API from prro-cloud — 2 operation(s) for billing.
  name: prro-cloud Billing API
  phrasing_intents:
  - id: billingUsage
    intent: Check prepaid balance and billing usage
    question: How much of my prepaid balance is left?
  - id: listInvoices
    intent: List my client invoices
    question: Where can I see the invoices for my billing periods?
  phrasing_ops: 2
  slug: prro-cloud-billing-api
- baseURL: https://prro.cloud/api
  baseurl_source: declared
  description: The fiscal API from prro-cloud — 11 operation(s) for fiscal.
  name: prro-cloud Fiscal API
  phrasing_intents:
  - id: createReceipt
    intent: Register a fiscal receipt
    question: How do I register a sale receipt and send it to the tax authority?
  - id: getTask
    intent: Check a fiscal task
    question: Has my fiscal check been accepted by the tax authority?
  - id: listCashRegistersForToken
    intent: List cash registers
    question: Which cash registers can my token access?
  - id: getCashRegisterState
    intent: Get a cash register's state
    question: Is my cash register online and ready?
  - id: openShift
    intent: Open a cash register shift
    question: How do I start a new shift on a cash register?
  - id: closeShift
    intent: Close the current shift
    question: How do I close the current shift and generate a Z-report?
  - id: closeOfflineSession
    intent: Send and close an offline session
    question: How do I send an offline session's receipts to the tax authority right away?
  - id: retryOfflineSubmission
    intent: Retry sending an offline session
    question: My offline session was rejected; how do I try sending it again?
  phrasing_ops: 11
  slug: prro-cloud-fiscal-api
- baseURL: https://prro.cloud/api
  baseurl_source: declared
  description: The system API from prro-cloud — 3 operation(s) for system.
  name: prro-cloud System API
  phrasing_intents:
  - id: getVersion
    intent: Get the service build version
    question: Which build version of the fiscalization service is running?
  - id: whoami
    intent: Check which client and permissions a token has
    question: Which client account does my machine token belong to?
  - id: systemDPSStatus
    intent: Check the fiscal service's mode
    question: Is the fiscal service online or offline right now?
  phrasing_ops: 3
  slug: prro-cloud-system-api
- baseURL: https://prro.cloud/api
  baseurl_source: declared
  description: The webhooks API from prro-cloud — 4 operation(s) for webhooks.
  name: prro-cloud Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhooks
    question: Which webhooks have I registered for event delivery?
  - id: createWebhook
    intent: Register a webhook for events
    question: How do I get event notifications sent to my server?
  - id: updateWebhook
    intent: Change a webhook's URL, events or status
    question: Can I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop event notifications going to a webhook?
  - id: listWebhookDeliveries
    intent: List a webhook's delivery history
    question: Did my webhook receive a particular event?
  - id: replayWebhookDelivery
    intent: Retry a failed webhook delivery
    question: My webhook failed to receive an event, can I retry it?
  phrasing_ops: 6
  slug: prro-cloud-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Prro Cloud Webhooks
  slug: prro-cloud-webhooks
common:
- group: other
  href: https://artifacts.apis.io/prro-cloud/capabilities/prro-cloud-capability-edges.yml
  title: prro-cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/prro-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prro-cloud/agentic-access/prro-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prro-cloud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/prro-cloud/rules/prro-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/prro-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/prro-cloud/json-ld/prro-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prro-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/prro-cloud/vocabulary/prro-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prro-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prro-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prro-cloud/asyncapi/prro-cloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prro-cloud-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prro-cloud/data-model/prro-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prro-cloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/prro-cloud/changelog/prro-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prro-cloud-changelog.yml
- group: auth
  href: https://artifacts.apis.io/prro-cloud/authentication/prro-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prro-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/prro-cloud/errors/prro-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prro-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prro-cloud/conformance/prro-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prro-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prro-cloud/llms/prro-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prro-cloud-llms.txt
- group: build
  href: https://artifacts.apis.io/prro-cloud/mcp/prro-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/prro-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/prro-cloud/mcp/prro-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prro-cloud-mcp.yml
- group: other
  href: https://artifacts.apis.io/prro-cloud/hosts/prro-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prro-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/prro-cloud/packages/prro-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/prro-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/prro-cloud/packages/prro-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/prro-cloud-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/prro-cloud/prro-mcp/releases
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.prro.cloud</code
- group: auth
  href: https://artifacts.apis.io/prro-cloud/security/prro-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prro-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prro.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://prro.cloud/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://prro.cloud/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://prro.cloud/docs/
- group: operate
  title: ''
  type: Support
  url: mailto:info@prro.cloud
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prro-cloud
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prro.cloud/privacy/
- group: start
  href: https://app.prro.cloud/
  title: ''
  type: SignUp
  url: https://app.prro.cloud/?utm_source=prro.cloud&utm_medium=landing&utm_content=header
- group: other
  href: https://artifacts.apis.io/prro-cloud/privacy/prro-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prro-cloud-privacy-policy.yml
created: '2026-10-31'
description: 'Програмний РРО з оплатою за чек: фіскалізація через API або каса в браузері на комп''ютері чи телефоні. Зміни, КЕП і ДПС — на нас. 0,15 грн за чек. Як підключити програмний РРО: інструкція касира, довідник REST API, бібліотеки для Go і PHP та MCP-сервер для ШІ-асистентів.'
image: https://prro.cloud/og.png
json_schemas:
- name: BillingUsage
  property_count: 7
  slug: prro-cloud-billing-usage
- name: CashRegisterListItem
  property_count: 8
  slug: prro-cloud-cash-register-list-item
- name: CashRegisterState
  property_count: 15
  slug: prro-cloud-cash-register-state
- name: DPSPulse
  property_count: 9
  slug: prro-cloud-dpspulse
- name: Invoice
  property_count: 7
  slug: prro-cloud-invoice
- name: Task
  property_count: 8
  slug: prro-cloud-task
- name: WebhookDelivery
  property_count: 11
  slug: prro-cloud-webhook-delivery
- name: WebhookEvent
  property_count: 0
  slug: prro-cloud-webhook-event
jsonld:
- class_count: 37
  name: Prro Cloud Context
  property_count: 166
  slug: prro-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.prro.cloud requiring an API key.
  name: prro-cloud MCP Server
  slug: prro-cloud-mcp-yml
modified: '2026-10-31'
name: prro-cloud
nav: Providers
network: true
overview: 'prro-cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing API, Fiscal API, System API, and 1 more. Tagged areas include Company, Payments, Fiscal, and Ukraine.


  The prro-cloud catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  prro-cloud''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, signup flow, and 23 more developer resources.'
plans:
- name: prro-cloud Plans Pricing
  plan_count: 0
  slug: prro-cloud-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: prro-cloud Rate Limits
  slug: prro-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: prro-cloud API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: prro-cloud-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 19.5
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.06
  coverage:
    artifact_dirs: 38
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 62.1
    discoverability: 66.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prro-cloud/prro-cloud-2026-11-03T141658.png
security:
- kind: authentication
  name: prro-cloud Authentication
  slug: prro-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: prro-cloud Domain Security
  slug: prro-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: prro-cloud
tags:
- Company
- Payments
- Fiscal
- Ukraine
website: https://prro.cloud/
---
