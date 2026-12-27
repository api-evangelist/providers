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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server for Blaze AI. Assistants read a business's workspace, Brand Kit, growth plan, Google Search data, posts, ideas, replies and performance, and write drafts, schedule
  name: Blaze AI MCP Server
  slug: blaze-ai-mcp-server
- description: Earlier remote MCP server for Blaze, listed in the official MCP Registry as ai.blaze.app/blaze, for planning, creating and scheduling social posts, carousels, short videos, blog posts and email newsle
  name: Blaze MCP Server (app.blaze.ai)
  slug: blaze-mcp-server-app
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/blaze-ai/rate-limits/blaze-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blaze-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blaze-ai/plans/blaze-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blaze-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/blaze-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/blaze-ai/cli/blaze-ai-cli.yml
  title: ''
  type: CLI
  url: cli/blaze-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/blaze-ai/changelog/blaze-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blaze-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/blaze-ai/conventions/blaze-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blaze-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blaze-ai/security/blaze-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blaze-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blaze-ai/authentication/blaze-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blaze-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blaze-ai/scopes/blaze-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blaze-ai-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blaze.ai/
- group: design
  href: https://artifacts.apis.io/blaze-ai/lifecycle/blaze-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blaze-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blaze-ai/conformance/blaze-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blaze-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blaze-ai/llms/blaze-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blaze-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/blaze-ai/llms/blaze-ai-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blaze-ai-help-llms.txt
- group: auth
  href: https://artifacts.apis.io/blaze-ai/well-known/blaze-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blaze-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/blaze-ai/well-known/blaze-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blaze-ai-help-security.txt
- group: auth
  href: https://artifacts.apis.io/blaze-ai/well-known/blaze-ai-blaze-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blaze-ai-blaze-security.txt
- group: agent
  href: https://artifacts.apis.io/blaze-ai/well-known/blaze-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blaze-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/blaze-ai/hosts/blaze-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blaze-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/blaze-ai/integrations/blaze-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blaze-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blaze-ai/vendors/blaze-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blaze-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/blaze-ai/packages/blaze-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/blaze-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/blaze-ai/packages/blaze-ai-packages.yml
  title: ''
  type: Packages
  url: packages/blaze-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/blaze-ai/security/blaze-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blaze-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blaze-ai/security/blaze-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blaze-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blaze.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.blaze.ai/en/
- group: operate
  title: ''
  type: Support
  url: https://help.blaze.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.blaze.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.blaze.ai/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blaze.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dfy.blaze.ai/signup
- group: start
  title: ''
  type: Login
  url: https://dfy.blaze.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blaze.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blaze.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/almanaclabs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/almanaclabs/blaze-skill
- group: build
  title: ''
  type: Integrations
  url: https://www.blaze.ai/integrations
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.blaze.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.blaze.ai/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.blaze.ai/mcp
  - status: 401
    url: https://app.blaze.ai/mcp
  - status: 401
    url: https://community.blaze.ai/api/mcp
  - status: 401
    url: https://dfy.blaze.ai/mcp
  - status: 200
    url: https://blaze.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Blaze (Almanac Labs, Inc., d/b/a Blaze.ai) is AI marketing software for small businesses: it writes and publishes social posts across Instagram, Facebook, X, Bluesky, LinkedIn, Pinterest, TikTok, YouTube, Google Business Profile and other networks, writes blog posts and newsletters, and plans how a business shows up on Google and in AI answers. AI assistants such as Claude, ChatGPT, Gemini and Grok use Blaze through its remote MCP server at https://dfy.blaze.ai/mcp with OAuth sign-in, backed by open-source agent skills, a Claude Code plugin and a small CLI.'
image: https://www.blaze.ai/assets/blaze/brand/share-card.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at dfy.blaze.ai over streamable HTTP requiring OAuth; 43 tools listed.
  name: Blaze AI
  slug: blaze-ai
modified: '2026-12-24'
name: Blaze
nav: Providers
network: true
overview: 'Blaze is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Social Media, Artificial Intelligence, and MCP.


  Blaze''s developer surface includes CLI, changelog, authentication, documentation, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Blaze Plans Pricing
  plan_count: 4
  slug: blaze-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Blaze Rate Limits
  slug: blaze-ai-rate-limits
scopes:
- name: Blaze Scopes
  scope_count: 4
  slug: blaze-ai-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.53
      facet: regulatory
      mean: 15.1
      score: 45.3
      weight: 0.15
    base: 43.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.16
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 61.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Blaze Authentication
  slug: blaze-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Blaze Domain Security
  slug: blaze-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blaze Vulnerability Disclosure
  slug: blaze-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: blaze-brand-kit
  slug: blaze-ai-brand-kit
  url: https://artifacts.apis.io/blaze-ai/skills/blaze-ai-brand-kit.md
- name: blaze-google-search
  slug: blaze-ai-google-search
  url: https://artifacts.apis.io/blaze-ai/skills/blaze-ai-google-search.md
- name: blaze-import-posts
  slug: blaze-ai-import-posts
  url: https://artifacts.apis.io/blaze-ai/skills/blaze-ai-import-posts.md
- name: blaze-marketing
  slug: blaze-ai-marketing
  url: https://artifacts.apis.io/blaze-ai/skills/blaze-ai-marketing.md
- name: blaze-social-profiles
  slug: blaze-ai-social-profiles
  url: https://artifacts.apis.io/blaze-ai/skills/blaze-ai-social-profiles.md
- name: blaze-social-replies
  slug: blaze-ai-social-replies
  url: https://artifacts.apis.io/blaze-ai/skills/blaze-ai-social-replies.md
- name: blaze-weekly-review
  slug: blaze-ai-weekly-review
  url: https://artifacts.apis.io/blaze-ai/skills/blaze-ai-weekly-review.md
slug: blaze-ai
tags:
- Company
- Marketing
- Social Media
- Artificial Intelligence
- MCP
- Content Generation
- Small Business
- SEO
website: https://www.blaze.ai/
---
