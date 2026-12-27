---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API for Muze AI marketing platform, documented at the developer portal.
  name: Muze AI API
  slug: muze-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/muzecmo-com/plans/muzecmo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/muzecmo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/muzecmo-com/llms/muzecmo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/muzecmo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/muzecmo-com/hosts/muzecmo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/muzecmo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/muzecmo-com/vendors/muzecmo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/muzecmo-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.muzecmo.com/news
- group: start
  title: ''
  type: Login
  url: https://app.muzecmo.com/login
- group: auth
  href: https://artifacts.apis.io/muzecmo-com/security/muzecmo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muzecmo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muzecmo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.muzecmo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.muzecmo.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.muzecmo.com/data/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.muzecmo.com/data/terms-and-conditions
coverage:
  checked: '2026-11-18'
  detail: OpenAPI endpoint redirects to login, requiring authentication to access the spec.
  evidence:
  - status: 302
    url: https://app.muzecmo.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-18'
description: Muze AI provides an AI-driven marketing platform that automates the creation, launch, and optimization of ad campaigns across Meta, Google, Amazon, and Shopify. It serves agencies and brands, offering tools for ad research, creative strategy, media buying, and performance analysis, all powered by artificial intelligence to maximize ROI and reduce manual effort.
image: https://www.muzecmo.com/assets/brand/muze-share.png
layout: provider
modified: '2026-11-18'
name: Muze AI
nav: Providers
network: true
overview: 'Muze AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Advertising, Automation, and Platform.


  Muze AI''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Muze AI Plans Pricing
  plan_count: 2
  slug: muzecmo-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Muze AI Domain Security
  slug: muzecmo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: muzecmo-com
tags:
- Artificial Intelligence
- Marketing
- Advertising
- Automation
- Platform
website: https://muzecmo.com/
---
