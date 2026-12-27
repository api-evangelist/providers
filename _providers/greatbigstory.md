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
- group: other
  href: https://artifacts.apis.io/greatbigstory/hosts/greatbigstory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greatbigstory-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whynow.com/privacy-statement-uk/
- group: company
  title: ''
  type: Newsroom
  url: https://whynow.com/news/
- group: auth
  href: https://artifacts.apis.io/greatbigstory/security/greatbigstory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greatbigstory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whynow.com/great-big-story/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.whynow.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Greatbigstory is a media brand that creates short, cinematic documentary-style videos covering a wide range of topics such as food, travel, technology, and culture. Operated by Whynow Ltd., the brand focuses on storytelling that highlights untold and overlooked stories, delivering content across social platforms and its own website. The company collaborates with top storytellers worldwide to produce engaging mini-docs aimed at a global audience.
layout: provider
modified: '2026-12-02'
name: Greatbigstory
nav: Providers
network: true
overview: Greatbigstory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Storytelling, Video, Documentary, and Social.
random_paper: 14
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greatbigstory/greatbigstory-2026-12-08T213204.png
security:
- kind: domain-security
  name: Greatbigstory Domain Security
  slug: greatbigstory-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greatbigstory
tags:
- Media
- Storytelling
- Video
- Documentary
- Social
website: https://whynow.com/great-big-story/
---
