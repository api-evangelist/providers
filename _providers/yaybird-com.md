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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Yaybird offers a social media scheduling platform with AI‑assisted content planning.
  name: Yaybird API
  slug: yaybird-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/yaybird-com/plans/yaybird-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yaybird-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yaybird-com/changelog/yaybird-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yaybird-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/yaybird-com/llms/yaybird-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yaybird-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/yaybird-com/well-known/yaybird-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yaybird-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/yaybird-com/hosts/yaybird-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yaybird-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yaybird-com/vendors/yaybird-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yaybird-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yaybird.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yaybird.com/privacy
- group: start
  title: ''
  type: Login
  url: https://yaybird.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://yaybird.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://yaybird.com/blog
- group: auth
  href: https://artifacts.apis.io/yaybird-com/security/yaybird-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yaybird-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yaybird.com/
- group: docs
  title: ''
  type: Documentation
  url: https://yaybird.com/tools
- group: commercial
  title: ''
  type: Pricing
  url: https://yaybird.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://yaybird.com/agents
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was discoverable despite documentation pages.
  evidence:
  - status: 200
    url: https://yaybird.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Yaybird provides a social media scheduling platform for small businesses, enabling users to create a post once and publish it across multiple channels such as Instagram, Facebook, Threads, X, TikTok, YouTube, LinkedIn, Bluesky, Pinterest, and Google Business Profile. The service includes AI‑assisted content planning via ChatGPT, Claude, Gemini and other models, as well as free tools for tweet‑to‑image, video compression, and auto‑captions. It operates under Leonyr LLC and offers a 7‑day free trial before a $29 monthly subscription.
image: https://yaybird.com/og.png
layout: provider
modified: '2026-11-28'
name: Yaybird
nav: Providers
network: true
overview: 'Yaybird is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Small Business Tools, Content Approval, and Brand Rules.


  Yaybird''s developer surface includes changelog, engineering blog, documentation, pricing, and 12 more developer resources.'
plans:
- name: Yaybird Plans Pricing
  plan_count: 3
  slug: yaybird-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yaybird Domain Security
  slug: yaybird-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yaybird-com
tags:
- Small Business Tools
- Content Approval
- Brand Rules
website: https://yaybird.com/
---
