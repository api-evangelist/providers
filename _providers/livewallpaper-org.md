---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for the remote MCP server used to manage wallpaper generation, documented at the MCP Server page.
  name: MCP Server API
  slug: mcp-server-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/livewallpaper-org/plans/livewallpaper-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livewallpaper-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/livewallpaper-org/llms/livewallpaper-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livewallpaper-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/livewallpaper-org/well-known/livewallpaper-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livewallpaper-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/livewallpaper-org/hosts/livewallpaper-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livewallpaper-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/livewallpaper-org/vendors/livewallpaper-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livewallpaper-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livewallpaper.org/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://livewallpaper.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livewallpaper.org/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://livewallpaper.org/pricing
- group: company
  title: ''
  type: Blog
  url: https://livewallpaper.org/blog
- group: auth
  href: https://artifacts.apis.io/livewallpaper-org/security/livewallpaper-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livewallpaper-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livewallpaper.org
- group: docs
  title: ''
  type: Documentation
  url: https://livewallpaper.org/mcp-server
coverage:
  checked: '2026-12-13'
  detail: MCP endpoint requires OAuth 2.1 authentication, returning 401 on initialize.
  evidence:
  - status: 401
    url: https://livewallpaper.org/mcp
  reason: auth-required
  state: gated
created: '2026-12-13'
description: Live Wallpaper Maker provides a web service that turns photos or text prompts into looping live wallpapers for iPhone, Android, PC, and ultrawide displays. Users can generate MP4 loops without watermarks, receive free credits for initial creations, and download the results. The platform offers an API with OAuth 2.1 and API key authentication for developers to integrate wallpaper generation into their apps, managed via a remote MCP server.
image: https://livewallpaper.org/og.jpg
layout: provider
modified: '2026-12-13'
name: Live Wallpaper Maker
nav: Providers
network: true
overview: 'Live Wallpaper Maker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Live Wallpaper, Wallpaper, Image Generation, and Mobile.


  Live Wallpaper Maker''s developer surface includes support, pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Live Wallpaper Maker Plans Pricing
  plan_count: 8
  slug: livewallpaper-org-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 17.9
      score: 17.1
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Live Wallpaper Maker Domain Security
  slug: livewallpaper-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livewallpaper-org
tags:
- Live Wallpaper
- Wallpaper
- Image Generation
- Mobile
website: https://livewallpaper.org
---
