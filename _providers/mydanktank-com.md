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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only remote MCP server (streamable HTTP) advertised in the official MCP Registry as io.github.KeyanGroup/mydanktank, serving the MyDankTank product catalog, Journal, policy and machine metadata f
  name: MyDankTank Public Information MCP
  slug: mydanktank-public-information-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/mydanktank-com/llms/mydanktank-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mydanktank-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mydanktank-com/mcp/mydanktank-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mydanktank-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/mydanktank-com/hosts/mydanktank-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mydanktank-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mydanktank-com/security/mydanktank-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mydanktank-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mydanktank.com/
- group: operate
  title: ''
  type: Support
  url: https://mydanktank.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mydanktank.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://mydanktank.com/category/journal/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mydanktank.com/privacy-policy/
created: '2026-12-23'
description: MyDankTank (Dank Tank) is an online cannabis product catalog and retail store for adults 21 and older, selling vaporizer cartridges, concentrates, flower, edibles and devices through a WooCommerce storefront at mydanktank.com. Its only machine-facing surface is a read-only remote MCP server, "MyDankTank Public Information MCP", listed in the official MCP Registry, which exposes the catalog, Journal, policies and machine metadata; the site also publishes an SEO-generated llms.txt.
layout: provider
mcp_servers:
- description: Read-only MyDankTank catalog, Journal, policy, and machine metadata service for adults 21+.
  name: MyDankTank Public Information MCP
  slug: mydanktank-public-information-mcp
modified: '2026-12-23'
name: MyDankTank
nav: Providers
network: true
overview: 'MyDankTank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, E-Commerce, Retail, MCP, and Vaporizers.


  MyDankTank''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyDankTank Domain Security
  slug: mydanktank-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mydanktank-com
tags:
- Cannabis
- E-Commerce
- Retail
- MCP
- Vaporizers
- Consumer
website: https://mydanktank.com/
---
