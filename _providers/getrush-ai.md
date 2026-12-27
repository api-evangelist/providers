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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 40.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing agents, projects, and related resources.
  name: Rush API
  slug: rush-api
- baseURL: https://api.phoenix.so
  baseurl_source: declared
  description: 'Rush API API: 58 operations.'
  name: Rush API API
  slug: rush-api-api
artifact_total: 16
asyncapis:
- description: ''
  name: Getrush Ai Webhooks
  slug: getrush-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/getrush-ai/plans/getrush-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getrush-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getrush-ai/rules/getrush-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getrush-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getrush-ai/json-ld/getrush-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getrush-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/getrush-ai/vocabulary/getrush-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getrush-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getrush-ai/asyncapi/getrush-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getrush-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/getrush-ai/data-model/getrush-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getrush-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/getrush-ai/conventions/getrush-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getrush-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/getrush-ai/conventions/getrush-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getrush-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getrush-ai/security/getrush-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getrush-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getrush-ai/authentication/getrush-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getrush-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/getrush-ai/errors/getrush-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getrush-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getrush-ai/conformance/getrush-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getrush-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getrush-ai/llms/getrush-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getrush-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getrush-ai/mcp/getrush-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getrush-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getrush-ai/well-known/getrush-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getrush-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/getrush-ai/well-known/getrush-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getrush-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getrush-ai/hosts/getrush-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getrush-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getrush-ai/vendors/getrush-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getrush-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrush.ai/legal/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://getrush.ai/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrush.ai/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://getrush.ai/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phnx-labs
- group: operate
  title: ''
  type: ChangeLog
  url: https://getrush.ai/changelog/
- group: company
  title: ''
  type: Blog
  url: https://getrush.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://getrush.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://getrush.ai/docs/
- group: auth
  href: https://artifacts.apis.io/getrush-ai/security/getrush-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getrush-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getrush-ai/security/getrush-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrush-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrush.ai
- group: docs
  title: ''
  type: Documentation
  url: https://getrush.ai/docs/api/
created: '2026-12-12'
description: Rush, a platform by Phoenix Horizon, Inc., enables organizations to define, integrate, and govern AI-driven agents. Users can build custom agents, set rules, connect accounts and systems, and monitor execution and costs. The service offers cloud compute hours, pricing tiers, and supports bringing your own AI models such as Claude or ChatGPT.
image: https://getrush.ai/og-image.png?v=e27df779ec
json_schemas:
- name: BillingUsage
  property_count: 25
  slug: getrush-ai-billing-usage
- name: CloudRunSession
  property_count: 30
  slug: getrush-ai-cloud-run-session
- name: SavedAgent
  property_count: 33
  slug: getrush-ai-saved-agent
- name: SavedAgentUpdate
  property_count: 22
  slug: getrush-ai-saved-agent-update
- name: SessionCreate
  property_count: 14
  slug: getrush-ai-session-create
- name: Session
  property_count: 39
  slug: getrush-ai-session
jsonld:
- class_count: 43
  name: Getrush Ai Context
  property_count: 232
  slug: getrush-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.phoenix.so requiring an API key.
  name: Rush MCP Server
  slug: getrush-ai-mcp-yml
modified: '2026-12-12'
name: Rush
nav: Providers
network: true
overview: 'Rush publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, Platform, Agents, Automation, and Cloud.


  The Rush catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rush''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, API reference, documentation, and 24 more developer resources.'
plans:
- name: Rush Plans Pricing
  plan_count: 2
  slug: getrush-ai-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Rush API Rules
  rule_count: 55
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 14
  slug: getrush-ai-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.19
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rush Authentication
  slug: getrush-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rush Domain Security
  slug: getrush-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Rush Vulnerability Disclosure
  slug: getrush-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getrush-ai
tags:
- Artificial Intelligence
- Platform
- Agents
- Automation
- Cloud
website: https://getrush.ai
---
