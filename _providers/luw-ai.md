---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Luw.ai interior design platform, documented at https://luw.ai/
  name: Luw.ai API
  slug: luwai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/luw-ai/llms/luw-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luw-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/luw-ai/hosts/luw-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luw-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/luw-ai/vendors/luw-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luw-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/luw-ai/packages/luw-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/luw-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/luw-ai/packages/luw-ai-packages.yml
  title: ''
  type: Packages
  url: packages/luw-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://luw.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://app.luw.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://luw.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://luw.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.luw.ai
- group: auth
  href: https://artifacts.apis.io/luw-ai/security/luw-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luw-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luw.ai/
created: '2026-11-17'
description: Luw.ai provides a free AI-powered interior and exterior design platform that helps users create stunning room layouts, virtual staging, and home makeover plans. Leveraging advanced generative AI, the service transforms simple inputs into detailed design concepts, offering tools for interior planning, exterior redesign, and overall home aesthetics. It aims to democratize professional design by making high-quality visualizations accessible to anyone, without cost or complex software requirements.
image: https://luvicdn.net/img/luwai-10db78ea2bd139927f8b4f6c2ad1620c/luwsocialimg.png?&auto=format
layout: provider
modified: '2026-11-17'
name: Luw.ai
nav: Providers
network: true
overview: 'Luw.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Design, Interior, Exterior, and Free.


  Luw.ai''s developer surface includes support, pricing, engineering blog, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 14.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luw-ai/luw-ai-2026-12-08T225550.png
security:
- kind: domain-security
  name: Luw.ai Domain Security
  slug: luw-ai-domain-security
  summary_line: TLSv1.3
slug: luw-ai
tags:
- Artificial Intelligence
- Design
- Interior
- Exterior
- Free
website: https://luw.ai/
---
