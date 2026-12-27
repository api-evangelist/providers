---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/f1ow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/f1ow-com/authentication/f1ow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/f1ow-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/f1ow-com/llms/f1ow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/f1ow-com-llms.txt
- group: build
  href: https://artifacts.apis.io/f1ow-com/mcp/f1ow-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/f1ow-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/f1ow-com/mcp/f1ow-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/f1ow-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/f1ow-com/well-known/f1ow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/f1ow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/f1ow-com/hosts/f1ow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/f1ow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/f1ow-com/vendors/f1ow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/f1ow-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/f1ow-com/security/f1ow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/f1ow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.f1ow.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.f1ow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.f1ow.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.f1ow.com/openapi.json
- group: commercial
  href: https://artifacts.apis.io/f1ow-com/terms/f1ow-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/f1ow-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/f1ow-com/privacy/f1ow-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/f1ow-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/f1ow-com/eligibility/f1ow-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/f1ow-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/f1ow-com/ai-preferences/f1ow-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/f1ow-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/f1ow-com/data-license/f1ow-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/f1ow-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://mcp.f1ow.com/openapi.json
  - status: null
    url: https://mcp.f1ow.com/asyncapi.json
  - status: 401
    url: https://mcp.f1ow.com/mcp
  - status: 200
    url: https://f1ow.com/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: f1ow provides a crypto market data MCP server delivering comprehensive price, derivatives, options, order flow, on-chain, sentiment, news and catalyst information from multiple sources, unified into a single API for AI agents and developers.
image: https://www.f1ow.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.f1ow.com.
  name: f1ow MCP Server
  slug: f1ow-com-mcp-yml
modified: '2026-11-07'
name: f1ow
nav: Providers
network: true
overview: 'f1ow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Market Data, Finance, and MCP.


  f1ow''s developer surface includes authentication, API reference, and 16 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 20.6
      score: 18.6
      weight: 0.15
    base: 17.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: f1ow Authentication
  slug: f1ow-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: f1ow Domain Security
  slug: f1ow-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: market-quotes
  slug: f1ow-com-market_quotes-skill
  url: https://artifacts.apis.io/f1ow-com/skills/f1ow-com-market_quotes-skill.md
slug: f1ow-com
tags:
- Cryptocurrency
- Market Data
- Finance
- MCP
website: https://www.f1ow.com/
---
