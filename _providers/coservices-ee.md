---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote MCP server (streamable HTTP, public read) operated by Coservices OÜ and listed in the official MCP Registry as ee.coservices/mcp. Its live tools/list (probed 2026-11-04, serverInfo "cose
  name: Coservices MCP Server
  slug: coservices-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/coservices-ee/plans/coservices-ee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coservices-ee-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/coservices-ee/authentication/coservices-ee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coservices-ee-authentication.yml
- group: agent
  href: https://artifacts.apis.io/coservices-ee/llms/coservices-ee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coservices-ee-llms.txt
- group: agent
  href: https://artifacts.apis.io/coservices-ee/mcp/coservices-ee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coservices-ee-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coservices-ee/well-known/coservices-ee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coservices-ee-well-known.yml
- group: other
  href: https://artifacts.apis.io/coservices-ee/hosts/coservices-ee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coservices-ee-hosts.yml
- group: other
  href: https://artifacts.apis.io/coservices-ee/vendors/coservices-ee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coservices-ee-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coservices-ee/security/coservices-ee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coservices-ee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coservices.ee/
created: '2026-11-04'
description: Coservices OÜ (Tallinn, Estonia; registry code 14895822) is a business automation and digital solutions company — "Connect. Automate. Perform." It builds workflow automation and AI agents, system integrations (APIs, CRM, BigQuery, WordPress) including custom MCP integrations, digital platforms, data and analytics pipelines, and growth systems for transport, logistics, relocation, manufacturing, e-commerce and B2B companies, plus live captioning and video subtitling services. It publishes an llms.txt and a remote MCP server (ee.coservices/mcp) listed in the official MCP Registry.
examples:
- key_count: 3
  name: Coservices Mcp Tools List
  slug: coservices-ee-mcp-tools-list
image: https://coservices.ee/assets/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coservices.ee; 12 tools listed.
  name: Coservices MCP Server
  slug: coservices-mcp
modified: '2026-11-04'
name: Coservices
nav: Providers
network: true
overview: 'Coservices is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Automation, System Integrations, Data Analytics, and Logistics.


  Coservices'' developer surface includes authentication and 8 more developer resources.'
plans:
- name: Coservices Plans Pricing
  plan_count: 5
  slug: coservices-ee-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Coservices Rate Limits
  slug: coservices-ee-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coservices Authentication
  slug: coservices-ee-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Coservices Domain Security
  slug: coservices-ee-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: coservices-ee
tags:
- Company
- Business Automation
- System Integrations
- Data Analytics
- Logistics
- Transport
- MCP
- AI Agents
- Estonia
website: https://coservices.ee/
---
