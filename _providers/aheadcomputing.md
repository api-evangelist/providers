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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/aheadcomputing/security/aheadcomputing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aheadcomputing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aheadcomputing.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aheadcomputing.com/blog
- group: company
  title: ''
  type: News
  url: https://www.aheadcomputing.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aheadcomputing.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.aheadcomputing.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.aheadcomputing.com/careers
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/aheadcomputing_stock/
- group: other
  href: https://artifacts.apis.io/aheadcomputing/privacy/aheadcomputing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aheadcomputing-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: AheadComputing licenses 64-bit RISC-V CPU core designs (silicon IP) to chip makers rather than shipping software, and its entire web presence is a seven-page Webflow marketing site — home, markets, team, careers, blog, news, contact — with no developer, docs, or API section, and no docs./api./developer. subdomain resolving in DNS at all.
  evidence:
  - status: 200
    url: https://www.aheadcomputing.com/
  - status: 404
    url: https://www.aheadcomputing.com/openapi.json
  - status: 404
    url: https://www.aheadcomputing.com/.well-known/agent-card.json
  - status: 404
    url: https://www.aheadcomputing.com/.well-known/security.txt
  - status: 404
    url: https://www.aheadcomputing.com/docs
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: AheadComputing Inc. is a Portland, Oregon fabless semiconductor startup founded in 2024 by former Intel CPU architects — CEO Debbie Marr, Jonathon Pearce, Mark Dechene and Srikanth Srinivasan — that designs and licenses high-performance 64-bit RISC-V application processor cores. The company markets a clean-slate, massive out-of-order "big core" architecture aimed at eliminating per-core CPU bottlenecks for AI, cloud, client, mobile and edge workloads, and has raised roughly $53M across a $21.5M seed and a $30M Seed2 round co-led by Eclipse, Toyota Ventures and Cambium. Its product is silicon IP licensed to chip designers rather than software, so it publishes no public API, developer portal, SDK or machine-readable contract.
image: https://cdn.prod.website-files.com/6909ebc0bb1e997f5360fd6a/695be60fcabc7b3e07a37ab0_webflow_webclip.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.aheadcomputing.com over HTTP.
  name: AheadComputing MCP Server
  slug: aheadcomputing
modified: '2026-08-06'
name: AheadComputing
nav: Providers
network: true
overview: 'AheadComputing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, RISC-V, CPU, and Processors.


  AheadComputing''s developer surface includes engineering blog, product news, and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 53.3
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aheadcomputing/aheadcomputing-2026-08-07T161048.png
security:
- kind: domain-security
  name: AheadComputing Domain Security
  slug: aheadcomputing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aheadcomputing
tags:
- Company
- Semiconductors
- RISC-V
- CPU
- Processors
- Silicon IP
- Hardware
- AI Infrastructure
- Data Center
website: https://www.aheadcomputing.com/
---
