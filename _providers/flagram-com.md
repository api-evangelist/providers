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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/flagram-com/llms/flagram-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flagram-com-llms.txt
- group: other
  href: https://artifacts.apis.io/flagram-com/hosts/flagram-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flagram-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://flagram.com/ru/help
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.flagram.com/ru
- group: company
  title: ''
  type: Blog
  url: https://flagram.com/ru/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.flagram.com/
- group: auth
  href: https://artifacts.apis.io/flagram-com/security/flagram-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flagram-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flagram.com/
coverage:
  checked: '2026-11-08'
  detail: Developer portal at https://dev.flagram.com/ru returns HTML with Swagger UI but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://dev.flagram.com/ru
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Flagram is a Russian-language platform that enables advertising placement with bloggers and Telegram channels. It offers a catalog of channels with analytics, media planning tools, placement control, and compliance documentation, helping advertisers manage campaigns across social media influencers.
image: https://flagram.com/ru.png
layout: provider
modified: '2026-11-08'
name: Flagram
nav: Providers
network: true
overview: 'Flagram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Influencer Marketing, Telegram, Blogger Ads, and Russian.


  Flagram''s developer surface includes support, engineering blog, documentation, and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flagram-com/flagram-com-2026-12-08T205746.png
security:
- kind: domain-security
  name: Flagram Domain Security
  slug: flagram-com-domain-security
  summary_line: TLSv1.2
slug: flagram-com
tags:
- Advertising
- Influencer Marketing
- Telegram
- Blogger Ads
- Russian
website: https://flagram.com/
---
