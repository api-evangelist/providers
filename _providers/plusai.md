---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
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
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: PlusAI Agentic Access
  operation_count: 10
  slug: plusai-agentic-access
  summary_line: 10 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.plusdocs.com
  baseurl_source: declared
  description: Upload, list, and delete user files.
  name: PlusAI Files API
  slug: plusai-files-api
- baseURL: https://api.plusdocs.com
  baseurl_source: declared
  description: Create and drive AI presentation agent sessions.
  name: PlusAI Presentation Agent API
  slug: plusai-presentation-agent-api
- baseURL: https://api.plusdocs.com
  baseurl_source: declared
  description: Generate presentations from a text prompt.
  name: PlusAI Presentations API
  slug: plusai-presentations-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/plusai/agentic-access/plusai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plusai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plusai/plans/plusai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plusai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plusai/rules/plusai-rules.yml
  title: ''
  type: Spectral
  url: rules/plusai-rules.yml
- group: design
  href: https://artifacts.apis.io/plusai/json-ld/plusai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plusai-context.jsonld
- group: design
  href: https://artifacts.apis.io/plusai/vocabulary/plusai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plusai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plusai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plusai/data-model/plusai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plusai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/plusai/changelog/plusai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plusai-changelog.yml
- group: design
  href: https://artifacts.apis.io/plusai/conventions/plusai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plusai-conventions.yml
- group: design
  href: https://artifacts.apis.io/plusai/conventions/plusai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plusai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://plusai.com/security
- group: auth
  href: https://artifacts.apis.io/plusai/authentication/plusai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plusai-authentication.yml
- group: design
  href: https://artifacts.apis.io/plusai/errors/plusai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plusai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plusai/conformance/plusai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plusai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plusai/llms/plusai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plusai-llms.txt
- group: agent
  href: https://artifacts.apis.io/plusai/mcp/plusai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plusai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plusai/well-known/plusai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plusai-well-known.yml
- group: other
  href: https://artifacts.apis.io/plusai/hosts/plusai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plusai-hosts.yml
- group: other
  href: https://artifacts.apis.io/plusai/vendors/plusai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plusai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plusai.com/terms
- group: auth
  title: ''
  type: Security
  url: https://plusai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plusai.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://plusai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://plusai.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://guide.plusai.com/apis-for-presentations/api-reference
- group: auth
  href: https://artifacts.apis.io/plusai/security/plusai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plusai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plusai/security/plusai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plusai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plusai.com/
created: '2026-12-19'
description: PlusAI provides AI-powered tools for creating and enhancing presentation decks in Google Slides and Microsoft PowerPoint. Their platform offers features such as AI-driven slide generation, automated editing, custom branding, multi‑language support, AI image generation, and a Presentation Agent API for developers to integrate AI presentation capabilities into their own applications. PlusAI targets marketers, sales teams, educators, and developers looking to streamline slide creation with artificial intelligence.
image: https://plusai.com/images/og/plus-ai-default.png
json_schemas:
- name: AgentSession
  property_count: 13
  slug: plusai-agent-session
- name: CreateAgentSessionRequest
  property_count: 6
  slug: plusai-create-agent-session-request
- name: CreatePresentationRequest
  property_count: 10
  slug: plusai-create-presentation-request
- name: Presentation
  property_count: 10
  slug: plusai-presentation
- name: SendAgentSessionMessageRequest
  property_count: 4
  slug: plusai-send-agent-session-message-request
- name: SendAgentSessionMessageResponse
  property_count: 3
  slug: plusai-send-agent-session-message-response
jsonld:
- class_count: 19
  name: Plusai Context
  property_count: 44
  slug: plusai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.plusai.com requiring OAuth.
  name: PlusAI MCP Server
  slug: plusai-mcp-yml
modified: '2026-12-19'
name: PlusAI
nav: Providers
network: true
overview: 'PlusAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Files API, Presentation Agent API, and Presentations API. Tagged areas include Artificial Intelligence, Presentation, Slides, Productivity, and Marketing.


  The PlusAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PlusAI''s developer surface includes changelog, authentication, pricing, engineering blog, API reference, and 23 more developer resources.'
plans:
- name: PlusAI Plans Pricing
  plan_count: 8
  slug: plusai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: PlusAI API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 2
  slug: plusai-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.11
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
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
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PlusAI Authentication
  slug: plusai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PlusAI Domain Security
  slug: plusai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: PlusAI Trust Center
  slug: plusai-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: plusai-generate-and-retrieve-presentation
  slug: plusai-generate-and-retrieve-presentation
  url: https://artifacts.apis.io/plusai/skills/plusai-generate-and-retrieve-presentation.md
- name: plusai-presentation-agent
  slug: plusai-presentation-agent
  url: https://artifacts.apis.io/plusai/skills/plusai-presentation-agent.md
slug: plusai
tags:
- Artificial Intelligence
- Presentation
- Slides
- Productivity
- Marketing
- Company
website: https://plusai.com/
---
