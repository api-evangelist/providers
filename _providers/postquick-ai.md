---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for PostQuickAI – generate content, schedule posts, manage social accounts, and run analytics across multiple platforms.
  name: PostQuickAI API
  slug: postquickai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/postquick-ai/plans/postquick-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postquick-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postquick-ai/conformance/postquick-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postquick-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postquick-ai/llms/postquick-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postquick-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/postquick-ai/mcp/postquick-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postquick-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postquick-ai/well-known/postquick-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postquick-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/postquick-ai/hosts/postquick-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postquick-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/postquick-ai/vendors/postquick-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postquick-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.postquick.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.postquick.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.postquick.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.postquick.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.postquick.ai/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.postquick.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://www.postquick.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.postquick.ai/blog/rss-to-twitter-autopost-x-automation-setup-guide
- group: docs
  title: ''
  type: APIReference
  url: https://www.postquick.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/postquick-ai/authentication/postquick-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postquick-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postquick-ai/security/postquick-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postquick-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postquick.ai/
created: '2026-11-21'
description: PostQuickAI is a social media scheduling platform that leverages an AI assistant to help users create, edit, and schedule posts across multiple networks including X, LinkedIn, Instagram, TikTok, YouTube, Facebook, Threads, and Bluesky. It offers AI‑generated content suggestions, multi‑platform publishing, YOLO mode automation, and AI‑driven video and image creation, with tiered pricing plans ranging from $15 to $99 per month.
image: https://www.postquick.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.postquick.ai requiring OAuth.
  name: PostQuickAI MCP Server
  slug: postquick-ai-mcp-yml
modified: '2026-11-21'
name: PostQuickAI
nav: Providers
network: true
overview: 'PostQuickAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Scheduling, AI Content Generation, and Analytics.


  PostQuickAI''s developer surface includes pricing, documentation, engineering blog, getting-started guide, API reference, authentication, and 13 more developer resources.'
plans:
- name: PostQuickAI Plans Pricing
  plan_count: 3
  slug: postquick-ai-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PostQuickAI Authentication
  slug: postquick-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PostQuickAI Domain Security
  slug: postquick-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: postquick-ai
tags:
- Social Media Scheduling
- AI Content Generation
- Analytics
website: https://postquick.ai/
---
