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
    agent_card: conformant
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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/laspi-pro/plans/laspi-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laspi-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/laspi-pro/llms/laspi-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laspi-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/laspi-pro/a2a/laspi-pro-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/laspi-pro-a2a.yml
- group: agent
  href: https://artifacts.apis.io/laspi-pro/well-known/laspi-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laspi-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/laspi-pro/hosts/laspi-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laspi-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/laspi-pro/vendors/laspi-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laspi-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/laspi-pro/security/laspi-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laspi-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laspi.pro/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://laspi.pro/en
- group: company
  title: ''
  type: Blog
  url: https://laspi.pro/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://laspi.pro/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://laspi.pro/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laspi.pro/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laspi.pro/en/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://laspi.pro/en/trust
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/laspi-pro/workspace
coverage:
  checked: '2026-11-15'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://laspi.pro/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Laspi Pro is a voice-to-content marketing platform that helps small businesses generate and publish posts, articles, and social media content. It leverages AI to create weekly content plans, captions, images, and videos, and integrates with services like LinkedIn, Telegram, and WordPress. The platform also handles payments, subscription management, and provides analytics, aiming to improve online visibility on Google and ChatGPT.
image: https://laspi.pro/og/en/home.png
layout: provider
modified: '2026-11-14'
name: Laspi Pro
nav: Providers
network: true
overview: 'Laspi Pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Social Media, Small Business, and Content Generation.


  Laspi Pro''s developer surface includes engineering blog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: Laspi Pro Plans Pricing
  plan_count: 4
  slug: laspi-pro-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.46
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laspi-pro/laspi-pro-2026-12-08T223947.png
security:
- kind: domain-security
  name: Laspi Pro Domain Security
  slug: laspi-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laspi-pro
tags:
- Artificial Intelligence
- Marketing
- Social Media
- Small Business
- Content Generation
- Company
website: https://laspi.pro/
---
