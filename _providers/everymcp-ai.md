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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free reference API for beexcellent, providing tools for restaurant events etc.
  name: Excellent Reference
  slug: excellent-reference
- baseURL: https://beexcellent.ai/api/mcp/public
  baseurl_source: declared
  description: 'Every MCP API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Every MCP API
  slug: everymcp-ai-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/everymcp-ai/rules/everymcp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/everymcp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/everymcp-ai/vocabulary/everymcp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everymcp-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/everymcp-ai/conformance/everymcp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everymcp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/everymcp-ai/mcp/everymcp-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everymcp-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/everymcp-ai/well-known/everymcp-ai-beexcellent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/everymcp-ai-beexcellent-security.txt
- group: agent
  href: https://artifacts.apis.io/everymcp-ai/well-known/everymcp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everymcp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/everymcp-ai/hosts/everymcp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everymcp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/everymcp-ai/vendors/everymcp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everymcp-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://everymcp.ai/servers/ai.wakeshift/webhooks
- group: start
  title: ''
  type: Sandbox
  url: https://everymcp.ai/servers/ai.susurration/playground
- group: company
  title: ''
  type: Newsroom
  url: https://everymcp.ai/servers/ai.spideriq/media
- group: auth
  href: https://artifacts.apis.io/everymcp-ai/security/everymcp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everymcp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everymcp.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://everymcp.ai/servers/ai.beexcellent/reference
- group: company
  title: ''
  type: Blog
  url: https://everymcp.ai/servers/ai.radixia/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://everymcp.ai/servers/ai.storerouter/developer
- group: docs
  title: ''
  type: Documentation
  url: https://everymcp.ai/servers/ai.ankra/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://everymcp.ai/servers/ai.last-price/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everymcp.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everymcp.ai/terms
- group: commercial
  href: https://artifacts.apis.io/everymcp-ai/terms/everymcp-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everymcp-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everymcp-ai/privacy/everymcp-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everymcp-ai-privacy-policy.yml
coverage:
  checked: '2026-11-07'
  detail: MCP endpoint https://everymcp.ai/mcp requires authentication (401 Unauthorized).
  evidence:
  - status: 401
    url: https://everymcp.ai/mcp
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Every MCP is an index of the official MCP registry updated hourly, listing 58,080 servers. It provides a searchable index of AI-powered tools across categories such as email, databases, calendar, issue tracking, web search, browser automation, cloud files, spreadsheets, deployments, code review, travel, project boards, notes, logs, web analytics, CRM, payments, image generation, smart home, and more.
image: https://everymcp.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at everymcp.ai.
  name: Every MCP MCP Server
  slug: everymcp-ai-mcp-yml
modified: '2026-11-07'
name: Every MCP
nav: Providers
network: true
overview: 'Every MCP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, MCP, Automation, Productivity, and Integration.


  The Every MCP catalog on APIs.io includes 1 Spectral governance ruleset.


  Every MCP''s developer surface includes sandbox, API reference, engineering blog, documentation, pricing, and 17 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Every MCP API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: everymcp-ai-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 29.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 11.1
    developer_ergonomics: 34.9
    discoverability: 80.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Every MCP Domain Security
  slug: everymcp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: everymcp-ai
tags:
- Artificial Intelligence
- MCP
- Automation
- Productivity
- Integration
website: https://everymcp.ai/
---
