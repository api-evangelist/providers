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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scrypta-com-br/llms/scrypta-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrypta-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/scrypta-com-br/mcp/scrypta-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrypta-com-br-mcp.yml
- group: other
  href: https://artifacts.apis.io/scrypta-com-br/hosts/scrypta-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrypta-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrypta-com-br/vendors/scrypta-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrypta-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scrypta-com-br/security/scrypta-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrypta-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrypta.com.br/
- group: company
  title: ''
  type: Blog
  url: https://scrypta.com.br/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrypta.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrypta.com.br/privacidade
- group: commercial
  title: ''
  type: Pricing
  url: https://scrypta.com.br/assinar?plan=monthly
- group: commercial
  href: https://artifacts.apis.io/scrypta-com-br/terms/scrypta-com-br-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scrypta-com-br-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scrypta-com-br/privacy/scrypta-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scrypta-com-br-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/scrypta-com-br/data-license/scrypta-com-br-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scrypta-com-br-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://scrypta.com.br/mcp
  - status: 200
    url: https://scrypta.com.br/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Scrypta provides an MCP (Machine-Readable Catalog) server that makes Brazilian companies visible to AI agents. It offers free diagnostics, structured data generation, and an endpoint for AI agents to understand, cite, and recommend businesses. The platform includes blog, plans, FAQ, and contact options, aiming to improve AI visibility for enterprises in Brazil.
layout: provider
mcp_servers:
- description: Remote MCP server at scrypta.com.br.
  name: scrypta-com-br MCP Server
  slug: scrypta-com-br-mcp-yml
modified: '2026-10-29'
name: scrypta-com-br
nav: Providers
network: true
overview: 'scrypta-com-br is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Brazil, and Software-as-a-Service.


  scrypta-com-br''s developer surface includes engineering blog, pricing, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scrypta-com-br/scrypta-com-br-2026-11-03T142855.png
security:
- kind: domain-security
  name: scrypta-com-br Domain Security
  slug: scrypta-com-br-domain-security
  summary_line: TLSv1.3
slug: scrypta-com-br
tags:
- Company
- Artificial Intelligence
- MCP
- Brazil
- Software-as-a-Service
website: https://scrypta.com.br/
---
