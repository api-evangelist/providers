---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server advertised in the Somos Internet llms.txt. It is the Wix platform Site Visitor Assistant generated for the Wix-hosted somosinternet.com site: anonymous, read-mostl'
  name: Somos Internet Site MCP
  slug: somos-internet-site-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/somos/plans/somos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/somos-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/somos/llms/somos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/somos-llms.txt
- group: agent
  href: https://artifacts.apis.io/somos/mcp/somos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/somos-mcp.yml
- group: auth
  href: https://artifacts.apis.io/somos/well-known/somos-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/somos-api-security.txt
- group: agent
  href: https://artifacts.apis.io/somos/well-known/somos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/somos-well-known.yml
- group: other
  href: https://artifacts.apis.io/somos/hosts/somos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/somos-hosts.yml
- group: other
  href: https://artifacts.apis.io/somos/vendors/somos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/somos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/somos/security/somos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.somosinternet.com/
- group: company
  title: ''
  type: Blog
  url: https://www.somosinternet.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.somosinternet.com/planes-y-tarifas
- group: operate
  title: ''
  type: Support
  url: https://www.somosinternet.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.somosinternet.com/terminos-y-condiciones-web
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.somosinternet.com/legal/terminos-condiciones-internet-prepago
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.somosinternet.com/legal/politica-tratamiento-datos
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.somosinternet.com/legal/politica-tratamiento-datos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/somos-internet/
created: '2026-12-23'
description: Somos Internet (SOMOS NETWORKS COLOMBIA S.A.S.) is a Y Combinator-backed Colombian fiber-to-the-home internet provider serving households, businesses, builders and residential buildings in Medellín, Bogotá, Rionegro, Sabaneta and Caldas, with prepaid symmetric fiber plans, an optional Somos TV add-on, 24/7 support and no permanence clauses. It publishes no developer API; its Wix-hosted website advertises a platform-provided site MCP server in its llms.txt that lets AI agents read site content anonymously.
image: https://static.wixstatic.com/media/f0f48d_6a538b5365314e698ef25fa2a7a9713a%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/f0f48d_6a538b5365314e698ef25fa2a7a9713a%7Emv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.somosinternet.com; 10 tools listed.
  name: Somos Internet site MCP server
  slug: site-visitor-assistant-for-site-somos-internet-https-www-somosinternet-com-api-mcp
modified: '2026-12-23'
name: Somos Internet
nav: Providers
network: true
overview: 'Somos Internet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internet Service Provider, Fiber Optics, Telecommunications, and Colombia.


  Somos Internet''s developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Somos Internet Plans Pricing
  plan_count: 9
  slug: somos-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Somos Internet Rate Limits
  slug: somos-rate-limits
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 20.4
      score: 21.9
      weight: 0.15
    base: 23.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Somos Internet Domain Security
  slug: somos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: somos
tags:
- Company
- Internet Service Provider
- Fiber Optics
- Telecommunications
- Colombia
- Broadband
- MCP
website: https://www.somosinternet.com/
---
