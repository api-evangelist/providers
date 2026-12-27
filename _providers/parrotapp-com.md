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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://prod.parrotapp.com
  baseurl_source: declared
  description: OAuth 2.1-protected REST API behind the Parrot AI Connector. It returns the signed-in learner's Parrot level, CEFR level, day streak and word lists, saves Spanish words as learning or known, and recor
  name: Parrot Learner API
  slug: parrot-learner-api
- description: Remote MCP server (Streamable HTTP, stateless JSON-RPC over POST) exposing the Parrot AI Connector tools to AI assistants, protected by OAuth 2.1 with PKCE and the learner:read and learner:write scope
  name: Parrot MCP Server
  slug: parrot-mcp-server
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/parrotapp-com/integrations/parrotapp-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parrotapp-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/parrotapp-com/rate-limits/parrotapp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parrotapp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parrotapp-com/plans/parrotapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parrotapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parrotapp-com/rules/parrotapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/parrotapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/parrotapp-com/json-ld/parrotapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parrotapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/parrotapp-com/vocabulary/parrotapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parrotapp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parrotapp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parrotapp-com/data-model/parrotapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parrotapp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/parrotapp-com/conventions/parrotapp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parrotapp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/parrotapp-com/authentication/parrotapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parrotapp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parrotapp-com/scopes/parrotapp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parrotapp-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/parrotapp-com/lifecycle/parrotapp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parrotapp-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parrotapp-com/errors/parrotapp-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/parrotapp-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/parrotapp-com/conformance/parrotapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parrotapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parrotapp-com/llms/parrotapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parrotapp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/parrotapp-com/mcp/parrotapp-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/parrotapp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/parrotapp-com/mcp/parrotapp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parrotapp-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parrotapp-com/well-known/parrotapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parrotapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/parrotapp-com/hosts/parrotapp-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parrotapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parrotapp-com/vendors/parrotapp-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parrotapp-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.parrotapp.com/
- group: auth
  href: https://artifacts.apis.io/parrotapp-com/security/parrotapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parrotapp-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.parrotapp.com/ai-connector
- group: company
  title: ''
  type: Blog
  url: https://www.parrotapp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parrotapp.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.parrotapp.com/help/subscription
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parrotapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parrotapp.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.parrotapp.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.parrotapp.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://doc.parrotapp.com/mcp
  - status: 200
    url: https://parrotapp.com/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Parrot (parrotapp.com), operated by Parrot Learning US Inc. (San Francisco; Y Combinator Fall 2025), is an immersive Spanish-learning app for iOS, Android and the web built on comprehensible-input theory: short-form native-speaker videos, an AI Spanish tutor, parrot-back speaking practice and spaced repetition. Its AI Connector publishes a remote MCP server and a matching OAuth-protected REST API that let AI assistants such as ChatGPT and Muse read a learner''s level, streak and saved vocabulary and save new words back to Parrot.'
image: https://www.parrotapp.com/og-image.png
json_schemas:
- name: GetV1LearnerResponse
  property_count: 4
  slug: parrotapp-com-get-v1-learner-response
- name: GetV1LearnerWordsResponse
  property_count: 3
  slug: parrotapp-com-get-v1-learner-words-response
- name: PutV1LearnerWordsRequest
  property_count: 1
  slug: parrotapp-com-put-v1-learner-words-request
jsonld:
- class_count: 3
  name: Parrotapp Com Context
  property_count: 7
  slug: parrotapp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at prod.parrotapp.com requiring OAuth; 5 tools listed.
  name: Parrot MCP Server
  slug: parrot-mcp-server
modified: '2026-12-23'
name: Parrot
nav: Providers
network: true
overview: 'Parrot is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Learner API, and 1 more. Tagged areas include Company, Language Learning, Education, Consumer App, and MCP.


  The Parrot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parrot''s developer surface includes authentication, documentation, engineering blog, pricing, support, signup flow, and 24 more developer resources.'
plans:
- name: Parrot Plans Pricing
  plan_count: 2
  slug: parrotapp-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Parrot Rate Limits
  slug: parrotapp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Parrot API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: parrotapp-com-rules
scopes:
- name: Parrot Scopes
  scope_count: 2
  slug: parrotapp-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 18.4
      score: 31.6
      weight: 0.15
    base: 36.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.78
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.8
    catalog_earned_first_party: 16.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Parrot Authentication
  slug: parrotapp-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Parrot Domain Security
  slug: parrotapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: parrotapp-com-track-learner-progress
  slug: parrotapp-com-track-learner-progress
  url: https://artifacts.apis.io/parrotapp-com/skills/parrotapp-com-track-learner-progress.md
slug: parrotapp-com
tags:
- Company
- Language Learning
- Education
- Consumer App
- MCP
- OAuth
- Spanish
- Artificial Intelligence
website: https://www.parrotapp.com/
---
