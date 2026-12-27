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
  type: BlogRSS
  url: https://ame-kaze-taiyo.jp/news/feed/
- group: other
  href: https://artifacts.apis.io/amekazetaiyo/hosts/amekazetaiyo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amekazetaiyo-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ame-kaze-taiyo.jp/news/
- group: auth
  href: https://artifacts.apis.io/amekazetaiyo/security/amekazetaiyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amekazetaiyo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ame-kaze-taiyo.jp
- group: operate
  title: ''
  type: Contact
  url: https://ame-kaze-taiyo.jp/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ame-kaze-taiyo.jp/privacy_policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ame-kaze-taiyo.jp/consumer_protection
- group: other
  href: https://artifacts.apis.io/amekazetaiyo/privacy/amekazetaiyo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amekazetaiyo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amekazetaiyo/eligibility/amekazetaiyo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amekazetaiyo-eligibility.yml
coverage:
  checked: 2026-09-24
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at the provider's API hosts.
  evidence:
  - status: failed
    url: https://api.ame-kaze-taiyo.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-24'
description: Amekazetaiyo (株式会社雨風太陽) is a Japanese company focused on connecting urban and rural areas, fostering "relationship population" through various services such as food distribution, local commerce platforms, and community impact projects. Their mission is to blend cities and countryside, creating mutual support and sustainable growth across Japan.
image: https://ame-kaze-taiyo.jp/wp-content/uploads/2022/04/ogp.jpg
layout: provider
modified: '2026-10-06'
name: Amekazetaiyo
nav: Providers
network: true
overview: Amekazetaiyo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Japan, Urban Rural, Community, and Services.
random_paper: 4
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 8.7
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
screenshot: https://apis.io/screenshots/amekazetaiyo/amekazetaiyo-2026-10-11T093832.png
security:
- kind: domain-security
  name: Amekazetaiyo Domain Security
  slug: amekazetaiyo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amekazetaiyo
tags:
- Company
- Japan
- Urban Rural
- Community
- Services
website: https://ame-kaze-taiyo.jp
---
