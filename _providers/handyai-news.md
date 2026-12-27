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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides AI news updates, model drop announcements, benchmarks, and analysis via a public API. Documentation is listed in llms.txt.
  name: Handy AI API
  slug: handy-ai-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://handyai.news/
- group: agent
  href: https://artifacts.apis.io/handyai-news/llms/handyai-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handyai-news-llms.txt
- group: other
  href: https://artifacts.apis.io/handyai-news/a2a/handyai-news-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/handyai-news-a2a.yml
- group: auth
  href: https://artifacts.apis.io/handyai-news/well-known/handyai-news-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/handyai-news-security.txt
- group: agent
  href: https://artifacts.apis.io/handyai-news/well-known/handyai-news-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/handyai-news-well-known.yml
- group: other
  href: https://artifacts.apis.io/handyai-news/hosts/handyai-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/handyai-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/handyai-news/vendors/handyai-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/handyai-news-vendors.yml
- group: auth
  href: https://artifacts.apis.io/handyai-news/security/handyai-news-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/handyai-news-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/handyai-news/security/handyai-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handyai-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handyai.news/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://handyai.news/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://handyai.news/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://handyai.news/llms.txt
created: '2026-11-10'
description: Handy AI provides daily AI news updates, model drop announcements, benchmarks, and analysis. The site curates weekly AI developments, offering free AI queries and detailed model drop reports, serving developers and enthusiasts with timely insights into the rapidly evolving artificial intelligence landscape.
image: https://handyai.news/api/og/page/home?v=5
layout: provider
modified: '2026-11-10'
name: Handy AI
nav: Providers
network: true
overview: 'Handy AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, News, Weekly, Updates, and Model Drops.


  Handy AI''s developer surface includes documentation and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 14.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 15.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handyai-news/handyai-news-2026-12-08T213832.png
security:
- kind: domain-security
  name: Handy AI Domain Security
  slug: handyai-news-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Handy AI Vulnerability Disclosure
  slug: handyai-news-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: handyai-news
tags:
- Artificial Intelligence
- News
- Weekly
- Updates
- Model Drops
website: https://handyai.news/
---
