---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted, read-only Model Context Protocol server exposing MatchPal football data to AI assistants: team and player search, fixtures with TV channels by country, where to watch a match, match detail wit'
  name: MatchPal MCP Server
  slug: matchpal-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/matchpal-io/rate-limits/matchpal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matchpal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/matchpal-io/plans/matchpal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matchpal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/matchpal-io/conventions/matchpal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matchpal-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/matchpal-io/authentication/matchpal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matchpal-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/matchpal-io/lifecycle/matchpal-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/matchpal-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/matchpal-io/llms/matchpal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matchpal-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/matchpal-io/mcp/matchpal-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/matchpal-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/matchpal-io/hosts/matchpal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matchpal-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/matchpal-io/integrations/matchpal-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/matchpal-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/matchpal-io/vendors/matchpal-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matchpal-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/matchpal-io/packages/matchpal-io-packages.yml
  title: ''
  type: SDKs
  url: packages/matchpal-io-packages.yml
- group: build
  href: https://artifacts.apis.io/matchpal-io/packages/matchpal-io-packages.yml
  title: ''
  type: Packages
  url: packages/matchpal-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/matchpal-io/security/matchpal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matchpal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matchpal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.matchpal.io/docs
- group: company
  title: ''
  type: Blog
  url: https://matchpal.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://matchpal.io/news
- group: company
  title: ''
  type: Partners
  url: https://matchpal.io/partners
- group: company
  title: ''
  type: About
  url: https://matchpal.io/about
- group: operate
  title: ''
  type: Support
  url: https://matchpal.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matchpal.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matchpal.io/terms
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/11ewis/matchpal-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://matchpal.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://matchpal.io/privacy
created: '2026-12-25'
description: 'MatchPal (MatchPal Ltd, UK) is a football (soccer) scores and TV guide service: live scores, kick-off times and the TV channel showing each match in the UK and over 100 countries, plus line-ups, statistics, model predictions, league tables, transfers, injuries and aggregated news, delivered on matchpal.io, iPhone and Android apps, a Reddit app and a Discord bot. Its developer surface is a free, hosted, read-only Model Context Protocol server (Streamable HTTP, no authentication) listed in the official MCP Registry and the Claude connectors directory.'
image: https://raw.githubusercontent.com/11ewis/matchpal-mcp/main/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.matchpal.io over streamable HTTP; 15 tools listed.
  name: MatchPal MCP server
  slug: matchpal
modified: '2026-12-25'
name: MatchPal
nav: Providers
network: true
overview: 'MatchPal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Football, Sports, Sports Data, and Live Scores.


  MatchPal''s developer surface includes authentication, documentation, engineering blog, support, and 21 more developer resources.'
plans:
- name: MatchPal Plans Pricing
  plan_count: 1
  slug: matchpal-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: MatchPal Rate Limits
  slug: matchpal-io-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 24.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MatchPal Authentication
  slug: matchpal-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MatchPal Domain Security
  slug: matchpal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matchpal-io
tags:
- Company
- Football
- Sports
- Sports Data
- Live Scores
- TV Listings
- MCP
- Predictions
website: https://matchpal.io/
---
