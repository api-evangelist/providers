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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ghostviralai-com/plans/ghostviralai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ghostviralai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ghostviralai-com/llms/ghostviralai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ghostviralai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ghostviralai-com/well-known/ghostviralai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ghostviralai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ghostviralai-com/hosts/ghostviralai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ghostviralai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ghostviralai-com/vendors/ghostviralai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ghostviralai-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://ghostviralai.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ghostviralai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ghostviralai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ghostviralai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://ghostviralai.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://ghostviralai.com/docs
- group: company
  title: ''
  type: Blog
  url: https://ghostviralai.com/blog
- group: auth
  href: https://artifacts.apis.io/ghostviralai-com/security/ghostviralai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ghostviralai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ghostviralai.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are served as a JavaScript single-page app, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://ghostviralai.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GhostViral AI provides a faceless short video generation platform that creates 16:9 YouTube Shorts and TikTok videos using licensed stock footage combined with AI‑generated scripts, voice‑overs, and captions. Users can automate product ads, calendar posts, or content creation via integrations with Claude, ChatGPT, or Cursor through its MCP. The service offers free credits and supports multiple social channels, emphasizing real stock footage over synthetic video.
image: https://ghostviralai.com/og.png?v=4
layout: provider
modified: '2026-11-10'
name: GhostViral AI
nav: Providers
network: true
overview: 'GhostViral AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Generation, Marketing, Stock Footage, and Social Media.


  GhostViral AI''s developer surface includes pricing, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: GhostViral AI Plans Pricing
  plan_count: 5
  slug: ghostviralai-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 21.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GhostViral AI Domain Security
  slug: ghostviralai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ghostviralai-com
tags:
- Artificial Intelligence
- Video Generation
- Marketing
- Stock Footage
- Social Media
- Automation
website: https://ghostviralai.com/
---
