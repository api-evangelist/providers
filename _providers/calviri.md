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
    auth_clarity: bearer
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
    mcp_server: platform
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An anonymous Model Context Protocol endpoint served from Calviri's own host at https://www.calviri.com/_api/mcp. It is the standard Wix "Site Visitor Assistant" server that the Wix platform provisions
  name: Calviri Site MCP
  slug: calviri-site-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/calviri/security/calviri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calviri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.calviri.com/
- group: company
  title: ''
  type: About
  url: https://www.calviri.com/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.calviri.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.calviri.com/careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.calviri.com/investor-relations
- group: other
  title: ''
  type: Products
  url: https://www.calviri.com/ourproducts
- group: other
  title: ''
  type: Science
  url: https://www.calviri.com/our-science
- group: other
  title: ''
  type: Email
  url: mailto:info@calviri.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/calviri
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCQF7bNAdJWrIYyhNO7RNaKg
- group: company
  title: ''
  type: Twitter
  url: https://x.com/CalviriSciences
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/calviri_stock/
- group: agent
  href: https://artifacts.apis.io/calviri/llms/calviri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calviri-llms.txt
- group: agent
  href: https://artifacts.apis.io/calviri/mcp/calviri-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/calviri-mcp.yml
- group: auth
  href: https://artifacts.apis.io/calviri/authentication/calviri-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calviri-authentication.yml
created: '2026-08-09'
description: Calviri is a Phoenix, Arizona biotechnology company, founded in 2017, that develops multi-cancer diagnostic tests and therapeutic and preventative cancer vaccines for dogs and people. Its science rests on RNA-Error Derived Neoantigens (REDNs) — abnormal proteins thrown off by the error-prone RNA processing of tumor cells — which Calviri builds as peptides on semiconductor chips and then queries against an individual's blood for antibody responses, using those antibodies as sensitive biomarkers of cancer. Its lead product, StageOne Plus, is a canine multi-cancer blood test designed to detect stage 1 disease before signs appear, alongside a pipeline of canine and human therapeutic and preventative vaccines and a preventative-vaccine trial (VACCS) that enrolled 800+ dogs. Calviri is a life-sciences company with no developer program, no product API and no developer portal; the only machine-readable surface on calviri.com is the Wix-platform-generated llms.txt and the anonymous site
  MCP endpoint it advertises.
image: https://static.wixstatic.com/media/0c6e92_2823fb63b9514e718b52ff84460faf97~mv2.png/v1/fill/w_192,h_192,lg_1,usm_0.66_1.00_0.01/0c6e92_2823fb63b9514e718b52ff84460faf97~mv2.png
layout: provider
mcp_servers:
- description: Calviri serves a live, anonymous Model Context Protocol endpoint from its own host at https://www.calviri.com/_api/mcp. The endpoint is PLATFORM-PROVIDED by Wix (calviri.com is a Wix site) rather than
  name: Calviri MCP Server
  slug: calviri-site-visitor-assistant
modified: '2026-08-09'
name: Calviri
nav: Providers
network: true
overview: 'Calviri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Health, and Cancer Diagnostics.


  Calviri''s developer surface includes YouTube channel, authentication, and 14 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calviri/calviri-2026-09-02T145008.png
security:
- kind: authentication
  name: Calviri Authentication
  slug: calviri-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Calviri Domain Security
  slug: calviri-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calviri
tags:
- Company
- Biotechnology
- Life Sciences
- Health
- Cancer Diagnostics
- Vaccines
- Veterinary
- Animal Health
- Research
website: https://www.calviri.com/
---
