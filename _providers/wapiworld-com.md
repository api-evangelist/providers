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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: wapiworld-com Agentic Access
  operation_count: 14
  slug: wapiworld-com-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.wapiworld.com
  baseurl_source: declared
  description: The Instances API from wapiworld-com — 4 operation(s) for instances.
  name: wapiworld-com Instances API
  slug: wapiworld-com-instances-api
- baseURL: https://api.wapiworld.com
  baseurl_source: declared
  description: The Messages API from wapiworld-com — 1 operation(s) for messages.
  name: wapiworld-com Messages API
  slug: wapiworld-com-messages-api
- baseURL: https://api.wapiworld.com
  baseurl_source: declared
  description: The Projects API from wapiworld-com — 2 operation(s) for projects.
  name: wapiworld-com Projects API
  slug: wapiworld-com-projects-api
- baseURL: https://api.wapiworld.com
  baseurl_source: declared
  description: The Webhook subscriptions API from wapiworld-com — 2 operation(s) for webhook subscriptions.
  name: wapiworld-com Webhook subscriptions API
  slug: wapiworld-com-webhook-subscriptions-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/wapiworld-com/capabilities/wapiworld-com-capability-edges.yml
  title: wapiworld-com Business Capability Map
  type: CapabilityMap
  url: capabilities/wapiworld-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wapiworld-com/agentic-access/wapiworld-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wapiworld-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wapiworld-com/rules/wapiworld-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wapiworld-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wapiworld-com/json-ld/wapiworld-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wapiworld-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wapiworld-com/vocabulary/wapiworld-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wapiworld-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wapiworld-com/data-model/wapiworld-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wapiworld-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wapiworld-com/conventions/wapiworld-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wapiworld-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/wapiworld-com/conventions/wapiworld-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wapiworld-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/wapiworld-com/errors/wapiworld-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wapiworld-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wapiworld-com/conformance/wapiworld-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wapiworld-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wapiworld-com/llms/wapiworld-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wapiworld-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wapiworld-com/well-known/wapiworld-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wapiworld-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wapiworld-com/hosts/wapiworld-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wapiworld-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wapiworld-com/vendors/wapiworld-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wapiworld-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.wapiworld.com/login
- group: auth
  href: https://artifacts.apis.io/wapiworld-com/authentication/wapiworld-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wapiworld-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wapiworld-com/security/wapiworld-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wapiworld-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wapiworld.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.wapiworld.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wapiworld.com/docs/en/
- group: docs
  title: ''
  type: APIReference
  url: https://www.wapiworld.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wapiworld.com/docs/en/#getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.wapiworld.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.wapiworld.com/blog/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wapiworld
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wapiworld.com/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wapiworld.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wapiworld.com/en/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/wapiworld/workspace
- group: commercial
  href: https://artifacts.apis.io/wapiworld-com/terms/wapiworld-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wapiworld-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wapiworld-com/privacy/wapiworld-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wapiworld-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wapiworld-com/eligibility/wapiworld-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wapiworld-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wapiworld-com/ai-preferences/wapiworld-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wapiworld-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wapiworld-com/data-license/wapiworld-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wapiworld-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wapiworld/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wapiworld/claude-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://wapiworld.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://wapiworld.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.wapiworld.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.wapiworld.com/.well-known/skills/index.json
created: '2026-10-31'
description: Wapiworld provides a WhatsApp API platform for developers, enabling project‑scoped integrations to send and receive messages through a REST API, CLI, or OAuth‑protected MCP. The service includes webhook event handling, explicit message confirmation, and safety boundaries that protect API keys, token data, and message content. Documentation covers REST endpoints, authentication, pricing, and developer guides, while the public npm package and open source CLI facilitate easy integration. Wapiworld emphasizes data safety, compliance, and reliable messaging workflows for businesses and developers.
image: https://www.imagelato.com/images/favicon-cron-10ee1248.svg
json_schemas:
- name: IdempotentSendResult
  property_count: 2
  slug: wapiworld-com-idempotent-send-result
- name: InstanceActionResult
  property_count: 0
  slug: wapiworld-com-instance-action-result
- name: Instance
  property_count: 6
  slug: wapiworld-com-instance
- name: Project
  property_count: 5
  slug: wapiworld-com-project
- name: RecordedMessage
  property_count: 7
  slug: wapiworld-com-recorded-message
- name: WebhookSubscription
  property_count: 8
  slug: wapiworld-com-webhook-subscription
jsonld:
- class_count: 7
  name: Wapiworld Com Context
  property_count: 20
  slug: wapiworld-com-context
layout: provider
modified: '2026-10-31'
name: wapiworld-com
nav: Providers
network: true
overview: 'wapiworld-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Instances API, Messages API, Projects API, and 1 more. Tagged areas include Messaging, WhatsApp, Developer Platform, and Communications.


  The wapiworld-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  wapiworld-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: wapiworld-com API Rules
  rule_count: 14
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 0
  slug: wapiworld-com-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.03
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 19.7
    contract_quality: 69.1
    developer_ergonomics: 64.4
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: wapiworld-com Authentication
  slug: wapiworld-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: wapiworld-com Domain Security
  slug: wapiworld-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wapiworld-com
tags:
- Messaging
- WhatsApp
- Developer Platform
- Communications
website: https://www.wapiworld.com/
---
