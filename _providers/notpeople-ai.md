---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Free, anonymous remote MCP server (Streamable HTTP) exposing NotPeople''s X and Reddit tools: shadowban checks, influencer vetting, monetization-pause reads, thread unrolling, post data, character coun'
  name: NotPeople Tools MCP
  slug: notpeople-tools-mcp
- description: 'Public, no-sign-in remote MCP server for the Celebex creator marketplace: filter codes, catalogue search, a creator''s public card with prices, and a campaign budget planner.'
  name: Celebex MCP
  slug: celebex-mcp
- description: 'OAuth-protected remote MCP server acting on a brand''s Celebex account: list creators, build a campaign, add creators and invite a pool. It cannot pay or move money.'
  name: Celebex Brand Account MCP
  slug: celebex-account-mcp
- description: 'Paid remote MCP server (Lite and Pro plans) that runs a creator''s own X and Reddit growth from Claude Code, Codex or Grok Build: trends, drafts in the creator''s voice, clips, articles, weekly plans an'
  name: NotPeople MCP
  slug: notpeople-mcp
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/notpeople-ai/plans/notpeople-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notpeople-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/notpeople-ai/authentication/notpeople-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notpeople-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/notpeople-ai/scopes/notpeople-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/notpeople-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/notpeople-ai/conformance/notpeople-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notpeople-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notpeople-ai/llms/notpeople-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notpeople-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/notpeople-ai/llms/notpeople-ai-celebex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notpeople-ai-celebex-llms.txt
- group: agent
  href: https://artifacts.apis.io/notpeople-ai/mcp/notpeople-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/notpeople-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/notpeople-ai/well-known/notpeople-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notpeople-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/notpeople-ai/hosts/notpeople-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/notpeople-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/notpeople-ai/integrations/notpeople-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/notpeople-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/notpeople-ai/vendors/notpeople-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/notpeople-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/notpeople-ai/security/notpeople-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notpeople-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notpeople.ai/
- group: company
  title: ''
  type: Blog
  url: https://notpeople.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notpeople.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notpeople.ai/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://notpeople.ai/legal/media
- group: commercial
  title: ''
  type: Pricing
  url: https://notpeople.ai/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://notpeople.ai/mcp/setup
- group: docs
  title: ''
  type: Documentation
  url: https://notpeople.ai/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://notpeople.ai/contact
- group: company
  title: ''
  type: About
  url: https://notpeople.ai/about
- group: start
  title: ''
  type: SignUp
  url: https://celebex.notpeople.ai/creators
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/notpeopleaiagent/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/notpeople-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://notpeople.ai/legal/privacy
created: '2026-12-24'
description: 'NotPeople (NotPeople Inc, Wilmington, Delaware) is an influencer marketing agency for X that shortlists creators, briefs them, times their posts and reports views against the contract. It also runs Celebex, a marketplace where brands book X creators in AI, crypto and tech at creator-set prices, and the NotPeople MCP, a paid growth agent for Claude Code, Codex or Grok Build that drafts in the creator''s voice and posts through a local browser. Its agent surface is a set of remote MCP servers: a free, anonymous NotPeople Tools MCP for X and Reddit checks, a public Celebex catalogue MCP, and OAuth-protected Celebex brand-account and paid NotPeople MCP servers.'
image: https://notpeople.ai/brand/notpeople-mark-1024.png
layout: provider
mcp_servers:
- description: Remote MCP server at notpeople.ai over streamable HTTP; 13 tools listed.
  name: NotPeople MCP Server
  slug: ai-notpeople-site
modified: '2026-12-24'
name: NotPeople
nav: Providers
network: true
overview: 'NotPeople is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Creator Economy, Social Media, and MCP.


  NotPeople''s developer surface includes authentication, engineering blog, pricing, getting-started guide, documentation, support, signup flow, and 19 more developer resources.'
plans:
- name: NotPeople Plans Pricing
  plan_count: 4
  slug: notpeople-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: NotPeople Rate Limits
  slug: notpeople-ai-rate-limits
scopes:
- name: NotPeople Scopes
  scope_count: 1
  slug: notpeople-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 33.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 91.7
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NotPeople Authentication
  slug: notpeople-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: NotPeople Domain Security
  slug: notpeople-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notpeople-ai
tags:
- Company
- Influencer Marketing
- Creator Economy
- Social Media
- MCP
- X
- Reddit
- Marketplace
- AI Agents
website: https://notpeople.ai/
---
