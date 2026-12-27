---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Web Search MCP Agentic Access
  operation_count: 8
  slug: websearch-mcp-com-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://websearch-mcp.com
  baseurl_source: declared
  description: 'Feedback: Report problems or ask for new data.'
  name: Web Search MCP Feedback API
  slug: websearch-mcp-com-feedback-api
- baseURL: https://websearch-mcp.com
  baseurl_source: declared
  description: 'Web: The open web: search it, read any public page as text, and list the links on a site.'
  name: Web Search MCP Web API
  slug: websearch-mcp-com-web-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/websearch-mcp-com/agentic-access/websearch-mcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/websearch-mcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/websearch-mcp-com/plans/websearch-mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/websearch-mcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/websearch-mcp-com/rules/websearch-mcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/websearch-mcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/websearch-mcp-com/json-ld/websearch-mcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websearch-mcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/websearch-mcp-com/vocabulary/websearch-mcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/websearch-mcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/websearch-mcp-com/data-model/websearch-mcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/websearch-mcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/websearch-mcp-com/security/websearch-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/websearch-mcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/websearch-mcp-com/errors/websearch-mcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/websearch-mcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/websearch-mcp-com/conformance/websearch-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/websearch-mcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/websearch-mcp-com/llms/websearch-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/websearch-mcp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/websearch-mcp-com/mcp/websearch-mcp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/websearch-mcp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/websearch-mcp-com/mcp/websearch-mcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/websearch-mcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/websearch-mcp-com/well-known/websearch-mcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/websearch-mcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/websearch-mcp-com/well-known/websearch-mcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/websearch-mcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/websearch-mcp-com/well-known/websearch-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/websearch-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/websearch-mcp-com/hosts/websearch-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/websearch-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/websearch-mcp-com/vendors/websearch-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/websearch-mcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://websearch-mcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://websearch-mcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://websearch-mcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://websearch-mcp.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://websearch-mcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://websearch-mcp.com/connect
- group: auth
  href: https://artifacts.apis.io/websearch-mcp-com/authentication/websearch-mcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/websearch-mcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/websearch-mcp-com/security/websearch-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/websearch-mcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/websearch-mcp-com/security/websearch-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/websearch-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://websearch-mcp.com/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://websearch-mcp.com/docs
created: '2026-12-12'
description: Web Search MCP provides a searchable API and MCP server designed for AI agents. It returns ranked web results with titles, URLs, snippets, and dates, supporting queries filtered by country, recency, and custom date ranges. The service delivers clean Markdown representations of result pages, enabling seamless integration into AI workflows. Free tier offers 1,000 credits per month, with pay‑as‑you‑go pricing for higher usage. The platform emphasizes privacy, reliability, and easy onboarding for developers building AI‑enhanced applications.
jsonld:
- class_count: 1
  name: Websearch Mcp Com Context
  property_count: 6
  slug: websearch-mcp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at websearch-mcp.com requiring OAuth.
  name: Web Search MCP MCP Server
  slug: websearch-mcp-com-mcp-yml
modified: '2026-12-12'
name: Web Search MCP
nav: Providers
network: true
overview: 'Web Search MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Feedback API and Web API. Tagged areas include Web Search, AI Tools, and Search Results.


  The Web Search MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Web Search MCP''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, and 23 more developer resources.'
plans:
- name: Web Search MCP Plans Pricing
  plan_count: 5
  slug: websearch-mcp-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Web Search MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: websearch-mcp-com-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 34.9
    discoverability: 73.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Web Search MCP Authentication
  slug: websearch-mcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Web Search MCP Domain Security
  slug: websearch-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Web Search MCP Vulnerability Disclosure
  slug: websearch-mcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: websearch-mcp-com
tags:
- Web Search
- AI Tools
- Search Results
website: https://websearch-mcp.com/openapi.json
---
