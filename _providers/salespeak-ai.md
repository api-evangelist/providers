---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Salespeak provides AI-driven sales insights and a context layer for GTM integration.
  name: Salespeak API
  slug: salespeak-api
- description: 'Salespeak API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Salespeak API
  slug: salespeak-ai-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/salespeak-ai/plans/salespeak-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salespeak-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salespeak-ai/rules/salespeak-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/salespeak-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/salespeak-ai/json-ld/salespeak-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salespeak-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/salespeak-ai/vocabulary/salespeak-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salespeak-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/salespeak-ai/data-model/salespeak-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salespeak-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://salespeak.ai/security/
- group: design
  href: https://artifacts.apis.io/salespeak-ai/conformance/salespeak-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salespeak-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/salespeak-ai/llms/salespeak-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salespeak-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/salespeak-ai/mcp/salespeak-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salespeak-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/salespeak-ai/well-known/salespeak-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salespeak-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/salespeak-ai/hosts/salespeak-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salespeak-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/salespeak-ai/vendors/salespeak-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salespeak-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salespeak.ai/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://salespeak.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://salespeak.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salespeak.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://salespeak.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://salespeak.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://salespeak.ai/chatgpt-business-hub/
- group: auth
  href: https://artifacts.apis.io/salespeak-ai/security/salespeak-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/salespeak-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/salespeak-ai/security/salespeak-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/salespeak-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/salespeak-ai/security/salespeak-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salespeak-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salespeak.ai/
coverage:
  checked: '2026-11-23'
  detail: Provider documentation is public HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files.
  evidence:
  - status: 403
    url: https://api.salespeak.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Salespeak provides B2B AI software that creates and maintains a single, current understanding of a company's product, positioning, pricing, proof, and customer knowledge. It offers a GTM Context Layer, an Agent Interaction Platform, a Website Inbound Agent, and free tools such as Inbox Envoy, Buyer Eval, and Same Page for use by sales, marketing, support teams and by buyers and their AI agents. The platform is aimed at high‑growth B2B brands that need consistent company information across human and AI interactions.
image: https://salespeak.ai/wf/657bb9eae354f82a9d3ff8e6_Open-Graph.jpg
json_schemas:
- name: GetWellKnownMcpServerCardJsonResponse
  property_count: 2
  slug: salespeak-ai-get-well-known-mcp-server-card-json-response
- name: PostAgentAskRequest
  property_count: 2
  slug: salespeak-ai-post-agent-ask-request
jsonld:
- class_count: 2
  name: Salespeak Ai Context
  property_count: 2
  slug: salespeak-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at salespeak.ai.
  name: Salespeak MCP Server
  slug: salespeak-ai-mcp-yml
modified: '2026-11-23'
name: Salespeak
nav: Providers
network: true
overview: 'Salespeak is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Software, Agent interaction, Website inbound, and GTM context.


  The Salespeak catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Salespeak''s developer surface includes pricing, engineering blog, getting-started guide, and 20 more developer resources.'
plans:
- name: Salespeak Plans Pricing
  plan_count: 13
  slug: salespeak-ai-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Salespeak API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: salespeak-ai-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 34.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 21.1
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salespeak Domain Security
  slug: salespeak-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Salespeak Vulnerability Disclosure
  slug: salespeak-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Salespeak Trust Center
  slug: salespeak-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: salespeak-ai
tags:
- AI Software
- Agent interaction
- Website inbound
- GTM context
website: https://salespeak.ai/
---
