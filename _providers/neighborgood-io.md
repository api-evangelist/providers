---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Anonymous remote MCP server (streamable HTTP) that lets an agent read NeighborGood guides and its llms.txt, search and summarize public neighborgood.io pages from the sitemap, and review NeighborGood '
  name: NeighborGood Local Community Hub MCP
  slug: neighborgood-local-community-hub-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/neighborgood-io/plans/neighborgood-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neighborgood-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/neighborgood-io/llms/neighborgood-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neighborgood-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/neighborgood-io/mcp/neighborgood-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neighborgood-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/neighborgood-io/hosts/neighborgood-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neighborgood-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/neighborgood-io/integrations/neighborgood-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/neighborgood-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/neighborgood-io/vendors/neighborgood-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/neighborgood-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://neighborgood.io/
- group: auth
  href: https://artifacts.apis.io/neighborgood-io/security/neighborgood-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neighborgood-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://neighborgood.io/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neighborgood.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neighborgood.io/terms
created: '2026-12-25'
description: NeighborGood is a neighborhood community app (web, iOS and Android) that matches people with nearby neighbors who share their interests, surfaces local events and recommendations, helps coordinate carpooling, childcare and eldercare, and lets members invite nearby households with printed 4x6 invitation postcards fulfilled through Vistaprint. It is part of the Persist Ventures portfolio and publishes an anonymous remote MCP server ("NeighborGood Local Community Hub MCP", listed in the official MCP Registry as io.github.FlicLabs/neighborgood) for reading its guides, public pages and plans.
image: https://neighborgood.io/ogimage.png
layout: provider
mcp_servers:
- description: Remote MCP server at rsio-portfolio-mcp.cuelayer.workers.dev; 5 tools listed.
  name: NeighborGood MCP Server
  slug: neighborgood-mcp
modified: '2026-12-25'
name: NeighborGood
nav: Providers
network: true
overview: 'NeighborGood is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Community, Neighborhoods, Local Discovery, and Social Network.


  NeighborGood''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: NeighborGood Plans Pricing
  plan_count: 1
  slug: neighborgood-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: NeighborGood Rate Limits
  slug: neighborgood-io-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NeighborGood Domain Security
  slug: neighborgood-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neighborgood-io
tags:
- Company
- Community
- Neighborhoods
- Local Discovery
- Social Network
- MCP
- Postcards
website: https://neighborgood.io/
---
