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
  href: https://artifacts.apis.io/oneulsanji-com/llms/oneulsanji-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneulsanji-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oneulsanji-com/hosts/oneulsanji-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneulsanji-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://oneulsanji.com/help
- group: start
  title: ''
  type: Login
  url: https://oneulsanji.com/account/login
- group: auth
  href: https://artifacts.apis.io/oneulsanji-com/security/oneulsanji-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneulsanji-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneulsanji.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oneulsanji.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneulsanji.com/privacy
coverage:
  checked: '2026-11-20'
  detail: The provider's website returns only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://oneulsanji.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: 오늘산지 (Oneulsanji) is a Korean online marketplace that connects consumers with local farmers and producers, offering fresh seasonal produce such as strawberries, soybeans, and other agricultural products. The platform emphasizes direct farm-to-table delivery, supporting small-scale growers and providing detailed product information, recipes, and a magazine. Operated by BlueButton, it aims to promote sustainable agriculture and transparent sourcing across South Korea.
image: https://oneulsanji.com/opengraph-image?e5f268f1afe88924
layout: provider
modified: '2026-11-19'
name: 오늘산지
nav: Providers
network: true
overview: '오늘산지 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Agriculture, E-Commerce, South Korea, and Fresh Produce.


  오늘산지''s developer surface includes support and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 오늘산지 Domain Security
  slug: oneulsanji-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oneulsanji-com
tags:
- Marketplace
- Agriculture
- E-Commerce
- South Korea
- Fresh Produce
website: https://oneulsanji.com/
---
