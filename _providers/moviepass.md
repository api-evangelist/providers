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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.moviepass.com
- group: start
  title: ''
  type: SignUp
  url: https://app.moviepass.com/register/basic
- group: commercial
  title: ''
  type: Pricing
  url: https://www.moviepass.com/plans
- group: operate
  title: ''
  type: Support
  url: https://www.moviepass.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moviepass.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moviepass.com/privacy
- group: agent
  href: https://artifacts.apis.io/moviepass/mcp/moviepass-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moviepass-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moviepass/llms/moviepass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moviepass-llms.txt
- group: auth
  href: https://artifacts.apis.io/moviepass/security/moviepass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moviepass-domain-security.yml
created: '2026-07-17'
description: 'MoviePass is a consumer movie-theater subscription service that lets members see films in theaters nationwide for a low monthly fee. The relaunched service (led by co-founder Stacy Spikes after reacquiring the brand) uses a credit-based system: members choose a monthly plan, earn credits, and redeem them for showtimes at over 4,000 participating US theaters, including major chains and independent cinemas, with plans starting around $10/month and no long-term commitment. Members browse showtimes and book through the MoviePass iOS and Android apps. MoviePass was surfaced in the API Evangelist network as a portfolio company of Canaan Partners; it is a direct-to-consumer app business and does not publish a traditional public developer API. Its marketing site is Wix-powered and exposes a hosted Wix Site MCP server plus an llms.txt for agentic access to public site content.'
image: https://static.wixstatic.com/media/f5d875_a9c258a5531b44a58f56443581eb7a9b~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.moviepass.com over HTTP; 10 tools listed.
  name: Moviepass MCP Server
  slug: moviepass
modified: '2026-07-20'
name: Moviepass
nav: Providers
network: true
overview: 'Moviepass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Movies, Entertainment, Subscription, and Consumer.


  Moviepass'' developer surface includes signup flow, pricing, support, and 6 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.35
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moviepass/moviepass-2026-08-07T184400.png
security:
- kind: domain-security
  name: Moviepass Domain Security
  slug: moviepass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moviepass
tags:
- Company
- Movies
- Entertainment
- Subscription
- Consumer
- Streaming and Media
- Ticketing
website: https://www.moviepass.com
---
