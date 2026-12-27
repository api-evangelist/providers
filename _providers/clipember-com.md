---
access_model:
  confidence: medium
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
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ClipEmber REST API (v1). Everything the app does is a REST call under /api/v1 on the workspace origin, authenticated with an X-API-Key header (keys prefixed cf_). Documented operations cover creating '
  name: ClipEmber API
  slug: clipember-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/clipember-com/plans/clipember-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clipember-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clipember-com/conventions/clipember-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clipember-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clipember-com/authentication/clipember-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipember-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/clipember-com/lifecycle/clipember-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clipember-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipember-com/lifecycle/clipember-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clipember-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipember-com/errors/clipember-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clipember-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/clipember-com/llms/clipember-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipember-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/clipember-com/well-known/clipember-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clipember-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clipember-com/hosts/clipember-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clipember-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/clipember-com/integrations/clipember-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clipember-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/clipember-com/security/clipember-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipember-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clipember.com/
- group: docs
  title: ''
  type: APIReference
  url: https://clipember.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://clipember.com/docs
- group: agent
  title: ''
  type: MCPServer
  url: https://clipember.com/mcp
- group: docs
  title: ''
  type: Guides
  url: https://clipember.com/guides
- group: company
  title: ''
  type: Blog
  url: https://clipember.com/blog
- group: company
  title: ''
  type: BlogFeed
  url: https://clipember.com/blog/rss.xml
- group: company
  title: ''
  type: About
  url: https://clipember.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://clipember.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://clipember.com/help
- group: start
  title: ''
  type: SignUp
  url: https://clipember.com/login
- group: start
  title: ''
  type: Login
  url: https://clipember.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clipember.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clipember.com/privacy
- group: commercial
  href: https://artifacts.apis.io/clipember-com/terms/clipember-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clipember-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clipember-com/privacy/clipember-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clipember-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clipember-com/eligibility/clipember-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clipember-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clipember-com/ai-preferences/clipember-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clipember-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clipember-com/data-license/clipember-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clipember-com-data-license.yml
created: '2026-11-04'
description: ClipEmber is an AI video clipping service that turns long videos into short-form vertical clips. It finds the most shareable moments in a long video (YouTube link, direct video URL or upload), cuts them into 9:16 clips with face-aware reframing and word-by-word captions in 90+ languages, and publishes them to TikTok, YouTube Shorts and Instagram Reels on a schedule. The pipeline is API-first, with a REST API under /api/v1 authenticated by an X-API-Key header, and an MCP server for AI assistants.
image: https://clipember.com/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: ClipEmber MCP Server
  slug: mcp
modified: '2026-11-04'
name: ClipEmber
nav: Providers
network: true
overview: 'ClipEmber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Artificial Intelligence, Video Editing, and Short-Form Video.


  ClipEmber''s developer surface includes authentication, API reference, documentation, engineering blog, pricing, support, signup flow, and 23 more developer resources.'
plans:
- name: ClipEmber Plans Pricing
  plan_count: 4
  slug: clipember-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: ClipEmber Rate Limits
  slug: clipember-com-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClipEmber Authentication
  slug: clipember-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ClipEmber Domain Security
  slug: clipember-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clipember-com
tags:
- Company
- Video
- Artificial Intelligence
- Video Editing
- Short-Form Video
- Captions
- Social Media
- MCP
website: https://clipember.com/
---
