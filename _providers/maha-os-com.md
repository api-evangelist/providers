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
  href: https://artifacts.apis.io/maha-os-com/llms/maha-os-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maha-os-com-llms.txt
- group: other
  href: https://artifacts.apis.io/maha-os-com/hosts/maha-os-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maha-os-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/maha-os-com/vendors/maha-os-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maha-os-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://maha-strategies-llc.gitbook.io/docs/getting-started/maha-strategies-llc-overview
- group: auth
  href: https://artifacts.apis.io/maha-os-com/security/maha-os-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maha-os-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maha-os.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.maha-os.com/
- group: company
  title: ''
  type: Blog
  url: https://www.maha-os.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.maha-os.com/
created: '2026-11-17'
description: Maha OS provides a private health companion app that helps users build personalized health routines, scan product labels for harmful ingredients, and manage circadian alignment. The platform stores all personal health data locally with end‑to‑end edge encryption, ensuring zero telemetry and no cloud data leaks. It offers Android and iOS apps, a blog, and a supporting book called The Maha Principle, all aimed at empowering deliberate everyday health choices.
image: https://www.maha-os.com/og-image.jpg
layout: provider
modified: '2026-11-17'
name: Maha OS
nav: Providers
network: true
overview: 'Maha OS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Food Scanner, and Circadian Alignment.


  Maha OS''s developer surface includes getting-started guide, documentation, engineering blog, pricing, and 5 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maha-os-com/maha-os-com-2026-12-08T225747.png
security:
- kind: domain-security
  name: Maha OS Domain Security
  slug: maha-os-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maha-os-com
tags:
- Health
- Food Scanner
- Circadian Alignment
website: https://maha-os.com/
---
