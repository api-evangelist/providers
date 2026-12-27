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
- group: company
  title: ''
  type: Blog
  url: https://blog.mashgin.com/ai-retail
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.mashgin.com/ai-retail/rss.xml
- group: auth
  href: https://artifacts.apis.io/mashgin/security/mashgin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mashgin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mashgin.com
- group: operate
  title: ''
  type: Support
  url: https://mashgin.service-now.com/kb
- group: build
  title: ''
  type: Integrations
  url: https://mashgin.com/solution/integrations
created: '2026-07-17'
description: Mashgin builds an AI-powered, computer-vision self-checkout system that identifies multiple items simultaneously without barcodes, letting customers check out in seconds. Its touchless kiosks are deployed across 5,000+ locations including convenience stores, stadiums, arenas, universities, and healthcare facilities, and integrate with 50+ payment networks, POS systems, and loyalty programs. Mashgin does not currently publish a public developer API, SDK, or developer portal; integrations are handled through direct partnerships and its support and knowledge-base channels. Backed by Matrix Partners, SUSA Ventures, and Y Combinator.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mashgin.png
layout: provider
modified: '2026-10-06'
name: Mashgin
nav: Providers
network: true
overview: 'Mashgin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier, Retail, Self-Checkout, and Computer Vision.


  Mashgin''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 19.5
      score: 3.8
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mashgin/mashgin-2026-07-25T230319.png
security:
- kind: domain-security
  name: Mashgin Domain Security
  slug: mashgin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mashgin
tags:
- Company
- Frontier
- Retail
- Self-Checkout
- Computer Vision
- Artificial Intelligence
- Payments
website: https://mashgin.com
---
