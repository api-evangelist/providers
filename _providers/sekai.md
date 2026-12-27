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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 30.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official hosted Streamable HTTP MCP server for Sekai. An agent signs the person in with OAuth 2.0 (no API key), searches Sekai's library of images, music, sound, 3D models and fonts, uploads a single-
  name: Sekai MCP
  slug: sekai-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/sekai/rate-limits/sekai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sekai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sekai/plans/sekai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sekai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sekai/changelog/sekai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sekai-changelog.yml
- group: design
  href: https://artifacts.apis.io/sekai/conventions/sekai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sekai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sekai/conventions/sekai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sekai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sekai/authentication/sekai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sekai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sekai/scopes/sekai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sekai-scopes.yml
- group: design
  href: https://artifacts.apis.io/sekai/errors/sekai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sekai-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/sekai/llms/sekai-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sekai-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/sekai/llms/sekai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sekai-llms.txt
- group: build
  href: https://artifacts.apis.io/sekai/mcp/sekai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sekai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sekai/mcp/sekai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sekai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sekai/well-known/sekai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sekai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sekai/hosts/sekai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sekai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sekai/integrations/sekai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sekai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sekai/vendors/sekai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sekai-vendors.yml
- group: build
  href: https://artifacts.apis.io/sekai/packages/sekai-packages.yml
  title: ''
  type: SDKs
  url: packages/sekai-packages.yml
- group: build
  href: https://artifacts.apis.io/sekai/packages/sekai-packages.yml
  title: ''
  type: Packages
  url: packages/sekai-packages.yml
- group: auth
  href: https://artifacts.apis.io/sekai/security/sekai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sekai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sekai.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.sekai.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.sekai.ai/connect
- group: operate
  title: ''
  type: Support
  url: https://sekai.ai/support
- group: company
  title: ''
  type: Blog
  url: https://sekai.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sekai.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sekai.ai/privacy
- group: company
  title: ''
  type: About
  url: https://sekai.ai/about
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/VTzM7S8FsP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sekaiapp/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sekai-app
created: '2026-12-23'
description: Sekai is a mobile-first platform from Versa AI, Inc. where anyone can turn an idea into a playable mini-app with AI and no coding, and where players discover, play, remix and share community-made games, quizzes, stories and music experiences on iOS, Android and the web. Its developer surface is Sekai MCP, an official hosted Model Context Protocol server at mcp.sekai.ai that lets Claude, ChatGPT, Codex, Cursor, Gemini and other MCP clients search Sekai's asset library, upload a single-file HTML game as a private draft and publish it to Sekai's feed, authorized with OAuth 2.0 against the person's own Sekai account. Seed round led by Mayfield.
image: https://sekai.ai/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sekai.ai over streamable HTTP requiring OAuth; 9 tools listed.
  name: Sekai MCP
  slug: sekai-mcp
modified: '2026-12-23'
name: Sekai
nav: Providers
network: true
overview: 'Sekai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Generative AI, MCP, and Consumer.


  Sekai''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, and 24 more developer resources.'
plans:
- name: Sekai Plans Pricing
  plan_count: 1
  slug: sekai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Sekai Rate Limits
  slug: sekai-rate-limits
scopes:
- name: Sekai Scopes
  scope_count: 5
  slug: sekai-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 17.9
      score: 20.7
      weight: 0.15
    base: 29.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sekai Authentication
  slug: sekai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sekai Domain Security
  slug: sekai-domain-security
  summary_line: TLSv1.3
slug: sekai
tags:
- Company
- Games
- Generative AI
- MCP
- Consumer
- Creator Platform
- Mobile App
website: https://sekai.ai/
---
