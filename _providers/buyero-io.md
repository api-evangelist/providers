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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 15.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Keyless, read-only JSON feeds of BUYERO's curated yacht inventory and approved broker submissions, published confirmed buyer requirements, and public services and contact routes.
  name: BUYERO Public Data Feeds
  slug: public-data-feeds
- description: Remote, keyless, read-only Model Context Protocol server (buyero-yacht-intelligence, Streamable HTTP, JSON responses, stateless) exposing the public tools search_yachts, get_yacht_details, compare_yac
  name: BUYERO MCP Server
  slug: mcp-server
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/buyero-io/conventions/buyero-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buyero-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/buyero-io/authentication/buyero-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buyero-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/buyero-io/llms/buyero-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buyero-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/buyero-io/mcp/buyero-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buyero-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/buyero-io/hosts/buyero-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/buyero-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/buyero-io/vendors/buyero-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/buyero-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/buyero-io/security/buyero-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buyero-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buyero.io/
- group: docs
  title: ''
  type: Documentation
  url: https://buyero.io/ai-agents
- group: agent
  title: ''
  type: LLMsTxt
  url: https://buyero.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://buyero.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://buyero.io/broker
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buyero.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buyero.io/privacy
created: '2026-12-24'
description: BUYERO is a buyer-first yacht sourcing and broker cooperation platform operated by ZENSAMIN PRIVATE COMPANY (Greece). It connects private yacht buyers with relevant yachts and approved yacht brokers through private buyer requests and a broker-to-broker exchange, and offers yacht price guidance and expert advisory. For AI agents and developers it publishes keyless, read-only JSON feeds of curated yacht inventory, published buyer requirements and services, an llms.txt overview, and a remote Model Context Protocol (MCP) server exposing public read-only tools.
examples:
- key_count: 4
  name: BUYERO Buyer Requests Response
  slug: buyero-io-buyer-requests-response
- key_count: 3
  name: BUYERO Services Response
  slug: buyero-io-services-response
- key_count: 6
  name: BUYERO Yachts Response
  slug: buyero-io-yachts-response
image: https://buyero.io/buyero-app-icon.png
layout: provider
mcp_servers:
- description: Official remote, keyless, read-only MCP server published by BUYERO, advertised in https://buyero.io/llms.txt and the AI agent documentation. Tool list below is what the live server returned to tools/l
  name: BUYERO MCP Server
  slug: buyero-mcp-server
modified: '2026-12-24'
name: BUYERO
nav: Providers
network: true
overview: 'BUYERO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Yachts, Marine, Marketplace, and Brokerage.


  BUYERO''s developer surface includes authentication, documentation, support, signup flow, and 10 more developer resources.'
plans:
- name: BUYERO Plans Pricing
  plan_count: 0
  slug: buyero-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: BUYERO Rate Limits
  slug: buyero-io-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.6
      score: 19.6
      weight: 0.15
    base: 20.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BUYERO Authentication
  slug: buyero-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BUYERO Domain Security
  slug: buyero-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: buyero-io
tags:
- Company
- Yachts
- Marine
- Marketplace
- Brokerage
- Data Feed
- MCP
website: https://buyero.io/
---
