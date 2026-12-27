---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (the Plai AI connector) that lets AI apps such as Claude and ChatGPT work with a Plai account: see spend, impressions, clicks, conversions and cost per result by p'
  name: Plai MCP Server
  slug: plai-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/plai/mcp/plai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plai-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/plai/plans/plai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/plai/authentication/plai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plai/scopes/plai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/plai/well-known/plai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plai-well-known.yml
- group: other
  href: https://artifacts.apis.io/plai/hosts/plai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plai-hosts.yml
- group: build
  href: https://artifacts.apis.io/plai/integrations/plai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plai/vendors/plai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.plai.io/start-here-agencies
- group: docs
  title: ''
  type: Documentation
  url: https://help.plai.io/
- group: company
  title: ''
  type: Website
  url: https://www.plai.io/
- group: operate
  title: ''
  type: Support
  url: https://help.plai.io
- group: company
  title: ''
  type: Blog
  url: https://www.plai.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plai.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://grow.plai.io/?isSignup=true
- group: start
  title: ''
  type: Login
  url: https://www.plai.io/log-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plai.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plai.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.plai.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.plai.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plaiio/
- group: auth
  href: https://artifacts.apis.io/plai/security/plai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plai-domain-security.yml
created: '2026-12-23'
description: 'Plai is a Y Combinator-backed AI ad platform for local businesses, brands and agencies: it creates, launches and optimizes ad campaigns across Meta, Google, TikTok, LinkedIn, Snapchat, Spotify, Microsoft/Bing and ChatGPT Ads from one place, generates ad copy, images and video with AI, schedules organic social posts, and offers a white-label edition with client billing and a GoHighLevel embed for agencies. Its public machine surface is a remote MCP server (the Plai AI connector) that lets Claude and ChatGPT read ad results, plan campaigns, change budgets and write ad text over OAuth; a broader API is offered only on its custom, contact-sales tier.'
image: https://cdn.prod.website-files.com/6798ff28c64131df111e57cc/6853af7de3f3b9edee5cb249_Plai%20ai%20marketing%20tool.png
layout: provider
mcp_servers:
- description: Plai's remote MCP "AI connector" lets AI apps such as Claude and ChatGPT work with a Plai account -- read ad results, plan Meta website-traffic and Google Search campaigns (with a preview before anyth
  name: Plai MCP server (AI connector)
  slug: plai
modified: '2026-12-23'
name: Plai
nav: Providers
network: true
overview: 'Plai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Artificial Intelligence, Marketing, and Digital Advertising.


  Plai''s developer surface includes authentication, getting-started guide, documentation, support, engineering blog, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Plai Plans Pricing
  plan_count: 8
  slug: plai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Plai Rate Limits
  slug: plai-rate-limits
scopes:
- name: Plai Scopes
  scope_count: 6
  slug: plai-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 15.1
      score: 28.6
      weight: 0.15
    base: 27.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plai Authentication
  slug: plai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Plai Domain Security
  slug: plai-domain-security
  summary_line: TLSv1.3
slug: plai
tags:
- Company
- Advertising
- Artificial Intelligence
- Marketing
- Digital Advertising
- White Label
- MCP
- Agencies
website: https://www.plai.io/
---
