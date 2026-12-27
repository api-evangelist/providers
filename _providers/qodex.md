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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API testing platform allowing import of OpenAPI specs and automated testing of APIs.
  name: Qodex API
  slug: qodex-api-2
- baseURL: https://agents.qodex.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'QodexAI API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-10-21); not the provider''s own document.'
  name: QodexAI API
  slug: qodex-api
artifact_total: 15
asyncapis:
- description: ''
  name: Qodex Webhooks
  slug: qodex-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/qodex/plans/qodex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qodex-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qodex/rules/qodex-rules.yml
  title: ''
  type: Spectral
  url: rules/qodex-rules.yml
- group: design
  href: https://artifacts.apis.io/qodex/json-ld/qodex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qodex-context.jsonld
- group: design
  href: https://artifacts.apis.io/qodex/vocabulary/qodex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qodex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qodex/asyncapi/qodex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qodex-webhooks.yml
- group: design
  href: https://artifacts.apis.io/qodex/data-model/qodex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qodex-data-model.yml
- group: operate
  href: https://artifacts.apis.io/qodex/changelog/qodex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qodex-changelog.yml
- group: auth
  href: https://artifacts.apis.io/qodex/authentication/qodex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qodex-authentication.yml
- group: design
  href: https://artifacts.apis.io/qodex/errors/qodex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qodex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qodex/conformance/qodex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qodex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qodex/llms/qodex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qodex-llms.txt
- group: agent
  href: https://artifacts.apis.io/qodex/mcp/qodex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qodex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qodex/well-known/qodex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qodex-well-known.yml
- group: other
  href: https://artifacts.apis.io/qodex/hosts/qodex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qodex-hosts.yml
- group: other
  href: https://artifacts.apis.io/qodex/vendors/qodex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qodex-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qodex-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://qodex.ai/docs/changelog
- group: auth
  href: https://artifacts.apis.io/qodex/security/qodex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qodex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qodex.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://qodex.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://qodex.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://qodex.ai/docs/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://qodex.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qodex.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qodex.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://qodex.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://qodex.ai/contact-us
- group: commercial
  href: https://artifacts.apis.io/qodex/terms/qodex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qodex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qodex/privacy/qodex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qodex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qodex/eligibility/qodex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qodex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/qodex/data-license/qodex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qodex-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qodex-ai/ai-agent-skills
coverage:
  checked: '2026-10-21'
  detail: Documentation provides API testing features but no machine‑readable OpenAPI or other contract is available.
  evidence:
  - status: 200
    url: https://qodex.ai/docs/api-testing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: QodexAI provides continuous testing for AI‑speed engineering, turning test knowledge into durable scenarios that evolve with your product. It integrates with GitHub pull requests, CLI, chat, schedules, and deploy checks, helping teams ensure reliable AI‑driven software delivery.
image: https://qodex.ai/assets/images/logo-header.png
json_schemas:
- name: PostApiOrdersRequest
  property_count: 2
  slug: qodex-post-api-orders-request
- name: PostApiOrdersResponse
  property_count: 2
  slug: qodex-post-api-orders-response
- name: PostApiProjectsMyProjectSlugWebhooksTriggerResponse
  property_count: 4
  slug: qodex-post-api-projects-my-project-slug-webhooks-trigger-response
- name: PostAuthLoginResponse
  property_count: 2
  slug: qodex-post-auth-login-response
- name: PostCheckoutResponse
  property_count: 2
  slug: qodex-post-checkout-response
- name: PostV1PaymentsRequest
  property_count: 3
  slug: qodex-post-v1-payments-request
jsonld:
- class_count: 21
  name: Qodex Context
  property_count: 28
  slug: qodex-context
layout: provider
mcp_servers:
- description: Remote MCP server at qodex.ai.
  name: QodexAI MCP Server
  slug: qodex-mcp-yml
modified: '2026-10-21'
name: QodexAI
nav: Providers
network: true
overview: 'QodexAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Testing, Continuous Integration, and DevOps.


  The QodexAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  QodexAI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: QodexAI Plans Pricing
  plan_count: 7
  slug: qodex-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: QodexAI API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 2
  slug: qodex-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 44.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.73
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 33.4
    developer_ergonomics: 52.8
    discoverability: 66.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qodex/qodex-2026-11-03T141756.png
security:
- kind: authentication
  name: QodexAI Authentication
  slug: qodex-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: QodexAI Domain Security
  slug: qodex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qodex
tags:
- Company
- Artificial Intelligence
- Testing
- Continuous Integration
- DevOps
website: https://qodex.ai/
---
