---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint providing tool list for AlgoMaker platform.
  name: AlgoMaker MCP API
  slug: algomaker-mcp-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/algomakers-com/llms/algomakers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algomakers-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/algomakers-com/mcp/algomakers-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algomakers-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/algomakers-com/hosts/algomakers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algomakers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/algomakers-com/vendors/algomakers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algomakers-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/algomakers-com/security/algomakers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algomakers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algomakers.com/
- group: operate
  title: ''
  type: Support
  url: https://algomakers.com/contato
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algomakers.com/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algomakers.com/privacidade
- group: commercial
  href: https://artifacts.apis.io/algomakers-com/terms/algomakers-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algomakers-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algomakers-com/privacy/algomakers-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algomakers-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/algomakers-com/eligibility/algomakers-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/algomakers-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/algomakers-com/ai-preferences/algomakers-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/algomakers-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/algomakers-com/data-license/algomakers-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/algomakers-com-data-license.yml
created: '2026-11-01'
description: AlgoMaker provides a Model Context Protocol (MCP) server for quantitative trading, enabling AI agents to mine, validate, and paper‑trade strategies. The platform runs on the operator’s own infrastructure, offering out‑of‑sample gates, cost measurement per instrument, and live execution that records decisions with full auditability. It includes a local API for non‑agent systems, a research pipeline with Monte Carlo resampling, portfolio composition, and detailed execution analytics. Designed for institutional desks, AlgoMaker emphasizes transparency, human‑in‑the‑loop controls, and privacy‑preserving data handling.
image: https://algomakers.com/marca.png
layout: provider
mcp_servers:
- description: Remote MCP server at algomakers.com.
  name: AlgoMaker MCP Server
  slug: algomakers-com-mcp-yml
modified: '2026-11-01'
name: AlgoMaker
nav: Providers
network: true
overview: 'AlgoMaker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Quantitative Trading, AI Agents, MCP, Finance, and Institutional.


  AlgoMaker''s developer surface includes support and 13 more developer resources.'
plans:
- name: AlgoMaker Plans Pricing
  plan_count: 0
  slug: algomakers-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: AlgoMaker Rate Limits
  slug: algomakers-com-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/algomakers-com/algomakers-com-2026-12-08T191925.png
security:
- kind: authentication
  name: AlgoMaker Authentication
  slug: algomakers-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AlgoMaker Domain Security
  slug: algomakers-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: algomakers-com
tags:
- Quantitative Trading
- AI Agents
- MCP
- Finance
- Institutional
website: https://algomakers.com/
---
