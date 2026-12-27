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
- description: Kakao Mobility provides navigation and logistics APIs for route planning and map features.
  name: Kakao Mobility API
  slug: kakao-mobility-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kakao-mobility/llms/kakao-mobility-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kakao-mobility-llms.txt
- group: other
  href: https://artifacts.apis.io/kakao-mobility/hosts/kakao-mobility-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kakao-mobility-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kakaomobility.com:443/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kakaomobility.com:443/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kakaomobility.com/
- group: auth
  href: https://artifacts.apis.io/kakao-mobility/security/kakao-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kakao-mobility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kakaomobility.com:443
coverage:
  checked: '2026-12-14'
  detail: Developer documentation is served as markdown files but no machine‑readable OpenAPI/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://developers.kakaomobility.com/llms.txt
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Kakao Mobility leverages AI to understand real-world contexts, connecting and operating countless daily trips through its platform and infrastructure. By enabling AI-driven decision-making, it expands possibilities for people and cities, creating a smarter, more connected mobility ecosystem across Korea and beyond.
image: https://t1.kakaocdn.net/kakaomobility/company_website/images/opengraph-main.png
layout: provider
modified: '2026-12-14'
name: Kakao Mobility
nav: Providers
network: true
overview: 'Kakao Mobility is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Artificial Intelligence, Transportation, and Platform.


  Kakao Mobility''s developer surface includes documentation and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 10.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kakao Mobility Domain Security
  slug: kakao-mobility-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: kakao-mobility
tags:
- Company
- Mobility
- Artificial Intelligence
- Transportation
- Platform
website: https://kakaomobility.com:443
---
