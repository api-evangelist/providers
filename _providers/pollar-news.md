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
  href: https://artifacts.apis.io/pollar-news/llms/pollar-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pollar-news-llms.txt
- group: other
  href: https://artifacts.apis.io/pollar-news/hosts/pollar-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pollar-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/pollar-news/vendors/pollar-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pollar-news-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pollar.news/en/terms
- group: operate
  title: ''
  type: Support
  url: https://pollar.news/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pollar.news/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pollar.news/en/press
- group: other
  title: ''
  type: Leadership
  url: https://pollar.news/en/categories/culture-sport/sport/team
- group: auth
  href: https://artifacts.apis.io/pollar-news/security/pollar-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pollar-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pollar.news/
coverage:
  checked: '2026-11-21'
  detail: Pollar provides news content and does not expose a public API.
  evidence:
  - status: 200
    url: https://pollar.news/
  reason: not-a-software-company
  state: none
created: '2026-11-21'
description: Pollar provides ad‑free world news coverage from every angle, delivering breaking events, evergreen topic threads, a daily brief and live markets updates in English, Polish, German and French. The service aggregates reporting from European and international newsrooms, with stories written by AI that cites original sources. Pollar’s platform aims to offer timely, unbiased information without advertisements, updating twice daily to keep readers informed on global developments.
image: https://pollar.news/en/og/edition/2026-11-21/morning?v=a3d4d6850a&mode=home
layout: provider
modified: '2026-11-21'
name: Pollar
nav: Providers
network: true
overview: 'Pollar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include News, Media, AI-generated, Multilingual, and Ad-free.


  Pollar''s developer surface includes support and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: derived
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
  name: Pollar Domain Security
  slug: pollar-news-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pollar-news
tags:
- News
- Media
- AI-generated
- Multilingual
- Ad-free
website: https://pollar.news/
---
