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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: argus-town Agentic Access
  operation_count: 31
  slug: argus-town-agentic-access
  summary_line: 31 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.argus.town
  baseurl_source: declared
  description: The Alerts API from argus-town — 3 operation(s) for alerts.
  name: argus-town Alerts API
  phrasing_intents:
  - id: alert_rules_create
    intent: Create an alert rule
    question: How do I get an email when a connection crosses a threshold?
  - id: alert_rules_list
    intent: List alert rules
    question: Which alert rules are set up for my connections?
  - id: alert_rules_update
    intent: Update an alert rule
    question: Can I change the threshold of an existing alert rule?
  - id: alert_rules_delete
    intent: Delete an alert rule
    question: Can I delete an alert rule with an API key?
  - id: alert_firings_list
    intent: List alert firings
    question: When did my alert rules fire?
  phrasing_ops: 5
  slug: argus-town-alerts-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  description: The Connect links API from argus-town — 2 operation(s) for connect links.
  name: argus-town Connect links API
  phrasing_intents:
  - id: connect_links_create
    intent: Create a single-use link to connect a provider
    question: How do I give a user a link to paste their bank or email credentials?
  - id: connect_links_get
    intent: Check a connect link's status
    question: Has the user finished connecting their provider yet?
  phrasing_ops: 2
  slug: argus-town-connect-links-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  description: The Connections API from argus-town — 2 operation(s) for connections.
  name: argus-town Connections API
  phrasing_intents:
  - id: connections_list
    intent: List the project's connections
    question: Which providers is my project connected to, and what status are they in?
  - id: connections_create
    intent: Connect a provider
    question: How do I connect a new provider account so it starts syncing?
  - id: connections_get
    intent: Get a connection
    question: What is the current status and sync history of one connection?
  - id: connections_update
    intent: Relabel or rotate a connection's credential
    question: How do I rename a connection or rotate its credential?
  - id: connections_delete
    intent: Delete a connection
    question: How do I stop tracking a provider and delete its credential?
  phrasing_ops: 5
  slug: argus-town-connections-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  description: The Events API from argus-town — 2 operation(s) for events.
  name: argus-town Events API
  phrasing_intents:
  - id: events_create
    intent: Send events
    question: How do I send events from my source?
  - id: events_list
    intent: List events
    question: How do I see my project's call ledger?
  - id: events_validate
    intent: Validate events without sending them
    question: Can I check which events would be accepted before sending them?
  phrasing_ops: 3
  slug: argus-town-events-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  description: The Negotiated pricing API from argus-town — 1 operation(s) for negotiated pricing.
  name: argus-town Negotiated pricing API
  phrasing_intents:
  - id: negotiated_pricing_put
    intent: Set negotiated pricing
    question: How do I record the rates I negotiated with a provider?
  - id: negotiated_pricing_get
    intent: Get negotiated pricing for a provider
    question: What are my negotiated rates and plan with a provider?
  - id: negotiated_pricing_delete
    intent: Reset negotiated pricing
    question: How do I go back to list pricing for a provider?
  phrasing_ops: 3
  slug: argus-town-negotiated-pricing-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  description: The Project API from argus-town — 1 operation(s) for project.
  name: argus-town Project API
  phrasing_intents:
  - id: project_get
    intent: Get the project my API key belongs to
    question: Which project does my API key belong to?
  phrasing_ops: 1
  slug: argus-town-project-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  conformant_ops: 1
  description: The Providers API from argus-town — 2 operation(s) for providers.
  name: argus-town Providers API
  phrasing_intents:
  - id: providers_list
    intent: Browse the provider catalog
    question: Which AI providers does Argus support?
  - id: providers_get
    intent: Get a provider's plans and limits
    question: What plans and rate limits does a particular provider offer?
  phrasing_ops: 2
  slug: argus-town-providers-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  description: The Spend API from argus-town — 2 operation(s) for spend.
  name: argus-town Spend API
  phrasing_intents:
  - id: summary_get
    intent: Get a spend summary for the project
    question: How much has my project spent so far this month, and what is projected to run out?
  - id: spend_get
    intent: Get daily spend over time
    question: How has my project's spend trended day by day?
  phrasing_ops: 2
  slug: argus-town-spend-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  conformant_ops: 2
  description: The Start API from argus-town — 5 operation(s) for start.
  name: argus-town Start API
  phrasing_intents:
  - id: index_get
    intent: Open the Argus API index
    question: Where is the entry point to the Argus API?
  - id: device_code
    intent: Start device login for an agent
    question: How does an agent without credentials get access to a project?
  - id: device_token
    intent: Poll for device login approval
    question: Has the human approved my device login request?
  - id: openapi_get
    intent: Get the OpenAPI document
    question: Where is the OpenAPI 3.1 document for the Argus API?
  - id: errors_list
    intent: List the error catalog
    question: Which error codes does the API return?
  phrasing_ops: 5
  slug: argus-town-start-api
- baseURL: https://api.argus.town
  baseurl_source: declared
  description: The Syncs API from argus-town — 2 operation(s) for syncs.
  name: argus-town Syncs API
  phrasing_intents:
  - id: syncs_create
    intent: Refresh a connection's balances and usage
    question: How do I force a connection to refresh its balances and usage right now?
  - id: syncs_list
    intent: List refreshes for a connection
    question: What refreshes have been run for a connection?
  - id: syncs_get
    intent: Get a refresh or scheduled run
    question: What state is a particular refresh in?
  phrasing_ops: 3
  slug: argus-town-syncs-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/argus-town/capabilities/argus-town-capability-edges.yml
  title: argus-town Business Capability Map
  type: CapabilityMap
  url: capabilities/argus-town-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/argus-town/agentic-access/argus-town-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/argus-town-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/argus-town/plans/argus-town-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/argus-town-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/argus-town/rules/argus-town-rules.yml
  title: ''
  type: Spectral
  url: rules/argus-town-rules.yml
- group: design
  href: https://artifacts.apis.io/argus-town/json-ld/argus-town-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/argus-town-context.jsonld
- group: design
  href: https://artifacts.apis.io/argus-town/vocabulary/argus-town-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/argus-town-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/argus-town/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/argus-town/data-model/argus-town-data-model.yml
  title: ''
  type: DataModel
  url: data-model/argus-town-data-model.yml
- group: operate
  href: https://artifacts.apis.io/argus-town/changelog/argus-town-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/argus-town-changelog.yml
- group: auth
  href: https://artifacts.apis.io/argus-town/authentication/argus-town-authentication.yml
  title: ''
  type: Authentication
  url: authentication/argus-town-authentication.yml
- group: design
  href: https://artifacts.apis.io/argus-town/errors/argus-town-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/argus-town-problem-types.yml
- group: design
  href: https://artifacts.apis.io/argus-town/conformance/argus-town-conformance.yml
  title: ''
  type: Conformance
  url: conformance/argus-town-conformance.yml
- group: agent
  href: https://artifacts.apis.io/argus-town/llms/argus-town-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/argus-town-llms.txt
- group: build
  href: https://artifacts.apis.io/argus-town/mcp/argus-town-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/argus-town-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/argus-town/mcp/argus-town-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/argus-town-mcp.yml
- group: other
  href: https://artifacts.apis.io/argus-town/hosts/argus-town-hosts.yml
  title: ''
  type: Hosts
  url: hosts/argus-town-hosts.yml
- group: other
  href: https://artifacts.apis.io/argus-town/vendors/argus-town-vendors.yml
  title: ''
  type: Vendors
  url: vendors/argus-town-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://argus.town/changelog
- group: auth
  href: https://artifacts.apis.io/argus-town/security/argus-town-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argus-town-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://argus.town/
- group: docs
  title: ''
  type: Documentation
  url: https://argus.town/docs
- group: docs
  title: ''
  type: APIReference
  url: https://argus.town/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://argus.town/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://argus.town/pricing
- group: start
  title: ''
  type: SignUp
  url: https://argus.town/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://argus.town/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://argus.town/privacy
- group: commercial
  href: https://artifacts.apis.io/argus-town/terms/argus-town-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/argus-town-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/argus-town/privacy/argus-town-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/argus-town-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/argus-town/eligibility/argus-town-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/argus-town-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/argus-town/data-license/argus-town-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/argus-town-data-license.yml
created: '2026-10-30'
description: Argus lets your coding agent track API spend while you build. Over MCP it can check what a run costs, catch a loop burning credits, and see a provider running dry. You get one place for every metered API's balance, spend and runway, with alerts before one hits zero. The service offers free tier up to $1,000 monthly tracked spend and integrates with major LLM providers.
finops:
- has_sources: true
  method: derived
  name: argus-town Finops
  primary_unit: subscription
  service_category: ''
  slug: argus-town-finops
  template: false
image: https://argus.town/opengraph-image.png?opengraph-image.05k6i4pd2ol6_.png
json_schemas:
- name: AlertFiringList
  property_count: 4
  slug: argus-town-alert-firing-list
- name: AlertRuleCreateBody
  property_count: 4
  slug: argus-town-alert-rule-create-body
- name: AlertRuleList
  property_count: 4
  slug: argus-town-alert-rule-list
- name: AlertRule
  property_count: 9
  slug: argus-town-alert-rule
- name: AlertRuleUpdateBody
  property_count: 4
  slug: argus-town-alert-rule-update-body
- name: ApiIndex
  property_count: 7
  slug: argus-town-api-index
- name: ConnectLink
  property_count: 10
  slug: argus-town-connect-link
- name: Connection
  property_count: 19
  slug: argus-town-connection
- name: EventBatch
  property_count: 9
  slug: argus-town-event-batch
- name: EventInput
  property_count: 24
  slug: argus-town-event-input
- name: EventValidation
  property_count: 9
  slug: argus-town-event-validation
- name: NegotiatedPricingBody
  property_count: 2
  slug: argus-town-negotiated-pricing-body
- name: NegotiatedPricing
  property_count: 6
  slug: argus-town-negotiated-pricing
- name: Project
  property_count: 8
  slug: argus-town-project
- name: ProviderList
  property_count: 4
  slug: argus-town-provider-list
- name: Provider
  property_count: 7
  slug: argus-town-provider
- name: SyncList
  property_count: 4
  slug: argus-town-sync-list
- name: Sync
  property_count: 8
  slug: argus-town-sync
jsonld:
- class_count: 54
  name: Argus Town Context
  property_count: 177
  slug: argus-town-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.argus.town.
  name: argus-town MCP Server
  slug: argus-town-mcp-yml
modified: '2026-10-30'
name: argus-town
nav: Providers
network: true
overview: 'argus-town publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Alerts API, Connect links API, Connections API, and 7 more. Tagged areas include Company, API Monitoring, Cost Management, Developer Tools, and MCP.


  The argus-town catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  argus-town''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 24 more developer resources.'
plans:
- name: argus-town Plans Pricing
  plan_count: 3
  slug: argus-town-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: argus-town Rate Limits
  slug: argus-town-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: argus-town API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: argus-town-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 55.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.68
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 14.3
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
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/argus-town/argus-town-2026-11-03T121119.png
security:
- kind: authentication
  name: argus-town Authentication
  slug: argus-town-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: argus-town Domain Security
  slug: argus-town-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: list-providers
  slug: argus-town-list-providers
  url: https://artifacts.apis.io/argus-town/skills/argus-town-list-providers.md
slug: argus-town
tags:
- Company
- API Monitoring
- Cost Management
- Developer Tools
- MCP
website: https://argus.town/
---
