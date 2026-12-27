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
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) that lets an agent make promos, short ads, shorts and long-form videos in a ClipLaunch studio: capture public pages and screenshots, build and update promos, genera'
  name: ClipLaunch MCP Server
  slug: cliplaunch-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/cliplaunch-io/rate-limits/cliplaunch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cliplaunch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cliplaunch-io/plans/cliplaunch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cliplaunch-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cliplaunch-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cliplaunch-io/conventions/cliplaunch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cliplaunch-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cliplaunch-io/authentication/cliplaunch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cliplaunch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cliplaunch-io/scopes/cliplaunch-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cliplaunch-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cliplaunch-io/errors/cliplaunch-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cliplaunch-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/cliplaunch-io/llms/cliplaunch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cliplaunch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cliplaunch-io/well-known/cliplaunch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cliplaunch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cliplaunch-io/hosts/cliplaunch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cliplaunch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cliplaunch-io/integrations/cliplaunch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cliplaunch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cliplaunch-io/vendors/cliplaunch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cliplaunch-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cliplaunch-io/security/cliplaunch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cliplaunch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cliplaunch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cliplaunch.io/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://cliplaunch.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cliplaunch.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cliplaunch.io/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://cliplaunch.io/studio
- group: other
  title: ''
  type: Subprocessors
  url: https://cliplaunch.io/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cliplaunch.io/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://cliplaunch.io/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://cliplaunch.io/legal/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://cliplaunch.io/legal/terms
created: '2026-12-24'
description: ClipLaunch (Glenn Rodgers trading as ClipLaunch, Barnstaple, UK) turns a product's website and a few real screenshots into a short promo video with music on the beat, sized for Reels, TikTok, YouTube and Meta ads in 9:16, 1:1, 4:5 and 16:9. It runs as a web studio and as a remote MCP server that Claude, ChatGPT, Cursor and other agents connect to with OAuth or an agent key, paying per action in credits. It is not connected to other businesses that use the ClipLaunch name.
image: https://cliplaunch.io/brand/cliplaunch-icon-512.png
layout: provider
mcp_servers:
- description: ClipLaunch runs one first-party remote MCP server (streamable HTTP) at https://cliplaunch.io/api/mcp, listed in the official MCP Registry as io.cliplaunch/cliplaunch. claude.ai, ChatGPT and Claude Cod
  name: ClipLaunch MCP Server
  slug: io-cliplaunch-cliplaunch
modified: '2026-12-24'
name: ClipLaunch
nav: Providers
network: true
overview: 'ClipLaunch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Marketing, Advertising, and Generative AI.


  ClipLaunch''s developer surface includes authentication, documentation, pricing, signup flow, and 20 more developer resources.'
plans:
- name: ClipLaunch Plans Pricing
  plan_count: 8
  slug: cliplaunch-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: ClipLaunch Rate Limits
  slug: cliplaunch-io-rate-limits
scopes:
- name: ClipLaunch Scopes
  scope_count: 4
  slug: cliplaunch-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.47
      facet: regulatory
      mean: 17.9
      score: 41.0
      weight: 0.15
    base: 29.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClipLaunch Authentication
  slug: cliplaunch-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ClipLaunch Domain Security
  slug: cliplaunch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: cliplaunch-short-ads
  slug: cliplaunch-io-short-ads
  url: https://artifacts.apis.io/cliplaunch-io/skills/cliplaunch-io-short-ads.md
slug: cliplaunch-io
tags:
- Company
- Video
- Marketing
- Advertising
- Generative AI
- MCP
- Social Media
- Video Editing
website: https://cliplaunch.io/
---
