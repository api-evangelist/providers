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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Formasty Agentic Access
  operation_count: 29
  slug: formasty-com-agentic-access
  summary_line: 29 operations · 22 acting
api_count: 1
apis:
- baseURL: https://app.formasty.com/api/v1
  baseurl_source: declared
  description: The Capabilities API from Formasty — 1 operation(s) for capabilities.
  name: Formasty Capabilities API
  slug: formasty-com-capabilities-api
- baseURL: https://app.formasty.com/api/v1
  baseurl_source: declared
  description: The Forms API from Formasty — 20 operation(s) for forms.
  name: Formasty Forms API
  slug: formasty-com-forms-api
- baseURL: https://app.formasty.com/api/v1
  baseurl_source: declared
  description: The Me API from Formasty — 1 operation(s) for me.
  name: Formasty Me API
  slug: formasty-com-me-api
artifact_total: 19
asyncapis:
- description: ''
  name: Formasty Com Webhooks
  slug: formasty-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/formasty-com/agentic-access/formasty-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formasty-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/formasty-com/plans/formasty-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formasty-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formasty-com/rules/formasty-com-rules.yml
  title: ''
  type: Spectral
  url: rules/formasty-com-rules.yml
- group: design
  href: https://artifacts.apis.io/formasty-com/json-ld/formasty-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formasty-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/formasty-com/vocabulary/formasty-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formasty-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formasty-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formasty-com/asyncapi/formasty-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/formasty-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/formasty-com/data-model/formasty-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formasty-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/formasty-com/conventions/formasty-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/formasty-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/formasty-com/authentication/formasty-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formasty-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/formasty-com/errors/formasty-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formasty-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formasty-com/conformance/formasty-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formasty-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formasty-com/llms/formasty-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formasty-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/formasty-com/mcp/formasty-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/formasty-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/formasty-com/well-known/formasty-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formasty-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formasty-com/hosts/formasty-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formasty-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formasty-com/vendors/formasty-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formasty-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://formasty.com/integrations/webhooks
- group: auth
  title: ''
  type: Security
  url: https://formasty.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://formasty.com/mcp-form-builder
- group: docs
  title: ''
  type: APIReference
  url: https://formasty.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/formasty-com/scopes/formasty-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/formasty-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/formasty-com/security/formasty-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formasty-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formasty.com/
- group: docs
  title: ''
  type: Documentation
  url: https://formasty.com/documentation/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://formasty.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://formasty.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formasty.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formasty.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://formasty.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://formasty.com/.well-known/skills/index.json
created: '2026-11-08'
description: Formasty provides lead qualification forms that route every response, offering multi-step forms, AI scoring, and integration via its Forms API. Users can create branded forms, manage submissions, and leverage AI agents through MCP. The platform includes free, pro, and business plans with features like conditional routing, analytics, and file uploads, targeting businesses seeking automated lead management.
image: https://app.formasty.com/api/platform/settings/marketing-share-card-image?v=1787497343-9d39dba7-74af-40b7-91ae-7143f11590dd
json_schemas:
- name: ApiKeyProfileResponse
  property_count: 3
  slug: formasty-com-api-key-profile-response
- name: CapabilitiesResponse
  property_count: 12
  slug: formasty-com-capabilities-response
- name: DraftMutationResponse
  property_count: 17
  slug: formasty-com-draft-mutation-response
- name: DraftSchema
  property_count: 7
  slug: formasty-com-draft-schema
- name: FormResponse
  property_count: 6
  slug: formasty-com-form-response
- name: QuizConfig
  property_count: 6
  slug: formasty-com-quiz-config
jsonld:
- class_count: 24
  name: Formasty Com Context
  property_count: 111
  slug: formasty-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.formasty.com requiring OAuth.
  name: Formasty MCP Server
  slug: formasty-com-mcp-yml
modified: '2026-11-08'
name: Formasty
nav: Providers
network: true
overview: 'Formasty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Capabilities API, Forms API, and Me API. Tagged areas include Lead Qualification, Forms, Artificial Intelligence, Automation, and Software-as-a-Service.


  The Formasty catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Formasty''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Formasty Plans Pricing
  plan_count: 3
  slug: formasty-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Formasty API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 7
  slug: formasty-com-rules
scopes:
- name: Formasty Scopes
  scope_count: 13
  slug: formasty-com-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 50.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.14
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/formasty-com/formasty-com-2026-12-08T210453.png
security:
- kind: authentication
  name: Formasty Authentication
  slug: formasty-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Formasty Domain Security
  slug: formasty-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: formasty-com-create-form-draft
  slug: formasty-com-create-form-draft
  url: https://artifacts.apis.io/formasty-com/skills/formasty-com-create-form-draft.md
slug: formasty-com
tags:
- Lead Qualification
- Forms
- Artificial Intelligence
- Automation
- Software-as-a-Service
website: https://formasty.com/
---
