---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 2
  name: Keiki Agentic Access
  operation_count: 47
  slug: keiki-agentic-access
  summary_line: 47 operations · 28 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://onkeiki.com
  baseurl_source: declared
  description: Use an enabled Keiki agent through the Anthropic Messages API shape.
  name: Keiki Anthropic compatibility API
  slug: keiki-anthropic-compatibility-api
- baseURL: https://onkeiki.com
  baseurl_source: declared
  description: The Developer API from Keiki, for developer.
  name: Keiki Developer API
  slug: keiki-developer-api
- baseURL: https://onkeiki.com
  baseurl_source: declared
  description: The Messaging API from Keiki, for messaging.
  name: Keiki Messaging API
  slug: keiki-messaging-api
- baseURL: https://onkeiki.com
  baseurl_source: declared
  description: Use an enabled Keiki agent as an OpenAI model.
  name: Keiki OpenAI compatibility API
  slug: keiki-openai-compatibility-api
- baseURL: https://onkeiki.com
  baseurl_source: declared
  description: The Partner deployments API from Keiki, for partner deployments.
  name: Keiki Partner deployments API
  slug: keiki-partner-deployments-api
- baseURL: https://onkeiki.com
  baseurl_source: declared
  description: The Skills API from Keiki, for skills.
  name: Keiki Skills API
  slug: keiki-skills-api
artifact_total: 25
asyncapis:
- description: ''
  name: Keiki Webhooks
  slug: keiki-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/keiki/agentic-access/keiki-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keiki-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/keiki/plans/keiki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keiki-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keiki/rules/keiki-rules.yml
  title: ''
  type: Spectral
  url: rules/keiki-rules.yml
- group: design
  href: https://artifacts.apis.io/keiki/json-ld/keiki-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keiki-context.jsonld
- group: design
  href: https://artifacts.apis.io/keiki/vocabulary/keiki-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keiki-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keiki/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keiki/asyncapi/keiki-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/keiki-webhooks.yml
- group: design
  href: https://artifacts.apis.io/keiki/data-model/keiki-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keiki-data-model.yml
- group: build
  href: https://artifacts.apis.io/keiki/cli/keiki-cli.yml
  title: ''
  type: CLI
  url: cli/keiki-cli.yml
- group: operate
  href: https://artifacts.apis.io/keiki/changelog/keiki-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keiki-changelog.yml
- group: design
  href: https://artifacts.apis.io/keiki/conventions/keiki-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/keiki-conventions.yml
- group: design
  href: https://artifacts.apis.io/keiki/conventions/keiki-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keiki-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://onkeiki.com/security
- group: auth
  href: https://artifacts.apis.io/keiki/authentication/keiki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keiki-authentication.yml
- group: design
  href: https://artifacts.apis.io/keiki/errors/keiki-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keiki-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keiki/conformance/keiki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keiki-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keiki/llms/keiki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keiki-llms.txt
- group: other
  href: https://artifacts.apis.io/keiki/a2a/keiki-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/keiki-a2a.yml
- group: agent
  href: https://artifacts.apis.io/keiki/well-known/keiki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keiki-well-known.yml
- group: other
  href: https://artifacts.apis.io/keiki/hosts/keiki-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keiki-hosts.yml
- group: other
  href: https://artifacts.apis.io/keiki/vendors/keiki-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keiki-vendors.yml
- group: build
  href: https://artifacts.apis.io/keiki/packages/keiki-packages.yml
  title: ''
  type: SDKs
  url: packages/keiki-packages.yml
- group: build
  href: https://artifacts.apis.io/keiki/packages/keiki-packages.yml
  title: ''
  type: Packages
  url: packages/keiki-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://onkeiki.com/security
- group: auth
  href: https://artifacts.apis.io/keiki/security/keiki-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keiki-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keiki/security/keiki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keiki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onkeiki.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://onkeiki.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://onkeiki.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://onkeiki.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://onkeiki.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://onkeiki.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onkeiki.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onkeiki.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://onkeiki.com/signup
- group: operate
  title: ''
  type: Support
  url: https://onkeiki.com/status
created: '2026-12-18'
description: Keiki provides an agent layer that integrates with iMessage and WhatsApp, enabling businesses to embed conversational agents directly into messaging apps. The platform supports building, deploying, and managing agents that can handle conversations, process payments via Apple Pay, and approve actions with Face ID, all within the chat thread. It aims to streamline customer interactions, automate workflows, and centralize team inboxes across popular messaging channels.
image: https://onkeiki.com/landing/og-home.jpg
json_schemas:
- name: AgentModel
  property_count: 5
  slug: keiki-agent-model
- name: AnthropicMessageRequest
  property_count: 8
  slug: keiki-anthropic-message-request
- name: AnthropicMessageResponse
  property_count: 7
  slug: keiki-anthropic-message-response
- name: AnthropicTokenCountRequest
  property_count: 3
  slug: keiki-anthropic-token-count-request
- name: ChatCompletionRequest
  property_count: 9
  slug: keiki-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: keiki-chat-completion-response
jsonld:
- class_count: 11
  name: Keiki Context
  property_count: 27
  slug: keiki-context
layout: provider
modified: '2026-12-18'
name: Keiki
nav: Providers
network: true
overview: 'Keiki publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Anthropic compatibility API, Developer API, Messaging API, and 3 more. Tagged areas include Messaging, Agents, Automation, Payments, and iOS.


  The Keiki catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Keiki''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: Keiki Plans Pricing
  plan_count: 4
  slug: keiki-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Keiki API Rules
  rule_count: 64
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 11
  slug: keiki-rules
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 19.5
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 63.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.8
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 77.3
    developer_ergonomics: 62.2
    discoverability: 83.9
    operational_transparency: 31.0
  previous_composite: 69.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Keiki Authentication
  slug: keiki-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Keiki Domain Security
  slug: keiki-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Keiki Trust Center
  slug: keiki-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 5
skills:
- name: keiki-create-get-delete-deployment
  slug: keiki-create-get-delete-deployment
  url: https://artifacts.apis.io/keiki/skills/keiki-create-get-delete-deployment.md
- name: keiki-invoke-agent-tool
  slug: keiki-invoke-agent-tool
  url: https://artifacts.apis.io/keiki/skills/keiki-invoke-agent-tool.md
- name: keiki-manage-developer-skill
  slug: keiki-manage-developer-skill
  url: https://artifacts.apis.io/keiki/skills/keiki-manage-developer-skill.md
- name: keiki-openai-chat-flow
  slug: keiki-openai-chat-flow
  url: https://artifacts.apis.io/keiki/skills/keiki-openai-chat-flow.md
- name: keiki-send-text-message
  slug: keiki-send-text-message
  url: https://artifacts.apis.io/keiki/skills/keiki-send-text-message.md
slug: keiki
tags:
- Messaging
- Agents
- Automation
- Payments
- iOS
website: https://onkeiki.com
---
