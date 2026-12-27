---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: 9bot Agentic Access
  operation_count: 6
  slug: 9bot-com-br-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.9bot.com.br
  baseurl_source: declared
  conformant_ops: 4
  description: Public MCP, OAuth, and registry metadata.
  name: 9bot Discovery API
  slug: 9bot-com-br-discovery-api
- baseURL: https://mcp.9bot.com.br
  baseurl_source: declared
  description: Public service health information.
  name: 9bot Health API
  slug: 9bot-com-br-health-api
- baseURL: https://mcp.9bot.com.br
  baseurl_source: declared
  description: OAuth-protected Model Context Protocol transport.
  name: 9bot MCP API
  slug: 9bot-com-br-mcp-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/9bot-com-br/capabilities/9bot-com-br-capability-edges.yml
  title: 9bot Business Capability Map
  type: CapabilityMap
  url: capabilities/9bot-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/9bot-com-br/agentic-access/9bot-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/9bot-com-br-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/9bot-com-br/plans/9bot-com-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/9bot-com-br-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/9bot-com-br/rules/9bot-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/9bot-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/9bot-com-br/json-ld/9bot-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/9bot-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/9bot-com-br/vocabulary/9bot-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/9bot-com-br-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/9bot-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/9bot-com-br/data-model/9bot-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/9bot-com-br-data-model.yml
- group: operate
  href: https://artifacts.apis.io/9bot-com-br/changelog/9bot-com-br-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/9bot-com-br-changelog.yml
- group: design
  href: https://artifacts.apis.io/9bot-com-br/conventions/9bot-com-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/9bot-com-br-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://9bot.com.br/en/bot-policy/
- group: auth
  href: https://artifacts.apis.io/9bot-com-br/authentication/9bot-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/9bot-com-br-authentication.yml
- group: auth
  href: https://artifacts.apis.io/9bot-com-br/scopes/9bot-com-br-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/9bot-com-br-scopes.yml
- group: design
  href: https://artifacts.apis.io/9bot-com-br/lifecycle/9bot-com-br-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/9bot-com-br-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/9bot-com-br/errors/9bot-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/9bot-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/9bot-com-br/conformance/9bot-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/9bot-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/9bot-com-br/llms/9bot-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/9bot-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/9bot-com-br/a2a/9bot-com-br-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/9bot-com-br-a2a.yml
- group: auth
  href: https://artifacts.apis.io/9bot-com-br/well-known/9bot-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/9bot-com-br-security.txt
- group: agent
  href: https://artifacts.apis.io/9bot-com-br/well-known/9bot-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/9bot-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/9bot-com-br/hosts/9bot-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/9bot-com-br-hosts.yml
- group: auth
  href: https://artifacts.apis.io/9bot-com-br/security/9bot-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/9bot-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/9bot-com-br/security/9bot-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/9bot-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://9bot.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://9bot.com.br/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://9bot.com.br/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://9bot.com.br/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://9bot.com.br/en/start-now/
- group: company
  title: ''
  type: Blog
  url: https://9bot.com.br/en/articles/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://9bot.com.br/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://9bot.com.br/en/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://9bot.com.br/en/start-now/
- group: commercial
  href: https://artifacts.apis.io/9bot-com-br/terms/9bot-com-br-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/9bot-com-br-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/9bot-com-br/privacy/9bot-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/9bot-com-br-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/9bot-com-br/eligibility/9bot-com-br-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/9bot-com-br-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/9bot-com-br/data-license/9bot-com-br-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/9bot-com-br-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://9bot.com.br/.well-known/agent-skills/index.json
created: '2026-10-31'
description: 9bot provides a platform to automate WhatsApp group management, enabling scheduled messages, alerts, integrations, moderation, and reporting through a programmable API. It empowers businesses and communities to streamline communications, connect AI assistants, and integrate external systems, delivering a unified control panel for WhatsApp operations.
finops:
- has_sources: true
  method: derived
  name: 9bot Finops
  primary_unit: subscription
  service_category: ''
  slug: 9bot-com-br-finops
  template: false
image: https://9bot.com.br/wp-content/uploads/2025/11/logo-9bot2.png.webp
json_schemas:
- name: HealthResponse
  property_count: 4
  slug: 9bot-com-br-health-response
- name: JsonRpcClientPayload
  property_count: 0
  slug: 9bot-com-br-json-rpc-client-payload
- name: McpMetadata
  property_count: 6
  slug: 9bot-com-br-mcp-metadata
- name: McpServerManifest
  property_count: 7
  slug: 9bot-com-br-mcp-server-manifest
- name: OAuthAuthorizationServerMetadata
  property_count: 8
  slug: 9bot-com-br-oauth-authorization-server-metadata
- name: OAuthProtectedResourceMetadata
  property_count: 5
  slug: 9bot-com-br-oauth-protected-resource-metadata
jsonld:
- class_count: 11
  name: 9Bot Com Br Context
  property_count: 34
  slug: 9bot-com-br-context
layout: provider
modified: '2026-10-31'
name: 9bot
nav: Providers
network: true
overview: '9bot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, Health API, and MCP API. Tagged areas include WhatsApp, Automation, Bot, Messaging, and Integration.


  The 9bot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  9bot''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 30 more developer resources.'
plans:
- name: 9bot Plans Pricing
  plan_count: 2
  slug: 9bot-com-br-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: 9bot Rate Limits
  slug: 9bot-com-br-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: 9bot API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: 9bot-com-br-rules
scopes:
- name: 9bot Scopes
  scope_count: 2
  slug: 9bot-com-br-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.09
  coverage:
    artifact_dirs: 40
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 57.4
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/9bot-com-br/9bot-com-br-2026-12-08T090730.png
security:
- kind: authentication
  name: 9bot Authentication
  slug: 9bot-com-br-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: 9bot Domain Security
  slug: 9bot-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 9bot Vulnerability Disclosure
  slug: 9bot-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-mcp-health
  slug: 9bot-com-br-get-mcp-health
  url: https://artifacts.apis.io/9bot-com-br/skills/9bot-com-br-get-mcp-health.md
slug: 9bot-com-br
tags:
- WhatsApp
- Automation
- Bot
- Messaging
- Integration
website: https://9bot.com.br/
---
