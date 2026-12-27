---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://percolata.com'', ''status'': 301, ''note'': ''declared website redirects to https://percolata.wixsite.com/percolata — a different registrable domain (percolata.com -> wixsite.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: http://percolata.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/percolata
- group: agent
  href: https://artifacts.apis.io/percolata/mcp/percolata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/percolata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/percolata/llms/percolata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/percolata-llms.txt
- group: auth
  href: https://artifacts.apis.io/percolata/security/percolata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/percolata-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.percolata.com/contact-form
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.percolata.com/terms-of-policy
created: '2026-07-17'
description: Percolata is a Palo Alto, California predictive-analytics company that applies machine learning to help retailers optimize labor scheduling and marketing spend. Its platform forecasts hourly sales, in-store traffic, and takeout demand to drive staffing optimization and marketing budget allocation, with published claims of 4x higher forecast accuracy, 10-20% same-store sales lift, and a forecast-accuracy guarantee. Named customers include 7-Eleven, Uniqlo, and Telefonica. The company is backed by Andreessen Horowitz (a16z) and Google Ventures (GV). Percolata does not publish a public developer portal or REST API reference; its retail platform is delivered as a managed product with custom application integration. The percolata.com marketing site is now served by Wix, which provisions a live, first-party Model Context Protocol (MCP) endpoint and an llms.txt for agentic access to public site content.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/percolata.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.percolata.com over HTTP; 7 tools listed.
  name: Percolata MCP Server
  slug: percolata-site-mcp
modified: '2026-07-20'
name: Percolata
nav: Providers
network: true
overview: 'Percolata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Analytics, Machine Learning, and Predictive Analytics.


  Percolata''s developer surface includes support and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/percolata/percolata-2026-09-02T151036.png
security:
- kind: domain-security
  name: Percolata Domain Security
  slug: percolata-domain-security
  summary_line: TLSv1.3
slug: percolata
tags:
- Company
- Retail
- Analytics
- Machine Learning
- Predictive Analytics
- Workforce Optimization
- Marketing Optimization
website: http://percolata.com
---
