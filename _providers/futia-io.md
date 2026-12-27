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
  href: https://artifacts.apis.io/futia-io/llms/futia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/futia-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/futia-io/mcp/futia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/futia-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/futia-io/hosts/futia-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/futia-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/futia-io/security/futia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://futia.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://futia.io/hoe-het-werkt
- group: commercial
  title: ''
  type: Pricing
  url: https://futia.io/pakketten
- group: operate
  title: ''
  type: Support
  url: https://futia.io/contact
- group: company
  title: ''
  type: About
  url: https://futia.io/over-ons
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the API host.
  evidence:
  - status: 0
    url: https://api.futia.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Futia is a Dutch digital agency that builds ready-made websites for local businesses using publicly available data such as Google reviews, opening hours, and services. They promise a fully functional site within 48 hours, offering a fixed annual fee covering design, hosting, and maintenance. The company emphasizes speed, local SEO, and a hands‑on approach, targeting entrepreneurs who lack an online presence. Futia operates primarily in the Netherlands, providing multilingual support (NL, EN, TR) and integrates WhatsApp contact for quick inquiries.
image: https://futia.io/vitrin-varlik/gorseller/og-kart.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at futia.io.
  name: Futia MCP Server
  slug: futia-io-mcp-yml
modified: '2026-11-09'
name: Futia
nav: Providers
network: true
overview: 'Futia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Web Development, Digital Agency, Netherlands, SEO, and Small Business.


  Futia''s developer surface includes getting-started guide, pricing, support, and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/futia-io/futia-io-2026-12-08T211131.png
security:
- kind: domain-security
  name: Futia Domain Security
  slug: futia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: futia-io
tags:
- Web Development
- Digital Agency
- Netherlands
- SEO
- Small Business
website: https://futia.io/
---
