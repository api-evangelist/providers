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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 16.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://dupe.com/
- group: company
  title: ''
  type: Blog
  url: https://dupe.com/blog
- group: operate
  title: ''
  type: Support
  url: https://dupe.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dupe.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dupe.com/terms
- group: agent
  href: https://artifacts.apis.io/dupe/llms/dupe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dupe-llms.txt
- group: agent
  href: https://artifacts.apis.io/dupe/mcp/dupe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dupe-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dupe/security/dupe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dupe-domain-security.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dupe.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Dupe.com is a free AI-powered visual search engine and product-comparison platform that finds near-identical, lower-priced alternatives ("dupes") to designer and higher-priced products. Users paste any product URL, upload an image, or type a description, and Dupe's visual matching surfaces similar items from thousands of online retailers at up to 90% less — spanning furniture, home decor, fashion, footwear, beauty, and more. The service also offers AI research reports, room/outfit restyling, a Chrome extension, an iOS app, and a $DUPE rewards program, and it earns revenue through affiliate commissions at no extra cost to users. Dupe additionally operates a hosted Model Context Protocol (MCP) server so AI assistants can search its catalog programmatically. Backed by Kindred Ventures.
image: https://dupe.com/android-chrome-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dupe.com over HTTP; 7 tools listed.
  name: Dupe MCP Server
  slug: dupe-mcp
modified: '2026-07-18'
name: Dupe
nav: Providers
network: true
overview: 'Dupe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopping, E-Commerce, Retail, and Visual Search.


  Dupe''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 8.49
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
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dupe/dupe-2026-07-25T212515.png
security:
- kind: domain-security
  name: Dupe Domain Security
  slug: dupe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dupe
tags:
- Company
- Shopping
- E-Commerce
- Retail
- Visual Search
- Product Discovery
- Artificial Intelligence
- Affiliates
- MCP
website: https://dupe.com/
---
