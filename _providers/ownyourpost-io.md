---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 23.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Version 1 REST API of Own Your Post, under https://ownyourpost.io/api/v1/, for reading a business's connected accounts and posts, creating draft or scheduled posts that wait for a person's approval, c
  name: Own Your Post REST API
  slug: own-your-post-rest-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/ownyourpost-io/rate-limits/ownyourpost-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ownyourpost-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ownyourpost-io/plans/ownyourpost-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ownyourpost-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ownyourpost-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ownyourpost-io/cli/ownyourpost-io-cli.yml
  title: ''
  type: CLI
  url: cli/ownyourpost-io-cli.yml
- group: design
  href: https://artifacts.apis.io/ownyourpost-io/conventions/ownyourpost-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ownyourpost-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ownyourpost-io/conventions/ownyourpost-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ownyourpost-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ownyourpost-io/authentication/ownyourpost-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ownyourpost-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ownyourpost-io/scopes/ownyourpost-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ownyourpost-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ownyourpost-io/lifecycle/ownyourpost-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ownyourpost-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ownyourpost-io/errors/ownyourpost-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ownyourpost-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ownyourpost-io/conformance/ownyourpost-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ownyourpost-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ownyourpost-io/llms/ownyourpost-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ownyourpost-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ownyourpost-io/mcp/ownyourpost-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ownyourpost-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ownyourpost-io/well-known/ownyourpost-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ownyourpost-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ownyourpost-io/hosts/ownyourpost-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ownyourpost-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ownyourpost-io/integrations/ownyourpost-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ownyourpost-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ownyourpost-io/vendors/ownyourpost-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ownyourpost-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ownyourpost-io/packages/ownyourpost-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ownyourpost-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ownyourpost-io/packages/ownyourpost-io-packages.yml
  title: ''
  type: Packages
  url: packages/ownyourpost-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://ownyourpost.io/
- group: auth
  href: https://artifacts.apis.io/ownyourpost-io/security/ownyourpost-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ownyourpost-io-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/mack-levine/ownyourpost-app/blob/HEAD/docs/api.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mack-levine/ownyourpost-app
- group: start
  title: ''
  type: SignUp
  url: https://ownyourpost.io/waitlist
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ownyourpost.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ownyourpost.io/privacy
created: '2026-12-25'
description: Own Your Post is an open-source (AGPL-3.0) social media scheduler built by Mack Levine for people who run more than one small business or product. You write a post once and it publishes on its own at the chosen time to Instagram, Threads, YouTube, X, Bluesky, Telegram, Discord and Slack, while for Facebook Pages, TikTok, LinkedIn, Pinterest and others it reminds you and copies the text. Agents can read a business's accounts and posts and save draft posts through an OAuth-protected MCP server or a REST API, and nothing an agent saves is published until a person approves it. The hosted version is free while new, with sign-up by waitlist.
image: https://ownyourpost.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at ownyourpost.io over streamable HTTP requiring OAuth; 9 tools listed.
  name: Own Your Post MCP Server
  slug: own-your-post
modified: '2026-12-25'
name: Own Your Post
nav: Providers
network: true
overview: 'Own Your Post is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Scheduling, Content Publishing, and Open Source.


  Own Your Post''s developer surface includes CLI, authentication, API reference, signup flow, and 22 more developer resources.'
plans:
- name: Own Your Post Plans Pricing
  plan_count: 1
  slug: ownyourpost-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Own Your Post Rate Limits
  slug: ownyourpost-io-rate-limits
scopes:
- name: Own Your Post Scopes
  scope_count: 2
  slug: ownyourpost-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 31.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Own Your Post Authentication
  slug: ownyourpost-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Own Your Post Domain Security
  slug: ownyourpost-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: own-your-post
  slug: ownyourpost-io-own-your-post
  url: https://artifacts.apis.io/ownyourpost-io/skills/ownyourpost-io-own-your-post.md
slug: ownyourpost-io
tags:
- Company
- Social Media
- Scheduling
- Content Publishing
- Open Source
- MCP
- AI Agents
- Marketing
website: https://ownyourpost.io/
---
