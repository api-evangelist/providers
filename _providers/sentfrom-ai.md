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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Brightboard AI Ltd Agentic Access
  operation_count: 38
  slug: sentfrom-ai-agentic-access
  summary_line: 38 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: Agent bootstrap and human ownership claim status; signup requires the staged rollout to be enabled.
  name: Brightboard AI Ltd Account API
  slug: sentfrom-ai-account-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: The attachments API from Brightboard AI Ltd — 1 operation(s) for attachments.
  name: Brightboard AI Ltd Attachments API
  slug: sentfrom-ai-attachments-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: Custom sending domains
  name: Brightboard AI Ltd Domains API
  slug: sentfrom-ai-domains-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: The drafts API from Brightboard AI Ltd — 3 operation(s) for drafts.
  name: Brightboard AI Ltd Drafts API
  slug: sentfrom-ai-drafts-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: The inboxes API from Brightboard AI Ltd — 2 operation(s) for inboxes.
  name: Brightboard AI Ltd Inboxes API
  slug: sentfrom-ai-inboxes-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: The labels API from Brightboard AI Ltd — 4 operation(s) for labels.
  name: Brightboard AI Ltd Labels API
  slug: sentfrom-ai-labels-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: The lists API from Brightboard AI Ltd — 2 operation(s) for lists.
  name: Brightboard AI Ltd Lists API
  slug: sentfrom-ai-lists-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: The messages API from Brightboard AI Ltd — 4 operation(s) for messages.
  name: Brightboard AI Ltd Messages API
  slug: sentfrom-ai-messages-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: The threads API from Brightboard AI Ltd — 2 operation(s) for threads.
  name: Brightboard AI Ltd Threads API
  slug: sentfrom-ai-threads-api
- baseURL: https://api.sentfrom.ai/v1
  baseurl_source: declared
  description: The webhooks API from Brightboard AI Ltd — 2 operation(s) for webhooks.
  name: Brightboard AI Ltd Webhooks API
  slug: sentfrom-ai-webhooks-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/sentfrom-ai/capabilities/sentfrom-ai-capability-edges.yml
  title: Brightboard AI Ltd Business Capability Map
  type: CapabilityMap
  url: capabilities/sentfrom-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sentfrom-ai/agentic-access/sentfrom-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sentfrom-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sentfrom-ai/plans/sentfrom-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentfrom-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sentfrom-ai/rules/sentfrom-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sentfrom-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sentfrom-ai/json-ld/sentfrom-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sentfrom-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sentfrom-ai/vocabulary/sentfrom-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sentfrom-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sentfrom-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sentfrom-ai/data-model/sentfrom-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sentfrom-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/sentfrom-ai/conventions/sentfrom-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sentfrom-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sentfrom-ai/conventions/sentfrom-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sentfrom-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://sentfrom.ai/privacy
- group: auth
  href: https://artifacts.apis.io/sentfrom-ai/authentication/sentfrom-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sentfrom-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sentfrom-ai/errors/sentfrom-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sentfrom-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sentfrom-ai/conformance/sentfrom-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentfrom-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sentfrom-ai/llms/sentfrom-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentfrom-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sentfrom-ai/a2a/sentfrom-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sentfrom-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sentfrom-ai/mcp/sentfrom-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sentfrom-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sentfrom-ai/well-known/sentfrom-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sentfrom-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/sentfrom-ai/well-known/sentfrom-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sentfrom-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sentfrom-ai/hosts/sentfrom-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentfrom-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentfrom-ai/vendors/sentfrom-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sentfrom-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://console.sentfrom.ai/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sentfrom.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sentfrom.ai/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/sentfrom-ai/security/sentfrom-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sentfrom-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sentfrom-ai/security/sentfrom-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentfrom-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentfrom.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sentfrom.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://sentfrom.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://sentfrom.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sentfrom.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sentfrom.ai/terms
created: '2026-11-24'
description: Brightboard AI Ltd, trading as SentFromAI, provides email infrastructure for AI agents, offering real addressable inboxes, two‑way email, threading, attachments, and webhook/WebSocket events. It also supports SMS and iMessage in early access, with tiered pricing for developers and enterprises, and emphasizes privacy, security, and EU‑hosted options.
image: https://cdn.ploy.ai/aa22a67f-2ca8-43de-8501-72d4058a4f37/user/1131ba72-sentfromai-share.webp
json_schemas:
- name: AccountStatus
  property_count: 13
  slug: sentfrom-ai-account-status
- name: AgentSignupRequest
  property_count: 2
  slug: sentfrom-ai-agent-signup-request
- name: AgentSignupResponse
  property_count: 10
  slug: sentfrom-ai-agent-signup-response
- name: ClaimLink
  property_count: 2
  slug: sentfrom-ai-claim-link
- name: Domain
  property_count: 9
  slug: sentfrom-ai-domain
- name: SendMessage
  property_count: 11
  slug: sentfrom-ai-send-message
jsonld:
- class_count: 22
  name: Sentfrom Ai Context
  property_count: 73
  slug: sentfrom-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.sentfrom.ai.
  name: Brightboard AI Ltd MCP Server
  slug: sentfrom-ai-mcp-yml
modified: '2026-11-24'
name: Brightboard AI Ltd
nav: Providers
network: true
overview: 'Brightboard AI Ltd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Attachments API, Domains API, and 7 more. Tagged areas include Company, Email, Artificial Intelligence, Infrastructure, and Messaging.


  The Brightboard AI Ltd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Brightboard AI Ltd''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: Brightboard AI Ltd Plans Pricing
  plan_count: 4
  slug: sentfrom-ai-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Brightboard AI Ltd API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 4
  slug: sentfrom-ai-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.38
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Brightboard AI Ltd Authentication
  slug: sentfrom-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Brightboard AI Ltd Domain Security
  slug: sentfrom-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Brightboard AI Ltd Vulnerability Disclosure
  slug: sentfrom-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: sentfrom-ai-manage-inboxes
  slug: sentfrom-ai-manage-inboxes
  url: https://artifacts.apis.io/sentfrom-ai/skills/sentfrom-ai-manage-inboxes.md
- name: sentfrom-ai-manage-rules
  slug: sentfrom-ai-manage-rules
  url: https://artifacts.apis.io/sentfrom-ai/skills/sentfrom-ai-manage-rules.md
- name: sentfrom-ai-manage-webhooks
  slug: sentfrom-ai-manage-webhooks
  url: https://artifacts.apis.io/sentfrom-ai/skills/sentfrom-ai-manage-webhooks.md
- name: sentfrom-ai-send-and-reply-message
  slug: sentfrom-ai-send-and-reply-message
  url: https://artifacts.apis.io/sentfrom-ai/skills/sentfrom-ai-send-and-reply-message.md
slug: sentfrom-ai
tags:
- Company
- Email
- Artificial Intelligence
- Infrastructure
- Messaging
website: https://sentfrom.ai/
---
