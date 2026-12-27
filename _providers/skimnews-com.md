---
access_model:
  confidence: medium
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only, unauthenticated remote MCP server (Streamable HTTP) advertised in skimnews.com/llms.txt for querying SkimNews from AI assistants. A live tools/list on 2026-11-30 (server SkimNews 4.0.10, pr
  name: SkimNews MCP Server
  slug: skimnews-mcp-server
artifact_total: 16
common:
- group: commercial
  href: https://artifacts.apis.io/skimnews-com/plans/skimnews-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skimnews-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skimnews-com/conventions/skimnews-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skimnews-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skimnews-com/authentication/skimnews-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skimnews-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skimnews-com/lifecycle/skimnews-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skimnews-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/skimnews-com/llms/skimnews-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skimnews-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/skimnews-com/mcp/skimnews-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skimnews-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/skimnews-com/hosts/skimnews-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skimnews-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skimnews-com/vendors/skimnews-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skimnews-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skimnews-com/security/skimnews-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skimnews-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skimnews.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skimnews.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skimnews.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://skimnews.com/llms.txt
- group: other
  title: ''
  type: RSS
  url: https://skimnews.com/rss.xml
- group: company
  title: ''
  type: About
  url: https://skimnews.com/about
created: '2026-11-30'
description: SkimNews is an independent, self-funded daily news summary service published by Samant LLC. It reads more than a hundred outlets such as BBC, The New York Times, the Financial Times and The Guardian across seven beats (geopolitics, tech and AI, finance, health, energy, sports and culture) and turns each story into a short AI-generated summary with a one-clause 'why it matters' line and links back to every source. It offers a free website, a daily email newsletter, an RSS feed, a Telegram bot, and an llms.txt that advertises a read-only, unauthenticated MCP server at skimnews.com/mcp for querying top stories, searching stories and retrieving story and entity details.
examples:
- key_count: 3
  name: SkimNews Mcp Initialize
  slug: skimnews-com-mcp-initialize
- key_count: 3
  name: SkimNews Mcp Tools List
  slug: skimnews-com-mcp-tools-list
image: https://skimnews.com/og-image.png
json_schemas:
- name: get_entity_file input
  property_count: 1
  slug: skimnews-com-get-entity-file-input
- name: Skimnews Com Get Entity File Output
  property_count: 12
  slug: skimnews-com-get-entity-file-output
- name: get_story_detail input
  property_count: 1
  slug: skimnews-com-get-story-detail-input
- name: Skimnews Com Get Story Detail Output
  property_count: 17
  slug: skimnews-com-get-story-detail-output
- name: get_top_stories input
  property_count: 2
  slug: skimnews-com-get-top-stories-input
- name: Skimnews Com Get Top Stories Output
  property_count: 4
  slug: skimnews-com-get-top-stories-output
- name: search_stories input
  property_count: 4
  slug: skimnews-com-search-stories-input
- name: Skimnews Com Search Stories Output
  property_count: 5
  slug: skimnews-com-search-stories-output
layout: provider
mcp_servers:
- description: Remote MCP server at skimnews.com over streamable HTTP; 4 tools listed.
  name: SkimNews
  slug: skimnews
modified: '2026-11-30'
name: SkimNews
nav: Providers
network: true
overview: 'SkimNews is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, News, News Aggregation, AI Summarization, and Media.


  SkimNews'' developer surface includes authentication and 14 more developer resources.'
plans:
- name: SkimNews Plans Pricing
  plan_count: 1
  slug: skimnews-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: SkimNews Rate Limits
  slug: skimnews-com-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 20.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.79
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SkimNews Authentication
  slug: skimnews-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SkimNews Domain Security
  slug: skimnews-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: skimnews-com
tags:
- Company
- News
- News Aggregation
- AI Summarization
- Media
- MCP
- RSS
- Newsletters
website: https://skimnews.com/
---
