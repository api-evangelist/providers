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
  href: https://artifacts.apis.io/pray-com/llms/pray-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pray-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pray-com/hosts/pray-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pray-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pray-com/vendors/pray-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pray-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pray.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.pray.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pray.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.pray.com/press
- group: start
  title: ''
  type: Login
  url: https://www.pray.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.pray.com/articles/tag/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://help.pray.com/hc/en-us/categories/4411268580881-Getting-Started
- group: docs
  title: ''
  type: Documentation
  url: https://help.pray.com/
- group: auth
  href: https://artifacts.apis.io/pray-com/security/pray-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pray-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pray.com/
coverage:
  checked: '2026-11-16'
  detail: Help center pages are static HTML with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://help.pray.com/hc/en-us
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Pray.com is a digital platform offering daily prayers, Bible stories, Christian podcasts, and a variety of faith‑based content. Users can explore curated prayer plans, listen to sermons, read articles, and engage with interactive features such as AI‑assisted prayer suggestions. The service aims to support spiritual growth through accessible multimedia resources and community‑driven experiences, catering to a broad audience seeking daily inspiration and biblical learning.
image: https://d2alqht3442852.cloudfront.net/web/www/assets/og/pray-passion-v1.jpg
layout: provider
modified: '2026-11-16'
name: PRAY.COM
nav: Providers
network: true
overview: 'PRAY.COM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Faith, Prayer, Bible, and Podcasts.


  PRAY.COM''s developer surface includes support, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PRAY.COM Domain Security
  slug: pray-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pray-com
tags:
- Company
- Faith
- Prayer
- Bible
- Podcasts
website: https://pray.com/
---
