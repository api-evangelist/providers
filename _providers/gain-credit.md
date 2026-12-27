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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://gaincredit.com/
- group: company
  title: ''
  type: About
  url: https://gaincredit.com/about/
- group: company
  title: ''
  type: Blog
  url: https://gaincredit.com/news-events/
- group: company
  title: ''
  type: BlogRSS
  url: https://gaincredit.com/feed/
- group: company
  title: ''
  type: InvestorRelations
  url: https://gaincredit.com/investor-relations/
- group: company
  title: ''
  type: Careers
  url: https://gaincredit.com/join-us/
- group: auth
  href: https://artifacts.apis.io/gain-credit/security/gain-credit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gain-credit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gain-credit/llms/gain-credit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gain-credit-llms.txt
created: '2026-07-17'
description: GAIN Credit is a market-leading fintech providing responsible, AI-powered credit solutions for people underserved by traditional banks and lenders. The company combines deep financial expertise with advanced, AI-enabled credit-decisioning technology to offer affordable consumer lending, with funds disbursed within roughly 90 seconds of approval. GAIN Credit operates three consumer lending brands — Lending Stream, Drafty, and Afforda — serving the underserved credit market primarily in the UK, with operations across the US and India. Backed by QED Investors, Crosslink Capital, and Mohr Davidow. This corporate profile publishes no public developer API surface; it was surfaced as a QED Investors portfolio company and enriched by the API Evangelist pipeline.
image: https://gaincredit.com/wp-content/uploads/2025/09/GC-Black-logo-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at gaincredit.com over HTTP.
  name: Gain Credit MCP Server
  slug: gain-credit
modified: '2026-07-19'
name: Gain Credit
nav: Providers
network: true
overview: 'Gain Credit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit, Lending, Fintech, and Financial Services.


  Gain Credit''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance:
    mcp: site-plugin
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
screenshot: https://apis.io/screenshots/gain-credit/gain-credit-2026-07-25T215355.png
security:
- kind: domain-security
  name: Gain Credit Domain Security
  slug: gain-credit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gain-credit
tags:
- Company
- Credit
- Lending
- Fintech
- Financial Services
- Consumer Finance
- Financial Inclusion
website: https://gaincredit.com/
---
