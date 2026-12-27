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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, AI‑readable directory of local businesses across Southeast Asia via the MCP endpoint.
  name: Booyah Index API
  slug: booyah-index-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/getbooyah-com/llms/getbooyah-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbooyah-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getbooyah-com/mcp/getbooyah-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getbooyah-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getbooyah-com/well-known/getbooyah-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbooyah-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbooyah-com/hosts/getbooyah-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbooyah-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getbooyah-com/vendors/getbooyah-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getbooyah-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbooyah.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbooyah.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://getbooyah.com/th/blog
- group: auth
  href: https://artifacts.apis.io/getbooyah-com/security/getbooyah-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbooyah-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbooyah.com/
coverage:
  checked: '2026-11-09'
  detail: Provider only offers an MCP endpoint without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://getbooyah.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Booyah! (legal name Greenstead Co., Ltd.) is a Thailand‑based digital agency offering AI‑enhanced SEO, local business listings, and Google Maps blueprint services across Southeast Asia. They provide a platform for businesses to improve online visibility, manage listings, and leverage AI tools for rapid growth, targeting small‑to‑medium enterprises with affordable, results‑driven packages.
image: https://getbooyah.com/og/og-th.png
layout: provider
mcp_servers:
- description: Remote MCP server at getbooyah.com.
  name: Booyah! MCP Server
  slug: getbooyah-com-mcp-yml
modified: '2026-11-09'
name: Booyah!
nav: Providers
network: true
overview: 'Booyah! is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, SEO, Digital Agency, and Southeast Asia.


  Booyah!''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getbooyah-com/getbooyah-com-2026-12-08T212004.png
security:
- kind: domain-security
  name: Booyah! Domain Security
  slug: getbooyah-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getbooyah-com
tags:
- Company
- Artificial Intelligence
- SEO
- Digital Agency
- Southeast Asia
website: https://getbooyah.com/
---
