---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Prompt Frenzy Agentic Access
  operation_count: 10
  slug: promptfrenzy-com-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.promptfrenzy.com
  baseurl_source: declared
  description: AI tools directory — badge-required listings
  name: Prompt Frenzy Directory API
  slug: promptfrenzy-com-directory-api
- baseURL: https://www.promptfrenzy.com
  baseurl_source: declared
  description: Machine-discoverable indexes for crawlers + agents
  name: Prompt Frenzy Discovery API
  slug: promptfrenzy-com-discovery-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/promptfrenzy-com/agentic-access/promptfrenzy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/promptfrenzy-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/promptfrenzy-com/plans/promptfrenzy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptfrenzy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/promptfrenzy-com/rules/promptfrenzy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/promptfrenzy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/promptfrenzy-com/json-ld/promptfrenzy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/promptfrenzy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/promptfrenzy-com/vocabulary/promptfrenzy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptfrenzy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/promptfrenzy-com/data-model/promptfrenzy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/promptfrenzy-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/promptfrenzy-com/errors/promptfrenzy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptfrenzy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/promptfrenzy-com/conformance/promptfrenzy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptfrenzy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptfrenzy-com/llms/promptfrenzy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptfrenzy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/promptfrenzy-com/mcp/promptfrenzy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptfrenzy-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/promptfrenzy-com/hosts/promptfrenzy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptfrenzy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptfrenzy-com/vendors/promptfrenzy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptfrenzy-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.promptfrenzy.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.promptfrenzy.com/model/releases
- group: docs
  title: ''
  type: APIReference
  url: https://www.promptfrenzy.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/promptfrenzy-com/security/promptfrenzy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptfrenzy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promptfrenzy.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptfrenzy.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promptfrenzy.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promptfrenzy.com/terms
created: '2026-11-21'
description: Prompt Frenzy is a free-to-use library and generator for AI prompts and AI‑generated images and videos. Operated by Robin Spottiswoode, a sole trader trading as Prompt Frenzy in London, United Kingdom, it offers a collection of over 1,000 prompts for tools like ChatGPT, Midjourney, DALL·E, Stable Diffusion and more. Users can browse, copy, and generate images without signing up, with free daily credits and optional paid plans for higher limits. The service targets creators, developers, and AI enthusiasts worldwide, providing easy‑to‑use prompt templates and a simple interface for AI‑image creation.
json_schemas:
- name: SubmitResponse
  property_count: 4
  slug: promptfrenzy-com-submit-response
- name: ToolFeed
  property_count: 5
  slug: promptfrenzy-com-tool-feed
- name: ToolSubmission
  property_count: 10
  slug: promptfrenzy-com-tool-submission
jsonld:
- class_count: 5
  name: Promptfrenzy Com Context
  property_count: 22
  slug: promptfrenzy-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.promptfrenzy.com.
  name: Prompt Frenzy MCP Server
  slug: promptfrenzy-com-mcp-yml
modified: '2026-11-21'
name: Prompt Frenzy
nav: Providers
network: true
overview: 'Prompt Frenzy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Directory API and Discovery API. Tagged areas include Artificial Intelligence, Image Generation, Prompt Library, and Creative.


  The Prompt Frenzy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prompt Frenzy''s developer surface includes changelog, API reference, pricing, and 17 more developer resources.'
plans:
- name: Prompt Frenzy Plans Pricing
  plan_count: 3
  slug: promptfrenzy-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Prompt Frenzy API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: promptfrenzy-com-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 7.0
    discoverability: 65.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Prompt Frenzy Domain Security
  slug: promptfrenzy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: promptfrenzy-com
tags:
- Artificial Intelligence
- Image Generation
- Prompt Library
- Creative
website: https://www.promptfrenzy.com/
---
