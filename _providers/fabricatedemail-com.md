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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: fabricatedemail-com Agentic Access
  operation_count: 8
  slug: fabricatedemail-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.fabricatedemail.com
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated liveness.
  name: fabricatedemail-com Health API
  phrasing_intents:
  - id: health
    intent: Check the service liveness
    question: Is the service up right now?
  phrasing_ops: 1
  slug: fabricatedemail-com-health-api
- baseURL: https://api.fabricatedemail.com
  baseurl_source: declared
  description: The same operations as tools for an MCP client.
  name: fabricatedemail-com MCP API
  phrasing_intents:
  - id: mcp
    intent: Stream MCP tool calls over HTTP
    question: How do I call the create_address tool over MCP?
  phrasing_ops: 1
  slug: fabricatedemail-com-mcp-api
- baseURL: https://api.fabricatedemail.com
  baseurl_source: declared
  description: Reading stored mail, with a long poll that returns as soon as it lands.
  name: fabricatedemail-com Messages API
  phrasing_intents:
  - id: listMessages
    intent: Read a subscription's messages
    question: How do I read the text messages waiting in my subscription?
  - id: getMessage
    intent: Read one message from a subscription
    question: Can I read a single text message by its id?
  - id: extractFromMessage
    intent: Pull codes and links out of a message
    question: Can I pull the one-time codes and links out of a text message?
  phrasing_ops: 3
  slug: fabricatedemail-com-messages-api
- baseURL: https://api.fabricatedemail.com
  baseurl_source: declared
  description: The Subscriptions API from fabricatedemail-com — 2 operation(s) for subscriptions.
  name: fabricatedemail-com Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Register a new mailbox
    question: How do I get mail sent to a new address?
  - id: listSubscriptions
    intent: List my live subscriptions
    question: Which of my subscriptions are still live?
  - id: deleteSubscription
    intent: End a subscription early
    question: How do I stop a subscription and delete its stored messages?
  phrasing_ops: 3
  slug: fabricatedemail-com-subscriptions-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/fabricatedemail-com/capabilities/fabricatedemail-com-capability-edges.yml
  title: fabricatedemail-com Business Capability Map
  type: CapabilityMap
  url: capabilities/fabricatedemail-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fabricatedemail-com/agentic-access/fabricatedemail-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fabricatedemail-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fabricatedemail-com/plans/fabricatedemail-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fabricatedemail-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fabricatedemail-com/rules/fabricatedemail-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fabricatedemail-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fabricatedemail-com/json-ld/fabricatedemail-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fabricatedemail-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fabricatedemail-com/vocabulary/fabricatedemail-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fabricatedemail-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fabricatedemail-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fabricatedemail-com/data-model/fabricatedemail-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fabricatedemail-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fabricatedemail-com/authentication/fabricatedemail-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fabricatedemail-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fabricatedemail-com/lifecycle/fabricatedemail-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fabricatedemail-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fabricatedemail-com/errors/fabricatedemail-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fabricatedemail-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fabricatedemail-com/conformance/fabricatedemail-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fabricatedemail-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/fabricatedemail-com/mcp/fabricatedemail-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fabricatedemail-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fabricatedemail-com/mcp/fabricatedemail-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fabricatedemail-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/fabricatedemail-com/hosts/fabricatedemail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fabricatedemail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fabricatedemail-com/vendors/fabricatedemail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fabricatedemail-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fabricatedemail-com/security/fabricatedemail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabricatedemail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fabricatedemail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fabricatedemail.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://fabricatedemail.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://fabricatedemail.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://fabricatedemail.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://fabricatedemail.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fabricatedemail.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fabricatedemail.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:fabricatedemail-support@blackcurrantsecurity.com
- group: commercial
  href: https://artifacts.apis.io/fabricatedemail-com/terms/fabricatedemail-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fabricatedemail-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fabricatedemail-com/privacy/fabricatedemail-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fabricatedemail-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fabricatedemail-com/eligibility/fabricatedemail-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fabricatedemail-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fabricatedemail-com/data-license/fabricatedemail-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fabricatedemail-com-data-license.yml
created: '2026-10-30'
description: fabricatedemail-com provides a simple HTTP API that generates disposable email addresses for automated testing and CI pipelines. Developers can create temporary inboxes, receive inbound messages, and retrieve email content via straightforward endpoints, enabling reliable end‑to‑end test scenarios without managing real email accounts.
finops:
- has_sources: true
  method: derived
  name: fabricatedemail-com Finops
  primary_unit: subscription
  service_category: ''
  slug: fabricatedemail-com-finops
  template: false
image: https://fabricatedemail.com/og.png
json_schemas:
- name: Extraction
  property_count: 2
  slug: fabricatedemail-com-extraction
- name: Message
  property_count: 12
  slug: fabricatedemail-com-message
- name: SubscriptionCreate
  property_count: 2
  slug: fabricatedemail-com-subscription-create
- name: Subscription
  property_count: 4
  slug: fabricatedemail-com-subscription
jsonld:
- class_count: 6
  name: Fabricatedemail Com Context
  property_count: 20
  slug: fabricatedemail-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fabricatedemail.com.
  name: fabricatedemail-com MCP Server
  slug: fabricatedemail-com-mcp-yml
modified: '2026-10-30'
name: fabricatedemail-com
nav: Providers
network: true
overview: 'fabricatedemail-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, MCP API, Messages API, and 1 more. Tagged areas include Email, Disposable, Testing, Automation, and Services.


  The fabricatedemail-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  fabricatedemail-com''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: fabricatedemail-com Plans Pricing
  plan_count: 2
  slug: fabricatedemail-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: fabricatedemail-com Rate Limits
  slug: fabricatedemail-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: fabricatedemail-com API Rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 3
    warn: 1
  slug: fabricatedemail-com-rules
score:
  band: developing
  composite: 51.9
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
    base: 52.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.89
  coverage:
    artifact_dirs: 41
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 50.5
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/fabricatedemail-com/fabricatedemail-com-2026-11-03T131757.png
security:
- kind: authentication
  name: fabricatedemail-com Authentication
  slug: fabricatedemail-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: fabricatedemail-com Domain Security
  slug: fabricatedemail-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: email-verification
  slug: fabricatedemail-com-email-verification
  url: https://artifacts.apis.io/fabricatedemail-com/skills/fabricatedemail-com-email-verification.md
slug: fabricatedemail-com
tags:
- Email
- Disposable
- Testing
- Automation
- Services
website: https://fabricatedemail.com/
---
