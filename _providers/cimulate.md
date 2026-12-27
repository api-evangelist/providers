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
  band: human-only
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
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cimulate/hosts/cimulate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cimulate-hosts.yml
- group: other
  href: https://artifacts.apis.io/cimulate/vendors/cimulate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cimulate-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cimulate.ai/press/
- group: other
  title: ''
  type: Leadership
  url: https://cimulate.ai/team/
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: company
  title: ''
  type: Website
  url: https://cimulate.ai/
- group: company
  title: ''
  type: Blog
  url: https://cimulate.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cimulate.ai/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://cimulate.ai/contact/
- group: start
  title: Request a Demo
  type: SignUp
  url: https://cimulate.ai/request-a-demo/
- group: agent
  href: https://artifacts.apis.io/cimulate/mcp/cimulate-mcp.yml
  title: Cimulate MCP Server (advertised)
  type: MCPServer
  url: mcp/cimulate-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cimulate/security/cimulate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cimulate-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cimulate/privacy/cimulate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cimulate-privacy-policy.yml
coverage:
  checked: '2026-11-25'
  detail: Cimulate's product page advertises an API-first platform and a per-customer MCP server, but publishes no docs, reference, endpoint or tool list; access runs through the Request a Demo form (no docs/api hosts resolve).
  evidence:
  - status: 200
    url: https://cimulate.ai/
  - status: 200
    url: https://cimulate.ai/product/
  - status: 301
    url: https://cimulate.ai/request-a-demo/
  - status: 404
    url: https://cimulate.ai/llms.txt
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Cimulate is an AI-native commerce experience platform for intelligent product discovery, delivering context-aware search, adaptive browse, real-time recommendations, a conversational AI shopping assistant, and Commerce AEO (answer/agent engine optimization for visibility inside LLM surfaces like ChatGPT, Perplexity, and Claude). The platform is architected API-first and headless-ready and advertises a proprietary Model Context Protocol (MCP) server for agentic commerce workflows. Cimulate became part of Salesforce in February 2026. It was surfaced in the API Evangelist network as a portfolio company of Sierra Ventures.
image: https://cimulate.ai/wp-content/uploads/2025/07/cimulate-by-salesforce-2.png
layout: provider
mcp_servers:
- description: ''
  name: Cimulate MCP Server (advertised)
  slug: cimulate
modified: '2026-08-21'
name: Cimulate
nav: Providers
network: true
overview: 'Cimulate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, E-Commerce, Search, and Product Discovery.


  Cimulate''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.4
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cimulate/cimulate-2026-07-25T205346.png
security:
- kind: domain-security
  name: Cimulate Domain Security
  slug: cimulate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cimulate
tags:
- Company
- Artificial Intelligence
- E-Commerce
- Search
- Product Discovery
- Recommendations
- Agentic Commerce
- MCP
- Retail
- Conversational AI
website: https://cimulate.ai/
---
