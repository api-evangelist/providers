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
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API documented in CueEditio's agent setup guide (agent.md) at https://www.cueedit.io/api/v1, authorized with the same Bearer API key as the MCP connector, for listing connected Instagram accounts
  name: CueEditio API
  slug: cueedit-io-api
- description: Remote MCP server (streamable HTTP) advertised on https://www.cueedit.io/agents for Claude, ChatGPT and other agents, OAuth/Bearer protected (protected-resource metadata at /.well-known/oauth-protecte
  name: CueEditio MCP Server
  slug: cueedit-io-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/cueedit-io/scopes/cueedit-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cueedit-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cueedit-io/errors/cueedit-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cueedit-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cueedit-io/conformance/cueedit-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cueedit-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/cueedit-io/integrations/cueedit-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cueedit-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/cueedit-io/rate-limits/cueedit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cueedit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cueedit-io/plans/cueedit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cueedit-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cueedit-io/changelog/cueedit-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cueedit-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cueedit-io/conventions/cueedit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cueedit-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cueedit-io/authentication/cueedit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cueedit-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/cueedit-io/lifecycle/cueedit-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cueedit-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cueedit-io/mcp/cueedit-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cueedit-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cueedit-io/well-known/cueedit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cueedit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cueedit-io/hosts/cueedit-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cueedit-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cueedit-io/vendors/cueedit-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cueedit-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cueedit.io/
- group: auth
  href: https://artifacts.apis.io/cueedit-io/security/cueedit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cueedit-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.cueedit.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cueedit.io/docs/first-video
- group: company
  title: ''
  type: Blog
  url: https://www.cueedit.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cueedit.io/updates
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cueedit.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.cueedit.io/support
- group: start
  title: ''
  type: SignUp
  url: https://www.cueedit.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.cueedit.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cueedit.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cueedit.io/privacy
- group: commercial
  href: https://artifacts.apis.io/cueedit-io/terms/cueedit-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cueedit-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cueedit-io/privacy/cueedit-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cueedit-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cueedit-io/eligibility/cueedit-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cueedit-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cueedit-io/data-license/cueedit-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cueedit-io-data-license.yml
created: '2026-11-04'
description: CueEditio (cueedit.io) is an "AI CMO" that combines an AI video editor, a social media scheduler and Instagram auto DM. It edits videos from chat prompts (captions, filler-word removal, B-roll, voiceover, multi-track timeline and export), schedules posts to nine platforms including Instagram, TikTok, YouTube and LinkedIn, and turns comments containing a keyword into DMs. It works with Claude and ChatGPT, and AI agents can sign up and connect through its advertised MCP connector.
image: https://www.cueedit.io/icon-256.png
layout: provider
mcp_servers:
- description: 'Remote MCP server (streamable HTTP) advertised by CueEditio for Claude, ChatGPT and other agents, for reading and replying to Instagram and Facebook Page comments, sending DMs to commenters, managing '
  name: CueEditio MCP Server
  slug: cueeditio-mcp-server
modified: '2026-11-04'
name: CueEditio
nav: Providers
network: true
overview: 'CueEditio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Editing, Artificial Intelligence, Social Media, and Scheduling.


  CueEditio''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: CueEditio Plans Pricing
  plan_count: 3
  slug: cueedit-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: CueEditio Rate Limits
  slug: cueedit-io-rate-limits
scopes:
- name: CueEditio Scopes
  scope_count: 1
  slug: cueedit-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 34.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.64
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CueEditio Authentication
  slug: cueedit-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CueEditio Domain Security
  slug: cueedit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cueedit-io
tags:
- Company
- Video Editing
- Artificial Intelligence
- Social Media
- Scheduling
- Instagram
- Direct Messaging
- Marketing
- MCP
- AI Agents
website: https://www.cueedit.io/
---
