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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server behind the Bento connector for Claude and ChatGPT. It exposes tools to search Bento's brand database, preview and send pitches and replies from the user's connecte
  name: Bento MCP Server
  slug: bento-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/onbento-com/rate-limits/onbento-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onbento-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onbento-com/plans/onbento-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onbento-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onbento-com/conventions/onbento-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onbento-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/onbento-com/authentication/onbento-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onbento-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onbento-com/scopes/onbento-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onbento-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/onbento-com/conformance/onbento-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onbento-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onbento-com/mcp/onbento-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onbento-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onbento-com/well-known/onbento-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onbento-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onbento-com/hosts/onbento-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onbento-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/onbento-com/integrations/onbento-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onbento-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onbento-com/vendors/onbento-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onbento-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/onbento-com/security/onbento-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onbento-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onbento.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.onbento.com/connector
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onbento.com/plans
- group: company
  title: ''
  type: Blog
  url: https://www.onbento.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.onbento.com/sign-in?s=landing
- group: start
  title: ''
  type: SignUp
  url: https://app.onbento.com/sign-up?s=landing
- group: operate
  title: ''
  type: Support
  url: https://www.onbento.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onbento.com/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onbento.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.onbento.com/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/onbento
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OnBento
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.onbento.com/api/mcp
  - status: 200
    url: https://www.onbento.com/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Bento is an AI brand-outreach platform for content creators, operated by Hatch Your Way Inc. (Hatchways), a Y Combinator-backed company. It finds brand and PR contacts in a verified database, drafts pitches in the creator's voice, sends them and automated follow-ups from the creator's own email account, and tracks opens, replies and deals. Bento also publishes a remote MCP connector so Claude, ChatGPT and other MCP clients can search brands, preview and send pitches and replies, manage templates and run campaigns on a user's account through OAuth.
image: https://www.onbento.com/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.onbento.com over streamable HTTP requiring OAuth; 35 tools listed.
  name: Bento
  slug: bento
modified: '2026-12-23'
name: Bento
nav: Providers
network: true
overview: 'Bento is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Influencer Marketing, Email Outreach, and Artificial Intelligence.


  Bento''s developer surface includes authentication, documentation, pricing, engineering blog, signup flow, support, YouTube channel, and 17 more developer resources.'
plans:
- name: Bento Plans Pricing
  plan_count: 3
  slug: onbento-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 6
  name: Bento Rate Limits
  slug: onbento-com-rate-limits
scopes:
- name: Bento Scopes
  scope_count: 2
  slug: onbento-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    base: 30.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bento Authentication
  slug: onbento-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bento Domain Security
  slug: onbento-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onbento-com
tags:
- Company
- Creator Economy
- Influencer Marketing
- Email Outreach
- Artificial Intelligence
- MCP
- Brand Partnerships
website: https://www.onbento.com/
---
