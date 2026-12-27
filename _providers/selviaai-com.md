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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real‑time conversational AI avatar platform API.
  name: Selvia AI API
  slug: selvia-ai-api
- baseURL: https://talk.selviaai.com
  baseurl_source: declared
  description: Live, realistic 3D avatars for your product. One key lets your code, or your AI agent,
  name: Selvia AI API V1 API
  slug: selvia-ai-api-v1-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/selviaai-com/plans/selviaai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selviaai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/selviaai-com/rules/selviaai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/selviaai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/selviaai-com/json-ld/selviaai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/selviaai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/selviaai-com/vocabulary/selviaai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selviaai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/selviaai-com/data-model/selviaai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/selviaai-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/selviaai-com/authentication/selviaai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/selviaai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/selviaai-com/errors/selviaai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/selviaai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/selviaai-com/conformance/selviaai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selviaai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selviaai-com/llms/selviaai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selviaai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/selviaai-com/mcp/selviaai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/selviaai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/selviaai-com/well-known/selviaai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/selviaai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/selviaai-com/hosts/selviaai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/selviaai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/selviaai-com/vendors/selviaai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/selviaai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://selviaai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://selviaai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://selviaai.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://selviaai.com/docs/api/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://talk.selviaai.com/v1/docs
- group: auth
  href: https://artifacts.apis.io/selviaai-com/security/selviaai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selviaai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selviaai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://selviaai.com/docs
created: '2026-12-25'
description: Selvia AI provides a real‑time conversational AI avatar platform for businesses, enabling live, two‑way voice interactions with digital humans that remember returning users. The service offers flexible pricing per minute, with plans starting as low as $0.015, and supports integration via a REST API at https://talk.selviaai.com/v1. Documentation, pricing, and a sign‑up portal are publicly available.
image: https://selviaai.com/opengraph-image?fb9bd36b1cb317ff
json_schemas:
- name: AgentResponse
  property_count: 40
  slug: selviaai-com-agent-response
- name: AgentUpdateRequest
  property_count: 29
  slug: selviaai-com-agent-update-request
- name: EmbedConfigUpdate
  property_count: 10
  slug: selviaai-com-embed-config-update
- name: OpenPagesIn
  property_count: 3
  slug: selviaai-com-open-pages-in
- name: SessionCreate
  property_count: 11
  slug: selviaai-com-session-create
- name: ToolIn
  property_count: 11
  slug: selviaai-com-tool-in
jsonld:
- class_count: 99
  name: Selviaai Com Context
  property_count: 221
  slug: selviaai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at talk.selviaai.com requiring an API key.
  name: Selvia AI MCP Server
  slug: selviaai-com-mcp-yml
modified: '2026-12-25'
name: Selvia AI
nav: Providers
network: true
overview: 'Selvia AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include AI Avatar, Customer Service, Sales, Digital Human, and Real-time Conversation.


  The Selvia AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Selvia AI''s developer surface includes authentication, pricing, getting-started guide, API reference, documentation, and 16 more developer resources.'
plans:
- name: Selvia AI Plans Pricing
  plan_count: 10
  slug: selviaai-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Selvia AI API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: selviaai-com-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Selvia AI Authentication
  slug: selviaai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Selvia AI Domain Security
  slug: selviaai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: selviaai-com
tags:
- AI Avatar
- Customer Service
- Sales
- Digital Human
- Real-time Conversation
- Multi-language
website: https://selviaai.com/
---
