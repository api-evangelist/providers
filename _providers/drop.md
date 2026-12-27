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
  url: https://drop.com/blog/
- group: company
  title: ''
  type: Website
  url: https://drop.com
- group: operate
  title: ''
  type: Support
  url: https://helpdesk.drop.com/hc/en-us
- group: auth
  href: https://artifacts.apis.io/drop/security/drop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drop-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/drop/llms/drop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drop-llms.txt
created: '2026-07-17'
description: Drop (formerly Massdrop) is a consumer e-commerce brand operated by Corsair that sells limited-edition, community-driven products across mechanical keyboards, audiophile gear, and licensed gaming collaborations (Fallout, Cyberpunk 2077, The Witcher, Call of Duty and others). Founded in San Francisco and backed by Cowboy Ventures and other investors before its acquisition by Corsair, Drop runs a direct-to-consumer storefront at drop.com with a Zendesk-based support helpdesk. It is a retail brand with no public developer API program; this API Evangelist profile tracks it as a company in the network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/drop.png
layout: provider
modified: '2026-10-06'
name: Drop
nav: Providers
network: true
overview: 'Drop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Retail, and Gaming.


  Drop''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/drop/drop-2026-07-25T212424.png
security:
- kind: domain-security
  name: Drop Domain Security
  slug: drop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: drop
tags:
- Company
- Consumer
- E-Commerce
- Retail
- Gaming
- Peripherals
- Mechanical Keyboards
- Audio
- Corsair
website: https://drop.com
---
