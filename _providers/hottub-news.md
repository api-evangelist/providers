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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hottub-news/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hottub-news/llms/hottub-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hottub-news-llms.txt
- group: agent
  href: https://artifacts.apis.io/hottub-news/well-known/hottub-news-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hottub-news-well-known.yml
- group: other
  href: https://artifacts.apis.io/hottub-news/hosts/hottub-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hottub-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/hottub-news/vendors/hottub-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hottub-news-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hottub.news/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hottub.news/privacy
- group: auth
  href: https://artifacts.apis.io/hottub-news/security/hottub-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hottub-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hottub.news/
created: '2026-11-11'
description: Headlines from thousands of sources in more than 60 languages, grouped into stories so you can see how far each one has spread. Add the companies and people in any article to CRM by Hottub. Free for people and AI agents. The service provides news aggregation, semantic search, and API access for developers and agents, offering multiple formats (JSON, NDJSON, Markdown, RSS) and real‑time streams.
image: https://www.kreiszeitung.de/assets/images/44/676/44676408-us-praesident-trump-und-nvidia-chef-jensen-huang-5ef.jpg
layout: provider
modified: '2026-11-11'
name: Hottub
nav: Providers
network: true
overview: Hottub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, News, Aggregator, Artificial Intelligence, and Media.
random_paper: 32
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.27
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 1.7
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hottub-news/hottub-news-2026-12-08T215128.png
security:
- kind: domain-security
  name: Hottub Domain Security
  slug: hottub-news-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: get-item
  slug: hottub-news-getitem
  url: https://artifacts.apis.io/hottub-news/skills/hottub-news-getitem.md
slug: hottub-news
tags:
- Company
- News
- Aggregator
- Artificial Intelligence
- Media
website: https://hottub.news/
---
