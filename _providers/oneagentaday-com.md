---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: derived
    event_surface_described: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Discovery API for the free daily agent catalog.
  name: One Agent a Day API
  slug: one-agent-a-day-api
- baseURL: https://www.oneagentaday.com
  baseurl_source: declared
  description: 'Every day, one free AI agent you can paste into a chat: a prompt and a short demo. Everyday helpers for refund letters, contracts, and saying no, plus prompts for code, tests, docs, and games. Read th'
  name: One Agent a Day Api API
  slug: one-agent-a-day-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/oneagentaday-com/rules/oneagentaday-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oneagentaday-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oneagentaday-com/json-ld/oneagentaday-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oneagentaday-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/oneagentaday-com/vocabulary/oneagentaday-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oneagentaday-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oneagentaday-com/data-model/oneagentaday-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oneagentaday-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/oneagentaday-com/errors/oneagentaday-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oneagentaday-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oneagentaday-com/conformance/oneagentaday-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oneagentaday-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oneagentaday-com/llms/oneagentaday-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneagentaday-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oneagentaday-com/mcp/oneagentaday-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oneagentaday-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/oneagentaday-com/well-known/oneagentaday-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oneagentaday-com-security.txt
- group: auth
  href: https://artifacts.apis.io/oneagentaday-com/well-known/oneagentaday-com-oneagentaday-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oneagentaday-com-oneagentaday-security.txt
- group: agent
  href: https://artifacts.apis.io/oneagentaday-com/well-known/oneagentaday-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oneagentaday-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oneagentaday-com/hosts/oneagentaday-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneagentaday-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.oneagentaday.com/tag/webhooks
- group: auth
  title: ''
  type: Security
  url: https://www.oneagentaday.com/tag/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oneagentaday.com/tag/changelog
- group: auth
  href: https://artifacts.apis.io/oneagentaday-com/security/oneagentaday-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oneagentaday-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oneagentaday-com/security/oneagentaday-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneagentaday-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oneagentaday.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.oneagentaday.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.oneagentaday.com/api/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oneagentaday.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oneagentaday.com/pro
created: '2026-11-19'
description: One Agent a Day provides a daily free AI agent prompt, configuration, or template for users to copy into their own workflows. The service offers a new, ready‑to‑use AI agent each morning without requiring an account, covering a wide range of tasks such as writing letters, coding assistance, and creative ideas. It also includes a Pro tier with additional features and a marketplace for sponsored agents. The platform aims to make AI assistance accessible and practical for everyday tasks.
image: https://www.oneagentaday.com/opengraph-image?b5087a682362db57
json_schemas:
- name: AgentEnvelope
  property_count: 0
  slug: oneagentaday-com-agent-envelope
- name: Catalog
  property_count: 0
  slug: oneagentaday-com-catalog
- name: FeedbackRequest
  property_count: 3
  slug: oneagentaday-com-feedback-request
- name: SubscribeRequest
  property_count: 7
  slug: oneagentaday-com-subscribe-request
jsonld:
- class_count: 3
  name: Oneagentaday Com Context
  property_count: 11
  slug: oneagentaday-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.oneagentaday.com.
  name: One Agent a Day MCP Server
  slug: oneagentaday-com-mcp-yml
modified: '2026-11-19'
name: One Agent a Day
nav: Providers
network: true
overview: 'One Agent a Day publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include AI Agents, Productivity, Personal Finance, Learning, and Coding.


  The One Agent a Day catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  One Agent a Day''s developer surface includes changelog, documentation, API reference, pricing, and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: One Agent a Day API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: oneagentaday-com-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 52.5
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: One Agent a Day Domain Security
  slug: oneagentaday-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: One Agent a Day Vulnerability Disclosure
  slug: oneagentaday-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oneagentaday-com
tags:
- AI Agents
- Productivity
- Personal Finance
- Learning
- Coding
- Marketing
- Gaming
- Streaming
website: https://www.oneagentaday.com/
---
