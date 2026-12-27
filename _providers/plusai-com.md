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
  name: Plus AI Agentic Access
  operation_count: 10
  slug: plusai-com-agentic-access
  summary_line: 10 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.plusdocs.com
  baseurl_source: declared
  description: Upload, list, and delete user files.
  name: Plus AI Files API
  slug: plusai-com-files-api
- baseURL: https://api.plusdocs.com
  baseurl_source: declared
  description: Create and drive AI presentation agent sessions.
  name: Plus AI Presentation Agent API
  slug: plusai-com-presentation-agent-api
- baseURL: https://api.plusdocs.com
  baseurl_source: declared
  description: Generate presentations from a text prompt.
  name: Plus AI Presentations API
  slug: plusai-com-presentations-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/plusai-com/capabilities/plusai-com-capability-edges.yml
  title: Plus AI Business Capability Map
  type: CapabilityMap
  url: capabilities/plusai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/plusai-com/agentic-access/plusai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plusai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plusai-com/plans/plusai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plusai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plusai-com/rules/plusai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/plusai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/plusai-com/json-ld/plusai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plusai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/plusai-com/vocabulary/plusai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plusai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plusai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plusai-com/data-model/plusai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plusai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/plusai-com/conventions/plusai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plusai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/plusai-com/conventions/plusai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plusai-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://plusai.com/security
- group: auth
  href: https://artifacts.apis.io/plusai-com/authentication/plusai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plusai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/plusai-com/errors/plusai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plusai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plusai-com/conformance/plusai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plusai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plusai-com/llms/plusai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plusai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/plusai-com/mcp/plusai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plusai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plusai-com/well-known/plusai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plusai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/plusai-com/hosts/plusai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plusai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plusai-com/vendors/plusai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plusai-com-vendors.yml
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
  href: https://artifacts.apis.io/plusai-com/security/plusai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plusai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plusai-com/security/plusai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plusai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plusai.com/
created: '2026-11-21'
description: Plus AI is an AI‑powered presentation creation platform that helps users generate, edit, and redesign slide decks for Google Slides and Microsoft PowerPoint. It offers features such as document‑to‑presentation conversion, AI‑driven slide editing, custom branding, multi‑language support, AI‑generated images, and a Presentation Agent API for developers. The service targets developers, consultants, sales and marketing teams, startups, educators, and enterprises, providing free trials and paid plans with enterprise‑grade security and compliance.
image: https://plusai.com/images/og/plus-ai-default.png
json_schemas:
- name: AgentSession
  property_count: 13
  slug: plusai-com-agent-session
- name: CreateAgentSessionRequest
  property_count: 6
  slug: plusai-com-create-agent-session-request
- name: CreatePresentationRequest
  property_count: 10
  slug: plusai-com-create-presentation-request
- name: Presentation
  property_count: 10
  slug: plusai-com-presentation
- name: SendAgentSessionMessageRequest
  property_count: 4
  slug: plusai-com-send-agent-session-message-request
- name: SendAgentSessionMessageResponse
  property_count: 3
  slug: plusai-com-send-agent-session-message-response
jsonld:
- class_count: 19
  name: Plusai Com Context
  property_count: 44
  slug: plusai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.plusai.com requiring OAuth.
  name: Plus AI MCP Server
  slug: plusai-com-mcp-yml
modified: '2026-11-21'
name: Plus AI
nav: Providers
network: true
overview: 'Plus AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Files API, Presentation Agent API, and Presentations API. Tagged areas include Artificial Intelligence, Presentation, Productivity, Slides, and Automation.


  The Plus AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plus AI''s developer surface includes authentication, pricing, engineering blog, API reference, and 24 more developer resources.'
plans:
- name: Plus AI Plans Pricing
  plan_count: 4
  slug: plusai-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Plus AI API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 2
  slug: plusai-com-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.09
  coverage:
    artifact_dirs: 25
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
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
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
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plus AI Authentication
  slug: plusai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Plus AI Domain Security
  slug: plusai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Plus AI Trust Center
  slug: plusai-com-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: plusai-com-create-and-get-presentation
  slug: plusai-com-create-and-get-presentation
  url: https://artifacts.apis.io/plusai-com/skills/plusai-com-create-and-get-presentation.md
- name: plusai-com-presentation-agent
  slug: plusai-com-presentation-agent
  url: https://artifacts.apis.io/plusai-com/skills/plusai-com-presentation-agent.md
slug: plusai-com
tags:
- Artificial Intelligence
- Presentation
- Productivity
- Slides
- Automation
website: https://plusai.com/
---
