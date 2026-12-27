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
    agentic_commerce: platform
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/alltrails/llms/alltrails-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alltrails-llms.txt
- group: agent
  href: https://artifacts.apis.io/alltrails/well-known/alltrails-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alltrails-well-known.yml
- group: other
  href: https://artifacts.apis.io/alltrails/hosts/alltrails-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alltrails-hosts.yml
- group: build
  href: https://artifacts.apis.io/alltrails/integrations/alltrails-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alltrails-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alltrails/vendors/alltrails-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alltrails-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alltrails.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.alltrails.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alltrails.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.alltrails.com/press
- group: start
  title: ''
  type: Login
  url: https://www.alltrails.com/shopify/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.alltrails.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.alltrails.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alltrails
- group: agent
  href: https://artifacts.apis.io/alltrails/mcp/alltrails-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alltrails-mcp.yml
- group: auth
  href: https://artifacts.apis.io/alltrails/security/alltrails-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alltrails-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alltrails.com
coverage:
  checked: '2026-12-12'
  detail: AllTrails website provides no developer portal or API documentation
  evidence:
  - status: 200
    url: https://www.alltrails.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AllTrails is an outdoor recreation platform for discovering, mapping, and navigating hiking, trail running, mountain biking, and backpacking routes. It offers a searchable database of hundreds of thousands of trails worldwide with maps, elevation profiles, community reviews, photos, and conditions, plus GPS turn-by-turn navigation, offline downloadable maps, and route planning through its AllTrails+ subscription. AllTrails is a consumer mobile and web application; it does not publish a public developer API program, and its web surface is served behind a Cloudflare WAF that blocks automated discovery. This profile was surfaced as a portfolio company of 500 Global and enriched with the verifiable public signals available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alltrails.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: AllTrails MCP Server
  slug: alltrails-mcp
modified: '2026-07-17'
name: AllTrails
nav: Providers
network: true
overview: 'AllTrails is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Outdoor Recreation, Trails, Hiking, and Maps.


  AllTrails'' developer surface includes support, changelog, engineering blog, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 19.0
  previous_composite: 14.6
  provenance:
    mcp: third-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alltrails/alltrails-2026-07-25T195723.png
security:
- kind: domain-security
  name: AllTrails Domain Security
  slug: alltrails-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alltrails
tags:
- Company
- Outdoor Recreation
- Trails
- Hiking
- Maps
- Navigation
- GPS
- Consumer App
website: https://www.alltrails.com
---
